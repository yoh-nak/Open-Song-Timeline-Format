import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { test } from "node:test";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const { parseDraftGlobalMixInventory, previewDraftGlobalMixBatch, selectDraftGlobalMixParameters } = installed
  ? await import(pathToFileURL(resolve(installed, "dist/tools-entry.js")))
  : await import("ostf-sdk-development/tools");

const source = JSON.parse(readFileSync(new URL("../../fixtures/tool-global-inventory.json", import.meta.url))).inventory;
const vectors = JSON.parse(readFileSync(new URL("../../fixtures/tool-global-batch-preview.json", import.meta.url)));
source.tracks[0].plugins[0].catalog.parameters[0].access.write = true;
const inventory = parseDraftGlobalMixInventory(Buffer.from(JSON.stringify(source)));

function proposal() {
  const selection = selectDraftGlobalMixParameters(inventory, { semanticId: "gain.level", writableOnly: true });
  const changes = selection.targets.map((target, index) => ({ ...target, ...vectors.values[index] }));
  return {
    revision: 1, operation: "set-global-mix-parameters", target: "global-mix",
    input: { projectId: selection.projectId, projectRevision: selection.projectRevision,
      reason: vectors.reason, evidence: vectors.evidence, changes },
  };
}

for (const vector of vectors.targetCases) {
  test(`Global Mix batch: ${vector.name}`, () => {
    const request = proposal();
    for (const [index, patch] of vector.patches.entries()) Object.assign(request.input.changes[index], patch);
    const targets = request.input.changes.map((change, index) => {
      const { trackId, instanceId, parameterId, before, after, unit } = change;
      const status = vector.targets[index];
      return { index, trackId, instanceId, parameterId, status,
        ...(["checked", "unchanged"].includes(status) ? { before, after, unit } : {}) };
    });
    assert.deepEqual(previewDraftGlobalMixBatch(inventory, request), { status: vector.status, projectRevision: 2, targets });
    assert.deepEqual(inventory, source);
  });
}

for (const vector of vectors.envelopeCases) {
  test(`Global Mix batch: ${vector.name}`, () => {
    const request = Object.assign(proposal(), vector.request);
    Object.assign(request.input, vector.input);
    if (vector.repeatFirst) request.input.changes = Array(vector.repeatFirst).fill(request.input.changes[0]);
    assert.deepEqual(previewDraftGlobalMixBatch(inventory, request), { status: vector.status });
  });
}
