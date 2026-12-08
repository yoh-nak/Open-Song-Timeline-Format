import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { parseDraftGlobalMixInventory, parseDraftToolParameterCatalog, selectDraftGlobalMixParameters } from "../dist/index.js";

const fixture = JSON.parse(readFileSync(new URL("../../fixtures/tool-global-inventory.json", import.meta.url)));
const parse = value => parseDraftGlobalMixInventory(Buffer.from(JSON.stringify(value)));

test("validates a complete Global Mix inventory and preserves an empty partial view", () => {
  assert.deepEqual(parse(fixture.inventory), fixture.inventory);
  const empty = { ...fixture.inventory, tracks: [], routingGraph: { connections: [] } };
  assert.deepEqual(parse(empty), empty);
});

for (const { name, path, set, pointer } of fixture.cases) {
  test(`global inventory: ${name}`, () => {
    const value = structuredClone(fixture.inventory);
    const parent = path.slice(0, -1).reduce((row, key) => row[key], value);
    parent[path.at(-1)] = set;
    assert.throws(() => parse(value), error => error.diagnostic?.code === "SDK.INVALID_STRUCTURE" && error.pointer === pointer);
  });
}

test("rejects over-budget and duplicate-key JSON", () => {
  assert.throws(() => parseDraftGlobalMixInventory(Buffer.alloc(131073)),
    error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
  assert.throws(() => parseDraftGlobalMixInventory(Buffer.from('{"revision":1,"revision":1}')),
    error => error.diagnostic?.code === "SDK.DUPLICATE_KEY");
});

test("applies the inventory budget to embedded catalogs without re-encoding them", () => {
  const value = structuredClone(fixture.inventory);
  const catalog = value.tracks[0].plugins[0].catalog;
  catalog.parameters[0].description = "a".repeat(66_000);
  assert.deepEqual(parse(value), value);
  assert.throws(() => parseDraftToolParameterCatalog(Buffer.from(JSON.stringify(catalog))),
    error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
});

test("selects parameter identities using the shared filters without changing the inventory", () => {
  const fields = ["trackId", "instanceId", "format", "pluginId", "catalogRevision", "parameterId"];
  const inventory = parse(fixture.inventory);
  for (const { name, query, targets } of fixture.selectionCases) {
    const expected = targets.map(values => Object.fromEntries(fields.map((field, index) => [field, values[index]])));
    assert.deepEqual(selectDraftGlobalMixParameters(inventory, query),
      { projectId: "mix", projectRevision: 2, targets: expected }, name);
  }
  assert.deepEqual(inventory, fixture.inventory);
  for (const query of fixture.invalidQueries) {
    assert.throws(() => selectDraftGlobalMixParameters(inventory, query), error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
  }
});
