// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { createHash } from "node:crypto";
import { ByteSequence, inspectNativeOstfpCandidate, renderPortableDspSerial } from "ostf-sdk-development";

const [directory, mode, ...extra] = process.argv.slice(2);
if (directory === undefined || (mode !== undefined && mode !== "--audition") || extra.length > 0) {
  throw new Error("Pass the artifact directory from compare-high-pass-biquad.py and, if used, --audition.");
}
const audition = mode === "--audition";
const sha256 = bytes => createHash("sha256").update(bytes).digest("hex");
const [project, expectedInput, expected] = await Promise.all(
  ["filter.ostfp", "source.f64le", "output.f64le"].map(name => readFile(join(directory, name))),
);
const channels = 2;
const frames = expectedInput.byteLength / (8 * channels);
const expectedFrames = audition ? 67584 : 4800;
if (frames !== expectedFrames) throw new Error(`The comparison expects ${expectedFrames} stereo Float64 frames.`);
const byteLimit = audition ? 1048576 : 65536;
const limits = {maxArchiveBytes: byteLimit, maxExpandedBytes: byteLimit, maxMembers: 12};
const inspection = await inspectNativeOstfpCandidate(project, limits);
let input = expectedInput;
let readOutputSample;
if (audition) {
  // This repository example reuses the SDK's internal RIFF reader from the same build.
  const { inspectPcmWave, signedWavePcmReader } = await import(
    new URL("generation_exchange.js", import.meta.resolve("ostf-sdk-development"))
  );
  const receipt = JSON.parse(await readFile(join(directory, "receipt.json"), "utf8"));
  const sourcePath = "assets/audition.wav";
  const resourceId = "audition-source";
  const source = inspection.resolveResource(inspection.scorePath, "coreResource", resourceId);
  if (receipt.sourcePath !== sourcePath || receipt.sourceResourceId !== resourceId ||
      sha256(source.copyBytes()) !== receipt.sourceWavSha256 || sha256(expected) !== receipt.float64Sha256) {
    throw new Error("Audition project or comparison files do not match the receipt.");
  }
  const samples = frames * channels;
  const pcm24Reader = (bytes, label) => {
    const wave = inspectPcmWave(bytes);
    if (!wave || wave.bits !== 24 || wave.channels !== channels || wave.sampleRate !== 48000 || wave.frameCount !== frames) {
      throw new Error(`Expected the 67584-frame stereo PCM24 audition at 48 kHz ${label}.`);
    }
    const payload = bytes.copyRange(wave.dataOffset, samples * 3, samples * 3);
    return signedWavePcmReader(new DataView(payload.buffer, payload.byteOffset, payload.byteLength), 24);
  };
  const read = pcm24Reader(source, "in the project");
  input = Buffer.alloc(samples * 8);
  for (let sample = 0; sample < samples; sample++) input.writeDoubleLE(read(sample) / (1 << 23), sample * 8);
  if (!input.equals(expectedInput) || sha256(input) !== receipt.inputFloat64Sha256) {
    throw new Error("The decoded project WAV differs from the Python comparison input.");
  }
  const exported = await readFile(join(directory, "output.wav"));
  if (sha256(exported) !== receipt.outputWavSha256) throw new Error("The audition WAV output does not match the receipt.");
  readOutputSample = pcm24Reader(ByteSequence.capture(exported, byteLimit), "in the rendered output");
}
const result = await renderPortableDspSerial(inspection, "filter", input, {
  channels, sampleRateHz: 48000, includeTail: false, maxFrames: frames,
  maxNodeSamples: frames * channels * (audition ? 2 : 1), maxDelaySamples: 0,
});
if (result.status !== "complete" || result.completedFrames !== frames) {
  throw new Error("The OSTF serial renderer did not finish the comparison.");
}
const output = Buffer.from(result.output.copyBytes());
if (!output.equals(expected)) throw new Error("JavaScript and Python serial renderers produced different Float64 bytes.");
if (readOutputSample) {
  const scale = 1 << 23;
  for (let sample = 0; sample < frames * channels; sample++) {
    const value = output.readDoubleLE(sample * 8) * scale;
    const code = Math.max(-scale, Math.min(scale - 1, Math.sign(value) * Math.trunc(Math.abs(value) + 0.5)));
    if (code !== readOutputSample(sample)) throw new Error(`The audition WAV differs from the SDK render at sample ${sample}.`);
  }
}
console.log(JSON.stringify({frames, channels, float64Sha256: sha256(output)}));
