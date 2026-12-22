import assert from "node:assert/strict";
import {readFileSync,writeFileSync,unlinkSync} from "node:fs";
import {spawnSync} from "node:child_process";
import {fileURLToPath} from "node:url";
import {join} from "node:path";
import {createHash} from "node:crypto";
import {singingHost,processEngine,readBlock} from "./singing_host.mjs";
import {exportStems} from "./export_stems.mjs";

const [python,exe,dir] = process.argv.slice(2);
const file = name=>fileURLToPath(new URL(name,import.meta.url));
const host = singingHost(python,[
  ["voice.lead",processEngine(python,["-B","-X","utf8",file("continuous.py"),"--singer","compact-unrounded"])],
  ["voice.lower",processEngine(process.execPath,[file("harmonic.mjs")])]
]);
const score = readFileSync(file("duet.ostf"));
const plan = await host.inspect(score);
assert.equal(plan.ready,true);
const [a,b] = plan.voices.map(v=>v.job);
assert.deepEqual(a.tempos,[{at:0,bpm:120},{at:1440,bpm:60}]);
assert.equal(a.phonemes[0].startFrame,21000);
assert.equal(a.notes[0].startFrame,24000);
assert.equal(b.capabilities.timing.latencyFrames,256);
const output = await host.render(score,plan);
const [first,second] = output.stems;
assert.ok(first.audio.subarray(0,6000).some(Boolean));
assert.ok(!second.audio.subarray(0,6000).some(Boolean));
assert.deepEqual(output.stems.map(s=>s.pcm.frameCount),[39480,39960]);
assert.throws(()=>exportStems(plan,{...output,planId:"old"},dir),/stale/);
for (const patch of [{engineId:"other"},{pcm:{...first.pcm,startFrame:21001}},{requestId:"old"},{pcm:{...first.pcm,rateHz:44100}},
                     {audio:first.audio.subarray(2)},{pcm:{...first.pcm,startFrame:0.25}}])
  assert.throws(()=>exportStems(plan,{...output,stems:[{...first,...patch},second]},dir),/binding|PCM/);
const manifest = exportStems(plan,{...output,stems:[second,first]},dir);
assert.deepEqual(JSON.parse(readFileSync(join(dir,"stems.json"))),manifest);
const spans = [[60960,128],[20999,2],[36000,0],[21000,1],[-128,256],[60000,1200],[23999,257],[35999,511],[21000,39960]];
for (let at=20900;at<61000;at+=257) spans.push([at,257]);
for (const entry of manifest.stems) {
  const stem = output.stems.find(s=>s.voiceId===entry.voiceId);
  const path = join(dir,entry.file);
  const invoke = (path,pin)=>spawnSync(exe,[path,pin,...spans.map(s=>s.join(":"))],{windowsHide:true});
  const result = invoke(path,entry.sha256);
  assert.equal(result.status,0,result.stderr?.toString());
  let p=0;
  for (const [at,n] of spans) {
    const target = new Float32Array(n);
    assert.equal(result.stdout.readInt32LE(p),readBlock(stem,at,target));
    p+=4;
    for (const sample of target) {
      assert.equal(result.stdout.readFloatLE(p),sample);
      p+=4;
    }
  }
  assert.equal(p,result.stdout.length);
  const swapped = invoke(path,manifest.stems.find(s=>s!==entry).sha256);
  assert.equal(swapped.status,1);
  assert.equal(swapped.stdout.length,0);
  const bytes = readFileSync(path);
  assert.equal(bytes.toString("hex",24,56),plan.sourceSha256);
  assert.equal(bytes.toString("hex",56,88),plan.planId);
  assert.deepEqual(bytes.subarray(88),stem.audio);
  const damaged = bytes.subarray(0,bytes.length-2);
  const broken = path+".truncated";
  writeFileSync(broken,damaged,{flag:"wx"});
  try {
    const invalid = invoke(broken,createHash("sha256").update(damaged).digest("hex"));
    assert.equal(invalid.status,1);
    assert.equal(invalid.stdout.length,0);
  } finally { unlinkSync(broken); }
  console.log(entry.voiceId,entry.pcm,spans.length,"blocks");
}
