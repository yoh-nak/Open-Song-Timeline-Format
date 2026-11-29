import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { schemaReferences } from "./schema_bundle_references.mjs";

// Resolve each original schema ID exclusively through the pinned baseline checkout.
export async function checkFixedExchangeSchemas(Ajv2020, plan, lock, readMember) {
  const baseline = new URL("../" + lock.extractTo + "/", import.meta.url);
  const families = new Map(plan.families.map(row => [row.key, row]));
  const byId = new Map(plan.families.map(({ baselineSchema }) => [baselineSchema.id, baselineSchema]));
  const pins = new Map(lock.members.map(row => [row.path, row]));
  const schemas = new Map();
  const validator = new Ajv2020({ strict: false, validateFormats: false });
  async function pinned(path) {
    const identity = pins.get(path);
    assert.ok(identity, "Missing fixed member: " + path);
    const bytes = readMember ? await readMember(path) : await readFile(new URL(path, baseline));
    assert.equal(bytes.length, identity.byteLength, path);
    assert.equal(createHash("sha256").update(bytes).digest("hex"), identity.sha256, path);
    return bytes;
  }
  async function register(id) {
    if (schemas.has(id)) return;
    const entry = byId.get(id);
    assert.ok(entry, "Missing fixed schema ID: " + id);
    const schema = JSON.parse(await pinned(entry.archiveMember));
    assert.equal(schema.$id, id);
    schemas.set(id, schema);
    validator.addSchema(schema);
    for (const ref of new Set(schemaReferences(schema))) {
      const target = new URL(ref, id);
      target.hash = "";
      await register(target.href);
    }
  }
  const checks = new Map();
  for (const { family, field, name, versionField, fragment } of plan.fixedExchangeEntryPoints) {
    const { baselineSchema, baselineVersion } = families.get(family);
    await register(baselineSchema.id);
    const check = validator.getSchema(baselineSchema.id + fragment);
    assert.ok(check, "Missing document entry point: " + name);
    assert.equal(check.schema.properties[field].const, name);
    assert.equal(check.schema.properties[versionField].const, baselineVersion);
    assert.ok(check.schema.required.includes(field) && check.schema.required.includes(versionField));
    assert.ok(!checks.has(name), "Duplicate fixed document: " + name);
    checks.set(name, { check, versionField });
  }
  const exercised = new Set();
  let records = 0;
  function witness(name, value) {
    const { check, versionField } = checks.get(name);
    assert.ok(check(value), name + ": " + JSON.stringify(check.errors));
    assert.equal(check({ ...value, [versionField]: "6.0.0" }), false, name + " version");
    exercised.add(name);
    records++;
  }
  const example = async name => JSON.parse(await pinned("examples/" + name + ".json"));
  witness("OSTF-Lite", await example("01-song.ostfl"));
  witness("OSTF-Lite-Conversion-Report", await example("06-lite-loss-report"));
  witness("OSTF-Implementation-Profile", await example("07-implementation-profile"));
  witness("OSTF-Generation-Exchange", await example("11-generation-submit"));
  const efficient = await example("08-efficient-exchange");
  for (const [name, catalog] of [["OSTF-Efficient-Exchange", efficient],
    ["OSTF-Generation-Exchange", await example("13-generation-exchange")]]) {
    for (const scenario of catalog.scenarios) {
      for (const message of scenario.messages) witness(name, message);
    }
  }
  for (const id of ["base-inventory", "result-inventory"]) {
    const entry = efficient.artifacts.find(artifact => artifact.id === id);
    const bytes = Buffer.from(entry.dataBase64, "base64");
    assert.equal(bytes.length, entry.byteLength);
    assert.equal(createHash("sha256").update(bytes).digest("hex"), entry.sha256);
    witness("OSTF-Transfer-Inventory", JSON.parse(bytes));
  }
  const pluginContext = { protocol: "OSTF-Plugin-Context", protocolVersion: "1.4.0", messageId: "diagnostic.1",
    operation: "diagnostic", score: { format: "OSTF", version: "5.4.0",
      sha256: pins.get("examples/02-expanded-song.ostf").sha256 },
    scope: { startTick: 0, durationTicks: 960 }, payload: { status: "unsupported" } };
  witness("OSTF-Plugin-Context", pluginContext);
  assert.equal(checks.get(pluginContext.protocol).check({ ...pluginContext,
    score: { ...pluginContext.score, version: "6.0.0" } }), false, "Plugin Context 1.4 Score pin");
  assert.deepEqual(exercised, new Set(checks.keys()));
  console.log(`Checked ${checks.size} fixed document entry points and ${records} records using ${schemas.size} pinned schemas offline.`);
  return checks;
}
