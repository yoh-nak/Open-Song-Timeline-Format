// Independent reader for the bounded two-voice singing-transfer/1 example.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { openProject } from "../../../sdk/typescript/dist/index.js";

const hash = bytes => createHash("sha256").update(bytes).digest("hex");
const engine = fileURLToPath(new URL("./tone.py", import.meta.url));
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 8 };

function gcd(a,b) {
  while (b) [a,b] = [b,a%b];
  return a;
}

// Accumulate the absolute frame position in a common integer subdivision.
// Round once at each queried tick, with half frames going to the even frame.
export function scoreClock(score, profile) {
  const tempos = score.timeline.tempoChanges;
  assert.ok(Number.isInteger(score.ppq) && score.ppq>=1 && score.ppq<=960000);
  if (profile === "singing-transfer/1") {
    assert.equal(score.ppq,960);
    assert.deepEqual(tempos,[{at:0,bpm:120},{at:1440,bpm:60}]);
  }
  assert.ok(tempos.length>0 && tempos.length<=256);
  const segments = [];
  let denominator = 1n;
  for (const item of tempos) {
    const {at,bpm} = item, prior = segments.at(-1);
    assert.deepEqual(item,{at,bpm});
    assert.ok(Number.isSafeInteger(at) && (prior ? at>prior.at : at===0));
    assert.ok(typeof bpm==="number" && bpm>=1 && bpm<=1000);
    // In this BPM range Number.toString uses ordinary decimal notation.
    const [whole,decimal=""] = String(bpm).split(".");
    const numerator = 48000n*60n*10n**BigInt(decimal.length);
    const divisor = BigInt(score.ppq)*BigInt(whole+decimal);
    const factor = gcd(numerator,divisor);
    const d = divisor/factor;
    denominator = denominator/gcd(denominator,d)*d;
    segments.push({at,n:numerator/factor,d});
  }
  let previous;
  for (const s of segments) {
    s.step = s.n*(denominator/s.d);
    s.base = previous ? previous.base+BigInt(s.at-previous.at)*previous.step : 0n;
    previous = s;
  }
  return tick => {
    assert.ok(Number.isSafeInteger(tick) && tick>=0);
    const s = segments.findLast(segment => segment.at<=tick);
    const units = s.base+BigInt(tick-s.at)*s.step;
    const lower = units/denominator, twice = 2n*(units%denominator);
    const up = twice>denominator || (twice===denominator && lower%2n===1n);
    const frame = Number(up ? lower+1n : lower);
    assert.ok(Number.isSafeInteger(frame));
    return frame;
  };
}

function verifyScore(score, j, voice, frame) {
  assert.equal(j.protocol, "offline-singing/0.1");
  assert.deepEqual(j.voice, voice);
  assert.equal(j.ppq, score.ppq);
  assert.deepEqual(j.tempos, score.timeline.tempoChanges);
  const [clip] = score.tracks.find(t => t.id === voice.trackId).clips;
  const perf = clip.vocalPerformances.find(p => p.voiceId === voice.id);
  assert.deepEqual([j.clipId, j.clipStartTick, j.performanceId], [clip.id, clip.start, perf.id]);
  const alignments = score.lyrics.alignments.filter(a => a.voiceId === voice.id);
  assert.deepEqual(j.alignments, alignments.map(a => ({
    id:a.id, voice_id:a.voiceId, unit_ids:a.unitIds, note_ids:a.noteIds
  })));
  assert.deepEqual(j.units, score.lyrics.units.slice().sort((a,b) => a.id < b.id ? -1 : 1));
  assert.deepEqual(j.notes, clip.notes.map(n => {
    const startTick = clip.start+n.start, endTick = startTick+n.duration;
    return {id:n.id, midi:n.pitch, startTick, endTick, startFrame:frame(startTick), endFrame:frame(endTick)};
  }));
  assert.deepEqual(j.phonemes, perf.phonemeEvents.map(p => {
    const start_tick = clip.start+p.start, end_tick = start_tick+p.duration;
    const links = alignments.filter(a => a.unitIds.includes(p.unitId));
    assert.equal(links.length, 1);
    const resolvedNoteId = p.noteId ?? links[0].noteIds[0];
    assert.deepEqual(links[0].noteIds, [resolvedNoteId]);
    return {id:p.id, unit_id:p.unitId, alphabet:p.alphabet, symbol:p.symbol,
      clip_offset_tick:p.start, start_tick, end_tick, note_id:p.noteId ?? null,
      namespace:p.namespace ?? null, order:p.order ?? null, resolvedNoteId,
      startFrame:frame(start_tick), endFrame:frame(end_tick)};
  }));
  assert.deepEqual(j.pitchCurves, perf.pitchCurves.map(c => {
    assert.ok(j.notes.some(n => n.id === c.targetNoteId), "unknown pitch target");
    // Curve offsets share the clip clock, including curves on later notes.
    const t = clip.start;
    assert.equal(c.unit, "cents");
    assert.ok(["step","linear"].includes(c.interpolation));
    const points = c.points.map(p => ({...p, frame:frame(t+p.at)}));
    if (c.interpolation === "linear") for (const change of j.tempos.slice(1)) {
      const at = change.at-t;
      const i = points.findIndex(p => p.at > at);
      if (i > 0 && points[i-1].at < at) {
        const a = points[i-1], b = points[i];
        points.splice(i, 0, {at, frame:frame(change.at), derived:true,
          value:a.value+(b.value-a.value)*(at-a.at)/(b.at-a.at)});
      }
    }
    return {...c, points};
  }));
}

export async function readTransfer(bytes, trustedHash, profile) {
  assert.equal(hash(bytes), trustedHash, "unconfirmed project");
  // Four confirmed WAVs plus the per-voice curve samples in transfer/2.
  const budget = profile === "singing-transfer/2"
    ? { ...limits, maxArchiveBytes: 3_000_000, maxExpandedBytes: 3_000_000 } : limits;
  const project = await openProject(bytes, budget);
  const read = path => Buffer.from(project.readMember(path).copyBytes());
  const manifest = JSON.parse(read("manifest.json"));
  const score = read("score.ostf"), data = JSON.parse(score);
  const transfer = JSON.parse(read("assets/transfer.json"));
  assert.equal(transfer.profile, profile);
  assert.equal(transfer.scoreSha256, hash(score));
  assert.equal(transfer.voices.length, 2);
  assert.equal(data.lyrics.voices.length, 2);
  const frame = scoreClock(data,profile);
  let startFrame = Infinity, endFrame = 0;
  for (const [i,{request:j}] of transfer.voices.entries()) {
    assert.equal(j.sourceSha256, hash(score));
    verifyScore(data, j, data.lyrics.voices[i],frame);
    for (const gate of [...j.notes,...j.phonemes]) {
      assert.ok(gate.startFrame<gate.endFrame);
      startFrame = Math.min(startFrame,gate.startFrame);
      endFrame = Math.max(endFrame,gate.endFrame);
    }
  }
  const frameCount = endFrame-startFrame;
  assert.ok(frameCount>0 && frameCount<=30*48000);
  if (profile==="singing-transfer/1") assert.deepEqual([startFrame,frameCount],[21000,231000]);
  for (const {request:j} of transfer.voices)
    assert.deepEqual(j.pcm,{startFrame,frameCount,rateHz:48000,channels:1,format:"s16le"});
  function stem(j, {assetId, wavSha256, pcmSha256, diagnostics}, key, tail) {
    assert.deepEqual(diagnostics, []);
    assert.equal(assetId, key);
    const asset = manifest.assets.find(a => a.id === assetId);
    assert.equal(asset.purpose, "audioSource");
    assert.equal(asset.mediaType, "audio/wav");
    const wav = read(asset.path), raw = wav.subarray(44);
    assert.equal(hash(wav), wavSha256);
    assert.equal(hash(raw), pcmSha256);
    assert.equal(raw.length, 2*(j.pcm.frameCount+tail));
    assert.equal(wav.toString("latin1",0,4), "RIFF");
    assert.equal(wav.readUInt32LE(4), wav.length-8);
    assert.equal(wav.toString("hex",8,40), "57415645666d7420100000000100010080bb0000007701000200100064617461");
    assert.equal(wav.readUInt32LE(40), raw.length);
    return {j, wav, raw};
  }
  return {transfer, stem, score:data};
}

export async function receive(bytes, trustedHash) {
  const {transfer, stem} = await readTransfer(bytes, trustedHash, "singing-transfer/1");
  const stems = transfer.voices.map(v => stem(v.request, v, v.request.voice.id, 0));
  return {transfer, stems};
}

export function issues(t, local) {
  const errors = [];
  for (const key of ["engine","model","voicebank"]) {
    const need = t[key];
    if (need === null) continue;
    if (!local?.[key] || !["id","version","sha256"].every(k => need[k] && need[k] === local[key][k]))
      errors.push({code:"missing-or-different-"+key, need});
  }
  if (!local?.engine) return errors;
  for (const {request:j} of t.voices) {
    for (const e of j.phonemes) {
      const unit = j.units.find(u => u.id === e.unit_id);
      const [p] = unit.phonetics;
      if (unit.phonetics.length !== 1 || !local.languages.includes(p.language) ||
          e.namespace !== null || e.alphabet !== p.alphabet || !p.symbols.includes(e.symbol) ||
          !Object.hasOwn(local.phones, e.alphabet) || !local.phones[e.alphabet].includes(e.symbol))
        errors.push({code:"unsupported-phoneme", voice:j.voice.id, event:e.id, language:p.language,
                     alphabet:e.alphabet, namespace:e.namespace, symbol:e.symbol});
    }
  }
  return errors;
}

// Start at a whole phone to restore the probe's oscillator phase, then crop.
export function render(python, j, start, end) {
  assert.ok(Number.isInteger(start) && Number.isInteger(end) && start < end &&
    start >= j.pcm.startFrame && end <= j.pcm.startFrame+j.pcm.frameCount);
  const phonemes = j.phonemes.filter(p => p.startFrame < end && p.endFrame > start);
  if (!phonemes.length) return Buffer.alloc(2*(end-start));
  const first = Math.min(start, phonemes[0].startFrame);
  const last = Math.max(end, phonemes.at(-1).endFrame);
  const job = {...j, phonemes, pcm:{...j.pcm, startFrame:first, frameCount:last-first}};
  job.requestId = hash(JSON.stringify({...job, requestId:undefined}));
  const result = spawnSync(python, [engine], {input:JSON.stringify(job), timeout:30000, maxBuffer:2_000_000});
  assert.equal(result.status, 0, result.stderr?.toString());
  const r = JSON.parse(result.stdout);
  assert.deepEqual([r.protocol,r.requestId,r.voiceId,r.pcm,r.diagnostics],
                   [job.protocol,job.requestId,job.voice.id,job.pcm,[]]);
  const raw = Buffer.from(r.audio,"base64");
  assert.equal(raw.length, 2*(last-first));
  return raw.subarray(2*(start-first), 2*(end-first));
}

export function inventory() {
  let sha256;
  try { sha256 = hash(readFileSync(engine)); }
  catch (error) {
    if (error.code === "ENOENT") return null;
    throw error;
  }
  return {engine:{id:"tone", version:"1", sha256},
          model:null, voicebank:null, languages:["ja"], phones:{ipa:["s","a"]}};
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [file, pin, prefix, python] = process.argv.slice(2);
  const {transfer, stems} = await receive(readFileSync(file), pin);
  const {errors, outputs} = select(transfer, stems, python, python ? inventory() : null);
  for (const [i,{wav}] of stems.entries()) {
    const output = outputs[i];
    writeFileSync(prefix+i+".wav", Buffer.concat([wav.subarray(0,44),output]), {flag:"wx"});
  }
  console.log(JSON.stringify({route:errors.length ? "stored" : "resynthesized", errors}));
}

export function select(transfer, stems, python, local) {
  const errors = issues(transfer, local);
  if (!errors.length) {
    try {
      const outputs = stems.map(({j}) => render(python, j, j.pcm.startFrame, j.pcm.startFrame+j.pcm.frameCount));
      if (outputs.every((raw,i) => raw.equals(stems[i].raw))) return {errors, outputs};
      errors.push({code:"reproduction-mismatch"});
    } catch (error) {
      errors.push({code:"render-failed", reason:error.message});
    }
  }
  return {errors, outputs:stems.map(s => s.raw)};
}
