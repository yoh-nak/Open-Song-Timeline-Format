import { createHash } from "node:crypto";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";

const [directory] = process.argv.slice(2);
if (!directory) throw new Error("Usage: node tools/build_native_draft_schemas.mjs NEW_DIRECTORY");
const root = new URL("../", import.meta.url);
const read = path => readFile(new URL(path, root));
const lock = JSON.parse(await read("baseline.lock.json"));
const registry = JSON.parse(await read("registry/native-migration-draft-1.json"));
const pinned = new Map(lock.members.map(member => [member.path, member]));
const output = new Map();
function digest(bytes) { return createHash("sha256").update(bytes).digest("hex"); }

async function baseline(path) {
  const expected = pinned.get(path);
  const bytes = await read(`${lock.extractTo}/${path}`);
  if (!expected || expected.byteLength !== bytes.length || expected.sha256 !== digest(bytes)) {
    throw new Error(`Baseline member identity mismatch: ${path}`);
  }
  return bytes;
}

const filenames = {
  core: "native-core.draft-1.schema.json", manifest: "native-ostfp-manifest.draft-1.schema.json",
  production: registry.companionSchemaFiles.productionSession[0],
  expression: registry.companionSchemaFiles.expression[0],
  dsp: registry.companionSchemaFiles.dsp[0],
  audio: "native-audio-model.draft-1.schema.json",
};
async function derive(filename, source, title, modify) {
  const schema = JSON.parse(await baseline(`schema/${source}`));
  delete schema.$id;
  schema.title = title;
  delete schema.description;
  schema.$comment = `Local draft structure derived from OSTF ${lock.sourceRelease} schema/${source}. Semantic conformance requires separate checks.`;
  modify(schema);
  output.set(filename, Buffer.from(JSON.stringify(schema, null, 2) + "\n"));
}

const { target } = registry;
await derive(filenames.core, "ostf-5.4.0.schema.json", "OSTF Core 6.0 draft 1", schema => {
  schema.properties.version = { const: target.score.version };
});
await derive(filenames.production, "ostf-production-session-0.7.schema.json", "OSTF Production Session draft 1", schema => {
  schema.properties.profileVersion = { const: target.productionSession.version };
  schema.$defs.score.properties.formatVersion = { const: target.score.version };
  schema.properties.audioModel = { $ref: filenames.audio };
  schema.properties.hostExtensions.maxItems = 0;
});
await derive(filenames.audio, "ostf-audio-model-1.0.schema.json", "OSTF Audio Model draft subset", schema => {
  schema.$defs.EditPlan.allOf.push({
    if: { properties: { state: { const: "ready" } }, required: ["state"] },
    then: { properties: { unresolvedObjectIds: false } },
  });
  schema.$defs.Stft.allOf.push({
    if: { required: ["windowAssetId"] }, then: { properties: { window: { const: "asset" } } },
  });
});
for (const [name, source] of [["expression", "ostf-musical-expression-1.0.schema.json"], ["dsp", "ostf-portable-dsp-1.0.schema.json"]]) {
  await derive(filenames[name], source, `OSTF ${target[name].family} draft 1`, schema => {
    schema.properties.profileVersion = { const: target[name].version };
    schema.properties.score.$ref = `${filenames.production}#/$defs/score`;
    schema.properties.extensions = false;
    if (name === "expression") {
      schema.properties.reports.items = { allOf: [schema.properties.reports.items, { properties: {
        basis: { const: "authored-fixture" }, evidenceResourceIds: { maxItems: 0 },
      } }] };
    } else {
      schema.properties.graphs.items = { allOf: [schema.properties.graphs.items, { not: { required: ["extensions"] } }] };
      schema.properties.renderAlternatives.items = { allOf: [schema.properties.renderAlternatives.items, { properties: {
        relationship: { const: "unassessed" }, basis: { const: "authored-fixture" },
      } }] };
    }
  });
}
await derive(filenames.manifest, "ostf-package-manifest-1.4.schema.json", "OSTFP Manifest draft 1", schema => {
  schema.properties.packageVersion = { const: target.manifest.packageVersion };
  const common = name => ({ $ref: `native-evidence.draft-1.schema.json#/$defs/${name}` });
  schema.$defs.id = common("id");
  schema.$defs.sha256 = common("sha256");
  schema.$defs.asset.properties.sizeBytes = common("byteLength");
  schema.$defs.path.pattern = String.raw`^(?!.*(?:^|/)\.\.?(?:/|$))[^/\\:%\x00-\x1F\x7F-\x9F]+(?:/[^/\\:%\x00-\x1F\x7F-\x9F]+)*$(?![\s\S])`;
  schema.$defs.score.properties.version = { const: target.score.version };
  // Evidence companions bind their projected Manifest and do not own a resource registry.
  const bindingOwners = new Map([
    ["coreResource", null], ["productionAsset", "productionSession"],
    ["expressionResource", "expression"], ["dspResource", "dsp"],
  ]);
  schema.$defs.binding.properties.resourceKind = { enum: [...bindingOwners.keys()] };
  const has = (field, value) => ({ properties: { [field]: { const: value } }, required: [field] });
  const activeRoles = [...target.initialActiveCompanionRoles, ...target.authorableActiveCompanions.map(value => value.role)];
  schema.allOf = activeRoles.map(role => ({
    properties: { documents: { contains: has("role", role), minContains: 0, maxContains: 1 } },
  }));
  for (const [kind, role] of bindingOwners) {
    if (role === null) continue;
    schema.allOf.push({
      if: { properties: { bindings: { contains: has("resourceKind", kind) } } },
      then: { properties: { documents: { contains: has("role", role) } } },
    });
  }
  const roles = [...target.initialActiveCompanionRoles.map(role => ({ role, ...target[role] })),
    ...target.authorableActiveCompanions, ...target.preservedOptionalSupplements.map(value => ({ role: "supplement", ...value }))];
  schema.$defs.document.allOf = [{ oneOf: roles.map(({ role, family, version }) => ({ properties: {
    role: { const: role }, family: { const: family }, version: { const: version },
    ...(role === "supplement" ? { required: { const: false } } : {}),
  } })) }];
  schema.properties.history = { $ref: "native-migration-history.draft-1.schema.json#/properties/history" };
  schema.properties.migration = { $ref: "native-migration-history.draft-1.schema.json#/properties/migration" };
  schema.dependentRequired = { migration: ["history"] };
});

const authoredFiles = ["native-migration-history.draft-1.schema.json", "native-evidence.draft-1.schema.json",
  "native-generation-request.draft-1.schema.json", "native-generation-outcome.draft-1.schema.json",
  ...registry.target.authorableActiveCompanions.flatMap(({ role }) => registry.companionSchemaFiles[role])];
for (const filename of new Set(authoredFiles)) output.set(filename, await read(`spec/6.0/${filename}`));

function* references(value) {
  if (!value || typeof value !== "object") return;
  if (typeof value.$ref === "string") yield value.$ref;
  for (const child of Object.values(value)) yield* references(child);
}

for (const [name, bytes] of output) {
  for (const reference of new Set(references(JSON.parse(bytes)))) {
    const [dependency, pointer = ""] = reference.split("#", 2);
    const file = dependency || name;
    if (!output.has(file)) {
      if (!/^ostf-[a-z0-9.-]+\.schema\.json$/u.test(file)) throw new Error(`Unsupported schema reference: ${reference}`);
      output.set(file, await baseline(`schema/${file}`));
    }
    if (pointer) {
      if (!pointer.startsWith("/")) throw new Error(`Unsupported schema fragment: ${reference}`);
      let target = JSON.parse(output.get(file));
      for (const part of pointer.slice(1).split("/")) {
        const key = decodeURIComponent(part).replace(/~1/g, "/").replace(/~0/g, "~");
        if (target === null || typeof target !== "object" || !Object.hasOwn(target, key)) throw new Error(`Missing schema fragment: ${name} ${reference}`);
        target = target[key];
      }
    }
  }
}
output.set("LICENSE.baseline", await baseline("LICENSE"));
await mkdir(directory);
for (const [name, bytes] of output) await writeFile(join(directory, name), bytes, { flag: "wx" });
console.log(`Wrote ${output.size - 1} schemas and the baseline license.`);
