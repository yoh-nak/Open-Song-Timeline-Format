// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import {appendValidatedArrayMembers} from "../../../sdk/typescript/dist/json.js";
import {inspectEditionCore, readCoreNoteWindow} from "../../../sdk/typescript/dist/validation.js";

export function groupedPart(bytes, role, req, until, spans, roots, provider, limit, selectedIndices, gates, reserveEdges = false, infill = false) {
  const score = JSON.parse(Buffer.from(bytes));
  assert.equal(score.version, "6.0.0");
  for (const key of ["clipChoices", "takeGroups", "generation", "extensions"]) assert(!(key in score));
  const ti = score.tracks.findIndex(t => t.id === req.trackId);
  const track = score.tracks[ti];
  const ci = track.clips.findIndex(c => c.id === req.clipId);
  const clip = track.clips[ci];
  const at = req.startTick;
  assert.equal(track.trackType, role === "rhythm" ? "drum" : "melodic");
  assert(track.enabled !== false && clip.enabled !== false && (infill || !clip.notes.length));
  assert(clip.start <= at && clip.start + clip.duration >= until);
  readCoreNoteWindow(bytes, at, at, limit, bytes.length, track.id);
  let left = at, right = until;
  const ids = new Set();
  for (const t of score.tracks) for (const c of t.clips) for (const n of c.notes) {
    const start = c.start + n.start;
    if (t === track && start < until && start + n.duration > at) {
      if (infill && c === clip) {
        for (const g of gates) {
          assert(!g || at+g[0] >= start+n.duration || at+g[0]+g[1] <= start, "gate overlaps retained note");
        }
        ids.add(n.id);
        continue;
      }
      assert(reserveEdges && (start < at || start + n.duration > until));
      if (start < at) left = Math.max(left,start+n.duration);
      if (start+n.duration > until) right = Math.min(right,start);
      for (const gate of gates) {
        if (gate) assert(at+gate[0] >= start+n.duration || at+gate[0]+gate[1] <= start,
                         "gate overlaps sustained note");
      }
    }
    ids.add(n.id);
  }
  assert(left < right, "no room between sustained notes");
  if (infill) for (let i=1; i<=spans.length; i++) assert(!ids.has(req.id+".note."+i));
  let values;
  if (role === "rhythm") {
    const slots = [req.kickSlotId, req.snareSlotId, req.hatSlotId];
    const kits = score.drumKits.filter(k => k.id === track.drumKitId);
    assert.equal(kits.length, 1);
    assert.equal(new Set(slots).size, 3);
    assert(slots.every(s => kits[0].soundSlotIds.includes(s) && score.soundSlots.some(row => row.id === s)));
    values = spans.map((_, i) => slots[selectedIndices?.[i] ?? (i % 2)]);
  } else {
    const groupTriads = spans.map(([offset, length], i) => {
      const left = at + offset;
      const active = score.harmony.chords.filter(c => c.start < left + length && c.start + c.duration > left);
      assert.equal(active.length, 1);
      const chord = active[0];
      assert(chord.start <= left && chord.start + chord.duration >= left + length);
      assert(chord.intervals.every(Number.isInteger) && ["0,3,6","0,3,7","0,4,7","0,4,8"].includes(chord.intervals.join(",")));
      const pitch = roots.length ? req.rootPitch - roots[0] + roots[i] : req.rootPitch;
      return chord.intervals.map(x => pitch + x);
    });
    const indices = selectedIndices ?? (role === "bass" ? [0,2,0] :
      provider({beatsPerBar:spans.length, groupTriads}).pitchIndices);
    values = indices.slice(0, spans.length).map((index, i) => groupTriads[i][index]);
  }
  const notes = spans.map(([offset, duration], i) => {
    if (gates) {
      if (gates[i] === null) return null;
      [offset,duration] = gates[i];
    }
    const id = req.id + ".note." + (i+1);
    assert(!ids.has(id));
    const note = {id, start:at-clip.start+offset, duration};
    if (role === "rhythm") {
      if (!gates) note.duration = Math.max(1, Math.floor(score.ppq / 4));
      note.soundSlotId = values[i];
    } else note.pitch = values[i];
    note.velocity = req.velocity;
    return note;
  }).filter(Boolean);
  if (!notes.length) return {bytes,notes};
  const output = appendValidatedArrayMembers(bytes, ["tracks",ti,"clips",ci,"notes"], notes, limit);
  inspectEditionCore(output);
  return {bytes:output.copyBytes(), notes};
}
