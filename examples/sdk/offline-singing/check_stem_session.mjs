import assert from "node:assert/strict";
import {existsSync,mkdirSync,readFileSync,readdirSync} from "node:fs";
import {execFileSync,spawnSync} from "node:child_process";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {singingHost,processEngine} from "./singing_host.mjs";
import {createStemSession} from "./export_stems.mjs";

const [python,exe,dir]=process.argv.slice(2);
const file=name=>fileURLToPath(new URL(name,import.meta.url));
const score=JSON.parse(readFileSync(file("mixed.ostf")));
const bytes=()=>Buffer.from(JSON.stringify(score));
const engine=processEngine(python,["-B","-X","utf8",file("continuous.py"),"--singer","extended"]);
const host=singingHost(python,[["voice.lead",engine],["voice.lower",engine]]);
let hold;
const session=createStemSession({...host,async refresh(...args) {
  const gate=hold;
  hold=null;
  const result=await host.refresh(...args);
  if (gate) { gate.ready(); await gate.wait; }
  return result;
}});
mkdirSync(dir);
let accepted={revision:0,planId:null,tracks:new Map()};
const start=name=>session.stage(bytes(),join(dir,name));
async function apply(name,modes,cold=true) {
  const folder=join(dir,name);
  const tx=await start(name);
  const m=tx.manifest;
  assert.equal(m.profile,"singing-stem-edit/1");
  assert.equal(m.baseRevision,accepted.revision);
  assert.equal(m.basePlanId,accepted.planId);
  assert.deepEqual(JSON.parse(readFileSync(join(folder,"stems.json"))),m);
  assert.deepEqual(m.stems.map(s=>s.update.mode),modes);
  const source=bytes();
  const reference=cold ? await host.render(source,await host.inspect(source)) : null;
  const tracks=new Map();
  let payload=0;
  for (const s of m.stems) {
    const old=accepted.tracks.get(s.voiceId);
    const {mode,previousRequestId,replacedFrames}=s.update;
    if (mode!=="full") assert.equal(old.id,previousRequestId);
    const chain=mode==="full" ? [] : [...old.chain];
    if (mode==="reused") {
      assert.equal(s.file,undefined);
      chain.push("-","-",s.pcmSha256);
    } else {
      const path=join(folder,s.file);
      const n=readFileSync(path).length-88;
      assert.equal(n,s.pcm.frameCount*2);
      if (mode==="partial") {
        assert.deepEqual([s.pcm.startFrame,s.pcm.startFrame+n/2],replacedFrames);
        assert.ok(n<s.targetPcm.frameCount*2);
      }
      payload+=n;
      chain.push(path,s.sha256,s.pcmSha256);
    }
    const raw=execFileSync(exe,chain,{windowsHide:true,maxBuffer:4*1024*1024});
    assert.equal(raw.length,s.targetPcm.frameCount*4);
    if (reference) {
      const stem=reference.stems.find(x=>x.voiceId===s.voiceId);
      assert.deepEqual(s.targetPcm,stem.pcm);
      for(let i=0;i<stem.pcm.frameCount;i++)
        assert.equal(raw.readFloatLE(4*i),stem.audio.readInt16LE(2*i)/32768);
    } else assert.deepEqual(raw,old.raw);
    tracks.set(s.voiceId,{id:s.requestId,chain,raw});
  }
  assert.equal(readdirSync(folder).length,1+modes.filter(x=>x!=="reused").length);
  tx.commit();
  accepted={revision:m.revision,planId:m.planId,tracks};
  assert.throws(()=>tx.commit(),/superseded/);
  console.log(name,m.revision,payload,modes);
}
await apply("initial",["full","full"]);
const pending=await start("pending");
let ready,release;
const waiting=new Promise(r=>ready=r);
hold={ready,wait:new Promise(r=>release=r)};
const late=start("late");
await waiting;
try {
  await apply("repeat",["reused","reused"],false);
  assert.throws(()=>pending.commit(),/superseded/);
} finally { release(); }
await assert.rejects(late,/superseded/);
assert.ok(!existsSync(join(dir,"late")));
score.tracks[1].clips[0].notes.at(-1).pitch+=2;
const failed=await start("failed");
const patch=failed.manifest.stems[1];
const path=join(dir,"failed",patch.file);
for (const [base,pin,digest] of [["voice.lead",patch.sha256,patch.pcmSha256],
    ["voice.lower","0".repeat(64),patch.pcmSha256],["voice.lower",patch.sha256,"0".repeat(64)]]) {
  const result=spawnSync(exe,[...accepted.tracks.get(base).chain,path,pin,digest],{windowsHide:true});
  assert.equal(result.status,1);
  assert.equal(result.stdout.length,0);
}
await apply("note",["reused","partial"]);
assert.throws(()=>failed.commit(),/superseded/);
score.lyrics.phrases[0].text="す ah sí 雨 y";
Object.assign(score.lyrics.units.at(-1),{text:"y",pronunciation:"i",phonetics:[{alphabet:"ipa",language:"fr",symbols:["i"]}]});
for (const track of score.tracks) track.clips[0].vocalPerformances[0].phonemeEvents.at(-1).symbol="i";
await apply("lyric",["partial","partial"]);
