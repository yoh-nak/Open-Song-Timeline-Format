import { checkBindingCapabilities } from "./check_binding_capabilities.mjs";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFile, readdir } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { verifyPublicSchemaLayout } from "./check_public_schema_layout.mjs";
import { liteOutcomeFiles, verifyLiteConversionOutcomes } from "./verify_lite_conversion_outcomes.mjs";

const args = process.argv.slice(2);
const musicXmlRuntimeFloor = args.at(-2) === "--musicxml-runtime-floor" ? args.splice(-2)[1] : undefined;
const runnerPlatform = args.at(-2) === "--runner-platform" ? args.splice(-2)[1] : undefined;
const python = args.at(-2) === "--inspect-package-metadata" ? args.splice(-2)[1] : undefined;
const requireCandidate = args.at(-1) === "--require-candidate";
if (requireCandidate) args.pop();
const requireCurrentReport = args.at(-1) === "--require-current-report";
if (requireCurrentReport) args.pop();
const [directory, option, value, extra] = args;
const commitPattern = /^(?:[a-f0-9]{40}|[a-f0-9]{64})$/u;
if (!directory || (option !== undefined && (!value || extra !== undefined ||
    (option !== "--scope" && (option !== "--source-commit" || !commitPattern.test(value)))))) {
  console.error("Usage: node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY [--scope SDK_SCOPE_JSON | --source-commit COMMIT] [--require-current-report] [--require-candidate] [--inspect-package-metadata PYTHON] [--runner-platform OS/ARCH] [--musicxml-runtime-floor REPLAY_DIRECTORY]");
  process.exit(2);
}

async function verify(path, identity) {
  const bytes = await readFile(path);
  assert.equal(bytes.byteLength, identity.byteLength, `Byte length: ${path}`);
  assert.equal(createHash("sha256").update(bytes).digest("hex"), identity.sha256, `SHA-256: ${path}`);
  return bytes;
}

const report = JSON.parse(await readFile(join(directory, "verification.json"), "utf8"));
if (runnerPlatform !== undefined) {
  const [os, arch, extra] = runnerPlatform.split("/");
  const platforms = { Linux: "linux", macOS: "darwin", Windows: "win32" };
  const architectures = {
    X64: { node: "x64", python: ["amd64", "x86_64", "win-amd64"] },
    ARM64: { node: "arm64", python: ["aarch64", "arm64", "win-arm64"] },
  };
  assert.ok(extra === undefined && Object.hasOwn(platforms, os) && Object.hasOwn(architectures, arch),
    "Unsupported runner platform, expected Linux, macOS or Windows with X64 or ARM64");
  const expectedPlatform = platforms[os];
  const expectedArchitecture = architectures[arch];
  const { node, python: recordedPython } = report.runtimePlatform ?? {};
  assert.ok(node && recordedPython, "Missing Node.js or Python runtime platform evidence");
  assert.deepEqual(node, { platform: expectedPlatform, architecture: expectedArchitecture.node },
    "Recorded Node.js runtime platform differs from the expected runner");
  assert.equal(recordedPython.platform, expectedPlatform, "Recorded Python platform differs from the expected runner");
  assert.equal(recordedPython.pointerBits, 64, "Expected a 64-bit Python runtime");
  const pythonArchitecture = typeof recordedPython.architecture === "string" ? recordedPython.architecture.toLowerCase() : "";
  assert.ok(expectedArchitecture.python.includes(pythonArchitecture) &&
    (expectedPlatform === "win32") === pythonArchitecture.startsWith("win-"),
    "Recorded Python architecture differs from the expected runner");
  console.log("Verified the recorded Node.js and Python runtime platform for " + runnerPlatform + ".");
}
if (requireCurrentReport) assert.equal(report.distributionReportVersion, 2, "Expected the current SDK distribution report");
if (requireCandidate) {
  assert.ok(report.installedCliLog, "Missing installed CLI evidence");
  assert.ok(report.installedLiteOutcomeLogs, "Missing installed Lite conversion results");
  assert.equal(report.installedCandidateSchemaAndSdkChecks, "passed", "Expected installed candidate conformance");
  assert.ok(report.candidatePublicLayoutReplay, "Missing regenerated candidate public schema layout");
  assert.equal(report.candidateRoundTripFixture?.publicSchemaChecks, "passed", "Expected candidate public schema round trip");
}
if (report.distributionReportVersion !== undefined) {
  assert.ok([1, 2].includes(report.distributionReportVersion), "Unsupported SDK distribution report version");
  const candidateChecksPassed = report.installedCandidateSchemaAndSdkChecks === "passed";
  for (const field of ["candidateSchemaFiles", "candidateConformanceLog", "candidatePublicLayoutCatalog",
    "candidatePublicLayoutReplay", "candidateRoundTripFixture"]) {
    if (candidateChecksPassed) assert.ok(report[field], `Missing candidate distribution evidence: ${field}`);
    else assert.equal(report[field], null, `Unexpected candidate distribution evidence: ${field}`);
  }
}
if (report.distributionReportVersion === 2) {
  assert.equal(typeof report.sdkVersion, "string");
  assert.ok(report.sdkVersion.length > 0, "Missing SDK version for the installed profiles");
  assert.deepEqual(Object.keys(report.implementationProfiles ?? {}).sort(), ["python", "typescript"]);
  const declarations = [];
  for (const binding of ["typescript", "python"]) {
    const entry = report.implementationProfiles[binding];
    const filename = binding + "-implementation-profile.json";
    assert.equal(entry.filename, filename, "Implementation Profile filename for " + binding);
    const profile = JSON.parse(await verify(join(directory, filename), entry));
    assert.equal(profile.profile, "OSTF-Implementation-Profile");
    assert.equal(profile.profileVersion, "1.0.0");
    assert.equal(profile.implementation.id, "org.ostf.sdk." + binding);
    assert.equal(profile.implementation.version, report.sdkVersion);
    const { claims, offers, dependencies } = profile;
    assert.ok([claims, offers, dependencies].every(Array.isArray), "Missing installed declarations for " + binding);
    declarations.push({ claims, offers, dependencies });
  }
  if (["1.1.28", "1.1.29"].includes(report.sdkVersion)) checkBindingCapabilities(...declarations);
  else assert.deepEqual(declarations[0], declarations[1], "Installed SDK declarations disagree across packages");
  console.log("Verified the implementation profiles captured from both installed packages.");
}
for (const [field, operation] of [["installedMusicXmlTempoCases", "tempo"], ["installedMusicXmlRepeatCases", "repeat"]]) {
  const evidence = report[field];
  if (requireCurrentReport || musicXmlRuntimeFloor !== undefined) {
    assert.ok(evidence, `Missing MusicXML ${operation} conversion evidence`);
  }
  if (evidence === undefined) continue;
  const filename = `musicxml-${operation}-conversion-cases.json`;
  assert.equal(evidence?.filename, filename, `MusicXML ${operation} conversion evidence filename`);
  await verify(join(directory, filename), evidence);
  if (musicXmlRuntimeFloor !== undefined) await verify(join(musicXmlRuntimeFloor, filename), evidence);
  console.log(`Verified the recorded MusicXML ${operation} conversion results.`);
}
if (musicXmlRuntimeFloor !== undefined) {
  const replay = JSON.parse(await readFile(join(musicXmlRuntimeFloor, "runtime-floor-replay.json"), "utf8"));
  assert.equal(replay.nodeVersion, "v22.0.0", "MusicXML replay Node.js version");
  assert.equal(replay.pythonVersion, "Python 3.11.9", "MusicXML replay Python version");
  await verify(join(directory, "verification.json"), replay.distributionReport);
  assert.deepEqual(replay.installedArchives, { npmArchive: report.npmArchive, pythonWheel: report.pythonWheel },
    "MusicXML runtime-floor installed archive identities differ from the distribution report");
  console.log("Verified both MusicXML runtime-floor results against this distribution report.");
}
if (report.sourceCheckout !== undefined) {
  const { started, finished } = report.sourceCheckout;
  for (const observation of [started, finished]) {
    if (observation === null) continue;
    assert.match(observation?.commit ?? "", commitPattern, "Observed source commit");
    assert.equal(typeof observation.clean, "boolean", "Observed worktree cleanliness");
  }
  if (started?.clean && finished?.clean && started.commit === finished.commit) {
    console.log("Recorded matching clean checkout observations for " + started.commit + ".");
  } else {
    console.log("Source commit attribution is incomplete or the checkout was observed to differ.");
  }
}
function verifyRecordedCheckout(commit) {
  for (const phase of ["started", "finished"]) {
    assert.deepEqual(report.sourceCheckout?.[phase], { commit, clean: true }, `Source checkout (${phase})`);
  }
}
if (option === "--source-commit") verifyRecordedCheckout(value);
const artifacts = await readdir(directory);
const packagePaths = [];
for (const [extension, identity] of [[".tgz", report.npmArchive], [".whl", report.pythonWheel]]) {
  const names = artifacts.filter(name => name.endsWith(extension));
  assert.equal(names.length, 1, `Expected exactly one ${extension} artifact`);
  const path = join(directory, names[0]);
  await verify(path, identity);
  packagePaths.push(path);
}
if (python !== undefined) {
  assert.equal(report.distributionReportVersion, 2, "Package metadata requires a report with installed profiles");
  assert.ok(report.installedPackages, "Missing metadata observed after isolated package installation");
  const inspector = fileURLToPath(new URL("./inspect_sdk_package_metadata.py", import.meta.url));
  const actual = JSON.parse(execFileSync(python, ["-I", inspector, ...packagePaths], {
    encoding: "utf8", timeout: 30_000,
  }));
  assert.deepEqual(actual, report.installedPackages, "Archive metadata differs from the isolated installations");
  assert.equal(actual.typescript.version, report.sdkVersion, "npm archive version differs from the installed profiles");
  console.log("Verified npm and wheel versions and names against the isolated installations and SDK profiles.");
  if (report.distributionNotices !== undefined) {
    const notices = JSON.parse(execFileSync(python, ["-I", inspector, "--verify-distribution-notices", ...packagePaths], {
      encoding: "utf8", timeout: 30_000,
    }));
    assert.deepEqual(notices, report.distributionNotices, "Archive notice hashes differ from the distribution report");
    console.log("Verified archive licenses and third-party notices.");
  }
}

if (report.installedInstrumentRecall !== undefined) {
  const evidence = report.installedInstrumentRecall;
  assert.equal(evidence.filename, "installed-instrument-recall.json");
  const observation = JSON.parse(await verify(join(directory, evidence.filename), evidence));
  assert.deepEqual(observation, {
    status: "passed", scope: "synthetic-offline-save-reopen", sdkVersion: report.sdkVersion,
    hosts: 2, refusalControls: 6,
  });
}

if (report.installedCliLog !== undefined || report.installedPreparedSessionRouteCli !== undefined) {
  assert.equal(report.installedCliSmoke, "passed");
  assert.equal(report.installedCliLog.filename, "installed-cli.log");
  const log = (await verify(join(directory, "installed-cli.log"), report.installedCliLog)).toString("utf8");
  const lines = new Set(log.split(/\r?\n/u));
  if (requireCandidate) {
    const operations = [
      "finite Performance Plan validation verified for baseline Score and candidate OSTFP",
      "6.0 Reproducibility diagnostics locate the member and JSON Pointer",
      "baseline and candidate Validators rejected dangling Voices without Special Tracks",
      "Converter preserved the migration input and extracted the exact Score for review",
    ];
    for (const label of ["npm", "Python"]) {
      for (const operation of operations) {
        assert.ok(lines.has(label + ": " + operation), "Missing candidate CLI evidence for " + label + ": " + operation);
      }
    }
    console.log("Verified migration and scoped Validator outcomes for both installed SDKs.");
  }
  if (report.installedPreparedSessionRouteCli !== undefined) {
    assert.equal(report.installedPreparedSessionRouteCli, "passed");
    for (const label of ["npm", "Python"]) {
      assert.ok(lines.has(label + ": prepared session route, absence and invalid snapshot verified"),
        "Missing installed prepared session CLI evidence for " + label);
    }
    console.log("Verified installed prepared session route CLI evidence.");
  }
  const nativeInputs = Object.entries(report.nativeToolInputs);
  for (const [role, { byteLength, sha256 }] of nativeInputs) {
    assert.ok(["probe", "fixture"].includes(role));
    assert.ok(Number.isSafeInteger(byteLength) && byteLength > 0);
    assert.match(sha256, /^[a-f0-9]{64}$/u);
  }
  assert.equal(log.includes("Installed OSTF Tools negotiation verified (native Windows fixture)"),
    nativeInputs.length > 0, "Native fixture evidence");
  if (nativeInputs.length > 0) {
    assert.ok(report.nativeToolInputs.probe && report.nativeToolInputs.fixture);
  }
  console.log("Verified installed CLI log identity and native test input records.");
}

if (report.installedLiteOutcomeLogs !== undefined) {
  const logs = report.installedLiteOutcomeLogs;
  assert.deepEqual(Object.keys(logs).sort(), Object.keys(liteOutcomeFiles).sort(), "Installed Lite result languages");
  const [javascript, python] = await Promise.all(Object.entries(liteOutcomeFiles).map(async ([language, filename]) => {
    assert.equal(logs[language].filename, filename, "Installed Lite result filename");
    return JSON.parse(await verify(join(directory, filename), logs[language]));
  }));
  const fixtures = new URL("../examples/sdk/lite-projection/", import.meta.url);
  verifyLiteConversionOutcomes(javascript, python,
    await readFile(new URL("rehearsal.ostf", fixtures)), await readFile(new URL("rehearsal.ostfp", fixtures)));
  console.log("Verified seven Lite conversion outcomes and both installed SDK result logs.");
}

if (report.installedAudioModelLog !== undefined) {
  const filename = "installed-audio-model.log";
  assert.equal(report.installedAudioModelLog.filename, filename);
  assert.equal(report.installedCandidateRenderCliChecks, "passed");
  const log = (await verify(join(directory, filename), report.installedAudioModelLog)).toString("utf8");
  assert.ok(log.includes("Audio Model CLI verified both STFT diagnostics, deferred Render and input preservation"),
    "Missing installed Audio Model audit CLI evidence");
  console.log("Verified installed Audio Model audit CLI evidence.");
}

if (report.installedSessionCheckpointLog !== undefined ||
    report.installedSessionCheckpointInterop?.reorderedLifecycleDelivery !== undefined) {
  const filename = "installed-session-checkpoint.json";
  assert.equal(report.installedSessionCheckpointLog?.filename, filename, "Missing session checkpoint log identity");
  const evidence = JSON.parse(await verify(join(directory, filename), report.installedSessionCheckpointLog));
  assert.deepEqual(evidence, report.installedSessionCheckpointInterop, "Installed session checkpoint evidence");
  assert.equal(evidence.reorderedLifecycleDelivery, "passed");
  if (Object.hasOwn(evidence, "sqliteInterruptedWriters")) {
    assert.deepEqual(evidence.sqliteInterruptedWriters, {
      typescriptToPython: "passed", pythonToTypeScript: "passed",
    }, "Installed SQLite checkpoint recovery after writer exit");
  }
  console.log("Verified installed session checkpoint log identity and reordered lifecycle result.");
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

const candidateFixture = report.candidateRoundTripFixture;
if (candidateFixture) {
  assert.equal(report.installedCandidateSchemaAndSdkChecks, "passed");
  const fixture = join(directory, "candidate-roundtrip-fixture");
  const filename = "portable-dsp.candidate.ostfp";
  await verify(join(fixture, filename), candidateFixture.archive);
  const expected = JSON.parse(await verify(join(fixture, "expected.json"), candidateFixture.expected));
  assert.deepEqual(expected.candidate, { filename, ...candidateFixture.archive }, "Candidate round-trip fixture identity");
  if (expected.standaloneScore) {
    const scoreFilename = "portable-dsp.candidate.ostf";
    const identity = candidateFixture.standaloneScore;
    assert.deepEqual(expected.standaloneScore, { filename: scoreFilename, ...identity }, "Candidate standalone Score identity");
    assert.deepEqual(identity, { sha256: expected.score.sha256, byteLength: expected.score.byteLength }, "Candidate OSTFP Score identity");
    await verify(join(fixture, scoreFilename), identity);
  } else {
    assert.equal(candidateFixture.standaloneScore, undefined);
  }
  if (candidateFixture.sdkControlChecks !== undefined) {
    assert.equal(candidateFixture.sdkControlChecks, "passed", "Candidate SDK control check status");
    assert.ok(expected.standaloneScore && expected.restoredSource, "Missing Candidate SDK control expectations");
  }
  if (candidateFixture.sdkSubtitleControlChecks !== undefined) {
    assert.equal(candidateFixture.sdkSubtitleControlChecks, "passed", "Candidate SDK subtitle control check status");
    assert.equal(candidateFixture.sdkControlChecks, "passed", "Missing Candidate SDK title control check");
  }
  if (candidateFixture.publicSchemaChecks !== undefined) {
    assert.equal(candidateFixture.publicSchemaChecks, "passed", "Candidate fixture public schema checks");
    assert.equal(candidateFixture.sdkSubtitleControlChecks, "passed", "Missing subtitle control fixture");
    assert.ok(report.candidatePublicLayoutCatalog, "Missing public schema catalog");
  }
  if (candidateFixture.sdkSubtitleOnlyControlChecks !== undefined) {
    assert.equal(candidateFixture.sdkSubtitleOnlyControlChecks, "passed", "Candidate SDK subtitle-only control check status");
    assert.equal(candidateFixture.sdkSubtitleControlChecks, "passed", "Missing Candidate SDK combined metadata control check");
  }
  if (candidateFixture.sdkUnexpectedChangesRejected !== undefined) {
    assert.equal(candidateFixture.sdkUnexpectedChangesRejected, "passed", "Candidate SDK unexpected-change control status");
    assert.equal(candidateFixture.sdkControlChecks, "passed", "Missing positive Candidate SDK control check");
  }
  if (expected.restoredSource !== undefined) {
    assert.equal(expected.sourceFixture, "04-portable-dsp.ostfp", "Candidate source fixture");
    const lock = JSON.parse(await readFile(new URL("../baseline.lock.json", import.meta.url), "utf8"));
    const pinned = lock.members.find(member => member.path === "examples/04-portable-dsp.ostfp");
    const entry = expected.history.find(row => row.id === expected.restoredSource.historyId);
    assert.equal(entry?.kind, "project", "Candidate source history kind");
    assert.equal(entry.formatVersion, "1.4.0", "Candidate source history version");
    assert.deepEqual(expected.restoredSource.identity, { sha256: entry.sha256, byteLength: entry.byteLength },
      "Candidate source history identity");
    assert.deepEqual(expected.restoredSource.identity, { sha256: pinned.sha256, byteLength: pinned.byteLength },
      "Candidate source pinned baseline identity");
  }
  console.log("Verified Candidate round-trip fixture and expected results.");
}

if (report.candidatePublicLayoutCatalog) {
  assert.equal(report.installedCandidateSchemaAndSdkChecks, "passed");
  const layout = join(directory, "candidate-public-layout");
  const catalog = await verify(join(layout, "public-schema-catalog.json"), report.candidatePublicLayoutCatalog);
  const schemas = await verifyPublicSchemaLayout(layout, catalog);
  console.log(`Verified ${schemas.size} public-layout schemas and their catalog.`);
}

if (report.candidatePublicLayoutReplay) {
  assert.deepEqual(report.candidatePublicLayoutReplay, report.candidatePublicLayoutCatalog,
    "Regenerated candidate catalog identity");
  const replay = join(directory, "candidate-public-layout-replay");
  const catalog = await verify(join(replay, "public-schema-catalog.json"), report.candidatePublicLayoutReplay);
  await verifyPublicSchemaLayout(replay, catalog);
  console.log("Verified the regenerated candidate layout against the original catalog.");
}

if (option === "--scope") {
  const { candidateDistributionEvidence: evidence } = JSON.parse(await readFile(value, "utf8"));
  assert.ok(evidence, "Missing SDK candidate distribution evidence");
  verifyRecordedCheckout(evidence.sourceCommit);
  assert.equal(report.nodeVersion, `v${evidence.runtimes.node}`, "Scope Node runtime");
  assert.equal(report.pythonVersion, `Python ${evidence.runtimes.python}`, "Scope Python runtime");
  assert.equal(report.installedCandidateSchemaAndSdkChecks, "passed");
  assert.ok(report.candidatePublicLayoutCatalog && report.installedCliLog, "Missing public layout or installed CLI evidence");
  const registry = JSON.parse(await readFile(new URL("../registry/native-migration-draft-1.json", import.meta.url)));
  assert.deepEqual(evidence.wireVersions, registry.releaseCandidateWireVersions, "Scope candidate wire versions");
  console.log("Verified SDK scope against the recorded runtimes, source commit and candidate public layout.");
}
