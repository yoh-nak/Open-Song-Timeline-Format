import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFile, readdir, writeFile } from "node:fs/promises";
import { basename, join } from "node:path";
import { fileURLToPath } from "node:url";
import { verifyReleasedApiCompatibilityReport } from "./verify_released_api_compatibility_report.mjs";
import { verifySdkRuntimeFloor } from "./verify_sdk_runtime_floor.mjs";
import { verifyPortableDspReleaseAbi } from "./verify_portable_dsp_release_abi.mjs";
import { identity, installedToolsChecks, verifyDetachedAdoptionReplay, verifyEditionAdoptionReplay,
  verifyInstalledAdoption, verifyRecoveredEditEvidence } from "./verify_edition_adoption_replay.mjs";

const args = process.argv.slice(2);
const recoveredEditPath = args.at(-2) === "--recovered-edit" ? args.splice(-2)[1] : undefined;
const detachedAdoption = args.at(-3) === "--adoption-bundle" ? args.splice(-3).slice(1) : undefined;
const edition = args.at(-3) === "--edition" ? args.splice(-3).slice(1) : undefined;
const adoption = args.at(-2) === "--adoption" ? args.splice(-2)[1] : undefined;
const dspAbi = args.at(-2) === "--portable-dsp-abi" ? args.splice(-2)[1] : undefined;
const sdkFloors = args.at(-2) === "--runtime-floors" ? args.splice(-2)[1] : undefined;
const currentPublicReceiptPath = args.at(-2) === "--current-public-release" ? args.splice(-2)[1] : undefined;
const [directory, sourceCommit, nodeVersion, pythonVersion, python, output, legacyReplayOrReceipt, releaseReceiptPath, extra] = args;
if (!directory || !/^(?:[a-f0-9]{40}|[a-f0-9]{64})$/u.test(sourceCommit ?? "") ||
    !/^\d+\.\d+\.\d+$/u.test(nodeVersion ?? "") || !/^\d+\.\d+\.\d+$/u.test(pythonVersion ?? "") ||
    !python || !output || extra !== undefined || (sdkFloors && (!legacyReplayOrReceipt || releaseReceiptPath !== undefined)) ||
    (dspAbi && !sdkFloors) || (currentPublicReceiptPath && !sdkFloors) || (detachedAdoption && !edition)) {
  console.error("Usage: node tools/verify_sdk_distribution_matrix.mjs EVIDENCE_DIRECTORY COMMIT NODE_VERSION PYTHON_VERSION PYTHON REPORT_PATH [LEGACY_WINDOWS_REPLAY_DIRECTORY [RELEASE_RECEIPT] | RELEASE_RECEIPT [--current-public-release RECEIPT] --runtime-floors FLOOR_EVIDENCE_DIRECTORY [--portable-dsp-abi ABI_EVIDENCE_DIRECTORY]] [--adoption ADOPTION_EVIDENCE_DIRECTORY] [--edition SOURCE_DIRECTORY REPLAY_DIRECTORY [--adoption-bundle ARCHIVE REPLAY_REPORT]] [--recovered-edit COMPARISON_REPORT]");
  process.exit(2);
}

const root = fileURLToPath(new URL("../", import.meta.url));
const actualCommit = execFileSync("git", ["rev-parse", "HEAD"], { cwd: root, encoding: "utf8" }).trim();
assert.equal(actualCommit, sourceCommit, "Verification checkout commit");
const scope = JSON.parse(await readFile(join(root, "sdk", "SCOPE.json"), "utf8"));
const musicXmlRuntimeFloor = sdkFloors ? undefined : legacyReplayOrReceipt;
const receiptFile = sdkFloors ? legacyReplayOrReceipt : releaseReceiptPath;
const releaseReceipt = receiptFile && JSON.parse(await readFile(receiptFile));
const currentPublicReceipt = currentPublicReceiptPath && JSON.parse(await readFile(currentPublicReceiptPath));
const verifier = fileURLToPath(new URL("./verify_sdk_distribution_artifacts.mjs", import.meta.url));
const runners = { "ubuntu-24.04": "Linux", "macos-15": "macOS", "windows-2022": "Windows" };
const abiArtifacts = { "ubuntu-24.04": "linux", "macos-15": "macos-15", "windows-2022": "windows-2022" };
const expectedFolders = Object.keys(runners).map(runner => "ostf-candidate-evidence-" + runner).sort();
const entries = await readdir(directory, { withFileTypes: true });
assert.deepEqual(entries.filter(entry => entry.isDirectory()).map(entry => entry.name).sort(),
  expectedFolders, "Candidate distribution matrix members");
if (sdkFloors) {
  const floorFolders = await readdir(sdkFloors, { withFileTypes: true });
  assert.deepEqual(floorFolders.filter(entry => entry.isDirectory()).map(entry => entry.name).sort(),
    Object.keys(runners).map(runner => "ostf-sdk-runtime-floor-" + runner).sort(), "Runtime floor matrix members");
}
if (dspAbi) {
  const abiFolders = await readdir(dspAbi, { withFileTypes: true });
  assert.deepEqual(abiFolders.filter(entry => entry.isDirectory()).map(entry => entry.name).sort(),
    Object.values(abiArtifacts).map(name => "ostf-sdk-release-abi-" + name).sort(), "Portable DSP ABI matrix members");
}

const platforms = {};
let common;
let commonAbi;
for (const [runner, os] of Object.entries(runners)) {
  const bundle = join(directory, "ostf-candidate-evidence-" + runner);
  const bytes = await readFile(join(bundle, "verification.json"));
  const report = JSON.parse(bytes);
  const { architecture } = report.runtimePlatform?.node ?? {};
  assert.ok(architecture === "x64" || architecture === "arm64", runner + " runtime architecture");
  assert.equal(report.sdkVersion, scope.sdkVersion, runner + " SDK version");
  assert.equal(report.installedPackages?.python?.version, scope.pythonPackageVersion, runner + " Python package version");
  assert.equal(report.nodeVersion, "v" + nodeVersion, runner + " Node.js version");
  assert.equal(report.pythonVersion, "Python " + pythonVersion, runner + " Python runtime version");
  console.log("Checking candidate evidence for " + runner);
  const replay = os === "Windows" && musicXmlRuntimeFloor !== undefined;
  execFileSync(process.execPath, [verifier, bundle, "--source-commit", sourceCommit, "--require-current-report",
    "--require-candidate", "--inspect-package-metadata", python, "--runner-platform", os + "/" + architecture.toUpperCase(),
    ...(replay ? ["--musicxml-runtime-floor", musicXmlRuntimeFloor] : [])],
  { stdio: "inherit", timeout: 60_000 });

  const profile = JSON.parse(await readFile(join(bundle, "typescript-implementation-profile.json")));
  const catalog = JSON.parse(await readFile(join(bundle, "candidate-public-layout", "public-schema-catalog.json")));
  const comparable = {
    claims: profile.claims, offers: profile.offers, dependencies: profile.dependencies,
    namespace: catalog.namespace, wireVersions: catalog.wireVersions,
    schemas: [...catalog.files].sort((left, right) => left.path.localeCompare(right.path, "en")),
    packages: report.installedPackages,
    distributionNotices: report.distributionNotices,
    musicXmlTempoCases: report.installedMusicXmlTempoCases,
    musicXmlRepeatCases: report.installedMusicXmlRepeatCases,
    instrumentRecall: report.installedInstrumentRecall,
    sqliteInterruptedWriters: report.installedSessionCheckpointInterop?.sqliteInterruptedWriters,
  };
  common ??= comparable;
  assert.deepEqual(comparable, common, runner + " candidate capabilities, schemas and package metadata");

  platforms[runner] = {
    runtimePlatform: report.runtimePlatform,
    distributionReport: identity(bytes),
    npmArchive: report.npmArchive,
    pythonWheel: report.pythonWheel,
    publicSchemaCatalog: report.candidatePublicLayoutCatalog,
    musicXmlTempoCases: report.installedMusicXmlTempoCases,
    musicXmlRepeatCases: report.installedMusicXmlRepeatCases,
    instrumentRecall: report.installedInstrumentRecall,
    sqliteInterruptedWriters: comparable.sqliteInterruptedWriters,
  };
  if (adoption) {
    const matrixBytes = await readFile(join(adoption, "sdk-adoption-" + runner, "matrix.json"));
    const matrix = JSON.parse(matrixBytes);
    verifyInstalledAdoption(matrix, bytes, sourceCommit, scope.sdkVersion, runner);
    platforms[runner].adoptionMatrix = identity(matrixBytes);
    platforms[runner].installedToolsChecks = installedToolsChecks;
  }
  if (replay) {
    const receipt = await readFile(join(musicXmlRuntimeFloor, "runtime-floor-replay.json"));
    platforms[runner].musicXmlRuntimeFloorReplay = {
      ...identity(receipt),
    };
  }
  if (sdkFloors) {
    platforms[runner].sdkRuntimeFloorReplay = await verifySdkRuntimeFloor(
      join(sdkFloors, "ostf-sdk-runtime-floor-" + runner), bytes, scope.sdkOneStabilityProposal);
    if (currentPublicReceipt) {
      assert.ok(platforms[runner].sdkRuntimeFloorReplay.adoption, "Missing runtime floor adoption report for " + runner);
    }
    console.log("Verified SDK runtime floors for " + runner);
  }
  if (dspAbi) {
    const abi = await readFile(join(dspAbi, "ostf-sdk-release-abi-" + abiArtifacts[runner], "abi-replay.json"));
    const { inventories, ...result } = verifyPortableDspReleaseAbi(abi, releaseReceipt, sourceCommit, report.runtimePlatform.node);
    const comparableAbi = Object.values(inventories).map(({ abiVersion, exports, capabilities }) => ({ abiVersion, exports, capabilities }));
    commonAbi ??= comparableAbi;
    assert.deepEqual(comparableAbi, commonAbi, "Portable DSP ABI inventories differ across runners");
    platforms[runner].portableDspReleaseAbi = result;
    console.log("Verified Portable DSP C ABI replacement for " + runner);
  }
  if (os === "Linux" && releaseReceipt) {
    const compatibility = await readFile(join(bundle, "released-api-compatibility.json"));
    platforms[runner].releasedApiCompatibility =
      verifyReleasedApiCompatibilityReport(compatibility, releaseReceipt, sourceCommit, report,
        sdkFloors ? scope.sdkOneStabilityProposal : undefined);
  }
  if (os === "Linux" && currentPublicReceipt) {
    const compatibility = await readFile(join(bundle, "current-public-api-compatibility.json"));
    platforms[runner].currentPublicApiCompatibility =
      verifyReleasedApiCompatibilityReport(compatibility, currentPublicReceipt, sourceCommit, report);
  }
  if (os === "Linux" && edition) {
    const [source, replay] = edition;
    const receipt = join(source, "source-package-receipt.json");
    const archives = (await readdir(source)).filter(name => name.endsWith(".zip"));
    assert.equal(archives.length, 1, "Expected one edition source archive");
    execFileSync(python, ["-B", join(root, "tools/verify_edition_source.py"), join(source, archives[0]),
      receipt, sourceCommit, detachedAdoption ? "--require-detached-adoption" : "--require-adoption"],
    { stdio: "inherit", timeout: 60_000 });
    platforms[runner].editionAdoptionReplay = verifyEditionAdoptionReplay(
      await readFile(join(replay, "matrix.json")), await readFile(receipt), bytes, sourceCommit, scope.sdkVersion);
    if (detachedAdoption) {
      const [archivePath, replayReport] = detachedAdoption;
      platforms[runner].detachedAdoptionReplay = verifyDetachedAdoptionReplay(
        await readFile(replayReport), basename(archivePath), await readFile(archivePath), bytes, sourceCommit, scope.sdkVersion);
    }
  }
}

const recoveredEdit = recoveredEditPath
  ? verifyRecoveredEditEvidence(await readFile(recoveredEditPath), sourceCommit, scope.sdkVersion)
  : undefined;

await writeFile(output, JSON.stringify({
  matrixReportVersion: 1, sourceCommit, sdkVersion: scope.sdkVersion, nodeVersion, pythonVersion,
  packages: common.packages, distributionNotices: common.distributionNotices, wireVersions: common.wireVersions, platforms,
  recoveredEdit,
}, null, 2) + "\n", { flag: "wx" });
