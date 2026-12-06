import { readFile } from "node:fs/promises";
import { inspectNativeOstfpCandidate, inspectOstfp, renderPortableDspSerial } from "ostf-sdk-development";

const args = process.argv.slice(2);
const candidate = args[0] === "--candidate";
if (candidate && !args[1]) throw new Error("Usage: node render-wav-fir.mjs --candidate FILE.ostfp [GRAPH ...]");
const [path = new URL("./serial-wav-fir.ostfp", import.meta.url), ...graphs] = candidate ? args.slice(1) : args;
const inspect = candidate ? inspectNativeOstfpCandidate : inspectOstfp;
const project = await inspect(await readFile(path),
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
