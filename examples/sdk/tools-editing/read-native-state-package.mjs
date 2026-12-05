import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { inspectEditionOstfp } from "../../../sdk/typescript/dist/index.js";

const project = await inspectEditionOstfp(await readFile(process.argv[2]), {
  maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000,
});
const receipts = [];
for (const format of ["vst3", "clap"]) {
  const chain = project.inspectProductionDeviceChain(format);
  assert.equal(chain.length, 1);
  const [slot] = chain;
  assert.equal(slot.deviceId, `${format}-gain`);
  assert.ok(slot.enabled && !slot.bypass && slot.stateBytes);
  assert.equal(slot.plugin.format, format);
  assert.equal(slot.state.status, "bound");
  const resource = project.resolveResource("production.json", "productionAsset", slot.state.assetId);
  assert.deepEqual(resource.copyBytes(), slot.stateBytes.copyBytes());
  const { byteLength: size, sha256 } = await resource.identify();
  receipts.push({ format, pluginId: slot.plugin.pluginId, size, sha256 });
}
process.stdout.write(JSON.stringify(receipts));
