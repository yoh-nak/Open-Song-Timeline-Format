// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdir, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { parseArgs } from "node:util";
import { readBounded, verifyPresetMap } from "./check-instrument-preset-map.mjs";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const sdk = await import(sdkModule("index.js"));
const { openDraftTrackFreezeArchive } = await import(sdkModule("package.js"));
const { inspectPcmWave } = await import(sdkModule("generation_exchange.js"));
const { parseJson } = await import(sdkModule("json.js"));
const { values } = parseArgs({ options: {
  evidence: { type: "string" }, handoff: { type: "string" }, "receipt-sha256": { type: "string" },
  retain: { type: "string" }, discovery: { type: "string" },
} });
assert.ok(values.evidence && /^[0-9a-f]{64}$/u.test(values["receipt-sha256"] ?? ""),
  "Pass --evidence DIRECTORY --receipt-sha256 REVIEWED_SHA256 [--handoff DIRECTORY] [--retain DIRECTORY]");

const rate = 48000;
const frames = 10240;
const limit = 262144;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 8 };
const renderer = { kind: "clap", id: "org.ostf.portable-dsp.sine-poly-preview" };
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const handoff = values.handoff ?? values.evidence;
const sources = [
  [values.evidence, "source.ostfp", 65536],
  [values.evidence, "native.ostfp", 65536],
  [values.evidence, "native.map.json", 16384],
  [values.evidence, "native.receipt.json", 16384],
  [handoff, "handoff.json", 16384],
  [handoff, "linear.ostfp", limit],
  [handoff, "frozen.ostfp", limit],
  [handoff, "import-fallback.wav", frames * 6 + 4096],
  [handoff, "reopen-fallback.wav", frames * 6 + 4096],
];
const [source, receiver, map, presetReceipt, receiptBytes, live, frozen, first, reopened] = await Promise.all(
  sources.map(([directory, name, maxBytes]) => readBounded(join(directory, name), maxBytes)),
);

const receiptSha256 = digest(receiptBytes);
assert.equal(receiptSha256, values["receipt-sha256"], "The receipt differs from the reviewed handoff");
const receipt = parseJson(receiptBytes);
assert.equal(receipt.scope, "mapped-preset-audition-fallback");
assert.equal(receipt.liveSha256, digest(live), "The linear OSTFP differs from the reviewed handoff");
assert.equal(receipt.frozenSha256, digest(frozen), "The frozen OSTFP differs from the reviewed handoff");
assert.deepEqual(receipt.sourceFrameRange, [0, frames]);
assert.equal(receipt.sampleRateHz, rate);
const preset = await verifyPresetMap(source, receiver, parseJson(map), renderer);
assert.deepEqual(preset, parseJson(presetReceipt));
assert.deepEqual(preset, receipt.preset, "The reviewed preset differs from the current mapping");

const project = await sdk.inspectEditionOstfp(live, limits);
const [slot] = project.inspectProductionDeviceChain(preset.binding.channelId);
assert.equal(slot?.role, "instrument");
assert.equal(slot.deviceId, preset.binding.deviceId);
assert.equal(slot.state?.assetId, preset.binding.assetId);
assert.equal(slot.plugin?.pluginId, renderer.id);
assert.equal(slot.plugin?.format, renderer.kind);
assert.deepEqual(await slot.stateBytes.identify(), preset.asset, "The audition instrument state differs");
const original = await sdk.inspectEditionOstfp(receiver, limits);
const [production, originalProduction] = [project, original].map(item =>
  parseJson(item.readMember("production.json").copyBytes()),
);
assert.deepEqual(production, { ...originalProduction, score: production.score }, "The production signal path differs");
const score = project.score.original.copyBytes();
const scoreDocument = parseJson(score);
assert.equal(scoreDocument.timeline.duration, frames);
assert.deepEqual(scoreDocument.tracks.map(({ id, clips }) => ({ id, clips })), [
  { id: preset.location.trackId, clips: [{ id: "audition", start: 0, duration: frames,
    notes: [{ id: "note", start: 1000, duration: 3075, pitch: 69, velocity: 80 }] }] },
]);
const clock = [0, 1000, 4075, frames];
assert.deepEqual(
  sdk.readCoreSourceFramePositions(score, clock, rate, score.byteLength, 32)
    .map(({ sourceTick, sampleFrame, denominator }) => [sourceTick, sampleFrame, denominator]),
  clock.map(tick => [tick, tick, "1"]),
);

const inspection = await sdk.inspectDraftOstfpTrackFreezes(frozen, limits);
assert.equal(inspection.records.length, 1);
const [record] = inspection.records;
const request = { channelId: preset.binding.channelId, endTick: frames, inputProjectSha256: receipt.liveSha256,
  renderAssetId: "preset-audition" };
assert.deepEqual(record.declaration, { ...request, scoreSha256: digest(score), issues: [] });
assert.deepEqual(record.issues, []);
assert.equal(record.observedFrameCount, frames);
assert.equal(record.expectedFrameCount, frames);
const archived = await openDraftTrackFreezeArchive(frozen, limits);
const wav = archived.resolveResource(inspection.productionPath, "productionAsset", request.renderAssetId);
assert.equal((await wav.identify()).sha256, receipt.waveSha256);
const staged = await sdk.stageDraftTrackFreeze(live, limits, request, wav.copyBytes());
assert.ok(frozen.equals(staged.output.copyBytes()), "Independent restaging differs from the frozen archive");

function pcm(wavBytes) {
  const wave = inspectPcmWave(sdk.ByteSequence.capture(wavBytes, limit));
  assert.ok(wave, "Expected integer PCM WAV");
  assert.deepEqual([wave.sampleRate, wave.channels, wave.bits, wave.frameCount], [rate, 2, 24, frames]);
  return Buffer.from(wavBytes.subarray(wave.dataOffset, wave.dataOffset + frames * wave.alignment));
}

const retainedPcm = pcm(wav.copyBytes());
assert.equal(digest(retainedPcm), receipt.pcmSha256);
assert.ok(retainedPcm.equals(pcm(first)), "The first DAW export differs from the retained PCM");
assert.ok(retainedPcm.equals(pcm(reopened)), "The reopened DAW export differs from the retained PCM");

async function verifyDiscovery(directory) {
  const phases = ["fallback", "reopen", "native"];
  const names = ["report.json", "native-state.bin",
    ...phases.flatMap(phase => [`${phase}-inventory.json`, `${phase}.project`, `${phase}.wav`])];
  const capture = Object.fromEntries(await Promise.all(names.map(async name =>
    [name, await readBounded(join(directory, name), limit)])));
  const observed = parseJson(capture["report.json"]);
  assert.equal(observed.format, "OSTF-PresetFallbackDiscoveryEvidence-1");
  assert.ok(typeof observed.host === "string" && observed.host.trim(), "The recorder must identify the host");
  assert.deepEqual(Object.keys(observed.runs).sort(), [...phases].sort());
  assert.equal(observed.sampleRateHz, rate);
  assert.equal(observed.frozenSha256, receipt.frozenSha256);
  assert.equal(digest(capture["native-state.bin"]), preset.asset.sha256);
  assert.equal(observed.nativeStateSha256, preset.asset.sha256);
  const explicitAudition = Object.hasOwn(observed, "nativeAudition");
  const audition = explicitAudition ? observed.nativeAudition : "peer";
  assert.ok(audition === "primary" || audition === "peer", "The native audition must identify a checked host capture");
  const nativePcm = pcm(await readBounded(join(values.evidence,
    audition === "primary" ? "before.wav" : "peer-before.wav"), limit));
  const runs = {};
  for (const phase of phases) {
    const inventoryBytes = capture[`${phase}-inventory.json`];
    assert.ok(inventoryBytes.byteLength <= 65536, "The renderer inventory exceeds its byte limit");
    const inventory = parseJson(inventoryBytes);
    assert.equal(inventory.format, "OSTF-PresetFallbackRendererInventory-1");
    assert.equal(inventory.rendererKind, renderer.kind);
    const ids = inventory.rendererIds;
    assert.ok(Array.isArray(ids) && ids.length <= 4096 && ids.every(id =>
      typeof id === "string" && id.length > 0 && id.length <= 1024 && id === id.trim()) &&
      new Set(ids).size === ids.length, "Expected a bounded renderer inventory with unique IDs");
    const listed = ids.includes(renderer.id);
    assert.equal(listed, phase === "native", "Recorded scan does not establish the intended selection");
    const selection = listed ? "native-available" : "retained-audio";
    const actual = pcm(capture[`${phase}.wav`]);
    assert.ok(actual.equals(listed ? nativePcm : retainedPcm), `${phase}: saved capture PCM differs from its checked route`);
    runs[phase] = { selection, nativeDiscovery: { status: listed ? "listed" : "not-listed", renderer,
      inventorySha256: digest(inventoryBytes) }, nativeStateRestored: listed, pcmSha256: digest(actual), frames,
      projectSha256: digest(capture[`${phase}.project`]) };
    assert.deepEqual(observed.runs[phase], runs[phase], `${phase}: discovery receipt differs from replay`);
  }
  return { capture, report: { scope: "receiving-host-inventory-adapter-replay", hostDeclared: observed.host,
    receiptSha256: digest(capture["report.json"]), ...(explicitAudition ? { nativeAudition: audition } : {}),
    runs } };
}

const discovery = values.discovery && await verifyDiscovery(values.discovery);
if (values.retain) {
  await mkdir(values.retain);
  await Promise.all([receiptBytes, live, frozen, first, reopened]
    .map((bytes, index) => writeFile(join(values.retain, sources[index + 4][1]), bytes, { flag: "wx" })));
  if (discovery) {
    const destination = join(values.retain, "discovery");
    await mkdir(destination);
    await Promise.all(Object.entries(discovery.capture)
      .map(([name, bytes]) => writeFile(join(destination, name), bytes, { flag: "wx" })));
  }
}
console.log(JSON.stringify({ status: "verified-retained-audition", receiptSha256, frozenSha256: receipt.frozenSha256,
  stateSha256: preset.asset.sha256, pcmSha256: receipt.pcmSha256, sampleRateHz: rate, frames,
  beforeReopenMatches: true, afterReopenMatches: true, ...(discovery ? { discovery: discovery.report } : {}) }));
