// Check native Audio Region clocks against the same OSTFP fixtures in JavaScript.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { openProject } from "../../../sdk/typescript/dist/index.js";
import { inspectPcmWave } from "../../../sdk/typescript/dist/generation_exchange.js";
import { scopedDecimalReader } from "../../../sdk/typescript/dist/json.js";
import { fraction, recordingTiming } from "./native_recording_timing.mjs";

const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const decode = artifact => JSON.parse(Buffer.from(artifact.copyBytes()));
const directory = process.argv[2];

async function observe(label) {
  const project = await openProject(await readFile(join(directory, label + ".ostfp")), limits);
  const score = decode(project.score.original);
  const production = decode(project.readMember("mix/routing.json"));
  const [region] = production.audioRegions;
  const [asset] = production.assets;
  const audio = await project.resolveResource("mix/routing.json", "productionAsset", asset.id);
  assert.deepEqual(audio.copyBytes(), project.readMember("audio/source.wav").copyBytes());
  const [slice] = project.inspectAudioVisit("soundcheck", "first-visit", 1000).slices;
  const { phase } = slice;
  assert.equal(phase.mode, "native");
  assert.equal(phase.status, "integrated");
  assert.equal(slice.regionId, region.id);
  assert.equal(slice.startTick, region.startTick);
  assert.equal(slice.endTick, region.startTick + region.durationTicks);
  assert.equal(phase.sourceStartFrame, region.sourceStartFrame);
  assert.equal(phase.sourceFrameCount, region.sourceFrameCount);
  assert.equal(phase.start.numerator, String(region.sourceStartFrame));
  assert.equal(phase.start.denominator, "1");

  // The fixture uses one tempo with no more than three decimal places.
  const [tempo] = score.timeline.tempoChanges;
  assert.equal(tempo.at, 0);
  const milliBpm = BigInt(tempo.bpm * 1000);
  const secondsDenominator = milliBpm * BigInt(score.ppq);
  const durationNumerator = 60000n * BigInt(region.durationTicks);
  const waveRate = BigInt(asset.sampleRateHz);
  const expectedEnd = fraction(BigInt(region.sourceStartFrame) * secondsDenominator + durationNumerator * waveRate,
    secondsDenominator);
  const frameEnd = fraction(BigInt(phase.end.numerator), BigInt(phase.end.denominator));
  assert.equal(frameEnd, expectedEnd);
  const point = project.inspectVisitPlayback("soundcheck", "first-visit", 960, 1000).visit.slices[0].phase;
  assert.equal(point.status, "integrated");
  assert.equal(fraction(BigInt(point.start.numerator), BigInt(point.start.denominator)),
    fraction(BigInt(region.sourceStartFrame) * secondsDenominator + 60000n * BigInt(960 - region.startTick) * waveRate,
      secondsDenominator));
  const tail = durationNumerator * waveRate - secondsDenominator * BigInt(region.sourceFrameCount);
  return {
    startSeconds: fraction(60000n * BigInt(region.startTick), secondsDenominator),
    endSeconds: fraction(60000n * BigInt(slice.endTick), secondsDenominator),
    sourceWindow: [phase.sourceStartFrame, phase.sourceStartFrame + phase.sourceFrameCount],
    idealEndFrame: frameEnd,
    exhaustion: phase.exhaustion,
    silentTailSeconds: tail > 0n ? fraction(tail, secondsDenominator * waveRate) : "0",
    wavSha256: (await audio.identify()).sha256,
  };
}

async function observeMultiple(label) {
  const project = await openProject(await readFile(join(directory, label + ".ostfp")), limits);
  const path = "mix/routing.json";
  const production = decode(project.readMember(path));
  const clock = scopedDecimalReader(project.score.original.copyBytes());
  const { slices } = project.inspectAudioVisit("soundcheck", "first-visit", 1000);
  assert.equal(slices.length, production.audioRegions.length);
  assert.equal(slices.length, 2);

  return Promise.all(production.audioRegions.map(async region => {
    const asset = production.assets.find(asset => asset.id === region.sourceAssetId);
    const slice = slices.find(slice => slice.regionId === region.id);
    assert.ok(asset && slice);
    const audio = await project.resolveResource(path, "productionAsset", slice.assetId);
    const wave = inspectPcmWave(audio);
    assert.ok(wave);
    assert.equal(wave.sampleRate, asset.sampleRateHz);
    assert.equal(wave.channels, asset.audioChannels);
    assert.equal(wave.frameCount, asset.frameCount);
    assert.ok(region.sourceStartFrame + region.sourceFrameCount <= wave.frameCount);
    return {
      region: {
        id: region.id, channelId: region.channelId, sourceTicks: [slice.startTick, slice.endTick],
        sourceWindow: [slice.phase.sourceStartFrame, slice.phase.sourceStartFrame + slice.phase.sourceFrameCount],
        sampleRateHz: wave.sampleRate, wavSha256: (await audio.identify()).sha256,
      },
      timing: recordingTiming(clock, region, slice, wave.sampleRate),
    };
  }));
}

const [original, slower, decimal] = await Promise.all(["original", "slower", "decimal"].map(observe));
assert.equal(original.wavSha256, slower.wavSha256);
assert.equal(original.wavSha256, decimal.wavSha256);
const cropProject = await openProject(await readFile(join(directory, "crop.ostfp")), limits);
const [cropCheck] = cropProject.inspectAudioVisit("soundcheck", "first-visit", 1000).cropChecks;
assert.equal(cropCheck.status, "exact");
const frames = [cropCheck.idealFrameRange.start, cropCheck.idealFrameRange.end]
  .map(point => fraction(BigInt(point.numerator), BigInt(point.denominator)));
assert.deepEqual(frames, ["4400", "5600"]);
const [before, after, staged] = await Promise.all(
  ["multiple-before", "multiple-after", "multiple-staged"].map(observeMultiple),
);
assert.deepEqual(staged, after);
assert.notEqual(before[0].region.wavSha256, before[1].region.wavSha256);
assert.notEqual(before[0].region.sampleRateHz, before[1].region.sampleRateHz);
const multiple = before.map(({ region, timing }, index) => {
  assert.deepEqual(after[index].region, region);
  return { region, before: timing, after: after[index].timing };
});
console.log(JSON.stringify({ original, slower, decimal, crop: { idealSourceFrames: frames, status: cropCheck.status },
  multiple }));
