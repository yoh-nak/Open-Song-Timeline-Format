// SPDX-License-Identifier: MIT
import { readFile } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const limits = { maxArchiveBytes: 1_000_000, maxExpandedBytes: 1_000_000, maxMembers: 25 };
const plan = process.argv[2];
const cases = JSON.parse(await readFile(plan, "utf8"));
const outcomes = [];
function encode(samples) {
  const input = Buffer.alloc(samples.length * 8);
  samples.forEach((value, index) => input.writeDoubleLE(value, index * 8));
  return input;
}

for (const { path, graph, samples, options, preflight } of cases) {
  const project = await sdk.inspectOstfp(await readFile(resolve(dirname(plan), path)), limits);
  const { sidechain, ...invocation } = options;
  if (sidechain) invocation.sidechain = {portId: sidechain.portId, inputF64le: encode(sidechain.samples)};
  try {
    if (preflight !== undefined) {
      outcomes.push(await sdk.preflightPortableDspSerial(project, graph, preflight));
      continue;
    }
    const result = await sdk.renderPortableDspSerial(project, graph, encode(samples), invocation);
    const bytes = Buffer.from(result.output.copyBytes());
    const pcm = Array.from({ length: bytes.length / 8 }, (_, index) => bytes.readDoubleLE(index * 8));
    outcomes.push({ status: result.status, pcm });
  } catch (error) {
    if (!error.diagnostic) throw error;
    outcomes.push({ status: error.diagnostic.code, cause: error.diagnostic.message, pointer: error.pointer ?? null });
  }
}
const report = process.argv[3] === "--with-sdk-version"
  ? { sdkVersion: sdk.SDK_VERSION, outcomes }
  : outcomes;
console.log(JSON.stringify(report));
