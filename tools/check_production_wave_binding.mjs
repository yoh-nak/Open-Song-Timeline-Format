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
  const bind = () => bindOstfpProductionWave(archive, test.expected, test.limits, test.resource, test.asset, test.path, wav, test.review ?? undefined);
  if (test.error) {
    await assert.rejects(bind, error => error.diagnostic?.code === test.error, test.name);
    continue;
  }
  const edited = await bind();
  const reopened = await inspectEditionOstfp(edited.copyBytes(), test.limits);
  assert.deepEqual(reopened.unboundResources.map(row => row.resourceId), ["room"]);
  assert.deepEqual(Buffer.from(reopened.resolveResource("mix/production.json", "productionAsset", "take").copyBytes()), wav);
  assert.equal(reopened.inspectNativeAudioRegionPlacement("take-region", 64).sampleRateHz, 44_100);
  if (test.name === "history" || test.name === "reviewed-evidence") {
    const original = await readFile(join(directory, "active-evidence.ostfp"));
    const restored = await restoreCandidateHistorySnapshot(edited.copyBytes(), test.limits, test.review?.historyId ?? "reviewed", test.limits);
    assert.deepEqual(Buffer.from(restored.output.copyBytes()), original);
  }
  if (test.name === "reviewed-evidence") {
    const evidence = JSON.parse(Buffer.from(reopened.readMember("evidence/reproducibility.json").copyBytes()).toString("utf8"));
    assert.equal(evidence.assertion, "unknown");
    assert.equal(evidence.id, "bound-reproducibility");
    assert.equal(evidence.subject.bindings.at(-1).resourceId, "take");
  }
  await writeFile(join(directory, `${test.name}-bound-js.ostfp`), edited.copyBytes(), { flag: "wx" });
}
