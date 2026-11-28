import assert from "node:assert/strict";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import {
  inspectOstfp, inspectOstfpHostInventory, migrateOstfpToNativeDraft,
  projectDraftOstfpToBaseline,
} from "../../sdk/typescript/dist/index.js";

const [outputDirectory] = process.argv.slice(2);
if (!outputDirectory) throw new Error("Usage: node examples/sdk/studio_ostfp_acceptance.mjs NEW_OUTPUT_DIRECTORY");

const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
const baseline = await readFile(new URL("../../reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp", import.meta.url));
const original = await inspectOstfp(baseline, limits);
const migrated = await migrateOstfpToNativeDraft(baseline, limits);
const projected = await projectDraftOstfpToBaseline(migrated.output.copyBytes(), limits);
const cases = [
  ["baseline", original, "1.4.0", "5.4.0"],
  ["native-draft", migrated.inspection, "2.0.0-draft.1", "6.0.0-draft.1"],
  ["projected", projected.inspection, "1.4.0", "5.4.0"],
];

const report = [];
for (const [name, project, manifestVersion, scoreVersion] of cases) {
  const inventory = await inspectOstfpHostInventory(project);
  assert.equal(inventory.packageVersion, manifestVersion);
  assert.equal(inventory.score.version, scoreVersion);
  const renderer = project.storedRenderers.alternatives[0];
  assert.ok(renderer, "Expected a declared DSP fallback");
  const { assetId, savedRegionIds } = renderer;
  const binding = inventory.bindings.find(item => item.resourceKind === "productionAsset" && item.resourceId === assetId);
  assert.ok(binding, "Expected a local fallback asset");
  const identity = await project.readMember(binding.memberPath).identify();
  assert.equal(binding.sha256, identity.sha256);
  assert.equal(binding.byteLength, identity.byteLength);
  report.push({ name, inventory, fallback: { assetId, savedRegionIds, ...identity } });
}

assert.deepEqual(report[2].fallback, report[0].fallback);
await mkdir(outputDirectory);
for (const [name, project] of cases) {
  await writeFile(join(outputDirectory, name + ".ostfp"), project.original.copyBytes(), { flag: "wx" });
}
await writeFile(join(outputDirectory, "sdk-expectations.json"), JSON.stringify(report, null, 2) + "\n", { flag: "wx" });
