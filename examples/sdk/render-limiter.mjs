import { readFile } from "node:fs/promises";
import { inspectOstfp, renderPortableDspSerial } from "ostf-sdk-development";

const project = await inspectOstfp(await readFile(new URL("./serial-limiter.ostfp", import.meta.url)),
  {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8});
const samples = [2, 0.5, 0.5, -0.25, 0.25, -4];
const input = Buffer.alloc(samples.length * 8);
samples.forEach((value, index) => input.writeDoubleLE(value, index * 8));
const result = await renderPortableDspSerial(project, "linked", input, {
  channels: 2, sampleRateHz: 48000, includeTail: false, maxFrames: 3, maxNodeSamples: 6, maxDelaySamples: 0,
});
if (result.status !== "complete") throw new Error(JSON.stringify(result.failure));
const output = Buffer.from(result.output.copyBytes());
for (let frame = 0; frame < result.completedFrames; frame++) {
  console.log(output.readDoubleLE(frame * 16), output.readDoubleLE(frame * 16 + 8));
}
