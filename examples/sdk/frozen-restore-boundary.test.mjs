// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { test } from "node:test";

import { parseFrozenBoundaryJson, selectFrozenSource } from "./frozen-restore-boundary.mjs";

const binding = {
  format: "OSTF-FrozenRestoreBoundary-1", archiveSha256: "a".repeat(64), reviewSha256: "b".repeat(64),
  stateSha256: "c".repeat(64), waveSha256: "d".repeat(64), channelId: "lead",
  rendererKind: "clap", rendererId: "org.ostf.example", routeId: "activation-a",
  generation: 3, sampleRateHz: 48000, boundaryFrame: 8192,
};
const retained = { format: "OSTF-FrozenRetainedSource-1", binding, verifiedWaveSha256: binding.waveSha256 };
const native = { format: "OSTF-FrozenNativeReady-1", binding, readbackSha256: binding.stateSha256, readyFrame: 8191 };

test("matching readiness before the boundary selects native sound", () => {
  assert.deepEqual(selectFrozenSource(binding, retained, native), { selectedSource: "native", diagnostics: [] });
});

test("cross-project, stale, foreign and clock-mismatched receipts keep the reviewed WAV", () => {
  const substitutions = [
    ["archiveSha256", "e".repeat(64), "wrong-project"],
    ["reviewSha256", "f".repeat(64), "wrong-project"],
    ["channelId", "peer", "wrong-target"],
    ["rendererKind", "vst3", "wrong-target"],
    ["routeId", "activation-b", "wrong-transport-route"],
    ["generation", 2, "wrong-transport-generation"],
    ["generation", 4, "wrong-transport-generation"],
    ["sampleRateHz", 44100, "wrong-playback-boundary"],
    ["boundaryFrame", 8200, "wrong-playback-boundary"],
    ["waveSha256", "f".repeat(64), "wrong-asset-binding"],
  ];
  for (const [field, value, expected] of substitutions) {
    const result = selectFrozenSource(binding, retained, { ...native, binding: { ...binding, [field]: value } });
    assert.equal(result.selectedSource, "retained", field);
    const [issue] = result.diagnostics;
    assert.deepEqual([issue.code, issue.pointer, issue.targetId], [expected, "/prepared/binding/" + field, "lead"]);
  }
});

test("readiness at or after the boundary is late", () => {
  for (const readyFrame of [8192, 8193]) {
    const result = selectFrozenSource(binding, retained, { ...native, readyFrame });
    assert.equal(result.selectedSource, "retained");
    assert.equal(result.diagnostics[0].code, "restore-ready-too-late");
  }
});

test("without either proven identity, the selected channel stays silent", () => {
  const result = selectFrozenSource(binding, { ...retained, verifiedWaveSha256: "0".repeat(64) },
    { ...native, readbackSha256: "0".repeat(64) });
  assert.equal(result.selectedSource, "silence");
  assert.deepEqual(result.diagnostics.map((item) => item.pointer), ["/prepared/readbackSha256", "/retained/verifiedWaveSha256"]);
});

test("wire counters cannot become rounded or coerced integer tokens", () => {
  for (const value of ["8191.0", "8.191e3", "8191.0000000000001", "true", "\"8191\"", "-1", "9007199254740992"]) {
    const parsed = parseFrozenBoundaryJson(JSON.stringify(native).replace('"readyFrame":8191', '"readyFrame":' + value));
    const result = selectFrozenSource(binding, retained, parsed);
    assert.equal(result.selectedSource, "retained", value);
    assert.equal(result.diagnostics[0].code, "invalid-source-receipt", value);
  }
});

test("receipt objects and identity shapes remain strict", () => {
  for (const patch of [{ extra: true }, { readbackSha256: native.readbackSha256 + "\n" },
    { binding: { ...binding, routeId: "\u0085\u001c" } }]) {
    const result = selectFrozenSource(binding, retained, { ...native, ...patch });
    assert.equal(result.selectedSource, "retained");
    assert.equal(result.diagnostics[0].code, "invalid-source-receipt");
  }
});
