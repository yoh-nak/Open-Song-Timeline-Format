// Independent receiver for the two-tempo, gate-linear delayed-attack fixture.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {join} from "node:path";

const read = name => readFileSync(join(process.argv[2], name));
const json = name => JSON.parse(read(name));
const score = json("xsampa.ostf");
const [move] = json("move.json").moves;
const tempo = score.timeline.tempoChanges;
function frame(tick) {
  let samples = 0;
  for (const [i, t] of tempo.entries()) {
    const end = Math.min(tick, tempo[i+1]?.at ?? tick);
    samples += Math.max(0, end-t.at)*48000*60/(score.ppq*t.bpm);
  }
  return Math.round(samples);
}

for (const name of ["xsampa", "edited"]) {
  const log = json(name+"/notation.json");
  let count = 0;
  for (const [i, track] of score.tracks.entries()) {
    const [clip] = track.clips;
    const [perf] = clip.vocalPerformances;
    const links = log.eventLinks[perf.voiceId];
    assert.equal(links.length, perf.phonemeEvents.length);
    const pcm = log.outputByVoice[perf.voiceId];
    const wav = read(name+"/"+i+".wav");
    assert.equal(wav.toString("ascii",36,40), "data");
    assert.equal(wav.readUInt32LE(24), 48000);
    assert.equal(wav.readUInt32LE(40), 2*pcm.frameCount);
    assert.equal(wav.length, 44+2*pcm.frameCount);
    assert.equal(pcm.startFrame, frame(clip.start+perf.phonemeEvents[0].start));
    for (const e of perf.phonemeEvents) {
      const link = links.find(l => l.eventId === e.id);
      const note = clip.notes.find(n => n.id === e.noteId);
      const gate = frame(clip.start+note.start);
      let start = clip.start+e.start, end = start+e.duration;
      if (name === "edited" && perf.voiceId === move.voiceId) {
        if (e.id === move.left) end = move.toTick;
        if (e.id === move.right) start = move.toTick;
      }
      assert.equal(link.requestedIPA, e.symbol === "M" ? "ɯ" : e.symbol);
      assert.equal(link.resolvedNoteId, note.id);
      assert.equal(link.unitId, e.unitId);
      assert.equal(link.startFrame, frame(start));
      assert.equal(link.endFrame, frame(end));
      assert.equal(link.noteOffsetFrames, frame(start)-gate);
      const curve = perf.pitchCurves.find(c => c.targetNoteId === note.id);
      assert.equal(curve.interpolation, "linear");
      const [a,b] = curve.points;
      const x = frame(clip.start+a.at), y = frame(clip.start+b.at);
      const cents = f => a.value+(b.value-a.value)*(f-x)/(y-x);
      const first = Math.max(gate, frame(start)), stop = frame(end);
      assert.equal(link.scorePitchSegments.length, 1);
      const [segment] = link.scorePitchSegments;
      assert.equal(segment.startFrame, first);
      assert.equal(segment.endFrame, stop);
      assert.ok(Math.abs(segment.firstCents-cents(first)) < 1e-9);
      assert.ok(Math.abs(segment.lastCents-cents(stop-1)) < 1e-9);
      count++;
    }
  }
  assert.equal(count, 16);
  console.log(name, count, "timed pitch segments PASS");
}
