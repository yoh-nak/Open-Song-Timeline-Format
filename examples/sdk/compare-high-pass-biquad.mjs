// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { createHash } from "node:crypto";
import { inspectNativeOstfpCandidate, renderPortableDspSerial } from "ostf-sdk-development";

const [directory, mode, ...extra] = process.argv.slice(2);
if (directory === undefined || (mode !== undefined && mode !== "--audition") || extra.length > 0) {
  throw new Error("Pass the artifact directory from compare-high-pass-biquad.py and, if used, --audition.");
}
const audition = mode === "--audition";
const sha256 = bytes => createHash("sha256").update(bytes).digest("hex");
const [project, input, expected] = await Promise.all(
  ["filter.ostfp", "source.f64le", "output.f64le"].map(name => readFile(join(directory, name))),
);
const channels = 2;
const frames = input.byteLength / (8 * channels);
const expectedFrames = audition ? 67584 : 4800;
if (frames !== expectedFrames) throw new Error(`The comparison expects ${expectedFrames} stereo Float64 frames.`);
const byteLimit = audition ? 1048576 : 65536;
const limits = {maxArchiveBytes: byteLimit, maxExpandedBytes: byteLimit, maxMembers: 12};
const inspection = await inspectNativeOstfpCandidate(project, limits);
if (audition) {
  const receipt = JSON.parse(await readFile(join(directory, "receipt.json"), "utf8"));
  const sourcePath = "assets/audition.wav";
  const resourceId = "audition-source";
  const source = inspection.resolveResource(inspection.scorePath, "coreResource", resourceId).copyBytes();
  if (receipt.sourcePath !== sourcePath || receipt.sourceResourceId !== resourceId ||
      sha256(source) !== receipt.sourceWavSha256 ||
      sha256(input) !== receipt.inputFloat64Sha256 || sha256(expected) !== receipt.float64Sha256) {
    throw new Error("Audition project or comparison files do not match the receipt.");
  }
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
console.log(JSON.stringify({frames, channels, float64Sha256: sha256(output)}));
