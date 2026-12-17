// Run after compiling sdk/typescript. Optionally pass new .ostf and .ostfp paths.
import { writeFileSync } from "node:fs";
import assert from "node:assert/strict";
import { stageNotationMelody, readCoreNoteWindow, packageScore, openProject }
  from "../../../sdk/typescript/dist/core-entry.js";

const note = (id, start, length, pitch) => ({
  id, startTick: start * 480, endTickExclusive: (start + length) * 480, pitch
});
const upper = [
  note("a", 0, 1, 72), note("b", 1, 1, 74), note("c", 2, 1, 76),
  note("d", 3, 1, 77), note("e", 4, 1, 76), note("f", 5, 1, 74),
  note("g", 6, 2, 72)
];
const lower = [note("pedal", 2, 4, 55), note("close", 6, 2, 60)];
const solo = stageNotationMelody(2, upper).copyBytes();
const duet = stageNotationMelody(2, upper, solo, false, lower).copyBytes();
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const archive = (await packageScore(duet, limits, "duet", "Two voices")).original.copyBytes();
const saved = (await openProject(archive, limits)).score.original.copyBytes();
assert.deepEqual(saved, duet);
const moved = stageNotationMelody(2, upper, saved, false, [note("pedal", 2, 4, 57), lower[1]]).copyBytes();
const window = bytes => readCoreNoteWindow(bytes, 0, 3840, 200000, 100000);
const melody = bytes => window(bytes).filter(n => n.trackId === "melody");
assert.deepEqual(melody(moved), melody(solo));
assert.deepEqual(window(moved).filter(n => n.trackId === "lower").map(n => n.pitch), [57, 60]);
if (process.argv[2]) writeFileSync(process.argv[2], saved, { flag: "wx" });
if (process.argv[3]) writeFileSync(process.argv[3], archive, { flag: "wx" });
console.log("Two voices: seven upper notes and two lower notes, one sustained across the barline.");
