// Playback by default. Trust the independently supplied archive pin, never an engine path.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdirSync,readFileSync,writeFileSync } from "node:fs";
import { join } from "node:path";
import { scoreClock } from "./receive_transfer.mjs";
import { choose,openVariants,selectCast } from "./receive_variants.mjs";
import { mixPcm,wav } from "./place_variants.mjs";

const [file,pin,lead,lower,policy,list,dest,...extra]=process.argv.slice(2);
const fresh=extra.length===2 && extra[0]==="--require-fresh" && !!extra[1];
assert.ok(dest && (!extra.length || fresh),"expected OSTFP PIN LEAD LOWER POLICY RANGES.json DEST [--require-fresh PYTHON]");
assert.ok(policy==="exact" || policy==="allow-approximation","invalid IPA policy");
const selection=JSON.parse(readFileSync(list,"utf8"));

const bundle=await openVariants(readFileSync(file),pin);
const voices=selectCast(bundle,[lead,lower],policy==="allow-approximation");
const shape=voices[0].job.pcm;
const origin=shape.startFrame;
const bodyEnd=origin+shape.frameCount;
const limit=origin+voices[0].raw.length/2;
for (const v of voices) {
  assert.deepEqual(v.job.pcm,shape,"unaligned stem body");
  assert.equal(v.raw.length,2*(limit-origin),"unaligned stem tail");
}
// A tick range belongs to the score clock, never to the PCM release tail.
const ticks=!Array.isArray(selection);
let ranges=selection;
if (ticks) {
  assert.ok(selection && typeof selection==="object" && selection.unit==="tick"
    && selection.ppq===bundle.score.ppq && Array.isArray(selection.ranges)
    && Object.keys(selection).length===3,"expected tick ranges with score PPQ");
  const frame=scoreClock(bundle.score,bundle.transfer.profile);
  const gates=voices.flatMap(v=>[...v.job.notes,...v.job.phonemes]);
  const startTick=gates.reduce((a,g)=>Math.min(a,g.startTick??g.start_tick),Infinity);
  const endTick=gates.reduce((b,g)=>Math.max(b,g.endTick??g.end_tick),-Infinity);
  ranges=selection.ranges.map(pair=>{
    assert.ok(Array.isArray(pair) && pair.length===2 && pair.every(Number.isSafeInteger)
      && startTick<=pair[0] && pair[0]<pair[1] && pair[1]<=endTick,"invalid absolute tick range");
    const [a,b]=pair.map(frame);
    assert.ok(origin<=a && a<b && b<=bodyEnd,"empty or out-of-body tick selection");
    return [a,b];
  });
}
assert.ok(Array.isArray(ranges) && ranges.length>0,"expected nonempty selection list");
// Validate every interval before creating any output. Preserve order and duplicates.
for (const pair of ranges) {
  assert.ok(Array.isArray(pair) && pair.length===2 && pair.every(Number.isSafeInteger)
    && origin<=pair[0] && pair[0]<pair[1] && pair[1]<=limit,"invalid absolute frame range");
}
const digest=data=>createHash("sha256").update(data).digest("hex");

for (const [i,[start,end]] of ranges.entries()) {
  const dir=join(dest,String(i));
  const rendered=fresh ? choose(bundle,[lead,lower],policy==="allow-approximation",extra[1],[start,end]) : null;
  for (const {info} of rendered??[]) {
    assert.equal(info.route,"resynthesized",`range ${i} ${info.voice}: ${info.reason}`);
  }
  if (i===0) mkdirSync(dest);
  mkdirSync(dir);
  const audio=fresh ? rendered.map(r=>r.wav.subarray(44)) : voices.map(v=>v.raw.subarray(2*(start-origin),2*(end-origin)));
  const stems=voices.map((v,k)=>{
    const name=k===0?"lead.wav":"lower.wav";
    writeFileSync(join(dir,name),wav(v.wav,audio[k]),{flag:"wx"});
    // Clip only the diagnostic view. Approval still covers the entire voice.
    const selectionApproximations=v.changes
      .filter(g=>g.startFrame<end && start<g.endFrame)
      .map(g=>({...g,offsetFrames:Math.max(start,g.startFrame)-start,
        frameCount:Math.min(end,g.endFrame)-Math.max(start,g.startFrame)}));
    return {file:name,voiceId:v.job.voice.id,singer:v.singer,engineId:v.job.capabilities.engineId,
      approximations:v.changes,selectionApproximations,pcmSha256:digest(audio[k])};
  });
  const mix=mixPcm(...audio);
  writeFileSync(join(dir,"mix.wav"),wav(voices[0].wav,mix),{flag:"wx"});
  const report={route:fresh?"resynthesized":"stored",packageSha256:pin,sourceSha256:bundle.transfer.scoreSha256,
    pcm:{...shape,startFrame:start,frameCount:end-start},tailFrames:Math.max(0,end-Math.max(start,bodyEnd)),
    policy,stems,mix:{file:"mix.wav",pcmSha256:digest(mix)}};
  if (fresh) report.render=rendered.map(r=>r.info);
  if (ticks) report.ticks={ppq:selection.ppq,start:selection.ranges[i][0],end:selection.ranges[i][1]};
  writeFileSync(join(dir,"selection.json"),JSON.stringify(report,null,2)+"\n",{flag:"wx"});
}
