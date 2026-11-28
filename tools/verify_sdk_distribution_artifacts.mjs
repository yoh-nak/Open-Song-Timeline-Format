import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile, readdir } from "node:fs/promises";
import { join } from "node:path";

const [directory] = process.argv.slice(2);
if (!directory || process.argv.length !== 3) {
  console.error("Usage: node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY");
  process.exit(2);
}

async function verify(path, identity) {
  const bytes = await readFile(path);
  assert.equal(bytes.byteLength, identity.byteLength, `Byte length: ${path}`);
  assert.equal(createHash("sha256").update(bytes).digest("hex"), identity.sha256, `SHA-256: ${path}`);
  return bytes;
}

const report = JSON.parse(await readFile(join(directory, "verification.json"), "utf8"));
const artifacts = await readdir(directory);
for (const [extension, identity] of [[".tgz", report.npmArchive], [".whl", report.pythonWheel]]) {
  const names = artifacts.filter(name => name.endsWith(extension));
  assert.equal(names.length, 1, `Expected exactly one ${extension} artifact`);
  await verify(join(directory, names[0]), identity);
}

if (report.installedDraftSchemaAndSdkChecks === "passed") {
  assert.equal(report.draftSchemaCatalog?.filename, "schema-audit.json", "Missing schema catalog identity");
  const { kind, files, wireVersions } = JSON.parse(await verify(join(directory, "schema-audit.json"), report.draftSchemaCatalog));
  assert.equal(kind, "OSTF Draft Schema Bundle Catalog");
  if (wireVersions !== undefined || report.testedDraftWireVersions !== undefined) {
    assert.ok(wireVersions, "Missing catalog wire versions");
    assert.deepEqual(report.testedDraftWireVersions, wireVersions, "Tested draft wire versions");
  }
  const schemas = join(directory, "draft-schemas");
  assert.deepEqual(files.map(entry => entry.filename).sort(), (await readdir(schemas)).sort(), "Schema snapshot membership");
  for (const entry of files) {
    assert.match(entry.filename, /^(?:LICENSE\.baseline|(?:native|ostf)-[a-z0-9.-]+\.schema\.json)$/u);
    await verify(join(schemas, entry.filename), entry);
  }
  console.log(`Verified npm, wheel and ${files.length} cataloged draft schema bundle files.`);
} else {
  assert.equal(report.installedDraftSchemaAndSdkChecks, "not-run");
  assert.equal(report.draftSchemaCatalog, null);
  assert.equal(report.testedDraftWireVersions ?? null, null);
  console.log("Verified npm and wheel artifact identities.");
}
