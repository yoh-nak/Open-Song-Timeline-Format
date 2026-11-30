import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [entry, expectation = "render"] = process.argv.slice(2);
assert.ok(["render", "unsupported"].includes(expectation));
const sdk = await import(pathToFileURL(resolve(entry)));
const root = new URL("../", import.meta.url);
const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-hard-clip.json", root)));
const source = await readFile(new URL(fixture.project, root));
const graphBytes = await readFile(new URL("examples/sdk/serial-hard-clip.dsp.json", root));
const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
const fixed = await sdk.inspectOstfp(source, limits);
assert.deepEqual(Buffer.from(fixed.readMember("dsp.json").copyBytes()), graphBytes);
const draft = await sdk.migrateOstfpToNativeDraft(source, limits);
const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
const constants = new Map([["-0", -0], ["min-normal", 2 ** -1022],
  ["-min-normal", -(2 ** -1022)], ["max-finite", Number.MAX_VALUE], ["infinity", Infinity]]);

function pack(values) {
  const data = Buffer.alloc(8 * values.length);
  for (const [index, value] of values.entries()) {
    assert.ok(typeof value === "number" || constants.has(value));
    data.writeDoubleLE(typeof value === "number" ? value : constants.get(value), index * 8);
  }
  return data;
}

for (const project of [fixed, current]) {
  for (const test of fixture.cases) {
    const input = pack(test.input);
    const options = {sampleRateHz: fixture.rate, channels: fixture.channels, includeTail: false,
      maxFrames: test.input.length / fixture.channels, maxNodeSamples: test.input.length, maxDelaySamples: 0};
    const render = () => sdk.renderPortableDspSerial(project, fixture.graph, input, options);
    if (expectation === "unsupported") {
      await assert.rejects(render(), e => e.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT", test.name);
      continue;
    }
    const result = await render();
    assert.equal(result.status, test.failure ? "partial" : "complete", test.name);
    assert.deepEqual(result.failure, test.failure ?? null, test.name);
    assert.equal(result.completedFrames, test.output.length / fixture.channels, test.name);
    assert.deepEqual(Buffer.from(result.output.copyBytes()), pack(test.output), test.name);
  }
}
console.log("JavaScript: %d cases across 2 DSP editions (%s).", fixture.cases.length, expectation);
