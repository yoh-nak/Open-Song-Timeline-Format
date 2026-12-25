// Read the example as a DAW would, with no SDK import.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {createHash} from "node:crypto";
import {reconstruct} from "./reconstruct_pitch.mjs";

const read = path => readFileSync(join(process.argv[2],path));
const json = path => JSON.parse(read(path));
const score=json("input.ostf"), review=json("review.json");
assert.equal(createHash("sha256").update(read("input.ostf")).digest("hex"),review.sourceSha256);
assert.match(review.reviewSha256,/^[0-9a-f]{64}$/);
function one(list,key,id) {
  const matches=list.filter(e=>e[key]===id);
  assert.equal(matches.length,1);
  return matches[0];
}
function match(actual,expected) {
  for (const [key,value] of Object.entries(expected)) assert.deepEqual(actual[key],value);
}
function frame(tick) {
  const changes=score.timeline.tempoChanges;
  let samples=0;
  for (const [i,t] of changes.entries()) {
    const end=Math.min(tick,changes[i+1]?.at ?? tick);
    samples+=Math.max(0,end-t.at)*48000*60/(score.ppq*t.bpm);
  }
  return Math.round(samples);
}
const origin=frame(960);
function pcm(folder,name) {
  const b=read(folder+"/"+name+".wav");
  assert.equal(b.toString("ascii",0,4),"RIFF");
  assert.equal(b.toString("ascii",36,40),"data");
  assert.equal(b.readUInt16LE(20),1);
  assert.equal(b.readUInt16LE(22),1);
  assert.equal(b.readUInt32LE(24),48000);
  assert.equal(b.readUInt16LE(34),16);
  assert.equal(b.readUInt32LE(40),249600*2);
  assert.equal(b.length,44+249600*2);
  return b.subarray(44);
}
const fresh=["0","1","mix"].map(name=>pcm("fresh",name));
for (const folder of ["joint","partial"]) {
  assert.deepEqual(json(folder+"/notation.json"),review);
  for (const [i,t] of score.tracks.entries()) {
    const report=json(folder+"/"+i+".report.json");
    const clip=t.clips[0], perf=clip.vocalPerformances[0];
    const edit=review.pitchEdit.voiceId===perf.voiceId ? review.pitchEdit : null;
    assert.deepEqual(report.singerBinding,review.singerBindings[perf.voiceId]);
    match(report.outputPcm,{startFrame:origin,frameCount:249600,rateHz:48000,channels:1,format:"s16le"});
    const receiver=reconstruct({score,clip,perf,plan:report.pitchPlan,edit,frame,one,match});
    const links=review.eventLinks[perf.voiceId];
    assert.equal(links.length,41);
    for (const e of perf.phonemeEvents) {
      const link=one(links,"eventId",e.id);
      match(link,{startFrame:frame(clip.start+e.start),endFrame:frame(clip.start+e.start+e.duration),
                  resolvedNoteId:e.noteId,unitId:e.unitId,symbol:e.symbol});
      receiver.phone(link);
    }
  }
  const [lead,lower,mix]=["0","1","mix"].map(name=>pcm(folder,name));
  assert.deepEqual([lead,lower,mix],fresh);
  for(let b=0;b<mix.length;b+=2) {
    assert.equal(mix.readInt16LE(b),Math.floor((lead.readInt16LE(b)+lower.readInt16LE(b))/2));
  }
}
const previous=pcm("restore","0"), current=fresh[0];
const {pointFrame,firstPhoneFrame}=review.pitchEdit;
assert.equal(pointFrame,frame(3840));
assert.equal(firstPhoneFrame,frame(3840-75));
const window=(b,start,end)=>b.subarray(2*(start-origin),2*(end-origin));
assert.ok(window(previous,origin,firstPhoneFrame).equals(window(current,origin,firstPhoneFrame)));
assert.ok(!window(previous,firstPhoneFrame,pointFrame).equals(window(current,firstPhoneFrame,pointFrame)));
assert.ok(!window(previous,pointFrame,pointFrame+600).equals(window(current,pointFrame,pointFrame+600)));
console.log("82 events x 2, 249600 mix frames x 2, pre-note and post-gate windows PASS");
