// Verify the fixture in the song clock and in the WAV clock without the SDK.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {createHash} from "node:crypto";
import {reconstruct} from "./reconstruct_pitch.mjs";

const read = path => readFileSync(join(process.argv[2],path));
const json = path => JSON.parse(read(path));
const score=json("input.ostf"), review=json("edited/notation.json"), req=json("frames.json");
assert.equal(createHash("sha256").update(read("input.ostf")).digest("hex"),req.sourceSha256);
assert.equal(req.sourceSha256,review.sourceSha256);
assert.equal(req.rateHz,48000);
assert.deepEqual(score.timeline.tempoChanges,[{at:0,bpm:125},{at:3840,bpm:60}]);
assert.equal(score.ppq,960);
const frame=t=>Math.min(t,3840)*24+Math.max(0,t-3840)*50;
const one=(list,key,value)=>{
  const matches=list.filter(e=>e[key]===value);
  assert.equal(matches.length,1);
  return matches[0];
};
function match(actual,expected) {
  for (const [key,value] of Object.entries(expected)) assert.deepEqual(actual[key],value);
}
const offsets=json("offsets.json");
assert.deepEqual(review.frameEdits,{rateHz:48000,toleranceFrames:0,moves:offsets});
assert.equal(offsets.length,2);
for(const [i,move] of offsets.entries()) {
  match(move,req.moves[i]);
  assert.equal(frame(move.fromTick),move.fromFrame);
  assert.equal(frame(move.toTick),move.actualFrame);
  assert.equal(move.actualFrame-move.toFrame,0);
  assert.equal(move.toFrame-move.fromFrame,600);
}
const vowels=new Map([["p.lead.6","i"],["p.lead.9","ɯ"],["p.lead.14","ɯ"],["p.lead.16","i"]]);
for(const [index,track] of score.tracks.entries()) {
  const clip=track.clips[0],perf=clip.vocalPerformances[0];
  const report=json("edited/"+index+".report.json");
  const links=review.eventLinks[perf.voiceId];
  const rx=reconstruct({score,clip,perf,plan:report.pitchPlan,frame,one,match});
  assert.equal(links.length,41);
  for(const e of perf.phonemeEvents) {
    let startFrame=frame(clip.start+e.start),endFrame=frame(clip.start+e.start+e.duration);
    for(const m of req.moves) {
      if (m.voiceId!==perf.voiceId) continue;
      if (m.right===e.id) startFrame=m.toFrame;
      if (m.left===e.id) endFrame=m.toFrame;
    }
    const link=one(links,"eventId",e.id);
    match(link,{startFrame,endFrame,unitId:e.unitId,resolvedNoteId:e.noteId,
                requestedIPA:vowels.get(e.id)??(e.symbol==="M"?"ɯ":e.symbol)});
    rx.phone(link);
  }
}
const audio=["0","1","mix"].map(name=>{
  const wav=read("edited/"+name+".wav");
  assert.ok(wav.equals(read("fresh/"+name+".wav")));
  assert.equal(wav.readUInt32LE(24),48000);
  assert.equal(wav.length,44+249600*2);
  return wav.subarray(44);
});
const origin=frame(960);
for(let f=origin;f<origin+249600;f++){
  const [a,b,mix]=audio.map(w=>w.readInt16LE(2*(f-origin)));
  assert.equal(mix,Math.floor((a+b)/2));
}
console.log("two frame moves, 82 pitch links and 249600 mix frames PASS");
