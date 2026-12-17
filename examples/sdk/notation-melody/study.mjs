// Run after compiling sdk/typescript. Pass a new .ostfp path to save the study.
import assert from "node:assert/strict";
import { writeFileSync } from "node:fs";
import { stageNotationMelody, packageScore, openProject, readCoreNoteWindow }
  from "../../../sdk/typescript/dist/core-entry.js";

const notes = [];
function play(id, eighth, length, pitches) {
  pitches.forEach((pitch, i) => notes.push({
    id: id + "-" + i, pitch, startTick: eighth * 240, endTickExclusive: (eighth + length) * 240
  }));
}

// Alternate short answers and sustained chords. Anticipate bars 3 and 7.
play("c", 0, 4, [60, 64, 67]);
play("answer", 4, 2, [72]);
play("step", 6, 2, [71]);
play("am", 8, 6, [60, 64, 69]);
play("f", 14, 6, [60, 65, 69]);
play("turn", 20, 2, [67]);
play("rise", 22, 2, [69]);
play("g7", 24, 6, [59, 62, 65, 67]);
play("em", 32, 4, [59, 64, 67]);
play("echo", 36, 2, [71]);
play("fall", 38, 2, [69]);
play("dm", 40, 6, [62, 65, 69]);
play("gsus", 46, 6, [60, 62, 67]);
play("g", 52, 4, [59, 62, 67]);
play("close", 56, 8, [60, 64, 67, 72]);

const score = stageNotationMelody(8, notes, undefined, true).copyBytes();
const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
const project = await packageScore(score, limits, "chord-study", "Eight bars");
const archive = project.original.copyBytes();
const reopened = (await openProject(archive, limits)).score.original.copyBytes();
assert.deepEqual(reopened, score);
assert.deepEqual(stageNotationMelody(8, notes, reopened, true).copyBytes(), score);
const playback = readCoreNoteWindow(reopened, 0, 15360, 200000, 100000);
assert.equal(playback.length, notes.length);
const { events, spans } = JSON.parse(new TextDecoder().decode(score)).notation;
const measure = new Map(events.map(e => [e.id, e.measureId]));
const across = spans.filter(s => measure.get(s.start.eventId) !== measure.get(s.end.eventId));
assert.equal(across.length, 6);
assert.equal(spans.length, 16); // Three 3-beat chords also split inside their bars (3 + 4 + 3 pitches).
if (process.argv[2]) writeFileSync(process.argv[2], archive, { flag: "wx" });
console.log("Eight bars:", notes.length, "playback notes, six ties across barlines");
