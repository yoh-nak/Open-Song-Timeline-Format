import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";

import { sdkModule } from "./reference-sdk.mjs";

const { inspectEditionOstfp, replaceOstfpPluginState } = await import(sdkModule("index.js"));
const [input, replacement, directory, sharedPath] = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxExpandedBytes: 1_000_000, maxMembers: 16 };
const source = await readFile(input);
const original = Buffer.from(source);
const state = await readFile(replacement);
const stateSnapshot = Buffer.from(state);
const project = await inspectEditionOstfp(source, limits);
const identity = await project.original.identify();
const edit = (bytes, pin, format, pluginId, data, device = `${format}-device`) =>
  replaceOstfpPluginState(bytes, pin, limits, format, device, format, pluginId, data);
const expect = (code) => (error) => error.diagnostic?.code === code;

for (const format of ["vst3", "clap", "au"]) {
  const pluginId = `example.${format}`;
  const [device] = project.inspectProductionDeviceChain(format);
  assert.equal(device.state.status, "bound");
  const unchanged = await edit(source, identity, format, pluginId, device.stateBytes.copyBytes());
  assert.deepEqual(Buffer.from(unchanged.copyBytes()), original);
  const candidate = await edit(source, identity, format, pluginId, state);
  await writeFile(`${directory}/${format}.ostfp`, candidate.copyBytes(), { flag: "wx" });
  await assert.rejects(edit(candidate.copyBytes(), identity, format, pluginId, state), expect("SDK.STALE_ARTIFACT"));
  await assert.rejects(edit(source, identity, format, "example.other", state), expect("SDK.INVALID_ARGUMENT"));
  await assert.rejects(edit(source, identity, format, pluginId, Buffer.alloc(0)), expect("SDK.INVALID_ARGUMENT"));
  await assert.rejects(edit(source, identity, format, pluginId, state, "unknown"), expect("SDK.UNRESOLVED_RESOURCE"));
}
await assert.rejects(edit(source, identity, "aax", "example.aax", state), expect("SDK.INVALID_ARGUMENT"));
const shared = await readFile(sharedPath);
const peer = await inspectEditionOstfp(shared, limits);
await assert.rejects(edit(shared, await peer.original.identify(), "vst3", "example.vst3", state),
  expect("SDK.UNSUPPORTED_FORMAT"));
assert.deepEqual(source, original);
assert.deepEqual(state, stateSnapshot);
