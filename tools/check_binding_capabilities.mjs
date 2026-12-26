// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";

const pick = ({ claims, offers, dependencies }) => ({ claims, offers, dependencies });

export function checkBindingCapabilities(typescript, python) {
  // The piano-roll staging preview is exported only by the Python wheel.
  const shared = pick(typescript);
  const pythonDeclarations = pick(python);
  const expectedPython = structuredClone(shared);
  const stagingId = "core-midi-value-staging";
  const claimIndex = shared.claims.findIndex(row => row.id === "core-source-frame-positions");
  const offerIndex = shared.offers.findIndex(row => row.id === "core-source-frame-positions");
  assert.ok(claimIndex >= 0 && offerIndex >= 0);
  assert.ok(!shared.claims.some(row => row.id === stagingId));
  assert.ok(!shared.offers.some(row => row.id === stagingId));
  expectedPython.claims.splice(claimIndex, 0, {
    id: stagingId, module: "midi", moduleVersion: "1.0.0", actions: ["edit"],
    families: [{ family: "OSTF", versions: ["6.0.0"] }],
    featureIds: ["org.ostf.sdk.core-midi-value-staging.v1"], scope: "bounded",
    limitations: ["Preview: stage CC, Program Change, pitch bend or pressure values for up to 1024 selected existing events in one standalone clip. Host reviews, commits and owns Undo."],
    dependencyIds: [], basis: "self-declared", evidence: [],
  });
  expectedPython.offers.splice(offerIndex, 0, { id: stagingId, claimIds: [stagingId], dependencyIds: [] });
  assert.deepEqual(pythonDeclarations, expectedPython, "Unexpected installed SDK capability difference");
}
