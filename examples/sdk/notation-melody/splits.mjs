// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationSplits, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const base = stageNotationMelody(1, [{id:"held:0", startTick:0, endTickExclusive:1920, pitch:66}]).copyBytes();
const splits = [["held:0",480], ["held:0",1440]];
const part = stageNotationSplits(base, splits).copyBytes();
const play = b => readCoreNoteWindow(b, 0, 1920, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationSplits(part, []).copyBytes(), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "splits", "Four tied quarters")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Four written quarters, one playback note");
