// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { inspectEditionOstfp, renderPortableDspSerial } from "../../sdk/typescript/dist/index.js";

const [archivePath, directory] = process.argv.slice(2);
if (!archivePath || !directory) throw new Error("Pass the OSTFP and the PCM comparison directory.");
const report = JSON.parse(await readFile(join(directory, "report.json"), "utf8"));
const project = await inspectEditionOstfp(await readFile(archivePath), {
  maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 32,
});
assert.deepEqual(await project.original.identify(), report.archiveIdentity);
assert.equal(report.channels, 2);
assert.equal(report.frames, 257);
const read = async name => {
  const bytes = await readFile(join(directory, name));
  assert.deepEqual({byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex")},
    report.files[name]);
  return bytes;
};
const input = await read("input.f64le");
const reference = await read("reference.f64le");
const native = await read("native.f32le");
const detector = report.files["detector.f64le"] ? await read("detector.f64le") : undefined;
const options = {sampleRateHz: report.sampleRateHz, channels: 2, includeTail: false,
  maxFrames: 257, maxNodeSamples: 2056, maxDelaySamples: 6,
  ...(detector && {sidechain: {portId: "sidechain", inputF64le: detector}})};
const graph = report.graphBinding.targetId;
if (detector) {
  await assert.rejects(renderPortableDspSerial(project, graph, input, {
    ...options, sidechain: {portId: "sidechain", inputF64le: Buffer.concat([detector, detector])},
  }), error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT" && error.pointer === "/invocation/sidechain/inputF64le");
  const invalid = Buffer.from(detector);
  invalid.writeDoubleLE(NaN, 17 * 8);
  const partial = await renderPortableDspSerial(project, graph, input, {
    ...options, sidechain: {portId: "sidechain", inputF64le: invalid},
  });
  assert.equal(partial.completedFrames, 17);
  assert.deepEqual(partial.failure, {frame: 17, channel: 0, nodeId: "compressor"});
}
const result = await renderPortableDspSerial(project, graph, input, options);
assert.equal(result.status, "complete");
assert.equal(result.completedFrames, report.frames);
const pcm = Buffer.from(result.output.copyBytes());
assert.equal(pcm.length, report.frames * report.channels * 8);
assert.equal(native.length * 2, pcm.length);
assert.equal(reference.length, pcm.length);
for (let index = 0; index < report.frames * report.channels; index++) {
  const actual = pcm.readDoubleLE(index * 8);
  assert(Math.abs(actual - reference.readDoubleLE(index * 8)) <= 2 ** -48);
  assert(Math.abs(actual - native.readFloatLE(index * 4)) <= 2 ** -23);
}
console.log(`Verified ${graph} at ${report.sampleRateHz} Hz across both Float64 renderers and native Float32.`);
