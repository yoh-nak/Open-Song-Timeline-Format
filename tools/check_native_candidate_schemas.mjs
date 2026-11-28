import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile, readdir } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [directory, ajvPath] = process.argv.slice(2);
if (!directory || !ajvPath || process.argv.length !== 4) {
  throw new Error("Usage: node tools/check_native_candidate_schemas.mjs SCHEMA_DIRECTORY AJV_2020_MODULE_PATH");
}
const { default: Ajv2020 } = await import(pathToFileURL(resolve(ajvPath)));
const readRepositoryJson = async path => JSON.parse(await readFile(new URL(`../${path}`, import.meta.url)));
const registry = await readRepositoryJson("registry/native-migration-draft-1.json");
const { releaseCandidateWireVersions: wire, target, companionVersionTransitions: transitions } = registry;
const validator = new Ajv2020({ strict: false, validateFormats: false });
const uri = name => `https://ostf.invalid/${name}`;
const names = (await readdir(directory)).filter(name => name.endsWith(".schema.json"));
for (const name of names) {
  validator.addSchema(JSON.parse(await readFile(join(directory, name))), uri(name));
}
for (const name of names) assert.ok(validator.getSchema(uri(name)), `Compile ${name}`);

function check(name, value, expected, label) {
  const validate = validator.getSchema(uri(`native-${name}.candidate.schema.json`));
  assert.ok(validate, `Missing candidate schema: ${name}`);
  assert.equal(validate(value), expected, `${label}\n${JSON.stringify(validate.errors)}`);
}

const { core } = await readRepositoryJson("sdk/fixtures/lite-collapse-cases.json");
const score = { ...core, version: wire.score.version };
check("core", score, true, "Candidate Core");
check("core", core, false, "Reject fixed Core version");
const manifest = {
  packageFormat: wire.manifest.packageFormat,
  packageVersion: wire.manifest.packageVersion,
  projectId: "candidate-check",
  title: "Candidate check",
  score: {
    path: "score.json", format: wire.score.format, version: wire.manifest.scoreVersion,
    sha256: createHash("sha256").update(JSON.stringify(score)).digest("hex"),
  },
  documents: [], assets: [], bindings: [],
};
check("ostfp-manifest", manifest, true, "Candidate Manifest");
check("ostfp-manifest", { ...manifest, packageVersion: target.manifest.packageVersion }, false, "Reject draft OSTFP");
check("ostfp-manifest", { ...manifest, score: { ...manifest.score, version: target.score.version } }, false, "Reject draft Score pin");

const documents = target.initialActiveCompanionRoles.map(role => ({
  role, family: target[role].family, version: transitions[role].candidateVersion,
  id: role, path: `${role}.json`, required: true, sha256: "0".repeat(64),
}));
check("ostfp-manifest", { ...manifest, documents }, true, "Accept all scoped candidate descriptors");
for (const document of documents) {
  const { role } = document;
  for (const version of [transitions[role].baselineVersion, target[role].version]) {
    check("ostfp-manifest", { ...manifest, documents: [{ ...document, version }] }, false, `Reject ${role} ${version}`);
  }
  check("ostfp-manifest", { ...manifest, documents: [document, { ...document, id: "duplicate", path: "duplicate.json" }] },
    false, `Reject duplicate ${role}`);
}
for (const companion of target.authorableActiveCompanions) {
  const descriptor = { ...documents[0], ...companion };
  check("ostfp-manifest", { ...manifest, documents: [descriptor] }, false, `Reject unresolved candidate role ${companion.role}`);
}
console.log(`Compiled ${names.length} schemas and checked candidate Core and Manifest version combinations.`);
