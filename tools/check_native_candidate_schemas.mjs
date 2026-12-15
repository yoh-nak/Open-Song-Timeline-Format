import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { cp, mkdtemp, readFile, readdir, rm, rmdir, unlink, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { identifySchemaReferences, proposedSchemaId, schemaDifferences } from "./schema_bundle_references.mjs";

import { verifyPublicSchemaLayout } from "./check_public_schema_layout.mjs";
import { checkFixedExchangeSchemas } from "./check_fixed_exchange_schemas.mjs";

const [directory, ajvPath, python, npmDirectory, pythonSite, publicLayout] = process.argv.slice(2);
if (!directory || !ajvPath || process.argv.length > 8 || Boolean(npmDirectory) !== Boolean(pythonSite)) {
  throw new Error("Usage: node tools/check_native_candidate_schemas.mjs SCHEMA_DIRECTORY AJV_2020_MODULE_PATH [PYTHON [NPM_DIRECTORY PYTHON_SITE [PUBLIC_LAYOUT_DIRECTORY]]]");
}
const npmEntry = name => npmDirectory ? pathToFileURL(resolve(npmDirectory, "dist", name)).href
  : new URL(`../sdk/typescript/dist/${name}`, import.meta.url).href;
const pythonSource = pythonSite ? resolve(pythonSite) : fileURLToPath(new URL("../sdk/python/src", import.meta.url));
const { ByteSequence, migrateCoreToNativeDraft, migrateDraftCoreToCandidate, inspectNativeCoreCandidate, inspectNativeOstfpCandidate, inspectScorePerformancePlanRoute,
  migrateOstfpToNativeDraft, migrateDraftOstfpToCandidate, attachDraftPackageEvidence, convertLiteToCore, convertCoreToLite,
  LiteCollapseError, describeCapabilities, inspectCandidateGenerationInput, openProject,
  authorDraftSessionSnapshot, attachDraftSessionSnapshot, appendCandidateHistorySnapshotAndReissueEvidence, replaceCandidatePackageTitleAndReissueEvidence, replaceCandidateScoreTitle, setCandidateScoreSubtitle, setCandidateCoreSubtitle, projectCandidateCoreToBaseline, projectCandidateOstfpToBaseline, appendCandidateHistorySnapshot, restoreCandidateHistorySnapshot, restoreCandidateMigrationSource, inspectOstfpHostInventory, inspectSuppliedOstfpExternalAsset, inspectOstfpProductionHostExtension, replaceCandidateProductionHostExtension,
  inspectOstfp, inspectOstfpMigrationSource, readOstfpDocumentBytes, planNativeOstfpMigration, extractOstfpMigrationReviewCompanions } =
  await import(npmEntry("index.js"));
const { writeStoredOstfp, readZip } = await import(npmEntry("zip.js"));
const { default: Ajv2020 } = await import(pathToFileURL(resolve(ajvPath)));
const readRepositoryJson = async path => JSON.parse(await readFile(new URL(`../${path}`, import.meta.url)));
const registry = await readRepositoryJson("registry/native-migration-draft-1.json");
const { releaseCandidateWireVersions: wire, target, companionVersionTransitions: transitions } = registry;
const validator = new Ajv2020({ strict: false, validateFormats: false });
const publicValidator = new Ajv2020({ strict: false, validateFormats: false });
const uri = name => `https://ostf.invalid/${name}`;
const names = (await readdir(directory)).filter(name => name.endsWith(".schema.json"));
const bundle = new Map();
for (const name of names) bundle.set(name, JSON.parse(await readFile(join(directory, name))));
const lock = await readRepositoryJson("baseline.lock.json");
for (const { baselinePath, draftFile, candidateFile, differences, candidateRestoresBaseline = [] } of registry.schemaInheritance) {
  const filename = candidateFile ?? draftFile.replace(".draft-1.", ".candidate.");
  const candidate = bundle.get(filename);
  assert.ok(candidate, `Missing schema inheritance target: ${filename}`);
  const pinned = lock.members.find(member => member.path === baselinePath);
  const baseline = await readFile(new URL(`../${lock.extractTo}/${baselinePath}`, import.meta.url));
  assert.equal(baseline.byteLength, pinned.byteLength, `Pinned schema length: ${baselinePath}`);
  assert.equal(createHash("sha256").update(baseline).digest("hex"), pinned.sha256, `Pinned schema digest: ${baselinePath}`);
  const draftPointers = Object.values(differences).flat();
  assert.ok(candidateRestoresBaseline.every(pointer => differences.draftSubset?.includes(pointer)),
    "Candidate can restore only declared draft subset constraints");
  const pointers = draftPointers.filter(pointer => !candidateRestoresBaseline.includes(pointer));
  const declared = new Set(pointers);
  assert.equal(declared.size, pointers.length, `Duplicate inheritance pointer: ${filename}`);
  assert.ok(!declared.has(""), `Root inheritance exception: ${filename}`);
  const actual = schemaDifferences(JSON.parse(baseline), candidate, declared).sort();
  assert.deepEqual(actual, [...declared].sort(), `Undeclared or unapplied inheritance differences: ${filename}`);
}
console.log("Checked candidate inheritance against pinned 5.4 schemas.");
for (const { role, filename, baseline } of registry.fullCompanionProfiles) {
  const path = "schema/" + baseline;
  const bytes = await readFile(new URL(`../${lock.extractTo}/${path}`, import.meta.url));
  assert.equal(createHash("sha256").update(bytes).digest("hex"), lock.members.find(member => member.path === path).sha256);
  const differences = new Set(["/$id", "/title", "/description", "/$comment",
    ...(role === "distributedSession" ? ["/$defs/snapshot/properties/profile/const", "/$defs/event/properties/profile/const"]
      : ["/properties/profileVersion/const", "/properties/score/$ref"]),
    ...(role === "generation" ? ["/$defs/Context/description"] : []),
  ]);
  const derived = bundle.get("native-" + filename.replace(".schema.", ".candidate.schema."));
  assert.deepEqual(schemaDifferences(JSON.parse(bytes), derived, differences).sort(), [...differences].sort(), filename);
}
const publicIds = new Map([...bundle].map(([name, schema]) => [name, schema.$id ??
  proposedSchemaId(name, registry.publicSchemaNamespaceProposal)]));
assert.equal(new Set(publicIds.values()).size, bundle.size, "Duplicate public schema ID");
const stagedSchemas = publicLayout ? await verifyPublicSchemaLayout(publicLayout, undefined, { matchCheckout: true }) : undefined;
const publishedCatalog = publicLayout ? JSON.parse(await readFile(join(publicLayout, "public-schema-catalog.json"))) : undefined;
if (stagedSchemas) {
  assert.deepEqual([...stagedSchemas.keys()].sort(), [...publicIds.values()].sort(), "Public layout candidate schema IDs");
  if (publishedCatalog.catalogVersion >= 1) {
    const wrongWire = structuredClone(publishedCatalog);
    wrongWire.wireVersions.manifest.scoreVersion = "5.4.0";
    await assert.rejects(verifyPublicSchemaLayout(publicLayout, JSON.stringify(wrongWire)), /Public catalog wire versions/u);
    const wrongBaseline = structuredClone(publishedCatalog);
    wrongBaseline.inheritedBaseline.sha256 = "0".repeat(64);
    await assert.rejects(verifyPublicSchemaLayout(publicLayout, JSON.stringify(wrongBaseline)), /Public catalog baseline identity/u);
  }
  if (publishedCatalog.catalogVersion >= 2) {
    const missingSource = { ...publishedCatalog, normativeSources: publishedCatalog.normativeSources.slice(1) };
    await assert.rejects(verifyPublicSchemaLayout(publicLayout, JSON.stringify(missingSource)), /Candidate normative source membership/u);
  }
  for (const files of [
    publishedCatalog.files.slice(1),
    [...publishedCatalog.files, { path: "baseline/extra.schema.json", inherited: true }],
  ]) {
    await assert.rejects(verifyPublicSchemaLayout(publicLayout, JSON.stringify({ ...publishedCatalog, files })),
      /Public candidate catalog membership/u);
  }
  console.log("Rejected incomplete and oversized public candidate catalogs.");
  const fixture = await mkdtemp(join(tmpdir(), "ostf-public-history-"));
  try {
    await cp(publicLayout, fixture, { recursive: true });
    const catalogPath = join(fixture, "public-schema-catalog.json");
    const catalog = JSON.parse(await readFile(catalogPath));
    if (catalog.catalogVersion >= 5) {
      const page = catalog.referenceFiles.find(entry => entry.path === catalog.referenceEntryPoint);
      const incomplete = { ...catalog, referenceFiles: catalog.referenceFiles.filter(entry => entry !== page) };
      await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(incomplete)), /Schema reference membership/u);
      const original = await readFile(join(fixture, page.path));
      const changed = Buffer.from(original);
      changed[0] ^= 1;
      await writeFile(join(fixture, page.path), changed);
      await assert.rejects(verifyPublicSchemaLayout(fixture), /Reference SHA-256/u);
      const recataloged = structuredClone(catalog);
      recataloged.referenceFiles.find(entry => entry.path === page.path).sha256 = createHash("sha256").update(changed).digest("hex");
      await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(recataloged), { matchCheckout: true }),
        /Reference differs from the edition schemas/u);
      await writeFile(join(fixture, page.path), original);
    }
    if (catalog.catalogVersion >= 4) {
      const redirected = { ...catalog, specificationEntryPoint: catalog.baselineArchive };
      await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(redirected)), /Specification entry point/u);
      const masterPath = join(fixture, catalog.specificationEntryPoint);
      const master = await readFile(masterPath, "utf8");
      const localPaths = new Set([catalog.baselineArchive, ...catalog.normativeSources.map(item => "normative/" + item.path)]
        .map(path => resolve(fixture, path)));
      for (const [, link] of master.matchAll(/\]\(([^)#]+)(?:#[^)]*)?\)/gu)) {
        // The published edition cites its release page for provenance. All reading dependencies stay offline.
        if (link === `https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v${wire.score.version}`) continue;
        assert.ok(localPaths.has(resolve(masterPath, "..", link)), `Unbundled specification link: ${link}`);
      }
    }
    if (catalog.catalogVersion >= 3) {
      const archivePath = join(fixture, catalog.baselineArchive);
      const original = await readFile(archivePath);
      const changed = Buffer.from(original);
      changed[0] ^= 1;
      await writeFile(archivePath, changed);
      await assert.rejects(verifyPublicSchemaLayout(fixture), /Fixed archive SHA-256/u);
      await writeFile(archivePath, original);
      const planPath = "registry/specification-plan.json";
      const planFile = join(fixture, "normative", planPath);
      const originalPlan = await readFile(planFile);
      const alteredPlan = JSON.parse(originalPlan);
      alteredPlan.fixedExchangeEntryPoints.find(row => row.name === "OSTF-Lite-Conversion-Report").fragment = "";
      const changedPlan = Buffer.from(JSON.stringify(alteredPlan) + "\n");
      const recataloged = structuredClone(catalog);
      const entry = recataloged.normativeSources.find(item => item.path === planPath);
      entry.byteLength = changedPlan.length;
      entry.sha256 = createHash("sha256").update(changedPlan).digest("hex");
      await writeFile(planFile, changedPlan);
      await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(recataloged)), /Packaged fixed exchange entry points/u);
      await writeFile(planFile, originalPlan);
      console.log("Verified the staged baseline ZIP and fixed exchange selectors against independent pins.");
    }
    if (catalog.catalogVersion >= 2) {
      const sourcePath = join(fixture, "normative", "spec/6.0/NATIVE_MIGRATION_DRAFT.md");
      const source = await readFile(sourcePath);
      const changed = Buffer.from(source);
      changed[0] ^= 1;
      await writeFile(sourcePath, changed);
      await assert.rejects(verifyPublicSchemaLayout(fixture), /Normative source SHA-256/u);
      const recataloged = structuredClone(catalog);
      const sourceEntry = recataloged.normativeSources.find(entry => entry.path === "spec/6.0/NATIVE_MIGRATION_DRAFT.md");
      sourceEntry.sha256 = createHash("sha256").update(changed).digest("hex");
      await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(recataloged), { matchCheckout: true }),
        /Normative source differs from checkout/u);
      await writeFile(sourcePath, source);
      for (const [directory, filename] of [
        ["", "extra.json"],
        [`schema/${registry.releaseCandidateWireVersions.score.version}`, "extra.schema.json"],
        ["baseline", "extra.schema.json"],
        ["normative/spec/6.0", "extra.md"],
      ]) {
        const extra = join(fixture, directory, filename);
        await writeFile(extra, "Unlisted public layout member", { flag: "wx" });
        await assert.rejects(verifyPublicSchemaLayout(fixture), error =>
          error.message.startsWith(`Public layout membership: ${directory || "."}`));
        await unlink(extra);
      }
      const registryPath = "registry/native-migration-draft-1.json";
      const registryFile = join(fixture, "normative", registryPath);
      const originalRegistry = await readFile(registryFile);
      for (const [change, diagnostic] of [
        [registry => {
          registry.publicSchemaNamespaceProposal.base = new URL("..", registry.publicSchemaNamespaceProposal.base).href;
        }, /Packaged registry namespace and schema membership/u],
        [registry => {
          registry.companionVersionTransitions.productionSession.candidateVersion = "0.0.0";
        }, /Packaged registry companion transitions/u],
        [registry => {
          registry.companionVersionTransitions.expression.releaseVersion = "1.0.0";
        }, /Packaged registry companion transitions/u],
      ]) {
        const editedRegistry = JSON.parse(originalRegistry);
        change(editedRegistry);
        const changedRegistry = Buffer.from(JSON.stringify(editedRegistry) + "\n");
        const editedCatalog = structuredClone(catalog);
        const entry = editedCatalog.normativeSources.find(item => item.path === registryPath);
        entry.byteLength = changedRegistry.length;
        entry.sha256 = createHash("sha256").update(changedRegistry).digest("hex");
        await writeFile(registryFile, changedRegistry);
        await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(editedCatalog)), diagnostic);
      }
      await writeFile(registryFile, originalRegistry);
      console.log("Rejected recataloged namespace and companion-version changes in the packaged registry.");
    }
    const inheritedPath = "baseline/ostf-common-1.0.schema.json";
    const inheritedFile = join(fixture, inheritedPath);
    const inheritedBytes = await readFile(inheritedFile);
    const changedInherited = Buffer.from(inheritedBytes);
    const newline = inheritedBytes.indexOf(0x0a);
    assert.ok(newline >= 0, "Pinned common schema contains a line break");
    changedInherited[newline] = 0x20;
    assert.deepEqual(JSON.parse(changedInherited), JSON.parse(inheritedBytes));
    const inheritedCatalog = structuredClone(catalog);
    const inheritedEntry = inheritedCatalog.files.find(entry => entry.path === inheritedPath);
    assert.ok(inheritedEntry?.inherited);
    inheritedEntry.sha256 = createHash("sha256").update(changedInherited).digest("hex");
    await writeFile(inheritedFile, changedInherited);
    await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(inheritedCatalog)), /Inherited SHA-256/u);
    await writeFile(inheritedFile, inheritedBytes);
    console.log("Rejected recataloged formatting changes to the pinned 5.4 common schema.");
    const coreCatalog = structuredClone(catalog);
    const coreEntry = coreCatalog.files.find(entry => entry.id === publicIds.get("native-core.candidate.schema.json"));
    const coreFile = join(fixture, coreEntry.path);
    const originalCore = await readFile(coreFile);
    const shiftedCore = JSON.parse(originalCore);
    shiftedCore.properties.notation.$ref = shiftedCore.properties.interchange.$ref;
    const shiftedCoreBytes = Buffer.from(JSON.stringify(shiftedCore));
    await writeFile(coreFile, shiftedCoreBytes);
    coreEntry.byteLength = shiftedCoreBytes.length;
    coreEntry.sha256 = createHash("sha256").update(shiftedCoreBytes).digest("hex");
    await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(coreCatalog)), /Candidate Core notation reference/u);
    await writeFile(coreFile, originalCore);
    const audioCatalog = structuredClone(catalog);
    const audioEntry = audioCatalog.files.find(entry => entry.path.endsWith("/audio-model.schema.json"));
    const audioFile = join(fixture, audioEntry.path);
    const originalAudio = await readFile(audioFile);
    const shiftedAudio = JSON.parse(originalAudio);
    shiftedAudio.$defs.Stft.properties.windowAssetId.$ref = shiftedAudio.$defs.Stft.properties.extensions.$ref;
    const shiftedAudioBytes = Buffer.from(JSON.stringify(shiftedAudio));
    await writeFile(audioFile, shiftedAudioBytes);
    audioEntry.byteLength = shiftedAudioBytes.length;
    audioEntry.sha256 = createHash("sha256").update(shiftedAudioBytes).digest("hex");
    await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(audioCatalog)), /Candidate Audio Model STFT window asset reference/u);
    await writeFile(audioFile, originalAudio);
    const identityCatalog = structuredClone(catalog);
    const identityEntry = identityCatalog.files.find(entry => entry.path.endsWith("/evidence.schema.json"));
    const identityFile = join(fixture, identityEntry.path);
    const originalIdentity = await readFile(identityFile);
    const weakenedIdentity = JSON.parse(originalIdentity);
    weakenedIdentity.$defs.sha256.pattern = "^[0-9a-f]{32}$";
    const weakenedIdentityBytes = Buffer.from(JSON.stringify(weakenedIdentity));
    await writeFile(identityFile, weakenedIdentityBytes);
    identityEntry.byteLength = weakenedIdentityBytes.length;
    identityEntry.sha256 = createHash("sha256").update(weakenedIdentityBytes).digest("hex");
    await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(identityCatalog), { matchCheckout: true }),
      /Candidate identity definitions match source/u);
    await writeFile(identityFile, originalIdentity);
    const manifestEntry = catalog.files.find(entry => entry.id === publicIds.get("native-ostfp-manifest.candidate.schema.json"));
    assert.ok(manifestEntry);
    const manifestPath = join(fixture, manifestEntry.path);
    const original = JSON.parse(await readFile(manifestPath));
    const originalManifestSchema = await readFile(manifestPath);
    const wrongManifestId = new URL("wrong-manifest.schema.json", original.$id).href;
    const wrongIdCatalog = structuredClone(catalog);
    const wrongIdEntry = wrongIdCatalog.files.find(entry => entry.path === manifestEntry.path);
    wrongIdEntry.id = wrongManifestId;
    await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(wrongIdCatalog)), /Catalog schema ID for/u);
    const wrongIdSchema = Buffer.from(JSON.stringify({ ...original, $id: wrongManifestId }));
    await writeFile(manifestPath, wrongIdSchema);
    wrongIdEntry.byteLength = wrongIdSchema.length;
    wrongIdEntry.sha256 = createHash("sha256").update(wrongIdSchema).digest("hex");
    await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(wrongIdCatalog)), /Public path for/u);
    await writeFile(manifestPath, originalManifestSchema);
    for (const [section, property, wrongTarget, diagnostic] of [
      ["properties", "history", original.properties.migration.$ref, /Candidate Manifest history reference/u],
      ["properties", "migration", original.properties.history.$ref, /Candidate Manifest migration provenance reference/u],
      ["$defs", "sha256", original.$defs.id.$ref, /Candidate Manifest SHA-256 reference/u],
      ["$defs", "id", original.$defs.sha256.$ref, /Candidate Manifest identifier reference/u],
    ]) {
      const manifest = structuredClone(original);
      manifest[section][property].$ref = wrongTarget;
      const changed = Buffer.from(JSON.stringify(manifest));
      await writeFile(manifestPath, changed);
      manifestEntry.sha256 = createHash("sha256").update(changed).digest("hex");
      manifestEntry.byteLength = changed.length;
      await assert.rejects(verifyPublicSchemaLayout(fixture, JSON.stringify(catalog)), diagnostic);
    }
    console.log("Rejected four recataloged Manifest references to valid but wrong public fragments.");
  } finally {
    assert.ok(resolve(fixture).startsWith(join(resolve(tmpdir()), "ostf-public-history-")));
    await rm(fixture, { recursive: true, force: true });
  }
}
for (const [name, schema] of bundle) {
  validator.addSchema(schema, uri(name));
  const identified = structuredClone(schema);
  if (!identified.$id) {
    identified.$id = publicIds.get(name);
    identifySchemaReferences(identified, name, publicIds);
  }
  if (stagedSchemas) {
    const { schema: staged } = stagedSchemas.get(publicIds.get(name));
    assert.deepEqual(staged, identified, `Staged schema differs from candidate bundle: ${name}`);
    publicValidator.addSchema(staged, uri(name));
  } else {
    publicValidator.addSchema(identified, uri(name));
  }
}
for (const name of names) {
  assert.ok(validator.getSchema(uri(name)), `Compile ${name}`);
  assert.ok(publicValidator.getSchema(publicIds.get(name)), `Compile public ID for ${name}`);
}

const fixedAudio = JSON.parse(await readFile(new URL(
  `../${lock.extractTo}/schema/ostf-audio-model-1.0.schema.json`, import.meta.url)));
const fixedAudioValidator = new Ajv2020({ strict: false, validateFormats: false });
fixedAudioValidator.addSchema(bundle.get("ostf-common-1.0.schema.json"));
fixedAudioValidator.addSchema(fixedAudio);
const audioFilename = "native-audio-model.draft-1.schema.json";
const stftPointer = "#/$defs/Stft";
const stft = { sourceId: "source", startFrame: 0, frameCount: 2, fftSize: 2, hopFrames: 2,
  window: "hann", windowPeriodic: true, normalization: "unitary", centering: "left", padding: "none",
  sidedness: "one-sided", dtype: "float32le", axisOrder: ["channel", "time", "frequency"], dimensions: [1, 1, 2] };
const fixedStft = fixedAudioValidator.getSchema(fixedAudio.$id + stftPointer);
const candidateStft = validator.getSchema(uri(audioFilename) + stftPointer);
const publicStft = publicValidator.getSchema(publicIds.get(audioFilename) + stftPointer);
const unusedWindowAsset = { ...stft, windowAssetId: "window-coefficients" };
assert.ok(fixedStft(unusedWindowAsset), "Fixed 5.4 schema permits an extra window asset reference");
for (const validate of [candidateStft, publicStft]) {
  assert.ok(validate(stft), "Candidate accepts a built-in window without an asset reference");
  assert.equal(validate({ ...stft, window: "asset" }), false, "Candidate requires a window ID for an asset-backed window");
  assert.ok(validate({ ...unusedWindowAsset, window: "asset" }), "Candidate accepts an explicitly asset-backed window");
  assert.equal(validate(unusedWindowAsset), false, "Candidate refuses an asset reference with a built-in window");
}
console.log("Checked the fixed-to-candidate STFT window asset schema boundary.");

const editPlanPointer = "#/$defs/EditPlan";
const readyPlan = { id: "plan", inputSourceIds: ["source"], analysisIds: [], hypothesisIds: [],
  operations: [], state: "ready" };
const readyWithUnresolved = { ...readyPlan, unresolvedObjectIds: ["missing-object"] };
const unresolvedPlan = { ...readyWithUnresolved, state: "unresolved" };
const fixedEditPlan = fixedAudioValidator.getSchema(fixedAudio.$id + editPlanPointer);
assert.ok(fixedEditPlan(readyWithUnresolved), "Fixed 5.4 schema allows unresolved IDs in a ready plan");
for (const validate of [validator.getSchema(uri(audioFilename) + editPlanPointer),
  publicValidator.getSchema(publicIds.get(audioFilename) + editPlanPointer)]) {
  assert.ok(validate(readyPlan), "Candidate accepts a ready plan without unresolved IDs");
  assert.ok(validate(unresolvedPlan), "Candidate retains an unresolved plan with its explicitly unresolved IDs");
  assert.equal(validate(readyWithUnresolved), false, "Candidate refuses an unresolved ID list in a ready plan");
  assert.equal(validate({ ...readyPlan, state: "unresolved" }), false, "Candidate requires unresolved IDs");
}
console.log("Checked the fixed-to-candidate EditPlan state schema boundary.");

function check(name, value, expected, label) {
  const filename = `native-${name}.candidate.schema.json`;
  for (const validate of [validator.getSchema(uri(filename)), publicValidator.getSchema(publicIds.get(filename))]) {
    assert.ok(validate, `Missing candidate schema: ${name}`);
    assert.equal(validate(value), expected, `${label}\n${JSON.stringify(validate.errors)}`);
  }
}

check("core", await readRepositoryJson("examples/sdk/core-note-window/selection.ostf"), true, "Core note window with a saved Comp and two tracks");
check("core", await readRepositoryJson("examples/sdk/phoneme-window/phrase.ostf"), true, "Timed consonant before a saved clip");
const resourceFixture = await readRepositoryJson("sdk/fixtures/core-supplied-resource.json");
const recordingScore = await readRepositoryJson("examples/sdk/workshop/daybreak-with-audio.ostf");
check("core", recordingScore, true, "Standalone Core with a pinned adjacent WAV");
for (const entry of resourceFixture.cases) {
  check("core", { ...recordingScore, resources: entry.rows }, entry.rowStructureValid, entry.name);
}
const midiFixture = await readRepositoryJson("sdk/fixtures/core-midi-event-window.json");
const expressionScore = await readRepositoryJson(midiFixture.source);
check("core", expressionScore, true, "Held D with authored controllers, pressure and bend");
const expressionTrack = expressionScore.tracks.find(track => track.id === midiFixture.trackId);
const expressionClip = expressionTrack.clips.find(clip => clip.id === midiFixture.clipId);
for (const { name, event, valid } of midiFixture.shapeCases) {
  expressionClip.midiEvents = [event];
  check("core", expressionScore, valid, name);
}
check("core", await readRepositoryJson("examples/sdk/lyric-window/chorus.ostf"), true, "Two notes share one sung syllable");
check("core", await readRepositoryJson("examples/sdk/visit-note-window/repeat.ostf"), true, "Finite repeat with a Visit-specific materialized Comp");
check("core", await readRepositoryJson("examples/sdk/visit-note-window/rest-on-repeat.ostf"), true, "Second Visit rests the rhythm track");
const midiTakes = await readRepositoryJson("examples/sdk/midi-take-selection.candidate.ostf");
check("core", await readRepositoryJson("examples/sdk/empty-score.ostf"), true,
  "The blank Score for new projects satisfies the edition schema");
check("core", await readRepositoryJson("examples/sdk/decimal-clocks.candidate.ostf"), true,
  "Candidate decimal Source Tick and reordered Visit example has valid structure");
check("core", midiTakes, true, "Candidate MIDI Take Group example has valid structure");
const danglingComp = structuredClone(midiTakes);
danglingComp.takeGroups[0].activeCompId = "absent";
check("core", danglingComp, true, "A dangling Comp ID requires semantic validation");

const { core: writtenScore, writtenPerformance } = await readRepositoryJson("sdk/fixtures/lite-collapse-cases.json");
writtenScore.notation = writtenPerformance.notation;
writtenScore.tracks[0].clips[0].midiEvents = writtenPerformance.midiEvents;
const writtenDraft = await migrateCoreToNativeDraft(Buffer.from(JSON.stringify(writtenScore)), 100000);
const writtenCandidate = await migrateDraftCoreToCandidate(writtenDraft.output.copyBytes(), 100000);
check("core", JSON.parse(Buffer.from(writtenCandidate.output.copyBytes())), true, "Score with notation and MIDI CC");

const liteInput = await readFile(new URL(`../${lock.extractTo}/examples/01-song.ostfl.json`, import.meta.url));
const liteLimit = 100000;
const fixedExpansion = await convertLiteToCore(liteInput, liteLimit, liteLimit, 1000);
const expandedDraft = await migrateCoreToNativeDraft(fixedExpansion.output.copyBytes(), liteLimit);
const expandedCandidate = await migrateDraftCoreToCandidate(expandedDraft.output.copyBytes(), liteLimit);
check("core", JSON.parse(Buffer.from(expandedCandidate.output.copyBytes())), true, "Candidate migrated from the fixed Lite example");
const fixedReplay = await projectCandidateCoreToBaseline(expandedCandidate.output.copyBytes(), liteLimit);
assert.deepEqual(fixedReplay.output.copyBytes(), fixedExpansion.output.copyBytes());
const collapsedReplay = await convertCoreToLite(fixedReplay.output.copyBytes(), liteLimit, liteLimit, 1000);
const reexpanded = await convertLiteToCore(collapsedReplay.output.copyBytes(), liteLimit, liteLimit, 1000);
assert.deepEqual(reexpanded.output.copyBytes(), fixedExpansion.output.copyBytes());
assert.deepEqual(Buffer.from(fixedExpansion.original.copyBytes()), liteInput);
const editedLiteCandidate = await setCandidateCoreSubtitle(expandedCandidate.output.copyBytes(), expandedCandidate.outputIdentity,
  "Verse two", liteLimit);
const projectedEdit = await projectCandidateCoreToBaseline(editedLiteCandidate.copyBytes(), liteLimit);
const reportLocations = { sourceUri: "projected.ostf", outputUri: "song.ostfl" };
let refusal;
await assert.rejects(convertCoreToLite(projectedEdit.output.copyBytes(), liteLimit, liteLimit, 1000, reportLocations), error => {
  if (!(error instanceof LiteCollapseError)) return false;
  refusal = error.report;
  return true;
});
assert.equal(refusal.status, "rejected");
assert.equal(refusal.source.sha256, projectedEdit.outputIdentity.sha256);
assert.equal(refusal.source.byteLength, projectedEdit.outputIdentity.byteLength);
assert.equal(refusal.source.uri, reportLocations.sourceUri);
assert.equal(Object.hasOwn(refusal, "output"), false);
assert.deepEqual(refusal.losses.map(({ code, pointer, documentPath }) => [code, pointer, documentPath]),
  [["unsupported-field", "/song/subtitle", reportLocations.sourceUri]]);
let fixedEntries;
if (python && publishedCatalog?.catalogVersion >= 3) {
  const plan = JSON.parse(await readFile(join(publicLayout, "normative/registry/specification-plan.json")));
  const stagedLock = JSON.parse(await readFile(join(publicLayout, "normative/baseline.lock.json")));
  // Read the schema and example JSON directly from the staged ZIP, without extracting or fetching files.
  const selected = stagedLock.members.map(entry => entry.path).filter(path =>
    path.endsWith(".json") && (path.startsWith("schema/") || path.startsWith("examples/")));
  const packed = spawnSync(python, ["-I", "-c", `
import base64, json, sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as archive:
    print(json.dumps({path: base64.b64encode(archive.read(path)).decode("ascii") for path in json.load(sys.stdin)}))
`, join(publicLayout, publishedCatalog.baselineArchive)], { input: JSON.stringify(selected), encoding: "utf8", maxBuffer: 32 * 1024 * 1024 });
  assert.equal(packed.status, 0, packed.error?.message ?? packed.stderr);
  const members = JSON.parse(packed.stdout);
  fixedEntries = await checkFixedExchangeSchemas(Ajv2020, plan, stagedLock, path => Buffer.from(members[path], "base64"));
} else {
  fixedEntries = await checkFixedExchangeSchemas(Ajv2020, await readRepositoryJson("registry/specification-plan.json"), lock);
}
const { check: validateLiteReport } = fixedEntries.get("OSTF-Lite-Conversion-Report");
const { check: validateProfile } = fixedEntries.get("OSTF-Implementation-Profile");
assert.ok(validateProfile(await readRepositoryJson("examples/sdk/implementation-offers.json")), JSON.stringify(validateProfile.errors));
const typescriptProfile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
assert.ok(validateProfile(typescriptProfile), JSON.stringify(validateProfile.errors));
assert.ok(validateLiteReport(refusal), JSON.stringify(validateLiteReport.errors));
assert.deepEqual(projectedEdit.original.copyBytes(), editedLiteCandidate.copyBytes());
if (python) {
  const replay = spawnSync(python, ["-I", "-c", `
import base64, json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (LiteCollapseError, LiteConversionLocations, convert_core_to_lite, convert_lite_to_core,
                      migrate_core_to_native_draft, migrate_draft_core_to_candidate, project_candidate_core_to_baseline,
                      set_candidate_core_subtitle, describe_capabilities)
source = sys.stdin.buffer.read()
limit = int(sys.argv[2])
fixed = convert_lite_to_core(source, limit, limit, 1000)
draft = migrate_core_to_native_draft(fixed.output.copy_bytes(), limit)
candidate = migrate_draft_core_to_candidate(draft.output.copy_bytes(), limit)
restored = project_candidate_core_to_baseline(candidate.output.copy_bytes(), limit)
lite = convert_core_to_lite(restored.output.copy_bytes(), limit, limit, 1000)
expanded = convert_lite_to_core(lite.output.copy_bytes(), limit, limit, 1000)
assert fixed.original.copy_bytes() == source
assert expanded.output.copy_bytes() == restored.output.copy_bytes() == fixed.output.copy_bytes()
edited = set_candidate_core_subtitle(candidate.output.copy_bytes(), candidate.output_identity, "Verse two", limit)
projected = project_candidate_core_to_baseline(edited.copy_bytes(), limit)
locations = LiteConversionLocations("projected.ostf", "song.ostfl")
try:
    convert_core_to_lite(projected.output.copy_bytes(), limit, limit, 1000, locations=locations)
except LiteCollapseError as error:
    report = error.report
else:
    raise AssertionError("Strict Lite conversion accepted a subtitle")
assert projected.original.copy_bytes() == edited.copy_bytes()
print(json.dumps({"candidate": base64.b64encode(candidate.output.copy_bytes()).decode("ascii"),
                  "refusal": report, "profile": json.loads(describe_capabilities())}))
`, pythonSource, String(liteLimit)], { input: liteInput });
  if (replay.error) throw replay.error;
  assert.equal(replay.status, 0, replay.stderr.toString());
  const observed = JSON.parse(replay.stdout);
  assert.ok(validateProfile(observed.profile), JSON.stringify(validateProfile.errors));
  for (const key of ["claims", "offers", "dependencies"])
    assert.deepEqual(observed.profile[key], typescriptProfile[key], "SDK profile " + key);
  assert.notEqual(observed.profile.implementation.id, typescriptProfile.implementation.id);
  assert.deepEqual(Buffer.from(observed.candidate, "base64"), Buffer.from(expandedCandidate.output.copyBytes()));
  assert.deepEqual(observed.refusal, refusal);
}
console.log("Verified fixed Lite expansion, migration to candidate Core and exact Core replay.");
console.log("Verified strict Lite refusal for a candidate subtitle after projection to fixed Core.");

const evidenceDefinitions = "native-evidence.draft-1.schema.json";
const draftEvidence = await readRepositoryJson("spec/6.0/" + evidenceDefinitions);
assert.deepEqual(bundle.get(evidenceDefinitions).$defs, draftEvidence.$defs, "Shared identity definitions are preserved");
for (const validate of [validator.getSchema(uri(evidenceDefinitions)),
  publicValidator.getSchema(publicIds.get(evidenceDefinitions))]) {
  assert.equal(validate({ profile: "OSTF-Draft-Evidence", profileVersion: "0.1.0-draft.1",
    kind: "generation-context", id: "evidence", subject: { packageVersion: "2.0.0-draft.1",
      artifact: { sha256: "0".repeat(64), byteLength: 1 }, score: { sha256: "1".repeat(64), byteLength: 1 } } }), false);
}

const { core } = await readRepositoryJson("sdk/fixtures/lite-collapse-cases.json");
const hash = value => createHash("sha256").update(value).digest("hex");
const jsonHash = value => hash(JSON.stringify(value));
const fixedBytes = Buffer.from(JSON.stringify(core, null, 2) + "\n");
const draftMigration = await migrateCoreToNativeDraft(fixedBytes, 2_000_000);
const coreMigration = await migrateDraftCoreToCandidate(draftMigration.output.copyBytes(), 2_000_000);
assert.deepEqual(Buffer.from(coreMigration.original.copyBytes()), Buffer.from(draftMigration.output.copyBytes()));
assert.deepEqual(Buffer.from(coreMigration.output.copyBytes()),
  Buffer.from(fixedBytes.toString().replace('"version": "5.4.0"', '"version": "6.0.0"')));
await assert.rejects(migrateDraftCoreToCandidate(fixedBytes, 2_000_000), /Expected OSTF Core/u);
const score = JSON.parse(Buffer.from(coreMigration.output.copyBytes()));
check("core", score, true, "Candidate Core");
check("core", core, false, "Reject fixed Core version");
const manifest = {
  packageFormat: wire.manifest.packageFormat,
  packageVersion: wire.manifest.packageVersion,
  projectId: "candidate-check",
  title: "Candidate check",
  score: {
    path: "score.json", format: wire.score.format, version: wire.manifest.scoreVersion,
    sha256: jsonHash(score),
  },
  documents: [], assets: [], bindings: [],
};
check("ostfp-manifest", manifest, true, "Candidate Manifest");
check("ostfp-manifest", { ...manifest, packageVersion: target.manifest.packageVersion }, false, "Reject draft OSTFP");
check("ostfp-manifest", { ...manifest, score: { ...manifest.score, version: target.score.version } }, false, "Reject draft Score pin");

const documents = target.initialActiveCompanionRoles.map(role => ({
  role, family: target[role].family, version: transitions[role].candidateVersion,
  id: role, path: `${role}.json`, required: true, sha256: "0".repeat(64),
}));
check("ostfp-manifest", { ...manifest, documents }, true, "Accept all scoped candidate descriptors");
for (const document of documents) {
  const { role } = document;
  for (const version of [transitions[role].baselineVersion, target[role].version]) {
    check("ostfp-manifest", { ...manifest, documents: [{ ...document, version }] }, false, `Reject ${role} ${version}`);
  }
  check("ostfp-manifest", { ...manifest, documents: [document, { ...document, id: "duplicate", path: "duplicate.json" }] },
    false, `Reject duplicate ${role}`);
}
const additionalDocuments = target.authorableActiveCompanions.map(({ role }) => ({
  ...documents[0], role, family: transitions[role].candidateFamily, version: transitions[role].candidateVersion,
  id: role, path: role + ".json",
}));
check("ostfp-manifest", { ...manifest, documents: [...documents, ...additionalDocuments] },
  true, "Accept all six candidate roles together");
for (const [index, companion] of target.authorableActiveCompanions.entries()) {
  const document = additionalDocuments[index];
  const { role } = document;
  for (const change of [{ family: companion.family }, { version: companion.version },
    { version: transitions[role].baselineVersion }]) {
    check("ostfp-manifest", { ...manifest, documents: [{ ...document, ...change }] }, false,
      "Reject candidate role " + role + " with " + JSON.stringify(change));
  }
  check("ostfp-manifest", { ...manifest, documents: [document, { ...document, id: "duplicate", path: "duplicate.json" }] },
    false, "Reject duplicate " + role);
}
console.log("Checked all six candidate Manifest role, family and version combinations.");

const scorePin = { formatVersion: manifest.score.version, sha256: manifest.score.sha256 };
const [productionDescriptor, expressionDescriptor, dspDescriptor] = documents;
const production = {
  profile: productionDescriptor.family, profileVersion: productionDescriptor.version, score: scorePin,
  channels: [{ id: "master", kind: "master", audioChannels: 2, gainDb: 0, pan: 0,
    mute: false, solo: false, soloSafe: false, deviceIds: [], sends: [] }],
};
const dsp = {
  profile: dspDescriptor.family, profileVersion: dspDescriptor.version, id: dspDescriptor.id,
  score: scorePin, productionSha256: jsonHash(production), resources: [], graphs: [],
};
const assetBytes = Buffer.from('{"label":"Candidate vocabulary fixture"}\n');
const asset = { id: "vocabulary-asset", path: "assets/vocabulary.json", purpose: "other",
  sha256: hash(assetBytes), sizeBytes: assetBytes.length, mediaType: "application/json" };
const resource = { id: "vocabulary-source", kind: "vocabulary", uri: "urn:ostf:test:vocabulary",
  sha256: asset.sha256, byteLength: asset.sizeBytes, mediaType: asset.mediaType };
const expression = {
  profile: expressionDescriptor.family, profileVersion: expressionDescriptor.version, id: expressionDescriptor.id,
  score: scorePin, productionSha256: jsonHash(production), resources: [resource],
  vocabularies: [{ id: "basic", namespace: "urn:ostf:expression:basic:1", version: "1.0.0",
    dimensions: [{ id: "energy", label: "Energy", definition: "Desired musical intensity.",
      quantity: "relative-intent", unit: "normalized", minimum: 0, maximum: 1, neutral: 0.5 }] }],
  lanes: [{ id: "energy.main", dimension: { vocabularyId: "basic", dimensionId: "energy" },
    scope: { target: { kind: "entities", refs: [{ domain: "core", type: "track", id: core.tracks[0].id }] },
      range: { kind: "source-ticks", startTick: 0, durationTicks: 480 } },
    adherence: "preferred", priority: 10, interpolation: "step", points: [{ atTick: 0, value: 0.5 }] }],
};
for (const [name, role, payload] of [["production", "productionSession", production],
  ["expression", "expression", expression], ["portable-dsp", "dsp", dsp]]) {
  check(name, payload, true, `Candidate ${role} payload`);
  check(name, { ...payload, profileVersion: transitions[role].baselineVersion }, false, `Reject fixed ${role} payload`);
  check(name, { ...payload, profileVersion: target[role].version }, false, `Reject draft ${role} payload`);
  check(name, { ...payload, score: { ...scorePin, formatVersion: target.score.version } }, false, `Reject draft Score pin in ${role}`);
}
const binding = { documentPath: expressionDescriptor.path, resourceKind: "expressionResource",
  resourceId: resource.id, assetId: asset.id };
const packageManifest = { ...manifest, assets: [asset], bindings: [binding], documents: [
  { ...productionDescriptor, sha256: jsonHash(production) },
  { ...expressionDescriptor, sha256: jsonHash(expression) },
  { ...dspDescriptor, sha256: jsonHash(dsp) },
] };
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 16 };
const capture = bytes => ByteSequence.capture(bytes, limits.maxExpandedBytes);
const encode = value => capture(Buffer.from(JSON.stringify(value)));
const mime = capture(Buffer.from("application/vnd.ostf-project+zip"));

if (python) {
  const sample = fileURLToPath(new URL("../examples/sdk/full_companions.py", import.meta.url));
  const generated = spawnSync(python, ["-I", "-c",
    'import runpy, sys; sys.stdout.buffer.write(runpy.run_path(sys.argv[1])["make_project"]())', sample]);
  assert.equal(generated.status, 0, String(generated.stderr ?? generated.error));
  const project = await openProject(generated.stdout, limits);
  const readJson = path => JSON.parse(Buffer.from(project.readMember(path).copyBytes()));
  const declaration = readJson("manifest.json");
  const rows = declaration.documents;
  const bodies = Object.fromEntries(rows.map(row => [row.role, readJson(row.path)]));
  const asset = declaration.assets[0];
  check("ostfp-manifest", declaration, true, "Manifest containing three full profiles");
  check("core", readJson(project.scorePath), true, "Score for the live session");
  for (const { role, filename } of registry.fullCompanionProfiles) {
    check(filename.replace(".schema.json", ""), bodies[role], true, role);
  }
  for (const binding of declaration.bindings) {
    const bytes = project.resolveResource(binding.documentPath, binding.resourceKind, binding.resourceId);
    assert.equal((await bytes.identify()).sha256, asset.sha256);
    assert.deepEqual((await openProject(bytes.copyBytes(), limits)).score.original.copyBytes(), project.score.original.copyBytes());
  }
  const cases = [{ label: "three active documents", valid: true, bytes: generated.stdout }];
  const session = bodies.distributedSession;
  const event = { profile: session.profile, recordType: "event", eventId: "count-in", sessionId: session.sessionId,
    documentId: session.documentId, revisionId: session.revisionId, performancePlanId: session.performancePlanId,
    scoreSha256: session.scoreSha256, baseStateRevision: 0, issuerParticipantId: "lead", kind: "cueIssued",
    effectivePerformanceTick: 0, payload: { cueId: "ready" } };
  check("distributed-session", event, true, "Fresh session event");
  for (const [role, changed, valid, label] of [
    ["distributedSession", event, true, "session event"],
    ["distributedSession", { ...session, authorityParticipantId: "absent" }, false, "missing authority"],
    ["distributedSession", { ...event, scoreSha256: "0".repeat(64) }, false, "stale event"],
    ["generation", { ...bodies.generation, activeContextId: "absent" }, false, "missing active context"],
    ["generation", { ...bodies.generation, contexts: [{ ...bodies.generation.contexts[0], scoreSha256: "0".repeat(64) }] }, false, "stale context"],
    ["reproducibility", { ...bodies.reproducibility, score: { ...bodies.reproducibility.score, formatVersion: "5.4.0" } }, false, "wrong report Score version"],
  ]) {
    const descriptor = rows.find(row => row.role === role);
    const next = { ...declaration, documents: rows.map(row => row.role === role ? { ...row, sha256: jsonHash(changed) } : row) };
    const members = [...rows.map(row => [row.path, row === descriptor ? encode(changed) : project.readMember(row.path)]),
      [asset.path, project.readMember(asset.path)]];
    const bytes = writeStoredOstfp(project.scorePath, mime, encode(next), project.score.original, members, limits).copyBytes();
    cases.push({ label, valid, bytes });
  }
  for (const { role, resourceKind } of registry.fullCompanionProfiles) {
    const compact = additionalDocuments.find(row => row.role === role);
    check("ostfp-manifest", { ...declaration, documents: [...rows, compact] }, false, "Two active forms for " + role);
    if (resourceKind) check("ostfp-manifest", { ...declaration, documents: rows.map(row => row.role === role ? compact : row) },
      false, "Compact evidence cannot own " + resourceKind);
  }
  for (const { label, valid, bytes } of cases) {
    if (valid) {
      assert.deepEqual(Buffer.from((await openProject(bytes, limits)).original.copyBytes()), Buffer.from(bytes), label);
      await assert.rejects(replaceCandidateScoreTitle(bytes, limits, "edit"), error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
    } else await assert.rejects(openProject(bytes, limits), { name: "SdkError" }, label);
  }
  const result = spawnSync(python, ["-I", "-c", `
import base64, json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, open_project, replace_candidate_score_title
limits = OstfpLimits(2000000, 16, 2000000)
for label, valid, encoded in json.load(sys.stdin):
    data = base64.b64decode(encoded)
    try:
        project = open_project(data, limits)
    except SdkError:
        assert not valid, label
        continue
    assert valid and project.original.copy_bytes() == data, label
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    for binding in manifest["bindings"]:
        resource = project.resolve_resource(binding["documentPath"], binding["resourceKind"], binding["resourceId"])
        assert resource.identify().sha256 == manifest["assets"][0]["sha256"]
        assert open_project(resource.copy_bytes(), limits).score.original.copy_bytes() == project.score.original.copy_bytes()
    try:
        replace_candidate_score_title(data, limits, "edit")
    except SdkError as err:
        assert err.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    else:
        raise AssertionError("unsupported edit")
`, pythonSource], { input: JSON.stringify(cases.map(({ label, valid, bytes }) => [label, valid, Buffer.from(bytes).toString("base64")])) });
  assert.equal(result.status, 0, String(result.stderr ?? result.error));
  const sourceScore = readJson(project.scorePath);
  const changedScore = { ...sourceScore, song: { ...sourceScore.song, title: "A different snapshot" } };
  const changedSnapshot = writeStoredOstfp(project.scorePath, mime, encode({ ...declaration, bindings: [],
    assets: [], documents: [], score: { ...declaration.score, sha256: jsonHash(changedScore) } }), encode(changedScore), [], limits);
  const auditCases = [{ label: "complete", bytes: generated.stdout, diagnostics: [] }];
  for (const [label, errorPointer, changeContext] of [
    ["unknown-generation-context", "/activeContextId", body => { body.activeContextId = "absent"; }],
    ["stale-generation-pin", "/contexts/0/scoreSha256", body => { body.contexts[0].scoreSha256 = "0".repeat(64); }],
    ["missing-snapshot-resource", "/contexts/0/projectResourceId", body => { body.contexts[0].projectResourceId = "absent"; }],
  ]) {
    const document = structuredClone(bodies.generation);
    changeContext(document);
    const next = { ...declaration, documents: rows.map(row =>
      row.role === "generation" ? { ...row, sha256: jsonHash(document) } : row) };
    const members = rows.map(row => [row.path, row.role === "generation" ? encode(document) : project.readMember(row.path)]);
    const bytes = writeStoredOstfp(project.scorePath, mime, encode(next), project.score.original,
      [...members, [asset.path, project.readMember(asset.path)]], limits).copyBytes();
    auditCases.push({ label, bytes, diagnostics: [], errorPointer });
  }
  for (const [label, diagnostic] of [
    ["active-production", null],
    ["missing-snapshot-binding", { memberPath: "generation.json", pointer: "/contexts/0/projectResourceId", keyword: "SDK.UNRESOLVED_RESOURCE" }],
    ["invalid-snapshot-zip", { memberPath: "generation.json", pointer: "/contexts/0/projectResourceId", keyword: "SDK.INVALID_PACKAGE_HEADER" }],
    ["changed-snapshot", { memberPath: "generation.json", pointer: "/contexts/0/projectResourceId", keyword: "SDK.STALE_ARTIFACT" }],
    ["dangling-observation", { memberPath: "reproducibility.json", pointer: "/observations/0/claimId", keyword: "SDK.UNRESOLVED_RESOURCE" }],
  ]) {
    const next = structuredClone(declaration);
    const changed = structuredClone(bodies);
    let storedAsset = project.readMember(asset.path);
    if (label === "missing-snapshot-binding") {
      next.bindings = next.bindings.filter(row => row.resourceKind !== "generationResource");
    } else if (label !== "dangling-observation") {
      storedAsset = label === "invalid-snapshot-zip" ? capture(Uint8Array.of(1, 2)) : changedSnapshot;
      if (label === "active-production") {
        const owner = { ...production, score: { formatVersion: "6.0.0", sha256: declaration.score.sha256 } };
        const row = { ...productionDescriptor, sha256: jsonHash(owner) };
        storedAsset = writeStoredOstfp(project.scorePath, mime, encode({ ...declaration, assets: [], bindings: [],
          documents: [row] }), project.score.original, [[row.path, encode(owner)]], limits);
        next.documents.push(row);
        changed.productionSession = owner;
        changed.generation.contexts[0].productionSha256 = row.sha256;
      }
      const identity = await storedAsset.identify();
      Object.assign(next.assets[0], { sha256: identity.sha256, sizeBytes: identity.byteLength });
      for (const role of ["generation", "reproducibility"]) Object.assign(changed[role].resources[0], identity);
    } else {
      changed.reproducibility.observations = [{ id: "readback", claimId: "absent", status: "not-run",
        basis: "authored-fixture", details: "The referenced claim is missing." }];
      check("reproducibility", changed.reproducibility, true, "A dangling claim requires semantic validation");
    }
    const members = next.documents.map(row => {
      row.sha256 = jsonHash(changed[row.role]);
      return [row.path, encode(changed[row.role])];
    });
    const bytes = writeStoredOstfp(project.scorePath, mime, encode(next), project.score.original,
      [...members, [asset.path, storedAsset]], limits).copyBytes();
    auditCases.push({ label, bytes, diagnostics: diagnostic ? [diagnostic] : [] });
  }
  const auditDirectory = await mkdtemp(join(tmpdir(), "ostf-companion-audit-"));
  try {
    const cli = npmDirectory ? join(npmDirectory, "bin", "ostf-validate.mjs")
      : fileURLToPath(new URL("../sdk/typescript/bin/ostf-validate.mjs", import.meta.url));
    for (const { label, bytes, diagnostics, errorPointer } of auditCases) {
      const path = join(auditDirectory, label + ".ostfp");
      await writeFile(path, bytes);
      const runs = [
        spawnSync(process.execPath, [cli, "--auto", path]),
        spawnSync(python, ["-I", "-c", 'import sys; sys.path.insert(0, sys.argv.pop(1)); from ostf_sdk.validate_cli import main; sys.exit(main(sys.argv[1:]))', pythonSource, "--auto", path]),
      ];
      for (const run of runs) {
        assert.equal(run.status, errorPointer || diagnostics.length ? 1 : 0, String(run.stderr ?? run.error));
        const report = JSON.parse(run.stdout);
        assert.equal(report.stage, "candidate-package");
        if (errorPointer) {
          assert.equal(report.error?.code, "SDK.INVALID_MANIFEST", label);
          assert.equal(report.errorMemberPath, "generation.json", label);
          assert.equal(report.errorPointer, errorPointer, label);
        } else assert.equal(report.error, null, label);
        assert.deepEqual(report.diagnostics, diagnostics, label);
      }
      assert.deepEqual(await readFile(path), Buffer.from(bytes));
    }
  } finally {
    for (const { label } of auditCases) await rm(join(auditDirectory, label + ".ostfp"), { force: true });
    await rmdir(auditDirectory);
  }
  console.log("Checked full edition profiles, independent ZIP authoring and scoped bindings in both SDKs.");
}

function checkPythonCandidate(bytes, expected, label, reportCode = false, standalone = false, maxMembers = 16) {
  if (!python) return;
  const reportMode = typeof expected === "object" ? "location" : String(reportCode);
  const result = spawnSync(resolve(python), ["-I", "-c", `
import json
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_core_candidate, inspect_native_ostfp_candidate
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=int(sys.argv[4]))
source = sys.stdin.buffer.read()
try:
    if sys.argv[3] == "true":
        score = inspect_native_core_candidate(source, limits.max_expanded_bytes)
        original = score.original
    else:
        project = inspect_native_ostfp_candidate(source, limits)
        score, original = project.score, project.original
    assert original.copy_bytes() == source
except SdkError as error:
    if sys.argv[2] == "location":
        print(json.dumps({"code": error.diagnostic.code, "pointer": error.pointer,
                          "memberPath": getattr(error, "member_path", None),
                          "documentId": getattr(error, "document_id", None)}))
    else:
        print(error.diagnostic.code if sys.argv[2] == "true" else "rejected")
else:
    print(score.version)
`, pythonSource, reportMode, String(standalone), String(maxMembers)], { input: Buffer.from(bytes), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
  if (reportMode === "location") assert.deepEqual(JSON.parse(result.stdout), expected, label);
  else assert.equal(result.stdout.trim(), expected, label);
}

const wirePairs = [[registry.baseline.manifest.packageVersion, registry.baseline.score.version],
  [target.manifest.packageVersion, target.score.version], [wire.manifest.packageVersion, wire.score.version]];
for (const [packageVersion] of wirePairs) {
  for (const [, scoreVersion] of wirePairs) {
    const payload = { ...score, version: scoreVersion };
    const declaration = { ...manifest, packageVersion,
      score: { ...manifest.score, version: scoreVersion, sha256: jsonHash(payload) } };
    const accepted = packageVersion === wire.manifest.packageVersion && scoreVersion === wire.score.version;
    const label = `Manifest ${packageVersion} with Score ${scoreVersion}`;
    check("ostfp-manifest", declaration, accepted, label);
    const bytes = writeStoredOstfp(manifest.score.path, mime, encode(declaration), encode(payload), [], limits).copyBytes();
    if (accepted) {
      const parsed = await inspectNativeOstfpCandidate(bytes, limits);
      assert.equal(parsed.score.version, wire.score.version, label);
    } else {
      await assert.rejects(inspectNativeOstfpCandidate(bytes, limits), { name: "SdkError" }, label);
    }
    checkPythonCandidate(bytes, accepted ? wire.score.version : "rejected", label);
  }
}
console.log("Checked nine Manifest and Score version pairs in the candidate reader and schema.");

for (const payload of [{ ...score, version: registry.baseline.score.version },
  { ...score, version: target.score.version }, { ...score, format: "OTHER" }]) {
  const label = `Candidate Score declaration with actual ${payload.format} ${payload.version}`;
  check("core", payload, false, label);
  for (const digestMatches of [false, true]) {
    const declaration = { ...manifest, score: { ...manifest.score,
      sha256: digestMatches ? jsonHash(payload) : manifest.score.sha256 } };
    check("ostfp-manifest", declaration, true, label);
    const bytes = writeStoredOstfp(manifest.score.path, mime, encode(declaration), encode(payload), [], limits).copyBytes();
    await assert.rejects(inspectNativeOstfpCandidate(bytes, limits), { name: "SdkError" }, label);
    checkPythonCandidate(bytes, "rejected", label);
  }
}
console.log("Rejected six candidate manifests whose actual Score format or version differs.");

function packageBytes(declaration, productionPayload, expressionPayload, material = assetBytes) {
  return writeStoredOstfp(manifest.score.path, mime, encode(declaration), encode(score), [
    [productionDescriptor.path, encode(productionPayload)],
    [expressionDescriptor.path, encode(expressionPayload)],
    [dspDescriptor.path, encode(dsp)],
    [asset.path, capture(material)],
  ], limits);
}

async function checkCompanionPayloadRejection(view, packageLimits, role, schemaName, changes, schemaAccepts = false) {
  const declaration = JSON.parse(Buffer.from(view.readMember("manifest.json").copyBytes()));
  const descriptor = declaration.documents.find(row => row.role === role);
  assert.ok(descriptor, `Candidate descriptor: ${role}`);
  const payload = JSON.parse(Buffer.from(view.readMember(descriptor.path).copyBytes()));
  const changed = JSON.parse(JSON.stringify({ ...payload, ...changes }));
  check(schemaName, changed, schemaAccepts, `Schema compatibility of changed payload: ${role}`);
  const data = encode(changed);
  const reserved = new Set(["mimetype", "manifest.json", view.scorePath]);
  const trailing = view.memberPaths.filter(path => !reserved.has(path))
    .map(path => [path, path === descriptor.path ? data : view.readMember(path)]);
  const updated = { ...declaration, documents: declaration.documents.map(row =>
    row.path === descriptor.path ? { ...row, sha256: hash(data.copyBytes()) } : row) };
  for (const [document, digestChanged] of [[declaration, false], [updated, true]]) {
    const archive = writeStoredOstfp(view.scorePath, mime, encode(document), view.score.original, trailing, packageLimits);
    let diagnostic;
    await assert.rejects(inspectNativeOstfpCandidate(archive.copyBytes(), packageLimits), error => {
      diagnostic = error.diagnostic;
      return Boolean(diagnostic);
    });
    if (!digestChanged) assert.match(diagnostic.message, /SHA-256/u);
    else assert.doesNotMatch(diagnostic.message, /Member SHA-256 mismatch/u);
    if (python) {
      const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
try:
    inspect_native_ostfp_candidate(sys.stdin.buffer.read(), limits)
except SdkError as error:
    print(error.diagnostic.code)
`, pythonSource], { input: Buffer.from(archive.copyBytes()), encoding: "utf8" });
      assert.equal(result.status, 0, result.error?.message ?? result.stderr);
      assert.equal(result.stdout.trim(), diagnostic.code, `Reader rejection parity: ${role}`);
    }
  }
}

async function checkPackage(archive) {
  const members = await readZip(archive, limits);
  const json = path => JSON.parse(Buffer.from(members.get(path).copyBytes()));
  const declaration = json("manifest.json");
  check("ostfp-manifest", declaration, true, "Candidate ZIP Manifest");
  const scoreBytes = members.get(declaration.score.path).copyBytes();
  const scoreHash = hash(scoreBytes);
  assert.equal(scoreHash, declaration.score.sha256, "ZIP Score digest");
  check("core", json(declaration.score.path), true, "Candidate ZIP Score");
  const productionHash = declaration.documents.find(entry => entry.role === "productionSession").sha256;
  for (const entry of declaration.documents) {
    assert.equal(hash(members.get(entry.path).copyBytes()), entry.sha256, `ZIP member digest: ${entry.role}`);
    const payload = json(entry.path);
    assert.equal(payload.score.sha256, scoreHash, `Score pin: ${entry.role}`);
    if (entry.role !== "productionSession") {
      assert.equal(payload.productionSha256, productionHash, `Production pin: ${entry.role}`);
    }
  }
  for (const row of declaration.bindings) {
    const owner = declaration.documents.find(entry => entry.path === row.documentPath);
    assert.equal(owner?.role, "expression", "Expression resource binding owner");
    assert.equal(row.resourceKind, "expressionResource", "Expression resource binding kind");
    const declaredResource = json(owner.path).resources.find(entry => entry.id === row.resourceId);
    assert.ok(declaredResource, "Expression resource binding ID");
    const declaredAsset = declaration.assets.find(entry => entry.id === row.assetId);
    assert.ok(declaredAsset, "Expression resource asset ID");
    const bytes = members.get(declaredAsset.path).copyBytes();
    assert.equal(bytes.length, declaredAsset.sizeBytes, "ZIP asset length");
    assert.equal(hash(bytes), declaredAsset.sha256, "ZIP asset digest");
    assert.equal(declaredResource.sha256, declaredAsset.sha256, "Expression resource digest");
    assert.equal(declaredResource.byteLength, declaredAsset.sizeBytes, "Expression resource length");
  }
}

const validPackage = packageBytes(packageManifest, production, expression);
await checkPackage(validPackage);
const unresolvedSpecialTrack = { ...score, specialTracks: { profileVersion: "1.0.0", id: "special",
  tracks: [{ id: "choir", kind: "chorus", name: "Choir", memberTrackIds: ["missing-vocal"] }] } };
check("core", unresolvedSpecialTrack, true, "Candidate Special Tracks shaped Chorus with unresolved member");
const specialScore = encode(unresolvedSpecialTrack);
const specialManifest = { ...manifest, score: { ...manifest.score, sha256: hash(specialScore.copyBytes()) } };
const specialArchive = writeStoredOstfp(manifest.score.path, mime, encode(specialManifest), specialScore, [], limits);
const unresolvedSpecialTarget = error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE";
assert.throws(() => inspectNativeCoreCandidate(specialScore.copyBytes(), limits.maxExpandedBytes), unresolvedSpecialTarget);
await assert.rejects(inspectNativeOstfpCandidate(specialArchive.copyBytes(), limits), unresolvedSpecialTarget);
checkPythonCandidate(specialArchive.copyBytes(), "SDK.UNRESOLVED_RESOURCE", "Candidate Chorus member resolution", true);
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import SdkError, inspect_native_core_candidate
try:
    inspect_native_core_candidate(sys.stdin.buffer.read(), 2000000)
except SdkError as error:
    assert error.diagnostic.code == "SDK.UNRESOLVED_RESOURCE"
else:
    raise AssertionError("Candidate Score accepted a missing Chorus member")
`, pythonSource], { input: Buffer.from(specialScore.copyBytes()), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log("Checked candidate standalone and packaged Special Tracks reference resolution.");
const zero = { numerator: 0, denominator: 1 };
const one = { numerator: 1, denominator: 1 };
const model = { id: "model", profileVersion: "1.0.0", objects: [], relations: [], occurrences: [],
  clocks: [{ id: "score-clock", unit: "quarter", role: "sourceScore" },
    { id: "target-clock", unit: "quarter", role: "sourceScore" }],
  timeMaps: [{ id: "map", kind: "alignment", fromClockId: "score-clock", toClockId: "missing-clock",
    anchors: [{ source: zero, target: zero }, { source: one, target: one }],
    interpolation: "linear", accuracy: "exact", status: "valid" }] };
const notation = { id: "notation", profileVersion: "1.0.0",
  parts: [{ id: "part", name: "Part", order: 0 }],
  staves: [{ id: "staff", partId: "part", number: 1, kind: "standard" }],
  voices: [{ id: "voice", partId: "part" }],
  measures: [{ id: "measure", partId: "part", order: 0, label: "1", durationQuarter: one }],
  events: [], spans: [{ id: "span", kind: "slur", status: "resolved",
    start: { eventId: "missing-event", edge: "start" }, end: { measureId: "measure", offsetQuarter: one } }] };
for (const [label, payload, valid] of [
  ["missing model clock", { ...score, musicalModel: model }, false],
  ["valid model clocks", { ...score, musicalModel: { ...model, timeMaps: [{ ...model.timeMaps[0], toClockId: "target-clock" }] } }, true],
  ["missing resolved notation event", { ...score, notation }, false],
  ["valid notation measure anchor", { ...score, notation: { ...notation, spans: [{ ...notation.spans[0],
    start: { measureId: "measure", offsetQuarter: zero } }] } }, true],
]) {
  check("core", payload, true, label);
  const member = encode(payload);
  const declaration = { ...manifest, score: { ...manifest.score, sha256: hash(member.copyBytes()) } };
  const archive = writeStoredOstfp(manifest.score.path, mime, encode(declaration), member, [], limits);
  if (valid) {
    assert.deepEqual(inspectNativeCoreCandidate(member.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), member.copyBytes());
    assert.deepEqual((await inspectNativeOstfpCandidate(archive.copyBytes(), limits)).score.original.copyBytes(), member.copyBytes());
  } else {
    assert.throws(() => inspectNativeCoreCandidate(member.copyBytes(), limits.maxExpandedBytes), unresolvedSpecialTarget);
    await assert.rejects(inspectNativeOstfpCandidate(archive.copyBytes(), limits), unresolvedSpecialTarget);
  }
  checkPythonCandidate(archive.copyBytes(), valid ? wire.score.version : "SDK.UNRESOLVED_RESOURCE", label, true);
  checkPythonCandidate(member.copyBytes(), valid ? wire.score.version : "SDK.UNRESOLVED_RESOURCE", label, true, true);
}
console.log("Checked local Musical Model clock references and Notation span anchors in standalone and packaged Scores.");
const digest = hash(Buffer.from("<score-partwise/>"));
const interchangeResource = { id: "original", kind: "text", uri: "materials/source.xml", sha256: digest };
const interchangeSource = { id: "import", resourceId: "original", format: "musicxml", sha256: digest,
  mediaType: "application/xml", importMethod: "attached", originalPreserved: true };
for (const [label, entry, code] of [
  ["valid Interchange Source", interchangeSource, null],
  ["missing Interchange resource", { ...interchangeSource, resourceId: "missing" }, "SDK.UNRESOLVED_RESOURCE"],
  ["stale Interchange digest", { ...interchangeSource, sha256: "0".repeat(64) }, "SDK.STALE_ARTIFACT"],
]) {
  const payload = { ...score, resources: [interchangeResource],
    interchange: { profileVersion: "1.0.0", id: "map", sources: [entry], bindings: [], fragments: [], conversions: [] } };
  check("core", payload, true, label);
  const member = encode(payload).copyBytes();
  if (code === null)
    assert.deepEqual(inspectNativeCoreCandidate(member, limits.maxExpandedBytes).original.copyBytes(), member);
  else
    assert.throws(() => inspectNativeCoreCandidate(member, limits.maxExpandedBytes), error => error.diagnostic?.code === code);
  checkPythonCandidate(member, code ?? wire.score.version, label, true, true);
}
console.log("Checked standalone candidate Interchange resource and digest validation.");
const inspection = await inspectNativeOstfpCandidate(validPackage.copyBytes(), limits);
assert.equal(inspection.score.version, wire.score.version);
assert.deepEqual(inspection.readMember(asset.path).copyBytes(), new Uint8Array(assetBytes));
const productionVersionPointer = `/documents/${packageManifest.documents.findIndex(row => row.role === "productionSession")}/version`;
for (const [label, descriptorChange, payload, manifestValid, payloadValid, pointer] of [
  ["baseline Production descriptor version", { version: transitions.productionSession.baselineVersion },
    production, false, true, productionVersionPointer],
  ["draft Production descriptor version", { version: target.productionSession.version },
    production, false, true, productionVersionPointer],
  ["draft Production payload version", {}, { ...production, profileVersion: target.productionSession.version },
    true, false, "/profileVersion"],
  ["draft Production Score pin", {}, { ...production, score: { ...scorePin, formatVersion: target.score.version } },
    true, false, "/score/formatVersion"],
]) {
  const declaration = { ...packageManifest, documents: packageManifest.documents.map(row =>
    row.role === "productionSession" ? { ...row, ...descriptorChange, sha256: jsonHash(payload) } : row) };
  check("ostfp-manifest", declaration, manifestValid, label);
  check("production", payload, payloadValid, label);
  const archive = packageBytes(declaration, payload, expression).copyBytes();
  const expected = { code: "SDK.INVALID_MANIFEST", pointer, documentId: productionDescriptor.id,
    memberPath: manifestValid ? productionDescriptor.path : "manifest.json" };
  await assert.rejects(inspectNativeOstfpCandidate(archive, limits), error => {
    assert.deepEqual({ code: error.diagnostic?.code, pointer: error.pointer,
      memberPath: error.memberPath, documentId: error.documentId }, expected, label);
    return true;
  }, label);
  checkPythonCandidate(archive, expected, label);
}
console.log("Checked Production descriptor, payload and Score wire version diagnostics with valid digests.");
for (const [role, schemaName] of [["productionSession", "production"], ["expression", "expression"], ["dsp", "portable-dsp"]]) {
  await checkCompanionPayloadRejection(inspection, limits, role, schemaName, { profileVersion: target[role].version });
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate
original = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=16)
project = inspect_native_ostfp_candidate(original, limits)
assert project.original.copy_bytes() == original
assert project.score.version == "6.0.0"
assert project.read_member(sys.argv[2]).identify().sha256 == sys.argv[3]
path, kind, resource_id = sys.argv[4:7]
assert project.resolve_resource(path, kind, resource_id).identify().sha256 == sys.argv[3]
for wrong_owner in (sys.argv[7], path.upper()):
    try:
        project.resolve_resource(wrong_owner, kind, resource_id)
    except SdkError:
        pass
    else:
        raise AssertionError("wrong document owner resolved")
`, pythonSource, asset.path, asset.sha256, binding.documentPath, binding.resourceKind, binding.resourceId, productionDescriptor.path],
  { input: Buffer.from(validPackage.copyBytes()), encoding: "utf8" });
  if (result.error) throw result.error;
  assert.equal(result.status, 0, result.stderr);
}
assert.deepEqual(inspection.resolveResource(binding.documentPath, binding.resourceKind, binding.resourceId).copyBytes(),
  new Uint8Array(assetBytes));
for (const path of [productionDescriptor.path, binding.documentPath.toUpperCase()]) {
  assert.throws(() => inspection.resolveResource(path, binding.resourceKind, binding.resourceId), { name: "SdkError" });
}
for (const [label, bindings] of [
  ["missing local resource", [{ ...binding, resourceId: "missing" }]],
  ["wrong document owner", [{ ...binding, documentPath: productionDescriptor.path }]],
  ["case-mismatched owner", [{ ...binding, documentPath: binding.documentPath.toUpperCase() }]],
  ["duplicate binding", [binding, binding]],
  ["missing package asset", [{ ...binding, assetId: "missing" }]],
]) {
  const archive = packageBytes({ ...packageManifest, bindings }, production, expression).copyBytes();
  await assert.rejects(inspectNativeOstfpCandidate(archive, limits), { name: "SdkError" }, label);
  checkPythonCandidate(archive, "rejected", label);
}
console.log("Rejected five invalid Expression binding tables in both candidate reader paths when enabled.");
const changedBytes = Buffer.from(assetBytes);
changedBytes[0] ^= 1;
const badAssetPackage = packageBytes(packageManifest, production, expression, changedBytes);
await assert.rejects(checkPackage(badAssetPackage), /ZIP asset digest/u);
await assert.rejects(inspectNativeOstfpCandidate(badAssetPackage.copyBytes(), limits), /SHA-256/u);
await assert.rejects(checkPackage(packageBytes({ ...packageManifest, bindings: [{ ...binding, resourceId: "missing" }] },
  production, expression)), /Expression resource binding ID/u);
await assert.rejects(checkPackage(packageBytes({ ...packageManifest, bindings: [{
  ...binding, documentPath: productionDescriptor.path,
}] }, production, expression)), /Expression resource binding owner/u);
await assert.rejects(checkPackage(packageBytes(packageManifest, { ...production, notes: "edited" }, expression)),
  /ZIP member digest: productionSession/u);
for (const [staleExpression, diagnostic] of [
  [{ ...expression, productionSha256: "0".repeat(64) }, /Production pin: expression/u],
  [{ ...expression, score: { ...scorePin, sha256: "0".repeat(64) } }, /Score pin: expression/u],
]) {
  const staleManifest = { ...packageManifest, documents: packageManifest.documents.map(entry =>
    entry.role === "expression" ? { ...entry, sha256: jsonHash(staleExpression) } : entry) };
  await assert.rejects(checkPackage(packageBytes(staleManifest, production, staleExpression)), diagnostic);
}
console.log(`Compiled ${names.length} schemas under local and proposed public IDs and checked candidate payload versions.`);
console.log("Checked candidate OSTFP member digests and rejected stale Score and Production references.");
console.log("Checked candidate Expression asset resolution and rejected changed bytes and unknown resource IDs.");

const sharedCoreResource = { id: resource.id, kind: "other", uri: asset.path, sha256: asset.sha256 };
const sharedScore = { ...score, resources: [...score.resources, sharedCoreResource] };
const sharedPin = { ...scorePin, sha256: jsonHash(sharedScore) };
const sharedProduction = { ...production, score: sharedPin };
const sharedExpression = { ...expression, score: sharedPin, productionSha256: jsonHash(sharedProduction) };
const sharedDsp = { ...dsp, score: sharedPin, productionSha256: jsonHash(sharedProduction) };
const sharedBindings = [binding, { documentPath: manifest.score.path, resourceKind: "coreResource",
  resourceId: resource.id, assetId: asset.id }];
const sharedManifest = { ...packageManifest, score: { ...manifest.score, sha256: sharedPin.sha256 },
  bindings: sharedBindings, documents: [
    { ...productionDescriptor, sha256: jsonHash(sharedProduction) },
    { ...expressionDescriptor, sha256: jsonHash(sharedExpression) },
    { ...dspDescriptor, sha256: jsonHash(sharedDsp) },
  ] };
const sharedArchive = writeStoredOstfp(manifest.score.path, mime, encode(sharedManifest), encode(sharedScore), [
  [productionDescriptor.path, encode(sharedProduction)], [expressionDescriptor.path, encode(sharedExpression)],
  [dspDescriptor.path, encode(sharedDsp)], [asset.path, capture(assetBytes)],
], limits).copyBytes();
const opaqueHostData = { fixtureEntries: [{ name: "Fixture", enabled: false, state: "opaque" }] };
const withHostExtension = { ...production,
  hostExtensions: [{ namespace: "org.example.host", version: "1.0", data: opaqueHostData }] };
check("production", withHostExtension, true, "Candidate Production opaque host extension");
check("production", { ...withHostExtension, hostExtensions: [{ namespace: "invalid", data: opaqueHostData }] },
  false, "Candidate Production invalid host extension namespace");
const hostProductionDigest = jsonHash(withHostExtension);
const hostExpression = { ...expression, productionSha256: hostProductionDigest };
const hostDsp = { ...dsp, productionSha256: hostProductionDigest };
const hostManifest = { ...packageManifest, documents: [
  { ...productionDescriptor, sha256: hostProductionDigest },
  { ...expressionDescriptor, sha256: jsonHash(hostExpression) },
  { ...dspDescriptor, sha256: jsonHash(hostDsp) },
] };
const hostPackage = writeStoredOstfp(manifest.score.path, mime, encode(hostManifest), encode(score), [
  [productionDescriptor.path, encode(withHostExtension)], [expressionDescriptor.path, encode(hostExpression)],
  [dspDescriptor.path, encode(hostDsp)], [asset.path, capture(assetBytes)],
], limits);
await checkPackage(hostPackage);
const hostExtension = await inspectOstfpProductionHostExtension(hostPackage.copyBytes(), limits,
  "org.example.host", "1.0", { candidate: true });
assert.deepEqual(hostExtension.data, opaqueHostData);
assert.deepEqual(hostExtension.production.copyBytes(), encode(withHostExtension).copyBytes());
assert.deepEqual(hostExtension.original.copyBytes(), hostPackage.copyBytes());
await assert.rejects(projectCandidateOstfpToBaseline(hostPackage.copyBytes(), limits), /host extensions require separate projection review/u);
await assert.rejects(replaceCandidateProductionHostExtension(hostPackage.copyBytes(), await hostPackage.identify(),
  limits, "org.example.host", "1.0", Buffer.from('{"fixtureEntries":[]}')),
  error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /Production dependencies/u.test(error.message));
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import json
import sys

sys.path.insert(0, sys.argv[1])
from ostf_sdk import (OstfpLimits, SdkError, inspect_ostfp_production_host_extension,
                      project_candidate_ostfp_to_baseline, replace_candidate_production_host_extension)

source = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=int(sys.argv[2]), max_expanded_bytes=int(sys.argv[3]), max_members=int(sys.argv[4]))
result = inspect_ostfp_production_host_extension(source, limits, "org.example.host", "1.0", candidate=True)
assert result.data == json.loads(sys.argv[5])
assert result.original.copy_bytes() == source
assert result.production.identify().sha256 == sys.argv[6]
try:
    project_candidate_ostfp_to_baseline(source, limits)
except SdkError as error:
    assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    assert "host extensions require separate projection review" in str(error)
else:
    raise AssertionError("Projection accepted an unreviewed host extension")
try:
    replace_candidate_production_host_extension(source, result.original.identify(), limits,
                                                "org.example.host", "1.0", b'{"fixtureEntries":[]}')
except SdkError as error:
    assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    assert "Production dependencies" in str(error)
else:
    raise AssertionError("Host extension edit accepted dependent Production pins")
`, pythonSource, String(limits.maxArchiveBytes), String(limits.maxExpandedBytes), String(limits.maxMembers),
  JSON.stringify(opaqueHostData), hostProductionDigest], { input: Buffer.from(hostPackage.copyBytes()), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log("Verified candidate Production host extension schema, opaque read, projection review, and dependent edit rejection.");

await assert.rejects(projectCandidateCoreToBaseline(encode(sharedScore).copyBytes(), limits.maxExpandedBytes),
  /standalone-resource-unverified/u);
const sharedEdit = await replaceCandidateScoreTitle(sharedArchive, limits, "Shared vocabulary");
const sharedProjection = await projectCandidateOstfpToBaseline(sharedEdit.output.copyBytes(), limits);
for (const project of [await inspectNativeOstfpCandidate(sharedArchive, limits),
  await inspectNativeOstfpCandidate(sharedEdit.output.copyBytes(), limits), sharedProjection.inspection]) {
  for (const { documentPath, resourceKind, resourceId } of sharedBindings) {
    assert.deepEqual(project.resolveResource(documentPath, resourceKind, resourceId).copyBytes(), new Uint8Array(assetBytes));
  }
  assert.deepEqual(JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes())).bindings, sharedBindings);
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import json
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, inspect_native_ostfp_candidate, replace_candidate_score_title, project_candidate_ostfp_to_baseline
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=16)
source = sys.stdin.buffer.read()
edit = replace_candidate_score_title(source, limits, "Shared vocabulary")["output"].copy_bytes()
projection = project_candidate_ostfp_to_baseline(edit, limits)
for project in (inspect_native_ostfp_candidate(source, limits), inspect_native_ostfp_candidate(edit, limits), projection.inspection):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    assert len(manifest["bindings"]) == 2
    assert len(manifest["assets"]) == 1
    for binding in manifest["bindings"]:
        resolved = project.resolve_resource(binding["documentPath"], binding["resourceKind"], binding["resourceId"])
        assert resolved.identify().sha256 == sys.argv[2]
print(projection.output_identity.sha256)
`, pythonSource, asset.sha256], { input: Buffer.from(sharedArchive), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
  assert.equal(result.stdout.trim(), sharedProjection.outputIdentity.sha256);
}
console.log("Preserved shared Core and Expression asset bindings through candidate edit and 5.4 projection.");

const foreignHistory = validPackage.copyBytes();
const foreignEntry = { id: "source", path: "history/foreign.ostfp", kind: "project",
  formatVersion: registry.baseline.manifest.packageVersion, sha256: hash(foreignHistory), byteLength: foreignHistory.length };
const foreignDeclaration = { ...manifest, history: [foreignEntry], migration: { sourceHistoryId: foreignEntry.id } };
const foreignArchive = writeStoredOstfp(manifest.score.path, mime, encode(foreignDeclaration), encode(score),
  [[foreignEntry.path, capture(foreignHistory)]], limits).copyBytes();
for (const [label, declaration] of [
  ["Incorrect history digest", { ...foreignDeclaration, history: [{ ...foreignEntry, sha256: "0".repeat(64) }] }],
  ["Incorrect history length", { ...foreignDeclaration, history: [{ ...foreignEntry, byteLength: foreignHistory.length + 1 }] }],
  ["Missing migration source ID", { ...foreignDeclaration, migration: { sourceHistoryId: "absent" } }],
]) {
  check("ostfp-manifest", declaration, true, label);
  const malformed = writeStoredOstfp(manifest.score.path, mime, encode(declaration), encode(score),
    [[foreignEntry.path, capture(foreignHistory)]], limits).copyBytes();
  await assert.rejects(inspectNativeOstfpCandidate(malformed, limits),
    error => error.diagnostic?.code === "SDK.INVALID_MANIFEST", label);
  checkPythonCandidate(malformed, "rejected", label);
}
console.log("Rejected three inconsistent history descriptors before opening any nested ZIP.");
const aliasHistory = { ...foreignEntry, id: "other", path: foreignEntry.path.toUpperCase() };
const duplicateId = { ...foreignEntry, path: "history/second.ostfp" };
for (const [label, declaration, members] of [
  ["History aliases another history path", { ...foreignDeclaration, history: [foreignEntry, aliasHistory] },
    [[foreignEntry.path, capture(foreignHistory)]]],
  ["History ID repeats across distinct members", { ...foreignDeclaration, history: [foreignEntry, duplicateId] },
    [[foreignEntry.path, capture(foreignHistory)], [duplicateId.path, capture(foreignHistory)]]],
  ["History aliases the active Score path", { ...foreignDeclaration, history: [{ ...foreignEntry,
    path: manifest.score.path.toUpperCase(), sha256: jsonHash(score), byteLength: encode(score).byteLength }] }, []],
  ["History aliases the reserved mimetype path", { ...foreignDeclaration, history: [{ ...foreignEntry,
    path: "MIMETYPE", sha256: hash(mime.copyBytes()), byteLength: mime.byteLength }] }, []],
]) {
  check("ostfp-manifest", declaration, true, label);
  const malformed = writeStoredOstfp(manifest.score.path, mime, encode(declaration), encode(score), members, limits).copyBytes();
  await assert.rejects(inspectNativeOstfpCandidate(malformed, limits),
    error => error.diagnostic?.code === "SDK.INVALID_MANIFEST", label);
  checkPythonCandidate(malformed, "rejected", label);
}
console.log("Rejected candidate history ID and path collisions.");
const preservedHistory = await inspectNativeOstfpCandidate(foreignArchive, limits);
const inventory = await inspectOstfpHostInventory(preservedHistory);
assert.deepEqual(inventory.history, { sourceHistoryId: foreignEntry.id, entries: [foreignEntry] });
assert.equal(inventory.assets.length, 0);
assert.deepEqual(preservedHistory.readMember(foreignEntry.path).copyBytes(), foreignHistory);
await assert.rejects(restoreCandidateMigrationSource(foreignArchive, limits, limits),
  error => error.diagnostic?.code === "SDK.INVALID_MANIFEST");
const withoutForeignHistory = await projectCandidateOstfpToBaseline(foreignArchive, limits);
assert.deepEqual(withoutForeignHistory.omittedHistoryIds, [foreignEntry.id]);
assert.ok(!withoutForeignHistory.inspection.memberPaths.includes(foreignEntry.path));
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate, inspect_ostfp_host_inventory, project_candidate_ostfp_to_baseline, restore_candidate_migration_source
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=16)
source = sys.stdin.buffer.read()
candidate = inspect_native_ostfp_candidate(source, limits)
import json
assert inspect_ostfp_host_inventory(candidate)["history"] == json.loads(sys.argv[3])
assert candidate.read_member("history/foreign.ostfp").identify().sha256 == sys.argv[2]
try:
    restore_candidate_migration_source(source, limits, limits)
except SdkError as error:
    assert error.diagnostic.code == "SDK.INVALID_MANIFEST"
else:
    raise AssertionError("Mislabeled historical ZIP restored")
projected = project_candidate_ostfp_to_baseline(source, limits)
assert projected.omitted_history_ids == ("source",)
assert "history/foreign.ostfp" not in projected.inspection.member_paths
`, pythonSource, foreignEntry.sha256, JSON.stringify(inventory.history)], { input: Buffer.from(foreignArchive), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log("Checked deferred history version validation in the candidate reader, restoration and projection.");
const candidateHistoryEntry = { ...foreignEntry, formatVersion: wire.manifest.packageVersion };
const appendedSnapshot = await appendCandidateHistorySnapshot(foreignHistory, limits, "checkpoint", "history/checkpoint.ostfp");
const openedCheckpoint = await inspectNativeOstfpCandidate(appendedSnapshot.output.copyBytes(), limits);
assert.deepEqual(openedCheckpoint.readMember("history/checkpoint.ostfp").copyBytes(), foreignHistory);
assert.deepEqual(openedCheckpoint.score.original.copyBytes(), inspection.score.original.copyBytes());
for (const path of inspection.memberPaths.filter(path => path !== "manifest.json"))
  assert.deepEqual(openedCheckpoint.readMember(path).copyBytes(), inspection.readMember(path).copyBytes());
const secondCheckpoint = await appendCandidateHistorySnapshot(appendedSnapshot.output.copyBytes(), limits, "second", "history/second.ostfp");
assert.deepEqual((await restoreCandidateHistorySnapshot(secondCheckpoint.output.copyBytes(), limits, "checkpoint", limits)).output.copyBytes(), foreignHistory);
await assert.rejects(appendCandidateHistorySnapshot(appendedSnapshot.output.copyBytes(), limits, "checkpoint", "history/duplicate.ostfp"),
  error => error.diagnostic?.code === "SDK.INVALID_MANIFEST");
console.log("Appended candidate checkpoints without changing existing member bytes.");

const candidateSnapshotContainer = writeStoredOstfp(manifest.score.path, mime,
  encode({ ...manifest, history: [candidateHistoryEntry] }), encode(score),
  [[candidateHistoryEntry.path, capture(foreignHistory)]], limits).copyBytes();
const restoredCandidateSnapshot = await restoreCandidateHistorySnapshot(candidateSnapshotContainer, limits, candidateHistoryEntry.id, limits);
assert.deepEqual(restoredCandidateSnapshot.output.copyBytes(), foreignHistory);
assert.equal(restoredCandidateSnapshot.outputIdentity.sha256, candidateHistoryEntry.sha256);
await assert.rejects(restoreCandidateHistorySnapshot(foreignArchive, limits, foreignEntry.id, limits),
  error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
await assert.rejects(restoreCandidateHistorySnapshot(candidateSnapshotContainer, limits, candidateHistoryEntry.id,
  { ...limits, maxArchiveBytes: foreignHistory.length - 1 }), error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, append_candidate_history_snapshot, restore_candidate_history_snapshot
outer = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=16)
size = int(sys.argv[3])
source = sys.stdin.buffer.read()
restored = restore_candidate_history_snapshot(source, outer, "source", outer)
assert restored.original.copy_bytes() == source
assert restored.output.identify().sha256 == sys.argv[2]
appended = append_candidate_history_snapshot(restored.output.copy_bytes(), outer, "checkpoint", "history/checkpoint.ostfp")
again = restore_candidate_history_snapshot(appended.output.copy_bytes(), outer, "checkpoint", outer)
assert again.output.copy_bytes() == restored.output.copy_bytes()
try:
    restore_candidate_history_snapshot(source, outer, "source",
        OstfpLimits(max_archive_bytes=size - 1, max_expanded_bytes=2000000, max_members=16))
except SdkError as error:
    assert error.diagnostic.code == "SDK.RESOURCE_LIMIT"
else:
    raise AssertionError("Historical archive exceeded its independent limit")
`, pythonSource, candidateHistoryEntry.sha256,
    String(foreignHistory.length)], { input: Buffer.from(candidateSnapshotContainer), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log("Restored a selected candidate history snapshot under independent nested limits.");


const opaqueBytes = Buffer.from([0, 255, 130, 10]);
const opaqueAsset = { id: "opaque-asset", path: "assets/opaque.bin", purpose: "other",
  sha256: hash(opaqueBytes), sizeBytes: opaqueBytes.length, mediaType: "application/octet-stream" };
const opaqueMembers = [[opaqueAsset.path, capture(opaqueBytes)]];
const { extensionMember } = await readRepositoryJson("sdk/fixtures/tool-velocity-core-cases.json");
const opaqueScore = Buffer.from(`{${extensionMember}${JSON.stringify(score).slice(1)}`);
check("core", JSON.parse(opaqueScore), true, "Candidate Core with an opaque extension");
const opaqueManifest = { ...manifest, score: { ...manifest.score, sha256: hash(opaqueScore) }, assets: [opaqueAsset] };
const opaqueCandidate = writeStoredOstfp(manifest.score.path, mime, encode(opaqueManifest), capture(opaqueScore), opaqueMembers, limits);
const dependentScore = JSON.parse(opaqueScore);
const dependentExtension = dependentScore.extensions["org.example.annotation"];
dependentExtension.status = "current";
dependentExtension.dependencies.scope = "document";
check("core", dependentScore, true, "Candidate Core with current document-dependent extension");
const dependentBytes = encode(dependentScore);
const dependentManifest = { ...opaqueManifest, score: { ...opaqueManifest.score, sha256: (await dependentBytes.identify()).sha256 } };
const dependentCandidate = writeStoredOstfp(manifest.score.path, mime, encode(dependentManifest), dependentBytes, opaqueMembers, limits);
await assert.rejects(setCandidateScoreSubtitle(dependentCandidate.copyBytes(), limits, "Needs review"), /document-dependent Core extension/u);
await assert.rejects(setCandidateCoreSubtitle(dependentBytes.copyBytes(), await dependentBytes.identify(),
  "Needs review", limits.maxExpandedBytes), /document-dependent Core extension/u);
const unchangedDependent = await replaceCandidateScoreTitle(dependentCandidate.copyBytes(), limits, dependentScore.song.title);
assert.deepEqual(unchangedDependent.output.copyBytes(), dependentCandidate.copyBytes());
const trackDependencies = { scope: "objects", refs: [{ type: "track", id: score.tracks[0].id }] };
const trackExtension = extensionMember.replace('"unverified"', '"current"')
  .replace('{ "scope": "none" }', JSON.stringify(trackDependencies));
assert.notEqual(trackExtension, extensionMember);
const trackScore = Buffer.from(`{${trackExtension}${JSON.stringify(score).slice(1)}`);
assert.deepEqual(JSON.parse(trackScore).extensions["org.example.annotation"].dependencies, trackDependencies);
check("core", JSON.parse(trackScore), true, "Candidate Core with current Track dependency");
const trackManifest = { ...opaqueManifest, score: { ...opaqueManifest.score, sha256: hash(trackScore) } };
const trackCandidate = writeStoredOstfp(manifest.score.path, mime, encode(trackManifest), capture(trackScore), opaqueMembers, limits);
const trackEdit = await setCandidateScoreSubtitle(trackCandidate.copyBytes(), limits, "Track unchanged");
const trackResult = await inspectNativeOstfpCandidate(trackEdit.output.copyBytes(), limits);
const trackCoreEdit = await setCandidateCoreSubtitle(trackScore, await capture(trackScore).identify(), "Track unchanged", limits.maxExpandedBytes);
assert.deepEqual(trackCoreEdit.copyBytes(), trackResult.score.original.copyBytes());
assert.ok(Buffer.from(trackResult.score.original.copyBytes()).includes(Buffer.from(trackExtension)));
assert.deepEqual(JSON.parse(Buffer.from(trackResult.score.original.copyBytes())).tracks, score.tracks);
const undeclaredCandidate = writeStoredOstfp(manifest.score.path, mime, encode(manifest), encode(score), opaqueMembers, limits);
await assert.rejects(inspectNativeOstfpCandidate(undeclaredCandidate.copyBytes(), limits), /Undeclared ZIP member/u);
checkPythonCandidate(undeclaredCandidate.copyBytes(), "rejected", "Undeclared opaque member");
const opaqueEdit = await replaceCandidateScoreTitle(opaqueCandidate.copyBytes(), limits, "Opaque asset preservation");
const opaqueBaseline = await projectCandidateOstfpToBaseline(opaqueEdit.output.copyBytes(), limits);
for (const project of [await inspectNativeOstfpCandidate(opaqueEdit.output.copyBytes(), limits), opaqueBaseline.inspection]) {
  const declaration = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  assert.deepEqual(declaration.assets, [opaqueAsset]);
  assert.deepEqual(declaration.bindings, []);
  assert.deepEqual(Buffer.from(project.readMember(opaqueAsset.path).copyBytes()), opaqueBytes);
  assert.ok(Buffer.from(project.score.original.copyBytes()).includes(Buffer.from(extensionMember)));
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import base64
import json
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate, replace_candidate_score_title, project_candidate_ostfp_to_baseline, set_candidate_core_subtitle, set_candidate_score_subtitle
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=16)
edit = replace_candidate_score_title(sys.stdin.buffer.read(), limits, "Opaque asset preservation")["output"].copy_bytes()
baseline = project_candidate_ostfp_to_baseline(edit, limits)
for project in (inspect_native_ostfp_candidate(edit, limits), baseline.inspection):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    assert len(manifest["assets"]) == 1
    assert not manifest["bindings"]
    assert project.read_member("assets/opaque.bin").copy_bytes() == bytes([0, 255, 130, 10])
    assert sys.argv[2].encode("utf-8") in project.score.original.copy_bytes()
dependent = base64.b64decode(sys.argv[3])
score = inspect_native_ostfp_candidate(dependent, limits).score
assert replace_candidate_score_title(dependent, limits, score.title)["output"].copy_bytes() == dependent
for change in (
    lambda: set_candidate_score_subtitle(dependent, limits, "Needs review"),
    lambda: set_candidate_core_subtitle(score.original.copy_bytes(), score.original.identify(), "Needs review", limits.max_expanded_bytes),
):
    try:
        change()
    except SdkError as error:
        assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
        assert "document-dependent Core extension" in error.diagnostic.message
    else:
        raise AssertionError("A current document dependency requires review")
track = base64.b64decode(sys.argv[4])
original_score = inspect_native_ostfp_candidate(track, limits).score.original
edited = set_candidate_score_subtitle(track, limits, "Track unchanged")["output"]
edited_score = inspect_native_ostfp_candidate(edited.copy_bytes(), limits).score.original
assert set_candidate_core_subtitle(original_score.copy_bytes(), original_score.identify(), "Track unchanged", limits.max_expanded_bytes).copy_bytes() == edited_score.copy_bytes()
assert sys.argv[5].encode("utf-8") in edited_score.copy_bytes()
assert json.loads(original_score.copy_bytes())["tracks"] == json.loads(edited_score.copy_bytes())["tracks"]
assert edited.identify().sha256 == sys.argv[6]
print(baseline.output_identity.sha256)
`, pythonSource, extensionMember, Buffer.from(dependentCandidate.copyBytes()).toString("base64"),
  Buffer.from(trackCandidate.copyBytes()).toString("base64"), trackExtension, (await trackEdit.output.identify()).sha256],
  { input: Buffer.from(opaqueCandidate.copyBytes()), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
  assert.equal(result.stdout.trim(), opaqueBaseline.outputIdentity.sha256);
}
console.log("Preserved an opaque Core extension and declared unbound asset bytes; rejected an undeclared member.");
console.log("Checked metadata edits with document-wide and Track-scoped Core extension dependencies.");

const externalAssets = ["pinned", "unpinned"].map(id => ({
  id, uri: `https://example.invalid/${id}`, purpose: "other", onMissing: "warn", authorizationRequired: true,
  ...(id === "pinned" ? { sha256: hash(opaqueBytes) } : {}),
}));
const externalCandidate = writeStoredOstfp(manifest.score.path, mime, encode({ ...opaqueManifest, externalAssets }),
  capture(opaqueScore), opaqueMembers, limits);
const externalProject = await inspectNativeOstfpCandidate(externalCandidate.copyBytes(), limits);
const externalBaseline = (await projectCandidateOstfpToBaseline(externalCandidate.copyBytes(), limits)).inspection;
assert.equal(externalBaseline.score.version, "5.4.0");
for (const project of [externalProject, externalBaseline]) {
  const source = Buffer.from(opaqueBytes);
  const supplied = await inspectSuppliedOstfpExternalAsset(project, "pinned", source, 16);
  source.fill(0);
  assert.deepEqual(supplied.archiveIdentity, await project.original.identify());
  assert.equal(supplied.identity.sha256, supplied.declaredSha256);
  assert.deepEqual(Buffer.from(supplied.bytes.copyBytes()), opaqueBytes);
  assert.equal((await inspectSuppliedOstfpExternalAsset(project, "unpinned", opaqueBytes, 16)).declaredSha256, null);
  for (const [id, bytes, cap, code] of [
    ["pinned", new Uint8Array([1]), 16, "SDK.STALE_ARTIFACT"],
    ["opaque-asset", opaqueBytes, 16, "SDK.UNRESOLVED_RESOURCE"],
    ["pinned", opaqueBytes, 1, "SDK.RESOURCE_LIMIT"],
  ]) {
    await assert.rejects(inspectSuppliedOstfpExternalAsset(project, id, bytes, cap),
      error => error.diagnostic.code === code);
  }
  assert.deepEqual(project.unresolvedExternalAssetIds, ["pinned", "unpinned"]);
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate, inspect_supplied_ostfp_external_asset, project_candidate_ostfp_to_baseline
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=16)
archive = sys.stdin.buffer.read()
candidate = inspect_native_ostfp_candidate(archive, limits)
baseline = project_candidate_ostfp_to_baseline(archive, limits).inspection
assert baseline.score.version == "5.4.0"
assert baseline.original.identify().sha256 == sys.argv[2]
original = bytes([0, 255, 130, 10])
for project in (candidate, baseline):
    source = bytearray(original)
    supplied = inspect_supplied_ostfp_external_asset(project, "pinned", source, 16)
    source[:] = bytes(len(source))
    assert supplied["archiveIdentity"] == project.original.identify().as_dict()
    assert supplied["identity"]["sha256"] == supplied["declaredSha256"]
    assert supplied["bytes"].copy_bytes() == original
    assert inspect_supplied_ostfp_external_asset(project, "unpinned", original, 16)["declaredSha256"] is None
    for asset, data, cap, code in (
        ("pinned", b"x", 16, "SDK.STALE_ARTIFACT"),
        ("opaque-asset", original, 16, "SDK.UNRESOLVED_RESOURCE"),
        ("pinned", original, 1, "SDK.RESOURCE_LIMIT"),
    ):
        try:
            inspect_supplied_ostfp_external_asset(project, asset, data, cap)
        except SdkError as error:
            assert error.diagnostic.code == code
        else:
            raise AssertionError(code)
    assert project.unresolved_external_asset_ids == ("pinned", "unpinned")
`, pythonSource, (await externalBaseline.original.identify()).sha256],
  { input: Buffer.from(externalCandidate.copyBytes()), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log("Checked bounded host-supplied external bytes for candidate and 5.4 packages without resolving saved bindings.");

const exampleDirectory = await mkdtemp(join(tmpdir(), "ostf-external-host-"));
try {
  const assetFile = join(exampleDirectory, "acquired.bin");
  await writeFile(assetFile, opaqueBytes);
  const example = fileURLToPath(new URL("../examples/sdk/check_host_external_asset.mjs", import.meta.url));
  const candidateSha256 = (await externalProject.original.identify()).sha256;
  for (const [format, project] of [["candidate", externalProject], ["baseline", externalBaseline]]) {
    const path = join(exampleDirectory, `${format}.ostfp`);
    await writeFile(path, project.original.copyBytes());
    const identity = await project.original.identify();
    const run = digest => spawnSync(process.execPath, [example, format, path, digest, "pinned", assetFile,
      fileURLToPath(npmEntry("index.js"))], { encoding: "utf8", timeout: 30000 });
    const good = run(identity.sha256);
    assert.equal(good.status, 0, good.error?.message ?? good.stderr);
    assert.deepEqual(JSON.parse(good.stdout), { archiveIdentity: identity, assetId: "pinned",
      identity: { sha256: hash(opaqueBytes), byteLength: opaqueBytes.length }, declaredSha256: hash(opaqueBytes) });
    if (format === "baseline") {
      const stale = run(candidateSha256);
      assert.equal(stale.status, 1, stale.error?.message ?? stale.stderr);
      assert.equal(stale.stdout, "");
      assert.equal(JSON.parse(stale.stderr).code, "SDK.STALE_ARTIFACT");
    }
  }
} finally {
  for (const name of ["acquired.bin", "candidate.ostfp", "baseline.ostfp"]) {
    await unlink(join(exampleDirectory, name)).catch(error => { if (error.code !== "ENOENT") throw error; });
  }
  await rmdir(exampleDirectory);
}
console.log("Checked the external asset host example and rejected a stale archive identity.");

const migrationLimits = { ...limits, maxMembers: 100 };
async function checkDeclaredDocument(archive, path, expected) {
  const read = () => readOstfpDocumentBytes(archive, migrationLimits, path);
  if (typeof expected === "string") {
    await assert.rejects(read(), error => error.diagnostic?.code === expected);
  } else {
    const result = await read();
    assert.equal(result.scope, "declared-document-bytes");
    assert.equal(result.declaration.path, path);
    assert.equal(result.declaration.sha256, hash(expected));
    assert.deepEqual(Buffer.from(result.member.copyBytes()), Buffer.from(expected));
    assert.deepEqual(Buffer.from(result.original.copyBytes()), Buffer.from(archive));
  }
  if (python) {
    const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, read_ostfp_document_bytes
source = sys.stdin.buffer.read()
try:
    result = read_ostfp_document_bytes(source, OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100), sys.argv[2])
except SdkError as error:
    print(error.diagnostic.code)
else:
    assert result.scope == "declared-document-bytes"
    assert result.original.copy_bytes() == source
    assert result.declaration.path == sys.argv[2]
    assert result.declaration.sha256 == result.member.identify().sha256
    print(result.declaration.sha256)
`, pythonSource, path], { input: archive, encoding: "utf8" });
    assert.equal(result.status, 0, result.error?.message ?? result.stderr);
    assert.equal(result.stdout.trim(), typeof expected === "string" ? expected : hash(expected));
  }
}

for (const fixture of ["03-musical-expression", "04-portable-dsp", "05-dsp-fallback"]) {
  const baseline = await readFile(new URL(`../reference/ostf-5.4.0/examples/${fixture}.ostfp`, import.meta.url));
  const draft = await migrateOstfpToNativeDraft(baseline, migrationLimits);
  const candidate = await migrateDraftOstfpToCandidate(draft.output.copyBytes(), migrationLimits);
  assert.deepEqual(candidate.original.copyBytes(), draft.output.copyBytes());
  const candidateManifest = JSON.parse(Buffer.from(candidate.inspection.readMember("manifest.json").copyBytes()));
  check("ostfp-manifest", candidateManifest, true, "Migrated candidate Manifest");
  check("core", JSON.parse(Buffer.from(candidate.inspection.score.original.copyBytes())), true, "Migrated candidate Score");
  for (const { path } of [...candidateManifest.assets, ...candidateManifest.history]) {
    assert.deepEqual(candidate.inspection.readMember(path).copyBytes(), draft.inspection.readMember(path).copyBytes());
  }
  assert.ok(candidateManifest.history.length > 0);
  if (fixture !== "03-musical-expression") assert.ok(candidateManifest.assets.length > 0);
  const role = fixture === "03-musical-expression" ? "expression" : "dsp";
  const descriptor = candidateManifest.documents.find(row => row.role === role);
  const payload = JSON.parse(Buffer.from(candidate.inspection.readMember(descriptor.path).copyBytes()));
  if (role === "expression") {
    const reports = structuredClone(payload.reports);
    reports[0].basis = "implementation-report";
    reports[0].evidenceResourceIds = ["recorded-input"];
    check("expression", { ...payload, reports }, true, "Stored implementation report structure");
    check("expression", { ...payload, reports: [{ ...reports[0], basis: "measured-audio" }] },
      false, "Unknown Expression report basis");
    check("expression", { ...payload, reports: [{ ...reports[0], evidenceResourceIds: ["same", "same"] }] },
      false, "Evidence references within a report must be unique");
    await checkCompanionPayloadRejection(candidate.inspection, migrationLimits, role, "expression", { reports }, true);
  }
  if (fixture === "05-dsp-fallback") {
    const alternatives = structuredClone(payload.renderAlternatives);
    const alternative = alternatives[0];
    alternative.relationship = "approximation";
    alternative.basis = "author-declaration";
    await checkCompanionPayloadRejection(candidate.inspection, migrationLimits, role, "portable-dsp",
      { renderAlternatives: alternatives }, true);
    for (const fields of [{ relationship: "equivalent" }, { basis: "measured" }]) {
      check("portable-dsp", { ...payload, renderAlternatives: [{ ...alternative, ...fields }] },
        false, "DSP declaration cannot claim a measurement");
    }
    const fixed = await inspectOstfp(baseline, migrationLimits);
    const manifest = JSON.parse(Buffer.from(fixed.readMember("manifest.json").copyBytes()));
    const fixedDescriptor = manifest.documents.find(row => row.role === role);
    const fixedDsp = JSON.parse(Buffer.from(fixed.readMember(fixedDescriptor.path).copyBytes()));
    Object.assign(fixedDsp.renderAlternatives[0], { relationship: alternative.relationship, basis: alternative.basis });
    const changed = encode(fixedDsp);
    fixedDescriptor.sha256 = hash(changed.copyBytes());
    const reserved = new Set(["mimetype", "manifest.json", fixed.scorePath]);
    const members = fixed.memberPaths.filter(path => !reserved.has(path)).map(path =>
      [path, path === fixedDescriptor.path ? changed : fixed.readMember(path)]);
    const archive = writeStoredOstfp(fixed.scorePath, mime, encode(manifest), fixed.score.original, members, migrationLimits).copyBytes();
    const inspected = (await inspectOstfp(archive, migrationLimits)).storedRenderers.alternatives[0];
    assert.equal(inspected.relationship, "approximation");
    assert.equal(inspected.basis, "author-declaration");
    assert.deepEqual(inspected.savedRegionIds, fixed.storedRenderers.alternatives[0].savedRegionIds);
    if (python) {
      const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, inspect_ostfp
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
row = inspect_ostfp(sys.stdin.buffer.read(), limits).stored_renderers.alternatives[0]
assert (row.relationship, row.basis) == ("approximation", "author-declaration")
assert list(row.saved_region_ids) == sys.argv[2:]
`, pythonSource, ...inspected.savedRegionIds], { input: archive, encoding: "utf8" });
      assert.equal(result.status, 0, result.error?.message ?? result.stderr);
    }
  }
  const extensionOwner = fixture === "05-dsp-fallback" ? payload.graphs[0] : payload;
  const schemaName = role === "expression" ? role : "portable-dsp";
  extensionOwner.extensions = { example: { version: "1", data: {} } };
  check(schemaName, payload, false, "Extension namespace needs a reverse-DNS name");
  extensionOwner.extensions = { "org.example.music": { data: {} } };
  check(schemaName, payload, false, "An extension must declare its version");
  extensionOwner.extensions["org.example.music"] = { version: "1", data: { noteIds: ["opaque-id"], gain: 0 } };
  check(schemaName, payload, true, "Candidate inherits namespaced extension payloads");
  const data = capture(Buffer.from(JSON.stringify(payload, null, 2) + "\r\n"));
  const view = candidate.inspection;
  const reserved = new Set(["mimetype", "manifest.json", view.scorePath]);
  const members = view.memberPaths.filter(path => !reserved.has(path)).map(path =>
    [path, path === descriptor.path ? data : view.readMember(path)]);
  const pack = declaration => writeStoredOstfp(view.scorePath, mime, encode(declaration), view.score.original,
    members, migrationLimits).copyBytes();
  await checkDeclaredDocument(pack(candidateManifest), descriptor.path, "SDK.INVALID_MANIFEST");
  descriptor.sha256 = hash(data.copyBytes());
  const withExtension = pack(candidateManifest);
  await checkDeclaredDocument(withExtension, descriptor.path, data.copyBytes());
  await assert.rejects(replaceCandidateScoreTitle(withExtension, migrationLimits, "Edited"),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
  checkPythonCandidate(withExtension, "SDK.UNSUPPORTED_FORMAT", "Semantic reader requires extension review",
    true, false, migrationLimits.maxMembers);
  if (role === "expression") {
    const scorePath = candidateManifest.score.path;
    const baselineMembers = await readZip(capture(baseline), migrationLimits);
    await checkDeclaredDocument(baseline, scorePath, baselineMembers.get(scorePath).copyBytes());
    await checkDeclaredDocument(draft.output.copyBytes(), scorePath, draft.inspection.score.original.copyBytes());
    await checkDeclaredDocument(withExtension, scorePath, view.score.original.copyBytes());
    await checkDeclaredDocument(withExtension, "", "SDK.INVALID_ARGUMENT");
    await checkDeclaredDocument(withExtension, "manifest.json", "SDK.UNRESOLVED_RESOURCE");
    await checkDeclaredDocument(pack({ ...candidateManifest, packageVersion: "1.4.0" }), scorePath, "SDK.UNSUPPORTED_FORMAT");
    const collision = { ...descriptor, path: descriptor.path.toUpperCase() };
    await checkDeclaredDocument(pack({ ...candidateManifest, documents: [...candidateManifest.documents, collision] }),
      descriptor.path, "SDK.INVALID_MANIFEST");
  }
  if (python) {
    const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, migrate_draft_ostfp_to_candidate
source = sys.stdin.buffer.read()
result = migrate_draft_ostfp_to_candidate(source, OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100))
assert result.original.copy_bytes() == source
print(result.output_identity.sha256)
  `, pythonSource],
    { input: Buffer.from(draft.output.copyBytes()), encoding: "utf8" });
    if (result.error) throw result.error;
    assert.equal(result.status, 0, result.stderr);
    assert.equal(result.stdout.trim(), candidate.outputIdentity.sha256, "Cross-SDK candidate ZIP bytes");
  }
  console.log(`Migrated ${fixture} through draft to candidate with exact asset and history bytes.`);
}

const expressionSource = await readFile(new URL("../reference/ostf-5.4.0/examples/03-musical-expression.ostfp", import.meta.url));
const expressionDraft = await migrateOstfpToNativeDraft(expressionSource, migrationLimits);
const generationDraft = await attachDraftPackageEvidence(expressionDraft.output.copyBytes(), migrationLimits,
  "generation", "generation", "generation.json", limits.maxExpandedBytes);
const evidenceDraft = await attachDraftPackageEvidence(generationDraft.copyBytes(), migrationLimits,
  "reproducibility", "claim", "claim.json", limits.maxExpandedBytes);
const migratedEvidence = await migrateDraftOstfpToCandidate(evidenceDraft.copyBytes(), migrationLimits);
const evidenceHistory = migratedEvidence.inspection.history.entries.find(row => row.id === "candidate-evidence-source");
assert.deepEqual(migratedEvidence.inspection.readMember(evidenceHistory.path).copyBytes(), evidenceDraft.copyBytes());
const generation = JSON.parse(Buffer.from(migratedEvidence.inspection.readMember("generation.json").copyBytes()));
const claim = JSON.parse(Buffer.from(migratedEvidence.inspection.readMember("claim.json").copyBytes()));
async function checkGenerationInput(bytes, id, expected, pin = null) {
  const inspect = () => inspectCandidateGenerationInput(bytes, migrationLimits, id, pin ?? undefined);
  if (typeof expected === "string") {
    await assert.rejects(inspect(), error => error.diagnostic?.code === expected);
  } else {
    const result = await inspect();
    assert.equal(result.scope, "candidate-generation-input");
    assert.equal(result.contextId, id);
    assert.equal(result.contextPath, "generation.json");
    assert.deepEqual(result.archiveIdentity, { byteLength: bytes.length, sha256: hash(bytes) });
    assert.deepEqual(result.contextIdentity, { byteLength: expected.length, sha256: hash(expected) });
    assert.deepEqual(Buffer.from(result.project.original.copyBytes()), Buffer.from(bytes));
    assert.deepEqual(Buffer.from(result.context.copyBytes()), Buffer.from(expected));
  }
  if (python) {
    const result = spawnSync(resolve(python), ["-I", "-c", `
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import ArtifactIdentity, OstfpLimits, SdkError, inspect_candidate_generation_input
source = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
pin = json.loads(sys.argv[3])
try:
    view = inspect_candidate_generation_input(source, limits, sys.argv[2], ArtifactIdentity(pin["sha256"], pin["byteLength"]) if pin else None)
except SdkError as error:
    print(error.diagnostic.code)
else:
    assert view.scope == "candidate-generation-input" and view.context_id == sys.argv[2]
    assert view.context_path == "generation.json" and view.project.original.copy_bytes() == source
    assert view.archive_identity == view.project.original.identify() and view.context_identity == view.context.identify()
    print(view.context_identity.sha256)
`, pythonSource, id, JSON.stringify(pin)], { input: bytes, encoding: "utf8" });
    assert.equal(result.status, 0, result.error?.message ?? result.stderr);
    assert.equal(result.stdout.trim(), typeof expected === "string" ? expected : hash(expected));
  }
}
const submitted = migratedEvidence.output.copyBytes();
const generationBytes = migratedEvidence.inspection.readMember("generation.json").copyBytes();
const submittedPin = await migratedEvidence.output.identify();
await checkGenerationInput(submitted, generation.id, generationBytes, submittedPin);
await checkGenerationInput(submitted, claim.id, "SDK.UNRESOLVED_RESOURCE");
await checkGenerationInput(submitted, "", "SDK.INVALID_ARGUMENT");
await checkGenerationInput(submitted, generation.id, "SDK.INVALID_ARGUMENT", { sha256: "short", byteLength: 1 });
await checkGenerationInput(evidenceDraft.copyBytes(), generation.id, "SDK.UNSUPPORTED_FORMAT");
{
  const view = migratedEvidence.inspection;
  const declaration = JSON.parse(Buffer.from(view.readMember("manifest.json").copyBytes()));
  const reserved = new Set(["mimetype", "manifest.json", view.scorePath]);
  const members = new Map(view.memberPaths.filter(path => !reserved.has(path)).map(path => [path, view.readMember(path)]));
  const pack = () => writeStoredOstfp(view.scorePath, mime, capture(Buffer.from(JSON.stringify(declaration) + "\n")),
    view.score.original, [...members], migrationLimits).copyBytes();
  const repacked = pack();
  assert.notEqual(hash(repacked), submittedPin.sha256);
  await checkGenerationInput(repacked, generation.id, generationBytes);
  await checkGenerationInput(repacked, generation.id, "SDK.STALE_ARTIFACT", submittedPin);
  declaration.externalAssets = externalAssets;
  for (const row of declaration.documents.filter(item => item.family === generation.profile)) {
    const body = JSON.parse(Buffer.from(members.get(row.path).copyBytes()));
    body.subject.externalAssets = externalAssets;
    const data = encode(body);
    members.set(row.path, data);
    row.sha256 = hash(data.copyBytes());
  }
  const openInput = pack();
  const external = await inspectNativeOstfpCandidate(openInput, migrationLimits);
  assert.deepEqual(external.unresolvedExternalAssetIds, externalAssets.map(asset => asset.id));
  await checkGenerationInput(openInput, generation.id, "SDK.UNRESOLVED_RESOURCE");
}
console.log("Verified candidate Generation input and exact archive freshness in enabled SDKs.");
check("package-evidence", generation, true, "Candidate Generation evidence");
check("package-evidence", claim, true, "Candidate Reproducibility evidence");
assert.deepEqual(generation.subject, claim.subject);
assert.equal(claim.assertion, "unknown");
assert.ok(generation.subject.documents.every(row => row.family !== generation.profile));
await assert.rejects(replaceCandidateScoreTitle(migratedEvidence.output.copyBytes(), migrationLimits, "Restricted edit"),
  error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
await assert.rejects(projectCandidateOstfpToBaseline(migratedEvidence.output.copyBytes(), migrationLimits),
  error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" &&
    error.message.includes("generation-subject-reissue-required at generation.json") &&
    error.message.includes("reproducibility-subject-reissue-required at claim.json"));
const evidenceView = migratedEvidence.inspection;
for (const role of ["generation", "reproducibility"]) {
  const draftVersion = target.authorableActiveCompanions.find(row => row.role === role).version;
  for (const profileVersion of [draftVersion, transitions[role].baselineVersion]) {
    await checkCompanionPayloadRejection(evidenceView, migrationLimits, role, "package-evidence", { profileVersion });
  }
}
await checkCompanionPayloadRejection(evidenceView, migrationLimits, "reproducibility", "package-evidence",
  { kind: "generation-context", assertion: undefined }, true);
console.log("Checked candidate evidence versions and role/kind mismatch with valid member digests.");
const evidencePaths = ["generation.json", "claim.json"];
const evidenceLimit = evidencePaths.reduce((total, path) => total + evidenceView.readMember(path).byteLength, 0);
const evidenceProjection = await projectCandidateOstfpToBaseline(migratedEvidence.output.copyBytes(), migrationLimits,
  { maxArchivedEvidenceBytes: evidenceLimit });
assert.deepEqual(evidenceProjection.original.copyBytes(), migratedEvidence.output.copyBytes());
assert.equal(evidenceProjection.archivedEvidence.extractedBytes, evidenceLimit);
assert.deepEqual(evidenceProjection.archivedEvidence.entries.map(entry => entry.blocker.path), evidencePaths);
for (const { blocker, bytes, identity } of evidenceProjection.archivedEvidence.entries) {
  assert.deepEqual(bytes.copyBytes(), evidenceView.readMember(blocker.path).copyBytes());
  assert.deepEqual(identity, await evidenceView.readMember(blocker.path).identify());
  assert.ok(!evidenceProjection.inspection.memberPaths.includes(blocker.path));
}
await assert.rejects(projectCandidateOstfpToBaseline(migratedEvidence.output.copyBytes(), migrationLimits,
  { maxArchivedEvidenceBytes: evidenceLimit - 1 }), error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
const evidenceManifest = JSON.parse(Buffer.from(evidenceView.readMember("manifest.json").copyBytes()));
const forgedGeneration = encode({ ...generation, subject: { ...generation.subject, title: "Changed subject" } });
const forgedDigest = (await forgedGeneration.identify()).sha256;
const forgedManifest = encode({ ...evidenceManifest, documents: evidenceManifest.documents.map(row =>
  row.role === "generation" ? { ...row, sha256: forgedDigest } : row) });
const evidenceReserved = new Set(["mimetype", "manifest.json", evidenceView.scorePath]);
const forgedArchive = writeStoredOstfp(evidenceView.scorePath, mime, forgedManifest, evidenceView.score.original,
  evidenceView.memberPaths.filter(path => !evidenceReserved.has(path))
    .map(path => [path, path === "generation.json" ? forgedGeneration : evidenceView.readMember(path)]), migrationLimits);
await assert.rejects(inspectNativeOstfpCandidate(forgedArchive.copyBytes(), migrationLimits),
  error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, migrate_draft_ostfp_to_candidate
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
print(migrate_draft_ostfp_to_candidate(sys.stdin.buffer.read(), limits).output_identity.sha256)
`, pythonSource], { input: Buffer.from(evidenceDraft.copyBytes()), encoding: "utf8" });
  if (result.error) throw result.error;
  assert.equal(result.status, 0, result.stderr);
  assert.equal(result.stdout.trim(), migratedEvidence.outputIdentity.sha256);
  const rejected = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
try:
    inspect_native_ostfp_candidate(sys.stdin.buffer.read(), limits)
except SdkError as error:
    assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
else:
    raise AssertionError("The candidate reader accepted stale evidence")
`, pythonSource], { input: Buffer.from(forgedArchive.copyBytes()), encoding: "utf8" });
  if (rejected.error) throw rejected.error;
  assert.equal(rejected.status, 0, rejected.stderr);
  const projected = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate, project_candidate_ostfp_to_baseline
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
source = sys.stdin.buffer.read()
cap = int(sys.argv[2])
original = inspect_native_ostfp_candidate(source, limits)
try:
    project_candidate_ostfp_to_baseline(source, limits)
except SdkError as error:
    assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    assert "generation-subject-reissue-required at generation.json" in str(error)
    assert "reproducibility-subject-reissue-required at claim.json" in str(error)
else:
    raise AssertionError("Projection accepted evidence without an explicit archival request")
result = project_candidate_ostfp_to_baseline(source, limits, max_archived_evidence_bytes=cap)
assert result.original.copy_bytes() == source
assert sum(entry.bytes.byte_length for entry in result.archived_evidence) == cap
for entry in result.archived_evidence:
    assert entry.bytes.copy_bytes() == original.read_member(entry.blocker.path).copy_bytes()
    assert entry.blocker.path not in result.inspection.member_paths
try:
    project_candidate_ostfp_to_baseline(source, limits, max_archived_evidence_bytes=cap-1)
except SdkError as error:
    assert error.diagnostic.code == "SDK.RESOURCE_LIMIT"
else:
    raise AssertionError("Archive byte limit was not enforced")
print(result.output_identity.sha256)
`, pythonSource, String(evidenceLimit)], { input: Buffer.from(migratedEvidence.output.copyBytes()), encoding: "utf8" });
  if (projected.error) throw projected.error;
  assert.equal(projected.status, 0, projected.stderr);
  assert.equal(projected.stdout.trim(), evidenceProjection.outputIdentity.sha256);
}
console.log("Reissued Generation and Reproducibility evidence and retained its exact bytes during explicit 5.4 projection.");
console.log("Checked both evidence projection blocker codes and member paths.");

const plannedScore = { ...core, version: target.score.version, document: { id: "song", revisionId: "r1" },
  performancePlans: [{ id: "plan", mode: "orderedFinite", defaultRealization: "fixed",
    visits: [{ id: "start", ordinal: 0, sourceRange: { start: 0, duration: 960 }, parts: [] }] }] };
const [lead, ...otherTracks] = core.tracks;
const roleScore = Buffer.from(JSON.stringify({
  ...core,
  tracks: [{ ...lead, role: "accompaniment", directions: [...(lead.directions ?? []), {
    id: "visit-role-source", type: "playingRole", start: 0, duration: 480, parameters: { role: "solo" },
  }] }, ...otherTracks],
  performancePlans: [{ id: "role-plan", mode: "orderedFinite", defaultRealization: "fixed", visits: [
    { id: "after", ordinal: 1, sourceRange: { start: 480, duration: 480 },
      parts: [{ trackId: lead.id, realization: "open", role: "support", replacesDirectionIds: [] }] },
    { id: "before", ordinal: 0, sourceRange: { start: 0, duration: 480 },
      parts: [{ trackId: lead.id, realization: "fixed", role: "support", replacesDirectionIds: ["visit-role-source"] }] },
    { id: "timed-role", ordinal: 2, sourceRange: { start: 0, duration: 480 }, parts: [] },
    { id: "default-role", ordinal: 3, sourceRange: { start: 480, duration: 480 }, parts: [] },
  ] }],
}, null, 2) + "\n");
const roleDraft = (await migrateCoreToNativeDraft(roleScore, limits.maxExpandedBytes)).output.copyBytes();
const roleCandidate = (await migrateDraftCoreToCandidate(roleDraft, limits.maxExpandedBytes)).output.copyBytes();
check("core", JSON.parse(Buffer.from(roleCandidate)), true, "Candidate Core with finite Visit role replacements");
assert.deepEqual(inspectScorePerformancePlanRoute(roleCandidate, limits.maxExpandedBytes, "role-plan"),
  inspectScorePerformancePlanRoute(roleScore, limits.maxExpandedBytes, "role-plan"));
const roleProjected = (await projectCandidateCoreToBaseline(roleCandidate, limits.maxExpandedBytes)).output.copyBytes();
assert.deepEqual(Buffer.from(roleProjected), roleScore);
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (migrate_core_to_native_draft, migrate_draft_core_to_candidate,
    project_candidate_core_to_baseline, inspect_score_performance_plan_route)
source = sys.stdin.buffer.read()
cap = 65536
draft = migrate_core_to_native_draft(source, cap).output.copy_bytes()
candidate = migrate_draft_core_to_candidate(draft, cap).output.copy_bytes()
projected = project_candidate_core_to_baseline(candidate, cap).output.copy_bytes()
assert projected == source
assert inspect_score_performance_plan_route(source, cap, "role-plan") == inspect_score_performance_plan_route(candidate, cap, "role-plan")
sys.stdout.buffer.write(candidate)
`, pythonSource], { input: roleScore });
  if (result.error) throw result.error;
  assert.equal(result.status, 0, result.stderr.toString());
  assert.deepEqual(result.stdout, Buffer.from(roleCandidate));
}
console.log("Preserved finite Visit Part declarations and exact Score bytes through candidate migration and projection.");
const roleAssetScore = { ...JSON.parse(Buffer.from(roleCandidate)), resources: sharedScore.resources };
const rolePin = { ...scorePin, sha256: jsonHash(roleAssetScore) };
const roleProduction = { ...production, score: rolePin };
const roleExpression = { ...expression, score: rolePin, productionSha256: jsonHash(roleProduction) };
const roleManifest = { ...sharedManifest, score: { ...manifest.score, sha256: rolePin.sha256 }, documents: [
  { ...productionDescriptor, sha256: jsonHash(roleProduction) },
  { ...expressionDescriptor, sha256: jsonHash(roleExpression) },
] };
const rolePackage = writeStoredOstfp(manifest.score.path, mime, encode(roleManifest), encode(roleAssetScore), [
  [productionDescriptor.path, encode(roleProduction)], [expressionDescriptor.path, encode(roleExpression)],
  [asset.path, capture(assetBytes)],
], limits);
const roleBaseline = await projectCandidateOstfpToBaseline(rolePackage.copyBytes(), limits);
const roleMigrated = await migrateDraftOstfpToCandidate(
  (await migrateOstfpToNativeDraft(roleBaseline.output.copyBytes(), limits)).output.copyBytes(), limits);
const roleReprojected = await projectCandidateOstfpToBaseline(roleMigrated.output.copyBytes(), limits);
const roleHistory = await restoreCandidateMigrationSource(roleMigrated.output.copyBytes(), limits, limits);
assert.deepEqual(roleHistory.output.copyBytes(), roleBaseline.output.copyBytes());
const expectedRoleRoute = roleBaseline.inspection.inspectPerformancePlanRoute("role-plan");
for (const view of [roleBaseline.inspection, roleMigrated.inspection, roleReprojected.inspection]) {
  assert.deepEqual(view.inspectPerformancePlanRoute("role-plan"), expectedRoleRoute);
  const fixed = view.inspectVisitPlayback("role-plan", "before", 320, 10000);
  const open = view.inspectVisitPlayback("role-plan", "after", 0, 10000);
  assert.equal(fixed.scoreTracks.find(row => row.trackId === lead.id)?.status, "fixed-input");
  assert.equal(open.scoreTracks.find(row => row.trackId === lead.id)?.status, "requires-realization");
  assert.deepEqual(fixed.fixedEvents.gates.map(gate => [gate.noteId, gate.sourceAttackTick, gate.sourceReleaseTick]),
    [[lead.clips[0].notes[0].id, 320, 480]]);
  assert.deepEqual(open.fixedEvents.gates, []);
  for (const [id, role, source] of [["before", "support", "visit-part"], ["after", "support", "visit-part"],
    ["timed-role", "solo", "direction"], ["default-role", "accompaniment", "track"]]) {
    const row = view.inspectVisitPlayback("role-plan", id, 0, 10000).scoreTracks.find(row => row.trackId === lead.id);
    assert.deepEqual([row?.playingRole, row?.playingRoleSource], [role, source]);
  }
  for (const { documentPath, resourceKind, resourceId } of sharedBindings) {
    assert.deepEqual(Buffer.from(view.resolveResource(documentPath, resourceKind, resourceId).copyBytes()), assetBytes);
  }
  const actualProduction = JSON.parse(Buffer.from(view.readMember(productionDescriptor.path).copyBytes()));
  assert.equal(actualProduction.score.sha256, (await view.score.original.identify()).sha256);
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (OstfpLimits, inspect_ostfp, migrate_ostfp_to_native_draft, migrate_draft_ostfp_to_candidate,
    project_candidate_ostfp_to_baseline, restore_candidate_migration_source)
source = sys.stdin.buffer.read()
limits = OstfpLimits(2000000, 16, 2000000)
baseline = inspect_ostfp(source, limits)
draft = migrate_ostfp_to_native_draft(source, limits)
candidate = migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
projected = project_candidate_ostfp_to_baseline(candidate.output.copy_bytes(), limits)
assert restore_candidate_migration_source(candidate.output.copy_bytes(), limits, limits).output.copy_bytes() == source
for view in (baseline, candidate.inspection, projected.inspection):
    assert view.inspect_performance_plan_route("role-plan") == baseline.inspect_performance_plan_route("role-plan")
    fixed = view.inspect_visit_playback("role-plan", "before", 320, 10000)
    opened = view.inspect_visit_playback("role-plan", "after", 0, 10000)
    assert next(row for row in fixed.score_tracks if row.track_id == sys.argv[4]).status == "fixed-input"
    assert next(row for row in opened.score_tracks if row.track_id == sys.argv[4]).status == "requires-realization"
    assert [(gate.note_id, gate.source_attack_tick, gate.source_release_tick)
            for gate in fixed.fixed_events.gates] == [(sys.argv[5], 320, 480)]
    assert not opened.fixed_events.gates
    for identifier, role, role_source in (("before", "support", "visit-part"), ("after", "support", "visit-part"),
                                           ("timed-role", "solo", "direction"), ("default-role", "accompaniment", "track")):
        row = next(row for row in view.inspect_visit_playback("role-plan", identifier, 0, 10000).score_tracks
                   if row.track_id == sys.argv[4])
        assert (row.playing_role, row.playing_role_source) == (role, role_source)
    manifest = json.loads(view.read_member("manifest.json").copy_bytes())
    assert len(manifest["bindings"]) == 2
    for binding in manifest["bindings"]:
        asset = view.resolve_resource(binding["documentPath"], binding["resourceKind"], binding["resourceId"])
        assert asset.identify().sha256 == sys.argv[2]
    assert json.loads(view.read_member(sys.argv[3]).copy_bytes())["score"]["sha256"] == view.score.original.identify().sha256
print(projected.output_identity.sha256)
`, pythonSource, asset.sha256, productionDescriptor.path, lead.id, lead.clips[0].notes[0].id],
  { input: Buffer.from(roleBaseline.output.copyBytes()), encoding: "utf8" });
  if (result.error) throw result.error;
  assert.equal(result.status, 0, result.stderr);
  assert.equal(result.stdout.trim(), roleReprojected.outputIdentity.sha256);
}
console.log("Preserved finite Visit Parts, playback prerequisites, shared asset bytes and Production Score pins through OSTFP migration.");
const draftSessionManifest = { ...manifest, packageVersion: target.manifest.packageVersion,
  score: { ...manifest.score, version: target.score.version, sha256: jsonHash(plannedScore) } };
const draftSession = writeStoredOstfp(manifest.score.path, mime, encode(draftSessionManifest), encode(plannedScore), [], limits);
const participant = { participantId: "authority", kind: "human", assignedTrackIds: [core.tracks[0].id] };
const snapshot = await authorDraftSessionSnapshot(draftSession.copyBytes(), limits, {
  sessionId: "session", authorityParticipantId: "authority", performancePlanId: "plan", visitId: "start", participants: [participant],
}, 4096);
const withSnapshot = await attachDraftSessionSnapshot(draftSession.copyBytes(), limits, encode(snapshot).copyBytes(), 4096,
  "snapshot", "session.json");
const prepared = await migrateDraftOstfpToCandidate(withSnapshot.copyBytes(), limits);
const preparedRoute = prepared.inspection.inspectPreparedSessionRoute();
assert.deepEqual(preparedRoute, { planId: "plan", visitId: "start", anchorIndex: 0,
  route: prepared.inspection.inspectPerformancePlanRoute("plan") });
const preparedSnapshot = JSON.parse(Buffer.from(prepared.inspection.readMember("session.json").copyBytes()));
check("session-snapshot", preparedSnapshot, true, "Candidate prepared session snapshot");
check("session-snapshot", snapshot, false, "Reject draft session snapshot");
for (const profileVersion of [snapshot.profileVersion, transitions.distributedSession.baselineVersion]) {
  await checkCompanionPayloadRejection(prepared.inspection, limits, "distributedSession", "session-snapshot", { profileVersion });
}
assert.deepEqual(preparedSnapshot.score, await prepared.inspection.score.original.identify());
assert.deepEqual(prepared.original.copyBytes(), withSnapshot.copyBytes());
await assert.rejects(projectCandidateOstfpToBaseline(prepared.output.copyBytes(), limits),
  error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" &&
    error.message.includes("distributed-session-state-projection-required at session.json"));
const sessionProjection = await projectCandidateOstfpToBaseline(prepared.output.copyBytes(), limits,
  { preparedSession: { participants: [participant], maxDocumentBytes: 4096 } });
assert.equal(sessionProjection.inspection.inspectPreparedSessionRoute(), null);
const fixedSnapshot = JSON.parse(Buffer.from(sessionProjection.inspection.readMember("session.json").copyBytes()));
assert.equal(fixedSnapshot.profile, "OSTF-Distributed-Session-0.7");
assert.equal(fixedSnapshot.scoreSha256, (await sessionProjection.inspection.score.original.identify()).sha256);
assert.deepEqual(fixedSnapshot.participants, [participant]);
const fixedSessionPackage = sessionProjection.output.copyBytes();
const fixedSessionMember = sessionProjection.inspection.readMember("session.json");
const fixedSessionPlan = planNativeOstfpMigration(await inspectOstfpMigrationSource(fixedSessionPackage, limits));
assert.deepEqual(fixedSessionPlan.blockers, [{ code: "draft-companion-unsupported", path: "session.json" }]);
await assert.rejects(migrateOstfpToNativeDraft(fixedSessionPackage, limits),
  error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && error.message.includes("draft-companion-unsupported"));
const extractedSession = await extractOstfpMigrationReviewCompanions(fixedSessionPackage, limits, fixedSessionMember.byteLength);
assert.deepEqual(extractedSession.original.copyBytes(), fixedSessionPackage);
assert.equal(extractedSession.entries.length, 1);
assert.deepEqual(extractedSession.entries[0].bytes.copyBytes(), fixedSessionMember.copyBytes());
await assert.rejects(extractOstfpMigrationReviewCompanions(fixedSessionPackage, limits, fixedSessionMember.byteLength - 1),
  error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
await assert.rejects(projectCandidateOstfpToBaseline(prepared.output.copyBytes(), limits,
  { preparedSession: { participants: [{ ...participant, assignedTrackIds: [] }], maxDocumentBytes: 4096 } }),
error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import BaselinePreparedSessionProjection, OstfpLimits, SdkError, migrate_draft_ostfp_to_candidate, project_candidate_ostfp_to_baseline
from ostf_sdk import extract_ostfp_migration_review_companions, inspect_ostfp_migration_source, migrate_ostfp_to_native_draft, plan_native_ostfp_migration
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=16)
import json
prepared = migrate_draft_ostfp_to_candidate(sys.stdin.buffer.read(), limits)
print(prepared.output_identity.sha256)
assert json.loads(json.dumps(prepared.inspection.inspect_prepared_session_route())) == json.loads(sys.argv[3])
try:
    project_candidate_ostfp_to_baseline(prepared.output.copy_bytes(), limits)
except SdkError as error:
    assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
    assert "distributed-session-state-projection-required at session.json" in str(error)
else:
    raise AssertionError("Projection accepted a Prepared Session without projection options")
projection = project_candidate_ostfp_to_baseline(prepared.output.copy_bytes(), limits,
    prepared_session=BaselinePreparedSessionProjection(participants=(json.loads(sys.argv[2]),), max_document_bytes=4096))
print(projection.output_identity.sha256)
assert projection.inspection.inspect_prepared_session_route() is None
source = projection.output.copy_bytes()
preflight = inspect_ostfp_migration_source(source, limits)
plan = plan_native_ostfp_migration(preflight)
assert [(item.code, item.path) for item in plan.blockers] == [("draft-companion-unsupported", "session.json")]
member = projection.inspection.read_member("session.json")
proof = extract_ostfp_migration_review_companions(source, limits, member.byte_length)
assert proof.original.copy_bytes() == source
assert len(proof.entries) == 1 and proof.entries[0].bytes.copy_bytes() == member.copy_bytes()
for operation, expected in (
    (lambda: migrate_ostfp_to_native_draft(source, limits), "SDK.UNSUPPORTED_FORMAT"),
    (lambda: extract_ostfp_migration_review_companions(source, limits, member.byte_length - 1), "SDK.RESOURCE_LIMIT"),
):
    try:
        operation()
    except SdkError as error:
        assert error.diagnostic.code == expected
    else:
        raise AssertionError("The fixed 0.7 migration boundary was not enforced")
`, pythonSource, JSON.stringify(participant), JSON.stringify(preparedRoute)], { input: Buffer.from(withSnapshot.copyBytes()), encoding: "utf8" });
  if (result.error) throw result.error;
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(result.stdout.trim().split(/\r?\n/u), [prepared.outputIdentity.sha256, sessionProjection.outputIdentity.sha256]);
}
console.log("Migrated a prepared Distributed Session and projected it to fixed 0.7 with the pinned roster.");
console.log("Checked Prepared Session route agreement, projection blocker code and member path.");
console.log("Checked fixed Distributed Session 0.7 migration refusal and bounded exact extraction.");

const preparedScore = prepared.inspection.score.original;
const combinedPin = { formatVersion: wire.score.version, sha256: hash(preparedScore.copyBytes()) };
const combinedProduction = { ...production, score: combinedPin };
const combinedDependencies = { score: combinedPin, productionSha256: jsonHash(combinedProduction) };
const companionMembers = new Map();
const combinedDocuments = [];
function addCombinedCompanion(descriptor, payload) {
  const bytes = encode(payload);
  companionMembers.set(descriptor.path, bytes);
  combinedDocuments.push({ ...descriptor, sha256: hash(bytes.copyBytes()) });
}
addCombinedCompanion(productionDescriptor, combinedProduction);
addCombinedCompanion(expressionDescriptor, { ...expression, ...combinedDependencies });
addCombinedCompanion(dspDescriptor, { ...dsp, ...combinedDependencies });
addCombinedCompanion(additionalDocuments[0], preparedSnapshot);
const combinedSubject = { ...packageManifest, score: { ...packageManifest.score, sha256: combinedPin.sha256 },
  documents: [...combinedDocuments] };
for (const [descriptor, kind] of [[additionalDocuments[1], "generation-context"],
  [additionalDocuments[2], "reproducibility-claim"]]) {
  const body = { profile: descriptor.family, profileVersion: descriptor.version, kind, id: descriptor.id,
    subject: combinedSubject, ...(kind === "reproducibility-claim" ? { assertion: "unknown" } : {}) };
  check("package-evidence", body, true, "Combined candidate evidence " + descriptor.role);
  addCombinedCompanion(descriptor, body);
}
const combinedManifest = { ...combinedSubject, documents: combinedDocuments };
check("ostfp-manifest", combinedManifest, true, "Combined candidate Manifest");
const combinedMembers = [...companionMembers, [asset.path, capture(assetBytes)]];
const combinedArchive = writeStoredOstfp(manifest.score.path, mime, encode(combinedManifest), preparedScore, combinedMembers, migrationLimits);
const combinedView = await inspectNativeOstfpCandidate(combinedArchive.copyBytes(), migrationLimits);
assert.deepEqual(combinedView.original.copyBytes(), combinedArchive.copyBytes());
for (const [path, bytes] of combinedMembers) assert.deepEqual(combinedView.readMember(path).copyBytes(), bytes.copyBytes());
checkPythonCandidate(combinedArchive.copyBytes(), wire.score.version, "Read all six candidate companions");
await assert.rejects(replaceCandidateScoreTitle(combinedArchive.copyBytes(), migrationLimits, "Requires evidence reissue"),
  error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
const staleCombined = writeStoredOstfp(manifest.score.path, mime, encode({ ...combinedManifest, title: "Changed evidence subject" }),
  preparedScore, combinedMembers, migrationLimits);
await assert.rejects(inspectNativeOstfpCandidate(staleCombined.copyBytes(), migrationLimits),
  error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
checkPythonCandidate(staleCombined.copyBytes(), "SDK.STALE_ARTIFACT", "Reject stale evidence with six companions", true);
console.log("Verified a candidate OSTFP with all six active roles, bound asset and shared evidence subject.");
const newEvidenceIds = { generation: "generation-v2", reproducibility: "reproducibility-v2" };
const reissuedTitle = "Reissued package title";
const checkpointPath = "history/with-evidence.ostfp";
const checkpoint = await appendCandidateHistorySnapshotAndReissueEvidence(
  combinedArchive.copyBytes(), migrationLimits, "with-evidence", checkpointPath, newEvidenceIds, 16384);
assert.equal(checkpoint.reissued.length, 2);
const verifiedCheckpoint = await inspectNativeOstfpCandidate(checkpoint.output.copyBytes(), migrationLimits);
assert.deepEqual(verifiedCheckpoint.score.original.copyBytes(), preparedScore.copyBytes());
assert.deepEqual(verifiedCheckpoint.readMember(asset.path).copyBytes(), capture(assetBytes).copyBytes());
assert.equal(verifiedCheckpoint.history.entries[0].id, "with-evidence");
assert.deepEqual((await restoreCandidateHistorySnapshot(checkpoint.output.copyBytes(), migrationLimits,
  "with-evidence", migrationLimits)).output.copyBytes(), combinedArchive.copyBytes());
await assert.rejects(appendCandidateHistorySnapshotAndReissueEvidence(
  combinedArchive.copyBytes(), migrationLimits, "with-evidence", checkpointPath, {}, 16384),
error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
const reissuedPackage = await replaceCandidatePackageTitleAndReissueEvidence(
  combinedArchive.copyBytes(), migrationLimits, reissuedTitle, newEvidenceIds, 16384);
assert.deepEqual(reissuedPackage.original.copyBytes(), combinedArchive.copyBytes());
assert.deepEqual(reissuedPackage.rebound, []);
assert.equal(reissuedPackage.reissued.length, 2);
const reissuedView = await inspectNativeOstfpCandidate(reissuedPackage.output.copyBytes(), migrationLimits);
assert.deepEqual(reissuedView.score.original.copyBytes(), preparedScore.copyBytes());
for (const [path, bytes] of combinedMembers) {
  const replaced = reissuedPackage.reissued.find(item => item.path === path);
  if (replaced) {
    assert.deepEqual(replaced.original.copyBytes(), bytes.copyBytes());
    const body = JSON.parse(Buffer.from(reissuedView.readMember(path).copyBytes()));
    assert.equal(body.id, newEvidenceIds[replaced.role]);
    assert.equal(body.subject.title, reissuedTitle);
  } else assert.deepEqual(reissuedView.readMember(path).copyBytes(), bytes.copyBytes());
}
await assert.rejects(replaceCandidatePackageTitleAndReissueEvidence(
  combinedArchive.copyBytes(), migrationLimits, reissuedTitle, { generation: "single" }, 16384),
error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import base64, json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import (OstfpLimits, inspect_native_ostfp_candidate, replace_candidate_package_title_and_reissue_evidence,
                      append_candidate_history_snapshot_and_reissue_evidence, restore_candidate_history_snapshot)
source = sys.stdin.buffer.read()
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
result = replace_candidate_package_title_and_reissue_evidence(source, limits, sys.argv[2], json.loads(sys.argv[3]), 16384)
assert result["original"].copy_bytes() == source
assert len(result["reissued"]) == 2 and not result["rebound"]
inspect_native_ostfp_candidate(result["output"].copy_bytes(), limits)
checkpoint = append_candidate_history_snapshot_and_reissue_evidence(
    source, limits, "with-evidence", "history/with-evidence.ostfp", json.loads(sys.argv[3]), 16384)
assert len(checkpoint["reissued"]) == 2
restored = restore_candidate_history_snapshot(checkpoint["output"].copy_bytes(), limits, "with-evidence", limits)
assert restored.output.copy_bytes() == source
print(base64.b64encode(result["output"].copy_bytes()).decode("ascii"))
`, pythonSource, reissuedTitle,
    JSON.stringify(newEvidenceIds)], { input: Buffer.from(combinedArchive.copyBytes()), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
  const pythonView = await inspectNativeOstfpCandidate(Buffer.from(result.stdout.trim(), "base64"), migrationLimits);
  assert.deepEqual(pythonView.score.original.copyBytes(), reissuedView.score.original.copyBytes());
  for (const [path, bytes] of combinedMembers) {
    const member = pythonView.readMember(path).copyBytes();
    if (reissuedPackage.reissued.some(item => item.path === path))
      assert.deepEqual(JSON.parse(Buffer.from(member)), JSON.parse(Buffer.from(reissuedView.readMember(path).copyBytes())));
    else assert.deepEqual(member, bytes.copyBytes());
  }
}
console.log("Reissued candidate evidence after a Manifest title edit and checkpoint append.");



const fixedDspPath = fileURLToPath(new URL("../reference/ostf-5.4.0/examples/04-portable-dsp.ostfp", import.meta.url));
const fixedDsp = await readFile(fixedDspPath);
const draftDsp = await migrateOstfpToNativeDraft(fixedDsp, migrationLimits);
const candidateDsp = await migrateDraftOstfpToCandidate(draftDsp.output.copyBytes(), migrationLimits);
const unchangedTitle = await replaceCandidateScoreTitle(candidateDsp.output.copyBytes(), migrationLimits, candidateDsp.inspection.score.title);
assert.deepEqual(unchangedTitle.output.copyBytes(), candidateDsp.output.copyBytes());
assert.deepEqual(unchangedTitle.rebound, []);
const editedDsp = await replaceCandidateScoreTitle(candidateDsp.output.copyBytes(), migrationLimits, "Interoperability test title");
const reopenedDsp = await inspectNativeOstfpCandidate(editedDsp.output.copyBytes(), migrationLimits);
const subtitleValues = ["補足 🎼", "Revised subtitle", null];
const subtitleDigests = [];
let subtitleSource = candidateDsp.output.copyBytes();
let standaloneSubtitle = candidateDsp.inspection.score.original;
for (const subtitle of subtitleValues) {
  const edited = await setCandidateScoreSubtitle(subtitleSource, migrationLimits, subtitle);
  subtitleSource = edited.output.copyBytes();
  const inspected = await inspectNativeOstfpCandidate(subtitleSource, migrationLimits);
  const song = JSON.parse(Buffer.from(inspected.score.original.copyBytes())).song;
  assert.equal(song.subtitle, subtitle ?? undefined);
  standaloneSubtitle = await setCandidateCoreSubtitle(standaloneSubtitle.copyBytes(), await standaloneSubtitle.identify(),
    subtitle, migrationLimits.maxExpandedBytes);
  assert.deepEqual(standaloneSubtitle.copyBytes(), inspected.score.original.copyBytes());
  assert.equal(song.title, candidateDsp.inspection.score.title);
  assert.deepEqual(inspected.history, candidateDsp.inspection.history);
  if (subtitle !== null) {
    const unchanged = await setCandidateScoreSubtitle(subtitleSource, migrationLimits, subtitle);
    assert.deepEqual(unchanged.output.copyBytes(), subtitleSource);
    assert.deepEqual(unchanged.rebound, []);
  } else {
    await assert.rejects(setCandidateScoreSubtitle(subtitleSource, migrationLimits, null), /requires an existing subtitle/u);
  }
  const original = await restoreCandidateMigrationSource(subtitleSource, migrationLimits, migrationLimits);
  assert.deepEqual(Buffer.from(original.output.copyBytes()), fixedDsp);
  subtitleDigests.push((await edited.output.identify()).sha256);
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import json
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, inspect_native_ostfp_candidate, replace_candidate_score_title, restore_candidate_migration_source, set_candidate_score_subtitle, set_candidate_core_subtitle
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
source = sys.stdin.buffer.read()
digests = []
initial = inspect_native_ostfp_candidate(source, limits)
standalone = initial.score.original
unchanged_title = replace_candidate_score_title(source, limits, initial.score.title)
assert unchanged_title["output"].copy_bytes() == source and not unchanged_title["rebound"]
for subtitle in json.loads(sys.argv[2]):
    edited = set_candidate_score_subtitle(source, limits, subtitle)
    source = edited["output"].copy_bytes()
    inspected = inspect_native_ostfp_candidate(source, limits)
    song = json.loads(inspected.score.original.copy_bytes())["song"]
    assert song.get("subtitle") == subtitle
    standalone = set_candidate_core_subtitle(standalone.copy_bytes(), standalone.identify(), subtitle, limits.max_expanded_bytes)
    assert standalone.copy_bytes() == inspected.score.original.copy_bytes()
    if subtitle is not None:
        unchanged = set_candidate_score_subtitle(source, limits, subtitle)
        assert unchanged["output"].copy_bytes() == source and not unchanged["rebound"]
    else:
        try:
            set_candidate_score_subtitle(source, limits, None)
        except SdkError as error:
            assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT"
        else:
            raise AssertionError("An absent subtitle cannot be removed")
    assert restore_candidate_migration_source(source, limits, limits).output_identity.sha256 == sys.argv[3]
    digests.append(edited["output"].identify().sha256)
print(json.dumps(digests))
`, pythonSource, JSON.stringify(subtitleValues), hash(fixedDsp)],
  { input: Buffer.from(candidateDsp.output.copyBytes()), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
  assert.deepEqual(JSON.parse(result.stdout), subtitleDigests);
}
console.log("Checked candidate subtitle addition, replacement and removal.");
const projectedDsp = await projectCandidateOstfpToBaseline(editedDsp.output.copyBytes(), migrationLimits);
assert.equal(projectedDsp.inspection.score.version, "5.4.0");
assert.equal(projectedDsp.inspection.score.title, "Interoperability test title");
assert.deepEqual(projectedDsp.original.copyBytes(), editedDsp.output.copyBytes());
assert.equal(reopenedDsp.score.title, "Interoperability test title");
assert.deepEqual(editedDsp.original.copyBytes(), candidateDsp.output.copyBytes());
const restoredDsp = await restoreCandidateMigrationSource(editedDsp.output.copyBytes(), migrationLimits, migrationLimits);
assert.equal(restoredDsp.historyId, "source");
assert.deepEqual(Buffer.from(restoredDsp.output.copyBytes()), fixedDsp);
assert.deepEqual(restoredDsp.original.copyBytes(), editedDsp.output.copyBytes());
await assert.rejects(restoreCandidateMigrationSource(editedDsp.output.copyBytes(), migrationLimits,
  { ...migrationLimits, maxArchiveBytes: fixedDsp.length - 1 }), error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
await assert.rejects(restoreCandidateMigrationSource(validPackage.copyBytes(), limits, limits),
  error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
const originalDspManifest = JSON.parse(Buffer.from(candidateDsp.inspection.readMember("manifest.json").copyBytes()));
assert.deepEqual(projectedDsp.omittedHistoryIds, originalDspManifest.history.map(entry => entry.id));
const supplement = originalDspManifest.documents.find(row => row.role === "supplement");
assert.ok(supplement, "Fixed DSP example contains a recognized supplement");
const supplementView = candidateDsp.inspection;
const supplementBytes = supplementView.readMember(supplement.path);
for (const project of [reopenedDsp, projectedDsp.inspection]) {
  const declaration = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  assert.deepEqual(declaration.documents.find(row => row.path === supplement.path), supplement);
  assert.deepEqual(project.readMember(supplement.path).copyBytes(), supplementBytes.copyBytes());
}
if (python) {
  const result = spawnSync(python, ["-I", "-c", `
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, inspect_native_ostfp_candidate, inspect_ostfp, project_candidate_ostfp_to_baseline
limits = OstfpLimits(max_archive_bytes=64_000_000, max_expanded_bytes=128_000_000, max_members=1024)
source = sys.stdin.buffer.read()
original = inspect_ostfp(Path(sys.argv[2]).read_bytes(), limits)
candidate = inspect_native_ostfp_candidate(source, limits)
projected = project_candidate_ostfp_to_baseline(source, limits)

def supplement(project):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    entry, = (row for row in manifest["documents"] if row["role"] == "supplement")
    return entry, project.read_member(entry["path"]).copy_bytes()

assert supplement(original) == supplement(candidate) == supplement(projected.inspection)
assert projected.output_identity.sha256 == sys.argv[3]
`, pythonSource, fixedDspPath, projectedDsp.outputIdentity.sha256],
  { input: Buffer.from(editedDsp.output.copyBytes()), encoding: "utf8" });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
const supplementPayload = JSON.parse(Buffer.from(supplementBytes.copyBytes()));
const executedExample = encode({ ...supplementPayload, executed: true });
const editedFormatting = ByteSequence.capture(
  Buffer.concat([Buffer.from(supplementBytes.copyBytes()), Buffer.from("\n")]), migrationLimits.maxExpandedBytes,
);
const supplementReserved = new Set(["mimetype", "manifest.json", supplementView.scorePath]);
// Compare existing Manifest descriptor rules with the draft Tools companion proposal.
const toolReferences = { ...supplement, role: "metadata", family: "OSTF-Tool-References", version: "1", required: false };
for (const [descriptor, accepted, label] of [
  [toolReferences, true, "Optional Tool references under the existing metadata role"],
  [{ ...toolReferences, required: true }, true, "Required opaque metadata is representable"],
  [{ ...toolReferences, role: "toolReferences" }, false, "A new Tool references role needs a Manifest change"],
]) {
  const declaration = { ...originalDspManifest, documents: originalDspManifest.documents.map(
    row => row.path === supplement.path ? descriptor : row,
  ) };
  check("ostfp-manifest", declaration, accepted, label);
}
console.log("Compared draft Tool reference descriptors in the candidate and public-layout Manifest schemas.");

for (const [descriptor, data, schemaAccepts, label, expectedCode] of [
  [{ ...supplement, family: "Example-Unknown-Supplement" }, supplementBytes, true, "Unknown supplement requires preservation"],
  [{ ...supplement, required: true }, supplementBytes, false, "Required supplement"],
  [{ ...supplement, sha256: hash(executedExample.copyBytes()) }, executedExample, true, "Invalid authored supplement body"],
  [supplement, editedFormatting, true, "Supplement with stale SHA-256", "SDK.INVALID_MANIFEST"],
]) {
  const declaration = { ...originalDspManifest, documents: originalDspManifest.documents.map(row =>
    row.path === supplement.path ? descriptor : row) };
  check("ostfp-manifest", declaration, schemaAccepts, label);
  const trailing = supplementView.memberPaths.filter(path => !supplementReserved.has(path))
    .map(path => [path, path === supplement.path ? data : supplementView.readMember(path)]);
  const archive = writeStoredOstfp(supplementView.scorePath, mime, encode(declaration), supplementView.score.original,
    trailing, migrationLimits).copyBytes();
  await assert.rejects(inspectNativeOstfpCandidate(archive, migrationLimits),
    error => error.name === "SdkError" && (!expectedCode || error.diagnostic.code === expectedCode), label);
  checkPythonCandidate(archive, expectedCode ?? "rejected", label, Boolean(expectedCode));
}
console.log("Preserved the authored DSP supplement and rejected incompatible declarations, bodies and digests.");
const opaquePayload = capture(Uint8Array.of(0xff, 0, 3, 0x80));
for (const [role, family, required, data, version, expected] of [
  ["metadata", "org.example.waveform", false, opaquePayload, "3", true],
  ["supplement", "org.example.waveform", true, opaquePayload, "3", true],
  ["supplement", "OSTF-Lite", false, capture(liteInput), "1.0.0", true],
  ["supplement", "OSTF-Lite", false, opaquePayload, "1.0.0", false],
  ["metadata", "OSTF-Lite", false, capture(liteInput), "1.0.0", false],
  ["supplement", "OSTF-Prepared-Distributed-Session", false, opaquePayload, "0.1.0", false],
]) {
  const descriptor = { ...supplement, role, family, required, version, sha256: hash(data.copyBytes()) };
  const declaration = { ...originalDspManifest, documents: originalDspManifest.documents.map(
    row => row.path === supplement.path ? descriptor : row) };
  check("ostfp-manifest", declaration, expected || (family === "OSTF-Lite" && role === "supplement"),
    "Opaque descriptor " + role + " " + family);
  const trailing = supplementView.memberPaths.filter(path => !supplementReserved.has(path)).map(path =>
    [path, path === supplement.path ? data : supplementView.readMember(path)]);
  const bytes = writeStoredOstfp(supplementView.scorePath, mime, encode(declaration), supplementView.score.original, trailing, migrationLimits).copyBytes();
  if (expected) {
    const opened = await openProject(bytes, migrationLimits);
    assert.deepEqual(opened.original.copyBytes(), bytes);
    assert.deepEqual(opened.readMember(supplement.path).copyBytes(), data.copyBytes());
    assert.ok(opened.opaqueDocumentPaths.includes(supplement.path));
    assert.equal(opened.requiredOpaqueDocumentPaths.includes(supplement.path), required);
    await assert.rejects(replaceCandidateScoreTitle(bytes, migrationLimits, "new title"),
      error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
  } else {
    await assert.rejects(openProject(bytes, migrationLimits));
  }
  if (python) {
    const observed = spawnSync(python, ["-I", "-c", `
import sys
sys.path.insert(0,sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, open_project
raw = sys.stdin.buffer.read()
try:
    project = open_project(raw, OstfpLimits(2000000, 100, 2000000))
except SdkError:
    assert sys.argv[2] == "false"
else:
    assert sys.argv[2] == "true" and project.original.copy_bytes() == raw
    path = sys.argv[3]
    assert path in project.opaque_document_paths and (path in project.required_opaque_document_paths) == (sys.argv[4] == "true")
    assert project.read_member(path).identify().sha256 == sys.argv[5]
`, pythonSource, String(expected), supplement.path, String(required), descriptor.sha256], { input: bytes });
    assert.equal(observed.status, 0, String(observed.stderr ?? observed.error));
  }
}
console.log("Checked edition-reader retention and required semantics for opaque metadata and supplements.");
for (const { path } of originalDspManifest.assets) {
  assert.deepEqual(projectedDsp.inspection.readMember(path).copyBytes(), candidateDsp.inspection.readMember(path).copyBytes());
}
for (const { path } of [...originalDspManifest.assets, ...originalDspManifest.history]) {
  assert.deepEqual(reopenedDsp.readMember(path).copyBytes(), candidateDsp.inspection.readMember(path).copyBytes());
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, project_candidate_ostfp_to_baseline, replace_candidate_score_title, restore_candidate_migration_source
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
result = replace_candidate_score_title(sys.stdin.buffer.read(), limits, "Interoperability test title")
print(result["output"].identify().sha256)
projected = project_candidate_ostfp_to_baseline(result["output"].copy_bytes(), limits)
assert projected.inspection.score.title == "Interoperability test title"
restored = restore_candidate_migration_source(result["output"].copy_bytes(), limits, limits)
assert restored.history_id == "source"
assert restored.output_identity.sha256 == sys.argv[2]
assert restored.original.copy_bytes() == result["output"].copy_bytes()
nested = OstfpLimits(max_archive_bytes=restored.output.byte_length - 1, max_expanded_bytes=2000000, max_members=100)
try:
    restore_candidate_migration_source(result["output"].copy_bytes(), limits, nested)
except SdkError as error:
    assert error.diagnostic.code == "SDK.RESOURCE_LIMIT"
else:
    raise AssertionError("Nested archive limit was not enforced")
print(projected.output_identity.sha256)
`, pythonSource, hash(fixedDsp)], { input: Buffer.from(candidateDsp.output.copyBytes()), encoding: "utf8" });
  if (result.error) throw result.error;
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(result.stdout.trim().split(/\r?\n/u), [(await editedDsp.output.identify()).sha256, projectedDsp.outputIdentity.sha256]);
}
console.log("Edited candidate OSTFP and projected the current title and exact assets to fixed 5.4.");
