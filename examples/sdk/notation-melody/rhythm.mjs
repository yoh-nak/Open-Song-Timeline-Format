// Run after compiling sdk/typescript. Both output paths are optional and must be new.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stagePianoScore, packageScore, openProject } from "../../../sdk/typescript/dist/core-entry.js";

const note = (id, startTick, endTickExclusive, pitch) => ({ id, startTick, endTickExclusive, pitch });
const right = [
  note("skip", 0, 360, 72), note("step", 360, 480, 74),
  note("reach", 480, 1320, 76), note("answer", 1320, 1440, 74),
  note("held", 1440, 2640, 72), note("close", 2880, 3840, 67)
];
const left = [
  note("root", 0, 1440, 48), note("fifth", 0, 1440, 55),
  note("low", 1440, 3600, 43), note("inner", 1440, 3600, 60)
];
const bytes = stagePianoScore(2, right, left, ["inner"], undefined, true).copyBytes();
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(bytes, limits, "rhythm", "Dotted rhythm")).original.copyBytes();
const saved = (await openProject(archive, limits)).score.original.copyBytes();
assert.deepEqual(stagePianoScore(2, right, left, ["inner"], saved).copyBytes(), bytes);
if (process.argv[2]) writeFileSync(process.argv[2], bytes, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Two bars with dotted chords, sixteenths and cross-staff ties reopened.");
