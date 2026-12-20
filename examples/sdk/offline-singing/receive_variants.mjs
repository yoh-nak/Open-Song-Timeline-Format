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
  const {transfer, stem} = await readTransfer(bytes, pin, "singing-transfer/2");
  assert.deepEqual(transfer.voices.map(v => v.request.voice.id), ["voice.lead","voice.lower"]);
  const voices = transfer.voices.map(({request:j, renders}) => {
    assert.deepEqual(renders.map(r => r.singer), names);
    return renders.map(r => {
      const job = project(j,r);
      const audio = stem(j,r,j.voice.id+"."+r.singer,r.capabilities.timing.tailFrames);
      return {job, ...audio, singer:r.singer, changes:r.decisions.filter(d => d.action === "approximation")};
    });
  });
  return {transfer, voices};
}

function reproduce(python, {singer, job, raw}) {
  // Never execute a command or read a model path supplied by the archive.
  const call = message => JSON.parse(execFileSync(python, ["-X","utf8",engine,"--singer",singer],
    {input:JSON.stringify(message), timeout:30000, maxBuffer:4_000_000}));
  const caps = call({protocol:job.protocol, operation:"capabilities"});
  assert.deepEqual(caps, job.capabilities);
  const result = call(job);
  for (const key of ["protocol","requestId","pcm"]) assert.deepEqual(result[key],job[key]);
  for (const key of ["engineId","supportedIPA","timing"]) assert.deepEqual(result[key],caps[key]);
  assert.equal(result.voiceId,job.voice.id);
  assert.deepEqual(result.diagnostics,[]);
  const pcm = Buffer.from(result.audio,"base64");
  assert.ok(pcm.equals(raw), "PCM mismatch");
  return pcm;
}

export function choose(bundle, cast, allowApproximation, python) {
  assert.equal(cast.length, bundle.voices.length);
  const selected = bundle.voices.map((variants,i) => {
    const v = variants.find(x => x.singer === cast[i]);
    assert.ok(v, "no confirmed render for this singer");
    if (v.changes.length && !allowApproximation)
      throw new Error("IPA approval required: "+JSON.stringify(v.changes));
    return v;
  });
  const t = bundle.transfer;
  return selected.map(v => {
    const info = {voice:v.job.voice.id, singer:v.singer, startFrame:v.job.pcm.startFrame,
                  frameCount:v.raw.length/2, approximations:v.changes};
    try {
      if (!python) throw new Error("offline playback");
      if (t.model !== null || t.voicebank !== null) throw new Error("missing model or voicebank");
      assert.deepEqual(t.engine,{id:"continuous",version:"1",sha256:hash(readFileSync(engine))});
      const pcm = reproduce(python,v);
      return {info:{...info, route:"resynthesized"}, wav:Buffer.concat([v.wav.subarray(0,44),pcm])};
    } catch (error) {
      return {info:{...info, route:"stored", reason:error.message}, wav:v.wav};
    }
  });
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [file,pin,prefix,lead,lower,policy,python] = process.argv.slice(2);
  assert.ok(["exact","allow-approximation"].includes(policy));
  const bundle = await openVariants(readFileSync(file),pin);
  const result = choose(bundle,[lead,lower],policy==="allow-approximation",python);
  for (const [i,r] of result.entries()) writeFileSync(prefix+i+".wav",r.wav,{flag:"wx"});
  console.log(JSON.stringify(result.map(r => r.info)));
}
