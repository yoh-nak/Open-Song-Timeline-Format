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
