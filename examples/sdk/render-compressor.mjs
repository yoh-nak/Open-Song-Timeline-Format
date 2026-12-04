import { readFile } from "node:fs/promises";
import { inspectOstfp, renderPortableDspSerial } from "ostf-sdk-development";

const project = await inspectOstfp(await readFile(new URL("./serial-compressor.ostfp", import.meta.url)),
  {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8});
const samples = [0.25, 0.125, 4, -2, 0.5, -2, 0.25, -0.125];
const input = Buffer.alloc(samples.length * 8);
samples.forEach((sample, index) => input.writeDoubleLE(sample, index * 8));
const result = await renderPortableDspSerial(project, "compress", input, {
  channels: 2, sampleRateHz: 48000, includeTail: false, maxFrames: 4, maxNodeSamples: 8, maxDelaySamples: 0,
});
if (result.status !== "complete") throw new Error(JSON.stringify(result.failure));
const output = Buffer.from(result.output.copyBytes());
for (let offset = 0; offset < output.length; offset += 16) {
  console.log(output.readDoubleLE(offset), output.readDoubleLE(offset + 8));
}
