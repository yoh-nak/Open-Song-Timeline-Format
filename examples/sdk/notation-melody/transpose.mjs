// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationSpelling, stageNotationTransposition,
  readCoreNoteWindow, packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const notes = [60, 64, 67, 69, 70, 67, 65].map((pitch, i) => ({
  id: "tone" + i, startTick: (i < 4 ? i : i + 1) * 480,
  endTickExclusive: (i < 3 ? i + 1 : i + 2) * 480, pitch
}));
const base = stageNotationMelody(2, notes).copyBytes();
const concert = stageNotationSpelling(base, [[0, 0], [1, -1]], []).copyBytes();
const part = stageNotationTransposition(concert, -1, -2).copyBytes();
const play = bytes => readCoreNoteWindow(bytes, 0, 3840, 200000, 100000);
assert.deepEqual(play(part), play(concert));
assert.deepEqual(stageNotationMelody(2, notes, part).copyBytes(), part);
assert.deepEqual(stageNotationTransposition(part, 0, 0).copyBytes(), concert);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "transposition", "B flat study")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Seven concert notes preserved. Written D4 sounds C4.");
