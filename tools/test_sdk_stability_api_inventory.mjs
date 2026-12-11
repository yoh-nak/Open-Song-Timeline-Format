import assert from "node:assert/strict";
import { test } from "node:test";
import { buildStabilityApiInventory, verifyStabilityApiInventory } from "./sdk_stability_api_inventory.mjs";

const scope = { operations: [{ id: "phrase", group: "generation", typescript: ["generatePhrase"], python: ["generate_phrase"] }] };
const previousSha256 = "a".repeat(64);
const candidateSha256 = "b".repeat(64);
const types = digest => {
  const symbols = new Map([["generatePhrase", { digest }]]);
  return { ".": symbols, "./generation": symbols };
};
const python = parameters => ({
  root: { generate_phrase: parameters }, groups: { generation: { generate_phrase: parameters } },
});
const change = { name: "generatePhrase", previousSha256, candidateSha256 };
const parameter = { name: "source", kind: "POSITIONAL_OR_KEYWORD", required: true, stableDefault: null };
const optional = { name: "limit", kind: "KEYWORD_ONLY", required: false, stableDefault: ["int", "1"] };

test("correlates TypeScript changes across entry points and records Python call form changes", () => {
  const inventory = buildStabilityApiInventory(scope, types(previousSha256), types(candidateSha256),
    python([parameter]), python([parameter, optional]));
  const review = { ".": { changed: [change] }, "./generation": { changed: [change] } };
  assert.deepEqual(verifyStabilityApiInventory(inventory, scope, review), {
    operations: 1, typeScriptApis: 1, pythonApis: 1, changedTypeScriptApis: 1, changedPythonApis: 1,
  });
  assert.throws(() => verifyStabilityApiInventory(inventory, scope, { ...review, ".": { changed: [] } }),
    /disagrees with export review/u);
  assert.throws(() => verifyStabilityApiInventory([{ ...inventory[0], python: [] }], scope, review),
    /differs from the proposed scope/u);
});

test("refuses aliases that expose different declarations from the root", () => {
  const inconsistent = { ...types(previousSha256), "./generation": types(candidateSha256)["."] };
  assert.throws(() => buildStabilityApiInventory(scope, inconsistent, types(previousSha256), python([]), python([])),
    /group declaration differs from root/u);
  const pythonMismatch = { ...python([]), root: python([parameter]).root };
  assert.throws(() => buildStabilityApiInventory(scope, types(previousSha256), types(previousSha256), python([]), pythonMismatch),
    /group signature differs from root/u);
});

test("requires an exact review for each changed API in the candidate scope", () => {
  const inventory = buildStabilityApiInventory(scope, types(previousSha256), types(candidateSha256),
    python([parameter]), python([parameter, optional]));
  const declarations = { ".": { changed: [change] }, "./generation": { changed: [change] } };
  const review = (language, entry) => ({
    operation: "phrase", language, ...entry, reason: "The existing call form is still accepted.",
    evidence: "Run the published consumer fixture against the candidate package.",
  });
  const typeScriptReview = review("typescript", inventory[0].typescript[0]);
  const pythonReview = review("python", inventory[0].python[0]);
  const verify = reviewedChanges => verifyStabilityApiInventory(inventory, { ...scope, reviewedChanges }, declarations);

  assert.throws(() => verify([]), /Unreviewed SDK stability API changes:[\s\S]+phrase\/typescript\/generatePhrase/u);
  assert.throws(() => verify([typeScriptReview]), /Unreviewed SDK stability API changes:[\s\S]+phrase\/python\/generate_phrase/u);
  assert.throws(() => verify([{ ...typeScriptReview, releasedSha256: "c".repeat(64) }, pythonReview]), /stale/u);
  assert.throws(() => verify([{ ...typeScriptReview, candidateSha256: "c".repeat(64) }, pythonReview]), /stale/u);
  assert.throws(() => verify([{ ...typeScriptReview, evidence: " " }, pythonReview]), /requires a reason and evidence/u);
  assert.throws(() => verify([typeScriptReview, pythonReview, typeScriptReview]), /duplicate/u);
  assert.deepEqual(verify([typeScriptReview, pythonReview]).reviewedChanges, [typeScriptReview, pythonReview]);
});

test("accepts unchanged API digests and rejects unused reviews", () => {
  const surface = types(previousSha256);
  const calls = python([parameter]);
  const inventory = buildStabilityApiInventory(scope, surface, surface, calls, calls);
  assert.deepEqual(verifyStabilityApiInventory(inventory, { ...scope, reviewedChanges: [] }, {}).reviewedChanges, []);
  const unusedReview = { operation: "phrase", language: "typescript", ...inventory[0].typescript[0],
    reason: "Existing callers still work.", evidence: "The released consumer fixture." };
  assert.throws(() => verifyStabilityApiInventory(inventory, { ...scope, reviewedChanges: [unusedReview] }, {}),
    /Unused, stale or duplicate/u);
});

test("ties explicitly introduced APIs to additions in both audited entry points", () => {
  const introduced = "materializePhrase";
  const declaration = { name: introduced, candidateSha256 };
  const before = types(previousSha256);
  const surface = new Map([...before["."], [introduced, { digest: candidateSha256 }]]);
  const after = { ".": surface, "./generation": surface };
  const operation = { ...scope.operations[0], typescript: ["generatePhrase", introduced], introducedTypeScript: [introduced] };
  const proposal = { operations: [operation], reviewedChanges: [] };
  const calls = python([parameter]);
  const inventory = buildStabilityApiInventory(proposal, before, after, calls, calls);
  const audit = { changed: [], added: [declaration] };
  assert.deepEqual(inventory[0].typescript[1], { ...declaration, releasedSha256: null });
  const summary = verifyStabilityApiInventory(inventory, proposal, { ".": audit, "./generation": audit });
  assert.equal(summary.introducedTypeScriptApis, 1);
  assert.equal(summary.changedTypeScriptApis, 0);
  assert.throws(() => verifyStabilityApiInventory(inventory, proposal, {
    ".": audit, "./generation": { changed: [], added: [{ ...declaration, candidateSha256: previousSha256 }] },
  }), /disagrees with export additions/u);
  assert.throws(() => verifyStabilityApiInventory(inventory, { operations: [{ ...operation, introducedTypeScript: [] }] },
    { ".": audit, "./generation": audit }), /Invalid released API digest/u);
  assert.throws(() => buildStabilityApiInventory(proposal, after, after, calls, calls), /is already released/u);
  assert.throws(() => buildStabilityApiInventory(proposal, before, before, calls, calls), /Missing TypeScript API/u);
  assert.throws(() => buildStabilityApiInventory({ operations: [{ ...operation, introducedTypeScript: ["unlisted"] }] },
    before, after, calls, calls), /must be unique scoped names/u);
});
