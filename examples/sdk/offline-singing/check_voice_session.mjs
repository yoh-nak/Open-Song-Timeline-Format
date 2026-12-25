import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from "node:fs";
import { join, resolve } from "node:path";
import { tmpdir } from "node:os";
import { fileURLToPath } from "node:url";
import { processEngine, singingHost } from "./singing_host.mjs";
import { voiceSession } from "./voice_session.mjs";

const file = name => fileURLToPath(new URL(name,import.meta.url));
const [python, native] = process.argv.slice(2);
assert.ok(python,"pass Python executable, optionally followed by native CLAP build folder");
const source = readFileSync(file("duet.ostf"));
const lead = "voice.lead", lower = "voice.lower";
const host = singingHost(python, [
  [lead,processEngine(python,["-B","-X","utf8",file("continuous.py"),"--singer","compact-unrounded"])],
  [lower,processEngine(process.execPath,[file("harmonic.mjs")])]
]);
let plan, output;
const observed = {
  inspect:async data => plan = await host.inspect(data),
  render:async (...args) => output = await host.render(...args)
};
const session = voiceSession();
const first = await session.prepare(observed,source);
assert.deepEqual([first.startFrame,first.frameCount],[21000,39960]);
assert.deepEqual(output.stems.map(s=>s.pcm.frameCount),[39480,39960]);
assert.deepEqual(first.voices.map(v=>v.engineId),["formants-compact-unrounded/1","harmonic/1"]);
assert.throws(()=>voiceSession().commit(first),/stale/);
session.commit(first);
assert.throws(()=>session.commit(first),/stale/);
const original = session.state(lead);
session.state(lead).fill(0);
assert.deepEqual(session.state(lead),original);

function verifyNative(id, state, stem) {
  const dir = mkdtempSync(join(tmpdir(),"ostf-session-"));
  try {
    const path = join(dir,"voice.state"), raw = join(dir,"out.f32");
    writeFileSync(path,state);
    execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),path,raw],{windowsHide:true});
    const received = readFileSync(raw);
    let offset = 0;
    const sample = i => i<0 || i>=stem.pcm.frameCount ? 0 : stem.audio.readInt16LE(2*i);
    for (const hz of [48000,44100,96000]) {
      const block = (start,count,playing=true) => {
        for (let i=start;i<start+count;i++) {
          const pos = i*48000;
          const at = Math.floor(pos/hz)-stem.pcm.startFrame;
          const rem = pos%hz;
          const expected = !playing || at<0 ? 0 :
            (sample(at)*(hz-rem)+sample(at+1)*rem)/(hz*32768);
          assert.ok(Math.abs(received.readFloatLE(offset)-expected)<=(hz===48000?0:1e-7));
          offset+=4;
        }
      };
      block(0,6*hz);
      block(2*hz,257);
      block(0,514,false);
      block(2*hz,17);
      block(hz/2,240);
    }
    assert.equal(offset,received.length);
    console.log(id,offset/4,"CLAP samples matched");
  } finally { rmSync(dir,{recursive:true,force:true}); }
}
for (const stem of output.stems) {
  const bytes = session.state(stem.voiceId);
  assert.equal(bytes.toString("ascii",0,8),"OSTFPCM1");
  assert.equal(bytes.readUInt32LE(8),48000);
  assert.equal(bytes.readUInt32LE(12),39960);
  assert.equal(bytes.readBigUInt64LE(16),21000n);
  assert.equal(bytes.length,24+2*39960);
  assert.deepEqual(bytes.subarray(24,24+stem.audio.length),stem.audio);
  assert.ok(bytes.subarray(24+stem.audio.length).every(x=>!x));
  if (native) verifyNative(stem.voiceId,bytes,stem);
}
const replay = {inspect:async()=>plan, render:async()=>output};
let release, entered;
const started = new Promise(r=>entered=r);
const slow = session.prepare({...replay,render:()=>new Promise(r=>{release=r;entered();})},source);
await started;
const edited = JSON.parse(source);
edited.tracks[0].clips[0].notes[0].pitch+=2;
edited.tracks[1].clips[0].notes[0].pitch-=2;
const next = await session.prepare(host,Buffer.from(JSON.stringify(edited)));
assert.deepEqual(session.state(lead),original);
const proposed = session.candidate(next);
assert.throws(()=>voiceSession().candidate(next),/stale/);
if (native && process.argv[4]==="--group") {
  const dir = mkdtempSync(join(tmpdir(),"ostf-group-"));
  try {
    for (const [name,id] of [["lead",lead],["lower",lower]]) {
      assert.notDeepEqual(session.state(id),proposed.get(id));
      writeFileSync(join(dir,"old-"+name),session.state(id));
      writeFileSync(join(dir,"new-"+name),proposed.get(id));
    }
    execFileSync(resolve(native,"host.exe"),[resolve(native,"voice.clap"),"--group",dir],
      {windowsHide:true,stdio:"inherit"});
  } finally { rmSync(dir,{recursive:true,force:true}); }
}
const expected = Buffer.from(proposed.get(lead));
proposed.get(lead).fill(0);
assert.deepEqual(session.state(lead),original);
session.commit(next);
assert.deepEqual(session.state(lead),expected);
assert.throws(()=>session.candidate(next),/stale/);
release(output);
await assert.rejects(slow,/stale/);
assert.notDeepEqual(session.state(lead),original);
const kept = session.state(lead);
const cancelled = await session.prepare(replay,source);
session.cancel();
assert.throws(()=>session.candidate(cancelled),/stale/);
assert.throws(()=>session.commit(cancelled),/stale/);
for (const corrupt of [
  m=>m.stems.pop(), m=>m.stems[1]=m.stems[0], m=>m.stems[1].requestId="wrong",
  m=>m.stems[0].engineId="wrong", m=>m.stems[0].pcm.startFrame++,
  m=>{m.stems[0].pcm.frameCount--;m.stems[0].audio=m.stems[0].audio.subarray(2);},
  m=>m.stems[1].pcm.startFrame--, m=>m.stems[1].audio=Buffer.alloc(0), m=>m.planId="wrong"
]) {
  const copy = {...output,stems:output.stems.map(s=>({...s,pcm:{...s.pcm}}))};
  corrupt(copy);
  await assert.rejects(session.prepare({...replay,render:async()=>copy},source),/wrong|invalid/);
  assert.deepEqual(session.state(lead),kept);
}
await assert.rejects(session.prepare({...replay,inspect:async()=>({...plan,ready:false})},source),
  e=>e.plan?.ready===false);
console.log("PASS 2 engines, edit, stale completion, cancellation, 9 malformed groups and blocked plan");
