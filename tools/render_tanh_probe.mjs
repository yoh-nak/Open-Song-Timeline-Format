import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [entry, archivePath] = process.argv.slice(2);
const sdk = await import(pathToFileURL(resolve(entry)));
const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
const project = await sdk.inspectOstfp(await readFile(archivePath), limits);
const chunks = [];
for await (const chunk of process.stdin) chunks.push(chunk);
const input = Buffer.concat(chunks);
const frames = input.length / 16;
const result = await sdk.renderPortableDspSerial(project, "soft", input, {
  sampleRateHz: 48000, channels: 2, includeTail: false, maxFrames: frames,
  maxNodeSamples: frames * 2, maxDelaySamples: 0,
});
if (result.status !== "complete" || result.completedFrames !== frames) throw Error(JSON.stringify(result.failure));
console.log(JSON.stringify({
  sdkVersion: sdk.SDK_VERSION, node: process.version, v8: process.versions.v8,
  platform: process.platform, arch: process.arch, pcm: Buffer.from(result.output.copyBytes()).toString("base64"),
}));
