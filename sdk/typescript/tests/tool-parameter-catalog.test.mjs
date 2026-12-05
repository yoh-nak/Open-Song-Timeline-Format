import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { parseDraftToolParameterCatalog } from "../dist/index.js";

const fixture = JSON.parse(readFileSync(new URL("../../fixtures/tool-parameter-catalog.json", import.meta.url)));
const parse = value => parseDraftToolParameterCatalog(Buffer.from(JSON.stringify(value)));

test("reads typed plug-in parameters without inferring access or meanings", () => {
  assert.deepEqual(parse(fixture.catalog), fixture.catalog);
  assert.deepEqual(parse({ ...fixture.catalog, parameters: [] }).parameters, []);
});

for (const entry of fixture.cases) {
  test(`parameter catalog: ${entry.name}`, () => {
    const input = structuredClone(fixture.catalog);
    const parent = entry.path.slice(0, -1).reduce((value, key) => value[key], input);
    if (entry.remove) delete parent[entry.path.at(-1)];
    else parent[entry.path.at(-1)] = entry.set;
    assert.throws(() => parse(input), error =>
      error.diagnostic?.code === (entry.code ?? "SDK.INVALID_STRUCTURE") &&
        (entry.pointer === undefined || error.pointer === entry.pointer));
  });
}

test("preserves the existing JSON parser's limits and duplicate-key checks", () => {
  assert.throws(() => parseDraftToolParameterCatalog(Buffer.alloc(65537)), error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
  assert.throws(() => parseDraftToolParameterCatalog(Buffer.from('{"revision":1,"revision":1}')),
    error => error.diagnostic?.code === "SDK.DUPLICATE_KEY");
});
