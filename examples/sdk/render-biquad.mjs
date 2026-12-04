import { readFile } from "node:fs/promises";
import { inspectOstfp, renderPortableDspSerial } from "ostf-sdk-development";

const project = await inspectOstfp(await readFile(new URL("./serial-biquad.ostfp", import.meta.url)),
  {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8});
const impulse = Buffer.alloc(16);
impulse.writeDoubleLE(1, 0);
const result = await renderPortableDspSerial(project, "filter", impulse, {
  channels: 1, sampleRateHz: 48000, includeTail: true, maxFrames: 6, maxNodeSamples: 6, maxDelaySamples: 0,
});
if (result.status !== "complete") throw new Error(JSON.stringify(result.failure));
const output = Buffer.from(result.output.copyBytes());
console.log(Array.from({length: result.completedFrames}, (_, frame) => output.readDoubleLE(frame * 8)));
