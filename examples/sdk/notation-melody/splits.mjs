// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, stageNotationSplits, readCoreNoteWindow,
  stagePianoScore, stageNotationBeams, stageNotationGraceNotes, packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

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

// Development SDK. The primary break must stay at 360 even after segment IDs change.
const piano = stagePianoScore(1, [
  {id:"held:a", startTick:0, endTickExclusive:360, pitch:60},
  {id:"tail", startTick:360, endTickExclusive:480, pitch:62}
], [], ["held:a"], undefined, true).copyBytes();
const ornate = stageNotationGraceNotes(piano, [["post","held:a","after",61,"eighth",false]]);
const before = stageNotationBeams(ornate.copyBytes(), ["event:tail:0"]).copyBytes();
const after = stageNotationSplits(before, [["held:a",120]]).copyBytes();
assert.deepEqual(after, stageNotationBeams(after, ["event:tail:0"]).copyBytes());
assert.deepEqual(stageNotationSplits(after, []).copyBytes(), before);
console.log("Primary break retained at 360. Exact rejoin.");
