import { readFile } from "node:fs/promises";
import { inspectOstfp } from "ostf-sdk-development";
import { renderPortableDspSerial } from "ostf-sdk-development/rendering";

const path = process.argv[2] ?? new URL("./serial-inline-fir.ostfp", import.meta.url);
const project = await inspectOstfp(await readFile(path),
  {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8});
const impulse = Buffer.alloc(8);
impulse.writeDoubleLE(1);
const result = await renderPortableDspSerial(project, "fir", impulse, {
  channels: 1, sampleRateHz: 48000, includeTail: true, maxFrames: 3, maxNodeSamples: 9, maxDelaySamples: 3,
});
if (result.status !== "complete") throw new Error(JSON.stringify(result.failure));
const output = Buffer.from(result.output.copyBytes());
console.log(Array.from({length: result.completedFrames}, (_, frame) => output.readDoubleLE(frame * 8)));
