import assert from "node:assert/strict";
import { createHash } from "node:crypto";

export const installedToolsChecks = ["tools-editing", "tools-companion", "tools-split-audio", "tools-archive-edit",
  "tools-sqlite-revision-guard", "tools-discovery"];

export const identity = bytes => ({ byteLength: bytes.byteLength, sha256: createHash("sha256").update(bytes).digest("hex") });

export function verifyInstalledAdoption(matrix, distributionBytes, sourceCommit, sdkVersion, context) {
  const distribution = JSON.parse(distributionBytes);
  assert.equal(matrix.version, 1, context + " adoption matrix version");
  assert.equal(matrix.sourceCommit, sourceCommit, context + " adoption source commit");
  assert.equal(matrix.sdk.comparedVersion, sdkVersion, context + " adoption SDK version");
  assert.equal(matrix.sdk.pythonInput, "installed", context + " adoption Python installation");
  assert.equal(matrix.sdk.javascriptInput, "installed", context + " adoption npm installation");
  assert.deepEqual(matrix.sdk.distribution, {
    distributionReport: { name: "verification.json", ...identity(distributionBytes) },
    npmArchive: distribution.npmArchive,
    pythonWheel: distribution.pythonWheel,
  }, context + " adoption evidence is bound to the verified distribution");
  for (const check of installedToolsChecks) {
    assert.equal(matrix.checks[check]?.status, "pass", context + " installed SDK " + check);
  }
}

// The caller verifies the ZIP and its source receipt before accepting the association.
export function verifyEditionAdoptionReplay(matrixBytes, receiptBytes, distributionBytes, sourceCommit, sdkVersion) {
  const matrix = JSON.parse(matrixBytes);
  const receipt = JSON.parse(receiptBytes);
  assert.equal(receipt.sourceCommit, sourceCommit, "Edition receipt source commit");
  assert.equal(receipt.typescriptVersion, sdkVersion, "Edition receipt SDK version");
  assert.equal(matrix.environment.os, "Linux", "Edition replay runner OS");
  verifyInstalledAdoption(matrix, distributionBytes, sourceCommit, sdkVersion, "Extracted edition");
  for (const check of ["offline-graphs", "ostfp-handoff"]) {
    assert.equal(matrix.checks[check]?.status, "pass", "Extracted edition " + check);
  }
  const archive = { name: receipt.filename, sha256: receipt.sha256, byteLength: receipt.byteLength };
  const receiptIdentity = { name: "source-package-receipt.json", ...identity(receiptBytes) };
  assert.deepEqual(matrix.editionSource, { archive, receipt: receiptIdentity },
    "Edition replay is bound to the verified source ZIP and receipt");
  return { sourceArchive: archive, sourceReceipt: receiptIdentity, replayMatrix: identity(matrixBytes),
    distribution: matrix.sdk.distribution };
}

export function verifyDetachedAdoptionReplay(replayBytes, archiveName, archiveBytes, distributionBytes, sourceCommit, sdkVersion) {
  const replay = JSON.parse(replayBytes);
  const distribution = JSON.parse(distributionBytes);
  const binding = replay.candidateBinding;
  assert.equal(replay.sdkVersion, sdkVersion, "Detached replay SDK version");
  assert.equal(binding?.replayPlatform, "Linux", "Detached replay runner OS");
  assert.equal(binding.candidateSourceCommit, sourceCommit, "Detached replay candidate commit");
  assert.deepEqual(binding.acceptanceArchive, { name: archiveName, ...identity(archiveBytes) },
    "Detached replay identifies the acceptance ZIP");
  assert.deepEqual(binding.distributionReport, identity(distributionBytes), "Detached replay identifies the candidate report");
  assert.deepEqual(binding.candidatePackages, {
    npmArchive: distribution.npmArchive, pythonWheel: distribution.pythonWheel,
  }, "Detached replay identifies the candidate SDK archives");
  assert.ok(Number.isSafeInteger(replay.filesVerified) && replay.filesVerified > 0, "Detached replay verified file inventory");
  assert.equal(replay.capabilityAndDsp, "matched", "Detached replay ran the capability and DSP fixtures");
  assert.ok(Array.isArray(replay.nativeReplay) && replay.nativeReplay.some(line =>
    typeof line === "string" && /^Verified [1-9][0-9]* evidence files against the saved matrix\.$/u.test(line)),
    "Detached replay verified retained native evidence");
  assert.match(replay.toolReplay ?? "", /^Verified retained artifacts for [1-9][0-9]* paired cases$/u,
    "Detached replay ran the retained Tools verification");
  assert.deepEqual(replay.hostSeekReplay, ["vst3-native-id-host-seek", "vst3-native-id-host-seek-master"],
    "Detached replay checked both retained host seek cases");
  return { ...binding, replayReport: identity(replayBytes) };
}

export function verifyRecoveredEditEvidence(bytes, commit, sdkVersion) {
  const report = JSON.parse(bytes);
  assert.equal(report.version, 1, "Recovery comparison format");
  assert.equal(report.sourceCommit, commit, "Recovery comparison source commit");
  assert.equal(report.sdkVersion, sdkVersion, "Recovery comparison SDK version");
  const runners = { "ubuntu-24.04": "Linux", "windows-2022": "Windows", "macos-15": "Darwin" };
  assert.deepEqual(Object.keys(report.captures).sort(), Object.keys(runners).sort(), "Recovery capture environments");
  for (const [runner, os] of Object.entries(runners)) {
    assert.equal(report.captures[runner].os, os, runner + " recovery operating system");
    assert.match(report.captures[runner].architecture, /^(?:amd64|x86_64|aarch64|arm64)$/iu);
  }
  assert.deepEqual(Object.keys(report.paths).sort(), ["javascript", "python"], "Recovery host directions");
  const filenames = ["source.ostfp", "preset.bin"];
  for (const [host, peer] of [["javascript", "python"], ["python", "javascript"]]) {
    assert.deepEqual(report.paths[host], {
      firstWriter: peer, staleStatus: "stale-before-proposal", staleCode: "SDK.STALE_ARTIFACT",
      status: "committed-and-undone", undoDepth: [0, 1, 0],
    });
    for (const stage of ["first", "second", "undo"]) filenames.push(host + "-" + stage + ".ostfp");
  }
  assert.deepEqual(Object.keys(report.files).sort(), filenames.sort(), "Recovery archive digests");
  for (const digest of Object.values(report.files)) assert.match(digest, /^[a-f0-9]{64}$/u);
  for (const stage of ["first", "second", "undo"]) {
    assert.equal(report.files["python-" + stage + ".ostfp"], report.files["javascript-" + stage + ".ostfp"]);
  }
  assert.equal(report.files["python-undo.ostfp"], report.files["python-first.ostfp"], "Recovery Undo digest");
  assert.equal(new Set([report.files["source.ostfp"], report.files["python-first.ostfp"],
    report.files["python-second.ostfp"]]).size, 3, "Distinct recovery edit stages");
  assert.deepEqual(report.velocities, [[100, 96], [90, 96], [80, 96]], "Recovery note values");
  return { ...report, reportIdentity: identity(bytes) };
}
