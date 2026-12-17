// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationSpelling, stagePianoScore, readCoreNoteWindow, openProject, packageScore }
  from "../../../sdk/typescript/dist/core-entry.js";

const note = (id, start, end, pitch) => ({ id, startTick: start * 480, endTickExclusive: end * 480, pitch });
const right = [note("fs", 0, 1, 66), note("f", 1, 2, 65), note("again", 2, 3, 65),
  note("held", 3, 5, 61), note("repeat", 5, 6, 61), note("bb", 6, 7, 70), note("b", 7, 8, 71)];
const left = [note("g", 0, 4, 43), note("low-f", 4, 8, 41)];
const base = stagePianoScore(2, right, left, []).copyBytes();
const keys = [[0, 1], [1, -1]];
const automatic = stageNotationSpelling(base, keys, []).copyBytes();
const score = stageNotationSpelling(automatic, keys, [["held", "D"]]).copyBytes();
const playback = data => readCoreNoteWindow(data, 0, 3840, 200000, 100000);
assert.deepEqual(playback(score), playback(base));
assert.deepEqual(stagePianoScore(2, right, left, [], score).copyBytes(), score);
assert.deepEqual(stageNotationSpelling(score, [], []).copyBytes(), base);
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(score, limits, "spelling", "A change of key signature")).original.copyBytes();
assert.deepEqual((await openProject(archive, limits)).score.original.copyBytes(), score);
if (process.argv[2]) writeFileSync(process.argv[2], score, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Two signatures, tied C sharp respelled D flat, nine playback notes unchanged.");
