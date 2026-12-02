import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const descriptors = [
  ["edit-note-velocity", "note-selection"], ["split-notes", "note-selection"], ["edit-scale", "harmony-range"],
];
const [mode] = process.argv.slice(2);
if (mode === "describe") {
  console.log(JSON.stringify({
    revisions: [1, 2],
    operations: descriptors.map(([operation, target]) => ({
      operation, target, requiredHostFeatures: ["edit-transaction"],
    })),
  }));
} else {
  const bytes = readFileSync(0);
  assert.ok(bytes.length <= 65536);
  const { revision, operation, target, input } = JSON.parse(bytes);
  assert.equal(revision, 1);
  assert.ok(descriptors.some(pair => pair[0] === operation && pair[1] === target));
  if (mode !== "decline") console.log(JSON.stringify(propose(operation, input)));
}

function propose(operation, input) {
  if (operation === "edit-scale") {
    assert.equal(input.chords[0].label, "Am");
    const scale = {
      id: "profile.scale", start: mode === "invalid" ? input.startTick - 1 : input.startTick,
      duration: input.endTick - input.startTick, tonic: { step: "A", alter: 0 },
      intervals: [0, 2, 3, 5, 7, 8, 10],
    };
    return mode === "conflict" ? [scale, { ...scale, id: "profile.overlap" }] : [scale];
  }
  // Exercise the contract with multiple selected notes and an unrelated note.
  assert.deepEqual(input.map(note => note.noteId), ["lite.note.2.1", "lite.note.2.2"]);
  const [note, next] = input;
  if (operation === "edit-note-velocity") {
    const changed = { noteId: note.noteId, before: note.before, after: note.before - 10 };
    if (mode === "noop") return [{ ...changed, after: note.before }];
    if (mode === "invalid") return [changed, { noteId: "unselected", before: 88, after: 40 }];
    if (mode === "conflict") return [changed, { noteId: next.noteId, before: next.before - 1, after: 40 }];
    return [changed];
  }
  if (mode === "noop") return [{ noteId: note.noteId, strokes: [] }];
  return [{ noteId: note.noteId, strokes: [
    { startTick: note.startTick, endTick: note.startTick + 480, velocity: 72 },
    { startTick: note.startTick + (mode === "conflict" ? 240 : 960), endTick: mode === "invalid" ? note.endTick + 1 : note.endTick, velocity: 88 },
  ] }];
}
