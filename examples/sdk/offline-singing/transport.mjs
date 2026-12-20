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

function gainAt(i,count) {
  return i>=count ? 1 : (1-Math.cos(Math.PI*i/count))/2;
}

function smooth(pcm,boundary,count) {
  for (let i=0;i<count;i++) {
    const gain = gainAt(i,count);
    for (const f of [boundary-1-i,boundary+i])
      pcm.writeInt16LE(Math.round(pcm.readInt16LE(2*f)*gain),2*f);
  }
}

// Measure each side separately, excluding the jump itself. Include the first
// untouched sample and quantize before computing the two-voice monitor mix.
function chooseWidth(tracks,at,limit) {
  function peaks(width) {
    const result = [];
    for (const direction of [-1,1]) {
      const maximum = [0,0,0];
      let previous;
      for (let i=0;i<=limit;i++) {
        const frame = direction===1 ? at+i : at-1-i;
        const gain = gainAt(i,width);
        const values = tracks.map(t=>Math.round(t.readInt16LE(frame*2)*gain));
        values.push(Math.floor((values[0]+values[1])/2));
        if (previous) values.forEach((v,j)=>{
          maximum[j] = Math.max(maximum[j],Math.abs(v-previous[j]));
        });
        previous = values;
      }
      result.push(...maximum);
    }
    return result;
  }
  const fixed = peaks(limit);
  const bounds = peaks(0).map((value,i)=>Math.max(value,fixed[i]));
  for (let k=2;k<8;k++) {
    const width = Math.ceil(limit*k/8);
    if (peaks(width).every((v,i)=>v<=bounds[i])) return width;
  }
  return limit;
}

export function transport(bundle,plan,{cast,policy,python,fadeFrames=0,adaptive=false}) {
  const visits = schedule(plan);
  assert.ok(Number.isInteger(fadeFrames) && fadeFrames>=0 && fadeFrames<=480,"invalid fade");
  assert.ok(typeof adaptive==="boolean" && (!adaptive || fadeFrames>0),"adaptive requires a positive fade");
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
    const limit = Math.min(fadeFrames,Math.floor((at-boundaries[i])/2),
      Math.floor((boundaries[i+2]-at)/2));
    // Keep the fixed envelope when adjacent windows could touch.
    const count = adaptive && at-boundaries[i]>2*limit && boundaries[i+2]-at>2*limit
      ? chooseWidth(tracks,at,limit) : limit;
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
    ...(adaptive ? {fadeMode:"adaptive"} : {}),
    output:{startFrame:0,frameCount,rateHz:48000,channels:1,format:"s16le"},outputs,visits}};
}

if (process.argv[1]===fileURLToPath(import.meta.url)) {
  const [file,pin,planFile,out,lead,lower,policy,fade,...args] = process.argv.slice(2);
  const adaptive = args[0]==="--adaptive";
  if (adaptive) args.shift();
  const [python] = args;
  assert.ok(args.length<=1 && !python?.startsWith("--") && /^\d+$/.test(fade),
    "expected PACKAGE SHA256 PLAN DIRECTORY LEAD LOWER POLICY FADE_FRAMES [--adaptive] [PYTHON]");
  const bytes = readFileSync(planFile);
  const bundle = await openVariants(readFileSync(file),pin);
  const {files,report} = transport(bundle,JSON.parse(bytes),{cast:[lead,lower],policy,python,fadeFrames:Number(fade),adaptive});
  mkdirSync(out);
  for (const [name,data] of files) writeFileSync(join(out,name),data,{flag:"wx"});
  writeFileSync(join(out,"transport.json"),JSON.stringify({...report,packageSha256:pin,planSha256:hash(bytes)},null,2)+"\n",{flag:"wx"});
}
