import { createHash } from "node:crypto";
import { readFileSync, readdirSync, statSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";
import { parseBundleReference, proposedSchemaId, requireBundlePointer, schemaReferences } from "./schema_bundle_references.mjs";

const root = fileURLToPath(new URL("../", import.meta.url));
const read = (path) => readFileSync(resolve(root, path));
const json = (path) => JSON.parse(read(path));
const sha256 = (bytes) => createHash("sha256").update(bytes).digest("hex");

const plan = json("registry/specification-plan.json");
const lock = json("baseline.lock.json");
const audit = json("registry/conformance-inventory.json");
const draft = json(plan.workingContract);
const releaseCandidate = draft.releaseCandidateWireVersions;
const decisionText = read("spec/6.0/DECISIONS.md").toString("utf8");
const editionText = read("spec/6.0/SPECIFICATION.md").toString("utf8");
const decisionRows = [...decisionText.matchAll(/^\| (D6-\d+) \| ([a-z0-9.-]+) \|/gmu)]
  .map(([, id, status]) => [id, status]);
assert.deepEqual(decisionRows, plan.decisions.map(({ id, status }) => [id, status]),
  "Decision index, order and dispositions must agree with the development registry");
const adoptedSections = [...editionText.matchAll(/^\| (D6-\d+) \|/gmu)].map(([, id]) => id);
assert.deepEqual(adoptedSections, plan.decisions.filter(({ id, status }) =>
  id !== "D6-101" && status === "adopted-for-6.0").map(({ id }) => id),
  "Each adopted rule after the wire-version decision must have exactly one implementation rule and example");
assert.equal(plan.decisions.find(decision => decision.id === "D6-101")?.status, "adopted-for-6.0");
assert.equal(plan.native6FamilyCombinationDefined, true);
assert.equal(draft.publicSchemaNamespaceProposal.status, "adopted-for-6.0");
for (const [role, transition] of Object.entries(draft.companionVersionTransitions)) {
  assert.equal(transition.releaseVersion, transition.candidateVersion, `Adopted wire version for ${role}`);
}
const conformanceText = read("spec/6.0/CONFORMANCE_AND_VERSIONING.md").toString("utf8");
const schemaTable = /^\| 文書・Manifestの役割・補助定義 \| 候補スキーマ \| 適用する版と範囲 \|\r?\n((?:\|[^\r\n]+\r?\n)+)/mu.exec(conformanceText);
assert.ok(schemaTable, "Candidate schema crosswalk table");
const documentedCandidateFiles = [...schemaTable[1].matchAll(/\| `([a-z-]+\.schema\.json)` \|/gu)]
  .map(match => match[1]).sort();
assert.deepEqual(documentedCandidateFiles, [...draft.publicSchemaNamespaceProposal.candidateFiles].sort(),
  "Candidate schema crosswalk matches the proposed public catalog");
const scope = json("sdk/SCOPE.json");
assert.equal(scope.specificationTarget, plan.targetSpecificationVersion, "SDK specification target");
assert.deepEqual(scope.candidateDistributionEvidence.wireVersions, releaseCandidate, "SDK evidence wire versions");
const npm = json("sdk/typescript/package.json");
const python = /^\[project\]\s*\n([^[]+)/mu.exec(read("sdk/python/pyproject.toml").toString("utf8"))?.[1] ?? "";
assert.equal(scope.sdkVersion, npm.version, "TypeScript SDK version");
assert.equal(scope.pythonPackageVersion, /^version = "([^"]+)"$/mu.exec(python)?.[1], "Python SDK version");
assert.equal(scope.bindings.find(binding => binding.name === "typescript")?.runtimeTarget,
  `Node.js ${npm.engines.node}`, "TypeScript package runtime target");
assert.equal(scope.bindings.find(binding => binding.name === "python")?.runtimeTarget,
  `Python ${/^requires-python = "([^"]+)"$/mu.exec(python)?.[1]}`, "Python package runtime target");
assert.equal(releaseCandidate.score.version, plan.targetSpecificationVersion, "Candidate Score version");
assert.equal(releaseCandidate.score.format, draft.target.score.format, "Candidate Score format");
assert.equal(draft.target.score.version, `${releaseCandidate.score.version}-draft.${draft.draftRevision}`,
  "Candidate Score version must correspond to the draft series");
assert.equal(releaseCandidate.manifest.packageFormat, draft.target.manifest.packageFormat, "Candidate package format");
assert.equal(releaseCandidate.manifest.scoreVersion, releaseCandidate.score.version, "Candidate Manifest Score pin");
assert.equal(draft.target.manifest.packageVersion, `${releaseCandidate.manifest.packageVersion}-draft.${draft.draftRevision}`,
  "Candidate package version must correspond to the draft series");
const archive = read(lock.archive);
if (audit.baselineVersion !== lock.sourceRelease ||
    plan.baseline.version !== lock.sourceRelease ||
    plan.baseline.archivePath !== lock.archive ||
    plan.baseline.sha256 !== lock.sha256 ||
    archive.length !== lock.byteLength ||
    sha256(archive) !== lock.sha256) {
  throw new Error("Pinned baseline identity mismatch");
}

const members = new Map(lock.members.map((member) => [member.path, member]));
assert.equal(members.size, lock.repositoryFileCount, "Pinned member count");
assert.equal(lock.members.length, members.size, "Duplicate pinned member");
for (const member of members.values()) {
  const extracted = read(resolve(root, lock.extractTo, member.path));
  assert.equal(extracted.length, member.byteLength, `Extracted member length: ${member.path}`);
  assert.equal(sha256(extracted), member.sha256, `Extracted member digest: ${member.path}`);
}
const familyKeys = new Set(plan.families.map((family) => family.key));
const contract = read(resolve(root, lock.extractTo, "docs/SDK_CONTRACT.md")).toString("utf8");
const contractRows = [...contract.matchAll(/^\| `([a-z][A-Za-z]+)` \|/gmu)].map(match => match[1]);
const statusSdk = json("STATUS.json").sdk;
const operationGroups = [
  [scope.implementedContractOperations, statusSdk.implementedMusicalContractOperations],
  [scope.partialContractOperations, statusSdk.partialContractOperations],
  [scope.unimplementedContractOperations, statusSdk.unimplementedMusicalContractOperations],
];
const recorded = [];
for (const [scoped, recordedStatus] of operationGroups) {
  assert.deepEqual([...scoped].sort(), [...recordedStatus].sort(), "SDK operation status differs between SCOPE and STATUS");
  recorded.push(...scoped);
}
assert.equal(contractRows.length, 17, "Fixed SDK Contract table");
assert.deepEqual(recorded.sort(), contractRows.sort(), "Each fixed SDK Contract operation must occur once");
const candidateCompanions = draft.companionVersionTransitions;
const plannedVersions = new Map(plan.families.map(family => [family.key, family.proposedNativeVersion]));
assert.equal(plannedVersions.get("core"), releaseCandidate.score.version);
assert.equal(plannedVersions.get("manifest"), releaseCandidate.manifest.packageVersion);
for (const role of draft.target.initialActiveCompanionRoles) {
  const transition = candidateCompanions[role];
  assert.equal(plannedVersions.get(transition.baselineFamily), transition.releaseVersion,
    `Adopted version of the rebound ${transition.baselineFamily} profile`);
}
const activeDraftCompanions = new Map([
  ...draft.target.initialActiveCompanionRoles.map(role => [role, draft.target[role]]),
  ...draft.target.authorableActiveCompanions.map(entry => [entry.role, entry]),
]);
const migrationText = read("spec/6.0/NATIVE_MIGRATION_DRAFT.md").toString("utf8");
for (const record of audit.companionDiagnosticEvidence) {
  assert.match(record.testSource, /^tools\/check_native_(draft|candidate)_schemas\.mjs$/u);
  assert.ok(record.codes.length > 0 && record.scope.trim().length > 0);
  const source = read(record.testSource).toString("utf8");
  for (const code of record.codes) {
    assert.match(code, /^[a-z]+(?:-[a-z]+)+$/u);
    assert.ok(migrationText.includes("\x60" + code + "\x60"), `Missing diagnostic in migration contract: ${code}`);
    assert.ok(source.includes(code), `Missing companion diagnostic evidence: ${code}`);
  }
}
const companionRows = [...migrationText.matchAll(
  /^\| `([^\x60]+)` \| `([^\x60]+)` (\S+) \| (\S+) \| (\S+) \| [^|]+ \|$/gmu,
)];
assert.equal(companionRows.length, Object.keys(candidateCompanions).length, "Candidate companion table row count");
assert.deepEqual(new Set(companionRows.map(([, role]) => role)), new Set(Object.keys(candidateCompanions)),
  "Candidate companion table roles");
for (const [, role, baselineFamily, baselineVersion, candidateFamily, candidateVersion] of companionRows) {
  const transition = candidateCompanions[role];
  assert.deepEqual([baselineFamily, baselineVersion, candidateFamily, candidateVersion],
    [transition.baselineFamily, transition.baselineVersion,
      transition.candidateFamily ?? activeDraftCompanions.get(role).family, transition.candidateVersion],
    `Candidate companion table version pairing for ${role}`);
}
for (const record of audit.rustReaderEvidence) {
  assert.ok(record.families.length > 0 && record.families.every(key => familyKeys.has(key)));
  assert.ok(record.scope.trim().length > 0);
  assert.match(record.testSource, /^sdk\/rust\/src\/[a-z_]+\.rs$/u);
  const source = read(record.testSource).toString("utf8");
  assert.ok(record.tests.length > 0);
  for (const name of record.tests) {
    assert.match(name, /^[a-z_][a-z_0-9]*$/u);
    assert.ok(source.includes(`fn ${name}(`), `Missing Rust evidence test: ${name}`);
  }
}
assert.deepEqual(new Set(Object.keys(audit.draftBoundaries)), familyKeys, "Draft boundary family coverage");
const fixedExchangeFamilies = Object.entries(audit.draftBoundaries)
  .filter(([, boundary]) => boundary.treatment === "baseline-only").map(([family]) => family);
assert.deepEqual(new Set(plan.fixedExchangeEntryPoints.map(entry => entry.family)), new Set(fixedExchangeFamilies),
  "Fixed exchange entry points cover the independently versioned families");
const compatibilityGuide = read(plan.familyCompatibilityGuide).toString("utf8");
const familyTable = /^\| 系列キー \| 5\.4での版 \| 候補で使う版 \| 保存・交換の扱い \|\r?\n((?:\|[^\r\n]+\r?\n)+)/mu.exec(compatibilityGuide);
assert.ok(familyTable, "Compatibility guide family table");
const rows = [...familyTable[1].matchAll(/^\| `([a-z-]+)` \| ([\d.]+) \| ([\d.]+|固定版) \| ([^|]+) \|\r?$/gmu)];
assert.equal(rows.length, familyKeys.size, "Compatibility guide family count");
const documentedVersions = new Map(rows.map(([, key, baseline, candidate]) => [key, [baseline, candidate]]));
assert.deepEqual(new Set(documentedVersions.keys()), familyKeys, "Compatibility guide family coverage");
const candidateFamilyVersions = new Map([
  ["core", releaseCandidate.score.version], ["manifest", releaseCandidate.manifest.packageVersion],
  ...Object.values(candidateCompanions).map(entry => [entry.baselineFamily, entry.candidateVersion]),
  ...draft.fullCompanionProfiles.map(row => [candidateCompanions[row.role].baselineFamily, row.version]),
]);
const treatments = new Set(["baseline-only", "inherited-schema", "draft-structure-with-inheritance",
  "draft-subset", "draft-evidence-and-history"]);
for (const [family, boundary] of Object.entries(audit.draftBoundaries)) {
  assert.ok(treatments.has(boundary.treatment), `Unknown draft treatment for ${family}`);
  assert.equal(boundary.draftReferences.length > 0, boundary.treatment !== "baseline-only", family);
  for (const reference of boundary.draftReferences) {
    const [path, heading] = reference.split(" §");
    assert.match(path, /^spec\/6\.0\/[A-Z0-9_.-]+\.md$/u);
    const lines = read(path).toString("utf8").split(/\r?\n/u);
    if (heading) assert.ok(lines.some(line => line.replace(/^#+\s+/u, "") === heading), reference);
  }
}
for (const key of Object.keys(audit.families)) {
  if (!familyKeys.has(key)) throw new Error(`Unknown family: ${key}`);
}
for (const family of plan.families) {
  const record = audit.families[family.key];
  if (!record?.nextWitness || !record.normativeMembers.length) {
    throw new Error(`Missing audit scope for ${family.key}`);
  }
  for (const path of record.normativeMembers) {
    if (!members.has(path)) throw new Error(`Unpinned normative member: ${path}`);
  }
  for (const section of record.normativeSections ?? []) {
    const [path, heading] = section.split(" §");
    if (!record.normativeMembers.includes(path) ||
        !read(resolve(root, lock.extractTo, path)).toString("utf8").split(/\r?\n/u)
          .some(line => line.replace(/^#+\s+/u, "") === heading.replace(/^(\d+) /u, "$1. "))) {
      throw new Error(`Missing pinned normative section for ${family.key}: ${section}`);
    }
  }
  const schema = family.baselineSchema;
  const treatment = audit.draftBoundaries[family.key].treatment;
  let candidateVersion = candidateFamilyVersions.get(family.key);
  if (treatment === "baseline-only") candidateVersion = "固定版";
  if (treatment === "inherited-schema") candidateVersion = family.baselineVersion;
  if (family.key === "audio-model") candidateVersion = json(schema.extractedPath).properties.profileVersion.const;
  assert.deepEqual(documentedVersions.get(family.key), [family.baselineVersion, candidateVersion],
    `Compatibility guide versions for ${family.key}`);
  if (members.get(schema.archiveMember)?.sha256 !== schema.sha256) {
    throw new Error(`Schema pin mismatch for ${family.key}`);
  }
  for (const path of record.witnessPaths) {
    if (!statSync(resolve(root, path)).isFile()) {
      throw new Error(`Witness path is not a file: ${path}`);
    }
  }
}
console.log(`Inventory references checked for ${familyKeys.size} families and ${members.size} extracted baseline members.`);

const [generatedDirectory, catalogPath] = process.argv.slice(2);
if (process.argv.length > 4) throw new Error("Usage: node tools/check_conformance_inventory.mjs [SCHEMA_DIRECTORY [NEW_CATALOG]]");
if (generatedDirectory) {
  const schema = name => json(resolve(generatedDirectory, `native-${name}.draft-1.schema.json`));
  const core = schema("core");
  const manifest = schema("ostfp-manifest");
  assert.equal(core.properties.format.const, draft.target.score.format, "Draft Core format");
  assert.equal(core.properties.version.const, draft.target.score.version, "Draft Core version");
  assert.equal(manifest.properties.packageFormat.const, draft.target.manifest.packageFormat, "Draft package format");
  assert.equal(manifest.properties.packageVersion.const, draft.target.manifest.packageVersion, "Draft package version");
  assert.equal(manifest.$defs.score.properties.version.const, draft.target.score.version, "Manifest Score pin");
  const wireVersions = {
    score: draft.target.score,
    manifest: { ...draft.target.manifest, scoreVersion: draft.target.score.version },
    optionalSupplements: draft.target.preservedOptionalSupplements,
  };
  const { initialActiveCompanionRoles, authorableActiveCompanions, preservedOptionalSupplements } = draft.target;
  const active = [...initialActiveCompanionRoles.map(role => ({ role, ...draft.target[role] })), ...authorableActiveCompanions];
  const expected = [...active, ...preservedOptionalSupplements.map(item => ({ role: "supplement", ...item, required: false }))];
  const rules = manifest.$defs.document.allOf.flatMap(rule => rule.oneOf ?? []);
  const actual = rules.map(({ properties }) => Object.fromEntries(
    Object.entries(properties).map(([key, constraint]) => [key, constraint.const])));
  const byIdentity = (a, b) => `${a.role}/${a.family}/${a.version}`.localeCompare(`${b.role}/${b.family}/${b.version}`);
  assert.deepEqual(actual.sort(byIdentity), expected.sort(byIdentity),
    "Manifest draft role and version combinations");
  assert.equal(new Set(active.map(entry => entry.role)).size, active.length, "Duplicate active draft role");
  const companionSchemas = draft.companionSchemaFiles;
  assert.deepEqual(new Set(Object.keys(companionSchemas)), new Set(active.map(entry => entry.role)), "Companion schema role coverage");
  const transitions = draft.companionVersionTransitions;
  assert.deepEqual(new Set(Object.keys(transitions)), new Set(active.map(entry => entry.role)), "Companion version transition coverage");
  const baselineFamilies = new Map(plan.families.map(family => [family.key, family]));
  for (const { role, version } of active) {
    const { baselineFamily, baselineVersion, draftMode, candidateVersion } = transitions[role];
    const family = baselineFamilies.get(baselineFamily);
    assert.ok(family, `Missing baseline family for ${role}`);
    assert.equal(baselineVersion, family.baselineVersion, `Baseline version for ${role}`);
    assert.ok(["scoped-rebind", "author-prepared-snapshot", "retain-history-and-author-evidence"].includes(draftMode),
      `Unrecognized draft transition mode for ${role}`);
    if (draftMode === "scoped-rebind") {
      assert.match(candidateVersion, /^\d+\.\d+\.\d+$/u, `Candidate version for ${role}`);
      assert.notEqual(candidateVersion, baselineVersion, `Candidate must distinguish the new Score pin for ${role}`);
      assert.equal(version, `${candidateVersion}-draft.${draft.draftRevision}`, `Candidate draft series for ${role}`);
    } else if (draftMode === "author-prepared-snapshot") {
      assert.equal(version, `${candidateVersion}-draft.${draft.draftRevision}`);
      assert.equal(transitions[role].candidateFamily, "OSTF-Prepared-Distributed-Session");
    } else {
      assert.equal(version, `${candidateVersion}-draft.${draft.draftRevision}`);
      assert.equal(transitions[role].candidateFamily, "OSTF-Package-Evidence");
    }
  }
  for (const { role, family, version } of active) {
    const files = companionSchemas[role];
    assert.ok(files.length && new Set(files).size === files.length, `Missing or duplicate companion schema file for ${role}`);
    for (const filename of files) {
      assert.match(filename, /^native-[a-z0-9-]+\.draft-1\.schema\.json$/u);
      const { profile, profileVersion } = json(resolve(generatedDirectory, filename)).properties;
      assert.equal(profile.const, family, `Draft companion family: ${filename}`);
      assert.equal(profileVersion.const, version, `Draft companion version: ${filename}`);
    }
  }
  console.log(`Generated draft version combinations checked for Core, OSTFP and ${active.length} active roles.`);
  const files = [];
  const schemaIds = new Set();
  const filenames = readdirSync(generatedDirectory).sort();
  assert.ok(filenames.includes("LICENSE.baseline"), "Missing baseline license");
  for (const filename of filenames) {
    const bytes = read(resolve(generatedDirectory, filename));
    const inheritedPath = filename === "LICENSE.baseline" ? "LICENSE" :
      filename.startsWith("ostf-") ? `schema/${filename}` : null;
    if (inheritedPath) {
      const pinned = members.get(inheritedPath);
      assert.ok(pinned, `Unpinned inherited artifact: ${filename}`);
      assert.equal(bytes.length, pinned.byteLength, filename);
      assert.equal(sha256(bytes), pinned.sha256, filename);
    } else {
      assert.match(filename, /^native-[a-z0-9-]+\.draft-1\.schema\.json$/u);
    }
    const schemaId = filename.endsWith(".schema.json") ? JSON.parse(bytes).$id : undefined;
    if (schemaId !== undefined) {
      assert.ok(inheritedPath, `A draft must not claim a public schema ID: ${filename}`);
    }
    const proposedId = inheritedPath ? undefined : proposedSchemaId(filename, draft.publicSchemaNamespaceProposal);
    const identifier = schemaId ?? proposedId;
    if (identifier) {
      assert.ok(!schemaIds.has(identifier), `Duplicate schema ID: ${identifier}`);
      schemaIds.add(identifier);
    }
    files.push({ filename, byteLength: bytes.length, sha256: sha256(bytes), inheritedPath, schemaId, proposedId });
  }
  const schemas = new Map(files.filter(file => file.filename.endsWith(".schema.json"))
    .map(({ filename }) => [filename, json(resolve(generatedDirectory, filename))]));
  const crossFileReferences = [];
  for (const [source, value] of schemas) {
    for (const reference of [...new Set(schemaReferences(value))].sort()) {
      const { target, pointer } = parseBundleReference(source, reference);
      assert.ok(schemas.has(target), `Missing schema dependency: ${source} ${reference}`);
      requireBundlePointer(schemas.get(target), pointer, source, reference);
      if (source !== target) crossFileReferences.push({ source, reference, target });
    }
  }

  if (catalogPath) {
    writeFileSync(resolve(catalogPath), JSON.stringify({
      kind: "OSTF Draft Schema Bundle Catalog", draftRevision: draft.draftRevision,
      baselineVersion: lock.sourceRelease,
      wireVersions,
      companions: active.map(entry => ({ ...entry, schemaFiles: companionSchemas[entry.role],
        transition: transitions[entry.role],
        baselineSchema: baselineFamilies.get(transitions[entry.role].baselineFamily).baselineSchema.archiveMember })),
      files, crossFileReferences,
    }, null, 2) + "\n", { flag: "wx" });
  }
  console.log(`Draft bundle identities checked for ${files.length} files and ${crossFileReferences.length} cross-file schema references.`);
}
console.log("SDK conformance was not evaluated.");
