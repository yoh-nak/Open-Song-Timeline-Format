// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationCourtesyAccidentals, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const base = stageNotationMelody(3, [{id:"held:0", startTick:1680, endTickExclusive:4320, pitch:66}]).copyBytes();
const courtesy = [["tie","held:0","parentheses",1], ["tie","held:0","bracket",2]];
const part = stageNotationCourtesyAccidentals(base, courtesy).copyBytes();
const play = b => readCoreNoteWindow(b, 0, 5760, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationCourtesyAccidentals(part, []).copyBytes(), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "tied-courtesy", "Tied courtesy signs")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Two barline reminders, one playback note");
