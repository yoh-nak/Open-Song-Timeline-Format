// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationBeams,
  readCoreNoteWindow, packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const meters = [[0,3,4], [1,6,8], [2,9,8], [3,12,8], [4,4,4]];
const notes = Array.from({length: 41}, (_, i) => ({
  id: "n" + i, startTick: i * 240, endTickExclusive: (i + 1) * 240, pitch: 60 + i % 8
}));
const base = stageNotationMelody(5, notes, undefined, false, undefined, false, [], meters).copyBytes();
const part = stageNotationBeams(base).copyBytes();
const score = JSON.parse(new TextDecoder().decode(part));
assert.deepEqual(score.timeline.meterChanges.map(c => c.at), [0,1440,2880,5040,7920]);
assert.deepEqual(score.notation.spans.map(s => s.eventIds.length), [2,2,2, 3,3, 3,3,3, 3,3,3,3, 2,2,2,2]);
const play = bytes => readCoreNoteWindow(bytes, 0, 9840, 200000, 100000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationMelody(5, notes, part).copyBytes(), part);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "meters", "Meter study")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("41 eighths, 16 beams, 9840 ticks");
