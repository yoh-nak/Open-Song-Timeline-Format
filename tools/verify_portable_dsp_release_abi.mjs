import assert from "node:assert/strict";
import { createHash } from "node:crypto";

export function verifyPortableDspReleaseAbi(bytes, receipt, sourceCommit, { platform, architecture }) {
  const report = JSON.parse(bytes);
  assert.equal(report.reportVersion, 1, "Portable DSP ABI report version");
  assert.equal(report.releasedSdkVersion, receipt.sdkVersion, "Portable DSP ABI baseline edition");
  assert.equal(report.releasedSourceCommit, receipt.sourceCommit, "Portable DSP ABI baseline source");
  assert.equal(report.candidateSourceCommit, sourceCommit, "Portable DSP ABI candidate source");
  assert.equal(report.platform, platform, "Portable DSP ABI runtime platform");
  assert.match(report.machine ?? "", /^(?:x86_64|amd64|aarch64|arm64)$/iu, "Portable DSP ABI runtime machine");
  assert.equal(/^(?:x86_64|amd64)$/iu.test(report.machine) ? "x64" : "arm64", architecture,
    "Portable DSP ABI runtime architecture");
  const expected = /^[a-f0-9]{64}$/u;
  const { released, candidate, replacement } = report;
  for (const abi of [released, candidate]) {
    assert.equal(abi.abiVersion, 1, "Portable DSP ABI version");
    assert.match(abi.headerSha256 ?? "", expected, "Portable DSP C header digest");
    for (const [field, pattern, required] of [
      ["exports", /^portable_dsp_c_\w+$/u, ["portable_dsp_c_abi_version", "portable_dsp_c_capability_id"]],
      ["capabilities", /^[a-z0-9]+(?:-[a-z0-9]+)*$/u, ["gain"]],
    ]) {
      const names = abi[field];
      assert.ok(Array.isArray(names) && names.every(name => pattern.test(name)), "Invalid Portable DSP ABI " + field);
      assert.deepEqual(names, [...new Set(names)].sort(), "Unordered or repeated Portable DSP ABI " + field);
      assert.ok(required.every(name => names.includes(name)), "Missing Portable DSP ABI " + field);
    }
  }
  for (const kind of ["exports", "capabilities"]) {
    assert.ok(released[kind].every(name => candidate[kind].includes(name)),
      "Candidate omitted released Portable DSP ABI " + kind);
  }
  for (const field of ["consumerSha256", "previousSha256", "replacementSha256"]) {
    assert.match(replacement?.[field] ?? "", expected, "Portable DSP replay " + field);
  }
  assert.equal(replacement.sameLibraryBytes, replacement.previousSha256 === replacement.replacementSha256,
    "Portable DSP replay library digest equality");
  assert.equal(replacement.stdout, "0.25 -0.25 0.5 -0.125", "Portable DSP replay result");
  return { byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex"),
    abiVersion: candidate.abiVersion, exports: candidate.exports.length, capabilities: candidate.capabilities.length,
    inventories: { released, candidate } };
}
