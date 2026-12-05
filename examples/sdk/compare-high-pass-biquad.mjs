// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { createHash } from "node:crypto";
import { inspectNativeOstfpCandidate, renderPortableDspSerial } from "ostf-sdk-development";

const directory = process.argv[2];
if (directory === undefined) {
  throw new Error("Pass the artifact directory from compare-high-pass-biquad.py.");
}
const [project, input, expected] = await Promise.all(
  ["filter.ostfp", "source.f64le", "output.f64le"].map(name => readFile(join(directory, name))),
);
const channels = 2;
const frames = input.byteLength / (8 * channels);
if (frames !== 4800) throw new Error("The comparison expects 4800 stereo Float64 frames.");
const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 12};
const inspection = await inspectNativeOstfpCandidate(project, limits);
const result = await renderPortableDspSerial(inspection, "filter", input, {
  channels, sampleRateHz: 48000, includeTail: false, maxFrames: frames,
  maxNodeSamples: frames * channels, maxDelaySamples: 0,
});
if (result.status !== "complete" || result.completedFrames !== frames) {
  throw new Error("The OSTF serial renderer did not finish the comparison.");
}
const output = Buffer.from(result.output.copyBytes());
if (!output.equals(expected)) throw new Error("JavaScript and Python serial renderers produced different Float64 bytes.");
console.log(JSON.stringify({frames, channels, float64Sha256: createHash("sha256").update(output).digest("hex")}));
