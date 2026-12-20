// Offline 48 kHz host. PPQ governs editability, never the PCM placement clock.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { inspectPpq } from "./inspect_ppq.mjs";
import { choose, openVariants, selectCast } from "./receive_variants.mjs";

const hash = bytes => createHash("sha256").update(bytes).digest("hex");

export function wav(template, pcm) {
  const header = Buffer.from(template.subarray(0,44));
  header.writeUInt32LE(36+pcm.length,4);
  header.writeUInt32LE(pcm.length,40);
  return Buffer.concat([header,pcm]);
}

export function mixPcm(lead,lower) {
  assert.equal(lead.length,lower.length);
  const mix = Buffer.alloc(lead.length);
  for (let i=0;i<mix.length;i+=2)
    mix.writeInt16LE(Math.floor((lead.readInt16LE(i)+lower.readInt16LE(i))/2),i);
  return mix;
}

export function place(bundle, {targetPpq,origin,start,end,cast,policy,python}) {
  assert.ok([origin,start,end].every(Number.isSafeInteger) && start>=0 && start<end &&
            end-start<=30*48000,"expected a positive host window up to 30 seconds");
  assert.ok(["exact","allow-approximation"].includes(policy),"unknown IPA policy");
  const allow = policy==="allow-approximation";
  const preflight = inspectPpq(bundle,targetPpq);
  const selected = selectCast(bundle,cast,allow);
  const frameCount = end-start;
  const host = frame => {
    const result = frame+origin;
    assert.ok(Number.isSafeInteger(result),"host position overflow");
    return result;
  };
  const first = selected[0].job.pcm.startFrame;
  const stop = first+selected[0].raw.length/2;
  for (const v of selected) {
    assert.equal(v.job.pcm.rateHz,48000);
    assert.equal(v.job.pcm.startFrame,first);
    assert.equal(v.raw.length,2*(stop-first),"expected common placed stem lengths");
  }
  const left = Math.max(start,host(first)), right = Math.min(end,host(stop));
  const overlap = left<right ? {sourceStartFrame:left-origin,hostStartFrame:left,
    outputOffsetFrames:left-start,frameCount:right-left} : null;
  const chunks = overlap ? choose(bundle,cast,allow,python,[left-origin,right-origin]) : null;
  const files = new Map();
  const stems = selected.map((v,i)=>{
    const pcm = Buffer.alloc(2*frameCount);
    const {job} = v;
    if (overlap) {
      const data = chunks[i].wav.subarray(44);
      assert.equal(data.length,2*overlap.frameCount);
      data.copy(pcm,2*overlap.outputOffsetFrames);
    }
    const file = i===0 ? "lead.wav" : "lower.wav";
    const audio = wav(v.wav,pcm);
    files.set(file,audio);
    return {file,sha256:hash(audio),voiceId:job.voice.id,singer:v.singer,
      route:chunks ? chunks[i].info.route : "silence",
      source:chunks ? chunks[i].info : null,
      phonemes:job.phonemes.map(e=>({eventId:e.id,noteId:e.resolvedNoteId,
        hostStartFrame:host(e.startFrame),hostEndFrame:host(e.endFrame)})),
      pitchCurves:job.pitchCurves.map(c=>({id:c.id,noteId:c.targetNoteId,unit:c.unit,
        interpolation:c.interpolation,points:c.points.map(p=>({hostFrame:host(p.frame),value:p.value}))}))};
  });
  const [lead,lower] = files.values();
  const mix = mixPcm(lead.subarray(44),lower.subarray(44));
  const audio = wav(lead,mix);
  files.set("mix.wav",audio);
  return {files,report:{profile:"singing-placement/1",preflight,scoreOriginFrame:origin,
    output:{startFrame:start,frameCount,rateHz:48000,channels:1,format:"s16le"},
    overlap,stems,mix:{file:"mix.wav",divisor:2,sha256:hash(audio)}}};
}

if (process.argv[1]===fileURLToPath(import.meta.url)) {
  const [file,pin,out,ppq,o,a,b,lead,lower,policy,python] = process.argv.slice(2);
  assert.ok([12,13].includes(process.argv.length) && [ppq,o,a,b].every(x=>/^-?\d+$/.test(x)),
    "expected PACKAGE SHA256 DIRECTORY PPQ ORIGIN START END LEAD LOWER POLICY [PYTHON]");
  const bundle = await openVariants(readFileSync(file),pin);
  const {files,report} = place(bundle,{targetPpq:Number(ppq),origin:Number(o),start:Number(a),
    end:Number(b),cast:[lead,lower],policy,python});
  mkdirSync(out);
  for (const [name,data] of files) writeFileSync(join(out,name),data,{flag:"wx"});
  writeFileSync(join(out,"placement.json"),JSON.stringify({...report,packageSha256:pin},null,2)+"\n",{flag:"wx"});
}
