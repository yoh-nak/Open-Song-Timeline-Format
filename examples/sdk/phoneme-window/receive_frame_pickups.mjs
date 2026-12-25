// Fixed fixture clock: 25 samples/tick to 2700, then 50 samples/tick.
import {readFileSync} from "node:fs";
import {join} from "node:path";
import assert from "node:assert/strict";

const read = path => readFileSync(join(process.argv[2],path));
const json = path => JSON.parse(read(path));
const score = json("input.ostf");
assert.deepEqual(score.timeline.tempoChanges,[{at:0,bpm:120},{at:2700,bpm:60}]);
assert.equal(score.ppq,960);
const frame = t => Math.min(t,2700)*25+Math.max(0,t-2700)*50;
const origin=12000;
const gate=frame(2880);
const original=json("base/0.request.json");
for (const [name,first,release,onset,vowel] of [
  ["base",840,2640,2760,"i"],["intro",720,2640,2730,"i"],["rest",840,2460,2640,"a"]
]) {
  const job=json(name+"/0.request.json");
  assert.deepEqual(job.notes,original.notes);
  assert.deepEqual(job.pitchCurves,original.pitchCurves);
  assert.deepEqual(job.units,original.units);
  assert.deepEqual(job.pcm,original.pcm);
  assert.equal(job.pcm.startFrame,origin);
  const [s,u,prev,pickup,v]=job.phonemes;
  assert.equal(s.startFrame,frame(first));
  assert.equal(s.endFrame,frame(960));
  assert.equal(u.startFrame,s.endFrame);
  assert.equal(prev.endFrame,frame(release));
  assert.equal(pickup.startFrame,frame(onset));
  assert.equal(pickup.endFrame,gate);
  assert.equal(v.startFrame,gate);
  assert.equal(v.symbol,vowel);
  const b=read(name+"/0.wav");
  assert.equal(b.readUInt32LE(24),48000);
  assert.equal(b.readUInt32LE(40),208980*2);
  assert.equal(b.length,44+208980*2);
  const segment=(a,z)=>b.subarray(44+2*(a-origin),44+2*(z-origin));
  assert.ok(segment(origin,s.startFrame).every(x=>!x));
  assert.ok(segment(s.startFrame,s.startFrame+1).some(x=>x));
  assert.ok(segment(prev.endFrame,pickup.startFrame).every(x=>!x));
  assert.ok(segment(pickup.startFrame,pickup.startFrame+1).some(x=>x));
  assert.ok(segment(gate,gate+288).some(x=>x));
  if(name!=="base"){
    assert.ok(read(name+"/1.wav").equals(read("base/1.wav")));
    for(const file of ["0.wav","1.wav","mix.wav"])
      assert.ok(read(name+"/"+file).equals(read(name+"-fresh/"+file)));
  }
  console.log(name,"silent frames",pickup.startFrame-prev.endFrame,"pickup",pickup.startFrame,"vowel",gate);
}
