import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";

import { sdkModule } from "./reference-sdk.mjs";

const { inspectEditionOstfp, replaceOstfpPluginState } = await import(sdkModule("index.js"));
const [input, replacement, output] = process.argv.slice(2);
const limits = { maxArchiveBytes: 1_000_000, maxExpandedBytes: 1_000_000, maxMembers: 16 };
const source = await readFile(input);
const state = await readFile(replacement);
const project = await inspectEditionOstfp(source, limits);
const opaque = project.inspectProductionDeviceChain("opaque")[0];
assert.equal(opaque.plugin.format, "aax");
assert.equal(opaque.state.status, "bound");
const identity = await project.original.identify();
await assert.rejects(
  replaceOstfpPluginState(source, identity, limits, "opaque", "opaque-device", "aax", "example.opaque", state),
  error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT",
);
const edited = await replaceOstfpPluginState(source, identity, limits,
  "editable", "editable-device", "vst3", "example.editable", state);
await writeFile(output, edited.copyBytes(), { flag: "wx" });
