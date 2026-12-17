import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { stageNotationMelody, readCoreNoteWindow } from "../../../sdk/typescript/dist/core-entry.js";

const blank = stageNotationMelody(2, []).copyBytes();
const held = { id: "held", startTick: 1440, endTickExclusive: 2400, pitch: 61 };
const pickup = { id: "pickup", startTick: 240, endTickExclusive: 480, pitch: 60 };
const first = stageNotationMelody(2, [held, pickup], blank).copyBytes();
const bytes = stageNotationMelody(2, [held], first).copyBytes();
const score = JSON.parse(new TextDecoder().decode(bytes));
const notes = score.notation.events.filter(e => e.kind === "note");
assert.deepEqual(notes.map(e => [e.measureId, e.offsetQuarter.numerator, e.value.type]),
  [["bar:0", 3, "quarter"], ["bar:1", 0, "quarter"]]);
assert.deepEqual(score.notation.spans.map(s => [s.kind, s.start.eventId, s.end.eventId]),
  [["tie", notes[0].id, notes[1].id]]);
assert.equal(notes[0].writtenPitch.alter.numerator, 1);
assert.deepEqual(readCoreNoteWindow(bytes, 0, 3840, 1048576, 100000).map(n => [n.id, n.startTick, n.endTick, n.pitch]),
  [["held", 1440, 2400, 61]]);
assert.deepEqual(stageNotationMelody(2, [], bytes).copyBytes(), blank);
assert.deepEqual(stageNotationMelody(2, [held], bytes).copyBytes(), bytes);
for (const bad of [[held, held], [held, { ...held, id: "overlap" }], [{ ...held, pitch: 128 }],
  [{ ...held, startTick: 1 }], [{ ...held, endTickExclusive: 4080 }]]) {
  assert.throws(() => stageNotationMelody(2, bad, bytes), error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
}
score.notation.title = "Manual";
assert.throws(() => stageNotationMelody(2, [], new TextEncoder().encode(JSON.stringify(score))),
  error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
if (process.argv[2]) {
  writeFileSync(process.argv[2], bytes, { flag: "wx" });
  assert.deepEqual(stageNotationMelody(2, [held], readFileSync(process.argv[2])).copyBytes(), bytes);
}
console.log("OK: two quarters, one tie, one playback note");

// Replace the held note with a C major triad, then lower its third.
const triad = [60, 64, 67].map((pitch, i) => ({ ...held, id: ["root", "third", "fifth"][i], pitch }));
const major = stageNotationMelody(2, triad, bytes, true).copyBytes();
const minor = triad.map(n => n.id === "third" ? { ...n, pitch: 63 } : n);
const changed = stageNotationMelody(2, minor, major, true).copyBytes();
assert.deepEqual(readCoreNoteWindow(changed, 0, 3840, 1048576, 100000).map(n => n.pitch), [60, 63, 67]);
if (process.argv[3]) writeFileSync(process.argv[3], major, { flag: "wx" });
console.log("OK: C major to C minor, three sustained pitches");
