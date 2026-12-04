import { readFile } from "node:fs/promises";
import { inspectOstfp, renderPortableDspSerial } from "ostf-sdk-development";

const [path = new URL("./serial-wav-fir.ostfp", import.meta.url), ...graphs] = process.argv.slice(2);
const project = await inspectOstfp(await readFile(path),
  {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 24});
const impulse = Buffer.alloc(16);
impulse.writeDoubleLE(1, 0);
impulse.writeDoubleLE(-1, 8);
for (const graph of graphs.length ? graphs : ["mono-shared", "parallel"]) {
  const result = await renderPortableDspSerial(project, graph, impulse, {
    channels: 2, sampleRateHz: 48000, includeTail: true, maxFrames: 3, maxNodeSamples: 18, maxDelaySamples: 6,
  });
  if (result.status !== "complete") throw new Error(JSON.stringify(result.failure));
  const output = Buffer.from(result.output.copyBytes());
  console.log(graph, Array.from({length: output.length / 8}, (_, index) => output.readDoubleLE(index * 8)));
}
