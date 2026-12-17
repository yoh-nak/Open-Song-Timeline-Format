// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationRepeats, readCoreVisitNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const notes = [60,62,64,65,67].map((pitch, i) => ({
  id: "n" + i, startTick: i * 1920, endTickExclusive: i * 1920 + 480, pitch
}));
const base = stageNotationMelody(5, notes).copyBytes();
// Intro, common bar, first ending, common bar, second ending, coda.
const part = stageNotationRepeats(base, [[1, 3, 2, 2, 4]]).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 11520, 200000, 10000);
assert.deepEqual(gates.map(g => g.note.id), ["n0","n1","n2","n1","n3","n4"]);
assert.deepEqual(gates.map(g => g.performanceStartTick), [0,1920,3840,5760,7680,9600]);
assert.deepEqual(stageNotationRepeats(part, []).copyBytes(), base);
assert.deepEqual(stageNotationMelody(5, notes, part).copyBytes(), part);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "repeats", "Two endings")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Written 1 2 3 4 5, performed 1 2 3 2 4 5");
