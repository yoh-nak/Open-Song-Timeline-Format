import assert from "node:assert/strict";
import test from "node:test";
import { identity, installedToolsChecks, verifyDetachedAdoptionReplay,
  verifyEditionAdoptionReplay, verifyRecoveredEditEvidence } from "./verify_edition_adoption_replay.mjs";

const bytes = value => Buffer.from(JSON.stringify(value));
const commit = "a".repeat(40);
const version = "1.0.0";
const source = {
  sourceCommit: commit, typescriptVersion: version, filename: "edition.zip", ...identity(Buffer.from("edition")),
};
const receipt = bytes(source);
const distribution = bytes({ npmArchive: identity(Buffer.from("npm")), pythonWheel: identity(Buffer.from("wheel")) });
const evidence = {
  version: 1, sourceCommit: commit, environment: { os: "Linux" },
  sdk: {
    comparedVersion: version, javascriptInput: "installed", pythonInput: "installed",
    distribution: { ...JSON.parse(distribution), distributionReport: { name: "verification.json", ...identity(distribution) } },
  },
  editionSource: {
    archive: { name: source.filename, sha256: source.sha256, byteLength: source.byteLength },
    receipt: { name: "source-package-receipt.json", ...identity(receipt) },
  },
  checks: Object.fromEntries([...installedToolsChecks, "offline-graphs", "ostfp-handoff"].map(id => [id, { status: "pass" }])),
};

test("an extracted replay identifies its ZIP, receipt, packages and acceptance matrix", () => {
  const matrix = bytes(evidence);
  const report = verifyEditionAdoptionReplay(matrix, receipt, distribution, commit, version);
  assert.deepEqual(report.sourceArchive, evidence.editionSource.archive);
  assert.deepEqual(report.sourceReceipt, evidence.editionSource.receipt);
  assert.deepEqual(report.replayMatrix, identity(matrix));
  assert.deepEqual(report.distribution, evidence.sdk.distribution);
});

test("rejects other same-version source or distribution bytes and skipped acceptance", () => {
  const matrix = bytes(evidence);
  const otherArchive = bytes({ ...source, ...identity(Buffer.from("other edition")) });
  assert.throws(() => verifyEditionAdoptionReplay(matrix, otherArchive, distribution, commit, version),
    /bound to the verified source ZIP and receipt/u);
  const otherDistribution = bytes({ ...JSON.parse(distribution), npmArchive: identity(Buffer.from("other npm")) });
  assert.throws(() => verifyEditionAdoptionReplay(matrix, receipt, otherDistribution, commit, version),
    /bound to the verified distribution/u);
  const skipped = { ...evidence, checks: { ...evidence.checks, "offline-graphs": { status: "not-run" } } };
  assert.throws(() => verifyEditionAdoptionReplay(bytes(skipped), receipt, distribution, commit, version), /offline-graphs/u);
});

test("detached host-seek replay is tied to the exact Linux candidate and acceptance ZIP", () => {
  const archive = Buffer.from("acceptance ZIP fixture");
  const name = "acceptance.zip";
  const detached = {
    sdkVersion: version,
    filesVerified: 123,
    capabilityAndDsp: "matched",
    nativeReplay: ["Verified 12 evidence files against the saved matrix."],
    toolReplay: "Verified retained artifacts for 68 paired cases",
    hostSeekReplay: ["vst3-native-id-host-seek", "vst3-native-id-host-seek-master"],
    candidateBinding: {
      replayPlatform: "Linux", candidateSourceCommit: commit,
      acceptanceArchive: { name, ...identity(archive) },
      distributionReport: identity(distribution), candidatePackages: JSON.parse(distribution),
    },
  };
  const check = (report, zip = archive) =>
    verifyDetachedAdoptionReplay(bytes(report), name, zip, distribution, commit, version);
  assert.deepEqual(check(detached).replayReport, identity(bytes(detached)));
  assert.throws(() => check(detached, Buffer.from("renamed or replaced bundle")), /identifies the acceptance ZIP/u);
  assert.throws(() => check({ ...detached, nativeReplay: [] }), /verified retained native evidence/u);
  assert.throws(() => check({ ...detached, hostSeekReplay: [] }), /both retained host seek cases/u);
  assert.throws(() => check({ ...detached, candidateBinding: {
    ...detached.candidateBinding, candidatePackages: { pythonWheel: identity(Buffer.from("other wheel")) },
  } }), /identifies the candidate SDK archives/u);
  assert.throws(() => check({ ...detached, candidateBinding: {
    ...detached.candidateBinding, replayPlatform: "Windows",
  } }), /Detached replay runner OS/u);
});

test("release evidence binds both recovery paths and all three runners to the candidate", () => {
  const first = "1".repeat(64);
  const second = "2".repeat(64);
  const path = firstWriter => ({
    firstWriter, staleStatus: "stale-before-proposal", staleCode: "SDK.STALE_ARTIFACT",
    status: "committed-and-undone", undoDepth: [0, 1, 0],
  });
  const recovery = {
    version: 1, sourceCommit: commit, sdkVersion: version,
    captures: {
      "ubuntu-24.04": { os: "Linux", architecture: "x86_64" },
      "windows-2022": { os: "Windows", architecture: "AMD64" },
      "macos-15": { os: "Darwin", architecture: "arm64" },
    },
    paths: { javascript: path("python"), python: path("javascript") },
    files: {
      "source.ostfp": "3".repeat(64), "preset.bin": "4".repeat(64),
      "javascript-first.ostfp": first, "python-first.ostfp": first,
      "javascript-second.ostfp": second, "python-second.ostfp": second,
      "javascript-undo.ostfp": first, "python-undo.ostfp": first,
    },
    velocities: [[100, 96], [90, 96], [80, 96]],
  };
  const sourceBytes = bytes(recovery);
  assert.deepEqual(verifyRecoveredEditEvidence(sourceBytes, commit, version),
    { ...recovery, reportIdentity: identity(sourceBytes) });

  const controls = [
    changed => { changed.sourceCommit = "b".repeat(40); },
    changed => { changed.sdkVersion = "1.1.8"; },
    changed => { delete changed.captures["macos-15"]; },
    changed => { changed.paths.python.firstWriter = "python"; },
    changed => { changed.files["python-second.ostfp"] = "5".repeat(64); },
    changed => {
      changed.files["python-undo.ostfp"] = second;
      changed.files["javascript-undo.ostfp"] = second;
    },
    changed => { changed.velocities[2][0] = 96; },
  ];
  for (const change of controls) {
    const changed = structuredClone(recovery);
    change(changed);
    assert.throws(() => verifyRecoveredEditEvidence(bytes(changed), commit, version), assert.AssertionError);
  }
});
