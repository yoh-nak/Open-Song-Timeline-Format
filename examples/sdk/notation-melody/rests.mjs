// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationRests, readCoreNoteWindow,
  packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const notes = [{id:"lead", startTick:0, endTickExclusive:480, pitch:66}];
const base = stageNotationMelody(1, notes, undefined, false, [], false, [], [[0,6,8]]).copyBytes();
const rests = [["lower",0,0,720], ["lower",0,720,720]];
const part = stageNotationRests(base, rests).copyBytes();
const play = b => readCoreNoteWindow(b, 0, 1440, 200000, 10000);
assert.deepEqual(play(part), play(base));
assert.deepEqual(stageNotationRests(part, []).copyBytes(), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(part, limits, "rests", "Two dotted rests")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), part);
if (process.argv[2]) writeFileSync(process.argv[2], part, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Two dotted rests, one playback note");
