import assert from "node:assert/strict";

export function fraction(numerator, denominator) {
  let a = numerator, b = denominator;
  while (b !== 0n) [a, b] = [b, a % b];
  const n = numerator / a, d = denominator / a;
  return d === 1n ? String(n) : n + "/" + d;
}

function secondsAt(tick, score, readRatio) {
  const changes = score.timeline.tempoChanges;
  let numerator = 0n, denominator = 1n;
  assert.equal(changes[0].at, 0);
  for (const [index, change] of changes.entries()) {
    if (change.at >= tick) break;
    const end = Math.min(changes[index + 1]?.at ?? tick, tick);
    const [bpmNumerator, bpmDenominator] = readRatio(["timeline", "tempoChanges", index, "bpm"]);
    const spanNumerator = 60n * BigInt(end - change.at) * bpmDenominator;
    const spanDenominator = BigInt(score.ppq) * bpmNumerator;
    numerator = numerator * spanDenominator + spanNumerator * denominator;
    denominator *= spanDenominator;
  }
  return [numerator, denominator];
}

export function recordingTiming(clock, region, slice, sampleRateHz) {
  const endTick = region.startTick + region.durationTicks;
  const { phase } = slice;
  assert.equal(phase.mode, "native");
  assert.equal(phase.status, "integrated");
  assert.equal(slice.regionId, region.id);
  assert.equal(slice.assetId, region.sourceAssetId);
  assert.equal(slice.startTick, region.startTick);
  assert.equal(slice.endTick, endTick);
  assert.equal(phase.sourceStartFrame, region.sourceStartFrame);
  assert.equal(phase.sourceFrameCount, region.sourceFrameCount);
  assert.deepEqual(phase.start, { numerator: String(region.sourceStartFrame), denominator: "1" });
  const { value: score, ratio } = clock;
  const [startN, startD] = secondsAt(region.startTick, score, ratio);
  const [endN, endD] = secondsAt(endTick, score, ratio);
  const frameDen = BigInt(phase.end.denominator);
  const firstFrame = BigInt(phase.start.numerator) * frameDen;
  const idealFrames = BigInt(phase.end.numerator) - firstFrame;
  const window = BigInt(region.sourceFrameCount) * frameDen;
  const available = idealFrames < window ? idealFrames : window;
  const secondsDen = frameDen * BigInt(sampleRateHz);
  assert.equal(fraction(idealFrames, secondsDen), fraction(endN * startD - startN * endD, endD * startD));
  return {
    startSeconds: fraction(startN, startD),
    endSeconds: fraction(endN, endD),
    sourceEndFrame: fraction(firstFrame + available, frameDen),
    sourceDurationSeconds: fraction(available, secondsDen),
    silentTailSeconds: fraction(idealFrames - available, secondsDen),
  };
}
