// Offline reader for the canonical mono WAV written by refresh.py.
import assert from "node:assert/strict";
import {frameClock} from "../offline-singing/score_clock.mjs";
import {createHash} from "node:crypto";
import {readFileSync, statSync} from "node:fs";

const sourceRate = 24000;
const radius = 24;

// Symmetric, Blackman-windowed sinc. All supported targets are >= sourceRate.
function kernel(fraction) {
  const weights = [];
  let sum = 0;
  for (let k = 1-radius; k <= radius; k++) {
    const x = Math.PI * (k-fraction);
    const w = Math.sin(x)/x * (0.42 + 0.5*Math.cos(x/radius) + 0.08*Math.cos(2*x/radius));
    weights.push(w);
    sum += w;
  }
  return weights.map(w => w/sum);
}

export function openPreview(path, report, rate, frames) {
  return loadPreview(path, report, rate, frames).read;
}

function loadPreview(path, report, rate, frames) {
  assert.ok([24000, 44100, 48000, 96000].includes(rate));
  assert.equal(report.rate, sourceRate);
  assert.ok(Number.isSafeInteger(report.frames) && report.frames > 0 && report.frames <= 60*sourceRate);
  assert.ok(Number.isSafeInteger(frames) && frames > 0 && frames <= 60*rate+2);
  const size = 44 + 2*report.frames;
  assert.equal(statSync(path).size, size);
  const wav = readFileSync(path);
  assert.equal(wav.length, size);
  assert.equal(wav.toString("latin1", 0, 4), "RIFF");
  assert.equal(wav.readUInt32LE(4), size-8);
  assert.equal(wav.toString("latin1", 8, 16), "WAVEfmt ");
  assert.equal(wav.readUInt32LE(16), 16);
  assert.equal(wav.readUInt16LE(20), 1);
  assert.equal(wav.readUInt16LE(22), 1);
  assert.equal(wav.readUInt32LE(24), sourceRate);
  assert.equal(wav.readUInt32LE(28), 2*sourceRate);
  assert.equal(wav.readUInt16LE(32), 2);
  assert.equal(wav.readUInt16LE(34), 16);
  assert.equal(wav.toString("latin1", 36, 40), "data");
  assert.equal(wav.readUInt32LE(40), size-44);
  const pcm = wav.subarray(44);
  assert.equal(createHash("sha256").update(pcm).digest("hex"), report.pcm16leSha256,
               "preview PCM does not match report");
  return fromPcm(pcm, rate, frames);
}

function fromPcm(pcm, rate, frames) {
  const phases = new Map();
  const inputFrames = pcm.length / 2;
  function sample(index) {
    return index < 0 || index >= inputFrames ? 0 : pcm.readInt16LE(2*index);
  }
  const read = (start, count) => {
    assert.ok(Number.isSafeInteger(start) && Number.isSafeInteger(count) &&
              start >= 0 && count > 0 && start+count <= frames, "invalid preview range");
    const out = Buffer.alloc(2*count);
    for (let i = 0; i < count; i++) {
      // Absolute time fixes phase across seeks, even at 44.1 kHz.
      const numerator = (start+i)*sourceRate;
      const index = Math.floor(numerator/rate);
      const phase = numerator % rate;
      let value = 0;
      if (!phase) {
        value = sample(index);
      } else {
        if (!phases.has(phase)) phases.set(phase, kernel(phase/rate));
        const weights = phases.get(phase);
        for (let j = 0; j < weights.length; j++)
          value += weights[j]*sample(index+1-radius+j);
      }
      out.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(value))), 2*i);
    }
    return out;
  };
  return {pcm, read};
}
// A changed input interval [a,b) can affect output positions whose input
// index i has [i-23,i+24] intersecting it. At source rate there is no filter.
function changedRanges(before, after, rate, frames) {
  const ranges = [];
  const block = 256;
  const count = after.length/2;
  for (let lo = 0; lo < count; lo += block) {
    const hi = Math.min(count, lo+block);
    if (before.compare(after, 2*lo, 2*hi, 2*lo, 2*hi) === 0) continue;
    let a = lo, b = hi;
    while (a < b && before.readInt16LE(2*a) === after.readInt16LE(2*a)) a++;
    while (a < b && before.readInt16LE(2*b-2) === after.readInt16LE(2*b-2)) b--;
    if (rate !== sourceRate) {
      a = Math.max(0, Math.ceil((a-radius)*rate/sourceRate));
      b = Math.min(frames, Math.ceil((b+radius-1)*rate/sourceRate));
    }
    const previous = ranges.at(-1);
    if (previous && previous.end >= a) previous.end = Math.max(previous.end, b);
    else ranges.push({start: a, end: b});
  }
  return ranges;
}

// One instance per offline host mix. Compare actual saved takes so skipped
// edits cannot leave stale samples. Only commit after every range succeeds.
export function createPreviewCache() {
  let prior;
  function update(path, report, rate) {
    const {ppq, tempoChanges, duration} = report.scoreClock;
    const score = {ppq, timeline: {tempoChanges}};
    assert.ok(duration > tempoChanges.at(-1).at);
    assert.equal(frameClock(score, sourceRate)(duration), report.frames);
    const frames = frameClock(score, rate)(duration);
    const {pcm, read} = loadPreview(path, report, rate, frames);
    const reset = !prior || prior.rate !== rate || prior.frames !== frames ||
                  prior.pcm.length !== pcm.length;
    const ranges = reset ? [{start: 0, end: frames}] :
                   changedRanges(prior.pcm, pcm, rate, frames);
    // A no-op reuses the internal mix. Only the returned buffer is copied.
    const mix = reset ? read(0, frames) : ranges.length ? Buffer.from(prior.mix) : prior.mix;
    const windows = [];
    for (const {start, end} of ranges) {
      if (!reset) read(start, end-start).copy(mix, 2*start);
      windows.push({startFrame: start, frameCount: end-start});
    }
    const result = {rate, frames, reset, windows, pcm16le: Buffer.from(mix),
                    sourcePcm16leSha256: report.pcm16leSha256};
    prior = {rate, frames, pcm, mix, clock:structuredClone(report.scoreClock),
             digest:report.pcm16leSha256};
    return result;
  }

  // Only the previously verified, private source buffer may be reprojected.
  update.replay = rate => {
    assert.ok(prior && [24000, 44100, 48000, 96000].includes(rate));
    const reset = rate !== prior.rate;
    const {ppq, tempoChanges, duration} = prior.clock;
    const frames = frameClock({ppq, timeline:{tempoChanges}}, rate)(duration);
    const mix = reset ? fromPcm(prior.pcm, rate, frames).read(0, frames) : prior.mix;
    const result = {rate, frames, reset, pcm16le:Buffer.from(mix),
                    windows:reset ? [{startFrame:0, frameCount:frames}] : [],
                    sourcePcm16leSha256:prior.digest};
    prior = {...prior, rate, frames, mix};
    return result;
  };
  return update;
}

