import assert from "node:assert/strict";
import {execFileSync} from "node:child_process";
import {existsSync,mkdirSync,readFileSync} from "node:fs";
import {dirname,join} from "node:path";
import {openVoiceArchive,localFontRoute} from "./voice_archive.mjs";
import {exportVoiceArchive} from "./export_stems.mjs";

const [file,pin,config,exe,root,python]=process.argv.slice(2);
const bytes=readFileSync(file);
const cast=JSON.parse(readFileSync(config));
const archive=await openVoiceArchive(bytes,pin,cast);
const info=archive.inspect();
assert.equal(info.storedReady,true);
assert.deepEqual(info.voices.map(v=>v.blocker),["missing-route","missing-route"]);
const range=[88400,112800];
const full=await archive.render();
assert.deepEqual(full.pcm,{startFrame:21000,frameCount:231480,rateHz:48000,format:"s16le",channels:1});
mkdirSync(root);
async function check(name,options,expected) {
  const dir=join(root,name);
  const m=await exportVoiceArchive(bytes,pin,[...cast].reverse(),dir,options);
  assert.deepEqual(m,JSON.parse(readFileSync(join(dir,"stems.json"))));
  assert.equal(m.packageSha256,pin);
  assert.deepEqual(m.stems.map(s=>s.route),expected);
  const [a,b]=options.range ?? [21000,252480];
  for (const [i,s] of m.stems.entries()) {
    assert.deepEqual(s.voiceSelection,cast[i].selection);
    const block=execFileSync(exe,[join(dir,s.file),s.sha256,(a-7)+":"+(b-a+18)],
                             {windowsHide:true,maxBuffer:2*1024*1024});
    assert.equal(block.readInt32LE(0),b-a);
    for(let f=a-7;f<b+11;f++) {
      const value=f<a || f>=b ? 0:full.stems[i].audio.readInt16LE(2*(f-21000))/32768;
      assert.equal(block.readFloatLE(4*(f-a+8)),value);
    }
  }
  console.log(name,a,b,m.stems.map(s=>[s.route,s.reason]));
  return m.stems.map(s=>s.sha256);
}
const stored=["stored","stored"];
await check("full",{},stored);
const subset=await check("range",{range},stored);
const corrupt=Buffer.from(bytes);
corrupt[100]^=1;
await assert.rejects(openVoiceArchive(corrupt,pin,cast),/unconfirmed project/);
for(const k of Object.keys(cast[0].selection)) {
  const wrong=structuredClone(cast);
  wrong[0].selection[k]+="x";
  await assert.rejects(openVoiceArchive(bytes,pin,wrong),/no confirmed render/);
}
await assert.rejects(archive.render([],{range:[20999,22000]}),/invalid range/);
await assert.rejects(archive.render([],{requireFresh:true}),/missing-route/);
if (python) {
  const routes=cast.map(a=>[a.voiceId,localFontRoute(python,a,dirname(config))]);
  const [id,local]=routes[0];
  const mismatch=[[id,{...local,engine:{...local.engine,version:"other"}}],routes[1]];
  await assert.rejects(archive.render(mismatch,{requireFresh:true}),/engine-mismatch/);
  const stale=await archive.render([mismatch[0]]);
  assert.equal(stale.stems[0].reason,"engine-mismatch");
  const missing=localFontRoute(python,{...cast[1],fontFile:"absent.ipa.json"},dirname(config));
  const one=[routes[0],[cast[1].voiceId,missing]];
  assert.equal(archive.inspect(one).voices[1].blocker,"missing-voice-font");
  await assert.rejects(archive.render(one,{requireFresh:true}),/missing-voice-font/);
  assert.deepEqual(await check("hybrid",{routes:one,range},["resynthesized","stored"]),subset);
  assert.deepEqual(await check("fresh",{routes,range,requireFresh:true},
                               ["resynthesized","resynthesized"]),subset);
  const broken=[[id,{...local,call:async job=>{
    const r=await local.call(job);
    if (job.operation==="render") r.audio="AAAA";
    return r;
  }}]];
  const fallback=await archive.render(broken,{range});
  assert.equal(fallback.stems[0].reason,"pcm-mismatch");
  assert.deepEqual(fallback.stems[0].audio,full.stems[0].audio.subarray(2*(range[0]-21000),2*(range[1]-21000)));
  const rejected=join(root,"rejected");
  await assert.rejects(exportVoiceArchive(bytes,pin,cast,rejected,{routes:[broken[0],routes[1]],requireFresh:true}),/pcm-mismatch/);
  assert.ok(!existsSync(rejected));
}
