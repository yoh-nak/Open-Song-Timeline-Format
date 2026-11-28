import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { limits, readBounded } from "../../sdk/typescript/bin/cli-input.mjs";

const [expectedPath, savedPath, title, sdkEntry] = process.argv.slice(2);
if (!expectedPath || !savedPath || !title || process.argv.length > 6) {
  throw new Error("Usage: node examples/sdk/check_studio_candidate_roundtrip.mjs EXPECTED_JSON SAVED_OSTFP EXPECTED_TITLE [SDK_ENTRY]");
}
const { inspectNativeOstfpCandidate } =
  await import(sdkEntry ? pathToFileURL(resolve(sdkEntry)).href : "../../sdk/typescript/dist/index.js");
const expected = JSON.parse(await readFile(expectedPath, "utf8"));
assert.equal(expected.candidate.filename, "portable-dsp.candidate.ostfp");
const source = await inspectNativeOstfpCandidate(
  await readBounded(join(dirname(expectedPath), expected.candidate.filename)), limits);
const saved = await inspectNativeOstfpCandidate(await readBounded(savedPath), limits);
const sourceIdentity = await source.original.identify();
const savedIdentity = await saved.original.identify();
assert.equal(sourceIdentity.sha256, expected.candidate.sha256, "Fixture archive digest");
assert.equal(sourceIdentity.byteLength, expected.candidate.byteLength, "Fixture archive length");

const readJson = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));
const originalScore = readJson(source.score.original);
const savedScore = readJson(saved.score.original);
assert.notEqual(originalScore.song.title, title, "The acceptance edit must change the title");
assert.deepEqual(savedScore, { ...originalScore, song: { ...originalScore.song, title } }, "Score after the controlled title edit");

const originalManifest = readJson(source.readMember("manifest.json"));
const savedManifest = readJson(saved.readMember("manifest.json"));
for (const key of ["packageFormat", "packageVersion", "projectId", "assets", "bindings"]) {
  assert.deepEqual(savedManifest[key], originalManifest[key], `Preserved Manifest field: ${key}`);
}
const descriptorWithoutDigest = ({ sha256, ...descriptor }) => descriptor;
assert.deepEqual(savedManifest.documents.map(descriptorWithoutDigest),
  originalManifest.documents.map(descriptorWithoutDigest), "Preserved active document declarations");
for (const { path, role } of originalManifest.documents) {
  if (role === "supplement") {
    assert.deepEqual(saved.readMember(path).copyBytes(), source.readMember(path).copyBytes(), `Preserved supplement: ${path}`);
    continue;
  }
  const { productionSha256: oldProduction, score: oldPin, ...oldContent } = readJson(source.readMember(path));
  const { productionSha256: newProduction, score: newPin, ...newContent } = readJson(saved.readMember(path));
  assert.deepEqual(newContent, oldContent, `Preserved companion content: ${path}`);
  assert.deepEqual({ ...newPin, sha256: oldPin.sha256 }, oldPin, `Preserved Score pin fields: ${path}`);
  assert.equal(newProduction !== undefined, oldProduction !== undefined, `Preserved Production dependency: ${path}`);
}
for (const entry of originalManifest.history) {
  assert.deepEqual(savedManifest.history?.find(row => row.id === entry.id), entry, `Preserved history declaration: ${entry.id}`);
}
for (const { path } of [...originalManifest.assets, ...originalManifest.history]) {
  assert.deepEqual(saved.readMember(path).copyBytes(), source.readMember(path).copyBytes(), `Preserved member bytes: ${path}`);
}
console.log(JSON.stringify({ source: sourceIdentity, saved: savedIdentity, score: await saved.score.original.identify(),
  title, assetsPreserved: originalManifest.assets.length, historyPreserved: originalManifest.history.length }));
