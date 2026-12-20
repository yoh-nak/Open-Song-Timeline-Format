// Offline play order. A new host interval never inherits the last interval's state.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { openVariants } from "./receive_variants.mjs";
import { place, mixPcm, wav } from "./place_variants.mjs";

const hash = bytes => createHash("sha256").update(bytes).digest("hex");

function schedule(plan) {
  assert.deepEqual(Object.keys(plan).sort(),["origin","profile","rateHz","spans","targetPpq"]);
  assert.equal(plan.profile,"singing-transport/1");
  assert.equal(plan.rateHz,48000);
  assert.ok(Array.isArray(plan.spans) && plan.spans.length>=1 && plan.spans.length<=32);
  let offset = 0;
  return plan.spans.map((span,i)=>{
    assert.ok(Array.isArray(span) && span.length===2 && span.every(Number.isSafeInteger));
    const [start,end] = span;
    assert.ok(0<=start && start<end && end-start<=30*48000-offset,"invalid transport range");
    const entry = {hostStartFrame:start,hostEndFrame:end,outputStartFrame:offset,
      frameCount:end-start,jump:i>0 && plan.spans[i-1][1]!==start};
    offset += end-start;
    return entry;
  });
}

function smooth(pcm,boundary,count) {
  for (let i=0;i<count;i++) {
    const gain = (1-Math.cos(Math.PI*i/count))/2;
    for (const f of [boundary-1-i,boundary+i])
      pcm.writeInt16LE(Math.round(pcm.readInt16LE(2*f)*gain),2*f);
  }
}

export function transport(bundle,plan,{cast,policy,python,fadeFrames=0}) {
  const visits = schedule(plan);
  assert.ok(Number.isInteger(fadeFrames) && fadeFrames>=0 && fadeFrames<=480,"invalid fade");
  const frameCount = visits.at(-1).outputStartFrame+visits.at(-1).frameCount;
  const tracks = [Buffer.alloc(frameCount*2),Buffer.alloc(frameCount*2)];
  let preflight;
  for (const visit of visits) {
    const {files,report} = place(bundle,{targetPpq:plan.targetPpq,origin:plan.origin,cast,policy,python,
      start:visit.hostStartFrame,end:visit.hostEndFrame});
    preflight ??= report.preflight;
    visit.overlap = report.overlap;
    visit.stems = report.stems.map(({file,voiceId,singer,route,source},i)=>{
      files.get(file).copy(tracks[i],2*visit.outputStartFrame,44);
      return {voiceId,singer,route,source};
    });
  }
  // Limit each side to half of the continuous run, independent of block subdivision.
  const jumps = visits.filter(v=>v.jump);
  const boundaries = [0,...jumps.map(v=>v.outputStartFrame),frameCount];
  for (const [i,visit] of jumps.entries()) {
    const at = visit.outputStartFrame;
    const count = Math.min(fadeFrames,Math.floor((at-boundaries[i])/2),
      Math.floor((boundaries[i+2]-at)/2));
    visit.fadeFramesPerSide = count;
    for (const pcm of tracks) smooth(pcm,at,count);
  }
  const files = new Map();
  const outputs = [...tracks,mixPcm(...tracks)].map((pcm,i)=>{
    const file = ["lead.wav","lower.wav","mix.wav"][i];
    const audio = wav(bundle.voices[0][0].wav,pcm);
    files.set(file,audio);
    return {file,sha256:hash(audio)};
  });
  return {files,report:{profile:plan.profile,preflight,scoreOriginFrame:plan.origin,fadeFrames,
    output:{startFrame:0,frameCount,rateHz:48000,channels:1,format:"s16le"},outputs,visits}};
}

if (process.argv[1]===fileURLToPath(import.meta.url)) {
  const [file,pin,planFile,out,lead,lower,policy,fade,python] = process.argv.slice(2);
  assert.ok([10,11].includes(process.argv.length) && /^\d+$/.test(fade),
    "expected PACKAGE SHA256 PLAN DIRECTORY LEAD LOWER POLICY FADE_FRAMES [PYTHON]");
  const bytes = readFileSync(planFile);
  const bundle = await openVariants(readFileSync(file),pin);
  const {files,report} = transport(bundle,JSON.parse(bytes),{cast:[lead,lower],policy,python,fadeFrames:Number(fade)});
  mkdirSync(out);
  for (const [name,data] of files) writeFileSync(join(out,name),data,{flag:"wx"});
  writeFileSync(join(out,"transport.json"),JSON.stringify({...report,packageSha256:pin,planSha256:hash(bytes)},null,2)+"\n",{flag:"wx"});
}
