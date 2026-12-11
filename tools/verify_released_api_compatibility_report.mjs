import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { verifyStabilityApiInventory } from "./sdk_stability_api_inventory.mjs";

const crossLanguageHandoffs = [
  "releasedNpmToCandidateWheel", "candidateWheelToReleasedNpm",
  "releasedWheelToCandidateNpm", "candidateNpmToReleasedWheel",
];

const functionalGroups = [
  "audio-analysis", "conversion", "core", "generation", "plugin", "rendering", "tools", "validation",
];

function verifyDeclarationInventory(inventory) {
  const { releasedFiles, unchangedFiles, changed, removed, added } = inventory ?? {};
  const declarationPath = path => typeof path === "string" && /\.d\.(?:ts|mts|cts)$/u.test(path);
  for (const list of [changed, removed, added]) {
    assert.ok(Array.isArray(list) && list.every(declarationPath), "Invalid TypeScript declaration inventory");
  }
  const paths = [...changed, ...removed, ...added];
  assert.equal(new Set(paths).size, paths.length, "Repeated TypeScript declaration path");
  assert.ok(Number.isInteger(unchangedFiles) && unchangedFiles >= 0, "Invalid unchanged declaration count");
  assert.ok(Number.isInteger(releasedFiles) && releasedFiles > 0, "Missing released TypeScript declaration inventory");
  assert.equal(unchangedFiles + changed.length + removed.length, releasedFiles,
    "TypeScript declaration inventory does not cover all released files");
}

function verifyExportDeclarations(audit, surfaces, checkChangeKind) {
  const entries = Object.keys(surfaces).filter(label => label.startsWith("TypeScript "));
  assert.equal(Object.keys(audit ?? {}).length, entries.length, "Incomplete TypeScript export declaration audit");
  for (const label of entries) {
    const entry = label.slice("TypeScript ".length);
    const { checked, changed, added } = audit?.[entry] ?? {};
    assert.equal(checked, surfaces[label].retained, "Missing TypeScript export declarations: " + entry);
    assert.ok(Array.isArray(changed) && changed.length <= checked, "Invalid TypeScript export declaration changes: " + entry);
    const names = new Set();
    for (const { name, previousSha256, candidateSha256, kind } of changed) {
      assert.ok(typeof name === "string" && name.length > 0 && !names.has(name), "Invalid TypeScript export name: " + entry);
      assert.match(previousSha256, /^[a-f0-9]{64}$/u, "Invalid released export declaration digest");
      assert.match(candidateSha256, /^[a-f0-9]{64}$/u, "Invalid candidate export declaration digest");
      assert.notEqual(previousSha256, candidateSha256, "Identical export declaration digests: " + name);
      if (checkChangeKind) {
        assert.ok(kind === "direct-declaration" || kind === "referenced-type",
          "Invalid TypeScript export declaration change kind: " + name);
      }
      names.add(name);
    }
    if (added !== undefined) {
      assert.ok(Array.isArray(added), "Invalid TypeScript export additions: " + entry);
      assert.deepEqual(added.map(({ name }) => name).sort(), surfaces[label].added,
        "TypeScript export additions differ from the public surface: " + entry);
      for (const { name, candidateSha256 } of added) {
        assert.ok(!names.has(name), "Duplicate TypeScript export declaration: " + name);
        assert.match(candidateSha256, /^[a-f0-9]{64}$/u, "Invalid added export declaration digest");
        names.add(name);
      }
    }
  }
}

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

export function verifyReleasedApiCompatibilityReport(bytes, receipt, sourceCommit, distribution, stability) {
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
  const [major, minor, patch] = receipt.sdkVersion.split(".").map(Number);
  if (major > 0 || minor >= 13) {
    verifyDeclarationInventory(compatibility.typeScriptDeclarations);
    for (const group of functionalGroups) {
      const pythonGroup = group.replaceAll("-", "_");
      for (const label of ["JavaScript ./" + group, "TypeScript ./" + group, "Python ostf_sdk." + pythonGroup]) {
        assert.ok(surfaces[label], "Missing released SDK API surface: " + label);
      }
      assert.ok(compatibility.pythonGroupCallSignatures?.[pythonGroup]?.checked > 0,
        "Missing Python group call signature results: " + pythonGroup);
    }
    verifyConsumer(compatibility.groupedTypeScriptConsumer, "functional entry points", true);
  }
  if (major > 0 || minor > 13 || (minor === 13 && patch >= 1)) {
    const checkChangeKind = major > 0 || minor > 13 || (minor === 13 && patch >= 2);
    if (checkChangeKind) {
      assert.equal(compatibility.typeScriptExportDeclarationAlgorithm, "package-type-references-v1",
        "Missing package type reference audit");
    }
    verifyExportDeclarations(compatibility.typeScriptExportDeclarations, surfaces, checkChangeKind);
    const methods = compatibility.pythonMethodCallSignatures ?? {};
    assert.ok(Number.isInteger(methods.checked) && methods.checked > 0,
      "Missing Python public method signature results");
    for (const field of ["uninspectable", "unverifiedDefaults"]) {
      assert.ok(Array.isArray(methods[field]) && methods[field].every(name => typeof name === "string"),
        "Missing Python public method diagnostics: " + field);
    }
  }
  verifyCheckpoints(compatibility.checkpointHandoff,
    ["releasedToCandidate", "candidateToReleased", ...crossLanguageHandoffs]);
  verifyCheckpoints(compatibility.interruptedCheckpointHandoff, crossLanguageHandoffs);
  return {
    released: compatibility.released,
    releasedSourceCommit: compatibility.sourceCommit,
    byteLength: bytes.byteLength,
    sha256: createHash("sha256").update(bytes).digest("hex"),
    ...(stability && { stabilityApiInventory: verifyStabilityApiInventory(
      compatibility.stabilityApiInventory, stability, compatibility.typeScriptExportDeclarations) }),
  };
}
