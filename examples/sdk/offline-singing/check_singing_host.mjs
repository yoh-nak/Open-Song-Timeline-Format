// Standalone application. No Python SDK imports or engine paths from the score.
import assert from "node:assert/strict";
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { join } from "node:path";
import { singingHost, processEngine, readBlock } from "./singing_host.mjs";

const file = name => fileURLToPath(new URL(name,import.meta.url));
const python = process.argv[2];
assert.ok(python,"pass the Python executable as the first argument");
const score = readFileSync(file("duet.ostf"));
const lead = processEngine(python,["-B","-X","utf8",file("continuous.py"),"--singer","compact-unrounded"]);
const lower = processEngine(process.execPath,[file("harmonic.mjs")]);
const routes = (a,b) => singingHost(python,[["voice.lead",a],["voice.lower",b]]);
const host = routes(lead,lower);
const plan = await host.inspect(score);
assert.equal(plan.ready,true);
const [a,b] = plan.voices.map(v=>v.job);
assert.deepEqual(a.tempos,[{at:0,bpm:120},{at:1440,bpm:60}]);
assert.equal(a.units[0].text,"さ");
assert.equal(a.units[0].pronunciation,"サ");
assert.deepEqual(a.units[0].phonetics[0],{alphabet:"ipa",language:"ja",symbols:["s","a"]});
assert.equal(a.phonemes[0].resolvedNoteId,a.notes[0].id);
assert.equal(a.phonemes[0].startFrame,21000);
assert.equal(a.notes[0].startFrame,24000);
assert.deepEqual(a.pitchCurves[0].points.map(p=>[p.frame,p.value]),[[24000,0],[36000,50],[60000,100]]);
assert.equal(b.pitchCurves[0].interpolation,"step");
assert.equal(b.capabilities.timing.latencyFrames,256);
const output = await host.render(score,plan);
assert.deepEqual(output.pcm,{startFrame:21000,frameCount:39960,rateHz:48000,channels:1,format:"s16le"});
assert.deepEqual(output.stems.map(s=>s.pcm.frameCount),[39480,39960]);
for (const [i,engine] of [lead,lower].entries()) {
  const job = plan.voices[i].job;
  const direct = await engine(job);
  const raw = Buffer.from(direct.audio,"base64");
  const placed = raw.subarray(2*job.capabilities.timing.latencyFrames);
  const stem = output.stems[i];
  assert.equal(stem.requestId,job.requestId);
  assert.equal(stem.voiceId,job.voice.id);
  assert.equal(stem.pcm.startFrame,21000);
  assert.deepEqual(stem.audio,placed);
  assert.ok(placed.some(Boolean));
}
const [l,r] = output.stems;
assert.ok(l.audio.subarray(0,6000).some(Boolean));
assert.ok(!r.audio.subarray(0,6000).some(Boolean));
for (let n=0; n<output.audio.length; n+=2) {
  const left = n<l.audio.length ? l.audio.readInt16LE(n) : 0;
  assert.equal(output.audio.readInt16LE(n),Math.floor((left+r.audio.readInt16LE(n))/2));
}
const block = new Float32Array(257);
for (const at of [20888,23964,35999,60000,60900,60960]) {
  block.fill(1);
  const count = readBlock(output,at,block);
  assert.equal(count,Math.max(0,Math.min(60960,at+257)-Math.max(21000,at)));
  for (let i=0;i<block.length;i++) {
    const f=at+i-21000;
    assert.equal(block[i],f>=0 && f<39960 ? output.audio.readInt16LE(2*f)/32768 : 0);
  }
}
// Preflight and stale bindings must never invoke a render callback.
let calls=0;
const guarded = engine => async (message,signal) => {
  if (message.operation==="render") ++calls;
  return engine(message,signal);
};
const blocked = routes(guarded(lower),guarded(lower));
const failed = await blocked.inspect(score);
assert.equal(failed.ready,false);
assert.deepEqual(failed.voices[0].job.unsupported,[{eventId:"s.lead",alphabet:"ipa",symbol:"s"}]);
await assert.rejects(blocked.render(score,failed),/unsupported-phoneme/);
await assert.rejects(blocked.render(score,plan),/stale-plan/);
await assert.rejects(host.render(Buffer.concat([score,Buffer.from(" ")]),plan),/stale-plan/);
await assert.rejects(singingHost(python,[]).inspect(score),/missing route/);
assert.equal(calls,0);
for (const patch of [{requestId:"wrong"},{audio:"AA=="},{voiceId:"voice.lead"}]) {
  const corrupt = async (msg,signal) => {
    const reply = await lower(msg,signal);
    return msg.operation==="render" ? {...reply,...patch} : reply;
  };
  await assert.rejects(routes(lead,corrupt).render(score,plan),/invalid-exchange/);
}
if (process.argv[3]) {
  const folder = process.argv[3];
  mkdirSync(folder);
  writeFileSync(join(folder,"lead.s16le"),l.audio);
  writeFileSync(join(folder,"lower.s16le"),r.audio);
  const header = Buffer.alloc(44);
  header.write("RIFF"); header.writeUInt32LE(36+output.audio.length,4);
  header.write("WAVEfmt ",8); header.writeUInt32LE(16,16);
  header.writeUInt16LE(1,20); header.writeUInt16LE(1,22);
  header.writeUInt32LE(48000,24); header.writeUInt32LE(96000,28);
  header.writeUInt16LE(2,32); header.writeUInt16LE(16,34);
  header.write("data",36); header.writeUInt32LE(output.audio.length,40);
  writeFileSync(join(folder,"mix.wav"),Buffer.concat([header,output.audio]));
  writeFileSync(join(folder,"plan.json"),JSON.stringify(plan,null,2));
}
console.log(JSON.stringify({planId:plan.planId,pcm:output.pcm,engines:output.stems.map(s=>s.engineId)}));
