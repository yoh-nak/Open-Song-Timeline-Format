// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const [directory, reopened] = process.argv.slice(2);
if (!directory || process.argv.length > 4) {
  throw new Error("Pass the saved receiver directory and optionally its replay output directory.");
}
const sdk = await import(sdkModule("index.js"));
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const read = name => readFile(join(directory, name));
const [archive, preset, mapBytes, reportBytes, pcm] = await Promise.all(
  ["external-instrument.ostfp", "instrument.sf2", "map.json", "report.json", "channel-major.f32le"].map(read),
);
const limits = { maxArchiveBytes: 65_536, maxExpandedBytes: 65_536, maxMembers: 8 };
const map = JSON.parse(mapBytes);
const report = JSON.parse(reportBytes);
assert.equal(map.format, "OSTF-Reference-Instrument-Patch-Map-1");
assert.equal(digest(mapBytes), report.mapSha256);
const [association] = map.entries;
assert.equal(map.entries.length, 1);
const { selection, destination } = association;
const target = { format: destination.renderer.kind, pluginId: destination.renderer.id,
  stateId: destination.asset.manifestId, sha256: destination.asset.sha256,
  bank: destination.preset.bank, program: destination.preset.program };
assert.equal(target.format, "soundfont2");
assert.equal(target.sha256, digest(preset));
assert.equal(target.sha256, report.external.declaredSha256);
assert.equal(target.stateId, report.external.assetId);
const authorized = new Map([[target.stateId, preset]]);

const missing = await sdk.preflightEditionOstfp(archive, limits);
const wrong = await sdk.preflightEditionOstfp(archive, limits, new Map([[target.stateId, Buffer.from("wrong SoundFont")]]));
assert.equal(missing.operations.read.status, "blocked");
assert.equal(wrong.operations.read.status, "blocked");
assert.deepEqual(missing.findings, [report.external.missing]);
assert.deepEqual(wrong.findings, [report.external.mismatch]);
const project = await sdk.inspectEditionOstfp(archive, limits, authorized);
assert.deepEqual(project.unresolvedExternalAssetIds, []);
assert.deepEqual(Buffer.from(project.original.copyBytes()), archive);
assert.equal(digest(archive), report.archiveSha256);
assert.equal((await project.score.original.identify()).sha256, report.scoreSha256);
const saved = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes())).externalAssets;
assert.equal(saved.find(asset => asset.id === target.stateId)?.sha256, digest(preset));

const events = project.inspectVisitPlayback(map.planId, map.visitId, 0, 1000).fixedEvents;
const [program] = events.midiEntryOrder.filter(row => row.event.eventType === "programChange");
const bank = events.midiEntryPrograms.find(row => row.program.event.eventId === program.event.eventId);
assert.deepEqual(selection, { busId: program.event.busId, channel: program.event.effectiveChannel,
  program: program.value, bankMsb: bank.bankMsb, bankLsb: bank.bankLsb });
assert.deepEqual(report.prepared, { selection, target, diagnostic: null });
assert.notDeepEqual([selection.bankLsb, selection.program], [target.bank, target.program]);
assert.equal(report.unmapped.diagnostic.code, "REFERENCE.PATCH_MAP_MISSING");
assert.equal(report.unmapped.diagnostic.eventId, program.event.eventId);
assert.equal(report.unmapped.target, null);
assert.deepEqual(report.unavailablePreset, {
  code: "REFERENCE.PATCH_PRESET_UNAVAILABLE", targetId: target.stateId,
  eventId: program.event.eventId, sourceTick: program.event.sourceEntryTick,
  bank: selection.bankMsb * 128 + selection.bankLsb, program: selection.program,
  cause: "The authorized receiver asset has no preset at the source Bank and Program.",
});
assert.equal(pcm.length, report.frames * 8);
assert.equal(digest(pcm), report.pcmSha256);
if (reopened) {
  const replay = JSON.parse(await readFile(join(reopened, "report.json")));
  assert.equal(replay.basis, "saved-reference-receiver");
  assert.equal(replay.savedReportSha256, digest(reportBytes));
  for (const field of ["archiveSha256", "mapSha256", "scoreSha256", "prepared", "pcmSha256"]) {
    assert.deepEqual(replay[field], report[field]);
  }
  assert.deepEqual(await readFile(join(reopened, "channel-major.f32le")), pcm);
}
console.log("Verified the saved Bank/Program, authorized external bytes, receiving patch map and observed PCM identity.");
