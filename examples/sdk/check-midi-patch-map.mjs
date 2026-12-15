// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [midiEntry, instrument, reportPath] = process.argv.slice(2);
if (!midiEntry || !instrument || !reportPath) {
  throw new Error("Pass the MIDI archive directory, receiver OSTFP and reference report.");
}
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const readJson = async path => JSON.parse(await readFile(path, "utf8"));
const vector = await readJson(new URL("midi-patch-vectors.json", import.meta.url));
const report = await readJson(reportPath);
const bundle = await readFile(instrument);
const receiver = await sdk.inspectEditionOstfp(bundle, limits);
const [slot] = receiver.inspectProductionDeviceChain("lead-channel");
const target = vector.target;
assert.equal(slot.state.status, "bound");
assert.deepEqual([slot.plugin.format, slot.plugin.pluginId], [target.format, target.pluginId]);
const state = Buffer.from(slot.stateBytes.copyBytes());
assert.equal(digest(state), target.sha256);
assert.equal(digest(bundle), report.receiverArchiveSha256);
assert.deepEqual(Buffer.from(receiver.original.copyBytes()), bundle);

// This reader joins independently inspected score fields to the local map.
// The native observation comes from the separate reference host process.
function checkDecision(entry, mode) {
  const changes = entry.midiEntryOrder.filter(row => row.event.eventType === "programChange");
  assert.equal(changes.length, 1);
  const [change] = changes;
  const bank = entry.midiEntryPrograms.find(row => row.program.event.eventId === change.event.eventId);
  const selection = {
    busId: change.event.busId, channel: change.event.effectiveChannel, program: change.value,
    bankMsb: bank?.bankMsb ?? null, bankLsb: bank?.bankLsb ?? null,
  };
  const key = { ...vector.selection };
  if (mode === "other-bank") key.bankLsb = 7;
  if (mode === "other-bus") key.busId = "another-bus";
  const count = Object.keys(key).every(field => key[field] === selection[field])
    ? (mode === "duplicate" ? 2 : 1) : 0;
  const candidates = [
    [!bank, "REFERENCE.MIDI_ENTRY_UNRESOLVED_ROUTE"],
    [bank?.status === "missing-bank", "REFERENCE.MIDI_ENTRY_MISSING_BANK"],
    [bank?.status === "ambiguous-order", "REFERENCE.MIDI_ENTRY_AMBIGUOUS_ORDER"],
    [count === 0, "REFERENCE.PATCH_MAP_MISSING"],
    [count > 1, "REFERENCE.PATCH_MAP_AMBIGUOUS"],
    [mode === "other-instrument", "REFERENCE.PATCH_INSTRUMENT_UNAVAILABLE"],
    [mode === "missing-state", "REFERENCE.PATCH_STATE_MISSING"],
    [digest(mode === "stale-state" ? Buffer.concat([state, Buffer.from("?")]) : state) !== target.sha256,
      "REFERENCE.PATCH_STATE_STALE"],
  ];
  return { event: change.event, selection, code: candidates.find(([applies]) => applies)?.[1] ?? null };
}

assert.deepEqual(report.cases.map(row => row.id), vector.cases.map(row => row.id));
for (const [index, fixture] of vector.cases.entries()) {
  const source = await readFile(join(midiEntry, `${fixture.archive}.ostfp`));
  const project = await sdk.inspectEditionOstfp(source, limits);
  assert.deepEqual(Buffer.from(project.original.copyBytes()), source);
  const entry = project.inspectVisitPlayback(vector.planId, vector.visitId, 0, 1000).fixedEvents;
  const { event, selection, code } = checkDecision(entry, fixture.mode);
  const result = report.cases[index];
  assert.equal(result.archiveSha256, digest(source));
  assert.deepEqual(result.selection, selection);
  assert.equal(code, fixture.code);
  if (!code) {
    assert.deepEqual(result.target, target);
    assert.equal(result.diagnostic, null);
    assert.deepEqual(result.host, { status: "render-matched", gain: 0.5, stateHex: state.toString("hex") });
  } else {
    assert.equal(result.target, null);
    assert.equal(result.host, null);
    const { cause, ...diagnostic } = result.diagnostic;
    assert.ok(cause);
    assert.deepEqual(diagnostic, { code, memberPath: project.scorePath, eventId: event.eventId,
      trackId: event.trackId, clipId: event.clipId, visitId: vector.visitId, sourceTick: event.sourceEntryTick });
  }
}
console.log("Verified exact local patch selection, nine diagnostics and source identity.");
