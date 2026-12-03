// Check native Audio Region clocks against the same two OSTFP fixtures in JavaScript.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { openProject } from "../../../sdk/typescript/dist/index.js";

const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const decode = artifact => JSON.parse(Buffer.from(artifact.copyBytes()));
const directory = process.argv[2];

function fraction(numerator, denominator) {
  let a = numerator;
  let b = denominator;
  while (b !== 0n) [a, b] = [b, a % b];
  const n = numerator / a;
  const d = denominator / a;
  return d === 1n ? String(n) : n + "/" + d;
}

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

const [original, slower] = await Promise.all(["original", "slower"].map(observe));
assert.equal(original.wavSha256, slower.wavSha256);
console.log(JSON.stringify({ original, slower }));
