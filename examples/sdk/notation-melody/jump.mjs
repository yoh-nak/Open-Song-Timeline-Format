// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationJump, readCoreVisitNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const notes = [60,62,64,65,67,69].map((pitch, i) => ({
  id: "n" + i, startTick: i * 1920, endTickExclusive: i * 1920 + 480, pitch
}));
const base = stageNotationMelody(6, notes).copyBytes();
// Jump after bar 5 to bar 2. On return leave after bar 3 for bar 6.
const part = stageNotationJump(base, 5, 3, 1, 5).copyBytes();
const gates = readCoreVisitNoteWindow(part, "notation-repeat", 0, 15360, 200000, 10000);
assert.deepEqual(gates.map(g => g.note.id), ["n0","n1","n2","n3","n4","n1","n2","n5"]);
assert.deepEqual(gates.map(g => g.performanceStartTick), Array.from({length:8}, (_, i) => i * 1920));
assert.deepEqual(stageNotationJump(part, 0).copyBytes(), base);
assert.deepEqual(stageNotationMelody(6, notes, part).copyBytes(), part);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "jump", "D.S. al Coda")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("D.S. al Coda: 1 2 3 4 5 2 3 6");
