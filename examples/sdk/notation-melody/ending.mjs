// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationBeams, stageNotationEnding,
  readCoreNoteWindow, packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const meters = [[0, 5, 8, [3, 2]]];
const notes = Array.from({length: 10}, (_, i) => ({
  id: "n" + i, startTick: i * 240, endTickExclusive: (i + 1) * 240, pitch: 60 + i % 8
}));
const base = stageNotationMelody(3, notes, undefined, false, undefined, false, [], meters, 480).copyBytes();
const full = stageNotationBeams(base).copyBytes();
const part = stageNotationEnding(full, 720).copyBytes();
assert.deepEqual(stageNotationEnding(part, 0, "regular").copyBytes(), full);
const score = JSON.parse(new TextDecoder().decode(part));
assert.equal(score.timeline.duration, 2400);
assert.equal(score.notation.measures.at(-1).rightBarline, "light-heavy");
assert.deepEqual(score.notation.spans.map(s => s.eventIds.length), [2, 3,2, 3]);
assert.deepEqual(score.notation.measures.map(m => m.label), ["0", "1", "2"]);
assert.equal(score.notation.measures[0].implicit, true);
const play = bytes => readCoreNoteWindow(bytes, 0, 2400, 200000, 100000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationMelody(3, notes, part).copyBytes(), part);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "ending", "Closing measure")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("5/8: pickup 2 | 3+2 | ending 3, 2400 ticks");
