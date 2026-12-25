// Project a trusted refresh.py --timed-ipa report, optionally reading a saved take.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {frameClock} from "../offline-singing/score_clock.mjs";

import {openPreview} from "./preview_window.mjs";

const [file, target, ...args] = process.argv.slice(2);
const rate = Number(target);
assert.ok(file && [24000, 44100, 48000, 96000].includes(rate),
          "usage: node project_timing.mjs REPORT.json 24000|44100|48000|96000");
const report = JSON.parse(readFileSync(file === "-" ? 0 : file, "utf8"));
assert.equal(report.rate, 24000);
const {ppq, tempoChanges, duration} = report.scoreClock;
const score = {ppq, timeline: {tempoChanges}};
const source = frameClock(score, report.rate);
const dest = frameClock(score, rate);
assert.ok(duration > tempoChanges.at(-1).at);
assert.equal(source(duration), report.frames);
function at(tick, frame) {
  assert.ok(tick <= duration && source(tick) === frame, "inconsistent tick/frame pair");
  return dest(tick);
}
const timedIpa = report.timedIpa.map(row => {
  const phonemes = row.phonemes.map(p => {
    const startFrame = at(p.startTick, p.startFrame);
    const endFrame = at(p.endTick, p.endFrame);
    assert.ok(startFrame < endFrame, "collapsed phoneme");
    return {...p, startFrame, endFrame};
  });
  assert.deepEqual(row.phonemeIds, phonemes.map(p => p.id));
  assert.ok(phonemes.length === 1 || phonemes.length === 2);
  assert.equal(phonemes.at(-1).startTick, row.noteStartTick);
  assert.ok(phonemes.at(-1).endTick <= row.noteEndTick);
  if (phonemes.length === 2) assert.equal(phonemes[0].endTick, row.noteStartTick);
  const projected = {...row, phonemes,
    startFrame: at(phonemes[0].startTick, row.startFrame),
    vowelFrame: at(row.noteStartTick, row.vowelFrame),
    endFrame: at(phonemes.at(-1).endTick, row.endFrame),
    noteEndFrame: at(row.noteEndTick, row.noteEndFrame)};
  if (row.pitchCurve) {
    let last = -1;
    const points = row.pitchCurve.points.map(p => {
      const frame = at(p.tick, p.frame);
      assert.ok(frame > last, "unordered pitch points");
      last = frame;
      return {...p, frame};
    });
    projected.pitchCurve = {...row.pitchCurve, points};
  }
  return projected;
});
const {scoreClock, sourceSha256, singers, timedUnits} = report;
const frames = dest(duration);
const output = {rate, frames, scoreClock, sourceSha256, singers, timedUnits, timedIpa};
if (args.length) {
  assert.ok(args[0] === "--frames" && (args.length === 3 ||
            (args.length === 5 && args[3] === "--wav")), "expected --frames START COUNT [--wav PATH]");
  const startFrame = Number(args[1]), frameCount = Number(args[2]);
  const endFrame = startFrame + frameCount;
  assert.ok(Number.isSafeInteger(startFrame) && Number.isSafeInteger(frameCount) &&
            startFrame >= 0 && frameCount > 0 && endFrame <= frames, "invalid target window");
  const spans = [];
  for (const row of timedIpa) {
    for (const p of row.phonemes) {
      const a = Math.max(startFrame, p.startFrame), b = Math.min(endFrame, p.endFrame);
      if (a < b) spans.push({track: row.track, note: row.note, id: p.id,
        offset: a-startFrame, phonemeOffset: a-p.startFrame, frameCount: b-a});
    }
  }
  output.window = {startFrame, frameCount, spans};
  if (args.length === 5) {
    const read = openPreview(args[4], report, rate, frames);
    output.window.pcm16leBase64 = read(startFrame, frameCount).toString("base64");
    output.window.sourcePcm16leSha256 = report.pcm16leSha256;
  }
}
console.log(JSON.stringify(output));
