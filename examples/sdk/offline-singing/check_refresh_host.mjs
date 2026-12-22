// Exercise an edit chain through the host; compare every result with a cold render.
import assert from "node:assert/strict";
import {readFileSync,mkdirSync} from "node:fs";
import {execFileSync} from "node:child_process";
import {join} from "node:path";
import {fileURLToPath} from "node:url";
import {singingHost,processEngine} from "./singing_host.mjs";
import {exportStems} from "./export_stems.mjs";

const [python,exe,dir] = process.argv.slice(2);
const file = name=>fileURLToPath(new URL(name,import.meta.url));
const score = JSON.parse(readFileSync(file("mixed.ostf")));
const calls=[];
const engine = processEngine(python,["-B","-X","utf8",file("continuous.py"),"--singer","extended"]);
const route = (job,signal)=>{
  if (job.operation==="render") calls.push([job.voice.id,job.pcm.startFrame]);
  return engine(job,signal);
};
const routes = [["voice.lead",route],["voice.lower",route]];
const host = singingHost(python,routes);
const tracks = new Map();
mkdirSync(dir);
let prior;
async function edit(label,modes) {
  const source = Buffer.from(JSON.stringify(score));
  const plan = await host.inspect(source);
  assert.ok(plan.ready);
  calls.length=0;
  const next = await host.refresh(source,plan,prior);
  console.log(label,calls,next.stems.map(s=>[s.update.mode,s.update.replacedFrames,s.update.resumedAt]));
  assert.deepEqual(next.stems.map(s=>s.update.mode),modes);
  assert.equal(calls.length,modes.filter(m=>m!=="reused").length);
  const cold = await host.render(source,plan);
  assert.deepEqual(next.audio,cold.audio);
  const folder=join(dir,label);
  const manifest=exportStems(plan,next,folder);
  for (const [i,s] of next.stems.entries()) {
    assert.deepEqual(s.audio,cold.stems[i].audio);
    const entry=manifest.stems[i];
    assert.deepEqual(entry.update,s.update);
    const u=entry.update, id=s.voiceId;
    const start=s.pcm.startFrame, end=start+s.pcm.frameCount;
    const old=tracks.get(id);
    if (u.mode!=="full") assert.equal(u.previousRequestId,old.requestId);
    const samples=u.mode==="full" ? new Float32Array(s.pcm.frameCount) : old.samples;
    if (u.mode!=="reused") {
      const [a,b]=u.mode==="full" ? [start,end] : u.replacedFrames;
      assert.ok(start<=a && a<b && b<=end);
      if (u.mode==="partial") {
        assert.ok(u.resumedAt>start && u.resumedAt<=a);
        assert.equal(a-u.resumedAt,u.verifiedOverlapFrames);
      }
      const block=execFileSync(exe,[join(folder,entry.file),entry.sha256,a+":"+(b-a)],{windowsHide:true});
      assert.equal(block.readInt32LE(0),b-a);
      for(let f=a;f<b;f++) samples[f-start]=block.readFloatLE(4+4*(f-a));
    }
    for(let f=0;f<samples.length;f++)
      assert.equal(samples[f],cold.stems[i].audio.readInt16LE(2*f)/32768);
    tracks.set(id,{samples,requestId:s.requestId});
  }
  prior=next;
  return {source,plan};
}

const initial=await edit("initial",["full","full"]);
await assert.rejects(singingHost(python,routes).refresh(initial.source,initial.plan,prior),/unknown render snapshot/);
await assert.rejects(host.refresh(initial.source,initial.plan,{...prior}),/unknown render snapshot/);
prior.stems[0].audio.fill(0);
prior.audio.fill(0);
await edit("repeat",["reused","reused"]);
score.tracks[1].clips[0].notes.at(-1).pitch+=2;
await assert.rejects(host.refresh(Buffer.from(JSON.stringify(score)),initial.plan,prior),/stale-plan/);
await edit("note",["reused","partial"]);
score.lyrics.phrases[0].text="す ah sí 雨 y";
Object.assign(score.lyrics.units.at(-1),{text:"y",pronunciation:"i",phonetics:[{alphabet:"ipa",language:"fr",symbols:["i"]}]});
for (const t of score.tracks) t.clips[0].vocalPerformances[0].phonemeEvents.at(-1).symbol="i";
await edit("lyric",["partial","partial"]);
score.timeline.tempoChanges[0].bpm+=5;
await edit("tempo",["full","full"]);
