import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { createReadStream } from "node:fs";
import { readFile } from "node:fs/promises";
import { basename, dirname, extname, join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { limits, readBounded } from "../../sdk/typescript/bin/cli-input.mjs";

const args = process.argv.slice(2);
const usage = "Usage: node examples/sdk/check_studio_candidate_roundtrip.mjs EXPECTED_JSON SAVED_OSTF_OR_OSTFP EXPECTED_TITLE [SDK_ENTRY] [--subtitle EXPECTED_SUBTITLE] [--product-build BUILD_FILE]";
const [expectedPath, savedPath, title, ...options] = args;
const sdkEntry = options[0] !== undefined && !options[0].startsWith("--") ? options.shift() : undefined;
const flags = new Map();
for (let index = 0; index < options.length; index += 2) {
  const [flag, value] = [options[index], options[index + 1]];
  if (!["--subtitle", "--product-build"].includes(flag) || value === undefined || flags.has(flag)) throw new Error(usage);
  flags.set(flag, value);
}
const subtitle = flags.get("--subtitle");
const buildPath = flags.get("--product-build");
if (!expectedPath || !savedPath || !title || buildPath === "") throw new Error(usage);
const { inspectNativeCoreCandidate, inspectNativeOstfpCandidate, restoreCandidateMigrationSource } =
  await import(sdkEntry ? pathToFileURL(resolve(sdkEntry)).href : "../../sdk/typescript/dist/index.js");
const expected = JSON.parse(await readFile(expectedPath, "utf8"));

const readJson = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));

async function describeDeclaredBuild() {
  if (buildPath === undefined) return undefined;
  const digest = createHash("sha256");
  let byteLength = 0;
  for await (const chunk of createReadStream(buildPath)) {
    digest.update(chunk);
    byteLength += chunk.length;
  }
  return { filename: basename(buildPath), sha256: digest.digest("hex"), byteLength };
}

function checkScoreEdit(original, edited) {
  const originalScore = readJson(original.original);
  const savedScore = readJson(edited.original);
  if (subtitle === undefined) {
    assert.notEqual(originalScore.song.title, title, "The acceptance edit must change the title");
  }
  const song = { ...originalScore.song, title };
  if (subtitle !== undefined) {
    assert.notEqual(song.subtitle, subtitle, "The acceptance edit must change the subtitle");
    song.subtitle = subtitle;
  }
  assert.deepEqual(savedScore, { ...originalScore, song }, "Score after the controlled metadata edit");
}

async function checkStandalone() {
  const { filename, ...identity } = expected.standaloneScore;
  assert.equal(filename, "portable-dsp.candidate.ostf");
  const source = inspectNativeCoreCandidate(await readBounded(join(dirname(expectedPath), filename)), limits.maxExpandedBytes);
  assert.deepEqual(await source.original.identify(), identity, "Fixture standalone Score identity");
  assert.deepEqual(identity, { sha256: expected.score.sha256, byteLength: expected.score.byteLength },
    "Fixture standalone and package Score identities");
  const saved = inspectNativeCoreCandidate(await readBounded(savedPath), limits.maxExpandedBytes);
  checkScoreEdit(source, saved);
  console.log(JSON.stringify({ source: identity, saved: await saved.original.identify(), title, subtitle,
    declaredProductBuild: await describeDeclaredBuild() }));
}

async function checkPackage() {
  assert.equal(expected.candidate.filename, "portable-dsp.candidate.ostfp");
  const source = await inspectNativeOstfpCandidate(
    await readBounded(join(dirname(expectedPath), expected.candidate.filename)), limits);
  const saved = await inspectNativeOstfpCandidate(await readBounded(savedPath), limits);
  const sourceIdentity = await source.original.identify();
  const savedIdentity = await saved.original.identify();
  assert.equal(sourceIdentity.sha256, expected.candidate.sha256, "Fixture archive digest");
  assert.equal(sourceIdentity.byteLength, expected.candidate.byteLength, "Fixture archive length");

  checkScoreEdit(source.score, saved.score);
  const originalManifest = readJson(source.readMember("manifest.json"));
  const savedManifest = readJson(saved.readMember("manifest.json"));
  for (const key of ["packageFormat", "packageVersion", "projectId", "assets", "bindings", "migration"]) {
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
  const before = await restoreCandidateMigrationSource(source.original.copyBytes(), limits, limits);
  const after = await restoreCandidateMigrationSource(saved.original.copyBytes(), limits, limits);
  assert.equal(expected.sourceFixture, "04-portable-dsp.ostfp", "Expected fixed Portable DSP fixture");
  const lock = JSON.parse(await readFile(new URL("../../baseline.lock.json", import.meta.url), "utf8"));
  const fixedSource = lock.members.find(member => member.path === "examples/04-portable-dsp.ostfp");
  assert.ok(fixedSource, "Missing fixed source in baseline lock");
  assert.deepEqual(before.outputIdentity, { sha256: fixedSource.sha256, byteLength: fixedSource.byteLength },
    "Migration source identity from fixed 5.4 lock");
  if (expected.restoredSource !== undefined) {
    assert.deepEqual(expected.restoredSource, { historyId: before.historyId, identity: before.outputIdentity },
      "Fixture restoration expectation");
  }
  assert.equal(after.historyId, before.historyId, "Preserved migration source ID");
  assert.deepEqual(after.output.copyBytes(), before.output.copyBytes(), "Restored source ZIP");
  console.log(JSON.stringify({ source: sourceIdentity, saved: savedIdentity, score: await saved.score.original.identify(),
    restoredSource: { historyId: after.historyId, identity: after.outputIdentity },
    title, subtitle, assetsPreserved: originalManifest.assets.length, historyPreserved: originalManifest.history.length,
    declaredProductBuild: await describeDeclaredBuild() }));
}

if (extname(savedPath).toLowerCase() === ".ostf") await checkStandalone();
else await checkPackage();
