import { readFile } from "node:fs/promises";
import { inspectOstfp, renderPortableDspSerial } from "ostf-sdk-development";

const project = await inspectOstfp(await readFile(new URL("./serial-limiter.ostfp", import.meta.url)),
  {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8});
const lookahead = process.argv[2] === "--lookahead";
const samples = lookahead ? [0.5, 0.25, 0, -4, 2, 0.5, 0, 0.25] : [2, 0.5, 0.5, -0.25, 0.25, -4];
const input = Buffer.alloc(samples.length * 8);
samples.forEach((value, index) => input.writeDoubleLE(value, index * 8));
const result = await renderPortableDspSerial(project, lookahead ? "lookahead" : "linked", input, {
  channels: 2, sampleRateHz: 48000, includeTail: lookahead,
  maxFrames: lookahead ? 6 : 3, maxNodeSamples: lookahead ? 12 : 6, maxDelaySamples: lookahead ? 10 : 0,
});
if (result.status !== "complete") throw new Error(JSON.stringify(result.failure));
console.log("compensationFrames", result.compensationFrames);
const output = Buffer.from(result.output.copyBytes());
for (let frame = 0; frame < result.completedFrames; frame++) {
  console.log(output.readDoubleLE(frame * 16), output.readDoubleLE(frame * 16 + 8));
}
