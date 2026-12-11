import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const { inspectEditionOstfp, replaceOstfpPluginState } = await import(sdkModule("index.js"));

const [sourcePath, ...options] = process.argv.slice(2);
const explicitBindings = options[0] === "--bindings" ? JSON.parse(options[1]) : undefined;
const replacementBinding = options[0] === "--replace-binding" ? JSON.parse(options[1]) : undefined;
const [statePath, outputPath, sharedPath] = explicitBindings ? [] : replacementBinding ? options.slice(2) : options;
const limits = {
  maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000,
};
const source = await readFile(sourcePath);
let project = await inspectEditionOstfp(source, limits);
if (statePath && outputPath) {
  const previous = await project.original.identify();
  const [channelId, deviceId, format] = replacementBinding ?? ["vst3", "vst3-gain", "vst3"];
  const slot = project.inspectProductionDeviceChain(channelId).find(item => item.deviceId === deviceId);
  assert.equal(slot?.plugin?.format, format);
  const state = await readFile(statePath);
  const edit = (archive, expected, bytes, pluginId = slot.plugin.pluginId) =>
    replaceOstfpPluginState(archive, expected, limits, channelId, deviceId, format, pluginId, bytes);
  const result = await edit(source, previous, state);
  await assert.rejects(edit(result.copyBytes(), previous, state), error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
  await assert.rejects(edit(source, previous, state, "different-class"), error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
  if (sharedPath) {
    const shared = await readFile(sharedPath);
    const opened = await inspectEditionOstfp(shared, limits);
    await assert.rejects(edit(shared, await opened.original.identify(), state),
      error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
  }
  const same = await edit(result.copyBytes(), await result.identify(), state);
  assert.deepEqual(same.copyBytes(), result.copyBytes());
  const changedLength = Buffer.concat([state, Buffer.from([0])]);
  const resized = await edit(source, previous, changedLength);
  const resizedProject = await inspectEditionOstfp(resized.copyBytes(), limits);
  const resizedSlot = resizedProject.inspectProductionDeviceChain(channelId).find(item => item.deviceId === deviceId);
  assert.deepEqual(Buffer.from(resizedSlot.stateBytes.copyBytes()), changedLength);
  await writeFile(outputPath, result.copyBytes(), { flag: "wx" });
  project = await inspectEditionOstfp(await readFile(outputPath), limits);
}
const receipts = [];
const bindings = explicitBindings ?? (replacementBinding ? [replacementBinding] :
  ["vst3", "clap"].map(format => [format, `${format}-gain`, format]));
for (const [channelId, deviceId, format] of bindings) {
  const chain = project.inspectProductionDeviceChain(channelId);
  if (!explicitBindings) assert.equal(chain.length, 1);
  const slot = chain.find(item => item.deviceId === deviceId);
  assert.ok(slot, `Missing state slot ${channelId}/${deviceId}`);
  assert.ok(slot.enabled && !slot.bypass && slot.stateBytes);
  assert.equal(slot.plugin.format, format);
  assert.equal(slot.state.status, "bound");
  const resource = project.resolveResource("production.json", "productionAsset", slot.state.assetId);
  assert.deepEqual(resource.copyBytes(), slot.stateBytes.copyBytes());
  const { byteLength: size, sha256 } = await resource.identify();
  receipts.push({ format, pluginId: slot.plugin.pluginId, size, sha256 });
}
process.stdout.write(JSON.stringify(receipts));
