import { readFile } from "node:fs/promises";
import { inspectOstfp, renderPortableDspSerial } from "ostf-sdk-development";

const project = await inspectOstfp(await readFile(new URL("./serial-tanh.ostfp", import.meta.url)),
  {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8});
const frame = Buffer.alloc(16);
frame.writeDoubleLE(1, 0);
frame.writeDoubleLE(-1, 8);
const result = await renderPortableDspSerial(project, "soft", frame, {
  channels: 2, sampleRateHz: 48000, includeTail: false, maxFrames: 1, maxNodeSamples: 2, maxDelaySamples: 0,
});
if (result.status !== "complete") throw new Error(JSON.stringify(result.failure));
const output = Buffer.from(result.output.copyBytes());
console.log(output.readDoubleLE(0).toFixed(6), output.readDoubleLE(8).toFixed(6)); // 0.761594 -0.761594
