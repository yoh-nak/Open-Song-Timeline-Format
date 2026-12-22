import assert from "node:assert/strict";
import {readFileSync,mkdirSync,writeFileSync} from "node:fs";
import {fileURLToPath} from "node:url";
import {join} from "node:path";
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {singingHost} from "./singing_host.mjs";
import {bindVoice,ipaFontRoutes} from "./bind_voice.mjs";
import {exportStems} from "./export_stems.mjs";

const [python,exe,dir]=process.argv.slice(2);
const here=fileURLToPath(new URL(".",import.meta.url));
const score=readFileSync(join(here,"mixed.ostf"));
const config=JSON.parse(readFileSync(join(here,"voice-assignments.json")));
const digest=b=>createHash("sha256").update(b).digest("hex");
mkdirSync(dir);
const routes=ipaFontRoutes(python,config,here);
const calls=[];
const host=singingHost(python,config.map(({voiceId})=>[voiceId,(job,signal)=>{
  if (job.operation==="render") calls.push(voiceId);
  return routes.get(voiceId)(job,signal);
}]));
const initial=await host.inspect(score);
assert.ok(initial.ready);
for (const [i,{job}] of initial.voices.entries()) {
  assert.deepEqual(job.capabilities.voiceSelection,config[i].selection);
  assert.equal(job.phonemes[0].startFrame,i===0 ? 21000 : 24000);
  assert.equal(job.notes[0].startFrame,24000);
  const units=new Map(job.units.map(u=>[u.id,u]));
  const ordered=[...new Set(job.phonemes.map(p=>p.unit_id))].map(id=>units.get(id));
  assert.deepEqual(ordered.map(u=>u.phonetics[0].language),["ja","en","es","zh","fr"]);
  assert.deepEqual(ordered.map(u=>u.text),["す","ah","sí","雨","est"]);
  assert.ok(job.pitchCurves.length);
}
function verify(name,plan,result) {
  const folder=join(dir,name);
  const manifest=exportStems(plan,result,folder);
  assert.deepEqual(JSON.parse(readFileSync(join(folder,"stems.json"))),manifest);
  for (const [i,s] of manifest.stems.entries()) {
    assert.deepEqual(s.voiceSelection,plan.voices[i].job.capabilities.voiceSelection);
    const raw=execFileSync(exe,[join(folder,s.file),s.sha256,s.pcm.startFrame+":"+s.pcm.frameCount],
                            {windowsHide:true,maxBuffer:4*1024*1024});
    assert.equal(raw.readInt32LE(0),s.pcm.frameCount);
    const audio=result.stems[i].audio;
    assert.ok(audio.some(Boolean));
    for(let f=0;f<s.pcm.frameCount;f++) assert.equal(raw.readFloatLE(4*f+4),audio.readInt16LE(2*f)/32768);
    console.log(name,s.voiceId,s.voiceSelection.singerId,s.update.mode,digest(audio).slice(0,12));
  }
}
const first=await host.refresh(score,initial);
verify("first",initial,first);
const tampered=structuredClone(initial);
tampered.voices[1].job.capabilities.voiceSelection.singerId="wrong";
assert.throws(()=>exportStems(tampered,first,join(dir,"wrong")),/voice-selection-mismatch/);
assert.throws(()=>ipaFontRoutes(python,[{...config[0],fontFile:"absent.json"}],dir),/missing-voice-font/);
const replacement={...config[0],voiceId:config[1].voiceId};
routes.set(replacement.voiceId,ipaFontRoutes(python,[replacement],here).get(replacement.voiceId));
calls.length=0;
await assert.rejects(host.refresh(score,initial,first),/stale-plan/);
assert.deepEqual(calls,[]);
const plan=await host.inspect(score);
const second=await host.refresh(score,plan,first);
assert.deepEqual(calls,["voice.lower"]);
assert.deepEqual(second.stems.map(s=>s.update.mode),["reused","full"]);
assert.deepEqual(first.stems[0].audio,second.stems[0].audio);
assert.notDeepEqual(first.stems[1].audio,second.stems[1].audio);
verify("changed",plan,second);
const cold=await host.render(score,plan);
assert.deepEqual(cold.audio,second.audio);
for(const [i,s] of cold.stems.entries()) assert.deepEqual(s.audio,second.stems[i].audio);
assert.throws(()=>bindVoice(config[0].selection,undefined),/missing-voice-route/);
assert.throws(()=>ipaFontRoutes(python,[config[0],config[0]],here),/invalid-voice-route/);
for(const patch of [{singerId:"unavailable"},{fontVersion:"2"},{fontSha256:"0".repeat(64)}]) {
  const entry={...config[0],selection:{...config[0].selection,...patch}};
  await assert.rejects(singingHost(python,ipaFontRoutes(python,[entry],here)).inspect(score),/voice-selection-mismatch/);
}
const limited=JSON.parse(readFileSync(join(here,config[0].fontFile)));
delete limited.vowelsHz["ɛ"];
const raw=Buffer.from(JSON.stringify(limited));
const fontFile=join(dir,"limited.json");
writeFileSync(fontFile,raw);
const entry={...config[0],fontFile,selection:{...config[0].selection,fontSha256:digest(raw)}};
const blocked=singingHost(python,ipaFontRoutes(python,[entry,config[1]],here));
const inspection=await blocked.inspect(score);
assert.equal(inspection.ready,false);
assert.deepEqual(inspection.voices[0].job.unsupported.map(x=>x.symbol),["ɛ"]);
await assert.rejects(blocked.render(score,inspection),/unsupported-phoneme/);
console.log("blocked unknown singer, wrong version, stale font and unsupported IPA");
