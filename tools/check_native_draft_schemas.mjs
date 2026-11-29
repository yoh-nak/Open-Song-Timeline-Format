import { mkdtemp, readdir, readFile, rm, rmdir, writeFile } from "node:fs/promises";
import assert from "node:assert/strict";
import { join, resolve, sep } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { tmpdir } from "node:os";
import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";
import { isDeepStrictEqual } from "node:util";
import { parseBundleReference, proposedSchemaId, schemaDifferences } from "./schema_bundle_references.mjs";
const [directory, validatorModule, python, npmDirectory, pythonSite] = process.argv.slice(2);
if (!directory || !validatorModule || process.argv.length > 7 || (pythonSite && !python)) {
  throw new Error("Usage: node tools/check_native_draft_schemas.mjs SCHEMA_DIRECTORY AJV_2020_MODULE_PATH [PYTHON [NPM_DIRECTORY [PYTHON_SITE]]]");
}
const npmEntry = name => npmDirectory ? pathToFileURL(resolve(npmDirectory, name)).href
  : new URL(`../sdk/typescript/${name}`, import.meta.url).href;
const pythonSdkPath = pythonSite ? resolve(pythonSite) : fileURLToPath(new URL("../sdk/python/src", import.meta.url));
const { adoptDraftDspFallbackReplacement, adoptDraftGenerationCandidate, adoptDraftRenderReplacementCandidate, attachDraftPackageEvidence, attachDraftSessionSnapshot, authorDraftEvidence, authorDraftGenerationCandidate,
  authorDraftGenerationRequest, authorDraftGenerationOutcome, compareDraftVisitDurationLimit, initializeDraftAdoption, readDraftAdoption,
  authorDraftSessionSnapshot, ByteSequence, correlateGenerationOffer, inspectGenerationCapabilities, inspectNativeOstfpDraft,
  extractOstfpMigrationReviewCompanions, inspectGenerationSubmitBinding, inspectOstfp, inspectOstfpMigrationSource, migrateCoreToNativeDraft,
  migrateOstfpToNativeDraft, planNativeOstfpMigration,
  migrateDraftOstfpToCandidate, projectCandidateOstfpToBaseline, projectDraftCoreToBaseline, projectDraftOstfpToBaseline, restoreCandidateMigrationSource,
  restoreDraftHistorySnapshot, restoreDraftMigrationSource,
  projectDraftSessionLifecycleToBaseline, verifyBaselineSessionStateHistory,
  inspectOstfpHostInventory, verifyDraftDspFallbackReplacement } = await import(npmEntry("dist/index.js"));
const { readZip, writeStoredOstfp } = await import(npmEntry("dist/zip.js"));
const { scopedDecimalRatio } = await import(npmEntry("dist/json.js"));
const { compareDraftDecimalIntervals } = await import(npmEntry("dist/generation_exchange.js"));

const { default: Ajv2020 } = await import(pathToFileURL(resolve(validatorModule)).href);
const validator = new Ajv2020({ strict: false, allErrors: true, validateFormats: false });
const base = pathToFileURL(resolve(directory) + sep);
const uri = name => new URL(name, base).href;
const decimalInput = Buffer.from(' {"tempoChanges":[{"bpm":0.3000},{"bpm":1.875e2}],"limit":9.60e-1,"name":"0.96"}');
const decimalCases = [
  [["tempoChanges", 0, "bpm"], ["3000", "10000"]],
  [["tempoChanges", 1, "bpm"], ["1875", "10"]],
  [["limit"], ["960", "1000"]],
  [["name"], "SDK.INVALID_STRUCTURE"],
  [["tempoChanges", 2, "bpm"], "SDK.INVALID_STRUCTURE"],
];
const boundedDecimalInput = Buffer.from('{"bpm":0e-769}');
function checkDecimal(input, path, expected) {
  try {
    const ratio = scopedDecimalRatio(input, path).map(String);
    if (!isDeepStrictEqual(ratio, expected)) throw new Error(`Unexpected decimal ratio at ${JSON.stringify(path)}`);
  } catch (error) {
    if (typeof expected !== "string" || error.diagnostic?.code !== expected) throw error;
  }
}
for (const [path, expected] of decimalCases) checkDecimal(decimalInput, path, expected);
checkDecimal(boundedDecimalInput, ["bpm"], "SDK.NUMBER_RANGE");
const extremeTempo = '{"ppq":960,"timeline":{"tempoChanges":[{"bpm":1e-320}]}}';
const extremeLimit = '{"maxDurationSeconds":1e-320}';
const accumulatedTempo = '{"ppq":960,"timeline":{"tempoChanges":[' +
  [3, 5, 7, 11, 13, 17, 19, 23].map(prime =>
    `{"bpm":${BigInt(prime) ** BigInt(Math.floor(100 / Math.log10(prime)))}e-110}`).join(",") + ']}}';
const segmentedTempo = '{"ppq":960,"timeline":{"tempoChanges":[{"bpm":62.5},{"bpm":187.5}]}}';
const comparisonCases = [
  [segmentedTempo, [[0, 960], [1, 750]], '{"limit":1.21}', "within-limit"],
  [segmentedTempo, [[1, 750], [0, 960]], '{"limit":1.2099999999999997}', "incompatible"],
  [accumulatedTempo, Array.from({ length: 8 }, (_, index) => [index, 1]), '{"limit":1}', "SDK.NUMBER_RANGE"],
  [segmentedTempo, Array.from({ length: 129 }, () => [0, 1]), '{"limit":1}', "SDK.RESOURCE_LIMIT"],
];
const visitDecimalScore = JSON.stringify({ format: "OSTF", version: "5.4.0", ppq: 960,
  timeline: { duration: 3840, sections: [{ id: "early", start: 0, duration: 960 }, { id: "late", start: 1920, duration: 960 }],
    tempoChanges: [{ at: 0, bpm: 62.5 }, { at: 1920, bpm: 240 }] },
  performancePlans: [{ id: "plan", mode: "orderedFinite", visits: [
    { id: "selected", ordinal: 1, sourceSectionIds: ["late", "early"] },
    { id: "first", ordinal: 0, sourceRange: { start: 960, duration: 960 } },
  ] }],
});
const visitDecimalCases = [
  [960, 1920, '{"limit":1.21}', "within-limit"],
  [960, 1920, '{"limit":1.2099999999999997}', "incompatible"],
  [1440, 960, '{"limit":0.605}', "within-limit"],
  [959, 1920, '{"limit":10}', "SDK.UNRESOLVED_RESOURCE"],
  [960, 1920, '{}', "SDK.INVALID_STRUCTURE"],
  [960, 1920, '{"limit":1.21}', "SDK.RESOURCE_LIMIT", visitDecimalScore, 32],
  [960, 1920, '{"limit":1.21}', "within-limit", visitDecimalScore.replace('"5.4.0"', '"6.0.0-draft.1"')],
  [960, 1920, '{"limit":1.21}', "within-limit", visitDecimalScore.replace('"5.4.0"', '"6.0.0"')],
  [960, 1920, '{"limit":1.21}', "SDK.UNSUPPORTED_FORMAT", visitDecimalScore.replace('"5.4.0"', '"6.1.0"')],
  [960, 1920, '{"limit":1.21}', "SDK.UNSUPPORTED_FORMAT", visitDecimalScore.replace('"OSTF"', '"OTHER"')],
];
const tempoChangeScore = JSON.parse(visitDecimalScore);
tempoChangeScore.timeline.tempoChanges.splice(1, 0, { at: 480, bpm: 125 });
const missingTempoScore = structuredClone(tempoChangeScore);
missingTempoScore.timeline.tempoChanges.shift();
const denseTempoScore = JSON.parse(visitDecimalScore);
denseTempoScore.timeline.tempoChanges = Array.from({ length: 129 }, (_, at) => ({ at, bpm: 240 }));
visitDecimalCases.push(
  [960, 1920, '{"limit":0.97}', "within-limit", JSON.stringify(tempoChangeScore)],
  [960, 1920, '{"limit":0.9699999999999999}', "incompatible", JSON.stringify(tempoChangeScore)],
  [960, 1920, '{"limit":0.1}', "SDK.UNRESOLVED_RESOURCE", JSON.stringify(missingTempoScore)],
  [2400, 480, '{"limit":0.24}', "within-limit", JSON.stringify(missingTempoScore)],
  [1920, 128, '{"limit":1}', "within-limit", JSON.stringify(denseTempoScore)],
  [1920, 129, '{"limit":1}', "SDK.RESOURCE_LIMIT", JSON.stringify(denseTempoScore)],
);
for (const [start, length, offer, expected, scoreText = visitDecimalScore, maxBytes = 100000] of visitDecimalCases) {
  let actual;
  try {
    actual = compareDraftVisitDurationLimit(Buffer.from(scoreText), Buffer.from(offer.replace('"limit"', '"maxDurationSeconds"')),
      maxBytes, { performancePlanId: "plan", visitId: "selected", startTick: start, durationTicks: length });
  } catch (error) {
    if (!error.diagnostic?.code) throw error;
    actual = error.diagnostic.code;
  }
  if (actual !== expected) throw new Error(`Unexpected TypeScript Visit comparison: ${actual}, expected ${expected}`);
}
for (const [scoreText, intervals, limitText, expected] of comparisonCases) {
  let actual;
  try {
    actual = compareDraftDecimalIntervals(Buffer.from(scoreText), intervals.map(([tempoIndex, tickCount]) => ({
      tempoIndex, tickCount,
    })), Buffer.from(limitText), ["limit"]);
  } catch (error) {
    if (!error.diagnostic?.code) throw error;
    actual = error.diagnostic.code;
  }
  if (actual !== expected) throw new Error(`Unexpected TypeScript accumulated comparison: ${actual}, expected ${expected}`);
}
try {
  compareDraftDecimalIntervals(Buffer.from(extremeTempo), [{ tempoIndex: 0, tickCount: 960 }], Buffer.from(extremeLimit), ["maxDurationSeconds"]);
  throw new Error("Accepted a duration comparison above the arithmetic ceiling");
} catch (error) {
  if (error.diagnostic?.code !== "SDK.NUMBER_RANGE" || !error.message.includes("2048")) throw error;
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
import json
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import SdkError, compare_draft_visit_duration_limit
from ostf_sdk._json import _scoped_decimal_ratio
from ostf_sdk._generation_exchange import _compare_draft_decimal_intervals
cases, extreme_tempo, extreme_limit, comparison_cases, visit_score, visit_cases = json.load(sys.stdin)
for source, path, expected in cases:
    try:
        actual = list(map(str, _scoped_decimal_ratio(source.encode(), tuple(path))))
    except SdkError as error:
        actual = error.diagnostic.code
    if actual != expected:
        raise RuntimeError(f"Unexpected scoped decimal {path}: {actual}")
try:
    _compare_draft_decimal_intervals(extreme_tempo.encode(), [(0, 960)], extreme_limit.encode(), ("maxDurationSeconds",))
except SdkError as error:
    if error.diagnostic.code != "SDK.NUMBER_RANGE" or "2048" not in str(error):
        raise
else:
    raise RuntimeError("Accepted a duration comparison above the arithmetic ceiling")
for score, intervals, offer, expected in comparison_cases:
    try:
        actual = _compare_draft_decimal_intervals(score.encode(), intervals, offer.encode(), ("limit",))
    except SdkError as error:
        actual = error.diagnostic.code
    if actual != expected:
        raise RuntimeError(f"Unexpected Python accumulated comparison: {actual}, expected {expected}")
for start, length, offer, expected, *options in visit_cases:
    try:
        score = options[0] if options else visit_score
        max_bytes = options[1] if len(options) > 1 else 100000
        actual = compare_draft_visit_duration_limit(score.encode(), offer.replace('"limit"', '"maxDurationSeconds"').encode(),
            max_bytes, performance_plan_id="plan", visit_id="selected", start_tick=start, duration_ticks=length)
    except SdkError as error:
        actual = error.diagnostic.code
    if actual != expected:
        raise RuntimeError(f"Unexpected Python Visit comparison: {actual}, expected {expected}")
`, pythonSdkPath], {
    input: JSON.stringify([[...decimalCases.map(([path, expected]) => [decimalInput.toString(), path, expected]),
      [boundedDecimalInput.toString(), ["bpm"], "SDK.NUMBER_RANGE"]], extremeTempo, extremeLimit, comparisonCases,
    visitDecimalScore, visitDecimalCases]), encoding: "utf8",
  });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Python decimal checks failed: ${result.stderr}`);
}
console.log(`PASS scoped decimal tokens and accumulated durations (${python ? "TypeScript and Python" : "TypeScript"})`);

async function readRepositoryJson(path) {
  return JSON.parse(await readFile(new URL(`../${path}`, import.meta.url)));
}

const lock = await readRepositoryJson("baseline.lock.json");
const migration = await readRepositoryJson("registry/native-migration-draft-1.json");
for (const { baselinePath, draftFile, differences } of migration.schemaInheritance) {
  const entry = lock.members.find(member => member.path === baselinePath);
  const bytes = await readFile(new URL(`../${lock.extractTo}/${baselinePath}`, import.meta.url));
  if (!entry || entry.byteLength !== bytes.length || entry.sha256 !== createHash("sha256").update(bytes).digest("hex")) {
    throw new Error(`Baseline identity mismatch: ${baselinePath}`);
  }
  const pointers = Object.values(differences).flat();
  const declared = new Set(pointers);
  if (declared.size !== pointers.length || declared.has("")) throw new Error(`Invalid inheritance ledger: ${draftFile}`);
  const draft = JSON.parse(await readFile(new URL(draftFile, base)));
  const actual = new Set(schemaDifferences(JSON.parse(bytes), draft, declared));
  const unexpected = [...actual].filter(pointer => !declared.has(pointer));
  const unchanged = pointers.filter(pointer => !actual.has(pointer));
  if (unexpected.length || unchanged.length) {
    throw new Error(`${draftFile}: unlisted differences ${JSON.stringify(unexpected)}, unchanged declarations ${JSON.stringify(unchanged)}`);
  }
  console.log(`PASS ${draftFile} pinned baseline inheritance`);
}

const bundle = new Map();
for (const name of await readdir(base)) {
  if (name.endsWith(".schema.json")) bundle.set(name, JSON.parse(await readFile(new URL(name, base))));
}
const identifiedValidator = new Ajv2020({ strict: false, allErrors: true, validateFormats: false });
const rehearsalIds = new Map([...bundle].map(([name, schema]) => [name, schema.$id ??
  proposedSchemaId(name, migration.publicSchemaNamespaceProposal)]));

function identifyDraftReferences(value, name) {
  if (!value || typeof value !== "object") return;
  if (typeof value.$ref === "string") {
    const { target } = parseBundleReference(name, value.$ref);
    if (target !== name) {
      const id = rehearsalIds.get(target);
      if (!id) throw new Error(`Missing rehearsal schema ID: ${target}`);
      const hash = value.$ref.indexOf("#");
      value.$ref = id + (hash === -1 ? "" : value.$ref.slice(hash));
    }
  }
  for (const child of Object.values(value)) identifyDraftReferences(child, name);
}

for (const [name, schema] of bundle) {
  validator.addSchema(schema, uri(name));
  const identified = structuredClone(schema);
  if (!identified.$id) {
    identified.$id = rehearsalIds.get(name);
    identifyDraftReferences(identified, name);
  }
  identifiedValidator.addSchema(identified);
}
for (const [name, id] of rehearsalIds) {
  if (!identifiedValidator.getSchema(id)) throw new Error(`Schema could not be compiled by rehearsal ID: ${name}`);
}
console.log(`PASS compiled ${rehearsalIds.size} schemas with offline rehearsal IDs`);

const roleSchemas = new Map(migration.target.initialActiveCompanionRoles.map(role => [role, migration.companionSchemaFiles[role][0]]));
const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
let failures = 0;
function check(schema, value, label, expectedValid = true, engine = validator) {
  const validate = engine.getSchema(uri(schema));
  if (!validate) throw new Error(`Missing schema: ${schema}`);
  const result = validate(value);
  if (engine === validator && identifiedValidator.getSchema(rehearsalIds.get(schema))(value) !== result) {
    throw new Error(`Schema ID rehearsal changed validation: ${label}`);
  }
  if (result === expectedValid) console.log(`PASS ${label}`);
  else {
    failures++;
    console.error(`FAIL ${label}\n${JSON.stringify(validate.errors, null, 2)}`);
  }
}

for (const name of ["03-musical-expression", "04-portable-dsp", "05-dsp-fallback"]) {
  const fixture = new URL(`../reference/ostf-5.4.0/examples/${name}.ostfp`, import.meta.url);
  const { inspection } = await migrateOstfpToNativeDraft(await readFile(fixture), limits);
  const member = path => JSON.parse(new TextDecoder().decode(inspection.readMember(path).copyBytes()));
  const manifest = member("manifest.json");
  check("native-ostfp-manifest.draft-1.schema.json", manifest, `${name}/manifest.json`);
  check("native-core.draft-1.schema.json", member(inspection.scorePath), `${name}/${inspection.scorePath}`);
  for (const { role, path } of manifest.documents) {
    const schema = roleSchemas.get(role);
    if (schema) check(schema, member(path), `${name}/${path}`);
  }
}
for (const [name, path] of [
  ["09-reproducibility", "reproducibility.json"],
  ["10-generative-portable-project", "generation.json"],
  ["12-generation-candidate", "generation.json"],
]) {
  const bytes = await readFile(new URL(`../reference/ostf-5.4.0/examples/${name}.ostfp`, import.meta.url));
  const source = await inspectOstfpMigrationSource(bytes, limits);
  const plan = planNativeOstfpMigration(source);
  if (plan.eligible || plan.blockers.length !== 1 ||
      plan.blockers[0].code !== "draft-evidence-reissue-required" || plan.blockers[0].path !== path ||
      !Buffer.from(plan.original.copyBytes()).equals(bytes)) {
    throw new Error(`Incorrect evidence migration preflight: ${name}`);
  }
  const options = name === "09-reproducibility" ? { archiveReproducibilityPath: path } : { archiveGenerationPath: path };
  const archived = planNativeOstfpMigration(source, options);
  if (!archived.eligible) throw new Error(`Archival migration still blocked: ${name}`);
  const migrated = await migrateOstfpToNativeDraft(bytes, limits, options);
  const restored = await restoreDraftMigrationSource(migrated.output.copyBytes(), limits, limits);
  if (migrated.inspection.memberPaths.includes(path) || !Buffer.from(restored.output.copyBytes()).equals(bytes)) {
    throw new Error(`Archival migration did not preserve the exact source: ${name}`);
  }
  if (python) {
    const result = spawnSync(python, ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (OstfpLimits, inspect_ostfp_migration_source, plan_native_ostfp_migration,
                      migrate_ostfp_to_native_draft, restore_draft_migration_source)
name, path = sys.argv[2:]
data = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
plan = plan_native_ostfp_migration(inspect_ostfp_migration_source(data, limits))
assert not plan.eligible
assert [(item.code, item.path) for item in plan.blockers] == [("draft-evidence-reissue-required", path)]
assert plan.original.copy_bytes() == data
option = "archive_reproducibility_path" if name == "09-reproducibility" else "archive_generation_path"
migrated = migrate_ostfp_to_native_draft(data, limits, **{option: path})
assert path not in migrated.inspection.member_paths
assert restore_draft_migration_source(migrated.output.copy_bytes(), limits, limits).output.copy_bytes() == data
`, pythonSdkPath, name, path], { input: bytes, encoding: "utf8" });
    if (result.error) throw result.error;
    if (result.status !== 0) throw new Error(`Python evidence migration failed (${name}): ${result.stderr}`);
  }
  console.log(`PASS fixed evidence migration boundary: ${name} (${python ? "TypeScript and Python" : "TypeScript"})`);
}
const historyFixture = new URL("../reference/ostf-5.4.0/examples/03-musical-expression.ostfp", import.meta.url);
const originalHistoryFixture = await readFile(historyFixture);
const { inspection } = await migrateOstfpToNativeDraft(originalHistoryFixture, limits);
const candidate = JSON.parse(new TextDecoder().decode(inspection.readMember("manifest.json").copyBytes()));
const manifestSchema = "native-ostfp-manifest.draft-1.schema.json";
for (const kind of ["generationResource", "reproducibilityResource"]) {
  const invalid = structuredClone(candidate);
  invalid.bindings.push({ documentPath: "evidence.json", resourceKind: kind, resourceId: "source", assetId: "asset" });
  check(manifestSchema, invalid, `draft manifest rejects ${kind}`, false);
}
const missingOwner = structuredClone(candidate);
missingOwner.documents = missingOwner.documents.filter(row => row.role !== "expression");
missingOwner.bindings.push({ documentPath: "expression.json", resourceKind: "expressionResource",
  resourceId: "source", assetId: "asset" });
check(manifestSchema, missingOwner, "draft manifest requires Expression for expressionResource binding", false);
const wrap = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limits.maxExpandedBytes);
const core = JSON.parse(await readFile(new URL("../sdk/fixtures/lite-collapse-cases.json", import.meta.url))).core;
const score = wrap({ ...core, version: "6.0.0-draft.1", document: { id: "song", revisionId: "r1" },
  performancePlans: [{ id: "plan", mode: "orderedFinite", defaultRealization: "fixed",
    visits: [{ id: "start", ordinal: 0, sourceRange: { start: 0, duration: 960 }, parts: [] }] }] });
const scoreIdentity = await score.identify();
const bareManifest = { packageFormat: "OSTFP", packageVersion: "2.0.0-draft.1", projectId: "schema-check",
  title: "Schema check", score: { path: "score.json", format: "OSTF", version: "6.0.0-draft.1", sha256: scoreIdentity.sha256 },
  documents: [], assets: [], bindings: [] };
const bare = writeStoredOstfp("score.json", ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64),
  wrap(bareManifest), score, [], limits);
const draftRoleDescriptors = [
  ...migration.target.initialActiveCompanionRoles.map(role => ({ role, ...migration.target[role] })),
  ...migration.target.authorableActiveCompanions,
];
const invalidRolePackages = [];
const roleDiagnostics = new Map();
const descriptorBody = wrap({});
const descriptorHash = (await descriptorBody.identify()).sha256;
for (const active of draftRoleDescriptors) {
  const descriptor = { id: "companion", path: "companion.json", sha256: descriptorHash, ...active };
  const wrongVersion = { ...descriptor, version: active.version.replace(/-draft\.1$/u, "") };
  const wrongVersionManifest = { ...bareManifest, documents: [wrongVersion] };
  check(manifestSchema, { ...bareManifest, documents: [descriptor] }, `draft Manifest accepts the ${active.role} descriptor`);
  check(manifestSchema, wrongVersionManifest, `draft Manifest rejects a wrong ${active.role} version`, false);
  check(manifestSchema, { ...bareManifest, documents: [{ ...descriptor, family: "OSTF-Mismatched" }] },
    `draft Manifest rejects a wrong ${active.role} family`, false);
  check(manifestSchema, { ...bareManifest, documents: [descriptor, { ...descriptor, id: "second", path: "second.json" }] },
    `draft Manifest rejects duplicate ${active.role} roles`, false);
  const packageBytes = writeStoredOstfp("score.json", ByteSequence.capture(
    Buffer.from("application/vnd.ostf-project+zip"), 64), wrap(wrongVersionManifest), score,
    [[descriptor.path, descriptorBody]], limits);
  invalidRolePackages.push([`runtime rejects a wrong ${active.role} version`, packageBytes, "SDK.INVALID_MANIFEST"]);
  const second = { ...descriptor, id: "second", path: "second.json" };
  const duplicateManifest = { ...bareManifest, documents: [descriptor, second] };
  const duplicateArchive = writeStoredOstfp("score.json", ByteSequence.capture(
    Buffer.from("application/vnd.ostf-project+zip"), 64), wrap(duplicateManifest), score,
    [[descriptor.path, descriptorBody], [second.path, descriptorBody]], limits);
  const label = `runtime rejects duplicate ${active.role} roles before payload parsing`;
  invalidRolePackages.push([label, duplicateArchive, "SDK.INVALID_MANIFEST"]);
  roleDiagnostics.set(label, `Duplicate draft companion role: ${active.role}.`);
}
const fixedVersions = [migration.baseline.manifest.packageVersion, migration.baseline.score.version];
const draftVersions = [migration.target.manifest.packageVersion, migration.target.score.version];
const versionCases = [];
for (const [label, packageVersion, descriptorVersion, memberVersion, expected] of [
  ["pinned baseline", ...fixedVersions, fixedVersions[1], "baseline"],
  ["native draft", ...draftVersions, draftVersions[1], "draft"],
  ["draft Manifest with baseline Score", draftVersions[0], fixedVersions[1], fixedVersions[1], null],
  ["baseline Manifest with draft Score", fixedVersions[0], draftVersions[1], draftVersions[1], null],
  ["draft descriptor over baseline bytes", ...draftVersions, fixedVersions[1], null],
  ["baseline descriptor over draft bytes", ...fixedVersions, draftVersions[1], null],
  ["unissued versions", "2.0.0", "6.0.0", "6.0.0", null],
]) {
  const member = wrap({ ...core, version: memberVersion });
  const declared = { ...bareManifest, packageVersion, score: { ...bareManifest.score,
    version: descriptorVersion, sha256: (await member.identify()).sha256 } };
  const archive = writeStoredOstfp(declared.score.path, ByteSequence.capture(
    Buffer.from("application/vnd.ostf-project+zip"), 64), wrap(declared), member, [], limits);
  const bytes = archive.copyBytes();
  for (const [reader, inspect] of [["baseline", inspectOstfp], ["draft", inspectNativeOstfpDraft]]) {
    try {
      const opened = await inspect(bytes, limits);
      if (reader !== expected || !Buffer.from(opened.original.copyBytes()).equals(bytes)) {
        throw new Error(`Unexpected ${reader} acceptance or byte change: ${label}`);
      }
    } catch (error) {
      if (reader === expected || error.diagnostic?.code !== "SDK.UNSUPPORTED_FORMAT") throw error;
    }
  }
  versionCases.push({ label, expected, archive: Buffer.from(bytes).toString("base64") });
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
from base64 import b64decode
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_draft, inspect_ostfp
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
for case in json.load(sys.stdin):
    data = b64decode(case["archive"])
    for reader, inspect in (("baseline", inspect_ostfp), ("draft", inspect_native_ostfp_draft)):
        try:
            opened = inspect(data, limits)
        except SdkError as error:
            assert reader != case["expected"] and error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", case["label"]
        else:
            assert reader == case["expected"] and opened.original.copy_bytes() == data, case["label"]
`, pythonSdkPath], { input: JSON.stringify(versionCases), encoding: "utf8" });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Python Manifest/Score version checks failed: ${result.stderr}`);
}
console.log(`PASS ${versionCases.length} Manifest/Score version combinations (${python ? "TypeScript and Python" : "TypeScript"})`);
const migrationRef = { sourceHistoryId: "missing-source" };
check(manifestSchema, { ...bareManifest, migration: migrationRef }, "Manifest requires history with migration", false);
const danglingMigration = { ...bareManifest, migration: migrationRef, history: [] };
check(manifestSchema, danglingMigration, "Manifest schema accepts the shape of a migration reference");
const danglingPackage = writeStoredOstfp("score.json",
  ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64), wrap(danglingMigration), score, [], limits);
const caseMismatch = { ...bareManifest, score: { ...bareManifest.score, path: "Score.json" } };
check(manifestSchema, caseMismatch, "Manifest accepts the shape of a case-sensitive path");
const mismatchedPackage = writeStoredOstfp("score.json",
  ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64), wrap(caseMismatch), score, [], limits);
const mime = ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64);
const editedTitle = "Current Expression project";
const editedHistoryFixture = writeStoredOstfp(inspection.scorePath, mime, wrap({ ...candidate, title: editedTitle }),
  inspection.readMember(inspection.scorePath),
  inspection.memberPaths.filter(path => !["mimetype", "manifest.json", inspection.scorePath].includes(path))
    .map(path => [path, inspection.readMember(path)]), limits).copyBytes();
const restoredHistory = await restoreDraftMigrationSource(editedHistoryFixture, limits, limits);
const projectedHistory = await projectDraftOstfpToBaseline(editedHistoryFixture, limits);
const projectedManifest = JSON.parse(Buffer.from(projectedHistory.inspection.readMember("manifest.json").copyBytes()));
if (!Buffer.from(restoredHistory.output.copyBytes()).equals(originalHistoryFixture) ||
    !Buffer.from(projectedHistory.original.copyBytes()).equals(editedHistoryFixture) ||
    projectedManifest.title !== editedTitle || "history" in projectedManifest || "migration" in projectedManifest ||
    !projectedHistory.omittedHistoryIds.includes(restoredHistory.historyId)) {
  throw new Error("TypeScript confused exact source restoration with current-state projection");
}
for (const historyLimits of [
  { ...limits, maxArchiveBytes: originalHistoryFixture.length - 1 },
  { ...limits, maxExpandedBytes: 1 },
  { ...limits, maxMembers: 1 },
]) {
  try {
    await restoreDraftMigrationSource(editedHistoryFixture, limits, historyLimits);
    throw new Error("Opened migration history above its independent bounds");
  } catch (error) {
    if (error.diagnostic?.code !== "SDK.RESOURCE_LIMIT") throw error;
  }
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
import json
import sys
from dataclasses import replace
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, project_draft_ostfp_to_baseline, restore_draft_migration_source
original = Path(sys.argv[2]).read_bytes()
draft = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
restored = restore_draft_migration_source(draft, limits, limits)
projected = project_draft_ostfp_to_baseline(draft, limits)
manifest = json.loads(projected.inspection.read_member("manifest.json").copy_bytes())
if (restored.output.copy_bytes() != original or projected.original.copy_bytes() != draft or
        manifest["title"] != sys.argv[3] or "history" in manifest or "migration" in manifest or
        restored.history_id not in projected.omitted_history_ids):
    raise RuntimeError("Python confused exact source restoration with current-state projection")
for history_limits in (replace(limits, max_archive_bytes=len(original) - 1),
                       replace(limits, max_expanded_bytes=1), replace(limits, max_members=1)):
    try:
        restore_draft_migration_source(draft, limits, history_limits)
    except SdkError as error:
        if error.diagnostic.code != "SDK.RESOURCE_LIMIT":
            raise
    else:
        raise RuntimeError("Opened migration history above its independent bounds")
`, pythonSdkPath, fileURLToPath(historyFixture), editedTitle],
    { input: editedHistoryFixture, encoding: "utf8" });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Python history restore/projection check failed: ${result.stderr}`);
}
console.log(`PASS independent history bounds, exact restoration and current-state projection (${python ? "TypeScript and Python" : "TypeScript"})`);
const sourceHistory = candidate.history.find(row => row.id === candidate.migration.sourceHistoryId);
const historyCases = [
  ["non-ZIP history payload", wrap({ format: "OSTF" }), "1.4.0", "SDK.INVALID_PACKAGE_HEADER"],
  ["nested ZIP disagrees with history version", bare, "1.4.0", "SDK.INVALID_MANIFEST"],
  ["history is declared as an unsupported version", inspection.readMember(sourceHistory.path), "2.0.0-draft.1", "SDK.UNSUPPORTED_FORMAT"],
  ["draft snapshot is restored only by the snapshot API", bare, "2.0.0-draft.1", "SDK.UNSUPPORTED_FORMAT", ""],
  ["standalone Core is ineligible for project restoration", score, "6.0.0-draft.1", "SDK.UNRESOLVED_RESOURCE", "SDK.UNSUPPORTED_FORMAT", "core"],
];
if (python) {
  const compressed = spawnSync(python, ["-I", "-c", `
import io, sys
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED

out = io.BytesIO()
with ZipFile(io.BytesIO(sys.stdin.buffer.read())) as original, ZipFile(out, "w") as snapshot:
    for name in original.namelist():
        method = ZIP_DEFLATED if name == "score.json" else ZIP_STORED
        snapshot.writestr(name, original.read(name), compress_type=method)
with ZipFile(out) as snapshot:
    score = snapshot.getinfo("score.json")
    assert score.compress_type == ZIP_DEFLATED and score.compress_size < score.file_size
sys.stdout.buffer.write(out.getvalue())
`], { input: Buffer.from(bare.copyBytes()) });
  if (compressed.error) throw compressed.error;
  if (compressed.status !== 0) throw new Error(`Could not build Deflate snapshot: ${compressed.stderr}`);
  historyCases.push(["Deflate snapshot preserves ZIP bytes and exact limits",
    ByteSequence.capture(compressed.stdout, limits.maxArchiveBytes), "2.0.0-draft.1", "SDK.UNSUPPORTED_FORMAT", ""]);
}
for (const [label, replacement, declaredVersion, expected, snapshotCode, kind = "project"] of historyCases) {
  const replacementIdentity = await replacement.identify();
  const historyManifest = { ...candidate,
    history: candidate.history.map(row => row === sourceHistory
      ? { ...row, kind, formatVersion: declaredVersion, ...replacementIdentity } : row) };
  if (kind === "core") delete historyManifest.migration;
  const input = writeStoredOstfp(inspection.scorePath, mime, wrap(historyManifest), inspection.readMember(inspection.scorePath),
    inspection.memberPaths.filter(path => !["mimetype", "manifest.json", inspection.scorePath].includes(path))
      .map(path => [path, path === sourceHistory.path ? replacement : inspection.readMember(path)]), limits).copyBytes();
  const opened = await inspectNativeOstfpDraft(input, limits);
  if (!Buffer.from(opened.readMember(sourceHistory.path).copyBytes()).equals(replacement.copyBytes()) ||
      !(await projectDraftOstfpToBaseline(input, limits)).omittedHistoryIds.includes(sourceHistory.id)) {
    throw new Error(`TypeScript lost opaque history: ${label}`);
  }
  try {
    await restoreDraftMigrationSource(input, limits, limits);
    throw new Error(`TypeScript unexpectedly restored history: ${label}`);
  } catch (error) {
    if (error.diagnostic?.code !== expected) throw error;
  }
  const expectedSnapshotCode = snapshotCode ?? "SDK.UNSUPPORTED_FORMAT";
  try {
    const snapshot = await restoreDraftHistorySnapshot(input, limits, sourceHistory.id, limits);
    if (expectedSnapshotCode || !Buffer.from(snapshot.output.copyBytes()).equals(replacement.copyBytes()) ||
        !isDeepStrictEqual(snapshot.outputIdentity, replacementIdentity)) {
      throw new Error("TypeScript did not restore the exact draft snapshot");
    }
  } catch (error) {
    if (!expectedSnapshotCode || error.diagnostic?.code !== expectedSnapshotCode) throw error;
  }
  let snapshotBounds;
  if (!expectedSnapshotCode) {
    const members = await readZip(replacement, limits);
    snapshotBounds = {
      maxArchiveBytes: replacement.byteLength,
      maxExpandedBytes: [...members.values()].reduce((total, member) => total + member.byteLength, 0),
      maxMembers: members.size,
    };
    await restoreDraftHistorySnapshot(input, limits, sourceHistory.id, snapshotBounds);
    for (const key of Object.keys(snapshotBounds)) {
      try {
        await restoreDraftHistorySnapshot(input, limits, sourceHistory.id,
          { ...snapshotBounds, [key]: snapshotBounds[key] - 1 });
        throw new Error(`TypeScript restored a snapshot above ${key}`);
      } catch (error) {
        if (error.diagnostic?.code !== "SDK.RESOURCE_LIMIT") throw error;
      }
    }
  }
  if (python) {
    const result = spawnSync(python, ["-I", "-c", `
import json, sys
from dataclasses import replace
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_draft, project_draft_ostfp_to_baseline, restore_draft_history_snapshot, restore_draft_migration_source
history_id, path, expected, snapshot_code, bounds_json = sys.argv[2:]
source = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
opened = inspect_native_ostfp_draft(source, limits)
entry = next(row for row in opened.history.entries if row.id == history_id)
member = opened.read_member(path).identify()
if (member.sha256 != entry.sha256 or member.byte_length != entry.byte_length or
        history_id not in project_draft_ostfp_to_baseline(source, limits).omitted_history_ids):
    raise RuntimeError("Python lost opaque history")
try:
    restore_draft_migration_source(source, limits, limits)
except SdkError as error:
    if error.diagnostic.code != expected:
        raise
else:
    raise RuntimeError("Python unexpectedly restored history")
try:
    snapshot = restore_draft_history_snapshot(source, limits, history_id, limits)
except SdkError as error:
    if not snapshot_code or error.diagnostic.code != snapshot_code:
        raise
else:
    if snapshot_code or snapshot.output.copy_bytes() != opened.read_member(path).copy_bytes() or snapshot.output_identity != member:
        raise RuntimeError("Python did not restore the exact draft snapshot")
if bounds_json:
    bounds = json.loads(bounds_json)
    exact = OstfpLimits(max_archive_bytes=bounds["maxArchiveBytes"],
                        max_expanded_bytes=bounds["maxExpandedBytes"], max_members=bounds["maxMembers"])
    restore_draft_history_snapshot(source, limits, history_id, exact)
    for key in ("max_archive_bytes", "max_expanded_bytes", "max_members"):
        try:
            restore_draft_history_snapshot(source, limits, history_id, replace(exact, **{key: getattr(exact, key) - 1}))
        except SdkError as error:
            if error.diagnostic.code != "SDK.RESOURCE_LIMIT":
                raise
        else:
            raise RuntimeError(f"Python restored a snapshot above {key}")
`, pythonSdkPath, sourceHistory.id, sourceHistory.path, expected, expectedSnapshotCode,
      snapshotBounds ? JSON.stringify(snapshotBounds) : ""],
    { input, encoding: "utf8" });
    if (result.error) throw result.error;
    if (result.status !== 0) throw new Error(`Python history opening check failed: ${result.stderr}`);
  }
  console.log(`PASS ${label} (${python ? "TypeScript and Python" : "TypeScript"})`);
}
const historyPath = "history/source.ostf";
const historyBytes = wrap({ ...core, version: "5.4.0" });
const historyEntry = { id: "source", kind: "core", path: historyPath, formatVersion: "5.4.0",
  ...(await historyBytes.identify()) };
const coreHistory = { ...bareManifest, history: [historyEntry] };
const wrongHistoryKind = { ...coreHistory, migration: { sourceHistoryId: historyEntry.id } };
const activeHistoryPath = { ...bareManifest, history: [{ ...historyEntry, path: "Score.json", ...scoreIdentity }] };
check(manifestSchema, coreHistory, "Standalone Core history has valid Manifest shape");
check(manifestSchema, wrongHistoryKind, "Non-project migration source has valid Manifest shape");
check(manifestSchema, activeHistoryPath, "Active/history path collision has valid Manifest shape");
const coreHistoryPackage = writeStoredOstfp("score.json", mime, wrap(coreHistory), score, [[historyPath, historyBytes]], limits);
const wrongHistoryKindPackage = writeStoredOstfp("score.json", mime, wrap(wrongHistoryKind), score, [[historyPath, historyBytes]], limits);
const activeHistoryPathPackage = writeStoredOstfp("score.json", mime, wrap(activeHistoryPath), score, [], limits);
const unicodeScorePath = "caf\u00e9.json";
const unicodeManifest = { ...bareManifest, score: { ...bareManifest.score, path: unicodeScorePath } };
const unicodePackage = writeStoredOstfp(unicodeScorePath, mime, wrap(unicodeManifest), score, [], limits);
const decomposedPath = unicodeScorePath.normalize("NFD");
const decomposedManifest = { ...bareManifest, score: { ...bareManifest.score, path: decomposedPath } };
const decomposedPackage = writeStoredOstfp(decomposedPath, mime, wrap(decomposedManifest), score, [], limits);
const collisionPackage = writeStoredOstfp("score.json", mime, wrap(bareManifest), score,
  [["Stra\u00dfe.bin", wrap(null)], ["STRASSE.bin", wrap(null)]], limits);
const nestedPath = "music/score.json";
const nestedManifest = wrap({ ...bareManifest, score: { ...bareManifest.score, path: nestedPath } });
const implicitDirectory = writeStoredOstfp(nestedPath, mime, nestedManifest, score, [], limits);
const explicitDirectory = writeStoredOstfp(nestedPath, mime, nestedManifest, score,
  [["music/", ByteSequence.capture(new Uint8Array(), 0)]], limits);
const conflictingParent = writeStoredOstfp(nestedPath, mime, nestedManifest, score, [["MUSIC", wrap(null)]], limits);
const assetBytes = wrap({ label: "original" });
const asset = { id: "asset", path: "media/data.json", purpose: "other", mediaType: "application/json",
  sizeBytes: assetBytes.byteLength, sha256: (await assetBytes.identify()).sha256 };
function packAsset(descriptor, payload = assetBytes, bindings = []) {
  return writeStoredOstfp("score.json", mime, wrap({ ...bareManifest, assets: [descriptor], bindings }), score,
    [[asset.path, payload]], limits);
}
const wrongAssetPath = { ...asset, path: "media/Data.json" };
const wrongAssetSize = { ...asset, sizeBytes: asset.sizeBytes + 1 };
const undeclaredResource = { documentPath: "score.json", resourceKind: "coreResource", resourceId: "missing", assetId: asset.id };
const resource = { id: "bound-resource", kind: "other", uri: "logical-source.json", sha256: asset.sha256 };
const binding = { ...undeclaredResource, resourceId: resource.id };
async function packBoundCore(declaration) {
  const root = { ...JSON.parse(Buffer.from(score.copyBytes()).toString("utf8")), resources: [declaration] };
  check("native-core.draft-1.schema.json", root, "Core resource declaration has valid shape");
  const boundScore = wrap(root);
  const manifest = { ...bareManifest, assets: [asset], bindings: [binding],
    score: { ...bareManifest.score, sha256: (await boundScore.identify()).sha256 } };
  return writeStoredOstfp("score.json", mime, wrap(manifest), boundScore, [[asset.path, assetBytes]], limits);
}
const boundCore = await packBoundCore(resource);
const mismatchedCore = await packBoundCore({ ...resource, sha256: "0".repeat(64) });
const expressionPath = candidate.documents.find(row => row.role === "expression").path;
const expression = JSON.parse(Buffer.from(inspection.readMember(expressionPath).copyBytes()).toString("utf8"));
const expressionResource = { ...resource, mediaType: asset.mediaType, byteLength: asset.sizeBytes };
const legacyExpressionProject = await inspectOstfp(originalHistoryFixture, limits);
const decodeMember = (project, path) => JSON.parse(Buffer.from(project.readMember(path).copyBytes()));
const sharedLegacyManifest = decodeMember(legacyExpressionProject, "manifest.json");
const legacyExpressionEntry = sharedLegacyManifest.documents.find(row => row.role === "expression");
const sharedLegacyScore = decodeMember(legacyExpressionProject, legacyExpressionProject.scorePath);
sharedLegacyScore.resources.push(resource);
const sharedLegacyCoreBytes = wrap(sharedLegacyScore);
sharedLegacyManifest.score.sha256 = (await sharedLegacyCoreBytes.identify()).sha256;
const sharedLegacyExpression = decodeMember(legacyExpressionProject, legacyExpressionEntry.path);
sharedLegacyExpression.score.sha256 = sharedLegacyManifest.score.sha256;
sharedLegacyExpression.resources.push(expressionResource);
const sharedLegacyExpressionBytes = wrap(sharedLegacyExpression);
legacyExpressionEntry.sha256 = (await sharedLegacyExpressionBytes.identify()).sha256;
sharedLegacyManifest.assets.push(asset);
const sharedBindings = [
  { ...binding, documentPath: legacyExpressionProject.scorePath },
  { ...binding, documentPath: legacyExpressionEntry.path, resourceKind: "expressionResource" },
];
sharedLegacyManifest.bindings.push(...sharedBindings);
const fixedLegacyMembers = new Set(["mimetype", "manifest.json", legacyExpressionProject.scorePath, legacyExpressionEntry.path]);
const untouchedLegacyMembers = legacyExpressionProject.memberPaths.filter(path => !fixedLegacyMembers.has(path))
  .map(path => [path, legacyExpressionProject.readMember(path)]);
const sharedLegacyArchive = writeStoredOstfp(legacyExpressionProject.scorePath, mime, wrap(sharedLegacyManifest),
  sharedLegacyCoreBytes, [...untouchedLegacyMembers, [legacyExpressionEntry.path, sharedLegacyExpressionBytes], [asset.path, assetBytes]], limits);
const sharedMigrated = await migrateOstfpToNativeDraft(sharedLegacyArchive.copyBytes(), limits);
const sharedProjected = await projectDraftOstfpToBaseline(sharedMigrated.output.copyBytes(), limits);
const sharedRestored = await restoreDraftMigrationSource(sharedMigrated.output.copyBytes(), limits, limits);
const compare = (actual, expected, label) => {
  if (!isDeepStrictEqual(actual, expected)) throw new Error(label);
};
for (const project of [sharedMigrated.inspection, sharedProjected.inspection]) {
  const manifest = decodeMember(project, "manifest.json");
  const expression = decodeMember(project, legacyExpressionEntry.path);
  compare(expression.score.sha256, manifest.score.sha256, "Reissued Expression must bind the current Score");
  compare(manifest.bindings, sharedLegacyManifest.bindings, "Shared material bindings changed");
  for (const { documentPath, resourceKind, resourceId } of sharedBindings) {
    compare(project.resolveResource(documentPath, resourceKind, resourceId).copyBytes(),
      assetBytes.copyBytes(), "Shared material bytes changed");
  }
}
compare(sharedRestored.output.copyBytes(), sharedLegacyArchive.copyBytes(), "Migration source archive changed");
const sharedBase = { project: sharedMigrated.output.copyBytes(), context: wrap(await authorDraftEvidence(
  sharedMigrated.output.copyBytes(), limits, { kind: "generation-context", id: "shared-expression-base" })).copyBytes() };
const sharedCandidateScore = decodeMember(sharedMigrated.inspection, sharedMigrated.inspection.scorePath);
const sharedTrack = sharedCandidateScore.tracks[0];
const sharedClip = sharedTrack.clips[0];
const sharedNote = sharedClip.notes[0];
const sharedRequest = wrap(await authorDraftGenerationRequest(sharedBase.project, limits, sharedBase.context, 4096, {
  id: "shared-expression-request", trackId: sharedTrack.id, startTick: sharedClip.start + sharedNote.start,
  durationTicks: sharedNote.duration, instruction: "Change the first pitch.",
}));
sharedNote.pitch += 1;
const sharedCandidate = await authorDraftGenerationCandidate(sharedBase, limits, sharedRequest.copyBytes(),
  wrap(sharedCandidateScore).copyBytes(), { contextId: "shared-expression-candidate", outcomeId: "shared-expression-outcome",
    maxDocumentBytes: 4096, archiveExpressionReports: [legacyExpressionEntry.path] });
const sharedOutput = { project: sharedCandidate.candidate.copyBytes(), context: sharedCandidate.context.copyBytes() };
const { SqliteEfficientCheckpointStorage } = await import(npmEntry("storage/sqlite.mjs"));
const sharedStorage = new SqliteEfficientCheckpointStorage(":memory:", 2000000);
try {
  await initializeDraftAdoption(sharedStorage, "shared-expression", sharedBase.project, limits, 2000000);
  const receipt = await adoptDraftGenerationCandidate(sharedStorage, "shared-expression", 2000000, "adopt",
    sharedBase, sharedOutput, limits, sharedRequest.copyBytes(), sharedCandidate.outcome.copyBytes(), 4096);
  compare(receipt.state, "adopted", "Shared Expression candidate was not adopted");
  const stored = await readDraftAdoption(sharedStorage, "shared-expression", 2000000);
  const adopted = await inspectNativeOstfpDraft(stored.project.copyBytes(), limits);
  const adoptedExpression = decodeMember(adopted, legacyExpressionEntry.path);
  compare(adoptedExpression.reports, undefined, "Historical reports remain active");
  compare(adoptedExpression.score.sha256, (await adopted.score.original.identify()).sha256, "Expression Score pin is stale");
  for (const { documentPath, resourceKind, resourceId } of sharedBindings) {
    compare(adopted.resolveResource(documentPath, resourceKind, resourceId).copyBytes(), assetBytes.copyBytes(),
      "Candidate adoption changed shared material");
  }
  const historical = await restoreDraftMigrationSource(stored.project.copyBytes(), limits, limits);
  compare(historical.output.copyBytes(), sharedLegacyArchive.copyBytes(), "Candidate adoption changed the historical source");
} finally {
  sharedStorage.close();
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (DraftGenerationArtifacts, OstfpLimits, SqliteEfficientCheckpointStorage,
                      adopt_draft_generation_candidate, author_draft_evidence, author_draft_generation_candidate,
                      author_draft_generation_request, initialize_draft_adoption, inspect_native_ostfp_draft,
                      migrate_ostfp_to_native_draft, project_draft_ostfp_to_baseline, read_draft_adoption,
                      restore_draft_migration_source)
bindings, asset_hex = json.loads(sys.argv[2]), sys.argv[3]
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
source = sys.stdin.buffer.read()
migrated = migrate_ostfp_to_native_draft(source, limits)
projected = project_draft_ostfp_to_baseline(migrated.output.copy_bytes(), limits)
for project in (migrated.inspection, projected.inspection):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    expression = json.loads(project.read_member(bindings[1]["documentPath"]).copy_bytes())
    assert expression["score"]["sha256"] == manifest["score"]["sha256"]
    for binding in bindings:
        assert binding in manifest["bindings"]
        data = project.resolve_resource(binding["documentPath"], binding["resourceKind"], binding["resourceId"])
        assert data.copy_bytes().hex() == asset_hex
assert restore_draft_migration_source(migrated.output.copy_bytes(), limits, limits).output.copy_bytes() == source
project_bytes = migrated.output.copy_bytes()
encode = lambda value: json.dumps(value, separators=(",", ":")).encode()
context = encode(author_draft_evidence(project_bytes, limits, kind="generation-context", identifier="shared-expression-base"))
base = DraftGenerationArtifacts(project_bytes, context)
score = json.loads(migrated.inspection.score.original.copy_bytes())
track = score["tracks"][0]
clip = track["clips"][0]
note = clip["notes"][0]
request = encode(author_draft_generation_request(base.project, limits, base.context, 4096,
    identifier="shared-expression-request", track_id=track["id"], start_tick=clip["start"] + note["start"],
    duration_ticks=note["duration"], instruction="Change the first pitch."))
note["pitch"] += 1
candidate = author_draft_generation_candidate(base, limits, request, encode(score), context_id="shared-expression-candidate",
    outcome_id="shared-expression-outcome", max_document_bytes=4096, archive_expression_reports=(bindings[1]["documentPath"],))
output = DraftGenerationArtifacts(candidate.candidate.copy_bytes(), candidate.context.copy_bytes())
storage = SqliteEfficientCheckpointStorage(":memory:", 2000000)
try:
    initialize_draft_adoption(storage, "shared-expression", base.project, limits, 2000000)
    receipt = adopt_draft_generation_candidate(storage, "shared-expression", 2000000, "adopt",
        base, output, limits, request, candidate.outcome.copy_bytes(), 4096)
    assert receipt["state"] == "adopted"
    stored = read_draft_adoption(storage, "shared-expression", 2000000)
    adopted = inspect_native_ostfp_draft(stored.project.copy_bytes(), limits)
    expression = json.loads(adopted.read_member(bindings[1]["documentPath"]).copy_bytes())
    assert "reports" not in expression and expression["score"]["sha256"] == adopted.score.original.identify().sha256
    for binding in bindings:
        data = adopted.resolve_resource(binding["documentPath"], binding["resourceKind"], binding["resourceId"])
        assert data.copy_bytes().hex() == asset_hex
    assert restore_draft_migration_source(stored.project.copy_bytes(), limits, limits).output.copy_bytes() == source
finally:
    storage.close()
`, pythonSdkPath, JSON.stringify(sharedBindings),
    Buffer.from(assetBytes.copyBytes()).toString("hex")], { input: sharedLegacyArchive.copyBytes(), encoding: "utf8" });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Python shared Core–Expression migration failed: ${result.stderr}`);
}
console.log(`PASS shared Core–Expression material in migration, projection, candidate adoption and restoration (${python ? "TypeScript and Python" : "TypeScript"})`);

const replacementFixture = JSON.parse(await readFile(new URL("../sdk/fixtures/draft-interop-cases.json", import.meta.url))).replacement;
async function withSharedRenderEvidence(encoded, assetId = "old-output") {
  const project = await inspectNativeOstfpDraft(Buffer.from(encoded, "base64"), limits);
  const manifest = decodeMember(project, "manifest.json");
  const production = manifest.documents.find(row => row.role === "productionSession");
  const asset = manifest.assets.find(row => row.id === assetId);
  const excluded = new Set(["mimetype", "manifest.json", project.scorePath]);
  const members = project.memberPaths.filter(path => !excluded.has(path)).map(path => [path, project.readMember(path)]);
  for (const [role, profile, fields] of [
    ["expression", "OSTF-Musical-Expression", { vocabularies: [], lanes: [] }],
    ["dsp", "OSTF-Portable-DSP", { graphs: [] }],
  ]) {
    const path = role + ".json";
    const body = wrap({ profile, profileVersion: "1.1.0-draft.1", id: role, ...fields,
      score: { formatVersion: "6.0.0-draft.1", sha256: manifest.score.sha256 }, productionSha256: production.sha256,
      resources: [{ id: "render-evidence", kind: "evidence", uri: asset.path, sha256: asset.sha256,
        mediaType: asset.mediaType, byteLength: asset.sizeBytes }] });
    manifest.bindings.push({ documentPath: path, resourceKind: role + "Resource", resourceId: "render-evidence", assetId });
    manifest.documents.push({ role, id: role, path, family: profile, version: "1.1.0-draft.1", sha256: (await body.identify()).sha256 });
    members.push([path, body]);
  }
  return writeStoredOstfp(project.scorePath, project.readMember("mimetype"), wrap(manifest), project.score.original, members, limits);
}
const sharedRenderBaseArchive = await withSharedRenderEvidence(replacementFixture.base.project);
const sharedRenderOutputArchive = await withSharedRenderEvidence(replacementFixture.output.project);
const retargetedRenderArchive = await withSharedRenderEvidence(replacementFixture.output.project, "new-output");
async function renderArtifacts(archive, id) {
  const project = archive.copyBytes();
  const context = wrap(await authorDraftEvidence(project, limits, { kind: "generation-context", id })).copyBytes();
  return { project, context };
}
const renderBase = await renderArtifacts(sharedRenderBaseArchive, "shared-render-base");
const renderOutput = await renderArtifacts(sharedRenderOutputArchive, "shared-render-output");
const retargetedRender = await renderArtifacts(retargetedRenderArchive, "shared-render-retargeted");
const renderBaseInspection = await inspectNativeOstfpDraft(renderBase.project, limits);
const renderScore = decodeMember(renderBaseInspection, renderBaseInspection.scorePath);
const renderTrack = renderScore.tracks[0], renderClip = renderTrack.clips[0], renderNote = renderClip.notes[0];
const renderRequest = wrap(await authorDraftGenerationRequest(renderBase.project, limits, renderBase.context, 4096, {
  id: "shared-render-request", trackId: renderTrack.id, startTick: renderClip.start + renderNote.start,
  durationTicks: renderNote.duration, instruction: "Change the first pitch.",
})).copyBytes();
const renderOutcome = wrap(await authorDraftGenerationOutcome(renderBase, renderOutput, limits, renderRequest,
  4096, "shared-render-outcome")).copyBytes();
const badOutcome = wrap(await authorDraftGenerationOutcome(renderBase, retargetedRender, limits, renderRequest,
  4096, "shared-render-retargeted-outcome")).copyBytes();
const renderIds = [replacementFixture.expected.previousRenderId, replacementFixture.expected.replacementRenderId];
const renderStore = new SqliteEfficientCheckpointStorage(":memory:", 2000000);
try {
  await initializeDraftAdoption(renderStore, "shared-render", renderBase.project, limits, 2000000);
  try {
    await adoptDraftRenderReplacementCandidate(renderStore, "shared-render", 2000000, "retarget",
      renderBase, retargetedRender, limits, renderRequest, badOutcome, 4096, ...renderIds);
    throw new Error("Retargeting shared render evidence should be refused");
  } catch (error) {
    if (error.diagnostic?.code !== "SDK.UNSUPPORTED_FORMAT") throw error;
  }
  const original = await readDraftAdoption(renderStore, "shared-render", 2000000);
  compare(original.project.copyBytes(), renderBase.project, "Rejected render replacement changed checkpoint");
  const receipt = await adoptDraftRenderReplacementCandidate(renderStore, "shared-render", 2000000, "adopt",
    renderBase, renderOutput, limits, renderRequest, renderOutcome, 4096, ...renderIds);
  compare(receipt.state, "adopted", "Shared render replacement was not adopted");
  const after = await readDraftAdoption(renderStore, "shared-render", 2000000);
  const project = await inspectNativeOstfpDraft(after.project.copyBytes(), limits);
  const oldBytes = renderBaseInspection.readMember("old-output.wav").copyBytes();
  for (const role of ["expression", "dsp"]) {
    compare(project.resolveResource(role + ".json", role + "Resource", "render-evidence").copyBytes(),
      oldBytes, "Render replacement changed shared historical evidence bytes");
  }
  compare(project.inspectPlaybackAt(0).regions.map(region => [region.assetId, region.status]),
    [["original", "bound"], ["new-output", "bound"]], "Unexpected post-adoption playback selection");
} finally {
  renderStore.close();
}
if (python) {
  const encodeArtifact = artifact => ({ project: Buffer.from(artifact.project).toString("base64"),
    context: Buffer.from(artifact.context).toString("base64") });
  const result = spawnSync(python, ["-I", "-c", `
from base64 import b64decode
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (DraftGenerationArtifacts, OstfpLimits, SdkError, SqliteEfficientCheckpointStorage,
    adopt_draft_render_replacement_candidate, initialize_draft_adoption, inspect_native_ostfp_draft, read_draft_adoption)

data = json.load(sys.stdin)
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
def artifacts(key):
    item = data[key]
    return DraftGenerationArtifacts(b64decode(item["project"]), b64decode(item["context"]))

base = artifacts("base")
storage = SqliteEfficientCheckpointStorage(":memory:", 2000000)
try:
    initialize_draft_adoption(storage, "shared-render", base.project, limits, 2000000)
    def adopt(identifier, output, outcome):
        return adopt_draft_render_replacement_candidate(storage, "shared-render", 2000000, identifier, base,
            artifacts(output), limits, b64decode(data["request"]), b64decode(data[outcome]), 4096, *data["renderIds"])

    try:
        adopt("retarget", "retargeted", "badOutcome")
    except SdkError as error:
        assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    else:
        raise AssertionError("Retargeting shared render evidence should be refused")
    assert read_draft_adoption(storage, "shared-render", 2000000).project.copy_bytes() == base.project
    assert adopt("adopt", "output", "outcome")["state"] == "adopted"
    after = read_draft_adoption(storage, "shared-render", 2000000)
    project = inspect_native_ostfp_draft(after.project.copy_bytes(), limits)
    old = inspect_native_ostfp_draft(base.project, limits).read_member("old-output.wav").copy_bytes()
    for role in ("expression", "dsp"):
        assert project.resolve_resource(role + ".json", role + "Resource", "render-evidence").copy_bytes() == old
    assert [(region.asset_id, region.status) for region in project.inspect_playback_at(0).regions] == [
        ("original", "bound"), ("new-output", "bound")]
finally:
    storage.close()
`, pythonSdkPath], { encoding: "utf8", input: JSON.stringify({
    base: encodeArtifact(renderBase), output: encodeArtifact(renderOutput), retargeted: encodeArtifact(retargetedRender),
    request: Buffer.from(renderRequest).toString("base64"), outcome: Buffer.from(renderOutcome).toString("base64"),
    badOutcome: Buffer.from(badOutcome).toString("base64"), renderIds,
  }) });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Python shared render replacement failed: ${result.stderr}`);
}
console.log(`PASS shared Expression and DSP evidence stays bound while render replacement changes playback (${python ? "TypeScript and Python" : "TypeScript"})`);

const fallbackSource = await readFile(new URL("../reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp", import.meta.url));
const { inspection: fallback } = await migrateOstfpToNativeDraft(fallbackSource, limits);
const fallbackManifest = decodeMember(fallback, "manifest.json");
const retained = fallbackManifest.assets.find(row => row.id === "package-retained-audio");
const retainedBytes = fallback.readMember(retained.path).copyBytes();
const alternativeBytes = retainedBytes.slice();
alternativeBytes[alternativeBytes.length - 1] ^= 1;
const alternativeAsset = ByteSequence.capture(alternativeBytes, limits.maxExpandedBytes);
const alternativeSha = (await alternativeAsset.identify()).sha256;
const alternativePath = "assets/retained-next.wav";
const alternativeId = "retained-next";
const alternativePackageId = "package-retained-next";
async function packReplacementFallback(mode) {
  const manifest = structuredClone(fallbackManifest);
  const production = decodeMember(fallback, "production.json");
  const dsp = decodeMember(fallback, "dsp.json");
  const originalAsset = production.assets.find(row => row.id === "retained-audio");
  const payload = mode === "different" ? fallback.readMember("assets/source.wav") : alternativeAsset;
  const digest = (await payload.identify()).sha256;
  if (mode !== "base") production.assets.push({ ...originalAsset, id: alternativeId, uri: alternativePath, sha256: digest });
  if (mode !== "region-mismatch" && mode !== "base") {
    production.audioRegions.find(row => row.id === "retained-region").sourceAssetId = alternativeId;
  }
  if (mode === "unrelated") production.notes = "Out-of-scope change";
  const productionBytes = wrap(production);
  const productionHash = (await productionBytes.identify()).sha256;
  manifest.documents.find(row => row.role === "productionSession").sha256 = productionHash;
  if (mode !== "stale-production") dsp.productionSha256 = productionHash;
  if (mode !== "base") dsp.renderAlternatives[0].audioAssetId = alternativeId;
  dsp.resources.push({ id: "historical-audio", kind: "evidence", uri: retained.path, sha256: retained.sha256,
    byteLength: retained.sizeBytes, mediaType: retained.mediaType });
  const dspBytes = wrap(dsp);
  manifest.documents.find(row => row.role === "dsp").sha256 = (await dspBytes.identify()).sha256;
  if (mode !== "base") {
    manifest.assets.push({ ...retained, id: alternativePackageId, path: alternativePath, sha256: digest });
    manifest.bindings.push({ documentPath: "production.json", resourceKind: "productionAsset", resourceId: alternativeId,
      assetId: alternativePackageId });
  }
  manifest.bindings.push({ documentPath: "dsp.json", resourceKind: "dspResource", resourceId: "historical-audio", assetId: retained.id });
  const replaced = new Set(["mimetype", "manifest.json", fallback.scorePath, "production.json", "dsp.json"]);
  const members = fallback.memberPaths.filter(path => !replaced.has(path)).map(path => [path, fallback.readMember(path)]);
  if (mode !== "base") members.push([alternativePath, payload]);
  return writeStoredOstfp(fallback.scorePath, fallback.readMember("mimetype"), wrap(manifest), fallback.score.original,
    [...members, ["production.json", productionBytes], ["dsp.json", dspBytes]], limits);
}
const fallbackReplacement = await packReplacementFallback("matched");
const fallbackBase = await packReplacementFallback("base");
const unrelatedFallback = await packReplacementFallback("unrelated");
const differentFallback = await packReplacementFallback("different");
const fallbackBaseIdentity = await fallbackBase.identify();
const selectionId = "retained-alternative";
const checkedFallback = await verifyDraftDspFallbackReplacement(fallbackBase.copyBytes(), fallbackBaseIdentity,
  fallbackReplacement.copyBytes(), limits, selectionId);
compare(checkedFallback.output.copyBytes(), fallbackReplacement.copyBytes(), "Verified fallback candidate bytes changed");
compare(checkedFallback.outputIdentity.sha256, alternativeSha, "Unexpected replacement audio identity");
for (const [identity, candidate, code] of [
  [await fallbackReplacement.identify(), fallbackReplacement, "SDK.STALE_ARTIFACT"],
  [fallbackBaseIdentity, unrelatedFallback, "SDK.UNSUPPORTED_FORMAT"],
]) {
  try {
    await verifyDraftDspFallbackReplacement(fallbackBase.copyBytes(), identity, candidate.copyBytes(), limits, selectionId);
    throw new Error("Accepted invalid fallback change scope");
  } catch (error) {
    if (error.diagnostic?.code !== code) throw error;
  }
}
const replacedFallback = await inspectNativeOstfpDraft(fallbackReplacement.copyBytes(), limits);
const fallbackProjection = await projectDraftOstfpToBaseline(fallbackReplacement.copyBytes(), limits);
const reopenedFallback = await inspectOstfp(fallbackProjection.output.copyBytes(), limits);
for (const project of [replacedFallback, reopenedFallback]) {
  compare(project.storedRenderers.alternatives[0].assetId, alternativeId, "Fallback association still points to the old asset");
  compare(project.storedRenderers.alternatives[0].savedRegionIds, ["retained-region"], "Unexpected saved fallback Region");
  compare(project.inspectPlaybackAt(0).regions.map(row => [row.id, row.assetId, row.channelMuted]), [
    ["source-region", "source-audio", true], ["retained-region", alternativeId, false],
  ], "Source and fallback playback selection changed");
  compare(project.resolveResource("dsp.json", "dspResource", "historical-audio").copyBytes(), retainedBytes,
    "Historical fallback evidence changed");
  compare(project.resolveResource("production.json", "productionAsset", alternativeId).copyBytes(), alternativeBytes,
    "Replacement fallback bytes changed");
}
const fallback54 = decodeMember(reopenedFallback, "manifest.json");
const projectedHostInventory = await inspectOstfpHostInventory(reopenedFallback);
compare(projectedHostInventory.identity, await fallbackProjection.output.identify(), "Host inventory lost exact package identity");
compare(projectedHostInventory.documents, fallback54.documents, "Host inventory changed companion versions");
const foundHistorical = projectedHostInventory.bindings.find(row => row.documentPath === "dsp.json" &&
  row.resourceKind === "dspResource" && row.resourceId === "historical-audio");
compare(foundHistorical?.memberPath, retained.path, "Host inventory changed the historical asset bound to DSP");
const foundActive = projectedHostInventory.bindings.find(row => row.documentPath === "production.json" &&
  row.resourceKind === "productionAsset" && row.resourceId === alternativeId);
compare(foundActive?.memberPath, alternativePath, "Host inventory changed the active asset bound to Production");
compare(fallback54.packageVersion, "1.4.0", "Projection produced an unexpected Manifest version");
compare(fallback54.documents.find(doc => doc.role === "productionSession").version, "0.7.0",
  "Projection produced an unexpected Production version");
compare(fallback54.documents.find(doc => doc.role === "dsp").version, "1.0.0", "Projection produced an unexpected DSP version");
compare((await restoreDraftMigrationSource(fallbackReplacement.copyBytes(), limits, limits)).output.copyBytes(),
  new Uint8Array(fallbackSource), "Fallback replacement changed exact migration history");
const fallbackStore = new SqliteEfficientCheckpointStorage(":memory:", 2000000);
try {
  await initializeDraftAdoption(fallbackStore, "fallback", fallbackBase.copyBytes(), limits, 2000000);
  const commit = (id, proposed = fallbackReplacement) => adoptDraftDspFallbackReplacement(fallbackStore, "fallback", 2000000,
    id, fallbackBase.copyBytes(), fallbackBaseIdentity, proposed.copyBytes(), limits, selectionId);
  const receipts = await Promise.all([commit("apply"), commit("apply")]);
  compare(receipts.map(result => result.state), ["adopted", "adopted"], "Concurrent fallback replay did not succeed");
  compare(receipts.map(result => result.replayed).sort(), [false, true], "Fallback was committed more than once");
  compare((await commit("late")).state, "conflict", "Stale fallback base was accepted");
  try {
    await commit("apply", differentFallback);
    throw new Error("Accepted another candidate for the same adoption ID");
  } catch (error) {
    if (error.diagnostic?.code !== "SDK.IDEMPOTENCY_CONFLICT") throw error;
  }
  const stored = await readDraftAdoption(fallbackStore, "fallback", 2000000);
  compare(stored.receipts.length, 1, "Fallback checkpoint contains duplicate receipts");
  compare(stored.project.copyBytes(), fallbackReplacement.copyBytes(), "Committed fallback bytes changed");
} finally {
  fallbackStore.close();
}
const invalidFallbackCases = [];
for (const [mode, code] of [["stale-production", "SDK.INVALID_MANIFEST"], ["region-mismatch", "SDK.UNRESOLVED_RESOURCE"]]) {
  const invalid = await packReplacementFallback(mode);
  invalidFallbackCases.push([Buffer.from(invalid.copyBytes()).toString("base64"), code]);
  try {
    await inspectNativeOstfpDraft(invalid.copyBytes(), limits);
    throw new Error(`Accepted incomplete fallback replacement: ${mode}`);
  } catch (error) {
    if (error.diagnostic?.code !== code) throw error;
  }
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
from base64 import b64decode
from concurrent.futures import ThreadPoolExecutor
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (ByteSequence, OstfpLimits, SdkError, SqliteEfficientCheckpointStorage, adopt_draft_dsp_fallback_replacement,
                      initialize_draft_adoption, inspect_native_ostfp_draft, inspect_ostfp, inspect_ostfp_host_inventory, project_draft_ostfp_to_baseline,
                      read_draft_adoption, restore_draft_migration_source,
                      verify_draft_dsp_fallback_replacement)

data = json.load(sys.stdin)
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
replacement = b64decode(data["replacement"])
base = b64decode(data["base"])
identity = ByteSequence.capture(base, limits.max_archive_bytes).identify()
checked = verify_draft_dsp_fallback_replacement(base, identity, replacement, limits, "retained-alternative")
assert checked.output.copy_bytes() == replacement and checked.asset_id == "retained-next"
for expected, candidate, code in (
    (ByteSequence.capture(replacement, limits.max_archive_bytes).identify(), replacement, "SDK.STALE_ARTIFACT"),
    (identity, b64decode(data["unrelated"]), "SDK.UNSUPPORTED_FORMAT"),
):
    try:
        verify_draft_dsp_fallback_replacement(base, expected, candidate, limits, "retained-alternative")
    except SdkError as error:
        assert error.diagnostic.code == code
    else:
        raise AssertionError(f"Accepted invalid fallback change: {code}")
projected = project_draft_ostfp_to_baseline(replacement, limits)
baseline = inspect_ostfp(projected.output.copy_bytes(), limits)
from_typescript = inspect_ostfp(b64decode(data["projection"]), limits)
assert inspect_ostfp_host_inventory(from_typescript) == data["inventory"]
for project in (inspect_native_ostfp_draft(replacement, limits), baseline, from_typescript):
    assert project.stored_renderers.alternatives[0].asset_id == "retained-next"
    assert project.stored_renderers.alternatives[0].saved_region_ids == ("retained-region",)
    assert [(row.id, row.asset_id, row.channel_muted) for row in project.inspect_playback_at(0).regions] == [
        ("source-region", "source-audio", True), ("retained-region", "retained-next", False)]
    assert project.resolve_resource("dsp.json", "dspResource", "historical-audio").copy_bytes() == b64decode(data["oldBytes"])
    assert project.resolve_resource("production.json", "productionAsset", "retained-next").copy_bytes() == b64decode(data["newBytes"])
assert baseline.score.original.copy_bytes() == from_typescript.score.original.copy_bytes()
assert restore_draft_migration_source(replacement, limits, limits).output.copy_bytes() == b64decode(data["source"])
storage = SqliteEfficientCheckpointStorage(":memory:", 2000000)
try:
    initialize_draft_adoption(storage, "fallback", base, limits, 2000000)
    def commit(identifier, proposed=replacement):
        return adopt_draft_dsp_fallback_replacement(storage, "fallback", 2000000, identifier,
            base, identity, proposed, limits, "retained-alternative")

    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(commit, ["apply", "apply"]))
    assert [result["state"] for result in results] == ["adopted", "adopted"]
    assert sorted(result["replayed"] for result in results) == [False, True]
    assert commit("late")["state"] == "conflict"
    try:
        commit("apply", b64decode(data["different"]))
    except SdkError as error:
        assert error.diagnostic.code == "SDK.IDEMPOTENCY_CONFLICT"
    else:
        raise AssertionError("Accepted another candidate for the same adoption ID")
    checkpoint = read_draft_adoption(storage, "fallback", 2000000)
    assert len(checkpoint.receipts) == 1 and checkpoint.project.copy_bytes() == replacement
finally:
    storage.close()
for invalid, code in data["negative"]:
    try:
        inspect_native_ostfp_draft(b64decode(invalid), limits)
    except SdkError as error:
        assert error.diagnostic.code == code
    else:
        raise AssertionError(f"Accepted incomplete fallback: {code}")
`, pythonSdkPath], { encoding: "utf8", input: JSON.stringify({
    base: Buffer.from(fallbackBase.copyBytes()).toString("base64"), unrelated: Buffer.from(unrelatedFallback.copyBytes()).toString("base64"),
    projection: Buffer.from(fallbackProjection.output.copyBytes()).toString("base64"),
    inventory: projectedHostInventory,
    different: Buffer.from(differentFallback.copyBytes()).toString("base64"),
    replacement: Buffer.from(fallbackReplacement.copyBytes()).toString("base64"), source: fallbackSource.toString("base64"),
    oldBytes: Buffer.from(retainedBytes).toString("base64"), newBytes: Buffer.from(alternativeBytes).toString("base64"),
    negative: invalidFallbackCases,
  }) });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Python fallback replacement check failed: ${result.stderr}`);
}
console.log(`PASS Portable DSP replacement fallback preserves muted source and historical evidence (${python ? "TypeScript and Python" : "TypeScript"})`);

async function packBoundExpression(declarations, bindingIds = declarations.map(entry => entry.id)) {
  const root = { ...expression, resources: [...expression.resources, ...declarations] };
  check(roleSchemas.get("expression"), root, "Expression resource declaration has valid shape");
  const body = wrap(root);
  const manifest = structuredClone(candidate);
  manifest.documents.find(row => row.path === expressionPath).sha256 = (await body.identify()).sha256;
  manifest.assets.push(asset);
  for (const resourceId of bindingIds) {
    manifest.bindings.push({ ...binding, documentPath: expressionPath, resourceKind: "expressionResource", resourceId });
  }
  const members = inspection.memberPaths
    .filter(path => !["mimetype", "manifest.json", inspection.scorePath, expressionPath].includes(path))
    .map(path => [path, inspection.readMember(path)]);
  return writeStoredOstfp(inspection.scorePath, mime, wrap(manifest), inspection.readMember(inspection.scorePath),
    [...members, [expressionPath, body], [asset.path, assetBytes]], limits);
}
const boundExpression = await packBoundExpression([expressionResource]);
const wrongExpressionType = await packBoundExpression([{ ...expressionResource, mediaType: "text/plain" }]);
const wrongExpressionLength = await packBoundExpression([{ ...expressionResource, byteLength: asset.sizeBytes + 1 }]);
const alias = { ...expressionResource, id: "alias-resource", uri: "another-logical-source.json" };
const sharedExpression = await packBoundExpression([expressionResource, alias]);
const duplicateExpression = await packBoundExpression([expressionResource], [expressionResource.id, expressionResource.id]);
const assetHex = Buffer.from(assetBytes.copyBytes()).toString("hex");
const scopedProject = await inspectNativeOstfpDraft(boundExpression.copyBytes(), limits);
const readJsonMember = path => JSON.parse(Buffer.from(scopedProject.readMember(path).copyBytes()).toString("utf8"));
const scopedManifest = readJsonMember("manifest.json");
const coreAssetBytes = wrap({ label: "core-only" });
const coreAsset = { ...asset, id: "core-side", path: "media/core.json", sizeBytes: coreAssetBytes.byteLength,
  sha256: (await coreAssetBytes.identify()).sha256 };
const scopedCore = readJsonMember(scopedProject.scorePath);
scopedCore.resources.push({ ...resource, sha256: coreAsset.sha256 });
check("native-core.draft-1.schema.json", scopedCore, "Scoped Core resource declaration has valid shape");
const scopedScore = wrap(scopedCore);
scopedManifest.score.sha256 = (await scopedScore.identify()).sha256;
const scopedExpression = readJsonMember(expressionPath);
scopedExpression.score.sha256 = scopedManifest.score.sha256;
const scopedExpressionBody = wrap(scopedExpression);
scopedManifest.documents.find(row => row.path === expressionPath).sha256 = (await scopedExpressionBody.identify()).sha256;
scopedManifest.assets.push(coreAsset);
const coreBinding = { ...binding, documentPath: scopedProject.scorePath, assetId: coreAsset.id };
scopedManifest.bindings.push(coreBinding);
const scopedMembers = scopedProject.memberPaths
  .filter(path => !["mimetype", "manifest.json", scopedProject.scorePath, expressionPath].includes(path))
  .map(path => [path, scopedProject.readMember(path)]);
scopedMembers.push([expressionPath, scopedExpressionBody], [coreAsset.path, coreAssetBytes]);
const scopedArchive = writeStoredOstfp(scopedProject.scorePath, mime, wrap(scopedManifest), scopedScore, scopedMembers, limits);
const wrongScopeManifest = { ...scopedManifest, bindings: scopedManifest.bindings.map(row => row === coreBinding
  ? { ...row, resourceKind: "expressionResource" } : row) };
check(manifestSchema, wrongScopeManifest, "Wrong-role binding has valid Manifest shape");
const wrongScopeArchive = writeStoredOstfp(scopedProject.scorePath, mime, wrap(wrongScopeManifest), scopedScore, scopedMembers, limits);
for (const [label, descriptor] of [["actual", asset], ["wrong path", wrongAssetPath], ["wrong size", wrongAssetSize]]) {
  check(manifestSchema, { ...bareManifest, assets: [descriptor] }, `Asset descriptor shape: ${label}`);
}
for (const [label, archive, expectedCode, expectedPath = "", expectedResourceHex = "",
  ownerPath = expectedPath, ownerKind = "coreResource", resourceIds = [resource.id]] of [
  ...invalidRolePackages,
  ["dangling migration reference", danglingPackage, "SDK.INVALID_MANIFEST"],
  ["standalone Core history is accepted", coreHistoryPackage, "", "score.json"],
  ["migration source must be project history", wrongHistoryKindPackage, "SDK.INVALID_MANIFEST"],
  ["history cannot claim an active member path", activeHistoryPathPackage, "SDK.INVALID_MANIFEST"],
  ["non-exact Manifest member path", mismatchedPackage, "SDK.INVALID_MANIFEST"],
  ["exact NFC member path", unicodePackage, "", unicodeScorePath],
  ["decomposed member path", decomposedPackage, "SDK.INVALID_PACKAGE_HEADER"],
  ["Unicode case-fold member collision", collisionPackage, "SDK.INVALID_PACKAGE_HEADER"],
  ["implicit directory", implicitDirectory, "", nestedPath],
  ["explicit directory", explicitDirectory, "", nestedPath],
  ["file in place of parent directory", conflictingParent, "SDK.INVALID_PACKAGE_HEADER"],
  ["asset identity matches", packAsset(asset), "", "score.json"],
  ["asset path is not exact", packAsset(wrongAssetPath), "SDK.INVALID_MANIFEST"],
  ["asset length disagrees", packAsset(wrongAssetSize), "SDK.INVALID_MANIFEST"],
  ["asset SHA-256 disagrees at identical length", packAsset(asset, wrap({ label: "modified" })), "SDK.INVALID_MANIFEST"],
  ["asset binding points to an undeclared resource", packAsset(asset, assetBytes, [undeclaredResource]), "SDK.INVALID_MANIFEST"],
  ["Core binding resolves exact asset bytes", boundCore, "", "score.json", assetHex],
  ["Core resource digest disagrees with the asset", mismatchedCore, "SDK.INVALID_MANIFEST"],
  ["Expression binding resolves exact asset bytes", boundExpression, "", inspection.scorePath, assetHex, expressionPath, "expressionResource"],
  ["Expression resource media type disagrees", wrongExpressionType, "SDK.INVALID_MANIFEST"],
  ["Expression resource length disagrees", wrongExpressionLength, "SDK.INVALID_MANIFEST"],
  ["distinct Expression resources share one asset", sharedExpression, "", inspection.scorePath, assetHex,
    expressionPath, "expressionResource", [expressionResource.id, alias.id]],
  ["duplicate Expression binding is rejected", duplicateExpression, "SDK.INVALID_MANIFEST"],
  ["shared ID resolves the Core asset", scopedArchive, "", scopedProject.scorePath,
    Buffer.from(coreAssetBytes.copyBytes()).toString("hex")],
  ["shared ID resolves the Expression asset", scopedArchive, "", scopedProject.scorePath, assetHex,
    expressionPath, "expressionResource"],
  ["binding role disagrees with its owner", wrongScopeArchive, "SDK.INVALID_MANIFEST"],
]) {
  const input = archive.copyBytes();
  try {
    const inspected = await inspectNativeOstfpDraft(input, limits);
    if (expectedCode || inspected.scorePath !== expectedPath) throw new Error(`Unexpected acceptance: ${label}`);
    for (const resourceId of expectedResourceHex ? resourceIds : []) {
      const resolved = inspected.resolveResource(ownerPath, ownerKind, resourceId);
      if (Buffer.from(resolved.copyBytes()).toString("hex") !== expectedResourceHex) throw new Error("Incorrect binding bytes");
    }
  } catch (error) {
    if (!expectedCode || error.diagnostic?.code !== expectedCode) throw error;
    const expectedMessage = roleDiagnostics.get(label);
    if (expectedMessage && error.diagnostic.message !== expectedMessage) throw error;
  }
  if (python) {
    const result = spawnSync(python, ["-I", "-c", `
import json
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_draft
expected_code, expected_path, resource_ids, expected_resource, owner_path, owner_kind, expected_message = sys.argv[2:]
try:
    limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
    inspection = inspect_native_ostfp_draft(sys.stdin.buffer.read(), limits)
except SdkError as error:
    if error.diagnostic.code != expected_code or (expected_message and error.diagnostic.message != expected_message):
        raise
else:
    if expected_code or inspection.score_path != expected_path:
        raise RuntimeError("Unexpected ZIP member reference acceptance")
    for resource_id in json.loads(resource_ids) if expected_resource else []:
        resolved = inspection.resolve_resource(owner_path, owner_kind, resource_id)
        if resolved.copy_bytes().hex() != expected_resource:
            raise RuntimeError("Incorrect binding bytes")
`, pythonSdkPath, expectedCode, expectedPath, JSON.stringify(resourceIds),
    expectedResourceHex, ownerPath, ownerKind, roleDiagnostics.get(label) ?? ""],
    { input, encoding: "utf8" });
    if (result.error) throw result.error;
    if (result.status !== 0) throw new Error(`Python rejected-reference check failed (${label}): ${result.stderr}`);
  }
  console.log(`PASS ${label} (${python ? "TypeScript and Python" : "TypeScript"})`);
}
const opaqueReviewCases = [];
const supplementPath = "supplement.json";
const exampleFamily = "OSTF-Authored-DSP-Example";
const example = wrap({ format: exampleFamily, version: "1.0.0", authorship: "authored-fixture",
  executed: false, verificationPerformed: false });
const opaque = ByteSequence.capture(Buffer.from("{"), limits.maxExpandedBytes);
const legacyScore = wrap({ ...core, version: "5.4.0" });
const legacyIdentity = await legacyScore.identify();
for (const [label, family, required, payload, expectedBlocker] of [
  ["known optional", exampleFamily, false, example, ""],
  ["known required", exampleFamily, true, example, "required-opaque-document"],
  ["unknown optional", "OSTF-Unknown-Example", false, opaque, "draft-companion-unsupported"],
  ["unknown required", "OSTF-Unknown-Example", true, opaque, "required-opaque-document"],
  ["malformed known optional", exampleFamily, false, opaque, "draft-companion-unsupported"],
]) {
  const descriptor = { id: "supplement", role: "supplement", path: supplementPath, family, version: "1.0.0",
    required, sha256: (await payload.identify()).sha256 };
  check(manifestSchema, { ...bareManifest, documents: [descriptor] }, `Manifest supplement descriptor: ${label}`,
    family === exampleFamily && !required);
  const legacyManifest = { ...bareManifest, packageVersion: "1.4.0", documents: [descriptor],
    score: { ...bareManifest.score, version: "5.4.0", sha256: legacyIdentity.sha256 } };
  const input = writeStoredOstfp("score.json", ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64),
    wrap(legacyManifest), legacyScore, [[supplementPath, payload]], limits).copyBytes();
  const source = await inspectOstfpMigrationSource(input, limits);
  const plan = planNativeOstfpMigration(source);
  if (plan.eligible !== !expectedBlocker ||
      (expectedBlocker && !plan.blockers.some(item => item.code === expectedBlocker && item.path === supplementPath)) ||
      !Buffer.from(plan.original.copyBytes()).equals(input) ||
      !source.inspection || !Buffer.from(source.inspection.readMember(supplementPath).copyBytes()).equals(payload.copyBytes())) {
    throw new Error(`TypeScript supplement planning or preservation failed: ${label}`);
  }
  if (family !== exampleFamily) {
    opaqueReviewCases.push({ path: supplementPath, code: expectedBlocker, bytes: Buffer.from(input).toString("base64"),
      body: Buffer.from(payload.copyBytes()).toString("base64") });
  }
  const review = await extractOstfpMigrationReviewCompanions(input, limits, payload.byteLength);
  if (!Buffer.from(review.original.copyBytes()).equals(input) || review.entries.length !== Number(Boolean(expectedBlocker))) {
    throw new Error(`TypeScript supplement review result: ${label}`);
  }
  if (expectedBlocker && (review.entries[0].blocker.code !== expectedBlocker ||
      review.entries[0].blocker.path !== supplementPath || !Buffer.from(review.entries[0].bytes.copyBytes()).equals(payload.copyBytes()))) {
    throw new Error(`TypeScript supplement review bytes: ${label}`);
  }
  if (family !== exampleFamily && !required) {
    await assert.rejects(migrateOstfpToNativeDraft(input, limits,
      { archiveOptionalSupplementPath: supplementPath.toUpperCase() }),
    error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
    const archived = await migrateOstfpToNativeDraft(input, limits, { archiveOptionalSupplementPath: supplementPath });
    if (archived.inspection.memberPaths.includes(supplementPath) ||
        !Buffer.from(archived.inspection.readMember("history/source.ostfp").copyBytes()).equals(input)) {
      throw new Error("Optional supplement archive did not retain the exact source");
    }
    const candidate = await migrateDraftOstfpToCandidate(archived.output.copyBytes(), limits);
    const restored = await restoreCandidateMigrationSource(candidate.output.copyBytes(), limits, limits);
    if (candidate.inspection.memberPaths.includes(supplementPath) ||
        !Buffer.from(restored.output.copyBytes()).equals(input)) {
      throw new Error("Candidate migration lost the archived optional supplement or activated it");
    }
    const projected = await projectCandidateOstfpToBaseline(candidate.output.copyBytes(), limits);
    assert.equal(projected.inspection.score.version, "5.4.0");
    assert.ok(!projected.inspection.memberPaths.includes(supplementPath));
    assert.ok(!projected.inspection.memberPaths.includes("history/source.ostfp"));
    assert.deepEqual(projected.omittedHistoryIds, [restored.historyId]);
  }
  if (family !== exampleFamily && required) {
    let refused = false;
    try {
      await migrateOstfpToNativeDraft(input, limits, { archiveOptionalSupplementPath: supplementPath });
    } catch (error) {
      refused = error.diagnostic?.code === "SDK.INVALID_ARGUMENT";
    }
    if (!refused) throw new Error("Required supplement was eligible for archival");
  }
  if (!expectedBlocker) {
    const migrated = await migrateOstfpToNativeDraft(input, limits);
    const projected = await projectDraftOstfpToBaseline(migrated.output.copyBytes(), limits);
    for (const { inspection } of [migrated, projected]) {
      if (!Buffer.from(inspection.readMember(supplementPath).copyBytes()).equals(payload.copyBytes())) {
        throw new Error("TypeScript changed an optional supplement during migration or projection");
      }
    }
  }
  if (python) {
    const result = spawnSync(python, ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, extract_ostfp_migration_review_companions, inspect_ostfp_migration_source, migrate_ostfp_to_native_draft, plan_native_ostfp_migration, project_draft_ostfp_to_baseline
path, blocker, expected = sys.argv[2:]
source_bytes = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
source = inspect_ostfp_migration_source(source_bytes, limits)
plan = plan_native_ostfp_migration(source)
if (plan.eligible != (not blocker) or
        (blocker and not any(item.code == blocker and item.path == path for item in plan.blockers)) or
        plan.original.copy_bytes() != source_bytes or source.inspection.read_member(path).copy_bytes().hex() != expected):
    raise RuntimeError("Python supplement planning or preservation failed")
review = extract_ostfp_migration_review_companions(source_bytes, limits, len(bytes.fromhex(expected)))
assert review.original.copy_bytes() == source_bytes
assert len(review.entries) == bool(blocker)
if blocker:
    entry = review.entries[0]
    assert entry.blocker.code == blocker and entry.blocker.path == path
    assert entry.bytes.copy_bytes().hex() == expected
if blocker in ("draft-companion-unsupported", "required-opaque-document"):
    from ostf_sdk import SdkError
    try:
        archived = migrate_ostfp_to_native_draft(source_bytes, limits, archive_optional_supplement_path=path)
    except SdkError as error:
        assert blocker == "required-opaque-document" and error.diagnostic.code == "SDK.INVALID_ARGUMENT"
    else:
        assert blocker == "draft-companion-unsupported"
        try:
            migrate_ostfp_to_native_draft(source_bytes, limits, archive_optional_supplement_path=path.upper())
        except SdkError as error:
            assert error.diagnostic.code == "SDK.INVALID_ARGUMENT"
        else:
            raise AssertionError("An incorrectly cased supplement path was accepted")
        assert path not in archived.inspection.member_paths
        assert archived.inspection.read_member("history/source.ostfp").copy_bytes() == source_bytes
        from ostf_sdk import migrate_draft_ostfp_to_candidate, project_candidate_ostfp_to_baseline, restore_candidate_migration_source
        candidate = migrate_draft_ostfp_to_candidate(archived.output.copy_bytes(), limits)
        restored = restore_candidate_migration_source(candidate.output.copy_bytes(), limits, limits)
        assert path not in candidate.inspection.member_paths
        assert restored.output.copy_bytes() == source_bytes
        projected = project_candidate_ostfp_to_baseline(candidate.output.copy_bytes(), limits)
        assert projected.inspection.score.version == "5.4.0"
        assert path not in projected.inspection.member_paths
        assert "history/source.ostfp" not in projected.inspection.member_paths
        assert projected.omitted_history_ids == (restored.history_id,)
if not blocker:
    migrated = migrate_ostfp_to_native_draft(source_bytes, limits)
    projected = project_draft_ostfp_to_baseline(migrated.output.copy_bytes(), limits)
    for result in (migrated, projected):
        if result.inspection.read_member(path).copy_bytes().hex() != expected:
            raise RuntimeError("Python changed an optional supplement during migration or projection")
`, pythonSdkPath, supplementPath, expectedBlocker,
    Buffer.from(payload.copyBytes()).toString("hex")], { input, encoding: "utf8" });
    if (result.error) throw result.error;
    if (result.status !== 0) throw new Error(`Python supplement check failed (${label}): ${result.stderr}`);
  }
  console.log(`PASS supplement migration (${python ? "TypeScript and Python" : "TypeScript"}): ${label}`);
}
const session = await authorDraftSessionSnapshot(bare.copyBytes(), limits,
  { sessionId: "session", authorityParticipantId: "host", performancePlanId: "plan", visitId: "start" }, 4096);
const sessionSchema = "native-session-snapshot.draft-1.schema.json";
check(manifestSchema, { ...bareManifest, projectId: "a".repeat(128) }, "Manifest accepts 128-character ID");
check(manifestSchema, { ...bareManifest, projectId: "a".repeat(129) }, "Manifest rejects 129-character ID", false);
check(sessionSchema, { ...session, sessionId: "a".repeat(128) }, "session accepts 128-character ID");
check(sessionSchema, { ...session, sessionId: "a".repeat(129) }, "session rejects 129-character ID", false);
check(sessionSchema, { ...session, score: { ...session.score, byteLength: 9007199254740992 } },
  "session rejects byte length above safe integer range", false);
check(manifestSchema, { ...bareManifest, assets: [{ id: "asset", path: "asset.bin", purpose: "other",
  sha256: "a".repeat(64), mediaType: "application/octet-stream", sizeBytes: 9007199254740992 }] },
  "Manifest rejects asset size above safe integer range", false);
for (const path of ["a/..", "a//b", "a%2fb", "C:a"]) {
  check(manifestSchema, { ...bareManifest, score: { ...bareManifest.score, path } }, "Manifest rejects unsafe path " + path, false);
}
check(sessionSchema, session, "authored prepared snapshot");
check(sessionSchema, { ...session, stateRevision: 1 }, "prepared snapshot rejects nonzero revision", false);
check(sessionSchema, { ...session, score: { ...session.score, byteLength: 0 } }, "prepared snapshot rejects empty Score identity", false);
const eventSchema = "native-session-event.draft-1.schema.json";
const event = { profile: session.profile, profileVersion: session.profileVersion, recordType: "event",
  sessionId: session.sessionId, issuerParticipantId: "host", eventId: "assignment", prior: await wrap(session).identify(),
  baseStateRevision: 1, resultStateRevision: 2, kind: "assignmentChanged", participantId: "host", assignedTrackIds: [] };
const position = { visitId: "start", sourceTick: 0, performanceTick: 0, clockId: "clock", utcEpochMs: 42 };
const { participantId, assignedTrackIds, ...eventBase } = event;
check(eventSchema, event, "assignment event can clear Track assignments");
check(eventSchema, { ...event, position }, "assignment event rejects a position", false);
check(eventSchema, { ...event, assignedTrackIds: ["track", "track"] }, "assignment event rejects duplicate Track IDs", false);
check(eventSchema, { ...eventBase, kind: "visitChanged", position, targetVisitId: "start" }, "Visit event includes a target and anchor");
check(eventSchema, { ...eventBase, kind: "visitChanged", position }, "Visit event rejects an absent target", false);
check(eventSchema, { ...eventBase, kind: "sessionStarted", position }, "start event includes an anchor");
check(eventSchema, { ...eventBase, kind: "sessionStopped" }, "stop event has no anchor");
const locked = JSON.parse(await readFile(new URL("../baseline.lock.json", import.meta.url)));
const distributedMember = "schema/ostf-distributed-session-0.7.schema.json";
const fixedBytes = await readFile(new URL(`../${locked.extractTo}/${distributedMember}`, import.meta.url));
if (createHash("sha256").update(fixedBytes).digest("hex") !== locked.members.find(row => row.path === distributedMember)?.sha256) {
  throw new Error("Distributed Session 0.7 schema does not match its baseline pin");
}
const fixedSessionSchema = "ostf-distributed-session-0.7.schema.json";
const fixedValidator = new Ajv2020({ strict: false, allErrors: true, validateFormats: false });
fixedValidator.addSchema(JSON.parse(fixedBytes), uri(fixedSessionSchema));
const rosterSnapshot = wrap(await authorDraftSessionSnapshot(bare.copyBytes(), limits, {
  sessionId: "draft-session", authorityParticipantId: "host", performancePlanId: "plan", visitId: "start",
  participants: [{ participantId: "host", kind: "human", assignedTrackIds: [] }],
}, 4096));
// A second Visit makes the fixture exercise every projected lifecycle payload.
const sessionScore = JSON.parse(Buffer.from(score.copyBytes()));
sessionScore.performancePlans[0].visits.unshift({ id: "next", ordinal: 1, sourceRange: { start: 0, duration: 960 }, parts: [] });
const scoreWithNext = wrap(sessionScore);
const baselineSessionScore = wrap({ ...sessionScore, version: "5.4.0" }).copyBytes();
const generationParent = await inspectOstfp(await readFile(new URL(
  "../reference/ostf-5.4.0/examples/10-generative-portable-project.ostfp", import.meta.url)), limits);
const submitTemplate = await readRepositoryJson("reference/ostf-5.4.0/examples/11-generation-submit.json");
const discoveryTemplate = (await readRepositoryJson("reference/ostf-5.4.0/examples/13-generation-exchange.json")).scenarios[0].messages;
const generationJson = path => JSON.parse(Buffer.from(generationParent.readMember(path).copyBytes()).toString("utf8"));
const pythonGenerationCases = [];
for (const [label, ordinal, expected, startTick, durationTicks, visitId, offerLimit = 0.0001, tempoCase, decimalExpected] of [
  ["contiguous ordinal anchor", 1, "resolved", 0, 0, "start"],
  ["missing ordinal anchor", 2, "unresolved", 0, 0, "start"],
  ["range ending at Visit boundary", 1, "incompatible", 959, 1, "start"],
  ["range crossing Visit boundary", 1, "unconfirmed", 959, 2, "start"],
  ["range starting at next Visit boundary", 1, "incompatible", 960, 1, "next"],
  ["segmented range at the exact duration limit", 1, "within-limit", 0, 1920, "start", 1.375, "complete"],
  ["segmented range above the duration limit", 1, "incompatible", 0, 1920, "start", 1.3749, "complete"],
  ["partial segmented range at the exact duration limit", 1, "within-limit", 480, 960, "start", 0.75, "complete"],
  ["missing tempo in later Visit segment", 1, "unconfirmed", 0, 1920, "start", 0.5, "missing-later"],
  ["missing tempo in first Visit segment", 1, "unconfirmed", 0, 1920, "start", 0.5, "missing-first"],
  ["range starts at the first available tempo", 1, "within-limit", 1440, 480, "start", 0.125, "missing-later"],
  ["fractional BPM at an exact binary64 limit", 1, "within-limit", 0, 750, "start", 0.25, "fractional", "within-limit"],
  ["fractional BPM above the adjacent lower limit", 1, "incompatible", 0, 750, "start", 0.24999999999999997, "fractional", "incompatible"],
  ["fractional BPM below the adjacent higher limit", 1, "within-limit", 0, 750, "start", 0.25000000000000006, "fractional", "within-limit"],
  ["binary64 limit below an exact decimal duration", 1, "incompatible", 0, 960, "start", 0.96, "decimal-boundary", "within-limit"],
  ["next binary64 limit above that duration", 1, "within-limit", 0, 960, "start", 0.9600000000000001, "decimal-boundary", "within-limit"],
  ["decimal BPM rounds down in binary64", 1, "incompatible", 0, 960, "start", 200, "decimal-bpm", "within-limit"],
]) {
  const root = structuredClone(sessionScore);
  root.version = "5.4.0";
  root.performancePlans[0].visits[0].ordinal = ordinal;
  if (decimalExpected) {
    const bpms = { fractional: 187.5, "decimal-boundary": 62.5, "decimal-bpm": 0.3 };
    root.timeline.tempoChanges = [{ at: 0, bpm: bpms[tempoCase] }];
    check("native-core.draft-1.schema.json", { ...root, version: "6.0.0-draft.1" }, "Fractional BPM Score has valid Core shape");
  } else if (tempoCase) {
    root.timeline.sections = [
      { id: "early", name: "Early", start: 0, duration: 960 },
      { id: "late", name: "Late", start: 1920, duration: 960 },
    ];
    root.timeline.tempoChanges = [{ at: 0, bpm: 120 }, { at: 480, bpm: 240 }, { at: 1920, bpm: 60 }];
    if (tempoCase !== "complete") root.timeline.tempoChanges.shift();
    const visit = root.performancePlans[0].visits.find(row => row.id === visitId);
    delete visit.sourceRange;
    visit.sourceSectionIds = tempoCase === "missing-first" ? ["early", "late"] : ["late", "early"];
    check("native-core.draft-1.schema.json", { ...root, version: "6.0.0-draft.1" }, "Segmented Score has valid Core shape");
  }
  const contextScore = wrap(root);
  const scorePin = await contextScore.identify();
  const snapshot = writeStoredOstfp("score.json", mime, wrap({ ...bareManifest, packageVersion: "1.4.0",
    score: { ...bareManifest.score, version: "5.4.0", sha256: scorePin.sha256 } }), contextScore, [], limits);
  const snapshotPin = await snapshot.identify();
  const generation = generationJson("generation.json");
  const submit = structuredClone(submitTemplate);
  const request = submit.payload.request;
  request.operation = durationTicks ? "transform" : "insert";
  request.scope.target = { contextId: request.baseContextId, ranges: [
    { domain: "performance-ticks", startTick, durationTicks, performancePlanId: "plan", visitId },
  ] };
  const frozenRequest = wrap(request);
  const requestPin = await frozenRequest.identify();
  const context = generation.contexts.find(row => row.id === request.baseContextId);
  context.scoreSha256 = scorePin.sha256;
  delete context.productionSha256;
  Object.assign(generation.resources.find(row => row.id === context.projectResourceId), snapshotPin);
  Object.assign(generation.resources.find(row => row.id === "request-original-bytes"), requestPin);
  generation.requests[generation.requests.findIndex(row => row.id === request.id)] = request;
  const [query, reply] = structuredClone(discoveryTemplate.slice(0, 2));
  if (durationTicks) {
    const capability = generation.engines.find(row => row.id === request.engineCapabilityId);
    capability.offers.find(row => row.id === request.offerId).maxDurationSeconds = offerLimit;
    reply.payload.capabilities = [capability];
  }
  const replacements = new Map([
    ["generation.json", wrap(generation)], ["contexts/base.ostfp", snapshot], ["resources/request.json", frozenRequest],
  ]);
  const manifest = generationJson("manifest.json");
  const trailingMembers = [];
  for (const row of [...manifest.documents, ...manifest.assets]) {
    const member = replacements.get(row.path) ?? generationParent.readMember(row.path);
    const pin = await member.identify();
    row.sha256 = pin.sha256;
    if ("sizeBytes" in row) row.sizeBytes = pin.byteLength;
    trailingMembers.push([row.path, member]);
  }
  const archive = writeStoredOstfp(generationParent.scorePath, mime, wrap(manifest),
    generationParent.readMember(generationParent.scorePath), trailingMembers, limits);
  Object.assign(submit.payload.requestProject, await archive.identify());
  submit.payload.requestSha256 = requestPin.sha256;
  submit.payload.requestByteLength = requestPin.byteLength;
  submit.payload.requestBytesBase64 = Buffer.from(frozenRequest.copyBytes()).toString("base64");
  const message = wrap(submit).copyBytes();
  const inspected = await inspectGenerationSubmitBinding(message, 100000, 100000, archive.copyBytes(), limits, "resources/request.json");
  const findings = durationTicks
    ? correlateGenerationOffer(inspectGenerationCapabilities(wrap(query).copyBytes(), wrap(reply).copyBytes(), 100000), inspected)
      .findings.filter(item => item.pointer === "/scope/target")
    : inspected.scopeAnchors;
  if (expected === "within-limit" ? findings.length !== 0 : findings.length !== 1 || findings[0].status !== expected) {
    throw new Error(`TypeScript Generation Exchange did not return ${expected}: ${label}`);
  }
  const limitPath = ["payload", "capabilities", 0, "offers", 0, "maxDurationSeconds"];
  if (decimalExpected) {
    const selectedOffer = reply.payload.capabilities[0].offers[0];
    if (compareDraftDecimalIntervals(contextScore.copyBytes(), [{ tempoIndex: 0, tickCount: durationTicks }], wrap(reply).copyBytes(),
      limitPath) !== decimalExpected || compareDraftVisitDurationLimit(contextScore.copyBytes(), wrap(selectedOffer).copyBytes(), 100000,
      { performancePlanId: "plan", visitId, startTick, durationTicks }) !== decimalExpected) {
      throw new Error(`TypeScript exact duration differs from the decimal expectation: ${label}`);
    }
  }
  if (python) {
    pythonGenerationCases.push({
      label, expected, message: Buffer.from(message).toString("base64"),
      archive: Buffer.from(archive.copyBytes()).toString("base64"),
      discovery: durationTicks ? [query, reply].map(value => Buffer.from(wrap(value).copyBytes()).toString("base64")) : [],
      decimal: decimalExpected ? [decimalExpected, String(durationTicks), String(root.ppq),
        String(root.timeline.tempoChanges[0].bpm), String(startTick), visitId,
        Buffer.from(wrap(reply.payload.capabilities[0].offers[0]).copyBytes()).toString("base64")] : null,
    });
  }
  console.log(`PASS Generation Exchange ${label}: ${expected}`);
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
import base64
import json
import sys
from fractions import Fraction
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, compare_draft_visit_duration_limit, correlate_generation_offer, inspect_generation_capabilities, inspect_generation_submit_binding
from ostf_sdk._generation_exchange import _compare_draft_decimal_intervals
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)

def check(case):
    message = base64.b64decode(case["message"])
    result = inspect_generation_submit_binding(message, 100000, 100000, base64.b64decode(case["archive"]), limits, "resources/request.json")
    findings = result.scope_anchors
    discovery = case["discovery"]
    if discovery:
        query, reply = [base64.b64decode(value) for value in discovery]
        correlation = correlate_generation_offer(inspect_generation_capabilities(query, reply, 100000), result)
        findings = [item for item in correlation.findings if item.pointer == "/scope/target"]
    expected = case["expected"]
    if (bool(findings) if expected == "within-limit" else len(findings) != 1 or findings[0].status != expected):
        raise RuntimeError("Python Generation Exchange returned an unexpected status")
    if case["decimal"]:
        expected_decimal, ticks, ppq, bpm, start, visit_id, selected_offer = case["decimal"]
        response = json.loads(reply, parse_float=Fraction)
        offer = response["payload"]["capabilities"][0]["offers"][0]
        elapsed = Fraction(60 * int(ticks), int(ppq)) / Fraction(bpm)
        decimal_status = "incompatible" if elapsed > offer["maxDurationSeconds"] else "within-limit"
        if decimal_status != expected_decimal:
            raise RuntimeError("Unexpected exact decimal Offer comparison")
        score = result.base_context.read_member(result.base_context.score_path).copy_bytes()
        if _compare_draft_decimal_intervals(score, [(0, int(ticks))], reply,
                ("payload", "capabilities", 0, "offers", 0, "maxDurationSeconds")) != decimal_status:
            raise RuntimeError("Python exact duration differs from the decimal oracle")
        if compare_draft_visit_duration_limit(score, base64.b64decode(selected_offer), 100000,
                performance_plan_id="plan", visit_id=visit_id, start_tick=int(start), duration_ticks=int(ticks)) != decimal_status:
            raise RuntimeError("Python public draft duration differs from the decimal oracle")

for case in json.load(sys.stdin):
    try:
        check(case)
    except Exception as error:
        raise RuntimeError(f"Failed Generation Exchange case: {case['label']}") from error
`, pythonSdkPath], { input: JSON.stringify(pythonGenerationCases), encoding: "utf8" });
  if (result.error) throw result.error;
  if (result.status !== 0) throw new Error(`Python Submit anchor check failed: ${result.stderr}`);
  console.log(`PASS ${pythonGenerationCases.length} Python Generation Exchange cases in one process`);
}
const migratedSessionScore = await migrateCoreToNativeDraft(baselineSessionScore, limits.maxExpandedBytes);
const projectedSessionScore = await projectDraftCoreToBaseline(migratedSessionScore.output.copyBytes(), limits.maxExpandedBytes);
if (!Buffer.from(migratedSessionScore.output.copyBytes()).equals(scoreWithNext.copyBytes()) ||
    !Buffer.from(projectedSessionScore.output.copyBytes()).equals(baselineSessionScore)) {
  throw new Error("TypeScript changed the out-of-order Visit array during Core migration or projection");
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import migrate_core_to_native_draft, project_draft_core_to_baseline
source = sys.stdin.buffer.read()
draft = migrate_core_to_native_draft(source, 2000000).output.copy_bytes()
projected = project_draft_core_to_baseline(draft, 2000000).output.copy_bytes()
if projected != source:
    raise RuntimeError("Python did not restore exact Core bytes")
sys.stdout.buffer.write(draft)
`, pythonSdkPath], { input: baselineSessionScore });
  if (result.error) throw result.error;
  if (result.status !== 0 || !result.stdout.equals(scoreWithNext.copyBytes())) {
    throw new Error(`Python changed the out-of-order Visit array: ${result.stderr}`);
  }
}
console.log(`PASS exact Core migration and projection with out-of-order Visit ordinals (${python ? "TypeScript and Python" : "TypeScript"})`);
const sessionProject = writeStoredOstfp("score.json", ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64),
  wrap({ ...bareManifest, score: { ...bareManifest.score, sha256: (await scoreWithNext.identify()).sha256 } }), scoreWithNext, [], limits);
const pinnedSnapshot = wrap(await authorDraftSessionSnapshot(sessionProject.copyBytes(), limits,
  JSON.parse(Buffer.from(rosterSnapshot.copyBytes())), 4096));
const sessionEvents = [];
let prior = pinnedSnapshot;
for (const fields of [
  { eventId: "start", kind: "sessionStarted", position },
  { eventId: "assign", kind: "assignmentChanged", participantId: "host", assignedTrackIds: [core.tracks[0].id] },
  { eventId: "change", kind: "visitChanged", targetVisitId: "next",
    position: { ...position, visitId: "next", performanceTick: 960, utcEpochMs: 43 } },
  { eventId: "stop", kind: "sessionStopped" },
]) {
  const next = wrap({ ...eventBase, sessionId: "draft-session", prior: await prior.identify(), baseStateRevision: sessionEvents.length,
    resultStateRevision: sessionEvents.length + 1, ...fields });
  sessionEvents.push(next.copyBytes());
  prior = next;
}
const fixedOutput = await projectDraftSessionLifecycleToBaseline(sessionProject.copyBytes(), limits, pinnedSnapshot.copyBytes(),
  sessionEvents, baselineSessionScore, 4096, "host", "fixed-session", [
    { eventId: "start", uncertaintyMs: 1 }, { eventId: "assign", effectivePerformanceTick: 0 },
    { eventId: "change", uncertaintyMs: 2 }, { eventId: "stop", effectivePerformanceTick: 960 },
  ]);
check(fixedSessionSchema, JSON.parse(Buffer.from(fixedOutput.output.copyBytes())), "reissued 0.7 snapshot", true, fixedValidator);
const fixedEvents = [];
for (const row of fixedOutput.events) {
  const value = JSON.parse(Buffer.from(row.output.copyBytes()));
  check(fixedSessionSchema, value, `reissued 0.7 ${value.payload.changeKind}`, true, fixedValidator);
  const path = "session/event.json";
  const eventIdentity = await row.output.identify();
  const fixedScore = ByteSequence.capture(baselineSessionScore, limits.maxExpandedBytes);
  const scoreIdentity = await fixedScore.identify();
  const archive = writeStoredOstfp("score.json", ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64),
    wrap({
      packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "fixed-event", title: "Fixed event",
      score: { path: "score.json", format: "OSTF", version: "5.4.0", sha256: scoreIdentity.sha256 },
      documents: [{ id: "event", path, role: "distributedSession", family: value.profile,
        version: "0.7", sha256: eventIdentity.sha256 }],
      assets: [], bindings: [],
    }), fixedScore, [[path, row.output]], limits).copyBytes();
  const plan = planNativeOstfpMigration(await inspectOstfpMigrationSource(archive, limits));
  assert.deepEqual(plan.blockers, [{ code: "draft-companion-unsupported", path }]);
  const extracted = await extractOstfpMigrationReviewCompanions(archive, limits, row.output.byteLength);
  assert.deepEqual(extracted.original.copyBytes(), archive);
  assert.equal(extracted.entries.length, 1);
  assert.deepEqual(extracted.entries[0].bytes.copyBytes(), row.output.copyBytes());
  fixedEvents.push({ archive: Buffer.from(archive).toString("base64"),
    event: Buffer.from(row.output.copyBytes()).toString("base64") });
}
const fixedEventBytes = fixedOutput.events.map(row => row.output.copyBytes());
const fixedSnapshotBytes = fixedOutput.output.copyBytes();
const verifyFixedHistory = events => verifyBaselineSessionStateHistory(
  baselineSessionScore, fixedSnapshotBytes, events, limits, 4096, "host");
const fixedHistory = await verifyFixedHistory([...fixedEventBytes, fixedEventBytes[0]]);
assert.equal(fixedHistory.sessionStatus, "stopped");
assert.equal(fixedHistory.stateRevision, 4);
assert.equal(fixedHistory.position.visitId, "next");
assert.deepEqual(fixedHistory.originalSnapshot.copyBytes(), fixedSnapshotBytes);
assert.deepEqual(fixedHistory.events.map(event => event.copyBytes()), fixedEventBytes);
await assert.rejects(verifyFixedHistory([fixedEventBytes[1], fixedEventBytes[0], ...fixedEventBytes.slice(2)]),
  error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
if (python) {
  const verification = spawnSync(resolve(python), ["-I", "-c", `
import base64, json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (OstfpLimits, extract_ostfp_migration_review_companions,
    inspect_ostfp_migration_source, plan_native_ostfp_migration, SdkError, verify_baseline_session_state_history)
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
fixture = json.load(sys.stdin)
events = []
for item in fixture["events"]:
    archive = base64.b64decode(item["archive"])
    event = base64.b64decode(item["event"])
    plan = plan_native_ostfp_migration(inspect_ostfp_migration_source(archive, limits))
    assert [(item.code, item.path) for item in plan.blockers] == [("draft-companion-unsupported", "session/event.json")]
    result = extract_ostfp_migration_review_companions(archive, limits, len(event))
    assert result.original.copy_bytes() == archive
    assert len(result.entries) == 1 and result.entries[0].bytes.copy_bytes() == event
    events.append(event)
score = base64.b64decode(fixture["score"])
snapshot = base64.b64decode(fixture["snapshot"])
result = verify_baseline_session_state_history(score, snapshot, [*events, events[0]], limits, 4096, "host")
assert (result["sessionStatus"], result["stateRevision"], result["position"]["visitId"]) == ("stopped", 4, "next")
assert result["originalSnapshot"].copy_bytes() == snapshot
assert [event.copy_bytes() for event in result["events"]] == events
try:
    verify_baseline_session_state_history(score, snapshot, [events[1], events[0], *events[2:]], limits, 4096, "host")
except SdkError as error:
    assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
else:
    raise AssertionError("Out-of-order fixed event history was accepted")
`, pythonSdkPath], { input: JSON.stringify({ events: fixedEvents,
    score: Buffer.from(baselineSessionScore).toString("base64"),
    snapshot: Buffer.from(fixedSnapshotBytes).toString("base64") }), encoding: "utf8" });
  if (verification.error) throw verification.error;
  assert.equal(verification.status, 0, verification.stderr);
}
console.log(`PASS all four fixed 0.7 event types retained for migration review (${python ? "TypeScript and Python" : "TypeScript"})`);
console.log(`PASS fixed 0.7 lifecycle history, exact retransmission and stale order (${python ? "TypeScript and Python" : "TypeScript"})`);
const evidenced = await attachDraftPackageEvidence(inspection.original.copyBytes(), limits,
  "generation", "schema-evidence", "evidence.json", limits.maxExpandedBytes);
const evidenceProject = await inspectNativeOstfpDraft(evidenced.copyBytes(), limits);
const evidence = JSON.parse(new TextDecoder().decode(evidenceProject.readMember("evidence.json").copyBytes()));
const evidenceSchema = "native-package-evidence.draft-1.schema.json";
check(evidenceSchema, evidence, "authored embedded evidence");
const withEvidence = JSON.parse(new TextDecoder().decode(evidenceProject.readMember("manifest.json").copyBytes()));
check(evidenceSchema, { ...evidence, subject: withEvidence }, "evidence rejects an unprojected Manifest containing its own descriptor", false);
check(evidenceSchema, { ...evidence, subject: { ...evidence.subject, bindings: {} } }, "evidence rejects malformed subject bindings", false);
const baseProject = bare.copyBytes();
const resultProject = writeStoredOstfp("score.json", ByteSequence.capture(Buffer.from("application/vnd.ostf-project+zip"), 64), wrap({ ...bareManifest, title: "Distinct result" }), score, [], limits).copyBytes();
const baseContext = await authorDraftEvidence(baseProject, limits, { kind: "generation-context", id: "base" });
const resultContext = await authorDraftEvidence(resultProject, limits, { kind: "generation-context", id: "result" });
check("native-evidence.draft-1.schema.json", baseContext, "authored external generation evidence");
check("native-evidence.draft-1.schema.json", { ...baseContext, assertion: "unknown" }, "generation evidence rejects an assertion", false);
const request = await authorDraftGenerationRequest(baseProject, limits, wrap(baseContext).copyBytes(), 4096,
  { id: "request", trackId: core.tracks[0].id, startTick: 0, durationTicks: 480, instruction: "Propose a phrase 🎼" });
const requestSchema = "native-generation-request.draft-1.schema.json";
check(requestSchema, request, "authored generation request");
check(requestSchema, { ...request, instruction: "bad" + String.fromCharCode(0xd800) }, "request rejects an unpaired surrogate", false);
const outcome = await authorDraftGenerationOutcome(
  { project: baseProject, context: wrap(baseContext).copyBytes() },
  { project: resultProject, context: wrap(resultContext).copyBytes() }, limits, wrap(request).copyBytes(), 4096, "outcome");
const outcomeSchema = "native-generation-outcome.draft-1.schema.json";
check(outcomeSchema, outcome, "authored generation outcome");
check(outcomeSchema, { ...outcome, outputContext: { ...outcome.outputContext, artifact: { sha256: "0".repeat(64), byteLength: 0 } } },
  "outcome rejects zero-length output context", false);
const sessionWithSnapshot = await attachDraftSessionSnapshot(sessionProject.copyBytes(), limits,
  pinnedSnapshot.copyBytes(), 4096, "session-version-check", "session.json");
const withClaim = await attachDraftPackageEvidence(evidenced.copyBytes(), limits,
  "reproducibility", "claim-version-check", "claim.json", limits.maxExpandedBytes);
const payloadCases = [];
for (const [role, project, code] of [
  ["productionSession", fallback, "SDK.INVALID_MANIFEST"],
  ["expression", inspection, "SDK.INVALID_MANIFEST"],
  ["dsp", fallback, "SDK.INVALID_MANIFEST"],
  ["distributedSession", await inspectNativeOstfpDraft(sessionWithSnapshot.copyBytes(), limits), "SDK.INVALID_STRUCTURE"],
  ["generation", evidenceProject, "SDK.INVALID_STRUCTURE"],
  ["reproducibility", await inspectNativeOstfpDraft(withClaim.copyBytes(), limits), "SDK.INVALID_STRUCTURE"],
]) {
  const declared = decodeMember(project, "manifest.json");
  const descriptor = declared.documents.find(row => row.role === role);
  const value = decodeMember(project, descriptor.path);
  value.profileVersion = descriptor.version.replace(/-draft\.1$/u, "");
  check(migration.companionSchemaFiles[role][0], value, `schema rejects a wrong ${role} payload version`, false);
  const body = wrap(value);
  descriptor.sha256 = (await body.identify()).sha256;
  const trailing = project.memberPaths.filter(path => !["mimetype", "manifest.json", project.scorePath].includes(path))
    .map(path => [path, path === descriptor.path ? body : project.readMember(path)]);
  const archive = writeStoredOstfp(project.scorePath, mime, wrap(declared), project.score.original, trailing, limits);
  const bytes = archive.copyBytes();
  try {
    await inspectNativeOstfpDraft(bytes, limits);
    throw new Error(`Unexpected acceptance of wrong ${role} payload version`);
  } catch (error) {
    if (error.diagnostic?.code !== code) throw error;
  }
  payloadCases.push({ role, code, bytes: Buffer.from(bytes).toString("base64") });
}
if (python) {
  const checked = spawnSync(python, ["-I", "-c", `
from base64 import b64decode
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_draft
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
for case in json.load(sys.stdin):
    try:
        inspect_native_ostfp_draft(b64decode(case["bytes"]), limits)
    except SdkError as error:
        assert error.diagnostic.code == case["code"], (case["role"], error)
    else:
        raise RuntimeError("Unexpected acceptance: " + case["role"])
`, pythonSdkPath], { input: JSON.stringify(payloadCases), encoding: "utf8" });
  if (checked.error) throw checked.error;
  if (checked.status !== 0) throw new Error(checked.stderr);
}
console.log(`PASS companion payload version checks (${python ? "TypeScript and Python" : "TypeScript"})`);
const baselineProfileValidator = new Ajv2020({ strict: false, allErrors: true, validateFormats: false });
for (const name of ["ostf-common-1.0", "ostf-audio-model-1.0", "ostf-production-session-0.7",
  "ostf-musical-expression-1.0", "ostf-portable-dsp-1.0"]) {
  const filename = `${name}.schema.json`;
  baselineProfileValidator.addSchema(await readRepositoryJson(`${lock.extractTo}/schema/${filename}`), uri(filename));
}
const fixedDsp = await inspectOstfp(fallbackSource, limits);
const fixedExpression = await inspectOstfp(originalHistoryFixture, limits);
const reviewCases = [];
const emptyExtensionCases = [];
for (const [role, sourceProject, filename, code] of [
  ["productionSession", fixedDsp, "ostf-production-session-0.7.schema.json", "draft-production-review-required"],
  ["expression", fixedExpression, "ostf-musical-expression-1.0.schema.json", "draft-companion-review-required"],
  ["dsp", fixedDsp, "ostf-portable-dsp-1.0.schema.json", "draft-companion-review-required"],
]) {
  const declared = decodeMember(sourceProject, "manifest.json");
  const descriptor = declared.documents.find(row => row.role === role);
  const value = decodeMember(sourceProject, descriptor.path);
  if (role !== "productionSession") {
    const empty = { ...value, extensions: {}, ...(role === "dsp" ? {
      graphs: value.graphs.map(graph => ({ ...graph, extensions: {} })),
    } : {}) };
    const emptyBody = wrap(empty);
    const emptyManifest = structuredClone(declared);
    emptyManifest.documents.find(row => row.role === role).sha256 = (await emptyBody.identify()).sha256;
    const members = sourceProject.memberPaths
      .filter(path => !["mimetype", "manifest.json", sourceProject.scorePath].includes(path))
      .map(path => [path, path === descriptor.path ? emptyBody : sourceProject.readMember(path)]);
    const input = writeStoredOstfp(sourceProject.scorePath, mime, wrap(emptyManifest), sourceProject.score.original, members, limits).copyBytes();
    const migrated = await migrateOstfpToNativeDraft(input, limits);
    const moved = decodeMember(migrated.inspection, descriptor.path);
    compare(moved.extensions, {}, `Empty draft ${role} extensions`);
    if (role === "dsp") compare(moved.graphs.map(graph => graph.extensions), empty.graphs.map(graph => graph.extensions), "Empty DSP graph extensions");
    check(migration.companionSchemaFiles[role][0], moved, `draft schema accepts empty ${role} extensions`);
    const projected = await projectDraftOstfpToBaseline(migrated.output.copyBytes(), limits);
    compare(projected.inspection.readMember(descriptor.path).copyBytes(), emptyBody.copyBytes(), `Restored empty ${role} extensions`);
    emptyExtensionCases.push({ path: descriptor.path, input: Buffer.from(input).toString("base64"),
      expected: Buffer.from(emptyBody.copyBytes()).toString("base64") });
  }
  const data = { comment: "Preserve the original extension bytes" };
  if (role === "productionSession") value.hostExtensions = [{ namespace: "org.example.review", version: "1", data }];
  else value.extensions = { "org.example.review": { version: "1", data } };
  check(filename, value, `fixed ${role} schema accepts the opaque extension`, true, baselineProfileValidator);
  const body = wrap(value);
  descriptor.sha256 = (await body.identify()).sha256;
  const replacements = new Map([[descriptor.path, body]]);
  if (role === "productionSession") {
    const dspDescriptor = declared.documents.find(row => row.role === "dsp");
    const dsp = wrap({ ...decodeMember(sourceProject, dspDescriptor.path), productionSha256: descriptor.sha256 });
    dspDescriptor.sha256 = (await dsp.identify()).sha256;
    replacements.set(dspDescriptor.path, dsp);
  }
  const trailing = sourceProject.memberPaths.filter(path => !["mimetype", "manifest.json", sourceProject.scorePath].includes(path))
    .map(path => [path, replacements.get(path) ?? sourceProject.readMember(path)]);
  const bytes = writeStoredOstfp(sourceProject.scorePath, mime, wrap(declared), sourceProject.score.original, trailing, limits).copyBytes();
  const preflight = await inspectOstfpMigrationSource(bytes, limits);
  const plan = planNativeOstfpMigration(preflight);
  compare(plan.blockers, [{ code, path: descriptor.path }], `Review blocker for ${role}`);
  compare(plan.original.copyBytes(), bytes, `Original review package for ${role}`);
  compare(preflight.inspection.readMember(descriptor.path).copyBytes(), body.copyBytes(), `Original review member for ${role}`);
  const extracted = await extractOstfpMigrationReviewCompanions(bytes, limits, body.byteLength);
  compare(extracted.original.copyBytes(), bytes, `Extracted source for ${role}`);
  compare(extracted.originalIdentity, plan.historyIdentity, `Extracted source identity for ${role}`);
  compare(extracted.entries.map(entry => entry.blocker), [{ code, path: descriptor.path }], `Extracted blocker for ${role}`);
  compare(extracted.entries[0].bytes.copyBytes(), body.copyBytes(), `Exact extracted member for ${role}`);
  compare(extracted.entries[0].identity, await body.identify(), `Extracted member identity for ${role}`);
  compare(extracted.extractedBytes, body.byteLength, `Extracted byte length for ${role}`);
  try {
    await extractOstfpMigrationReviewCompanions(bytes, limits, body.byteLength - 1);
    throw new Error(`Unexpected extraction beyond limit for ${role}`);
  } catch (error) {
    if (error.diagnostic?.code !== "SDK.RESOURCE_LIMIT") throw error;
  }
  try {
    await migrateOstfpToNativeDraft(bytes, limits);
    throw new Error(`Unexpected migration of ${role} extension`);
  } catch (error) {
    if (error.diagnostic?.code !== "SDK.UNSUPPORTED_FORMAT") throw error;
  }
  reviewCases.push({ code, path: descriptor.path, body: Buffer.from(body.copyBytes()).toString("base64"),
    bytes: Buffer.from(bytes).toString("base64") });
}
if (python) {
  const checked = spawnSync(python, ["-I", "-c", `
from base64 import b64decode
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (OstfpLimits, SdkError, extract_ostfp_migration_review_companions,
                      inspect_ostfp_migration_source, migrate_ostfp_to_native_draft,
                      plan_native_ostfp_migration, project_draft_ostfp_to_baseline)
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
cases = json.load(sys.stdin)
for case in cases["empty"]:
    moved = migrate_ostfp_to_native_draft(b64decode(case["input"]), limits)
    projected = project_draft_ostfp_to_baseline(moved.output.copy_bytes(), limits)
    assert projected.inspection.read_member(case["path"]).copy_bytes() == b64decode(case["expected"])
for case in cases["review"]:
    data = b64decode(case["bytes"])
    source = inspect_ostfp_migration_source(data, limits)
    plan = plan_native_ostfp_migration(source)
    assert plan.original.copy_bytes() == data
    assert [(item.code, item.path) for item in plan.blockers] == [(case["code"], case["path"])]
    assert source.inspection.read_member(case["path"]).copy_bytes() == b64decode(case["body"])
    original_body = b64decode(case["body"])
    extracted = extract_ostfp_migration_review_companions(data, limits, len(original_body))
    assert extracted.original.copy_bytes() == data and extracted.original_identity == plan.history_identity
    assert extracted.extracted_bytes == len(original_body)
    entry, = extracted.entries
    assert entry.blocker == plan.blockers[0] and entry.bytes.copy_bytes() == original_body
    assert entry.identity == source.inspection.read_member(case["path"]).identify()
    try:
        extract_ostfp_migration_review_companions(data, limits, len(original_body) - 1)
    except SdkError as error:
        assert error.diagnostic.code == "SDK.RESOURCE_LIMIT"
    else:
        raise RuntimeError("Unexpected extraction beyond limit")

    try:
        migrate_ostfp_to_native_draft(data, limits)
    except SdkError as error:
        assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    else:
        raise RuntimeError("Unexpected migration of " + case["path"])
`, pythonSdkPath], { input: JSON.stringify({ review: reviewCases, empty: emptyExtensionCases }), encoding: "utf8" });
  if (checked.error) throw checked.error;
  if (checked.status !== 0) throw new Error(checked.stderr);
}
console.log(`PASS baseline companion extension migration review (${python ? "TypeScript and Python" : "TypeScript"})`);
const reviewDirectory = await mkdtemp(join(tmpdir(), "ostf-migration-review-"));
const reviewInput = join(reviewDirectory, "source.ostfp");
const reviewOutput = join(reviewDirectory, "companion.json");
const generationInput = fileURLToPath(new URL("../reference/ostf-5.4.0/examples/12-generation-candidate.ostfp", import.meta.url));
const migrationOutput = join(reviewDirectory, "migrated.ostfp");
const restorationOutput = join(reviewDirectory, "restored.ostfp");
const identifyBytes = bytes => ({ sha256: createHash("sha256").update(bytes).digest("hex"), byteLength: bytes.length });
const converters = [[process.execPath, [fileURLToPath(npmEntry("bin/ostf-convert.mjs"))]]];
if (python) converters.push([python, ["-I", "-c",
  "import sys; sys.path.insert(0, sys.argv.pop(1)); from ostf_sdk.convert_cli import main; sys.exit(main())", pythonSdkPath]]);
try {
  for (const [executable, prefix] of converters) {
    const runConverter = (...args) => {
      const result = spawnSync(executable, [...prefix, ...args], { encoding: "utf8" });
      if (result.error) throw result.error;
      return result;
    };
    for (const reviewFixture of [reviewCases[0], ...opaqueReviewCases]) {
      const reviewArchive = Buffer.from(reviewFixture.bytes, "base64");
      const reviewBody = Buffer.from(reviewFixture.body, "base64");
      await writeFile(reviewInput, reviewArchive, { flag: "wx" });
      const invoke = path => runConverter("extract-migration-review", reviewInput, path, reviewOutput);
      const missing = invoke("not-a-member.json");
      if (missing.error) throw missing.error;
      if (missing.status !== 1 || !missing.stderr.startsWith("SDK.UNRESOLVED_RESOURCE:")) throw new Error(missing.stderr);
      const extracted = invoke(reviewFixture.path);
      if (extracted.error) throw extracted.error;
      if (extracted.status !== 0) throw new Error(extracted.stderr);
      compare(JSON.parse(extracted.stdout), { reportVersion: 1, operation: "extract-migration-review",
        path: reviewFixture.path, code: reviewFixture.code, sourceIdentity: identifyBytes(reviewArchive),
        identity: identifyBytes(reviewBody) }, "Migration review CLI report");
      compare(await readFile(reviewOutput), reviewBody, "Exact CLI extraction");
      const repeated = invoke(reviewFixture.path);
      if (repeated.error) throw repeated.error;
      if (repeated.status !== 1 || !repeated.stderr.startsWith("CLI.OUTPUT_EXISTS:")) throw new Error(repeated.stderr);
      compare(await readFile(reviewOutput), reviewBody, "Untouched CLI destination");
      await rm(reviewOutput);
      compare(await readFile(reviewInput), reviewArchive, "Untouched CLI source");
      if (opaqueReviewCases.includes(reviewFixture)) {
        const option = ["--archive-optional-supplement", reviewFixture.path];
        const plan = runConverter("plan-migration", reviewInput, ...option);
        if (reviewFixture.code === "required-opaque-document") {
          if (plan.status !== 1 || !plan.stderr.startsWith("SDK.INVALID_ARGUMENT:")) throw new Error(plan.stderr);
        } else {
          if (plan.status !== 0 || JSON.parse(plan.stdout).archiveOptionalSupplementPath !== reviewFixture.path) {
            throw new Error(plan.stderr || plan.stdout);
          }
          const migrated = runConverter("migrate-draft", reviewInput, migrationOutput, ...option);
          if (migrated.status !== 0) throw new Error(migrated.stderr);
          const restored = runConverter("restore-source", migrationOutput, restorationOutput);
          if (restored.status !== 0) throw new Error(restored.stderr);
          compare(await readFile(restorationOutput), reviewArchive, "Exact CLI supplement restoration");
          await rm(restorationOutput);
          const promoted = runConverter("migrate-candidate", migrationOutput, restorationOutput);
          if (promoted.status !== 0) throw new Error(promoted.stderr);
          const stored = await readZip(ByteSequence.capture(await readFile(restorationOutput), limits.maxArchiveBytes), limits);
          if (stored.has(reviewFixture.path)) throw new Error("Archived supplement is still active");
          compare(Buffer.from(stored.get("history/source.ostfp").copyBytes()), reviewArchive, "Exact candidate source history");
          const restoreCandidate = runConverter("restore-candidate-source", restorationOutput, reviewOutput);
          if (restoreCandidate.status !== 0) throw new Error(restoreCandidate.stderr);
          const report = JSON.parse(restoreCandidate.stdout);
          compare(report.historyId, "source", "Candidate source history ID");
          compare(report.identity, identifyBytes(reviewArchive), "Candidate source identity");
          compare(await readFile(reviewOutput), reviewArchive, "Exact candidate CLI source restoration");
          const repeatedRestore = runConverter("restore-candidate-source", restorationOutput, reviewOutput);
          if (repeatedRestore.status !== 1 || !repeatedRestore.stderr.startsWith("CLI.OUTPUT_EXISTS:")) {
            throw new Error(repeatedRestore.stderr);
          }
          compare(await readFile(reviewOutput), reviewArchive, "Untouched candidate restoration destination");
          await rm(reviewOutput);
          await rm(restorationOutput);
          await rm(migrationOutput);
        }
      }
      await rm(reviewInput);
    }

    const selection = ["--archive-generation", "generation.json"];
    const implicitPlan = runConverter("plan-migration", generationInput);
    if (implicitPlan.status !== 1 || JSON.parse(implicitPlan.stdout).eligible) {
      throw new Error("Expected Generation evidence to block default CLI migration.");
    }
    const explicitPlan = runConverter("plan-migration", generationInput, ...selection);
    if (explicitPlan.status !== 0) throw new Error(explicitPlan.stderr);
    const selectedPlan = JSON.parse(explicitPlan.stdout);
    if (!selectedPlan.eligible || selectedPlan.archiveGenerationPath !== "generation.json" || selectedPlan.blockers.length) {
      throw new Error("Incorrect planned Generation archival.");
    }
    if (runConverter("plan-migration", generationInput, ...selection, ...selection).status !== 2) {
      throw new Error("Expected duplicate archive option rejection.");
    }
    const migrated = runConverter("migrate-draft", generationInput, migrationOutput, ...selection);
    if (migrated.status !== 0) throw new Error(migrated.stderr);
    const project = await inspectNativeOstfpDraft(await readFile(migrationOutput), limits);
    if (project.memberPaths.includes("generation.json")) throw new Error("Generation document is still active.");
    const restored = runConverter("restore-source", migrationOutput, restorationOutput);
    if (restored.status !== 0) throw new Error(restored.stderr);
    compare(await readFile(restorationOutput), await readFile(generationInput), "Exact CLI Generation archive restoration");
    await rm(migrationOutput);
    await rm(restorationOutput);

  }
} finally {
  await rm(reviewOutput, { force: true });
  await rm(reviewInput, { force: true });
  await rm(migrationOutput, { force: true });
  await rm(restorationOutput, { force: true });
  await rmdir(reviewDirectory);
}
console.log(`PASS migration review CLI exact extraction and no overwrite (${python ? "TypeScript and Python" : "TypeScript"})`);
console.log(`PASS CLI Generation archival migration and exact restoration (${python ? "TypeScript and Python" : "TypeScript"})`);
if (failures) process.exitCode = 1;
