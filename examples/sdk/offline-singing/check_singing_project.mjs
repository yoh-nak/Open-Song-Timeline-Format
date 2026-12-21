// Fixture: python make_transfer.py FILE --mixed --fractional
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync,writeFileSync,mkdirSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { openSingingProject } from "./singing_project.mjs";
import { processEngine,readBlock } from "./singing_host.mjs";
import { openVariants,selectCast } from "./receive_variants.mjs";
import { wav } from "./place_variants.mjs";

const [file,pin,python,output] = process.argv.slice(2);
const archive = readFileSync(file);
const cast=["extended","compact"];
const policy="allow-approximation";
const original = await openVariants(archive,pin);
const reference = selectCast(original,cast,true);
const changed = Buffer.from(archive);
changed[100]^=1;
await assert.rejects(openSingingProject(changed,pin,cast,policy),/unconfirmed project/);
await assert.rejects(openSingingProject(archive,pin,cast),/IPA approval/);
await assert.rejects(openSingingProject(archive,pin,["missing","compact"],policy),/confirmed render/);
const project = await openSingingProject(archive,pin,cast,policy);
const plan=project.inspect();
assert.equal(plan.storedReady,true);
assert.deepEqual(plan.voices.map(v=>v.blocker),["missing-engine","missing-engine"]);
assert.deepEqual(plan.voices.map(v=>v.approximations.length),[0,4]);
assert.equal(plan.pcm.startFrame,19688);
assert.equal(plan.pcm.frameCount,148584);
const saved=await project.render();
assert.deepEqual(saved.stems.map(s=>s.route),["stored","stored"]);
for (const [i,s] of saved.stems.entries()) assert.deepEqual(s.audio,reference[i].raw);
for (let i=0;i<saved.audio.length;i+=2)
  assert.equal(saved.audio.readInt16LE(i),Math.floor((reference[0].raw.readInt16LE(i)+
    reference[1].raw.readInt16LE(i))/2));
await assert.rejects(project.render([],{requireFresh:true}),/missing-engine/);
await assert.rejects(project.render([],{range:[19687,19689]}),/invalid range/);
const range=[88400,112800];
const slice=await project.render([],{range});
const block=new Float32Array(257);
assert.equal(readBlock(slice,range[0]-12,block),245);
for(let i=0;i<block.length;i++)
  assert.equal(block[i],i<12 ? 0 : saved.audio.readInt16LE(2*(range[0]-19688+i-12))/32768);
plan.voices[0].job.phonemes.length=0;
slice.stems[0].audio.fill(0);
assert.deepEqual((await project.render()).stems[0].audio,reference[0].raw);
console.log("verified stored playback",saved.pcm);
if (output) {
  mkdirSync(output);
  writeFileSync(join(output,"stored.wav"),wav(reference[0].wav,saved.audio));
}
if (python) {
  const engine=fileURLToPath(new URL("./continuous.py",import.meta.url));
  const sha256=createHash("sha256").update(readFileSync(engine)).digest("hex");
  const routes=plan.voices.map(v=>[v.voiceId,{
    engine:{id:"continuous",version:"1",sha256},model:null,voicebank:null,
    call:processEngine(python,["-B","-X","utf8",engine,"--singer",v.singer])
  }]);
  assert.deepEqual(project.inspect(routes).voices.map(v=>v.blocker),[null,null]);
  const mixed=await project.render(routes.slice(0,1));
  assert.deepEqual(mixed.stems.map(s=>s.route),["resynthesized","stored"]);
  assert.deepEqual(mixed.audio,saved.audio);
  const full=await project.render(routes,{requireFresh:true});
  assert.ok(full.stems.every(s=>s.route==="resynthesized"));
  assert.deepEqual(full.audio,saved.audio);
  for (const span of [range,[167792,168272]]) {
    const fresh=await project.render(routes,{requireFresh:true,range:span});
    assert.ok(fresh.stems.every(s=>Number.isSafeInteger(s.resumedAt) && s.resumedAt<=span[0]));
    assert.deepEqual(fresh.audio,saved.audio.subarray(2*(span[0]-19688),2*(span[1]-19688)));
  }
  const [key,local]=routes[0];
  let calls=0;
  for (const [patch,expected] of [
    [{engine:{...local.engine,version:"2"}},"engine-mismatch"],
    [{engine:{...local.engine,sha256:"0".repeat(64)}},"engine-mismatch"],
    [{model:{id:"other"}},"model-unavailable"],
    [{voicebank:{id:"other"}},"voicebank-unavailable"]
  ]) {
    const candidate=[[key,{...local,...patch,call:()=>{++calls;}}]];
    const result=await project.render(candidate);
    assert.equal(result.stems[0].reason,expected);
    assert.deepEqual(result.audio,saved.audio);
  }
  assert.equal(calls,0);
  const caps=project.inspect().voices[0].job.capabilities;
  let cancelled=false;
  const hung=[[key,{...local,call:(msg,signal)=>{
    if (msg.operation==="capabilities") return caps;
    return new Promise(()=>signal.addEventListener("abort",()=>{ cancelled=true; }));
  }}]];
  const backup=await project.render(hung,{timeoutMs:50});
  assert.ok(cancelled);
  assert.equal(backup.stems[0].reason,"engine-timeout");
  assert.deepEqual(backup.audio,saved.audio);
  await assert.rejects(project.render(hung,{timeoutMs:0}),/invalid timeout/);
  const guard=[[key,{...local,call:msg=>{
    if (msg.operation==="render") ++calls;
    return caps;
  }}],[routes[1][0],{...routes[1][1],call:()=>caps}]];
  await assert.rejects(project.render(guard,{requireFresh:true}),/capability-mismatch/);
  assert.equal(calls,0);
  const corrupt=[[key,{...local,call:async msg=>{
    if (msg.operation==="capabilities") return caps;
    const reply=await local.call(msg);
    const raw=Buffer.from(reply.audio,"base64");
    raw[0]^=1;
    return {...reply,audio:raw.toString("base64")};
  }}],routes[1]];
  const fallback=await project.render(corrupt);
  assert.equal(fallback.stems[0].reason,"pcm-mismatch");
  assert.deepEqual(fallback.audio,saved.audio);
  await assert.rejects(project.render(corrupt,{requireFresh:true}),/pcm-mismatch/);
  console.log("verified mixed routes, exact regeneration, two windows and fallback");
}
