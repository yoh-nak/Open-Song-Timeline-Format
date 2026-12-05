// SPDX-License-Identifier: MIT
import { open, writeFile } from "node:fs/promises";
import { parseArgs } from "node:util";
import { readCoreMidiEventWindow, readCoreNoteWindow } from "ostf-sdk-development";

const sampleRate = 48000;
const attackFrames = 240;
const releaseFrames = 2400;
const inputLimit = 65536;
const checkLimit = 5000;
const sourceEnd = Number.MAX_SAFE_INTEGER;
const maxWavFrames = Math.floor((0xffffffff - 36) / 4);

function reduce(numerator, denominator) {
  let a = numerator;
  let b = denominator;
  while (b !== 0n) [a, b] = [b, a % b];
  return [numerator / a, denominator / a];
}

function sourceFrameClock(tempos, ppq) {
  if (!tempos.length || tempos[0].at !== 0 || !Number.isSafeInteger(ppq) || ppq <= 0 ||
      tempos.some(({at, bpm}, index) => !Number.isSafeInteger(at) || !Number.isSafeInteger(bpm) ||
        bpm <= 0 || (index > 0 && tempos[index - 1].at >= at))) {
    throw new Error("The audition expects increasing tempo points with whole BPM starting at Source Tick zero.");
  }
  const points = [];
  let numerator = 0n;
  let denominator = 1n;
  const frameNumerator = BigInt(60 * sampleRate);
  for (const [index, tempo] of tempos.entries()) {
    const rateDenominator = BigInt(ppq) * BigInt(tempo.bpm);
    points.push({at: tempo.at, numerator, denominator, rateDenominator});
    if (index + 1 < tempos.length) {
      const ticks = BigInt(tempos[index + 1].at - tempo.at);
      [numerator, denominator] = reduce(numerator * rateDenominator + ticks * frameNumerator * denominator,
        denominator * rateDenominator);
    }
  }
  return tick => {
    const point = points.findLast(({at}) => at <= tick);
    const n = point.numerator * point.rateDenominator +
      BigInt(tick - point.at) * frameNumerator * point.denominator;
    const d = point.denominator * point.rateDenominator;
    const whole = n / d;
    const twiceRemainder = (n % d) * 2n;
    const roundUp = twiceRemainder > d || (twiceRemainder === d && whole % 2n !== 0n);
    const frame = Number(whole + (roundUp ? 1n : 0n));
    if (!Number.isSafeInteger(frame)) throw new Error("The sample frame exceeds the supported integer range.");
    return frame;
  };
}

function makeProgram(core, {track, clip, bendRange}) {
  if (!Number.isFinite(bendRange) || bendRange <= 0) {
    throw new Error("The audition needs an explicit positive receiver bend range in semitones.");
  }
  const notes = readCoreNoteWindow(core, 0, sourceEnd, inputLimit, checkLimit, track, clip);
  const [note] = notes;
  if (notes.length !== 1 || note.pitch === undefined || note.probability !== 1) {
    throw new Error("Select a clip with one deterministic pitched note.");
  }
  const messages = readCoreMidiEventWindow(core, track, clip, 0, sourceEnd, inputLimit, checkLimit);
  const score = JSON.parse(new TextDecoder().decode(core));
  const frameAt = sourceFrameClock(score.timeline.tempoChanges, score.ppq);
  const onFrame = frameAt(note.startTick);
  const offFrame = frameAt(note.endTick);
  if (offFrame <= onFrame) throw new Error("The selected note needs at least one sample frame.");
  if (offFrame > maxWavFrames - releaseFrames) throw new Error("The audition exceeds the stereo PCM16 WAV size limit.");
  const baseHz = 440 * 2 ** ((note.pitch - 69) / 12);
  const events = [{frame: onFrame, kind: "note-on", noteId: 1, frequencyHz: baseHz,
    linearGain: .25 * (note.velocity ?? 127) / 127}];
  for (const message of messages) {
    if (message.type !== "pitchBend" || message.targetNoteId !== note.id ||
        message.startTick < note.startTick || message.startTick >= note.endTick) {
      throw new Error("Every control must be a Pitch Bend point targeting the held note inside its gate.");
    }
    const frame = frameAt(message.startTick);
    if (frame >= offFrame) throw new Error("The Pitch Bend point rounds to the note-off frame.");
    const offset = message.value14 - 8192;
    const normalized = offset / (offset < 0 ? 8192 : 8191);
    const frequencyHz = baseHz * 2 ** (normalized * bendRange / 12);
    if (!(frequencyHz > 0 && frequencyHz < sampleRate / 2)) {
      throw new Error("The bent frequency must be below Nyquist and above zero.");
    }
    events.push({frame, kind: "note-frequency", noteId: 1, frequencyHz});
  }
  events.push({frame: offFrame, kind: "note-off", noteId: 1});
  return {programVersion: 1, sampleRateHz: sampleRate, channels: 2, frames: offFrame + releaseFrames,
    attackFrames, releaseFrames, events};
}

const {positionals, values} = parseArgs({allowPositionals: true, options: {
  track: {type: "string", default: "lead"},
  clip: {type: "string", default: "bend"},
  "bend-range": {type: "string"},
}});
if (positionals.length !== 2) {
  throw new Error("Usage: node preview-pitch-bend.mjs SCORE PROGRAM --bend-range SEMITONES");
}
const [source, destination] = positionals;
const capacity = Buffer.alloc(inputLimit + 1);
const input = await open(source, "r");
let count = 0;
try {
  while (count < capacity.length) {
    const {bytesRead} = await input.read(capacity, count, capacity.length - count, null);
    if (!bytesRead) break;
    count += bytesRead;
  }
} finally {
  await input.close();
}
const program = makeProgram(capacity.subarray(0, count), {track: values.track, clip: values.clip,
  bendRange: Number(values["bend-range"])});
await writeFile(destination, JSON.stringify(program, null, 2) + "\n", {flag: "wx"});
