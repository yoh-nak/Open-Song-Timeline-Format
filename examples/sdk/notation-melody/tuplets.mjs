// Compile sdk/typescript first. Optional output paths must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stagePianoScore, packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const note = (id, startTick, endTickExclusive, pitch) => ({ id, startTick, endTickExclusive, pitch });
const right = [note("c", 0, 160, 72), note("e", 0, 160, 76),
  note("g", 320, 480, 79), note("answer", 480, 960, 76)];
const left = [48, 52, 55, 59, 60].map((pitch, i) => note("bass" + i, i * 96, (i + 1) * 96, pitch));
left.push(note("resolve", 480, 960, 48));
const beats = [["melody", 0, 3], ["lower", 0, 5]];
const score = stagePianoScore(1, right, left, [], undefined, false, beats).copyBytes();
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(score, limits, "tuplets", "Three against five")).original.copyBytes();
const saved = (await openProject(archive, limits)).score.original.copyBytes();
assert.deepEqual(stagePianoScore(1, right, left, [], saved).copyBytes(), score);
if (process.argv[2]) writeFileSync(process.argv[2], score, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Piano study reopened with the triplet and quintuplet preserved.");

// Development SDK. In (3+2)/8 the last two eighths start at tick 720.
const grouped = stagePianoScore(1, [note("entry",880,1200,60)], [], [], undefined, false,
  [["melody",720,3]], [[0,5,8,[3,2]]]).copyBytes();
assert.deepEqual(stagePianoScore(1,[note("entry",880,1200,60)],[],[],grouped).copyBytes(),grouped);
console.log("5/8 triplet reopened at ticks 720, 880 and 1040.");
