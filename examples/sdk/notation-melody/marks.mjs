// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationMarks, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const notes = [60,62,64,67,65,64,60].map((pitch, i) => ({
  id: "n" + i, startTick: i * 480, endTickExclusive: (i === 6 ? 8 : i + 1) * 480, pitch
}));
const base = stageNotationMelody(2, notes).copyBytes();
const marks = [["n0","p"], ["n1","staccato"], ["n3","f"], ["n3","accent"], ["n6","mp"], ["n6","tenuto"]];
const hairpins = [["n0","n3","crescendo"], ["n3","n6","diminuendo"]];
const part = stageNotationMarks(base, marks, hairpins).copyBytes();
const play = b => readCoreNoteWindow(b, 0, 3840, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationMelody(2, notes, part).copyBytes(), part);
assert.deepEqual(stageNotationMarks(part, [], []).copyBytes(), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "marks", "Dynamics study")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("p < f > mp, 3 articulations, 7 unchanged notes");
