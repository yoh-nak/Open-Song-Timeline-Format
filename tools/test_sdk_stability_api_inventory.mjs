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
