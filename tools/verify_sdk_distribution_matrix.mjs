import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFile, readdir, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { verifyReleasedApiCompatibilityReport } from "./verify_released_api_compatibility_report.mjs";

const [directory, sourceCommit, nodeVersion, pythonVersion, python, output, musicXmlRuntimeFloor, releaseReceiptPath, extra] = process.argv.slice(2);
if (!directory || !/^(?:[a-f0-9]{40}|[a-f0-9]{64})$/u.test(sourceCommit ?? "") ||
    !/^\d+\.\d+\.\d+$/u.test(nodeVersion ?? "") || !/^\d+\.\d+\.\d+$/u.test(pythonVersion ?? "") ||
    !python || !output || extra !== undefined) {
  console.error("Usage: node tools/verify_sdk_distribution_matrix.mjs EVIDENCE_DIRECTORY COMMIT NODE_VERSION PYTHON_VERSION PYTHON REPORT_PATH [MUSICXML_RUNTIME_FLOOR_DIRECTORY [RELEASE_RECEIPT]]");
  process.exit(2);
}

const root = fileURLToPath(new URL("../", import.meta.url));
const actualCommit = execFileSync("git", ["rev-parse", "HEAD"], { cwd: root, encoding: "utf8" }).trim();
assert.equal(actualCommit, sourceCommit, "Verification checkout commit");
const scope = JSON.parse(await readFile(join(root, "sdk", "SCOPE.json"), "utf8"));
const releaseReceipt = releaseReceiptPath && JSON.parse(await readFile(releaseReceiptPath));
const verifier = fileURLToPath(new URL("./verify_sdk_distribution_artifacts.mjs", import.meta.url));
const runners = { "ubuntu-24.04": "Linux", "macos-15": "macOS", "windows-2022": "Windows" };
const expectedFolders = Object.keys(runners).map(runner => "ostf-candidate-evidence-" + runner).sort();
const entries = await readdir(directory, { withFileTypes: true });
assert.deepEqual(entries.filter(entry => entry.isDirectory()).map(entry => entry.name).sort(),
  expectedFolders, "Candidate distribution matrix members");

const platforms = {};
let common;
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
    sqliteInterruptedWriters: report.installedSessionCheckpointInterop?.sqliteInterruptedWriters,
  };
  common ??= comparable;
  assert.deepEqual(comparable, common, runner + " candidate capabilities, schemas and package metadata");

  platforms[runner] = {
    runtimePlatform: report.runtimePlatform,
    distributionReport: { byteLength: bytes.byteLength, sha256: createHash("sha256").update(bytes).digest("hex") },
    npmArchive: report.npmArchive,
    pythonWheel: report.pythonWheel,
    publicSchemaCatalog: report.candidatePublicLayoutCatalog,
    musicXmlTempoCases: report.installedMusicXmlTempoCases,
    musicXmlRepeatCases: report.installedMusicXmlRepeatCases,
    sqliteInterruptedWriters: comparable.sqliteInterruptedWriters,
  };
  if (replay) {
    const receipt = await readFile(join(musicXmlRuntimeFloor, "runtime-floor-replay.json"));
    platforms[runner].musicXmlRuntimeFloorReplay = {
      byteLength: receipt.byteLength, sha256: createHash("sha256").update(receipt).digest("hex"),
    };
  }
  if (os === "Linux" && releaseReceipt) {
    const compatibility = await readFile(join(bundle, "released-api-compatibility.json"));
    platforms[runner].releasedApiCompatibility =
      verifyReleasedApiCompatibilityReport(compatibility, releaseReceipt, sourceCommit, report);
  }
}

await writeFile(output, JSON.stringify({
  matrixReportVersion: 1, sourceCommit, sdkVersion: scope.sdkVersion, nodeVersion, pythonVersion,
  packages: common.packages, distributionNotices: common.distributionNotices, wireVersions: common.wireVersions, platforms,
}, null, 2) + "\n", { flag: "wx" });
