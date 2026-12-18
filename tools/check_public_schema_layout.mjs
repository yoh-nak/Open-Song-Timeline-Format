import assert from "node:assert/strict";
import { buildSchemaReference, referenceEntryPoint, referencePathForSchema } from "./edition_schema_reference.mjs";
import { createHash } from "node:crypto";
import { readFile, readdir } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { assertPublicCandidateCatalogMembership, normativeSourcePathsForCatalog, opaqueDocumentRules, proposedSchemaId, requireBundlePointer, schemaReferences, specificationSourcePath } from "./schema_bundle_references.mjs";

async function verifyFileMembership(directory, paths) {
  const folders = new Map([["", new Map()]]);
  for (const path of paths) {
    const parts = path.split("/");
    let folder = "";
    for (const [index, name] of parts.entries()) {
      const isDirectory = index !== parts.length - 1;
      folders.get(folder).set(name, isDirectory ? "directory" : "file");
      if (isDirectory) {
        folder = folder ? folder + "/" + name : name;
        if (!folders.has(folder)) folders.set(folder, new Map());
      }
    }
  }
  for (const [folder, expected] of folders) {
    const entries = await readdir(join(directory, folder), { withFileTypes: true });
    const actual = entries.map(entry => [
      entry.name, entry.isDirectory() ? "directory" : entry.isFile() ? "file" : "other",
    ]);
    assert.deepEqual(new Map(actual), expected, `Public layout membership: ${folder || "."}`);
  }
}

export async function verifyPublicSchemaLayout(directory, catalogBytes, { matchCheckout = false } = {}) {
  const catalog = JSON.parse(catalogBytes ?? await readFile(join(directory, "public-schema-catalog.json")));
  assert.equal(catalog.kind, "OSTF Candidate Public Schema Layout");
  if (matchCheckout) assert.ok([2, 3, 4, 5, 6, 7, 8].includes(catalog.catalogVersion), "Checkout comparison requires normative sources");
  const registry = JSON.parse(await readFile(new URL("../registry/native-migration-draft-1.json", import.meta.url)));
  const { publicSchemaNamespaceProposal: current, releaseCandidateWireVersions: wire,
    companionVersionTransitions: transitions, target } = registry;
  const fullProfiles = catalog.catalogVersion >= 7 ? registry.fullCompanionProfiles : [];
  const editionSevenFiles = new Set(registry.fullCompanionProfiles.map(row => row.filename));
  const proposal = catalog.catalogVersion >= 7 ? current : { ...current,
    candidateFiles: current.candidateFiles.filter(name => !editionSevenFiles.has(name)) };
  assert.equal(catalog.namespace, proposal.base, "Candidate namespace from migration registry");
  const namespace = new URL(catalog.namespace);
  const version = namespace.pathname.match(/\/schema\/(\d+\.\d+\.\d+)\/$/u)?.[1];
  assert.ok(namespace.protocol === "https:" && version && !namespace.search && !namespace.hash && !namespace.username && !namespace.password);
  assert.equal(version, wire.score.version, "Candidate namespace version");
  const schemaDirectory = `schema/${version}`;
  assertPublicCandidateCatalogMembership(catalog.files.map(entry => entry.path), proposal, version);
  const lock = JSON.parse(await readFile(new URL("../baseline.lock.json", import.meta.url)));
  if (catalog.catalogVersion === undefined) {
    assert.equal(catalog.wireVersions, undefined, "Unversioned public catalog wire metadata");
    assert.equal(catalog.inheritedBaseline, undefined, "Unversioned public catalog baseline metadata");
  } else {
    assert.ok([1, 2, 3, 4, 5, 6, 7, 8].includes(catalog.catalogVersion), "Public catalog version");
    assert.deepEqual(catalog.wireVersions, wire, "Public catalog wire versions");
    assert.deepEqual(catalog.inheritedBaseline,
      { version: lock.sourceRelease, byteLength: lock.byteLength, sha256: lock.sha256 }, "Public catalog baseline identity");
  }
  const archivePath = "normative/" + lock.archive;
  assert.equal(catalog.specificationEntryPoint, catalog.catalogVersion >= 4 ? "normative/" + specificationSourcePath : undefined,
    "Specification entry point for this catalog version");
  const referencePaths = catalog.catalogVersion >= 5
    ? [referenceEntryPoint, ...catalog.files.filter(entry => entry.id).map(entry => referencePathForSchema(entry.path))].sort()
    : undefined;
  assert.equal(catalog.referenceEntryPoint, referencePaths ? referenceEntryPoint : undefined, "Reference entry point");
  assert.deepEqual(catalog.referenceFiles?.map(entry => entry.path).sort(), referencePaths, "Schema reference membership");
  if (catalog.catalogVersion >= 3) {
    assert.equal(catalog.baselineArchive, archivePath, "Fixed archive location");
  } else {
    assert.equal(catalog.baselineArchive, undefined, "Unexpected fixed archive location in historical catalog");
  }
  if (catalog.catalogVersion >= 2) {
    const sourcePaths = normativeSourcePathsForCatalog(catalog.catalogVersion);
    let packagedNamespaceStatus;
    let packagedCombinationDefined;
    if (catalog.normativeLineEndings !== undefined) {
      assert.equal(catalog.normativeLineEndings, "LF", "Normative source line-ending convention");
    }
    assert.deepEqual(catalog.normativeSources?.map(entry => entry.path).sort(), sourcePaths,
      "Candidate normative source membership");
    await verifyFileMembership(directory, [
      "public-schema-catalog.json",
      ...catalog.files.map(entry => entry.path),
      ...(referencePaths ?? []),
      ...sourcePaths.map(path => `normative/${path}`),
      ...(catalog.catalogVersion >= 3 ? [archivePath] : []),
    ]);
    if (catalog.catalogVersion >= 3) {
      const archive = await readFile(join(directory, archivePath));
      assert.equal(archive.length, lock.byteLength, "Fixed archive byte length");
      assert.equal(createHash("sha256").update(archive).digest("hex"), lock.sha256, "Fixed archive SHA-256");
    }
    for (const { path, byteLength, sha256 } of catalog.normativeSources) {
      const bytes = await readFile(join(directory, "normative", path));
      assert.equal(bytes.length, byteLength, `Normative source byte length: ${path}`);
      assert.equal(createHash("sha256").update(bytes).digest("hex"), sha256, `Normative source SHA-256: ${path}`);
      if (catalog.normativeLineEndings === "LF") assert.ok(!bytes.includes(0x0d), `Normative source line endings: ${path}`);
      if (matchCheckout) {
        const source = await readFile(new URL(`../${path}`, import.meta.url), "utf8");
        const normalized = source.replace(/\r\n?/gu, "\n");
        assert.deepEqual(bytes, Buffer.from(normalized), `Normative source differs from checkout: ${path}`);
      }
      if (path === "registry/native-migration-draft-1.json") {
        const packagedRegistry = JSON.parse(bytes);
        assert.deepEqual(packagedRegistry.fullCompanionProfiles, catalog.catalogVersion >= 7 ? fullProfiles : undefined,
          "Packaged registry active profile alternatives");
        assert.deepEqual(packagedRegistry.opaqueDocumentRoles, catalog.catalogVersion >= 6 ? registry.opaqueDocumentRoles : undefined,
          "Packaged registry opaque document roles and reserved families");
        assert.deepEqual(packagedRegistry.releaseCandidateWireVersions, wire, "Packaged registry wire versions");
        packagedNamespaceStatus = packagedRegistry.publicSchemaNamespaceProposal?.status;
        const historical = packagedNamespaceStatus === "proposed";
        const expectedNamespace = historical ? { ...proposal, status: "proposed" } : proposal;
        const expectedTransitions = historical ? Object.fromEntries(Object.entries(transitions)
          .map(([role, transition]) => [role, { ...transition, releaseVersion: null }])) : transitions;
        assert.deepEqual(packagedRegistry.publicSchemaNamespaceProposal, expectedNamespace,
          "Packaged registry namespace and schema membership");
        assert.deepEqual(packagedRegistry.companionVersionTransitions, expectedTransitions,
          "Packaged registry companion transitions");
      }
      if (path === "baseline.lock.json") assert.deepEqual(JSON.parse(bytes), lock, "Packaged baseline lock");
      if (path === "registry/conformance-inventory.json") {
        const packaged = JSON.parse(bytes);
        assert.equal(packaged.baselineVersion, lock.sourceRelease, "Family inventory baseline");
        const expected = JSON.parse(await readFile(new URL("../registry/conformance-inventory.json", import.meta.url)));
        const normativeMembers = inventory => Object.fromEntries(Object.entries(inventory.families)
          .map(([key, row]) => [key, row.normativeMembers]));
        assert.deepEqual(normativeMembers(packaged), normativeMembers(expected), "Packaged inherited normative chapters");
        const pinned = new Set(lock.members.map(member => member.path));
        for (const row of Object.values(packaged.families)) {
          assert.ok(row.normativeMembers.length && row.normativeMembers.every(member => pinned.has(member)),
            "Every inherited family has a chapter in the fixed archive");
        }
      }
      if (path === "registry/specification-plan.json") {
        const plan = JSON.parse(bytes);
        packagedCombinationDefined = plan.native6FamilyCombinationDefined;
        assert.equal(plan.decisions.find(decision => decision.id === "D6-101")?.status,
          packagedCombinationDefined ? "adopted-for-6.0" : "proposed", "Packaged identifier decision");
        const expected = JSON.parse(await readFile(new URL("../registry/specification-plan.json", import.meta.url)));
        if (catalog.catalogVersion >= 8) assert.deepEqual(plan.multiMeasureRest, expected.multiMeasureRest, "D6-113 binding");
        assert.deepEqual(plan.fixedExchangeEntryPoints, expected.fixedExchangeEntryPoints, "Packaged fixed exchange entry points");
        assert.deepEqual(plan.baseline, expected.baseline, "Packaged specification baseline");
        const schemas = rows => rows.map(({ key, baselineVersion, baselineSchema }) => ({ key, baselineVersion, baselineSchema }));
        assert.deepEqual(schemas(plan.families), schemas(expected.families), "Packaged fixed family schemas");
      }
    }
    if (catalog.catalogVersion >= 3) {
      assert.equal(packagedCombinationDefined, packagedNamespaceStatus === "adopted-for-6.0", "Packaged identifier adoption");
    }
  } else {
    assert.equal(catalog.normativeSources, undefined, "Unexpected normative sources in historical catalog");
    assert.equal(catalog.normativeLineEndings, undefined, "Unexpected normative line-ending convention in historical catalog");
  }
  const pinnedMembers = new Map(lock.members.map(member => [member.path, member]));
  const schemas = new Map();
  const inheritedSchemaIds = new Map();
  const paths = new Set();
  for (const entry of catalog.files) {
    const folder = entry.inherited ? "baseline" : schemaDirectory;
    assert.ok(entry.path.startsWith(folder + "/"), `Unexpected schema folder: ${entry.path}`);
    const name = entry.path.slice(folder.length + 1);
    assert.match(name, /^(?:LICENSE\.baseline|[a-z0-9.-]+\.schema\.json)$/u);
    assert.ok(!paths.has(entry.path), `Duplicate catalog path: ${entry.path}`);
    paths.add(entry.path);
    const bytes = await readFile(join(directory, entry.path));
    assert.equal(bytes.length, entry.byteLength, `Byte length: ${entry.path}`);
    const digest = createHash("sha256").update(bytes).digest("hex");
    assert.equal(digest, entry.sha256, `SHA-256: ${entry.path}`);
    if (entry.inherited) {
      const pinnedPath = name === "LICENSE.baseline" ? "LICENSE" : `schema/${name}`;
      const pinned = pinnedMembers.get(pinnedPath);
      assert.ok(pinned, `Unpinned inherited file: ${entry.path}`);
      assert.equal(bytes.length, pinned.byteLength, `Inherited byte length: ${entry.path}`);
      assert.equal(digest, pinned.sha256, `Inherited SHA-256: ${entry.path}`);
    }
    if (name === "LICENSE.baseline") {
      assert.equal(entry.inherited, true);
      assert.equal(entry.id, undefined);
      continue;
    }
    const schema = JSON.parse(bytes);
    assert.equal(typeof schema.$id, "string");
    assert.equal(schema.$id, entry.id, "Catalog schema ID for " + entry.path);
    if (!entry.inherited) assert.equal(entry.id, new URL(name, namespace).href, `Public path for ${entry.path}`);
    assert.ok(!schemas.has(entry.id), `Duplicate schema ID: ${entry.id}`);
    schemas.set(entry.id, { schema, inherited: entry.inherited });
    if (entry.inherited) inheritedSchemaIds.set(name, entry.id);
  }
  assert.ok(paths.has("baseline/LICENSE.baseline"));
  const candidateSchema = name => schemas.get(proposedSchemaId(name, proposal))?.schema;
  const core = candidateSchema("native-core.candidate.schema.json");
  const manifest = candidateSchema("native-ostfp-manifest.candidate.schema.json");
  assert.equal(core?.properties?.format?.const, wire.score.format, "Candidate Core format");
  assert.equal(core?.properties?.version?.const, wire.score.version, "Candidate Core version");
  for (const [property, filename] of [
    ["musicalModel", "ostf-musical-model-1.0.schema.json"],
    ["notation", "ostf-notation-1.0.schema.json"],
    ["interchange", "ostf-interchange-1.0.schema.json"],
    ["specialTracks", "ostf-special-tracks-1.0.schema.json"],
  ]) {
    assert.equal(core.properties[property]?.$ref, inheritedSchemaIds.get(filename), `Candidate Core ${property} reference`);
  }
  assert.equal(manifest?.properties?.packageFormat?.const, wire.manifest.packageFormat, "Candidate Manifest format");
  assert.equal(manifest?.properties?.packageVersion?.const, wire.manifest.packageVersion, "Candidate Manifest version");
  assert.equal(manifest?.$defs?.score?.properties?.version?.const, wire.score.version, "Candidate Manifest Score version");
  assert.equal(wire.manifest.scoreVersion, wire.score.version, "Candidate registry Score version");
  const authoredPayloads = {
    distributedSession: "native-session-snapshot.candidate.schema.json",
    generation: "native-package-evidence.candidate.schema.json",
    reproducibility: "native-package-evidence.candidate.schema.json",
  };
  const companions = [
    ...target.initialActiveCompanionRoles.map(role => ({
      role, family: target[role].family, version: transitions[role].candidateVersion,
      filename: registry.companionSchemaFiles[role][0].replace(".draft-1.", ".candidate."),
    })),
    ...target.authorableActiveCompanions.map(({ role }) => ({
      role, family: transitions[role].candidateFamily, version: transitions[role].candidateVersion,
      filename: authoredPayloads[role],
    })),
  ];
  for (const { role, family, version: companionVersion, filename } of companions) {
    const properties = candidateSchema(filename)?.properties;
    assert.equal(properties?.profile?.const, family, `Candidate ${role} payload family`);
    assert.equal(properties?.profileVersion?.const, companionVersion, `Candidate ${role} payload version`);
  }
  const descriptorRules = [...companions, ...target.preservedOptionalSupplements.map(supplement => ({
    ...supplement, role: "supplement",
  })), ...fullProfiles].map(({ role, family, version: companionVersion }) => ({ properties: {
    role: { const: role }, family: { const: family }, version: { const: companionVersion },
    ...(role === "supplement" ? { required: { const: false } } : {}),
  } }));
  if (catalog.catalogVersion >= 6) descriptorRules.push(...opaqueDocumentRules(registry.opaqueDocumentRoles));
  assert.deepEqual(manifest.$defs.document.allOf, [{ oneOf: descriptorRules }], "Candidate Manifest companion descriptors");
  const production = candidateSchema("native-production.candidate.schema.json");
  for (const row of fullProfiles) {
    const payload = schemas.get(new URL(row.filename, namespace).href).schema;
    if (row.role === "distributedSession") {
      for (const key of ["snapshot", "event"]) assert.equal(payload.$defs[key].properties.profile.const, row.family);
    } else {
      assert.equal(payload.properties.profile.const, row.family);
      assert.equal(payload.properties.profileVersion.const, row.version);
      assert.equal(payload.properties.score.$ref, production.$id + "#/$defs/score");
    }
  }
  assert.equal(manifest.$defs.score.properties.format.const, wire.score.format, "Candidate Manifest Score format");
  assert.equal(production.$defs?.score?.properties?.formatVersion?.const, wire.score.version, "Production Score pin version");
  assert.ok(production.$defs?.score?.required?.includes("formatVersion"), "Production Score pin requires a version");
  if (matchCheckout) {
    const audio = candidateSchema("native-audio-model.draft-1.schema.json");
    const productionVersion = transitions.productionSession.candidateVersion;
    assert.match(audio.properties.profileVersion.description, new RegExp("Production Session " +
      productionVersion.replaceAll(".", "\\.") + "\\.$", "u"), "Candidate Audio Model owner version");
  }
  const identityDefinitions = candidateSchema("native-evidence.draft-1.schema.json");
  if (matchCheckout || identityDefinitions.not !== undefined) {
    assert.deepEqual(identityDefinitions.not, {}, "Candidate identity schema has no root instances");
    assert.equal(identityDefinitions.properties, undefined, "Candidate identity schema must not expose draft evidence");
  }
  if (matchCheckout) {
    const draftEvidence = JSON.parse(await readFile(new URL("../spec/6.0/native-evidence.draft-1.schema.json", import.meta.url)));
    assert.deepEqual(identityDefinitions.$defs, draftEvidence.$defs, "Candidate identity definitions match source");
  }
  const pinnedReferences = [
    [manifest.properties.score, "#/$defs/score", "Manifest Score descriptor"],
    [manifest.properties.history, "migration-history.schema.json#/properties/history", "Manifest history"],
    [manifest.properties.migration, "migration-history.schema.json#/properties/migration", "Manifest migration provenance"],
    [manifest.$defs.sha256, "evidence.schema.json#/$defs/sha256", "Manifest SHA-256"],
    [manifest.$defs.id, "evidence.schema.json#/$defs/id", "Manifest identifier"],
    [production.properties.score, "#/$defs/score", "Production Score pin"],
    [production.properties.audioModel, "audio-model.schema.json", "Production Audio Model"],
    [candidateSchema("native-expression.candidate.schema.json").properties.score,
      "production.schema.json#/$defs/score", "Expression Score pin"],
    [candidateSchema("native-portable-dsp.candidate.schema.json").properties.score,
      "production.schema.json#/$defs/score", "Portable DSP Score pin"],
    [candidateSchema(authoredPayloads.distributedSession).properties.score,
      "evidence.schema.json#/$defs/identity", "Prepared Session Score identity"],
    [candidateSchema(authoredPayloads.generation).properties.subject,
      "ostfp-manifest.schema.json", "Package Evidence subject"],
  ];
  for (const [reference, path, label] of pinnedReferences) {
    const expected = path.startsWith("#") ? path : new URL(path, namespace).href;
    assert.equal(reference?.$ref, expected, `Candidate ${label} reference`);
  }
  const audioModel = schemas.get(new URL("audio-model.schema.json", namespace).href)?.schema;
  const commonId = inheritedSchemaIds.get("ostf-common-1.0.schema.json");
  assert.ok(commonId, "Inherited Common schema ID");
  for (const [reference, definition, label] of [
    [audioModel?.$defs?.Stft?.properties?.windowAssetId, "Id", "STFT window asset"],
    [audioModel?.$defs?.Stft?.properties?.extensions, "Extensions", "STFT extensions"],
    [audioModel?.$defs?.EditPlan?.properties?.unresolvedObjectIds?.items, "Id", "EditPlan unresolved object"],
  ]) {
    assert.equal(reference?.$ref, commonId + "#/$defs/" + definition, `Candidate Audio Model ${label} reference`);
  }
  if (!(catalog.catalogVersion >= 2)) {
    for (const folder of ["baseline", schemaDirectory]) {
      const listed = [...paths].filter(path => path.startsWith(folder + "/")).sort();
      const actual = (await readdir(join(directory, folder))).map(name => `${folder}/${name}`).sort();
      assert.deepEqual(actual, listed, `Catalog membership: ${folder}`);
    }
  }
  for (const [id, { schema, inherited }] of schemas) {
    for (const reference of schemaReferences(schema)) {
      if (!inherited && !reference.startsWith("#")) assert.match(reference, /^https:\/\//u, `Published reference: ${id}`);
      const target = new URL(reference, id);
      const pointer = decodeURIComponent(target.hash.slice(1));
      assert.ok(!pointer || pointer.startsWith("/"), `Unsupported schema fragment: ${id} → ${reference}`);
      target.hash = "";
      const member = schemas.get(target.href);
      assert.ok(member, `Unbundled reference: ${id} → ${reference}`);
      requireBundlePointer(member.schema, pointer, id, reference);
    }
  }
  if (referencePaths) {
    // Historical pages retain their hashes even when the working reference generator changes.
    const generated = matchCheckout ? buildSchemaReference(catalog.files, id => schemas.get(id).schema) : null;
    for (const { path, byteLength, sha256 } of catalog.referenceFiles) {
      const bytes = await readFile(join(directory, path));
      assert.equal(bytes.length, byteLength, `Reference byte length: ${path}`);
      assert.equal(createHash("sha256").update(bytes).digest("hex"), sha256, `Reference SHA-256: ${path}`);
      if (generated) assert.deepEqual(bytes, generated.get(path), `Reference differs from the edition schemas: ${path}`);
    }
  }
  return schemas;
}

async function compilePublicSchemaLayout(directory, ajvPath) {
  const schemas = await verifyPublicSchemaLayout(directory);
  const { default: Ajv2020 } = await import(pathToFileURL(resolve(ajvPath)));
  const validator = new Ajv2020({ strict: false, validateFormats: false });
  for (const { schema } of schemas.values()) validator.addSchema(schema);
  for (const id of schemas.keys()) assert.ok(validator.getSchema(id), `Compile ${id}`);
  const catalog = JSON.parse(await readFile(join(directory, "public-schema-catalog.json")));
  if (catalog.catalogVersion >= 8) {
    const normative = async path => JSON.parse(await readFile(join(directory, "normative", path)));
    const binding = (await normative("registry/specification-plan.json")).multiMeasureRest;
    const example = await normative(binding.example);
    const core = validator.getSchema(new URL("core.schema.json", catalog.namespace).href);
    assert.ok(core(example), validator.errorsText(core.errors));
    const check = validator.compile(await normative(binding.supplementalSchema));
    assert.ok(check(example.notation), validator.errorsText(check.errors));
    assert.ok(example.notation.spans.some(span => span.code === binding.code), "D6-113 example");
  }
  return schemas.size;
}

if (process.argv[1] && pathToFileURL(resolve(process.argv[1])).href === import.meta.url) {
  const [directory, ajvPath] = process.argv.slice(2);
  if (!directory || !ajvPath || process.argv.length !== 4) {
    throw new Error("Usage: node tools/check_public_schema_layout.mjs PUBLIC_LAYOUT_DIRECTORY AJV_2020_MODULE_PATH");
  }
  console.log(`Verified and compiled ${await compilePublicSchemaLayout(directory, ajvPath)} staged public layout schemas.`);
}
