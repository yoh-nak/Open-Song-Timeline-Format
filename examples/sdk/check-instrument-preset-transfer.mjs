// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { open } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const directory = process.argv[2];
if (!directory) throw new Error("Pass the output directory from check-instrument-preset-transfer.py.");
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const limits = { maxArchiveBytes: 16384, maxExpandedBytes: 16384, maxMembers: 5 };
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
async function readArtifact(name, limit) {
  const file = await open(join(directory, name));
  try {
    const bytes = Buffer.alloc(limit + 1);
    let offset = 0;
    while (offset < bytes.length) {
      const { bytesRead } = await file.read(bytes, offset, bytes.length - offset);
      if (bytesRead === 0) return bytes.subarray(0, offset);
      offset += bytesRead;
    }
    throw new Error(`Acceptance artifact exceeds its byte limit: ${name}`);
  } finally {
    await file.close();
  }
}
const report = JSON.parse(await readArtifact("report.json", 65536));
const midiPluginId = "org.ostf.portable-dsp.sine-poly-preview";
const nativeNotes = process.argv.includes("--native-notes");
const retainedFiles = report.format === "OSTF-InstrumentPresetTransfer-2";
assert.ok(report.format === undefined || retainedFiles, "Unsupported instrument transfer report format");
if (process.argv.includes("--require-native-pcm")) assert.ok(nativeNotes && retainedFiles, "Expected retained native PCM");
if (process.argv.includes("--require-external-recall")) assert.ok(report.requiredPresetRecall, "Expected required preset recall evidence");
const pluginId = nativeNotes ? "org.ostf.portable-dsp.sine-clap-notes-preview" : midiPluginId;
const differentId = nativeNotes ? midiPluginId : "example.other-instrument";
const statePath = "assets/instrument.bin";
const preset = retainedFiles ? await readArtifact("external-preset.bin", 4096)
  : Buffer.from("Independent OSTF preset transfer fixture\n");
const expected = {
  matching: null,
  missing: "REFERENCE.INSTRUMENT_UNAVAILABLE",
  "different-id": "REFERENCE.INSTRUMENT_UNAVAILABLE",
  "unsupported-state": "REFERENCE.INSTRUMENT_STATE_REFUSED",
};
const storedStates = {};

async function checkNativeAudio(score, host) {
  const gates = sdk.readCoreVisitNoteWindow(score, "stacked-plan", 0, 8, score.length, 2000);
  const events = sdk.readCoreMidiEventWindow(score, "lead", "stacked", 0, 8, score.length, 2000);
  assert.equal(events.length, 1);
  const [pressure] = events;
  assert.equal(gates.length, 2);
  const [first, second] = gates.map(gate => gate.note);
  assert.notEqual(first.id, second.id);
  assert.equal(first.pitch, second.pitch);
  assert.equal(pressure.type, "polyPressure");
  assert.equal(pressure.pitch, first.pitch);
  assert.equal(pressure.targetNoteId, first.id);
  const active = [first, second].filter(note => note.startTick <= pressure.startTick && pressure.startTick < note.endTick);
  assert.equal(active.length, 2);
  assert.deepEqual(report.sameChannelMidi1, {
    status: "refused", code: "REFERENCE.MIDI1_NOTE_ID_UNREPRESENTABLE", sourceTick: pressure.startTick,
    channel: pressure.channel, pitch: pressure.pitch, eventId: pressure.id, targetNoteId: pressure.targetNoteId,
    activeNoteIds: active.map(note => note.id),
  });
  const ticks = [...new Set([pressure.startTick, first.startTick, first.endTick, second.startTick, second.endTick])]
    .sort((left, right) => left - right);
  const positions = sdk.readCoreSourceFramePositions(score, ticks, 48000, score.length, 2000);
  assert.ok(positions.every(position => position.denominator === "1"));
  const frames = new Map(positions.map(position => [position.sourceTick, position.sampleFrame * 256]));
  const lines = ["OSTF-CLAP-STACKED-1", ...[first, second].map((note, index) =>
    [index + 1, note.pitch, note.velocity, frames.get(note.startTick), frames.get(note.endTick)].join(" ")),
    `${frames.get(pressure.startTick)} ${pressure.value}`, ""];
  assert.equal((await readArtifact("stacked.txt", 4096)).toString("ascii"), lines.join("\n"));
  const saved = await readArtifact("saved.f32le", 16544 * 4);
  const recalled = await readArtifact("recalled.f32le", 16544 * 4);
  assert.equal(saved.length, host.frames * 4);
  assert.ok(saved.some(byte => byte !== 0));
  assert.equal(digest(saved), host.perChannelNativeFloat32Sha256);
  assert.deepEqual(recalled, saved, "Recalled PCM differs from original");
}

assert.deepEqual(Object.keys(report.cases), Object.keys(expected));
for (const [name, code] of Object.entries(expected)) {
  const source = await readArtifact(`${name}.ostfp`, limits.maxArchiveBytes);
  const result = report.cases[name];
  const project = await sdk.inspectEditionOstfp(source, limits);
  assert.deepEqual(Buffer.from(project.original.copyBytes()), source);
  assert.equal(digest(source), result.archiveSha256);
  const [slot] = project.inspectProductionDeviceChain("lead-channel");
  assert.equal(slot.role, "instrument");
  assert.equal(slot.onUnavailable, "reportAndPreserve");
  assert.equal(slot.onUnavailable, result.onUnavailable);
  assert.equal(slot.state.status, "bound");
  assert.deepEqual([slot.plugin.format, slot.plugin.pluginId],
    ["clap", name === "different-id" ? differentId : pluginId]);
  assert.deepEqual(result.instrument, [slot.plugin.format, slot.plugin.pluginId]);
  const state = Buffer.from(slot.stateBytes.copyBytes());
  assert.deepEqual(state, Buffer.from(project.readMember(statePath).copyBytes()));
  assert.equal(digest(state), result.nativeStateSha256);
  assert.equal(result.diagnostic?.code ?? null, code);
  if (result.diagnostic) {
    assert.equal(result.diagnostic.deviceId, slot.deviceId);
    assert.equal(result.diagnostic.memberPath, statePath);
    assert.equal(result.diagnostic.pointer, "/devices/0/stateAssetId");
    assert.ok(result.diagnostic.cause);
  }
  const expectedHost = name === "matching" ? { status: "render-matched", gain: 0.5, stateHex: state.toString("hex") }
    : name === "unsupported-state" ? { status: "state-refused", gain: 1 } : null;
  if (nativeNotes && name === "matching") {
    assert.match(result.host.perChannelNativeFloat32Sha256, /^[0-9a-f]{64}$/);
    Object.assign(expectedHost, { frames: 2080, sampleRateHz: 48000,
      scoreSha256: digest(project.score.original.copyBytes()),
      perChannelNativeFloat32Sha256: result.host.perChannelNativeFloat32Sha256,
    });
    if (retainedFiles) await checkNativeAudio(project.score.original.copyBytes(), result.host);
  }
  assert.deepEqual(result.host, expectedHost);
  assert.deepEqual(result.bankProgramMapping, { status: "not-mapped", code: "REFERENCE.NO_BANK_PROGRAM_MAPPING" });
  const inventory = await sdk.inspectOstfpHostInventory(project);
  assert.deepEqual(inventory.unresolvedExternalAssetIds, ["optional-preset"]);
  const supplied = await sdk.inspectSuppliedOstfpExternalAsset(project, "optional-preset", preset, 4096);
  assert.deepEqual(supplied.identity, result.suppliedPreset);
  assert.equal(result.wrongPreset, "SDK.STALE_ARTIFACT");
  await assert.rejects(
    sdk.inspectSuppliedOstfpExternalAsset(project, "optional-preset", Buffer.concat([preset, Buffer.from("changed")]), 4096),
    error => error.diagnostic?.code === result.wrongPreset,
  );
  storedStates[name] = state;
}
assert.equal(report.cases.matching.archiveSha256, report.cases.missing.archiveSha256);
assert.deepEqual(storedStates.matching, storedStates["different-id"]);
const changedVersion = Buffer.from(storedStates.matching);
changedVersion[4] ^= 0x80;
assert.deepEqual(changedVersion, storedStates["unsupported-state"]);
const tampered = await readArtifact("tampered-member.ostfp", limits.maxArchiveBytes);
assert.deepEqual(report.tamperedMember, { sha256: digest(tampered), code: "SDK.INVALID_MANIFEST" });
await assert.rejects(sdk.inspectEditionOstfp(tampered, limits),
  error => error.diagnostic?.code === report.tamperedMember.code);

if (report.requiredPresetRecall) {
  const required = await readArtifact("required-preset.ostfp", limits.maxArchiveBytes);
  const conflict = await readArtifact("conflicting-preset.ostfp", limits.maxArchiveBytes);
  const state = await readArtifact("required-state.bin", 4096);
  const alternate = await readArtifact("conflicting-state.bin", 4096);
  assert.deepEqual(state, storedStates.matching);
  assert.deepEqual(alternate, storedStates["unsupported-state"]);
  const cases = report.requiredPresetRecall;
  assert.deepEqual(Object.keys(cases), ["missing", "wrong-bytes", "different-state", "authorized"]);
  for (const [name, source, supplied, code] of [
    ["missing", required, undefined, "SDK.UNRESOLVED_RESOURCE"],
    ["wrong-bytes", required, alternate, "SDK.STALE_ARTIFACT"],
    ["different-state", conflict, alternate, "REFERENCE.EXTERNAL_PRESET_STATE_DIFFERS"],
    ["authorized", required, state, null],
  ]) {
    const externalAssets = supplied === undefined ? undefined : new Map([["required-preset", supplied]]);
    const opening = await sdk.preflightEditionOstfp(source, limits, externalAssets);
    const reported = cases[name];
    assert.deepEqual(opening.originalIdentity, reported.archiveIdentity);
    assert.equal(reported.status, code === null ? "recalled" : "refused");
    assert.equal(reported.diagnostic?.code ?? null, code);
    if (opening.operations.read.status === "blocked") {
      assert.ok(name === "missing" || name === "wrong-bytes");
      assert.deepEqual(reported.diagnostic, opening.findings[0]);
      assert.equal(reported.host, null);
      continue;
    }
    const reopened = await sdk.inspectEditionOstfp(source, limits, externalAssets);
    assert.deepEqual(Buffer.from(reopened.original.copyBytes()), source);
    assert.deepEqual(reopened.unresolvedExternalAssetIds, []);
    const resolved = await sdk.inspectSuppliedOstfpExternalAsset(reopened, "required-preset", supplied, 4096);
    const [slot] = reopened.inspectProductionDeviceChain("lead-channel");
    assert.deepEqual(resolved.identity, reported.suppliedPreset);
    assert.deepEqual(await slot.stateBytes.identify(), await sdk.identifyBytes(state, 4096));
    if (name === "different-state") {
      assert.notDeepEqual(resolved.identity, await slot.stateBytes.identify());
      assert.equal(reported.host, null);
    } else {
      assert.deepEqual(resolved.identity, await slot.stateBytes.identify());
      assert.deepEqual(reported.host, report.cases.matching.host);
      if (nativeNotes) {
        assert.deepEqual(await readArtifact("external-recalled.f32le", 16544 * 4),
          await readArtifact("saved.f32le", 16544 * 4));
      }
    }
  }
}
if (process.argv.includes("--require-archive-freshness")) {
  assert.ok(report.archiveFreshness, "Expected the archive freshness refusal");
}
if (report.archiveFreshness) {
  const reviewed = await readArtifact("required-preset.ostfp", limits.maxArchiveBytes);
  const changed = await readArtifact("changed-reviewed-preset.ostfp", limits.maxArchiveBytes);
  const state = await readArtifact("required-state.bin", 4096);
  const reviewedIdentity = await sdk.identifyBytes(reviewed, limits.maxArchiveBytes);
  const changedIdentity = await sdk.identifyBytes(changed, limits.maxArchiveBytes);
  assert.notDeepEqual(changedIdentity, reviewedIdentity);
  assert.deepEqual(report.archiveFreshness, {
    reviewed: reviewedIdentity,
    result: {
      archiveIdentity: changedIdentity, host: null, status: "refused",
      diagnostic: { code: "SDK.STALE_ARTIFACT", pointer: "/originalIdentity/sha256",
        cause: "The archive changed since the previous assessment." },
    },
  });
  const supplied = new Map([["required-preset", state]]);
  const original = await sdk.inspectEditionOstfp(reviewed, limits, supplied);
  const edited = await sdk.inspectEditionOstfp(changed, limits, supplied);
  for (const member of ["manifest.json", "score.ostf", "production.json", statePath]) {
    assert.deepEqual(edited.readMember(member).copyBytes(), original.readMember(member).copyBytes());
  }
  assert.deepEqual((await sdk.inspectSuppliedOstfpExternalAsset(edited, "required-preset", state, 4096)).identity,
    await sdk.identifyBytes(state, 4096));
}
console.log("Verified preserved instrument state, required preset decisions and early member digest rejection.");
