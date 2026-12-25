import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {createPreviewCache, openPreview} from "./preview_window.mjs";

const takes = JSON.parse(readFileSync(0, "utf8"));
const update = createPreviewCache();
let previous;
function check(name, rate, mode) {
  const {path, report} = takes[name];
  const next = update(path, report, rate);
  const {frames, windows, pcm16le} = next;
  assert.equal(next.reset, mode === "full");
  assert.equal(next.sourcePcm16leSha256, report.pcm16leSha256);
  const expected = openPreview(path, report, rate, frames)(0, frames);
  assert.ok(expected.equals(pcm16le), name);
  const changed = windows.reduce((n,w) => n+w.frameCount, 0);
  if (mode === "full") assert.deepEqual(windows, [{startFrame: 0, frameCount: frames}]);
  else {
    if (mode === "same") assert.equal(changed, 0);
    else assert.ok(changed > 0 && changed < frames);
    const assembled = Buffer.from(previous);
    let last = -1;
    for (const {startFrame, frameCount} of windows) {
      assert.ok(startFrame > last && frameCount > 0);
      last = startFrame+frameCount;
      assert.ok(last <= frames);
      pcm16le.copy(assembled, 2*startFrame, 2*startFrame, 2*last);
    }
    assert.ok(assembled.equals(expected), "host patch mismatch");
  }
  previous = expected;
  pcm16le.fill(0); // A caller must not be able to damage a subsequent update.
  console.log(rate, name, changed, frames);
  return windows;
}

for (const rate of [24000, 44100, 48000, 96000]) {
  check("base", rate, "full");
  check("text", rate, "same");
  check("pickup", rate, "partial");
  check("vowel", rate, "partial");
  check("base", rate, "partial");
  // Skip the pickup notification. The reported edit only covers the lower voice.
  check("vowel", rate, "partial");
  assert.throws(() => update(takes.base.path, takes.vowel.report, rate), /does not match/);
  check("vowel", rate, "same");
  check("base", rate, "partial");
  const ranges = check("edges", rate, "partial");
  assert.equal(ranges.length, 3);
  assert.equal(ranges[0].startFrame, 0);
  assert.equal(ranges.at(-1).startFrame+ranges.at(-1).frameCount, previous.length/2);
  const at = 11007; // Last sample of a 256-frame block.
  const middle = ranges[1];
  if (rate === 24000) assert.deepEqual(middle, {startFrame: at, frameCount: 2});
  else {
    assert.ok(middle.startFrame < at*rate/24000);
    const {path, report} = takes.base;
    const original = openPreview(path, report, rate, previous.length/2);
    for (const frame of [Math.floor(at*rate/24000)-1, Math.ceil((at+2)*rate/24000)+1]) {
      assert.notEqual(previous.readInt16LE(2*frame), original(frame,1).readInt16LE());
    }
  }
  check("length", rate, "full");
}
check("length", 44100, "full"); // Same source, different device rate.
check("length", 44100, "same");
console.log("PASS 42 cache updates, 4 stale pairs rejected");
