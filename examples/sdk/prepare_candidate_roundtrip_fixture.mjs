import assert from "node:assert/strict";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [directory, sdkEntry] = process.argv.slice(2);
if (!directory || process.argv.length > 4) {
  throw new Error("Usage: node examples/sdk/prepare_candidate_roundtrip_fixture.mjs NEW_DIRECTORY [SDK_ENTRY]");
}
const { migrateOstfpToNativeDraft, migrateDraftOstfpToCandidate, restoreCandidateMigrationSource } =
  await import(sdkEntry ? pathToFileURL(resolve(sdkEntry)).href : "../../sdk/typescript/dist/index.js");
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
const fixture = "04-portable-dsp.ostfp";
const original = await readFile(new URL(`../../reference/ostf-5.4.0/examples/${fixture}`, import.meta.url));
const draft = await migrateOstfpToNativeDraft(original, limits);
const candidate = await migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
const { inspection } = candidate;
const manifest = JSON.parse(Buffer.from(inspection.readMember("manifest.json").copyBytes()));
assert.ok(manifest.assets.length && manifest.history.length);
for (const { path } of [...manifest.assets, ...manifest.history]) {
  assert.deepEqual(inspection.readMember(path).copyBytes(), draft.inspection.readMember(path).copyBytes());
}
const restored = await restoreCandidateMigrationSource(candidate.output.copyBytes(), limits, limits);
assert.deepEqual(Buffer.from(restored.output.copyBytes()), original, "Fixture restores the fixed 5.4 source");
const scoreIdentity = await inspection.score.original.identify();
const expected = {
  sourceFixture: fixture,
  restoredSource: { historyId: restored.historyId, identity: restored.outputIdentity },
  candidate: { filename: "portable-dsp.candidate.ostfp", ...candidate.outputIdentity },
  score: { path: inspection.scorePath, version: inspection.score.version, ...scoreIdentity },
  standaloneScore: { filename: "portable-dsp.candidate.ostf", ...scoreIdentity },
  packageVersion: manifest.packageVersion,
  assets: manifest.assets.map(({ id, path, sha256, sizeBytes }) => ({ id, path, sha256, sizeBytes })),
  history: manifest.history,
};
await mkdir(directory);
await writeFile(join(directory, expected.candidate.filename), candidate.output.copyBytes(), { flag: "wx" });
await writeFile(join(directory, expected.standaloneScore.filename), inspection.score.original.copyBytes(), { flag: "wx" });
await writeFile(join(directory, "expected.json"), JSON.stringify(expected, null, 2) + "\n", { flag: "wx" });
console.log(resolve(directory));
