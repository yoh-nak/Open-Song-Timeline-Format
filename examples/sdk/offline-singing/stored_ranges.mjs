// Playback only. Trust the independently supplied archive pin, never an engine path.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdirSync,readFileSync,writeFileSync } from "node:fs";
import { join } from "node:path";
import { openVariants,selectCast } from "./receive_variants.mjs";
import { mixPcm,wav } from "./place_variants.mjs";

const [file,pin,lead,lower,policy,list,dest,...extra]=process.argv.slice(2);
assert.ok(dest && !extra.length,"expected OSTFP PIN LEAD LOWER POLICY RANGES.json DEST");
assert.ok(policy==="exact" || policy==="allow-approximation","invalid IPA policy");
const ranges=JSON.parse(readFileSync(list,"utf8"));
assert.ok(Array.isArray(ranges) && ranges.length>0,"expected nonempty selection list");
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
// Validate every interval before creating any output. Preserve order and duplicates.
for (const pair of ranges) {
  assert.ok(Array.isArray(pair) && pair.length===2 && pair.every(Number.isSafeInteger)
    && origin<=pair[0] && pair[0]<pair[1] && pair[1]<=limit,"invalid absolute frame range");
}
const digest=data=>createHash("sha256").update(data).digest("hex");
mkdirSync(dest);
for (const [i,[start,end]] of ranges.entries()) {
  const dir=join(dest,String(i));
  mkdirSync(dir);
  const audio=voices.map(v=>v.raw.subarray(2*(start-origin),2*(end-origin)));
  const stems=voices.map((v,k)=>{
    const name=k===0?"lead.wav":"lower.wav";
    writeFileSync(join(dir,name),wav(v.wav,audio[k]),{flag:"wx"});
    return {file:name,voiceId:v.job.voice.id,singer:v.singer,engineId:v.job.capabilities.engineId,
      approximations:v.changes,pcmSha256:digest(audio[k])};
  });
  const mix=mixPcm(...audio);
  writeFileSync(join(dir,"mix.wav"),wav(voices[0].wav,mix),{flag:"wx"});
  const report={route:"stored",packageSha256:pin,sourceSha256:bundle.transfer.scoreSha256,
    pcm:{...shape,startFrame:start,frameCount:end-start},tailFrames:Math.max(0,end-Math.max(start,bodyEnd)),
    policy,stems,mix:{file:"mix.wav",pcmSha256:digest(mix)}};
  writeFileSync(join(dir,"selection.json"),JSON.stringify(report,null,2)+"\n",{flag:"wx"});
}
