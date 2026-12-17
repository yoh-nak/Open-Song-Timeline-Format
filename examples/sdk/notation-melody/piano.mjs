// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { openProject, packageScore, stagePianoScore, readCoreNoteWindow } from "../../../sdk/typescript/dist/core-entry.js";

const note = (id, beat, length, pitch) => ({
  id, startTick: beat * 480, endTickExclusive: (beat + length) * 480, pitch
});
const right = [
  note("r1", 0, 1, 64), note("r2", 1, 1, 67), note("r3", 2, 1, 72),
  note("r4", 3, 1, 71), note("r5", 4, 1, 69), note("r6", 5, 1, 67),
  note("r7", 6, 2, 64), note("r8", 6, 2, 67)
];
const left = [
  note("bass-c", 0, 2, 48), note("bass-g", 2, 4, 43),
  note("inner:c", 2, 4, 60), note("resolve", 6, 2, 48)
];
const original = stagePianoScore(2, right, left, []).copyBytes();
const moved = stagePianoScore(2, right, left, ["inner:c"], original).copyBytes();
const notes = data => readCoreNoteWindow(data, 0, 3840, 200000, 100000);
assert.deepEqual(notes(moved), notes(original));
assert.deepEqual(stagePianoScore(2, right, left, [], moved).copyBytes(), original);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(moved, limits, "piano-study", "Cross-staff study")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), moved);
if (process.argv[2]) writeFileSync(process.argv[2], moved, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Piano: 12 playback notes unchanged after moving the tied middle C.");
