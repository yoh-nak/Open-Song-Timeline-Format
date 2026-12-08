import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { parseDraftGlobalMixInventory } from "../dist/index.js";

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
