// SPDX-License-Identifier: MIT
// Independent receiving host. Its local selection and revision are trusted.
import {groupSpans} from "../../../sdk/grouped-meter/grouped-meter.mjs";
import {groupedPart} from "./grouped.mjs";
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {readFileSync} from "node:fs";
import {parseDraftToolProposalRequest} from "../../../sdk/typescript/dist/tool-negotiation.js";
import {generateHarmony, materializeHarmonyCandidate} from "../../../sdk/typescript/dist/music-generation.js";
import {generateMelody, materializeMelodyCandidate} from "../../../sdk/typescript/dist/melody-generation.js";
import {generateBass, materializeBassCandidate} from "../../../sdk/typescript/dist/bass-generation.js";
import {generateRhythm, materializeRhythmCandidate} from "../../../sdk/typescript/dist/rhythm-generation.js";

const digest = s => createHash("sha256").update(s).digest("hex");
const limit = 262144;
const pitches = {C:0,D:2,E:4,F:5,G:7,A:9,B:11};
const operations = {
  melody: [generateMelody, materializeMelodyCandidate],
  bass: [generateBass, materializeBassCandidate],
  rhythm: [generateRhythm, materializeRhythmCandidate],
};
const {source, revision, input, candidates} = JSON.parse(readFileSync(0));
const base = JSON.parse(source);
const end = row => row.start + row.duration;
function adjacent(track, tick, left) {
  const notes = track.clips.flatMap(c => c.notes.filter(n => c.start + (left ? end(n) : n.start) === tick));
  return notes.length === 1 ? notes[0].pitch : undefined;
}

async function review(candidate, expected) {
  const envelope = parseDraftToolProposalRequest(Buffer.from(JSON.stringify(candidate.request)));
  assert.deepEqual(envelope, {revision:1, operation:expected.groups ? "example.org/scoped-generation-v2" : "example.org/scoped-generation-v1",
    target:"core-selection", input:expected});
  const q = envelope.input;
  assert.equal(q.sha256, digest(source));
  assert.equal(q.revision, revision);
  assert.deepEqual(q.key, base.song.key);
  assert.deepEqual(q.chords, base.harmony.chords);
  assert.deepEqual(q.meters, base.timeline.meterChanges);
  assert.deepEqual(base.timeline.sections.filter(s => s.start < q.end && end(s) > q.start), [q.section]);
  assert(q.start >= q.section.start && q.end <= end(q.section));
  let bytes = Buffer.from(source), previous;
  const changes = [];
  const unused = new Set(Object.keys(q.groups ?? {}));
  if (q.parts[0] === "chords") {
    const req = {id:"h-"+q.start, startTick:q.start, key:q.key.tonic.step, mode:q.key.mode, seed:q.seed};
    const proposal = await generateHarmony(bytes, req, limit);
    assert.equal(end(proposal.chords.at(-1)), q.end);
    bytes = (await materializeHarmonyCandidate(bytes, req, proposal, limit)).output.copyBytes();
    changes.push({path:"/harmony/chords", start:q.start, end:q.end});
  } else {
    for (let at=q.start, i=0; at<q.end; i++) {
      const meter = q.meters.findLast(m => m.at <= at);
      const until = at + base.ppq * 4 * meter.numerator / meter.denominator;
      assert(until > at && until <= q.end && i < 32);
      const odd = (meter.numerator === 5 && meter.denominator === 4) ||
        (meter.numerator === 7 && meter.denominator === 8);
      assert.equal((at - meter.at) % (until - at), 0);
      assert(!q.meters.some(m => m.at > at && m.at < until));
      const spans = odd ? groupSpans(base.ppq, meter.numerator, meter.denominator, q.groups?.[at]) : null;
      if (odd) assert(unused.delete(String(at)));
      for (const role of q.parts) {
        const binding = q.roles[role];
        const track = base.tracks.find(t => t.id === binding.track);
        const clipId = binding.clips[at];
        const req = {id:"g-"+role+"-"+at, trackId:track.id, clipId, startTick:at,
          velocity:80+(q.seed+i)%24};
        let provider;
        if (role === "rhythm") {
          const [kickSlotId, snareSlotId, hatSlotId] = binding.slots;
          Object.assign(req, {kitId:track.drumKitId, kickSlotId, snareSlotId, hatSlotId});
        } else {
          const {root} = q.chords.find(c => c.start <= at && end(c) >= until);
          req.rootPitch = (role === "melody" ? 60 : 36) + (pitches[root.step]+root.alter+12)%12;
          if (role === "melody") {
            if (!i) previous = adjacent(track, at, true);
            const next = until === q.end ? adjacent(track, until, false) : undefined;
            provider = ctx => {
              const offset = pitches[q.key.tonic.step] + Number(q.key.mode === "minor");
              const pitchIndices = Array.from({length:ctx.beatsPerBar ?? 4}, (_, k) => (q.seed+offset+i+k)%3);
              for (const [k, pitch] of [[0, previous], [pitchIndices.length-1, next]]) {
                if (pitch === undefined) continue;
                const distances = ctx.chordPitches.map(p => Math.abs(p-pitch));
                pitchIndices[k] = distances.indexOf(Math.min(...distances));
              }
              return {engineId:"example.scoped", engineVersion:"1", pitchIndices};
            };
          }
        }
        let result;
        if (spans) {
          result = groupedPart(bytes, role, req, until, spans, provider, limit);
          bytes = result.bytes;
        } else {
          const [generate, materialize] = operations[role];
          result = await generate(bytes, req, limit, provider);
          bytes = (await materialize(bytes, req, result, limit)).output.copyBytes();
        }
        if (role === "melody") previous = result.notes.at(-1).pitch;
        changes.push({track:track.id, clip:clipId, role, start:at, end:until});
      }
      at = until;
    }
  }
  assert.equal(unused.size, 0);
  assert.deepEqual(candidate.changes, changes);
  assert.equal(digest(candidate.score), candidate.resultSha256);
  assert.equal(digest(bytes), candidate.resultSha256);
  return Object.freeze({score:candidate.score, hash:candidate.resultSha256, revision:q.revision, base:q.sha256});
}

let current = {score:source, revision}, undo;
function apply(chosen) {
  assert.equal(current.revision, chosen.revision);
  assert.equal(digest(current.score), chosen.base);
  undo = current;
  current = {score:chosen.score, revision:revision+"-applied"};
}
function revert() {
  assert(undo && current.revision === revision+"-applied");
  current = {score:undo.score, revision:revision+"-undone"};
  undo = undefined;
}
const a = await review(candidates[0], input);
const b = await review(candidates[1], {...input, seed:input.seed + 1});
assert.notEqual(a.hash, b.hash);
await assert.rejects(review({...candidates[0], score:source, resultSha256:digest(source)}, input));
assert.equal(current.score, source);
apply(b);
assert.equal(digest(current.score), b.hash);
assert.throws(() => apply(a));
revert();
assert.equal(current.score, source);
assert.throws(() => apply(b));
assert.throws(revert);
console.log(input.parts.join("+"), a.hash.slice(0, 12), b.hash.slice(0, 12), "B applied and undone");
