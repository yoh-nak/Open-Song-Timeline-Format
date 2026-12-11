import assert from "node:assert/strict";
import { createHash } from "node:crypto";

const crossLanguageHandoffs = [
  "releasedNpmToCandidateWheel", "candidateWheelToReleasedNpm",
  "releasedWheelToCandidateNpm", "candidateNpmToReleasedWheel",
];

function verifyCheckpoints(results, directions) {
  for (const direction of directions) {
    assert.deepEqual(results?.[direction], {
      reopenedRevision: "2", restoredRevision: "3", staleWrite: "conflict", replayedReceiptRevision: "2",
    }, "Missing or invalid SQLite compatibility result: " + direction);
  }
}

function verifyConsumer(results, label, includesScoreHash = false) {
  assert.ok(results?.released && results?.candidate, "Missing TypeScript consumer results: " + label);
  const observations = value => {
    if (!includesScoreHash) return value;
    const { scoreSha256, ...observed } = value;
    assert.match(scoreSha256 ?? "", /^[a-f0-9]{64}$/u, "Missing staged Score hash");
    return observed;
  };
  const released = observations(results.released);
  assert.notEqual(Object.keys(released).length, 0, "Empty TypeScript consumer results: " + label);
  assert.deepEqual(observations(results.candidate), released, "Changed TypeScript consumer results: " + label);
}

export function verifyReleasedApiCompatibilityReport(bytes, receipt, sourceCommit, distribution) {
  const compatibility = JSON.parse(bytes);
  assert.equal(compatibility.released, receipt.sdkVersion, "Published compatibility baseline version");
  assert.equal(compatibility.sourceCommit, receipt.sourceCommit, "Published compatibility baseline commit");
  assert.equal(compatibility.candidateNpmVersion, distribution.sdkVersion, "Compatibility candidate SDK version");
  assert.deepEqual(compatibility.candidateDistribution, {
    sourceCommit, npmArchive: distribution.npmArchive, pythonWheel: distribution.pythonWheel,
  }, "Compatibility report refers to different candidate packages or commit");
  const surfaces = compatibility.surfaces ?? {};
  for (const label of ["npm entry points", "JavaScript .", "TypeScript .", "Python ostf_sdk"]) {
    assert.ok(surfaces[label], "Missing released SDK API surface: " + label);
  }
  for (const [label, { released, retained }] of Object.entries(surfaces)) {
    assert.ok(Number.isInteger(released) && released > 0, "Empty released SDK API surface: " + label);
    assert.equal(retained, released, "Released SDK API entries were lost: " + label);
  }
  assert.ok(compatibility.pythonCallSignatures?.checked > 0, "Missing Python call signature results");
  verifyConsumer(compatibility.typeScriptConsumer, "root");
  if (receipt.sdkVersion === "0.13.0" || surfaces["TypeScript ./conversion"]) {
    verifyConsumer(compatibility.groupedTypeScriptConsumer, "functional entry points", true);
  }
  verifyCheckpoints(compatibility.checkpointHandoff,
    ["releasedToCandidate", "candidateToReleased", ...crossLanguageHandoffs]);
  verifyCheckpoints(compatibility.interruptedCheckpointHandoff, crossLanguageHandoffs);
  return {
    released: compatibility.released,
    releasedSourceCommit: compatibility.sourceCommit,
    byteLength: bytes.byteLength,
    sha256: createHash("sha256").update(bytes).digest("hex"),
  };
}
