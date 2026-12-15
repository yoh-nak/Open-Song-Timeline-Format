// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const directory = process.argv[2];
if (!directory) throw new Error("Pass the fixture directory created by check_transport_seek.py --export.");
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const evidence = JSON.parse(await readFile(join(directory, "report.json"), "utf8"));
const vectors = JSON.parse(await readFile(new URL("transport-seek-vectors.json", import.meta.url)));
const source = await readFile(new URL("transport-seek.ostf", import.meta.url));
const archive = await readFile(join(directory, "transport-seek.ostfp"));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };
const project = await sdk.inspectEditionOstfp(archive, limits);
assert.deepEqual(Buffer.from(project.score.original.copyBytes()), source);
const digest = data => createHash("sha256").update(data).digest("hex");
assert.equal(digest(archive), evidence.archiveSha256);

function pcmSha256(samples) {
  const data = Buffer.alloc(samples.length * 4);
  samples.forEach((sample, index) => data.writeFloatLE(sample, index * 4));
  return digest(data);
}

function oracle(raw, points, windows, origin, delay, rampLength) {
  let gain = 1;
  let delta = 0;
  let remaining = 0;
  const wet = [];
  for (let frame = origin; frame < raw.length; frame++) {
    switch (points.get(frame)) {
      case 1:
      case 2:
        gain = points.get(frame);
        remaining = 0;
        break;
      case 0.5:
        delta = (0.5 - gain) / rampLength;
        remaining = rampLength;
        break;
    }
    if (remaining > 0) {
      gain += delta;
      remaining--;
    }
    wet.push(raw[frame] * gain);
  }
  return wet.map((_, offset) => {
    if (offset < delay) return 0;
    const frame = origin + offset;
    const bypass = windows.some(([start, end]) => start <= frame && frame < end);
    return bypass ? raw[frame - delay] : wet[offset - delay];
  });
}

assert.deepEqual(evidence.rates.map(row => row.sampleRateHz), vectors.sampleRatesHz);
for (const row of evidence.rates) {
  const scale = row.sampleRateHz / vectors.baseSampleRateHz;
  const planFrames = 2 * vectors.visitFramesAtBaseRate * scale;
  const delay = vectors.delayFramesAtBaseRate * scale;
  const rampLength = vectors.gainRampFramesAtBaseRate * scale;
  assert.equal(row.planFrames, planFrames);
  assert.equal(row.tailFrames, delay);
  const windows = vectors.bypassWindowsAtBaseRate.map(([start, end]) => [start * scale, end * scale]);
  assert.deepEqual(row.bypassWindows, windows);
  const frames = Array.from({ length: planFrames }, (_, index) => index);
  const ticks = project.inspectPlanSourceTicks("transport", frames, row.sampleRateHz, 2000);
  const points = new Map();
  const raw = ticks.map(({ outputFrame, segmentIndex, sourceTick }) => {
    assert.equal(segmentIndex, 0);
    const tick = Number(sourceTick.numerator) / Number(sourceTick.denominator);
    if (tick === 0) points.set(outputFrame, 1);
    if (tick === 4) points.set(outputFrame, 0.5);
    if (tick === 6) points.set(outputFrame, 2);
    return vectors.sourceSamples[Math.floor(tick)];
  });
  assert.deepEqual(ticks.map(({ outputFrame, visitId, sourceTick }) =>
    [outputFrame, visitId, sourceTick.numerator, sourceTick.denominator]), row.mapping);
  assert.deepEqual(Array.from(points, ([frame, gain]) => [frame, gain, gain === 0.5 ? rampLength : 0]), row.gainEvents);
  assert.equal(row.outOfPlanCode, "SDK.INVALID_ARGUMENT");
  assert.throws(() => project.inspectPlanSourceTicks("transport", [planFrames], row.sampleRateHz, 2000),
    error => error.diagnostic?.code === row.outOfPlanCode);
  raw.push(...Array(delay).fill(0));
  const continuous = oracle(raw, points, windows, 0, delay, rampLength);
  const wetOnly = oracle(raw, points, [], 0, delay, rampLength);
  assert.deepEqual(continuous.flatMap((sample, frame) => sample !== wetOnly[frame] ? [frame] : []), row.bypassChangedFrames);
  assert.equal(pcmSha256(continuous), row.pcmSha256);
  assert.deepEqual(continuous.slice(-delay), row.tail);
  assert.deepEqual(row.seeks.map(seek => seek.frame), vectors.seekFramesAtBaseRate.map(frame => frame * scale));
  for (const seek of row.seeks) {
    assert.equal(ticks[seek.frame].visitId, seek.visitId);
    assert.equal(pcmSha256(continuous.slice(seek.frame)), seek.restoredSha256);
    assert.equal(pcmSha256(oracle(raw, points, windows, seek.frame, delay, rampLength)), seek.resetSha256);
    assert.notEqual(seek.restoredSha256, seek.resetSha256);
  }
}
console.log("Verified Visit positions, latency-matched bypass, reconstructed seeks, resets and tail.");
