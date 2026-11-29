import { createHash } from "node:crypto";
import { buildSchemaReference, referenceEntryPoint } from "./edition_schema_reference.mjs";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { assertPublicCandidateCatalogMembership, candidateNormativeSourcePaths, identifySchemaReferences, opaqueDocumentRules, parseBundleReference, proposedSchemaId, requireBundlePointer, specificationSourcePath,
  schemaReferences } from "./schema_bundle_references.mjs";

const [directory, mode, extra] = process.argv.slice(2);
if (!directory || extra !== undefined || (mode !== undefined && !["--candidate-rebind", "--candidate-public-layout"].includes(mode))) {
  throw new Error("Usage: node tools/build_native_draft_schemas.mjs NEW_DIRECTORY [--candidate-rebind | --candidate-public-layout]");
}
const candidate = mode !== undefined;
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
if (candidate) {
  for (const name of ["core", "manifest", "production", "expression", "dsp"]) {
    filenames[name] = filenames[name].replace(".draft-1.", ".candidate.");
  }
}
async function derive(filename, source, title, modify) {
  const schema = JSON.parse(await baseline(`schema/${source}`));
  delete schema.$id;
  schema.title = candidate ? title.replace(/draft 1/u, "candidate rebind subset") : title;
  delete schema.description;
  schema.$comment = `Local draft structure derived from OSTF ${lock.sourceRelease} schema/${source}. Semantic conformance requires separate checks.`;
  modify(schema);
  output.set(filename, Buffer.from(JSON.stringify(schema, null, 2) + "\n"));
}

const target = structuredClone(registry.target);
if (candidate) {
  const { score, manifest } = registry.releaseCandidateWireVersions;
  target.score = score;
  target.manifest.packageVersion = manifest.packageVersion;
  target.authorableActiveCompanions = target.authorableActiveCompanions.map(({ role }) => {
    const { candidateFamily, candidateVersion } = registry.companionVersionTransitions[role];
    return { role, family: candidateFamily, version: candidateVersion };
  });
  const session = registry.companionVersionTransitions.distributedSession;
  const snapshot = JSON.parse(await read("spec/6.0/native-session-snapshot.draft-1.schema.json"));
  snapshot.title = "OSTF prepared Distributed Session candidate snapshot";
  snapshot.properties.profile.const = session.candidateFamily;
  snapshot.properties.profileVersion.const = session.candidateVersion;
  output.set("native-session-snapshot.candidate.schema.json", Buffer.from(JSON.stringify(snapshot, null, 2) + "\n"));
  const evidence = JSON.parse(await read("spec/6.0/native-package-evidence.draft-1.schema.json"));
  const { candidateFamily, candidateVersion } = registry.companionVersionTransitions.generation;
  evidence.title = "OSTF candidate embedded package evidence";
  evidence.properties.profile.const = candidateFamily;
  evidence.properties.profileVersion.const = candidateVersion;
  evidence.properties.subject.$ref = filenames.manifest;
  evidence.properties.subject.properties.documents.not.contains.properties.family.const = candidateFamily;
  output.set("native-package-evidence.candidate.schema.json", Buffer.from(JSON.stringify(evidence, null, 2) + "\n"));
  for (const role of target.initialActiveCompanionRoles) {
    target[role].version = registry.companionVersionTransitions[role].candidateVersion;
    if (!target[role].version) throw new Error(`Missing candidate version: ${role}`);
  }
}
await derive(filenames.core, "ostf-5.4.0.schema.json", "OSTF Core 6.0 draft 1", schema => {
  schema.properties.version = { const: target.score.version };
});
if (candidate) {
  for (const profile of registry.fullCompanionProfiles) {
    const filename = "native-" + profile.filename.replace(".schema.json", ".candidate.schema.json");
    await derive(filename, profile.baseline, profile.family + " " + profile.version, schema => {
      if (profile.role === "distributedSession") {
        for (const name of ["snapshot", "event"]) schema.$defs[name].properties.profile.const = profile.family;
        return;
      }
      schema.properties.profileVersion.const = profile.version;
      schema.properties.score.$ref = filenames.production + "#/$defs/score";
      if (profile.role === "generation") schema.$defs.Context.description =
        "Immutable history-free OSTFP musical snapshot. Writable bases, outputs and the active context use Score 6.0.0. Earlier supported contexts are conditioning or history only. Bind the active Score, Production, Expression, DSP and their exact required resources.";
    });
  }
}
await derive(filenames.production, "ostf-production-session-0.7.schema.json", "OSTF Production Session draft 1", schema => {
  schema.properties.profileVersion = { const: target.productionSession.version };
  schema.$defs.score.properties.formatVersion = { const: target.score.version };
  schema.properties.audioModel = { $ref: filenames.audio };
  if (!candidate) schema.properties.hostExtensions.maxItems = 0;
});
await derive(filenames.audio, "ostf-audio-model-1.0.schema.json",
  candidate ? "OSTF Audio Model candidate subset" : "OSTF Audio Model draft subset", schema => {
  schema.properties.profileVersion.description =
    "Audio Model Profile version. In this bundle, the model is embedded in Production Session " + target.productionSession.version + ".";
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
    if (candidate) return;
    const emptyExtensions = { type: "object", maxProperties: 0 };
    schema.properties.extensions = emptyExtensions;
    if (name === "expression") {
      schema.properties.reports.items = { allOf: [schema.properties.reports.items, { properties: {
        basis: { const: "authored-fixture" }, evidenceResourceIds: { maxItems: 0 },
      } }] };
    } else {
      schema.properties.graphs.items = { allOf: [schema.properties.graphs.items, { properties: { extensions: emptyExtensions } }] };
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
  const full = candidate ? registry.fullCompanionProfiles : [];
  const resourceOwners = full.filter(profile => profile.resourceKind);
  schema.$defs.binding.properties.resourceKind = { enum: [...bindingOwners.keys(), ...resourceOwners.map(profile => profile.resourceKind)] };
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
    ...target.authorableActiveCompanions, ...target.preservedOptionalSupplements.map(value => ({ role: "supplement", ...value })), ...full];
  for (const { role, family, version, resourceKind } of resourceOwners) {
    schema.allOf.push({
      if: { properties: { bindings: { contains: has("resourceKind", resourceKind) } } },
      then: { properties: { documents: { contains: { properties: {
        role: { const: role }, family: { const: family }, version: { const: version },
      }, required: ["role", "family", "version"] } } } },
    });
  }
  schema.$defs.document.allOf = [{ oneOf: roles.map(({ role, family, version }) => ({ properties: {
    role: { const: role }, family: { const: family }, version: { const: version },
    ...(role === "supplement" ? { required: { const: false } } : {}),
  } })) }];
  if (candidate) schema.$defs.document.allOf[0].oneOf.push(...opaqueDocumentRules(registry.opaqueDocumentRoles));
  schema.properties.history = { $ref: "native-migration-history.draft-1.schema.json#/properties/history" };
  schema.properties.migration = { $ref: "native-migration-history.draft-1.schema.json#/properties/migration" };
  schema.dependentRequired = { migration: ["history"] };
});

const authoredFiles = ["native-migration-history.draft-1.schema.json", "native-evidence.draft-1.schema.json"];
if (!candidate) {
  authoredFiles.push("native-generation-request.draft-1.schema.json", "native-generation-outcome.draft-1.schema.json",
    ...target.authorableActiveCompanions.flatMap(({ role }) => registry.companionSchemaFiles[role]));
}
for (const filename of new Set(authoredFiles)) {
  const bytes = await read(`spec/6.0/${filename}`);
  if (!candidate) {
    output.set(filename, bytes);
    continue;
  }
  if (filename === "native-evidence.draft-1.schema.json") {
    const draft = JSON.parse(bytes);
    const definitions = {
      $schema: draft.$schema,
      title: "OSTF candidate identifier and byte identity definitions",
      not: {},
      $defs: draft.$defs,
    };
    output.set(filename, Buffer.from(JSON.stringify(definitions, null, 2) + "\n"));
    continue;
  }
  const schema = JSON.parse(bytes, (key, value) =>
    key === "$ref" && typeof value === "string" && value.startsWith("native-ostfp-manifest.draft-1.schema.json#")
      ? value.replace("native-ostfp-manifest.draft-1.schema.json", filenames.manifest)
      : value);
  output.set(filename, Buffer.from(JSON.stringify(schema, null, 2) + "\n"));
}

for (const [name, bytes] of output) {
  for (const reference of new Set(schemaReferences(JSON.parse(bytes)))) {
    const { target, pointer } = parseBundleReference(name, reference);
    if (!output.has(target)) {
      if (!target.startsWith("ostf-")) throw new Error(`Missing draft schema: ${target}`);
      output.set(target, await baseline(`schema/${target}`));
    }
    requireBundlePointer(JSON.parse(output.get(target)), pointer, name, reference);
  }
}
output.set("LICENSE.baseline", await baseline("LICENSE"));
if (mode === "--candidate-public-layout") {
  const proposal = registry.publicSchemaNamespaceProposal;
  const version = registry.releaseCandidateWireVersions.score.version;
  if (!/^\d+\.\d+\.\d+$/u.test(version) || !new URL(proposal.base).pathname.endsWith(`/schema/${version}/`)) {
    throw new Error("Proposed namespace does not match the candidate Score version.");
  }
  const schemas = new Map([...output].filter(([name]) => name.endsWith(".schema.json"))
    .map(([name, bytes]) => [name, JSON.parse(bytes)]));
  const ids = new Map([...schemas].map(([name, schema]) => {
    if (name.startsWith("ostf-")) {
      if (typeof schema.$id !== "string") throw new Error(`Missing inherited ID: ${name}`);
      return [name, schema.$id];
    }
    if (schema.$id !== undefined) throw new Error(`Unexpected ID in candidate source: ${name}`);
    return [name, proposedSchemaId(name, proposal)];
  }));
  if (new Set(ids.values()).size !== ids.size) throw new Error("Duplicate public schema ID.");
  const files = [];
  const staged = new Map();
  for (const [name, original] of output) {
    const schema = schemas.get(name);
    const inherited = !schema || schema.$id !== undefined;
    const id = ids.get(name);
    const path = inherited ? `baseline/${name}` : `schema/${version}/${new URL(id).pathname.split("/").at(-1)}`;
    let bytes = original;
    if (!inherited) {
      schema.$id = id;
      identifySchemaReferences(schema, name, ids);
      bytes = Buffer.from(JSON.stringify(schema, null, 2) + "\n");
    }
    if (staged.has(path)) throw new Error(`Duplicate staged path: ${path}`);
    staged.set(path, bytes);
    files.push({ path, id, inherited, byteLength: bytes.length, sha256: digest(bytes) });
  }
  assertPublicCandidateCatalogMembership(staged.keys(), proposal, version);
  const baselineArchive = await read(lock.archive);
  if (baselineArchive.length !== lock.byteLength || digest(baselineArchive) !== lock.sha256) {
    throw new Error("Fixed baseline archive identity mismatch.");
  }
  await mkdir(directory);
  await mkdir(join(directory, "schema", version), { recursive: true });
  await mkdir(join(directory, "baseline"));
  for (const [path, bytes] of staged) await writeFile(join(directory, path), bytes, { flag: "wx" });
  const normativeSources = [];
  const publicSchemas = new Map([...schemas.values()].map(schema => [schema.$id, schema]));
  const referenceFiles = [];
  await mkdir(join(directory, "reference"));
  for (const [path, bytes] of buildSchemaReference(files, id => publicSchemas.get(id))) {
    await writeFile(join(directory, path), bytes, { flag: "wx" });
    referenceFiles.push({ path, byteLength: bytes.length, sha256: digest(bytes) });
  }
  for (const path of candidateNormativeSourcePaths) {
    const bytes = Buffer.from((await read(path)).toString("utf8").replace(/\r\n?/gu, "\n"));
    const targetPath = join(directory, "normative", path);
    await mkdir(dirname(targetPath), { recursive: true });
    await writeFile(targetPath, bytes, { flag: "wx" });
    normativeSources.push({ path, byteLength: bytes.length, sha256: digest(bytes) });
  }
  const archivePath = "normative/" + lock.archive;
  await mkdir(dirname(join(directory, archivePath)), { recursive: true });
  await writeFile(join(directory, archivePath), baselineArchive, { flag: "wx" });
  await writeFile(join(directory, "public-schema-catalog.json"), JSON.stringify({
    kind: "OSTF Candidate Public Schema Layout", catalogVersion: 7, namespace: proposal.base,
    specificationEntryPoint: "normative/" + specificationSourcePath,
    referenceEntryPoint, referenceFiles,
    wireVersions: registry.releaseCandidateWireVersions,
    baselineArchive: archivePath,
    inheritedBaseline: { version: lock.sourceRelease, byteLength: lock.byteLength, sha256: lock.sha256 },
    files, normativeLineEndings: "LF", normativeSources,
  }, null, 2) + "\n", { flag: "wx" });
  console.log(`Staged ${files.length} schema and license files, ${normativeSources.length} source files, and the pinned ${lock.sourceRelease} archive.`);
} else {
  await mkdir(directory);
  for (const [name, bytes] of output) await writeFile(join(directory, name), bytes, { flag: "wx" });
  console.log(`Wrote ${output.size - 1} schemas and the baseline license.`);
}
