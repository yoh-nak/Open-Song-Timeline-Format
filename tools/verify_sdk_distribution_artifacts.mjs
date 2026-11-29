import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile, readdir } from "node:fs/promises";
import { join } from "node:path";
import { verifyPublicSchemaLayout } from "./check_public_schema_layout.mjs";

const [directory, scopeOption, scopePath] = process.argv.slice(2);
if (!directory || (scopeOption !== undefined && (scopeOption !== "--scope" || !scopePath || process.argv.length !== 5))) {
  console.error("Usage: node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY [--scope SDK_SCOPE_JSON]");
  process.exit(2);
}

async function verify(path, identity) {
  const bytes = await readFile(path);
  assert.equal(bytes.byteLength, identity.byteLength, `Byte length: ${path}`);
  assert.equal(createHash("sha256").update(bytes).digest("hex"), identity.sha256, `SHA-256: ${path}`);
  return bytes;
}

const report = JSON.parse(await readFile(join(directory, "verification.json"), "utf8"));
if (report.sourceCheckout !== undefined) {
  const { started, finished } = report.sourceCheckout;
  for (const observation of [started, finished]) {
    if (observation === null) continue;
    assert.match(observation?.commit ?? "", /^(?:[a-f0-9]{40}|[a-f0-9]{64})$/u, "Observed source commit");
    assert.equal(typeof observation.clean, "boolean", "Observed worktree cleanliness");
  }
  if (started?.clean && finished?.clean && started.commit === finished.commit) {
    console.log("Recorded matching clean checkout observations for " + started.commit + ".");
  } else {
    console.log("Source commit attribution is incomplete or the checkout was observed to differ.");
  }
}
const artifacts = await readdir(directory);
for (const [extension, identity] of [[".tgz", report.npmArchive], [".whl", report.pythonWheel]]) {
  const names = artifacts.filter(name => name.endsWith(extension));
  assert.equal(names.length, 1, `Expected exactly one ${extension} artifact`);
  await verify(join(directory, names[0]), identity);
}

if (report.installedCliLog !== undefined) {
  assert.equal(report.installedCliSmoke, "passed");
  assert.equal(report.installedCliLog.filename, "installed-cli.log");
  const log = (await verify(join(directory, "installed-cli.log"), report.installedCliLog)).toString("utf8");
  const nativeInputs = Object.entries(report.nativeToolInputs);
  for (const [role, { byteLength, sha256 }] of nativeInputs) {
    assert.ok(["probe", "fixture", "studioScale", "studioVelocity", "studioNoteSplit"].includes(role));
    assert.ok(Number.isSafeInteger(byteLength) && byteLength > 0);
    assert.match(sha256, /^[a-f0-9]{64}$/u);
  }
  assert.equal(log.includes("Installed OSTF Tools negotiation verified (native Windows fixture)"),
    nativeInputs.length > 0, "Native fixture evidence");
  if (nativeInputs.length > 0) {
    assert.ok(report.nativeToolInputs.probe && report.nativeToolInputs.fixture);
  }
  assert.equal(log.includes("Studio Scale Editor component restored its saved state and returned the same public proposal"),
    Boolean(report.nativeToolInputs.studioScale), "Studio Scale state evidence");
  assert.equal(log.includes("Installed SDKs reopened each other's candidate OSTFP edits from the Studio Velocity Shaper"),
    Boolean(report.nativeToolInputs.studioVelocity), "Studio Velocity cross-SDK evidence");
  assert.equal(log.includes("Studio Note Split product proposal passed cross-SDK save, reopen, conflict and Undo checks"),
    Boolean(report.nativeToolInputs.studioNoteSplit), "Studio Note Split cross-SDK evidence");
  console.log("Verified installed CLI log identity and native test input records.");
}

async function verifySchemaFiles(schemas, files) {
  assert.deepEqual(files.map(entry => entry.filename).sort(), (await readdir(schemas)).sort(), "Schema snapshot membership");
  for (const entry of files) {
    assert.match(entry.filename, /^(?:LICENSE\.baseline|(?:native|ostf)-[a-z0-9.-]+\.schema\.json)$/u);
    await verify(join(schemas, entry.filename), entry);
  }
}

if (report.installedDraftSchemaAndSdkChecks === "passed") {
  assert.equal(report.draftSchemaCatalog?.filename, "schema-audit.json", "Missing schema catalog identity");
  const { kind, files, wireVersions } = JSON.parse(await verify(join(directory, "schema-audit.json"), report.draftSchemaCatalog));
  assert.equal(kind, "OSTF Draft Schema Bundle Catalog");
  if (wireVersions !== undefined || report.testedDraftWireVersions !== undefined) {
    assert.ok(wireVersions, "Missing catalog wire versions");
    assert.deepEqual(report.testedDraftWireVersions, wireVersions, "Tested draft wire versions");
  }
  await verifySchemaFiles(join(directory, "draft-schemas"), files);
  console.log(`Verified npm, wheel and ${files.length} cataloged draft schema bundle files.`);
} else {
  assert.equal(report.installedDraftSchemaAndSdkChecks, "not-run");
  assert.equal(report.draftSchemaCatalog, null);
  assert.equal(report.testedDraftWireVersions ?? null, null);
  console.log("Verified npm and wheel artifact identities.");
}

if (report.installedCandidateSchemaAndSdkChecks === "passed") {
  if (report.candidateSchemaFiles === undefined) {
    console.log("Historical report has no candidate schema file identities.");
  } else {
    assert.ok(Array.isArray(report.candidateSchemaFiles) && report.candidateSchemaFiles.length, "Missing candidate schema file identities");
    await verifySchemaFiles(join(directory, "candidate-schemas"), report.candidateSchemaFiles);
    console.log(`Verified ${report.candidateSchemaFiles.length} candidate schema bundle files.`);
  }
} else {
  assert.equal(report.installedCandidateSchemaAndSdkChecks ?? "not-run", "not-run");
  assert.equal(report.candidateSchemaFiles ?? null, null);
}

if (report.candidateConformanceLog !== undefined) {
  if (report.installedCandidateSchemaAndSdkChecks === "passed") {
    assert.equal(report.candidateConformanceLog?.filename, "candidate-conformance.log", "Missing candidate conformance log");
    await verify(join(directory, "candidate-conformance.log"), report.candidateConformanceLog);
    console.log("Verified candidate conformance log identity.");
  } else {
    assert.equal(report.candidateConformanceLog, null, "Unexpected candidate conformance log without a run");
  }
}

if (report.studioCandidateFixture) {
  assert.equal(report.installedCandidateSchemaAndSdkChecks, "passed");
  const fixture = join(directory, "studio-candidate-fixture");
  const filename = "portable-dsp.candidate.ostfp";
  await verify(join(fixture, filename), report.studioCandidateFixture.archive);
  const expected = JSON.parse(await verify(join(fixture, "expected.json"), report.studioCandidateFixture.expected));
  assert.deepEqual(expected.candidate, { filename, ...report.studioCandidateFixture.archive }, "Studio candidate fixture identity");
  if (expected.standaloneScore) {
    const scoreFilename = "portable-dsp.candidate.ostf";
    const identity = report.studioCandidateFixture.standaloneScore;
    assert.deepEqual(expected.standaloneScore, { filename: scoreFilename, ...identity }, "Studio standalone Score identity");
    assert.deepEqual(identity, { sha256: expected.score.sha256, byteLength: expected.score.byteLength }, "Studio OSTFP Score identity");
    await verify(join(fixture, scoreFilename), identity);
  } else {
    assert.equal(report.studioCandidateFixture.standaloneScore, undefined);
  }
  if (report.studioCandidateFixture.sdkControlChecks !== undefined) {
    assert.equal(report.studioCandidateFixture.sdkControlChecks, "passed", "Studio SDK control check status");
    assert.ok(expected.standaloneScore && expected.restoredSource, "Missing Studio SDK control expectations");
  }
  if (report.studioCandidateFixture.sdkSubtitleControlChecks !== undefined) {
    assert.equal(report.studioCandidateFixture.sdkSubtitleControlChecks, "passed", "Studio SDK subtitle control check status");
    assert.equal(report.studioCandidateFixture.sdkControlChecks, "passed", "Missing Studio SDK title control check");
  }
  if (report.studioCandidateFixture.publicSchemaChecks !== undefined) {
    assert.equal(report.studioCandidateFixture.publicSchemaChecks, "passed", "Studio fixture public schema checks");
    assert.equal(report.studioCandidateFixture.sdkSubtitleControlChecks, "passed", "Missing subtitle control fixture");
    assert.ok(report.candidatePublicLayoutCatalog, "Missing public schema catalog");
  }
  if (report.studioCandidateFixture.sdkSubtitleOnlyControlChecks !== undefined) {
    assert.equal(report.studioCandidateFixture.sdkSubtitleOnlyControlChecks, "passed", "Studio SDK subtitle-only control check status");
    assert.equal(report.studioCandidateFixture.sdkSubtitleControlChecks, "passed", "Missing Studio SDK combined metadata control check");
  }
  if (report.studioCandidateFixture.sdkUnexpectedChangesRejected !== undefined) {
    assert.equal(report.studioCandidateFixture.sdkUnexpectedChangesRejected, "passed", "Studio SDK unexpected-change control status");
    assert.equal(report.studioCandidateFixture.sdkControlChecks, "passed", "Missing positive Studio SDK control check");
  }
  if (expected.restoredSource !== undefined) {
    assert.equal(expected.sourceFixture, "04-portable-dsp.ostfp", "Studio source fixture");
    const lock = JSON.parse(await readFile(new URL("../baseline.lock.json", import.meta.url), "utf8"));
    const pinned = lock.members.find(member => member.path === "examples/04-portable-dsp.ostfp");
    const entry = expected.history.find(row => row.id === expected.restoredSource.historyId);
    assert.equal(entry?.kind, "project", "Studio source history kind");
    assert.equal(entry.formatVersion, "1.4.0", "Studio source history version");
    assert.deepEqual(expected.restoredSource.identity, { sha256: entry.sha256, byteLength: entry.byteLength },
      "Studio source history identity");
    assert.deepEqual(expected.restoredSource.identity, { sha256: pinned.sha256, byteLength: pinned.byteLength },
      "Studio source pinned baseline identity");
  }
  console.log("Verified Studio candidate fixture and expected results.");
}

if (report.candidatePublicLayoutCatalog) {
  assert.equal(report.installedCandidateSchemaAndSdkChecks, "passed");
  const layout = join(directory, "candidate-public-layout");
  const catalog = await verify(join(layout, "public-schema-catalog.json"), report.candidatePublicLayoutCatalog);
  const schemas = await verifyPublicSchemaLayout(layout, catalog);
  console.log(`Verified ${schemas.size} public-layout schemas and their catalog.`);
}

if (scopePath) {
  const { candidateDistributionEvidence: evidence } = JSON.parse(await readFile(scopePath, "utf8"));
  assert.ok(evidence, "Missing SDK candidate distribution evidence");
  for (const phase of ["started", "finished"]) {
    assert.deepEqual(report.sourceCheckout?.[phase], { commit: evidence.sourceCommit, clean: true }, `Scope source checkout (${phase})`);
  }
  assert.equal(report.nodeVersion, `v${evidence.runtimes.node}`, "Scope Node runtime");
  assert.equal(report.pythonVersion, `Python ${evidence.runtimes.python}`, "Scope Python runtime");
  assert.equal(report.installedCandidateSchemaAndSdkChecks, "passed");
  assert.ok(report.candidatePublicLayoutCatalog && report.installedCliLog, "Missing public layout or installed CLI evidence");
  const registry = JSON.parse(await readFile(new URL("../registry/native-migration-draft-1.json", import.meta.url)));
  assert.deepEqual(evidence.wireVersions, registry.releaseCandidateWireVersions, "Scope candidate wire versions");
  assert.ok(report.nativeToolInputs?.studioScale && report.nativeToolInputs?.studioVelocity, "Missing Studio product evidence");
  if (evidence.studioProductSha256 !== undefined) {
    const identities = Object.fromEntries(Object.entries(report.nativeToolInputs)
      .filter(([role]) => role.startsWith("studio"))
      .map(([role, identity]) => [role, identity.sha256]));
    assert.deepEqual(evidence.studioProductSha256, identities, "SDK scope Studio product identities");
  }
  console.log("Verified SDK scope against the recorded runtimes, source commit, candidate layout and Studio product audit.");
}
