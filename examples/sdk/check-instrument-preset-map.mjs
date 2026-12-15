// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { open } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { parseArgs } from "node:util";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const limits = { maxArchiveBytes: 65_536, maxExpandedBytes: 65_536, maxMembers: 8 };
const maxAsset = 16_777_216;
const sdk = await import(sdkModule("index.js"));
const { parseJson } = await import(sdkModule("json.js"));

export async function readBounded(path, limit) {
  const file = await open(path, "r");
  try {
    const chunks = [];
    for await (const chunk of file.createReadStream({ end: limit, autoClose: false })) chunks.push(chunk);
    const bytes = Buffer.concat(chunks);
    assert.ok(bytes.length <= limit, "Input exceeds the byte limit");
    return bytes;
  } finally {
    await file.close();
  }
}

function fields(object, names) {
  assert.deepEqual(Object.keys(object).sort(), names.split(" ").sort());
  for (const [name, value] of Object.entries(object)) {
    if (name.endsWith("Sha256") || name === "sha256") assert.match(value, /^[0-9a-f]{64}$/u);
    else if (!["draft", "source", "destination", "renderer", "binding", "bank", "program"].includes(name)) {
      assert.match(value, /^\S{1,256}$/u);
    }
  }
}

export async function verifyPresetMap(sourceArchive, receiverArchive, mapping, offeredRenderer, assetBytes) {
  const { source, destination } = mapping;
  const { renderer, binding } = destination;
  const external = binding.kind === "external-bank-program";

  fields(mapping, "format draft source destination");
  assert.equal(mapping.format, "OSTF-Instrument-Preset-Map");
  assert.equal(mapping.draft, 1);
  fields(source, "scoreSha256 planId visitId trackId clipId eventId");
  fields(destination, "archiveSha256 renderer binding");
  fields(renderer, "kind id");
  assert.deepEqual(renderer, offeredRenderer);
  fields(binding, external ? "kind assetId sha256 bank program" : "kind channelId deviceId assetId sha256");
  assert.equal(binding.kind, external ? "external-bank-program" : "bound-state");
  if (external) {
    assert.ok(Number.isInteger(binding.bank) && binding.bank >= 0 && binding.bank <= 16_383);
    assert.ok(Number.isInteger(binding.program) && binding.program >= 0 && binding.program <= 127);
    assert.ok(assetBytes, "Pass the external asset authorized by the receiving host");
  }
  const authorized = external ? new Map([[binding.assetId, assetBytes]]) : new Map();
  const project = await sdk.inspectEditionOstfp(sourceArchive, limits, sourceArchive.equals(receiverArchive) ? authorized : new Map());
  const score = await project.score.original.identify();
  assert.equal(score.sha256, source.scoreSha256);
  const events = project.inspectVisitPlayback(source.planId, source.visitId, 0, 1000).fixedEvents;
  const matchesSource = ({ event }) => event.eventType === "programChange" &&
    event.trackId === source.trackId && event.clipId === source.clipId && event.eventId === source.eventId;
  const programs = events.midiEntryOrder.filter(matchesSource);
  assert.equal(programs.length, 1);
  const [program] = programs;
  const { event } = program;
  const bank = events.midiEntryPrograms.find(row => matchesSource(row.program));
  assert.ok(bank && bank.status !== "missing-bank" && bank.status !== "ambiguous-order", "Unresolved MIDI entry");
  const selection = { busId: event.busId, channel: event.effectiveChannel, program: program.value,
    bankMsb: bank.bankMsb, bankLsb: bank.bankLsb };
  const location = { memberPath: project.scorePath, eventId: event.eventId, trackId: event.trackId,
    clipId: event.clipId, visitId: source.visitId, sourceTick: event.sourceEntryTick };
  const projectReceiver = await sdk.inspectEditionOstfp(receiverArchive, limits, authorized);
  const receiver = await projectReceiver.original.identify();
  assert.equal(receiver.sha256, destination.archiveSha256);
  let asset;
  if (external) {
    const supplied = await sdk.inspectSuppliedOstfpExternalAsset(
      projectReceiver, binding.assetId, authorized.get(binding.assetId), maxAsset,
    );
    assert.equal(supplied.declaredSha256, binding.sha256);
    asset = supplied.identity;
  } else {
    const slot = projectReceiver.inspectProductionDeviceChain(binding.channelId)
      .find(item => item.deviceId === binding.deviceId);
    assert.equal(slot?.role, "instrument");
    assert.equal(slot.plugin?.format, renderer.kind);
    assert.equal(slot.plugin?.pluginId, renderer.id);
    assert.equal(slot.state?.status, "bound");
    assert.equal(slot.state.assetId, binding.assetId);
    asset = await slot.stateBytes.identify();
  }
  assert.equal(asset.sha256, binding.sha256);
  return { status: "prepared", scope: "preset-binding-only", score, location, selection, renderer, binding, receiver, asset };
}

async function main() {
  const { positionals, values } = parseArgs({
    allowPositionals: true,
    options: { kind: { type: "string" }, renderer: { type: "string" }, asset: { type: "string" } },
  });
  assert.equal(positionals.length, 4, "Pass SOURCE RECEIVER MAP RECEIPT --kind KIND --renderer ID [--asset FILE]");
  assert.ok(values.kind && values.renderer, "The receiver must explicitly offer a renderer");
  const [sourceArchive, receiverArchive, mapBytes, receiptBytes] = await Promise.all(
    positionals.map((path, index) => readBounded(path, index < 2 ? limits.maxArchiveBytes : 16_384)),
  );
  const mapping = parseJson(mapBytes);
  const expected = parseJson(receiptBytes);
  const asset = mapping.destination?.binding?.kind === "external-bank-program" && values.asset
    ? await readBounded(values.asset, maxAsset) : undefined;
  const current = await verifyPresetMap(sourceArchive, receiverArchive, mapping,
    { kind: values.kind, id: values.renderer }, asset);
  assert.deepEqual(current, expected);
  console.log(JSON.stringify({ status: "verified", renderer: current.renderer, asset: current.asset }));
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href === import.meta.url) await main();
