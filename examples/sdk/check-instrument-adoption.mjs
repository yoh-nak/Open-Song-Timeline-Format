// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const evidencePath = process.argv[2];
if (!evidencePath) throw new Error("Pass the JSON report written by check_instrument_adoption.py.");
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const evidence = JSON.parse(await readFile(evidencePath, "utf8"));
const source = await readFile(new URL("stacked-notes.ostf", import.meta.url));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };
const archive = await sdk.packageScore(source, limits, "stacked-a4", "Two voices on A4");
const reopened = await sdk.inspectEditionOstfp(archive.original.copyBytes(), limits);
const score = reopened.score.original.copyBytes();
assert.deepEqual(Buffer.from(score), source);

const gates = sdk.readCoreVisitNoteWindow(score, "stacked-plan", 0, 8, score.length, 2000);
const events = sdk.readCoreMidiEventWindow(score, "lead", "stacked", 0, 8, score.length, 2000);
assert.equal(events.length, 1);
const [event] = events;
assert.equal(event.type, "polyPressure");
assert.equal(event.pitch, 69);
const ticks = Array.from(new Set([event.startTick, ...gates.flatMap(gate => [gate.note.startTick, gate.note.endTick])]))
  .sort((left, right) => left - right);
const positions = sdk.readCoreSourceFramePositions(score, ticks, 48000, score.length, 2000);
const result = {
  sourceSha256: createHash("sha256").update(source).digest("hex"),
  archiveSha256: createHash("sha256").update(archive.original.copyBytes()).digest("hex"),
  visitGates: gates.map(gate => [
    gate.visitId, gate.note.id, gate.note.pitch, gate.performanceStartTick, gate.performanceEndTick,
  ]),
  pressure: [event.id, event.targetNoteId, event.channel, event.startTick, event.value],
  sourceFrames: Object.fromEntries(positions.map(position => [position.sourceTick, position.sampleFrame])),
};
for (const [name, value] of Object.entries(result)) assert.deepEqual(value, evidence[name], name);
console.log(JSON.stringify({ sdkVersion: sdk.SDK_VERSION, ...result }));
