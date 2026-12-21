// Explicit per-voice selection for the mixed.ostf reference project.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { readTransfer } from "./receive_transfer.mjs";

const hash = data => createHash("sha256").update(data).digest("hex");
const engine = fileURLToPath(new URL("./continuous.py", import.meta.url));
const names = ["extended", "compact"];
const languages = ["ja", "en", "es", "zh", "fr"];
const rules = JSON.parse(readFileSync(new URL("./compact.json", import.meta.url))).engines;

function project(j, variant) {
  const {singer, capabilities:c, decisions} = variant;
  assert.ok(names.includes(singer));
  assert.equal(c.engineId, "formants-"+singer+"/1");
  assert.equal(c.protocol, "offline-singing/0.2");
  assert.equal(c.operation, "capabilities");
  assert.deepEqual(c.timing, {latencyFrames:0, lookaheadFrames:1440, tailFrames:480});
  assert.equal(decisions.length, j.phonemes.length);
  const phonemes = j.phonemes.map((e,i) => {
    const unit = j.units.find(u => u.id === e.unit_id);
    const [p] = unit.phonetics;
    assert.equal(unit.phonetics.length, 1);
    assert.ok(languages.includes(p.language) && p.alphabet === "ipa" &&
      e.alphabet === "ipa" && e.namespace === null && p.symbols.includes(e.symbol));
    const native = c.supportedIPA.includes(e.symbol);
    const rule = rules[c.engineId]?.find(r => r.language === p.language && r.from === e.symbol);
    const requested = native ? e.symbol : rule?.to;
    assert.ok(requested && c.supportedIPA.includes(requested), "unavailable pronunciation");
    assert.deepEqual(decisions[i], {eventId:e.id, unitId:e.unit_id, noteId:e.resolvedNoteId,
      language:p.language, alphabet:e.alphabet, source:e.symbol, requested,
      action:native ? "native" : "approximation", startFrame:e.startFrame, endFrame:e.endFrame});
    return {...e, symbol:requested};
  });
  const job = {...j, protocol:c.protocol, operation:"render", capabilities:c, unsupported:[], phonemes};
  job.requestId = hash(JSON.stringify({...job, requestId:undefined}));
  return job;
}

export async function openVariants(bytes, pin) {
  const {transfer, stem, score} = await readTransfer(bytes, pin, "singing-transfer/2");
  assert.deepEqual(transfer.voices.map(v => v.request.voice.id), ["voice.lead","voice.lower"]);
  const voices = transfer.voices.map(({request:j, renders}) => {
    assert.deepEqual(renders.map(r => r.singer), names);
    return renders.map(r => {
      const job = project(j,r);
      const audio = stem(j,r,j.voice.id+"."+r.singer,r.capabilities.timing.tailFrames);
      return {job, ...audio, resumeIndex:r.resumeIndex, singer:r.singer,
              changes:r.decisions.filter(d => d.action === "approximation")};
    });
  });
  return {transfer, voices, score};
}

export function context(v, start, end, engineHash) {
  const {job, resumeIndex:index} = v;
  if (index === undefined) return job; // Original v2 packages need a whole render.
  const caps = job.capabilities;
  assert.equal(caps.range.mode,"bounded-lookahead/1");
  assert.equal(caps.range.stateFormat,"formant-state-le/1");
  assert.equal(index.points.length,job.phonemes.length);
  const rows = index.points.map((p,i) => {
    const e = job.phonemes[i];
    assert.deepEqual(Object.keys(p).sort(),["eventId","frame","state"]);
    assert.equal(p.eventId,e.id);
    assert.equal(p.frame,e.startFrame);
    assert.ok(typeof p.state==="string" && p.state.length>0 && p.state.length<=65536);
    assert.equal(Buffer.from(p.state,"base64").toString("base64"),p.state);
    return [p.eventId,p.frame,p.state];
  });
  const key = job.voice.id+"."+v.singer;
  assert.equal(index.sha256,hash(JSON.stringify([job.sourceSha256,engineHash,key,hash(v.raw),
    caps.engineId,caps.range.stateFormat,rows])), "stale resume index");
  const i = index.points.findLastIndex(p => p.frame <= start);
  const left = i < 0 ? job.pcm.startFrame : index.points[i].frame;
  const limit = job.pcm.startFrame+job.pcm.frameCount;
  const through = Math.min(limit,end+caps.timing.lookaheadFrames);
  // Keep whole events. A window entirely in the initial silence still needs
  // a valid first event, and a window in the tail needs the last voiced gate.
  const first = Math.max(0,i);
  const last = Math.max(first,job.phonemes.findLastIndex(e => e.startFrame < through));
  const phonemes = job.phonemes.slice(first,last+1);
  const right = Math.max(through,phonemes.at(-1).endFrame);
  const request = {...job,phonemes,pcm:{...job.pcm,startFrame:left,frameCount:right-left}};
  if (i>=0) request.resume = index.points[i];
  request.requestId = hash(JSON.stringify({...request,requestId:undefined}));
  return request;
}

function reproduce(python, singer, job) {
  // Never execute a command or read a model path supplied by the archive.
  const call = message => JSON.parse(execFileSync(python, ["-X","utf8",engine,"--singer",singer],
    {input:JSON.stringify(message), timeout:30000, maxBuffer:4_000_000}));
  const caps = call({protocol:job.protocol, operation:"capabilities"});
  assert.deepEqual(caps, job.capabilities);
  return checkedPcm(job,call(job));
}

export function checkedPcm(job,result) {
  const caps = job.capabilities;
  for (const key of ["protocol","requestId","pcm"]) assert.deepEqual(result[key],job[key]);
  for (const key of ["engineId","supportedIPA","timing"]) assert.deepEqual(result[key],caps[key]);
  assert.equal(result.voiceId,job.voice.id);
  assert.deepEqual(result.diagnostics,[]);
  assert.equal(typeof result.audio,"string");
  const pcm = Buffer.from(result.audio,"base64");
  assert.equal(pcm.toString("base64"),result.audio);
  assert.equal(pcm.length,2*(job.pcm.frameCount+caps.timing.tailFrames));
  if (job.resume) assert.deepEqual(result.checkpoints[0],job.resume);
  return pcm;
}

export function selectCast(bundle, cast, allowApproximation) {
  assert.equal(cast.length, bundle.voices.length);
  return bundle.voices.map((variants,i) => {
    const v = variants.find(x => x.singer === cast[i]);
    assert.ok(v, "no confirmed render for this singer");
    if (v.changes.length && !allowApproximation)
      throw new Error("IPA approval required: "+JSON.stringify(v.changes));
    return v;
  });
}

export function choose(bundle, cast, allowApproximation, python, range) {
  const selected = selectCast(bundle,cast,allowApproximation);
  const t = bundle.transfer;
  return selected.map(v => {
    const origin = v.job.pcm.startFrame, stop = origin+v.raw.length/2;
    const [start,end] = range ?? [origin,stop];
    assert.ok((range === undefined || range.length===2) && Number.isSafeInteger(start) &&
      Number.isSafeInteger(end) && origin<=start && start<end && end<=stop,"invalid frame range");
    const stored = v.raw.subarray(2*(start-origin),2*(end-origin));
    const info = {voice:v.job.voice.id, singer:v.singer, startFrame:start,
                  frameCount:end-start, approximations:v.changes};
    const header = Buffer.from(v.wav.subarray(0,44));
    header.writeUInt32LE(36+stored.length,4);
    header.writeUInt32LE(stored.length,40);
    try {
      if (!python) throw new Error("offline playback");
      if (t.model !== null || t.voicebank !== null) throw new Error("missing model or voicebank");
      assert.deepEqual(t.engine,{id:"continuous",version:"1",sha256:hash(readFileSync(engine))});
      const job = range ? context(v,start,end,t.engine.sha256) : v.job;
      const offset = 2*(start-job.pcm.startFrame);
      const pcm = reproduce(python,v.singer,job).subarray(offset,offset+stored.length);
      assert.ok(pcm.equals(stored), "PCM mismatch");
      return {info:{...info, route:"resynthesized", contextPcm:job.pcm,
                    resumedAt:job.resume?.frame ?? null}, wav:Buffer.concat([header,pcm])};
    } catch (error) {
      return {info:{...info, route:"stored", reason:error.message}, wav:Buffer.concat([header,stored])};
    }
  });
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [file,pin,prefix,lead,lower,policy,...args] = process.argv.slice(2);
  let range;
  if (args[0] === "--frames") {
    assert.ok(args.length>=3 && args.slice(1,3).every(n => /^\d+$/.test(n)), "expected START END");
    range = args.splice(0,3).slice(1).map(Number);
  }
  assert.ok(args.length<=1,"unexpected arguments");
  const [python] = args;
  assert.ok(["exact","allow-approximation"].includes(policy));
  const bundle = await openVariants(readFileSync(file),pin);
  const result = choose(bundle,[lead,lower],policy==="allow-approximation",python,range);
  for (const [i,r] of result.entries()) writeFileSync(prefix+i+".wav",r.wav,{flag:"wx"});
  console.log(JSON.stringify(result.map(r => r.info)));
}
