import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [sdk, directory] = process.argv.slice(2);
const { bindOstfpProductionWave, inspectEditionOstfp, restoreCandidateHistorySnapshot } = await import(pathToFileURL(resolve(sdk)));
const cases = JSON.parse(await readFile(join(directory, "cases.json"), "utf8"));
for (const test of cases) {
  const archive = await readFile(join(directory, `${test.name}.ostfp`));
  const wav = await readFile(join(directory, `${test.name}.wav`));
  const bind = () => bindOstfpProductionWave(archive, test.expected, test.limits, test.resource, test.asset, test.path, wav);
  if (test.error) {
    await assert.rejects(bind, error => error.diagnostic?.code === test.error, test.name);
    continue;
  }
  const edited = await bind();
  const reopened = await inspectEditionOstfp(edited.copyBytes(), test.limits);
  assert.deepEqual(reopened.unboundResources.map(row => row.resourceId), ["room"]);
  assert.deepEqual(Buffer.from(reopened.resolveResource("mix/production.json", "productionAsset", "take").copyBytes()), wav);
  assert.equal(reopened.inspectNativeAudioRegionPlacement("take-region", 64).sampleRateHz, 44_100);
  if (test.name === "history") {
    const original = await readFile(join(directory, "active-evidence.ostfp"));
    const restored = await restoreCandidateHistorySnapshot(edited.copyBytes(), test.limits, "reviewed", test.limits);
    assert.deepEqual(Buffer.from(restored.output.copyBytes()), original);
  }
  await writeFile(join(directory, `${test.name}-bound-js.ostfp`), edited.copyBytes(), { flag: "wx" });
}
