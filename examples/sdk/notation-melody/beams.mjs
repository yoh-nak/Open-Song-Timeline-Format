// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationBeams,
  readCoreNoteWindow, packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const notes = [0,120,240,360,480,840,960,1200,1440,1560,1680].map((startTick,i,a) => ({
  id: "n" + i, startTick, endTickExclusive: a[i+1] ?? 1920, pitch: 60 + i
}));
const base = stageNotationMelody(1, notes, undefined, false, undefined, true).copyBytes();
const auto = stageNotationBeams(base).copyBytes();
const part = stageNotationBeams(auto, ["event:n2:0"]).copyBytes();
const groups = bytes => JSON.parse(new TextDecoder().decode(bytes)).notation.spans
  .filter(s => s.beamLevel === 1).map(s => s.eventIds.length);
assert.deepEqual(groups(auto), [4,2,2,3]);
assert.deepEqual(groups(part), [2,2,2,2,3]);
assert.deepEqual(stageNotationBeams(part).copyBytes(), auto);
const play = bytes => readCoreNoteWindow(bytes, 0, 1920, 200000, 100000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationMelody(1, notes, part).copyBytes(), part);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "beams", "Beam study")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("[4,2,2,3] -> [2,2,2,2,3]");
