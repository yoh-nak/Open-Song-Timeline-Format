// Authored tests for later execution. No test run is claimed in this starter.
import { test } from "node:test";
import assert from "node:assert/strict";
import { mkdtemp, readFile, rmdir, unlink, writeFile } from "node:fs/promises";
import { checkPcmAuditCliCases } from "../../../tools/check_pcm_audit_cli_cases.mjs";
import { spawnSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";
import { join, resolve } from "node:path";
import { tmpdir } from "node:os";
const installedSdk = process.env.OSTF_TEST_INSTALLED_NPM;
const importSdk = name => installedSdk
  ? import(pathToFileURL(resolve(installedSdk, "dist", name)).href)
  : import(`../dist/${name}`);
const validation = installedSdk ? await importSdk("validation-entry.js") : await import("ostf-sdk-development/validation");
const sdk = await importSdk("index.js");

test("packageScore creates a fresh project around the exact standalone Score", async () => {
  const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
  const empty = await readFile(new URL("../../../examples/sdk/empty-score.ostf", import.meta.url));
  const fixed = await readFile(new URL("../../../reference/ostf-5.4.0/examples/02-expanded-song.ostf", import.meta.url));
  for (const [source, version] of [[empty, "2.0.0"], [fixed, "1.4.0"]]) {
    const input = Uint8Array.from(source);
    const pending = sdk.packageScore(input, limits, "p1", "習作 🎵");
    input.fill(0);
    const project = await pending;
    const manifest = JSON.parse(new TextDecoder().decode(project.readMember("manifest.json").copyBytes()));
    assert.equal(manifest.packageVersion, version);
    assert.equal(manifest.title, "習作 🎵");
    assert.equal(manifest.score.sha256, (await project.score.original.identify()).sha256);
    assert.deepEqual(project.score.original.copyBytes(), Uint8Array.from(source));
    assert.deepEqual((await sdk.openProject(project.original.copyBytes(), limits)).score.original.copyBytes(), Uint8Array.from(source));
  }
  await assert.rejects(sdk.packageScore(empty, limits, "unsafe/id", "Song"), errorCode("SDK.INVALID_MANIFEST"));
  await assert.rejects(sdk.packageScore(empty, limits, "p", "\uD800"), errorCode("SDK.INVALID_MANIFEST"));
  await assert.rejects(sdk.packageScore(empty, { ...limits, maxMembers: 2 }, "p", "Song"), errorCode("SDK.RESOURCE_LIMIT"));
});

test("openProject reads both editions and retains the exact Score or archive", async () => {
  const core = installedSdk ? await importSdk("core-entry.js") : await import("ostf-sdk-development/core");
  for (const [name, value] of Object.entries(core)) assert.equal(value, sdk[name], name);
  const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
  const examples = new URL("../../../reference/ostf-5.4.0/examples/", import.meta.url);
  const score = await readFile(new URL("02-expanded-song.ostf", examples));
  const fixed = await readFile(new URL("04-portable-dsp.ostfp", examples));
  const draft = await sdk.migrateOstfpToNativeDraft(fixed, limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  for (const [data, version, packaged] of [
    [score, "5.4.0", false], [fixed, "5.4.0", true],
    [candidate.inspection.score.original.copyBytes(), "6.0.0", false],
    [candidate.output.copyBytes(), "6.0.0", true],
  ]) {
    const input = Uint8Array.from(data);
    const pending = core.openProject(input, limits);
    input.fill(0);
    const opened = await pending;
    assert.equal("score" in opened, packaged);
    assert.equal((packaged ? opened.score : opened).version, version);
    assert.deepEqual(opened.original.copyBytes(), Uint8Array.from(data));
    if (packaged) {
      const document = await core.readOstfpDocumentBytes(data, limits, opened.scorePath);
      assert.deepEqual(document.member.copyBytes(), opened.score.original.copyBytes());
      await assert.rejects(core.readOstfpDocumentBytes(data, limits, "missing.ostf"), errorCode("SDK.UNRESOLVED_RESOURCE"));
    }
  }
  const standalone = await readFile(new URL("../../../examples/6.0/a-path-into-the-chorus.ostf", import.meta.url));
  assert.deepEqual(core.readCoreNoteWindow(standalone, 0, 1, 65536, 1000).map(note => note.pitch), [69]);
  assert.throws(() => core.readCoreNoteWindow(score, 0, 1, 65536, 1000), errorCode("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(core.openProject(fixed, { ...limits, maxMembers: 1 }),
    error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
  await assert.rejects(core.openProject(draft.output.copyBytes(), limits),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
  await assert.rejects(core.openProject(Buffer.from('{"format":"OSTF","version":"7.0.0"}'), limits),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
});

test("candidate Source and Performance Tick durations use their own clocks and exact decimal limits", async () => {
  const source = await readFile(new URL("../../../examples/sdk/decimal-clocks.candidate.ostf", import.meta.url));
  const score = JSON.parse(source);
  const offer = number => Buffer.from('{"maxDurationSeconds":' + number + '}');
  const compare = (startTick, durationTicks, limit, bytes = source) => sdk.compareCandidateSourceDurationLimit(
    bytes, offer(limit), 50000, { startTick, durationTicks });
  const visit = limit => sdk.compareDraftVisitDurationLimit(source, offer(limit), 50000,
    { performancePlanId: "reversed", visitId: "ba", startTick: 0, durationTicks: 480 });
  assert.equal(compare(0, 480, "0.3"), "incompatible");
  assert.equal(visit("0.3"), "within-limit");
  assert.equal(visit("0.239999999999999999"), "incompatible");
  assert.equal(compare(480, 960, "7.2e-1"), "within-limit");
  assert.equal(compare(480, 960, "0.719999999999999999"), "incompatible");
  assert.equal(compare(960, 960, "0.48"), "within-limit");
  assert.throws(() => compare(961, 960, "1"), errorCode("SDK.UNRESOLVED_RESOURCE"));
  assert.throws(() => compare(0, 0, "1"), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => compare(0, 1, "1", Buffer.from(JSON.stringify({ ...score, version: "5.4.0" }))),
    errorCode("SDK.UNSUPPORTED_FORMAT"));
  delete score.timeline.duration;
  assert.throws(() => compare(0, 1, "1", Buffer.from(JSON.stringify(score))), errorCode("SDK.UNRESOLVED_RESOURCE"));
  score.timeline.duration = 1920;
  score.timeline.tempoChanges = Array.from({ length: 129 }, (_, at) => ({ at, bpm: 125 }));
  const dense = Buffer.from(JSON.stringify(score));
  assert.equal(compare(0, 128, "0.064", dense), "within-limit");
  assert.throws(() => compare(0, 129, "1", dense), errorCode("SDK.RESOURCE_LIMIT"));
});

test("Core source frames use original decimal tempo and round ties to even", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/core-source-frame-interop.json", root)));
  const read = sdk.readCoreSourceFramePositions;
  for (const entry of fixture.cases) {
    const { path, replace } = fixture.sources[entry.source];
    const original = await readFile(new URL(path, root));
    const source = replace ? Buffer.from(original.toString("utf8").replace(...replace)) : original;
    const before = Buffer.from(source);
    const position = () => read(source, [entry.tick], entry.sampleRateHz, 65536, 20);
    if (entry.bindingError) {
      assert.throws(position, errorCode(entry.bindingError), entry.name);
    } else {
      const [numerator, denominator] = entry.fraction;
      assert.deepEqual(position(), [
        { sourceTick: entry.tick, numerator, denominator, sampleFrame: entry.sampleFrame },
      ], entry.name);
    }
    assert.deepEqual(source, before);
  }
  const source = await readFile(new URL("../../../examples/sdk/decimal-clocks.candidate.ostf", import.meta.url));
  const decimal = Buffer.from(source.toString().replace("62.5", "62.500000000000001"));
  assert.deepEqual(read(decimal, [0, 480, 960, 1440], 48000, 65536, 10), [
    {sourceTick: 0, numerator: "0", denominator: "1", sampleFrame: 0},
    {sourceTick: 480, numerator: "1440000000000000000000", denominator: "62500000000000001", sampleFrame: 23040},
    {sourceTick: 960, numerator: "2880000000000000000000", denominator: "62500000000000001", sampleFrame: 46080},
    {sourceTick: 1440, numerator: "3600000000000000011520", denominator: "62500000000000001", sampleFrame: 57600},
  ]);
  const tied = Buffer.from(source.toString().replace("62.5", "160"));
  assert.deepEqual(read(tied, [2, 6, 6], 48000, 65536, 10).map(position => position.sampleFrame), [38, 112, 112]);
  const baseline = await readFile(new URL("../../../reference/ostf-5.4.0/examples/02-expanded-song.ostf", import.meta.url));
  assert.deepEqual(read(baseline, [0, 480, 960], 48000, 65536, 100), [
    {sourceTick: 0, numerator: "0", denominator: "1", sampleFrame: 0},
    {sourceTick: 480, numerator: "11250", denominator: "1", sampleFrame: 11250},
    {sourceTick: 960, numerator: "22500", denominator: "1", sampleFrame: 22500},
  ]);
  assert.throws(() => read(decimal, [2,1], 48000, 65536, 10), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => read(decimal, [960], 48000, 65536, 2), errorCode("SDK.RESOURCE_LIMIT"));
  assert.throws(() => read(decimal, [Number.MAX_SAFE_INTEGER], 48000, 65536, 10), errorCode("SDK.RESOURCE_LIMIT"));
  const missing = Buffer.from(source.toString().replace('"at": 0, "bpm"', '"at": 1, "bpm"'));
  assert.throws(() => read(missing, [0], 48000, 65536, 10), errorCode("SDK.INVALID_STRUCTURE"));
});

test("candidate Source Frame duration uses the bound production audio clock", async () => {
  const vector = JSON.parse(await readFile(new URL("../../fixtures/source-frame-limits.json", import.meta.url)));
  const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/" + vector.source, import.meta.url));
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const draft = await sdk.migrateOstfpToNativeDraft(source, limits);
  const candidate = (await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits)).output.copyBytes();
  for (const row of vector.cases) {
    const compare = () => sdk.compareCandidateFrameDurationLimit(candidate, limits,
      Buffer.from('{"maxDurationSeconds":' + row.limit + '}'), 1000,
      { assetId: row.assetId ?? vector.assetId, startFrame: row.startFrame, frameCount: row.frameCount });
    if (row.error) await assert.rejects(compare(), errorCode(row.error));
    else assert.equal(await compare(), row.result);
  }
});

test("candidate MIDI Take Group diagnostics preserve the Score and enforce the work budget", async () => {
  for (const [name, operation] of Object.entries(validation)) assert.equal(operation, sdk[name], name);
  const input = await readFile(new URL("../../../examples/sdk/midi-take-selection.candidate.ostf", import.meta.url));
  const validate = source => validation.validateCandidateCoreTakeGroups(source, 10000, 1000);
  const clean = validate(input);
  assert.deepEqual(clean.diagnostics, []);
  assert.deepEqual(Buffer.from(clean.core.original.copyBytes()), input);
  const changed = JSON.parse(input);
  changed.takeGroups[0].activeCompId = "absent";
  const invalid = Buffer.from(JSON.stringify(changed));
  assert.deepEqual(validate(invalid).diagnostics, [{ code: "unresolved-active-comp", pointer: "/takeGroups/0/activeCompId" }]);
  assert.throws(() => sdk.validateCandidateCoreTakeGroups(input, 10000, 0),
    error => error.diagnostic.code === "SDK.RESOURCE_LIMIT");
  changed.version = "5.4.0";
  assert.throws(() => validate(Buffer.from(JSON.stringify(changed))),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");

  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
  const archive = (await sdk.packageScore(invalid, limits, "take-validation", "Take validation")).original.copyBytes();
  const packaged = await validation.validateEditionOstfp(archive, limits);
  assert.equal(packaged.error, null);
  assert.deepEqual(packaged.project.original.copyBytes(), archive);
  assert.deepEqual(packaged.diagnostics, [
    { memberPath: "score.ostf", pointer: "/takeGroups/0/activeCompId", keyword: "unresolved-active-comp" },
  ]);
  const unreadable = await validation.validateEditionOstfp(Uint8Array.of(1, 2), limits);
  assert.equal(unreadable.error.code, "SDK.INVALID_PACKAGE_HEADER");
  assert.equal(unreadable.project, null);
  assert.equal(unreadable.errorMemberPath, null);
  assert.deepEqual(unreadable.diagnostics, []);
  const opening = await validation.preflightEditionOstfp(archive, limits);
  assert.deepEqual(opening.documentVersions, { package: "2.0.0", score: "6.0.0", documents: [] });
  assert.equal(opening.operations.read.status, "ready");
  assert.equal(opening.operations.preserve.status, "ready");
  assert.equal(opening.operations.preview.status, "blocked");
  for (const action of ["edit", "offlineRender", "realTime"]) {
    assert.equal(opening.operations[action].status, "requires-check");
  }
  assert.equal(opening.findings[0].pointer, "/takeGroups/0/activeCompId");
  const unreadableInput = Uint8Array.of(1, 2);
  const pending = validation.preflightEditionOstfp(unreadableInput, limits);
  unreadableInput.fill(0);
  const unreadableOpening = await pending;
  assert.equal(unreadableOpening.operations.read.status, "blocked");
  assert.equal(unreadableOpening.operations.preserve.status, "ready");
  assert.deepEqual(unreadableOpening.originalIdentity, await sdk.identifyBytes(Uint8Array.of(1, 2), 2));
  const overflow = await validation.preflightEditionOstfp(unreadableInput, { ...limits, maxArchiveBytes: 1 });
  assert.equal(overflow.operations.preserve.status, "blocked");
  assert.equal(overflow.findings[0].code, "SDK.RESOURCE_LIMIT");
  // A corrupt ZIP with a stale pin is refused before parsing or consuming the asset map.
  const expectedArchiveSha256 = opening.originalIdentity.sha256;
  const unreadAssets = new Proxy({}, { get() { throw new Error("Unexpected asset access"); } });
  const stale = await validation.preflightEditionOstfp(Uint8Array.of(1, 2), limits, unreadAssets,
    { expectedArchiveSha256, includeScoreOverview: true });
  assert.deepEqual(stale.findings, [{ code: "SDK.STALE_ARTIFACT", targetId: "archive", pointer: "/originalIdentity/sha256",
    cause: "The archive changed since the previous assessment." }]);
  assert.deepEqual(stale.originalIdentity, unreadableOpening.originalIdentity);
  assert.deepEqual(stale.operations.preserve, { status: "ready", reason: "exact-original-bytes" });
  for (const action of ["read", "readScore", "edit", "preview", "offlineRender", "realTime"]) {
    assert.deepEqual(stale.operations[action], { status: "blocked", reason: "archive-review-required" });
  }
  assert.equal(stale.scoreOverview, null);
  assert.equal(stale.declaredVersions, null);
  const mutable = Uint8Array.from(archive);
  const reviewed = validation.preflightEditionOstfp(mutable, limits, undefined, { expectedArchiveSha256 });
  mutable.fill(0);
  assert.deepEqual(await reviewed, opening);
  await assert.rejects(validation.preflightEditionOstfp(archive, limits, unreadAssets,
    { expectedArchiveSha256: expectedArchiveSha256 + "\n" }), errorCode("SDK.INVALID_ARGUMENT"));
  const limited = await validation.validateEditionOstfp(archive, { ...limits, maxArchiveBytes: archive.length - 1 });
  assert.equal(limited.error.code, "SDK.RESOURCE_LIMIT");
  assert.equal(limited.project, null);
});

const { ByteSequence, EfficientCommitHost, EfficientTransactionStore, LiteCollapseError, SdkError, advanceEfficientProposalStatus, assembleEfficientBlob, restoreEfficientBlobChunk, checkEfficientProposalResources, inspectEfficientBlobRequest, inspectEfficientBlobChunk, inspectEfficientCommitRequest, inspectEfficientCommitResult, makeEfficientCommitResult, convertCoreToLite, convertLiteToCore, convertOstfpToLite, identifyBytes, inspectEfficientInventoryResponse, inspectEfficientFragmentRequest, inspectEfficientFragmentResponse, inspectEfficientProposal, inspectEfficientProposalStatus, inspectEfficientTransactionRequest, makeEfficientProposalStatus, projectCoreToLite, projectOstfpToLite, reconstructEfficientBlobRecipe, resolveEfficientFragment, verifyEfficientFragmentValues, saveEfficientCheckpoint } = sdk;

const { writeStoredOstfp } = await importSdk("zip.js");

test("edition preflight locates incompatible archive and Score versions", async () => {
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 10 };
  const original = await readFile(new URL("../../../examples/6.0/a-path-into-the-chorus.ostfp", import.meta.url));
  const legacy = await readFile(new URL("../../../examples/sdk/serial-delay.ostfp", import.meta.url));
  const project = await sdk.inspectEditionOstfp(original, limits);
  const score = project.score.original;
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const capture = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), 65536);
  const pack = (descriptor, member) => writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    capture(descriptor), member, [], limits).copyBytes();
  const member = capture({ ...JSON.parse(Buffer.from(score.copyBytes())), version: "5.4.0" });
  const boundDescriptor = { ...manifest.score, sha256: (await member.identify()).sha256 };
  const cases = [
    [legacy, "manifest.json", "/packageVersion"],
    [pack({ ...manifest, packageFormat: "OSTF" }, score), "manifest.json", "/packageFormat"],
    [pack({ ...manifest, score: { ...manifest.score, version: "5.4.0" } }, score), "manifest.json", "/score/version"],
    [pack({ ...manifest, score: { ...manifest.score, format: "OSTF-Lite" } }, score), "manifest.json", "/score/format"],
    [pack({ ...manifest, score: boundDescriptor }, member), project.scorePath, "/version"],
  ];
  for (const [archive, memberPath, pointer] of cases) {
    const report = await sdk.preflightEditionOstfp(archive, limits);
    assert.deepEqual(report.originalIdentity, await sdk.identifyBytes(archive, 65536));
    assert.equal(report.documentVersions, null);
    const expectedDeclarations = new Map([
      ["/packageVersion", { package: "1.4.0", score: "5.4.0" }],
      ["/score/version", { package: "2.0.0", score: "5.4.0" }],
      ["/version", { package: "2.0.0", score: "6.0.0" }],
    ]);
    assert.deepEqual(report.declaredVersions, expectedDeclarations.get(pointer) ?? null);
    assert.deepEqual(Object.fromEntries(Object.entries(report.operations).map(([key, row]) => [key, row.status])), {
      read: "blocked", preserve: "ready", edit: "blocked", preview: "blocked", offlineRender: "blocked", realTime: "blocked",
    });
    assert.equal(report.findings.length, 1);
    const { cause, ...finding } = report.findings[0];
    assert.deepEqual(finding, { code: "SDK.UNSUPPORTED_FORMAT", memberPath, pointer });
    assert.ok(cause);
  }
  assert.equal((await sdk.preflightEditionOstfp(original, limits)).operations.read.status, "ready");
});

test("edition preflight locates companion profile conflicts", async () => {
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
  const original = await readFile(new URL("../../../examples/sdk/portable-gain-linear.ostfp", import.meta.url));
  const project = await sdk.inspectEditionOstfp(original, limits);
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const index = manifest.documents.findIndex(row => row.role === "dsp");
  const descriptor = manifest.documents[index];
  const dsp = JSON.parse(Buffer.from(project.readMember(descriptor.path).copyBytes()));
  const bytes = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
  const packed = async ({ changes, replacement, extra } = {}) => {
    const documents = [...manifest.documents];
    const members = new Map([...documents, ...manifest.assets].map(row => [row.path, project.readMember(row.path)]));
    if (changes !== undefined || replacement !== undefined) {
      const row = { ...descriptor, ...changes };
      if (replacement !== undefined) {
        const member = bytes(JSON.stringify(replacement));
        row.sha256 = (await member.identify()).sha256;
        members.set(row.path, member);
      }
      documents[index] = row;
    }
    if (extra !== undefined) {
      const [row, payload] = extra;
      const member = bytes(payload);
      documents.push({ ...row, sha256: (await member.identify()).sha256 });
      members.set(row.path, member);
    }
    return writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
      bytes(JSON.stringify({ ...manifest, documents })), project.score.original, [...members], limits).copyBytes();
  };
  const appendix = { id: "extra", role: "supplement", path: "extra.json", family: "OSTF-Lite", version: "1.0.0" };
  const preparedSession = { ...appendix, role: "distributedSession", family: "OSTF-Prepared-Distributed-Session", version: "9.0.0" };
  const cases = [
    [{ changes: { version: "9.0.0" } }, "manifest.json", `/documents/${index}/version`, descriptor.id],
    [{ changes: { family: "Example-Other" } }, "manifest.json", `/documents/${index}/family`, descriptor.id],
    [{ replacement: { ...dsp, profileVersion: "9.0.0" } }, descriptor.path, "/profileVersion", descriptor.id],
    [{ replacement: { ...dsp, profile: "Example-Other" } }, descriptor.path, "/profile", descriptor.id],
    [{ replacement: { ...dsp, score: { ...dsp.score, formatVersion: "5.4.0" } } }, descriptor.path, "/score/formatVersion", descriptor.id],
    [{ extra: [appendix, '{"format":"OSTF-Lite","version":"9.0.0"}'] }, "extra.json", "/version", "extra"],
    [{ extra: [preparedSession, "{}"] }, "manifest.json", `/documents/${manifest.documents.length}/version`, "extra"],
  ];
  for (const [options, memberPath, pointer, targetId] of cases) {
    const archive = await packed(options);
    const report = await sdk.preflightEditionOstfp(archive, limits);
    assert.equal(report.findings.length, 1);
    const { cause, ...finding } = report.findings[0];
    assert.ok(cause);
    assert.deepEqual(finding, { code: "SDK.INVALID_MANIFEST", memberPath, pointer, targetId });
    assert.equal(report.operations.read.status, "blocked");
    assert.equal(report.operations.preserve.status, "ready");
    assert.deepEqual(report.originalIdentity, await sdk.identifyBytes(archive, limits.maxArchiveBytes));
  }
  const opaque = await packed({ extra: [{ ...appendix, family: "Example-Opaque" }, "raw payload"] });
  assert.equal((await sdk.preflightEditionOstfp(opaque, limits)).operations.read.status, "ready");
  const opened = await sdk.inspectEditionOstfp(opaque, limits);
  assert.deepEqual(opened.readMember("extra.json").copyBytes(), bytes("raw payload").copyBytes());
  assert.deepEqual(opened.original.copyBytes(), opaque);
});

test("edition preflight distinguishes missing and duplicate stored member paths", async () => {
  const score = await readFile(new URL("../../../examples/6.0/a-path-into-the-chorus.ostf", import.meta.url));
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
  const project = await sdk.packageScore(score, limits, "stored-assets", "Stored assets");
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  for (const [path, cause] of [["assets/retained.wav", "is absent from the ZIP"],
    [project.scorePath, "is declared more than once"]]) {
    manifest.assets = [{ id: "retained", path, purpose: "audioSource", mediaType: "audio/wav",
      sha256: manifest.score.sha256, sizeBytes: 44 }];
    const archive = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
      sdk.ByteSequence.capture(Buffer.from(JSON.stringify(manifest)), limits.maxExpandedBytes), project.score.original, [], limits);
    const source = archive.copyBytes();
    const result = await sdk.preflightEditionOstfp(source, limits);
    assert.deepEqual(result.findings[0], { code: "SDK.INVALID_MANIFEST", cause: `Declared member "${path}" ${cause}.`,
      memberPath: "manifest.json", pointer: "/assets/0/path", targetId: "retained" });
    assert.equal(result.operations.preview.status, "blocked");
    assert.equal(result.operations.preserve.status, "ready");
    assert.deepEqual(result.originalIdentity, await archive.identify());
    assert.deepEqual(source, archive.copyBytes());
  }
});

test("edition preflight locates missing external assets", async () => {
  const score = await readFile(new URL("../../../examples/6.0/a-path-into-the-chorus.ostf", import.meta.url));
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
  const project = await sdk.packageScore(score, limits, "external-assets", "External assets");
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const optional = { id: "optional-preset", uri: "https://example.invalid/preset", purpose: "pluginPreset",
    authorizationRequired: true, onMissing: "warn" };
  const payload = Buffer.from("required external bytes");
  const { sha256 } = await sdk.ByteSequence.capture(payload, limits.maxExpandedBytes).identify();
  for (const onMissing of ["warn", "fail"]) {
    manifest.externalAssets = [optional, { ...optional, id: "required-audio", purpose: "audioSource", onMissing, sha256 }];
    const archive = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
      sdk.ByteSequence.capture(Buffer.from(JSON.stringify(manifest)), limits.maxExpandedBytes), project.score.original, [], limits);
    const source = archive.copyBytes();
    const report = await sdk.preflightEditionOstfp(source, limits);
    assert.deepEqual(report.originalIdentity, await archive.identify());
    assert.equal(report.operations.preserve.status, "ready");
    const finding = report.findings.at(-1);
    assert.deepEqual([finding.memberPath, finding.pointer, finding.targetId],
      ["manifest.json", "/externalAssets/1", "required-audio"]);
    if (onMissing === "fail") {
      assert.equal(finding.code, "SDK.UNRESOLVED_RESOURCE");
      assert.equal(report.operations.read.status, "blocked");
      assert.equal(Object.hasOwn(report, "scoreOverview"), false);
      const partial = await sdk.preflightEditionOstfp(source, limits, undefined, { includeScoreOverview: true });
      assert.equal(partial.operations.read.status, "blocked");
      assert.deepEqual(partial.operations.readScore, { status: "ready", reason: "bounded-score-overview" });
      assert.deepEqual(partial.scoreOverview, {
        memberPath: project.scorePath, version: project.score.version, title: project.score.title,
        ppq: project.score.ppq, identity: await project.score.original.identify(),
      });
      const stale = { ...manifest, score: { ...manifest.score, sha256: "0".repeat(64) } };
      const staleBytes = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
        sdk.ByteSequence.capture(Buffer.from(JSON.stringify(stale)), limits.maxExpandedBytes), project.score.original, [], limits);
      const invalidScore = await sdk.preflightEditionOstfp(staleBytes.copyBytes(), limits, undefined, { includeScoreOverview: true });
      assert.equal(invalidScore.operations.readScore.status, "blocked");
      assert.equal(invalidScore.scoreOverview, null);
      const validation = await sdk.validateEditionOstfp(source, limits);
      assert.deepEqual([validation.errorMemberPath, validation.errorPointer], ["manifest.json", "/externalAssets/1"]);
      const supplied = new Map([["required-audio", payload]]);
      const mutable = Uint8Array.from(payload);
      const pending = sdk.inspectEditionOstfp(source, limits, new Map([["required-audio", mutable]]));
      mutable.fill(0);
      const opened = await pending;
      assert.deepEqual(opened.original.copyBytes(), source);
      assert.deepEqual(opened.memberPaths, project.memberPaths);
      assert.deepEqual(opened.unresolvedExternalAssetIds, ["optional-preset"]);
      assert.equal((await sdk.validateEditionOstfp(source, limits, supplied)).error, null);
      const restored = await sdk.preflightEditionOstfp(source, limits, supplied);
      assert.equal(restored.operations.read.status, "ready");
      assert.equal(restored.operations.offlineRender.status, "requires-check");
      assert.deepEqual(restored.originalIdentity, report.originalIdentity);
      for (const [values, targetId, pointer, code] of [
        [new Map([["required-audio", Buffer.from("bad")]]), "required-audio", "/externalAssets/1/sha256", "SDK.STALE_ARTIFACT"],
        [new Map([...supplied, ["optional-preset", payload]]), "optional-preset", "/externalAssets/0/sha256", "SDK.UNRESOLVED_RESOURCE"],
        [new Map([...supplied, ["unknown", payload]]), "unknown", "/externalAssets", "SDK.UNRESOLVED_RESOURCE"],
        [new Map([["required-audio", new Uint8Array(65537)]]), "required-audio", "/externalAssets", "SDK.RESOURCE_LIMIT"],
      ]) {
        const rejected = await sdk.preflightEditionOstfp(source, limits, values);
        const finding = rejected.findings[0];
        assert.deepEqual([finding.targetId, finding.pointer, finding.code], [targetId, pointer, code]);
        assert.equal(rejected.operations.read.status, "blocked");
        assert.deepEqual(rejected.originalIdentity, report.originalIdentity);
      }
    } else {
      assert.equal(finding.code, "unresolved-external-asset");
      assert.equal(report.operations.read.status, "ready");
      assert.equal(report.findings[0].pointer, "/externalAssets/0");
    }
  }
});

test("Expression lane samples retain the declared source clock and bound vocabulary", async () => {
  const vector = JSON.parse(await readFile(new URL("../../fixtures/expression-source-lanes.json", import.meta.url)));
  const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/" + vector.project, import.meta.url));
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const fixed = await sdk.inspectOstfp(source, limits);
  const draft = await sdk.migrateOstfpToNativeDraft(source, limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  for (const project of [fixed, await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits)]) {
    for (const row of vector.cases) {
      const sample = await sdk.sampleExpressionSourceLane(project, row.lane, row.tick, 3);
      assert.equal(sample.value, row.value);
      assert.equal(sample.dimensionId, vector.dimension);
      assert.equal(sample.unit, vector.unit);
      assert.equal(sample.expressionSha256, (await project.readMember(sample.path).identify()).sha256);
      assert.deepEqual(sample.target.refs, [{ domain: "core", type: "track", id: "lite.melody" }]);
    }
    await assert.rejects(sdk.sampleExpressionSourceLane(project, "energy.main", 0, 2), errorCode("SDK.RESOURCE_LIMIT"));
    await assert.rejects(sdk.sampleExpressionSourceLane(project, "absent", 0, 3), errorCode("SDK.UNRESOLVED_RESOURCE"));
    assert.equal(JSON.parse(Buffer.from(project.score.original.copyBytes())).tracks[0].clips[0].notes[0].velocity, 80);
  }
  for (const testCase of vector.refusals) {
    const doc = JSON.parse(Buffer.from(fixed.readMember("expression.json").copyBytes()));
    const parent = testCase.path.slice(0, -1).reduce((value, key) => value[key], doc);
    parent[testCase.path.at(-1)] = testCase.value;
    const project = await rebindTestCompanion(fixed, doc, limits);
    await assert.rejects(sdk.sampleExpressionSourceLane(project, "energy.main", 0, 3), errorCode(testCase.code));
  }
});

test("Expression velocity reports compute proposals and preserve unresolved conflicts", async () => {
  const cases = JSON.parse(await readFile(new URL("../../fixtures/expression-velocity.json", import.meta.url)));
  const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/" + cases.basis, import.meta.url));
  const limits = {maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100};
  const fixed = await sdk.inspectOstfp(source, limits);
  const draft = await sdk.migrateOstfpToNativeDraft(source, limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  for (const project of [fixed, await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits)]) {
    const base = await project.original.identify();
    const authorize = request => {
      assert.deepEqual(request, {archiveSha256: base.sha256, trackId: "lite.melody", clipId: "lite.clip.1",
        noteId: "lite.note.1.1", atTick: 0, velocity: 60});
      return true;
    };
    const measured = await sdk.interpretExpressionVelocity(project, "velocity.main", "measured", 3, authorize);
    assert.equal(measured.report.basis, "implementation-report");
    assert.deepEqual(measured.report.evaluations, [{mappingId: "velocity.note1", status: "proposed", contributingLaneIds: ["energy.main"], reasonCodes: [], value: 60}]);
    const blocked = await sdk.interpretExpressionVelocity(project, "velocity.main", "protected", 3, () => false);
    assert.deepEqual(blocked.report.evaluations[0].reasonCodes, ["protected-or-strict-constraint"]);
    const conflict = await sdk.interpretExpressionVelocity(project, cases.interpretation, "tied", 4, () => assert.fail("unresolved"));
    assert.deepEqual(conflict.report.evaluations, [{mappingId: "velocity.conflict.note1", status: "unresolved",
      contributingLaneIds: ["energy.main","energy.alternate"], reasonCodes: ["priority-tie"]}]);
    await assert.rejects(sdk.interpretExpressionVelocity(project, cases.interpretation, "short", 3, authorize), errorCode("SDK.RESOURCE_LIMIT"));
    assert.equal(JSON.parse(Buffer.from(project.score.original.copyBytes())).tracks[0].clips[0].notes[0].velocity, 80);
  }
  for (const fixture of cases.cases) {
    const doc = JSON.parse(Buffer.from(fixed.readMember("expression.json").copyBytes()));
    for (const [path, replacement] of fixture.edits) {
      const keys = path.split(".");
      keys.slice(0, -1).reduce((v,k) => v[k], doc)[keys.at(-1)] = replacement;
    }
    const project = await rebindTestCompanion(fixed, doc, limits);
    const {report} = await sdk.interpretExpressionVelocity(project, cases.interpretation, "measured", 4, () => true);
    assert.deepEqual(report.evaluations, [{mappingId:"velocity.conflict.note1", contributingLaneIds: fixture.lanes,
      status: fixture.reason ? "unresolved" : "proposed", reasonCodes: fixture.reason ? [fixture.reason] : [],
      ...(fixture.value === undefined ? {} : {value: fixture.value})}], fixture.id);
  }
});

async function rebindTestCompanion(fixed, doc, limits, role = "expression", amendManifest = () => {}) {
  const capture = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), 100000);
  const member = capture(doc);
  const manifest = JSON.parse(Buffer.from(fixed.readMember("manifest.json").copyBytes()));
  const descriptor = manifest.documents.find(row => row.role === role);
  descriptor.sha256 = (await member.identify()).sha256;
  amendManifest(manifest);
  const companions = [...manifest.documents, ...manifest.assets].map(({path}) =>
    [path, path === descriptor.path ? member : fixed.readMember(path)]);
  const zip = writeStoredOstfp(fixed.scorePath, fixed.readMember("mimetype"), capture(manifest), fixed.score.original,
    companions, limits);
  return sdk.inspectOstfp(zip.copyBytes(), limits);
}

test("serial hard clip checks parameter limits and retains the first numerical failure", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-hard-clip.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
  const project = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = JSON.parse(Buffer.from(project.readMember("dsp.json").copyBytes()));
  for (const variant of fixture.parameterCases) {
    const doc = structuredClone(template);
    const graph = doc.graphs[0];
    const node = graph.nodes[0];
    const channels = variant.channels ?? 2;
    graph.channels = graph.inputs[0].channels = node.channels = channels;
    if (variant.withGainAndDelay) {
      graph.nodes.push({id: "level", kind: "gain", channels, gain: 2},
        {id: "late", kind: "delay", channels, delayFrames: 1});
      graph.connections[0].to.id = "level";
      graph.connections[1].from.id = "late";
      for (const [from, to] of [["level", node.id], [node.id, "late"]]) {
        graph.connections.push({from: {kind: "node", id: from}, to: {kind: "node", id: to, port: "in"}});
      }
    }
    Object.assign(node, variant.set);
    if (variant.remove) delete node[variant.remove];
    const modified = await rebindTestCompanion(project, doc, limits, "dsp");
    const values = variant.input ?? [0.75, -0.75];
    const input = Buffer.alloc(8 * values.length);
    values.forEach((v, i) => input.writeDoubleLE(v === "max-finite" ? Number.MAX_VALUE : v, i * 8));
    const options = {channels, sampleRateHz: 48000, includeTail: false, maxFrames: values.length / channels,
      maxNodeSamples: graph.nodes.length * values.length, maxDelaySamples: variant.withGainAndDelay ? channels : 0};
    const render = () => sdk.renderPortableDspSerial(modified, fixture.graph, input, options);
    if (variant.error) await assert.rejects(render(), errorCode(variant.error), variant.name);
    else {
      const result = await render();
      assert.deepEqual(result.failure, variant.failure ?? null, variant.name);
      const expected = Buffer.alloc(8 * variant.output.length);
      variant.output.forEach((v, i) => expected.writeDoubleLE(v, i * 8));
      assert.deepEqual(Buffer.from(result.output.copyBytes()), expected, variant.name);
    }
  }
});

test("serial Portable DSP renders stereo gains, reset delays, tail and partial output", async () => {
  const {renderPortableDspSerial} = installedSdk
    ? await importSdk("rendering-entry.js")
    : await import("ostf-sdk-development/rendering");
  assert.equal(renderPortableDspSerial, sdk.renderPortableDspSerial);
  const source = await readFile(new URL("../../../examples/sdk/serial-delay.ostfp", import.meta.url));
  const limits = {maxArchiveBytes: 1000000, maxExpandedBytes: 1000000, maxMembers: 25};
  const fixed = await sdk.inspectOstfp(source, limits);
  const draft = await sdk.migrateOstfpToNativeDraft(source, limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  function f64(values) {
    const bytes = Buffer.alloc(8 * values.length);
    values.forEach((v, i) => bytes.writeDoubleLE(v, 8 * i));
    return bytes;
  }
  const input = f64([1, -0.5, 0.25, -1, -0, Number.MIN_VALUE]);
  const expected = f64([0, 0, 0, 0, -2, 1, -0.5, 2, 0, 0]);
  const options = {channels: 2, sampleRateHz: 48000, includeTail: true, maxFrames: 5, maxNodeSamples: 20, maxDelaySamples: 4};
  for (const project of [fixed, await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits)]) {
    const render = (bytes, change) => renderPortableDspSerial(project, "delayed-inversion", bytes, {...options, ...change});
    const result = await render(input);
    assert.equal(result.status, "complete");
    assert.equal(result.completedFrames, 5);
    assert.equal(result.compensationFrames, 1);
    assert.deepEqual(result.archiveIdentity, await project.original.identify());
    assert.deepEqual(result.inputIdentity, await identifyBytes(input, input.length));
    assert.deepEqual(Buffer.from(result.output.copyBytes()), expected);
    assert.deepEqual(Buffer.from((await render(input, {includeTail: false})).output.copyBytes()), expected.subarray(0, 48));
    for (const change of [{maxNodeSamples: 19}, {maxDelaySamples: 3}, {maxFrames: 4}]) {
      await assert.rejects(render(input, change), errorCode("SDK.RESOURCE_LIMIT"));
    }
    for (const [change, pointer] of [[{sampleRateHz: 44100}, "/invocation/sampleRateHz"],
      [{channels: 1, maxFrames: 8}, "/invocation/channels"]]) {
      await assert.rejects(render(input, change),
        error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT" && error.pointer === pointer);
    }
    await assert.rejects(renderPortableDspSerial(project, "missing", input, options),
      error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE" && error.pointer === "/graphId");
    for (const [bad, nodeId] of [[Infinity, null],[Number.MAX_VALUE, "level"]]) {
      const partial = await render(f64([1, 0, 0.25, bad]));
      assert.equal(partial.status, "partial");
      assert.deepEqual(partial.failure, {frame: 1, channel: 1, nodeId});
      assert.deepEqual(Buffer.from(partial.output.copyBytes()), f64([0, 0]));
    }
  }
  const other = await sdk.inspectOstfp(await readFile(new URL("../../../reference/ostf-5.4.0/examples/04-portable-dsp.ostfp", import.meta.url)), limits);
  await assert.rejects(sdk.renderPortableDspSerial(other, "portable-chain", input, options), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("bound equality claims yield fresh measured Reproducibility observations", async () => {
  const cases = JSON.parse(await readFile(new URL("../../fixtures/reproducibility-equality.json", import.meta.url)));
  const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/" + cases.project, import.meta.url));
  const limits = {maxArchiveBytes: 100000, maxExpandedBytes: 100000, maxMembers: 25};
  const project = await sdk.inspectOstfp(source, limits);
  const actor = {observationId: "test.observed", environmentId: "test.environment", observer: "OSTF conformance test",
    operatingSystem: process.platform, architecture: process.arch};
  for (const c of cases.claims) {
    const result = await sdk.recordPackagedEqualityObservation(project, c.id, actor, c.bytes);
    const {environment, observation} = result;
    assert.equal(result.reportSha256, (await project.readMember(result.path).identify()).sha256);
    assert.deepEqual(result.archiveIdentity, await project.original.identify());
    assert.equal(observation.environmentId, environment.id);
    assert.deepEqual(environment.platform, {operatingSystem: process.platform, architecture: process.arch});
    assert.equal(observation.claimId, c.id);
    assert.equal(observation.basis, "independent-evaluation");
    assert.equal(observation.status, c.value ? "met" : "unmet");
    assert.ok(Number.isFinite(Date.parse(observation.observedAt)));
    assert.deepEqual(observation.evidenceResourceIds, c.resources);
    assert.deepEqual(observation.measurements, [{metric: c.metric, value: c.value, unit: "boolean"}]);
    await assert.rejects(sdk.recordPackagedEqualityObservation(project, c.id, actor, c.bytes - 1), errorCode("SDK.RESOURCE_LIMIT"));
  }
  for (const override of [{observationId:"expected-retention"}, {environmentId:"illustrative-environment"}]) {
    await assert.rejects(sdk.recordPackagedEqualityObservation(project, "retain-a", {...actor,...override}, 25), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.ok(JSON.parse(Buffer.from(project.readMember("reproducibility.json").copyBytes())).observations.every(o => o.status === "not-run"));
});

test("authoring an Efficient Exchange proposal binds both closed snapshots and checks the declared edit", async () => {
  const limits = { maxArchiveBytes: 100000, maxExpandedBytes: 100000, maxMembers: 10,
    maxProposalBytes: 10000, maxInventoryBytes: 10000, maxRecordBytes: 30000, maxMessageBytes: 30000 };
  const fixture = JSON.parse(await readFile(new URL("../../../reference/ostf-5.4.0/examples/08-efficient-exchange.json", import.meta.url)));
  const bytes = data => ByteSequence.capture(data, limits.maxExpandedBytes);
  const artifact = name => bytes(Buffer.from(fixture.artifacts.find(row => row.id === name).dataBase64, "base64"));
  const snapshot = name => writeStoredOstfp("score.ostf", bytes(Buffer.from("application/vnd.ostf-project+zip")),
    artifact(name + "-manifest"), artifact(name + "-score"), [], limits).copyBytes();
  const before = snapshot("base"), after = snapshot("result");
  const intent = JSON.parse(await readFile(new URL("../../../examples/sdk/score-proposal-intent.json", import.meta.url)));
  const make = (plan, overrides = {}) => sdk.makeEfficientProposal(before, after, Buffer.from(JSON.stringify(plan)), { ...limits, ...overrides });
  const authored = await make(intent);
  assert.equal(authored.proposalIdentity.sha256, "349cdf46b53eeea51122260a04f05f19b9ab2174678b696e894b5b906a346ce1");
  assert.deepEqual(authored.documentScopes, [{ path: "score.ostf", status: "checked" }]);
  const pinned = JSON.parse(Buffer.from(artifact("proposal").copyBytes()));
  const body = JSON.parse(Buffer.from(authored.proposalBytes.copyBytes()));
  assert.deepEqual(body.documents, pinned.documents);
  assert.deepEqual(body.recipes, []);
  const receiver = await sdk.inspectEfficientProposal(authored.original.copyBytes(), limits.maxMessageBytes,
    limits.maxProposalBytes, limits.maxInventoryBytes, [authored.baseInventory, authored.resultInventory]);
  assert.deepEqual(receiver.proposalIdentity, authored.proposalIdentity);
  assert.equal(receiver.memberChangesChecked, true);
  const blobs = new Map();
  for (const member of [bytes(Buffer.from("application/vnd.ostf-project+zip")), artifact("base-score"), artifact("result-score"),
    artifact("base-manifest"), artifact("result-manifest")]) blobs.set((await member.identify()).sha256, member);
  const prepared = await sdk.checkEfficientProposalResources(authored.original.copyBytes(), limits.maxMessageBytes,
    limits.maxProposalBytes, limits.maxInventoryBytes, [authored.baseInventory, authored.resultInventory], blobs, limits);
  assert.equal(prepared.state, "local-checks-passed");
  await make(intent, { maxMessageBytes: authored.original.byteLength });
  await assert.rejects(make(intent, { maxMessageBytes: authored.original.byteLength - 1 }), errorCode("SDK.RESOURCE_LIMIT"));
  const modify = patch => ({ ...intent, documents: [{ ...intent.documents[0], ...patch }] });
  await assert.rejects(make(modify({ allowedPointers: ["/song/title"] })), errorCode("SDK.INVALID_STRUCTURE"));
  await assert.rejects(make(modify({ protectedPointers: ["/song/title"] })), errorCode("SDK.INVALID_STRUCTURE"));
  await assert.rejects(make({ ...intent, documents: [] }), errorCode("SDK.INVALID_STRUCTURE"));
  const manifest = JSON.parse(Buffer.from(artifact("base-manifest").copyBytes()));
  const score = JSON.parse(Buffer.from(artifact("base-score").copyBytes()));
  const path = "assets/lyrics.txt", content = bytes(Buffer.from("Original lyrics\n"));
  const asset = await content.identify();
  score.resources.push({ id: "lyrics-text", kind: "text", uri: path, sha256: asset.sha256 });
  const scoreBytes = bytes(Buffer.from(JSON.stringify(score)));
  manifest.score.sha256 = (await scoreBytes.identify()).sha256;
  manifest.assets.push({ id: "attachment", path, purpose: "scoreAttachment", mediaType: "text/plain",
    sha256: asset.sha256, sizeBytes: asset.byteLength });
  manifest.bindings.push({ documentPath: "score.ostf", resourceId: "lyrics-text", resourceKind: "coreResource", assetId: "attachment" });
  const extended = writeStoredOstfp("score.ostf", bytes(Buffer.from("application/vnd.ostf-project+zip")),
    bytes(Buffer.from(JSON.stringify(manifest))), scoreBytes, [[path, content]], limits).copyBytes();
  for (const [left, right, operation] of [[before, extended, "add"], [extended, before, "remove"]]) {
    const change = { ...intent, documents: [{ path: "score.ostf", operation: "replace", allowedPointers: ["/resources"],
      protectedPointers: ["/timeline"] }], assets: [{ path, operation }] };
    const output = await sdk.makeEfficientProposal(left, right, Buffer.from(JSON.stringify(change)), limits);
    const rows = JSON.parse(Buffer.from(output.proposalBytes.copyBytes())).assets;
    assert.deepEqual(rows, [{ path, operation, [operation === "add" ? "resultSha256" : "expectedSha256"]: asset.sha256 }]);
    await assert.rejects(sdk.makeEfficientProposal(left, right, Buffer.from(JSON.stringify({ ...change, assets: [] })), limits),
      errorCode("SDK.INVALID_STRUCTURE"));
  }
});

test("musical projections preserve shared bytes and omit only identified history", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const vectors = JSON.parse(await readFile(new URL("../../fixtures/musical-snapshot-projection.json", import.meta.url)));
  const load = name => readFile(new URL("../../../reference/ostf-5.4.0/examples/" + name + ".ostfp", import.meta.url));
  const project = bytes => sdk.projectOstfpMusicalSnapshot(bytes, limits);
  const json = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limits.maxExpandedBytes);
  for (const vector of vectors) {
    const source = await load(vector.source);
    const parent = await sdk.inspectOstfp(source, limits);
    const result = await project(source);
    const snapshot = result.snapshot;
    assert.deepEqual(Buffer.from(result.original.copyBytes()), source);
    assert.deepEqual(result.omittedMemberPaths, vector.omitted);
    assert.equal((await snapshot.original.identify()).sha256, vector.outputSha256);
    assert.deepEqual([...snapshot.memberPaths].sort(), parent.memberPaths.filter(p => !vector.omitted.includes(p)).sort());
    for (const path of snapshot.memberPaths.filter(p => p !== "manifest.json")) {
      assert.deepEqual(snapshot.readMember(path).copyBytes(), parent.readMember(path).copyBytes());
    }
    const inventory = await sdk.makeMusicalSnapshotInventory(snapshot.original.copyBytes(), limits, 100000, 300000);
    assert.equal(inventory.inventory.kind, "musical-snapshot");
    if (vector.source !== "10-generative-portable-project") continue;
    const manifest = JSON.parse(Buffer.from(parent.readMember("manifest.json").copyBytes()));
    const history = manifest.documents.find(row => row.role === "generation");
    const doc = JSON.parse(Buffer.from(parent.readMember(history.path).copyBytes()));
    const asset = manifest.assets.find(row => row.path === "resources/two-tap.f64le");
    doc.resources.push({ id: "history-coefficients", kind: "other", uri: asset.path,
      sha256: asset.sha256, byteLength: asset.sizeBytes, mediaType: asset.mediaType });
    const changed = json(doc);
    history.sha256 = (await changed.identify()).sha256;
    manifest.bindings.push({ documentPath: history.path, resourceId: "history-coefficients",
      resourceKind: "generationResource", assetId: asset.id });
    const transferPath = "exchange/request.json";
    const transfer = json({ protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0", operation: "inventoryRequest",
      messageId: "request-inventory", payload: { projectId: manifest.projectId } });
    manifest.documents.push({ id: "transfer", role: "supplement", path: transferPath, family: "OSTF-Efficient-Exchange",
      version: "1.0.0", required: false, sha256: (await transfer.identify()).sha256 });
    const replacements = new Map([[history.path, changed], [transferPath, transfer]]);
    const repack = () => writeStoredOstfp(parent.scorePath, parent.readMember("mimetype"), json(manifest), parent.score.original,
      [...manifest.documents, ...manifest.assets].map(row => [row.path, replacements.get(row.path) ?? parent.readMember(row.path)]), limits);
    const shared = await project(repack().copyBytes());
    assert.ok(shared.omittedMemberPaths.includes(transferPath));
    assert.deepEqual(shared.snapshot.resolveResource("dsp.json", "dspResource", "two-tap-coefficients").copyBytes(),
      parent.readMember(asset.path).copyBytes());
    assert.equal(JSON.parse(Buffer.from(shared.snapshot.readMember("manifest.json").copyBytes())).bindings
      .filter(row => row.assetId === asset.id).length, 1);
    manifest.extensions = { "org.example.history": { assetId: "request-bytes" } };
    await assert.rejects(project(repack().copyBytes()), errorCode("SDK.UNSUPPORTED_FORMAT"));
  }
  await assert.rejects(project(await load("04-portable-dsp")), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("history-free snapshot inventories bind every active musical owner", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const parent = await readFile(new URL("../../../reference/ostf-5.4.0/examples/10-generative-portable-project.ostfp", import.meta.url));
  const make = source => sdk.makeMusicalSnapshotInventory(source, limits, 100000, 300000);
  const full = await sdk.makeFullProjectInventory(parent, limits, 100000, 300000);
  await assert.rejects(make(parent), errorCode("SDK.UNSUPPORTED_FORMAT"));
  assert.throws(() => new EfficientCommitHost(full.inventory, 1), errorCode("SDK.INVALID_ARGUMENT"));
  const relabeled = JSON.parse(Buffer.from(full.inventory.inventoryBytes.copyBytes()));
  relabeled.kind = "musical-snapshot";
  const value = Buffer.from(JSON.stringify(relabeled));
  const identity = await sdk.identifyBytes(value, value.length);
  const record = Buffer.from(JSON.stringify({ ...identity, dataBase64: value.toString("base64"), value: relabeled }));
  await assert.rejects(sdk.inspectBoundInventory(record, 300000, 100000), errorCode("SDK.INVALID_STRUCTURE"));
  const original = full.project.readMember("contexts/base.ostfp");
  const { project, inventory } = await make(original.copyBytes());
  assert.deepEqual(project.original.copyBytes(), original.copyBytes());
  assert.equal(inventory.kind, "musical-snapshot");
  assert.equal(inventory.inventoryIdentity.sha256, "ae80ab651c94894799b2bcaaea0c03da45dc8655262d2b5548bd15cb3d409b3e");
  assert.equal(new EfficientCommitHost(inventory, 1).current(), inventory);
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  assert.deepEqual(manifest.documents.map(doc => doc.role).sort(), ["dsp", "expression", "productionSession"]);
  const extra = { ...manifest.assets[0], id: "unowned", path: "assets/unowned.bin" };
  const data = project.readMember(manifest.assets[0].path);
  manifest.assets.push(extra);
  const archive = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(Buffer.from(JSON.stringify(manifest)), 100000), project.score.original,
    [...manifest.documents, ...manifest.assets].map(row => [row.path, row.id === extra.id ? data : project.readMember(row.path)]), limits);
  await assert.rejects(make(archive.copyBytes()), errorCode("SDK.UNRESOLVED_RESOURCE"));
});

test("closed full-project inventories retain every member and its original identity", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const example = name => readFile(new URL("../../../reference/ostf-5.4.0/examples/" + name + ".ostfp", import.meta.url));
  const make = (source, inner = 100000, outer = 300000) => sdk.makeFullProjectInventory(source, limits, inner, outer);
  for (const name of ["03-musical-expression", "04-portable-dsp", "05-dsp-fallback", "09-reproducibility",
    "10-generative-portable-project", "12-generation-candidate"]) {
    const source = await example(name);
    const { inventory, project } = await make(source);
    assert.deepEqual(Buffer.from(project.original.copyBytes()), source);
    assert.equal(inventory.kind, "full-project");
    const record = JSON.parse(Buffer.from(inventory.original.copyBytes()));
    assert.deepEqual(Buffer.from(record.dataBase64, "base64"), Buffer.from(inventory.inventoryBytes.copyBytes()));
    assert.deepEqual(record.value.manifest, JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes())));
    assert.deepEqual(inventory.members.map(row => row.path).sort(), [...project.memberPaths].sort());
    assert.ok(inventory.availability.every(row => row.status === "verified"));
    assert.ok(inventory.bindingEvidence.every(row => row.status === "matched-declaration"));
    for (const { path, sha256, byteLength } of inventory.members) {
      assert.deepEqual(await project.readMember(path).identify(), { sha256, byteLength });
    }
    if (name !== "04-portable-dsp") continue;
    assert.equal(inventory.inventoryIdentity.sha256, "45a9d567c3ce771e40b074c7ca61d53d1a1520ef46fd4c2545c582ca8aad36c0");
    const inner = inventory.inventoryBytes.byteLength, outer = inventory.original.byteLength;
    assert.deepEqual((await make(source, inner, outer)).inventory.original.copyBytes(), inventory.original.copyBytes());
    await assert.rejects(make(source, inner - 1, outer), errorCode("SDK.RESOURCE_LIMIT"));
    await assert.rejects(make(source, inner, outer - 1), errorCode("SDK.RESOURCE_LIMIT"));
    const manifest = record.value.manifest;
    const bytes = data => ByteSequence.capture(Buffer.from(data), 100000);
    const opaque = bytes([0xf0, 0x00, 0x43]);
    const path = "extras/opaque.bin";
    const descriptor = { id: "extra", path, family: "example.opaque", version: "1.0.0", role: "supplement",
      required: false, sha256: (await opaque.identify()).sha256 };
    manifest.documents.push(descriptor);
    const repack = () => writeStoredOstfp(project.scorePath, project.readMember("mimetype"), bytes(JSON.stringify(manifest)),
      project.score.original, [...manifest.documents, ...manifest.assets].map(row =>
        [row.path, row.path === path ? opaque : project.readMember(row.path)]), limits).copyBytes();
    const extra = await make(repack());
    assert.equal(extra.inventory.members.find(row => row.path === path).mediaType, "application/octet-stream");
    assert.deepEqual(extra.project.readMember(path).copyBytes(), opaque.copyBytes());
    descriptor.required = true;
    await assert.rejects(make(repack()), errorCode("SDK.UNSUPPORTED_FORMAT"));
    descriptor.required = false;
    manifest.externalAssets = [{ id: "remote", uri: "https://example.invalid/media", purpose: "other",
      onMissing: "warn", authorizationRequired: true }];
    await assert.rejects(make(repack()), errorCode("SDK.UNRESOLVED_RESOURCE"));
  }
});

test("MIDI Comp migration requires a resolvable saved selection in Core and OSTFP", async () => {
  const candidate = await readFile(new URL("../../../examples/sdk/midi-take-selection.candidate.ostf", import.meta.url));
  const limits = { maxArchiveBytes: 50000, maxExpandedBytes: 50000, maxMembers: 10 };
  const max = limits.maxExpandedBytes;
  const base = (await sdk.projectCandidateCoreToBaseline(candidate, max)).output;
  const draft = await sdk.migrateCoreToNativeDraft(base.copyBytes(), max);
  const replay = await sdk.migrateDraftCoreToCandidate(draft.output.copyBytes(), max);
  assert.deepEqual(Buffer.from(replay.output.copyBytes()), candidate);
  const scorePath = "arrangement/melody.ostf";
  const bytes = value => ByteSequence.capture(Buffer.from(value), max);
  const pointer = "/takeGroups/0/activeCompId";
  const finding = { code: "unresolved-active-comp", pointer };
  for (const valid of [true, false]) {
    const fixed = JSON.parse(Buffer.from(base.copyBytes()));
    if (!valid) fixed.takeGroups[0].activeCompId = "absent";
    const score = bytes(JSON.stringify(fixed));
    const inventory = await sdk.inspectCoreMigrationSource(score.copyBytes(), max);
    assert.deepEqual(inventory.blockers.filter(row => row.code !== "target-format-not-finalized"), valid ? [] : [finding]);
    assert.deepEqual(inventory.original.copyBytes(), score.copyBytes());
    const manifest = bytes(JSON.stringify({ packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "takes",
      title: "MIDI takes", score: { path: scorePath, format: "OSTF", version: "5.4.0", sha256: (await score.identify()).sha256 },
      documents: [], assets: [], bindings: [] }));
    const archive = writeStoredOstfp(scorePath, bytes("application/vnd.ostf-project+zip"), manifest, score, [], limits);
    const plan = sdk.planNativeOstfpMigration(await sdk.inspectOstfpMigrationSource(archive.copyBytes(), limits));
    assert.equal(plan.eligible, valid);
    assert.deepEqual(plan.blockers, valid ? [] : [{ ...finding, path: scorePath }]);
    assert.deepEqual(plan.original.copyBytes(), archive.copyBytes());
    if (valid) {
      const result = await sdk.migrateOstfpToNativeDraft(archive.copyBytes(), limits);
      assert.equal(result.inspection.scorePath, scorePath);
    } else {
      await assert.rejects(sdk.migrateCoreToNativeDraft(score.copyBytes(), max), errorCode("SDK.UNSUPPORTED_FORMAT"));
      await assert.rejects(sdk.migrateOstfpToNativeDraft(archive.copyBytes(), limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
      const changed = JSON.parse(candidate);
      changed.takeGroups[0].activeCompId = "absent";
      await assert.rejects(sdk.projectCandidateCoreToBaseline(bytes(JSON.stringify(changed)).copyBytes(), max),
        errorCode("SDK.UNSUPPORTED_FORMAT"));
    }
  }
});
const { projectCandidateOstfpToBaseline, verifyCandidateAudioRenderMigration } = sdk;
const { validateCoreSpecialTrackReferences } = sdk;
const { inspectBaselineSessionStateEvent, projectDraftSessionLifecycleToBaseline, verifyBaselineSessionStateHistory } = sdk;
const { commitBaselineSessionStateEvent, initializeBaselineSessionHistory, readBaselineSessionHistory } = sdk;
const { checkImplementationOffer, inspectImplementationProfile, inspectImplementationProfileEvidence,
  recomputeImplementationObservationEquality, inspectPackagedObservationAvailability, recomputePackagedObservation,
  validateReproducibilityGraph, verifyImplementationObservationBindings } = sdk;
const { pcmWaveS16leDecoder, recomputeImplementationObservationPcm, PcmComparisonUnavailableError,
  verifyPackagedPcmAudit, verifyPackagedPcmAuditOrigins, verifyPcmAuditRecord, verifyPcmAuditScope } = installedSdk
  ? await importSdk("audio-analysis-entry.js")
  : await import("ostf-sdk-development/audio-analysis");
const { previewOstfpScoreTitleEdit, replaceOstfpScoreTitle } = sdk;
const { validateCoreResourceStructure, validateOstfpCoreResourceStructure, validateOstfpManifestAssetStructure, validateOstfpResourceStructure } = sdk;
const { extractOstfpInterchangeOriginal, validateCoreInterchange, validateOstfp, validateOstfpManifestStructure } = sdk;
const { authorMigratedGenerationContext, authorMigratedGenerationRequest, extractOstfpMigrationEvidence, inspectMigratedGenerationLineage, planOstfpGenerationReissue } = sdk;
const { DraftCandidateReportReissueError } = sdk;
const { authorMigratedReproducibilitySubject, restoreDraftMigrationSource } = sdk;
const { inspectCoreMigrationSource, inspectOstfpMigrationSource, matchesMigrationHistoryMember, planNativeOstfpMigration } = sdk;
const { migrateDraftOstfpToCandidate, validateBaselineActiveGenerationContext, attachBaselineGenerationContext, authorBaselineGenerationContext, authorBaselineProjectionProvenance, extractDraftOstfpBaselineBlockedCompanions, inspectDraftHistoryProject, inspectDraftHistorySnapshot, inspectDraftOstfpBaselineCompanions, inspectNativeCoreDraft, inspectNativeOstfpCandidate, inspectNativeOstfpDraft, inspectOstfp, migrateCoreToNativeDraft, migrateOstfpToNativeDraft, projectDraftCoreToBaseline, projectDraftOstfpToBaseline, validateNativeOstfpHistory } = sdk;
const { AudioModelPlaybackError, inspectDraftAudioRenderProvenance, validateCandidateAudioModel, validateDraftAudioModel, validateOstfpAudioModel, validateDraftAudioRenderMigrations, validateDraftAudioRenderScoreEdits,
  validateBaselineAudioRenderProjections, verifyBaselineAudioRenderProjection, verifyBaselinePreparedSessionProjection, verifyDraftAudioRenderMigration, verifyDraftAudioRenderScoreEdit } = sdk;
const { authorDraftEvidence, verifyDraftEvidence } = sdk;
const { attachDraftPackageEvidence, replaceDraftPackageTitleAndReissueEvidence, replaceDraftScoreTitleAndReissueEvidence, setDraftScoreSubtitleAndReissueEvidence } = sdk;
const { authorBaselinePreparedSession, attachDraftSessionSnapshot, authorDraftSessionSnapshot, verifyDraftSessionLifecycle, verifyDraftSessionSnapshot } = sdk;
const { evaluateDraftCoreTimeMap, evaluateDraftOstfpTimeMap } = sdk;
const { adoptDraftRenderReplacementCandidate, adoptDraftGenerationCandidate, initializeDraftAdoption, readDraftAdoption } = sdk;
const { verifyDraftRenderReplacementPackageScope, verifyDraftCandidateRenderReplacement, inspectDraftCandidateRenderDependencies, authorDraftGenerationCandidate, authorDraftGenerationOutcome, authorDraftGenerationRequest, verifyDraftGenerationNoteScope, verifyDraftGenerationOutcome, verifyDraftGenerationPackageScope, verifyDraftGenerationRequest } = sdk;

const vectors = JSON.parse(await readFile(new URL("../../fixtures/byte-cases.json", import.meta.url), "utf8"));

test("shared migration, baseline projection and Render adoption preserve exact artifacts", async () => {
  const fixture = JSON.parse(await readFile(new URL("../../fixtures/draft-interop-cases.json", import.meta.url), "utf8"));
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const example = (name, extension) => readFile(new URL(`../../../reference/ostf-5.4.0/examples/${name}.${extension}`, import.meta.url));
  const standalone = fixture.standaloneMigration;
  const coreBytes = await example(standalone.name, "ostf");
  const draftCore = await migrateCoreToNativeDraft(coreBytes, limits.maxExpandedBytes);
  assert.deepEqual(draftCore.originalIdentity, standalone.source);
  assert.deepEqual(draftCore.outputIdentity, standalone.output);
  const baselineCore = await projectDraftCoreToBaseline(draftCore.output.copyBytes(), limits.maxExpandedBytes);
  assert.deepEqual(baselineCore.output.copyBytes(), new Uint8Array(coreBytes));
  for (const vector of fixture.blockedMigration) {
    const input = await example(vector.name, "ostfp");
    const { plan, evidence } = await extractOstfpMigrationEvidence(input, limits);
    assert.equal(plan.eligible, false, vector.name);
    assert.deepEqual(plan.historyIdentity, vector.source);
    assert.deepEqual(plan.original.copyBytes(), new Uint8Array(input));
    assert.deepEqual(plan.blockers, [{ code: "draft-evidence-reissue-required", path: vector.path }]);
    assert.equal(evidence.length, 1);
    assert.equal(evidence[0].path, vector.path);
    const project = await inspectOstfp(input, limits);
    const member = project.readMember(vector.path);
    assert.deepEqual(evidence[0].identity, await member.identify());
    assert.deepEqual(evidence[0].original.copyBytes(), member.copyBytes());
    const bound = evidence[0].resources.filter(resource => resource.binding !== null);
    assert.deepEqual(bound.map(resource => resource.resourceId).sort(), vector.boundResourceIds);
    for (const resource of bound) {
      assert.deepEqual(resource.identity, await resource.binding.original.identify());
      assert.deepEqual(resource.binding.original.copyBytes(), project.readMember(resource.binding.assetPath).copyBytes());
    }
    const reissue = await planOstfpGenerationReissue(input, limits, limits);
    if (vector.name === "09-reproducibility") {
      const fresh = await authorMigratedReproducibilitySubject(input, limits,
        { documentPath: vector.path, claimId: "new-claim", maxDocumentBytes: 4096 });
      const verified = await verifyDraftEvidence(fresh.migration.output.copyBytes(), limits, fresh.evidence.copyBytes(), 4096);
      assert.equal(verified.binding.assertion, "unknown");
      assert.equal(verified.binding.id, "new-claim");
      assert.deepEqual(fresh.historicalDocumentIdentity, evidence[0].identity);
      assert.deepEqual(verified.binding.historicalSource.artifact, vector.source);
      assert.ok(!verified.project.memberPaths.includes(vector.path));
      assert.ok(bound.every(item => !verified.project.memberPaths.includes(item.binding.assetPath)));
      const history = verified.project.history.entries.find(row => row.id === "source");
      assert.deepEqual(verified.project.readMember(history.path).copyBytes(), new Uint8Array(input));
      const restored = await restoreDraftMigrationSource(fresh.migration.output.copyBytes(), limits, limits);
      assert.deepEqual(restored.outputIdentity, vector.source);
      assert.deepEqual(restored.output.copyBytes(), new Uint8Array(input));
      await assert.rejects(restoreDraftMigrationSource(fresh.migration.output.copyBytes(), limits,
        { ...limits, maxArchiveBytes: 1 }), errorCode("SDK.RESOURCE_LIMIT"));
      const shared = bound[0];
      const read = data => JSON.parse(new TextDecoder().decode(data.copyBytes()));
      const encode = value => ByteSequence.capture(new TextEncoder().encode(JSON.stringify(value)), limits.maxExpandedBytes);
      const sharedScore = read(project.score.original);
      sharedScore.resources.push({ id: "shared-ref", kind: "other", uri: "shared.json", sha256: shared.identity.sha256 });
      const score = encode(sharedScore);
      const manifest = read(project.readMember("manifest.json"));
      manifest.score.sha256 = (await score.identify()).sha256;
      manifest.bindings.push({ documentPath: project.scorePath, resourceKind: "coreResource", resourceId: "shared-ref",
        assetId: shared.binding.assetId });
      const document = read(member);
      document.score.sha256 = manifest.score.sha256;
      const updatedDocument = encode(document);
      manifest.documents.find(row => row.path === vector.path).sha256 = (await updatedDocument.identify()).sha256;
      const fixedPaths = new Set(["mimetype", "manifest.json", project.scorePath]);
      const members = project.memberPaths.filter(path => !fixedPaths.has(path)).map(path =>
        [path, path === vector.path ? updatedDocument : project.readMember(path)]);
      const sharedInput = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), encode(manifest),
        score, members, limits).copyBytes();
      const archived = await migrateOstfpToNativeDraft(sharedInput, limits, { archiveReproducibilityPath: vector.path });
      const active = archived.inspection;
      assert.deepEqual(active.resolveResource(active.scorePath, "coreResource", "shared-ref").copyBytes(),
        shared.binding.original.copyBytes());
      assert.ok(!active.memberPaths.includes(bound[1].binding.assetPath));
      assert.deepEqual((await restoreDraftMigrationSource(archived.output.copyBytes(), limits, limits)).output.copyBytes(), sharedInput);
    }
    assert.equal(reissue.plan.eligible, false);
    assert.deepEqual(reissue.contexts.map(row => row.projectResourceId),
      vector.boundResourceIds.filter(id => id.startsWith("snapshot-")));
    for (const context of reissue.contexts) {
      assert.equal(context.diagnostic, null);
      assert.deepEqual(context.snapshotIdentity, bound.find(item => item.resourceId === context.projectResourceId).identity);
    }
    if (reissue.contexts.length) {
      const bounded = await planOstfpGenerationReissue(input, limits, { ...limits, maxArchiveBytes: 1 });
      assert.ok(bounded.contexts.every(row => row.diagnostic?.code === "SDK.RESOURCE_LIMIT"));
      assert.equal(reissue.requests[0].requestId, "request-structured-transform");
      assert.equal(reissue.requests[0].base.projectResourceId, "snapshot-current");
      assert.equal(reissue.requests[0].diagnostic, null);
      assert.equal(bounded.requests[0].diagnostic.code, "SDK.RESOURCE_LIMIT");
    }
    if (vector.name === "12-generation-candidate") {
      const [candidate] = reissue.candidates;
      assert.equal(candidate.candidateId, "candidate-structured-transform");
      assert.equal(candidate.requestId, reissue.requests[0].requestId);
      assert.equal(candidate.base, reissue.requests[0].base);
      assert.equal(candidate.output.projectResourceId, "snapshot-output");
      assert.equal(candidate.diagnostic, null);
      const inputOptions = { sourceContextId: candidate.output.contextId, contextId: "fresh-output", maxDocumentBytes: 4096 };
      const fresh = await authorMigratedGenerationContext(input, limits, limits, inputOptions);
      assert.deepEqual(fresh.migration.plan.historyIdentity, candidate.output.snapshotIdentity);
      const verified = await verifyDraftEvidence(fresh.migration.output.copyBytes(), limits, fresh.context.copyBytes(), 4096);
      assert.equal(verified.binding.id, "fresh-output");
      assert.deepEqual(verified.binding.historicalSource.artifact, candidate.output.snapshotIdentity);
      assert.deepEqual(verified.project.readMember(verified.project.history.entries[0].path).copyBytes(),
        bound.find(item => item.resourceId === candidate.output.projectResourceId).binding.original.copyBytes());
      const selection = { candidateId: candidate.candidateId, contextRole: "output", snapshotLimits: limits };
      const inspectLineage = (options) => inspectMigratedGenerationLineage(input, limits, fresh.migration.output.copyBytes(),
        limits, fresh.context.copyBytes(), 4096, options);
      const lineage = await inspectLineage(selection);
      assert.deepEqual(lineage.historical.packageIdentity, vector.source);
      assert.deepEqual(lineage.historical.documentIdentity, evidence[0].identity);
      assert.equal(lineage.historical.requestId, candidate.requestId);
      assert.deepEqual(lineage.fresh.contextIdentity, fresh.contextIdentity);
      await assert.rejects(inspectLineage({ ...selection, contextRole: "base" }), errorCode("SDK.STALE_ARTIFACT"));
      const revised = JSON.parse(new TextDecoder().decode(verified.project.score.original.copyBytes()));
      const track = revised.tracks[0], clip = track.clips[0], note = clip.notes[0];
      const requestInput = { id: "fresh-request", trackId: track.id, startTick: clip.start + note.start,
        durationTicks: note.duration, instruction: "New instruction." };
      const archive = await migrateOstfpToNativeDraft(input, limits, { archiveGenerationPath: vector.path });
      const restored = await restoreDraftMigrationSource(archive.output.copyBytes(), limits, limits);
      assert.deepEqual(Buffer.from(restored.output.copyBytes()), input);
      const author = args => authorMigratedGenerationRequest(restored.output.copyBytes(), limits, fresh.migration.output.copyBytes(),
        limits, fresh.context.copyBytes(), 4096, selection, args);
      const newRequest = await author(requestInput);
      assert.deepEqual(newRequest.lineage, lineage);
      const requestCheck = await verifyDraftGenerationRequest(fresh.migration.output.copyBytes(), limits,
        fresh.context.copyBytes(), newRequest.request.copyBytes(), 4096);
      assert.equal(requestCheck.binding.id, "fresh-request");
      assert.equal(requestCheck.binding.instruction, requestInput.instruction);
      assert.deepEqual(requestCheck.binding.baseContext.artifact, fresh.contextIdentity);
      await assert.rejects(author({ ...requestInput, id: candidate.requestId }), errorCode("SDK.INVALID_ARGUMENT"));
      const base = { project: fresh.migration.output.copyBytes(), context: fresh.context.copyBytes() };
      note.pitch += 1;
      const candidateOptions = { contextId: "fresh-candidate", outcomeId: "fresh-outcome", maxDocumentBytes: 4096 };
      const { SqliteEfficientCheckpointStorage } = await importSdk("../storage/sqlite.mjs");
      const directory = await mkdtemp(join(tmpdir(), "ostf-migration-adopt-"));
      const database = join(directory, "checkpoint.sqlite"), capacity = 2000000;
      const storage = new SqliteEfficientCheckpointStorage(database, capacity);
      try {
        await initializeDraftAdoption(storage, "migrated", base.project, limits, capacity);
        assert.deepEqual((await readDraftAdoption(storage, "migrated", capacity)).project.copyBytes(), base.project);
        await assert.rejects(authorDraftGenerationCandidate(base, limits, newRequest.request.copyBytes(),
          new TextEncoder().encode(JSON.stringify(revised)), candidateOptions),
          error => error instanceof DraftCandidateReportReissueError && error.documentPath === "expression.json" &&
            error.fields.length === 1 && error.fields[0] === "reports");
        const retained = await readDraftAdoption(storage, "migrated", capacity);
        assert.deepEqual(retained.project.copyBytes(), base.project);
        assert.equal(retained.receipts.length, 0);
        const options = { ...candidateOptions, archiveExpressionReports: ["expression.json"] };
        const authored = await authorDraftGenerationCandidate(base, limits, newRequest.request.copyBytes(),
          new TextEncoder().encode(JSON.stringify(revised)), options);
        assert.deepEqual(authored.verification.archivedExpressionReportPaths, ["expression.json"]);
        assert.equal(authored.verification.changes.length, 1);
        const output = { project: authored.candidate.copyBytes(), context: authored.context.copyBytes() };
        const acceptedProject = await inspectNativeOstfpDraft(output.project, limits);
        const historyEntry = verified.project.history.entries.find(row => row.id === "source");
        const originalHistory = verified.project.readMember(historyEntry.path);
        assert.deepEqual(acceptedProject.readMember(historyEntry.path).copyBytes(), originalHistory.copyBytes());
        const baseline = await inspectOstfp(originalHistory.copyBytes(), limits);
        const read = member => JSON.parse(new TextDecoder().decode(member.copyBytes()));
        const encode = value => ByteSequence.capture(new TextEncoder().encode(JSON.stringify(value)), limits.maxExpandedBytes);
        const repack = (project, manifest, replacementPath, replacement) => {
          const fixed = new Set(["mimetype", "manifest.json", project.scorePath]);
          const trailing = project.memberPaths.filter(path => !fixed.has(path)).map(path =>
            [path, path === replacementPath ? replacement : project.readMember(path)]);
          return writeStoredOstfp(project.scorePath, project.readMember("mimetype"), encode(manifest),
            project.score.original, trailing, limits);
        };
        for (const variant of ["missing", "changed"]) {
          const expression = read(baseline.readMember("expression.json"));
          if (variant === "missing") delete expression.reports;
          else expression.reports[0].id = "different-report";
          const expressionBytes = encode(expression);
          const baselineManifest = read(baseline.readMember("manifest.json"));
          baselineManifest.documents.find(row => row.path === "expression.json").sha256 = (await expressionBytes.identify()).sha256;
          const wrongHistory = repack(baseline, baselineManifest, "expression.json", expressionBytes);
          const draftManifest = read(verified.project.readMember("manifest.json"));
          Object.assign(draftManifest.history.find(row => row.id === historyEntry.id), await wrongHistory.identify());
          const wrongBase = repack(verified.project, draftManifest, historyEntry.path, wrongHistory).copyBytes();
          const wrongContext = encode(await authorDraftEvidence(wrongBase, limits, { kind: "generation-context", id: "wrong-history" }));
          const wrongRequest = encode(await authorDraftGenerationRequest(wrongBase, limits, wrongContext.copyBytes(), 4096, requestInput));
          await assert.rejects(authorDraftGenerationCandidate({ project: wrongBase, context: wrongContext.copyBytes() }, limits,
            wrongRequest.copyBytes(), encode(revised).copyBytes(), options),
            error => error instanceof DraftCandidateReportReissueError && error.documentPath === "expression.json", variant);
        }
        const adopted = await adoptDraftGenerationCandidate(storage, "migrated", capacity, "accept",
          base, output, limits, newRequest.request.copyBytes(), authored.outcome.copyBytes(), 4096);
        assert.equal(adopted.state, "adopted");
        assert.deepEqual((await readDraftAdoption(storage, "migrated", capacity)).project.copyBytes(), output.project);
        const followup = encode(await authorDraftGenerationRequest(output.project, limits, output.context, 4096,
          { ...requestInput, id: "followup-request" }));
        note.pitch += 1;
        const second = await authorDraftGenerationCandidate(output, limits, followup.copyBytes(), encode(revised).copyBytes(),
          { contextId: "followup-context", outcomeId: "followup-outcome", maxDocumentBytes: 4096 });
        assert.deepEqual(second.verification.archivedExpressionReportPaths, []);
        const secondProject = await inspectNativeOstfpDraft(second.candidate.copyBytes(), limits);
        assert.deepEqual(secondProject.readMember(historyEntry.path).copyBytes(), originalHistory.copyBytes());
      } finally {
        storage.close();
        await unlink(database);
        await rmdir(directory);
      }
      await assert.rejects(authorMigratedGenerationContext(input, limits, limits,
        { ...inputOptions, contextId: candidate.output.contextId }), errorCode("SDK.INVALID_ARGUMENT"));
    } else {
      assert.deepEqual(reissue.candidates, []);
    }
    await assert.rejects(migrateOstfpToNativeDraft(input, limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
  }
  for (const vector of fixture.migration) {
    const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/" + vector.name + ".ostfp", import.meta.url));
    const output = await migrateOstfpToNativeDraft(source, limits);
    assert.deepEqual(output.plan.historyIdentity, vector.source);
    assert.deepEqual(output.outputIdentity, vector.output);
    assert.deepEqual(output.inspection.readMember(output.inspection.history.entries[0].path).copyBytes(), new Uint8Array(source));
    const projection = await projectDraftOstfpToBaseline(output.output.copyBytes(), limits);
    assert.deepEqual(projection.outputIdentity, vector.projection.identity, vector.name);
    assert.deepEqual(projection.omittedHistoryIds, vector.projection.omittedHistoryIds);
    assert.deepEqual(projection.original.copyBytes(), output.output.copyBytes());
    const baseline = await inspectOstfp(source, limits);
    const manifest = JSON.parse(new TextDecoder().decode(baseline.readMember("manifest.json").copyBytes()));
    for (const asset of manifest.assets) {
      assert.deepEqual(projection.inspection.readMember(asset.path).copyBytes(), baseline.readMember(asset.path).copyBytes());
    }
  }
  const vector = fixture.replacement, decode = value => Buffer.from(value, "base64");
  const artifacts = value => ({ project: decode(value.project), context: decode(value.context) });
  const base = artifacts(vector.base), output = artifacts(vector.output);
  const projection = await projectDraftOstfpToBaseline(output.project, limits);
  assert.deepEqual(projection.outputIdentity, vector.projection.identity);
  const replay = await verifyBaselineAudioRenderProjection(projection.output.copyBytes(), limits,
    vector.projection.renderId, output.project, limits);
  assert.equal(replay.sourceRenderId, vector.projection.sourceRenderId);
  const request = decode(vector.request), outcome = decode(vector.outcome);
  const expected = vector.expected;
  const { SqliteEfficientCheckpointStorage } = await importSdk("../storage/sqlite.mjs");
  const directory = await mkdtemp(join(tmpdir(), "ostf-interop-"));
  const database = join(directory, "checkpoint.sqlite"), cap = 65536;
  const storage = new SqliteEfficientCheckpointStorage(database, cap);
  try {
    assert.equal((await initializeDraftAdoption(storage, "interop", base.project, limits, cap)).state, "saved");
    const adopt = id => adoptDraftRenderReplacementCandidate(storage, "interop", cap, id, base, output,
      limits, request, outcome, 4096, expected.previousRenderId, expected.replacementRenderId);
    const saved = await adopt("interop.accept");
    assert.equal(saved.state, "adopted");
    assert.deepEqual(saved.receipt, { id: "interop.accept", base: expected.base, candidate: expected.candidate,
      outcome: expected.outcome, renderReplacement: { previousRenderId: expected.previousRenderId, replacementRenderId: expected.replacementRenderId } });
    assert.equal((await adopt("interop.accept")).replayed, true);
    assert.equal((await adopt("interop.stale")).state, "conflict");
    assert.deepEqual((await readDraftAdoption(storage, "interop", cap)).project.copyBytes(), new Uint8Array(output.project));
  } finally {
    storage.close();
    await unlink(database);
    await rmdir(directory);
  }
});
function errorCode(code) {
  return error => error instanceof sdk.SdkError && error.diagnostic.code === code;
}

test("5.4 title edit preview and output agree on dependent Manifest and companion digests", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const fixed = await readFile(new URL("../../../reference/ostf-5.4.0/examples/04-portable-dsp.ostfp", import.meta.url));
  const title = "Rebound Score";
  const fixedPreview = await previewOstfpScoreTitleEdit(fixed, title, limits);
  assert.deepEqual(fixedPreview.reviewPaths, ["example.json"]);
  const baseline = await inspectOstfp(fixed, limits);
  const json = (bytes) => JSON.parse(new TextDecoder().decode(bytes.copyBytes()));
  const manifest = json(baseline.readMember("manifest.json"));
  manifest.documents = manifest.documents.filter(document => document.path !== "example.json");
  const members = [...manifest.documents, ...manifest.assets].map(({ path }) => [path, baseline.readMember(path)]);
  const manifestBytes = ByteSequence.capture(new TextEncoder().encode(JSON.stringify(manifest)), limits.maxExpandedBytes);
  const source = writeStoredOstfp(baseline.scorePath, baseline.readMember("mimetype"), manifestBytes,
    baseline.score.original, members, limits).copyBytes();
  const preview = await previewOstfpScoreTitleEdit(source, title, limits);
  assert.deepEqual(preview.reviewPaths, []);
  assert.ok(preview.affectedBindings.some(binding => binding.kind === "production-digest"));
  const output = await replaceOstfpScoreTitle(source, preview.packageIdentity, title, limits);
  assert.equal(output.byteLength, preview.storedZip32ByteLength);
  const project = await inspectOstfp(output.copyBytes(), limits);
  for (const binding of preview.affectedBindings) {
    const document = json(project.readMember(binding.documentPath));
    const pin = binding.pointer.slice(1).split("/").reduce((value, key) => value[key], document);
    assert.notEqual(pin, binding.currentSha256);
    assert.equal(pin, binding.resultingSha256);
    assert.equal(pin, (await project.readMember(binding.targetPath).identify()).sha256);
  }
  for (const { path } of manifest.assets) {
    assert.deepEqual(project.readMember(path).copyBytes(), baseline.readMember(path).copyBytes());
  }
});

test("Core resource structure findings preserve input and point to exact members", async () => {
  const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
  const encode = resources => new TextEncoder().encode(JSON.stringify({ ...core, resources }));
  const valid = { id: "audio:1", kind: "audio", uri: "local.wav", name: "", sha256: "a".repeat(64) };
  const source = encode([valid, { ...valid, id: "bad\n", "a/b~": true, byteLength: 3, mediaType: "audio/wav" }, {}]);
  const result = validateCoreResourceStructure(source, 100000);
  assert.deepEqual(result.core.original.copyBytes(), source);
  assert.deepEqual(result.diagnostics, [
    { pointer: "/resources/1/a~1b~0", keyword: "additionalProperties" },
    { pointer: "/resources/1/byteLength", keyword: "additionalProperties" },
    { pointer: "/resources/1/mediaType", keyword: "additionalProperties" },
    { pointer: "/resources/1/id", keyword: "pattern" },
    ...["id", "kind", "uri"].map(field => ({ pointer: `/resources/2/${field}`, keyword: "required" })),
  ]);
  assert.deepEqual(validateCoreResourceStructure(encode([valid]), 100000).diagnostics, []);
});

test("OSTFP resource structure report locates the Score member and retains the archive", async () => {
  const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
  const limits = { maxArchiveBytes: 100000, maxExpandedBytes: 100000, maxMembers: 10 };
  const wrap = value => ByteSequence.capture(new TextEncoder().encode(value), limits.maxExpandedBytes);
  const score = wrap(JSON.stringify({ ...core, resources: [{
    id: "source", kind: "other", uri: "source.bin", byteLength: 1,
  }] }));
  const path = "music/main.ostf";
  const manifest = wrap(JSON.stringify({ packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "resource-check",
    title: "Resource check", score: { path, format: "OSTF", version: "5.4.0", sha256: (await score.identify()).sha256 },
    assets: [], documents: [], bindings: [] }));
  const source = writeStoredOstfp(path, wrap("application/vnd.ostf-project+zip"), manifest, score, [], limits).copyBytes();
  const report = await validateOstfpCoreResourceStructure(source, limits);
  assert.deepEqual(report.project.original.copyBytes(), source);
  assert.deepEqual(report.project.score.original.copyBytes(), score.copyBytes());
  assert.deepEqual(report.diagnostics, [{ memberPath: path, pointer: "/resources/0/byteLength", keyword: "additionalProperties" }]);
  assert.deepEqual((await validateOstfpManifestAssetStructure(source, limits)).diagnostics, []);
  assert.deepEqual((await validateOstfpManifestStructure(source, limits)).diagnostics, []);
  const malformed = wrap(JSON.stringify({
    ...JSON.parse(new TextDecoder().decode(manifest.copyBytes())),
    title: "",
    metadata: [],
    documents: [{ id: "session", role: "productionSession", path: "production.json", family: "OSTF-Production-Session",
      version: "0.6.0", required: "yes" },
    ...["generation-a", "generation-b"].map(id => ({ id, role: "generation", path: `${id}.json`,
      family: "OSTF-Generative-Music", version: "1.0.0", sha256: "a".repeat(64) }))],
    assets: [{ id: "bad", path: "a/../b", purpose: "other", sha256: "a".repeat(64),
      mediaType: "x", sizeBytes: -1, "extra/key": true }],
    bindings: [{ documentPath: path, resourceId: "source", resourceKind: "foreign" },
      { documentPath: "dsp.json", resourceId: "graph", resourceKind: "dspResource", assetId: "bad" }],
    externalAssets: [{ id: "external", uri: "http://example.invalid", purpose: "other",
      onMissing: "fail", authorizationRequired: false }],
  }));
  const invalidArchive = writeStoredOstfp(path, wrap("application/vnd.ostf-project+zip"), malformed, score, [], limits).copyBytes();
  const findings = await validateOstfpManifestAssetStructure(invalidArchive, limits);
  assert.deepEqual(findings.original.copyBytes(), invalidArchive);
  assert.deepEqual(findings.manifest.copyBytes(), malformed.copyBytes());
  assert.deepEqual(findings.diagnostics, [
    ["/assets/0/extra~1key", "additionalProperties"], ["/assets/0/path", "pattern"],
    ["/assets/0/mediaType", "minLength"], ["/assets/0/sizeBytes", "minimum"],
    ["/bindings/0/assetId", "required"], ["/bindings/0/resourceKind", "enum"],
    ["/externalAssets/0/uri", "pattern"], ["/externalAssets/0/authorizationRequired", "const"],
  ].map(([pointer, keyword]) => ({ memberPath: "manifest.json", pointer, keyword })));
  const reportAll = await validateOstfpManifestStructure(invalidArchive, limits);
  assert.deepEqual(reportAll.diagnostics, [
    ...[["/metadata", "type"], ["/title", "minLength"], ["/documents/0/sha256", "required"],
      ["/documents/0/required", "type"], ["/documents/0/version", "const"],
      ["/documents/1/version", "const"], ["/documents/2/role", "maxContains"],
      ["/documents/2/version", "const"], ["/bindings/1/resourceKind", "contains"]]
      .map(([pointer, keyword]) => ({ memberPath: "manifest.json", pointer, keyword })),
    ...findings.diagnostics,
  ]);
  const manifestStage = await validateOstfp(invalidArchive, limits);
  assert.equal(manifestStage.stage, "manifest");
  assert.equal(manifestStage.project, null);
  assert.deepEqual(manifestStage.diagnostics, reportAll.diagnostics);
  const resources = await validateOstfp(source, limits);
  assert.equal(resources.stage, "resources");
  assert.equal(resources.error, null);
  assert.deepEqual(resources.diagnostics, report.diagnostics);
  const changed = JSON.parse(new TextDecoder().decode(manifest.copyBytes()));
  changed.score.sha256 = "0".repeat(64);
  const badDigest = writeStoredOstfp(path, wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify(changed)), score, [], limits).copyBytes();
  const members = await validateOstfp(badDigest, limits);
  assert.equal(members.stage, "members");
  assert.equal(members.error.code, "SDK.INVALID_MANIFEST");
  assert.deepEqual(members.original.copyBytes(), badDigest);
  const zip = await validateOstfp(Uint8Array.of(1, 2), limits);
  assert.equal(zip.stage, "zip");
  assert.equal(zip.error.code, "SDK.INVALID_PACKAGE_HEADER");
  const takeScore = wrap(JSON.stringify({ ...core, takeGroups: [{ id: "group", trackId: "missing-track",
    startTick: 0, durationTicks: 1, activeCompId: null, takes: [], comps: [] }] }));
  changed.score.sha256 = (await takeScore.identify()).sha256;
  const takeSource = writeStoredOstfp(path, wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify(changed)), takeScore, [], limits).copyBytes();
  const takes = await validateOstfp(takeSource, limits);
  assert.equal(takes.stage, "take-groups");
  assert.equal(takes.error, null);
  assert.ok(takes.diagnostics.some(item => item.memberPath === path &&
    item.pointer === "/takeGroups/0/trackId" && item.keyword === "unresolved-track"));
  const asset = wrap("fixture source");
  const { sha256, byteLength } = await asset.identify();
  const interchangeValue = { ...core, resources: [{ id: "source", kind: "other", uri: "source.xml", sha256 }],
    interchange: { profileVersion: "1.0.0", id: "interchange", sources: [
      { id: "import", resourceId: "source", format: "musicxml", sha256, mediaType: "application/xml",
        importMethod: "attached", originalPreserved: true },
    ], bindings: [], fragments: [], conversions: [] } };
  let interchangeScore = wrap(JSON.stringify(interchangeValue));
  assert.deepEqual(validateCoreInterchange(interchangeScore.copyBytes(), limits.maxExpandedBytes).requiredResourceIds, ["source"]);
  changed.score.sha256 = (await interchangeScore.identify()).sha256;
  const make = members => writeStoredOstfp(path, wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify(changed)), interchangeScore, members, limits).copyBytes();
  const unbound = await validateOstfp(make([]), limits);
  assert.equal(unbound.stage, "interchange");
  assert.equal(unbound.error.code, "SDK.UNRESOLVED_RESOURCE");
  changed.assets.push({ id: "original", path: "source.xml", purpose: "scoreAttachment",
    sha256, sizeBytes: byteLength, mediaType: "application/xml" });
  changed.bindings.push({ documentPath: path, resourceId: "source", resourceKind: "coreResource", assetId: "original" });
  const bound = await validateOstfp(make([["source.xml", asset]]), limits);
  assert.equal(bound.stage, "interchange");
  assert.equal(bound.error, null);
  assert.deepEqual(bound.project.resolveResource(path, "coreResource", "source").copyBytes(), asset.copyBytes());
  const extracted = await extractOstfpInterchangeOriginal(bound.original.copyBytes(), limits, "import");
  assert.deepEqual(extracted.identity, { sha256, byteLength });
  assert.deepEqual(extracted.output.copyBytes(), asset.copyBytes());
  await assert.rejects(extractOstfpInterchangeOriginal(bound.original.copyBytes(), limits, "unknown"),
    errorCode("SDK.UNRESOLVED_RESOURCE"));
  const directory = await mkdtemp(join(tmpdir(), "ostf-convert-"));
  const input = join(directory, "input.ostfp"), output = join(directory, "original.xml");
  const command = process.features.typescript === "transform"
    ? ["--experimental-transform-types", fileURLToPath(new URL("../../../tools/check_typescript_sdk_source.mjs", import.meta.url)), "--converter"]
    : [fileURLToPath(new URL("../bin/ostf-convert.mjs", import.meta.url))];
  try {
    await writeFile(input, bound.original.copyBytes());
    const run = () => spawnSync(process.execPath, [...command, "extract-original", input, "import", output], { encoding: "utf8" });
    const converted = run();
    assert.equal(converted.status, 0, converted.stderr);
    assert.deepEqual(JSON.parse(converted.stdout).identity, { sha256, byteLength });
    assert.deepEqual(new Uint8Array(await readFile(output)), asset.copyBytes());
    await writeFile(output, "existing");
    const occupied = run();
    assert.equal(occupied.status, 1);
    assert.match(occupied.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.equal(await readFile(output, "utf8"), "existing");
  } finally {
    for (const file of [output, input]) {
      await unlink(file).catch(error => { if (error.code !== "ENOENT") throw error; });
    }
    await rmdir(directory);
  }
  const target = { domain: "core", type: "track", id: core.tracks[0].id };
  const link = { id: "link", sourceId: "import", locator: { kind: "byteRange", value: "0:0" },
    status: "mapped", targets: [target] };
  interchangeValue.interchange.bindings.push(link);
  const checkInterchange = () => validateCoreInterchange(wrap(JSON.stringify(interchangeValue)).copyBytes(), limits.maxExpandedBytes);
  assert.throws(checkInterchange, errorCode("SDK.INVALID_STRUCTURE"));
  const checkPackagedLocator = async () => {
    interchangeScore = wrap(JSON.stringify(interchangeValue));
    changed.score.sha256 = (await interchangeScore.identify()).sha256;
    return validateOstfp(make([["source.xml", asset]]), limits);
  };
  link.locator.value = `1:${byteLength}`;
  assert.equal((await checkPackagedLocator()).error.code, "SDK.INVALID_STRUCTURE");
  link.status = "stale";
  assert.equal((await checkPackagedLocator()).error, null);
  link.status = "mapped";
  link.locator.value = `1:${byteLength - 1}`;
  assert.equal((await checkPackagedLocator()).error, null);
  assert.deepEqual(checkInterchange().deferredTargets, []);
  target.ownerId = "wrong-owner";
  assert.throws(checkInterchange, errorCode("SDK.INVALID_STRUCTURE"));
  link.status = "stale";
  assert.deepEqual(checkInterchange().deferredTargets, []);
  link.status = "estimated";
  link.targets = [{ domain: "production", type: "channel", id: "unavailable" }];
  assert.deepEqual(checkInterchange().deferredTargets, ["/interchange/bindings/0/targets/0"]);
  interchangeScore = wrap(JSON.stringify(interchangeValue));
  changed.score.sha256 = (await interchangeScore.identify()).sha256;
  const missingTarget = await validateOstfp(make([["source.xml", asset]]), limits);
  assert.equal(missingTarget.stage, "interchange");
  assert.equal(missingTarget.error.code, "SDK.UNRESOLVED_RESOURCE");
  interchangeValue.interchange.bindings = [];
  const fragment = wrap("<opaque/>");
  const fragmentIdentity = await fragment.identify();
  interchangeValue.interchange.sources[0].originalPreserved = false;
  interchangeValue.resources.push({ id: "fragment", kind: "other", uri: "fragment.xml", sha256: fragmentIdentity.sha256 });
  interchangeValue.interchange.fragments.push({ id: "extract", sourceId: "import", resourceId: "fragment",
    sha256: fragmentIdentity.sha256, mediaType: "application/xml", reinsertion: "never", status: "stale",
    reason: "Preserve unparsed bytes" });
  interchangeScore = wrap(JSON.stringify(interchangeValue));
  changed.score.sha256 = (await interchangeScore.identify()).sha256;
  assert.deepEqual(validateCoreInterchange(interchangeScore.copyBytes(), limits.maxExpandedBytes).requiredResourceIds, ["fragment"]);
  changed.assets = [];
  changed.bindings = [];
  const missingFragment = await validateOstfp(make([]), limits);
  assert.match(missingFragment.error.message, /fragment in music\/main\.ostf/);
  changed.assets.push({ id: "opaque", path: "fragment.xml", purpose: "scoreAttachment", sha256: fragmentIdentity.sha256,
    sizeBytes: fragmentIdentity.byteLength, mediaType: "application/xml" });
  changed.bindings.push({ documentPath: path, resourceId: "fragment", resourceKind: "coreResource", assetId: "opaque" });
  const retained = await validateOstfp(make([["fragment.xml", fragment]]), limits);
  assert.equal(retained.error, null);
  assert.deepEqual(retained.project.resolveResource(path, "coreResource", "fragment").copyBytes(), fragment.copyBytes());
  interchangeValue.interchange.fragments[0].sha256 = "0".repeat(64);
  interchangeScore = wrap(JSON.stringify(interchangeValue));
  changed.score.sha256 = (await interchangeScore.identify()).sha256;
  const mismatch = await validateOstfp(make([["fragment.xml", fragment]]), limits);
  assert.equal(mismatch.stage, "interchange");
  assert.equal(mismatch.error.code, "SDK.STALE_ARTIFACT");
  interchangeValue.interchange.fragments[0].sha256 = fragmentIdentity.sha256;
  const decision = { code: "mapped", feature: "notes", disposition: "mapped", severity: "info", message: "Authored case" };
  const conversion = { id: "conversion", direction: "export", sourceIds: ["import"], targetFormat: "musicxml",
    status: "complete", fidelity: "semanticSubset", implementation: "Manual fixture", outputResourceId: "source",
    featureScope: ["notes"], decisions: [decision] };
  interchangeValue.interchange.conversions.push(conversion);
  assert.deepEqual(checkInterchange().requiredResourceIds, ["fragment", "source"]);
  const missingOutput = await checkPackagedLocatorWithFragment();
  assert.equal(missingOutput.error.code, "SDK.UNRESOLVED_RESOURCE");
  assert.match(missingOutput.error.message, /binding for source/);
  conversion.featureScope.push("lyrics");
  assert.throws(checkInterchange, errorCode("SDK.INVALID_STRUCTURE"));
  conversion.featureScope.pop();
  decision.sourceId = "unknown-source";
  assert.throws(checkInterchange, errorCode("SDK.UNRESOLVED_RESOURCE"));
  delete decision.sourceId;
  decision.targets = [{ domain: "core", type: "track", id: "missing-track" }];
  assert.throws(checkInterchange, errorCode("SDK.UNRESOLVED_RESOURCE"));
  decision.disposition = "omitted";
  assert.deepEqual(checkInterchange().requiredResourceIds, ["fragment", "source"]);
  interchangeValue.interchange.sources[0].originalPreserved = true;
  conversion.fidelity = "byteIdentical";
  assert.deepEqual(checkInterchange().requiredResourceIds, ["fragment", "source"]);
  conversion.outputResourceId = "fragment";
  assert.throws(checkInterchange, errorCode("SDK.STALE_ARTIFACT"));

  async function checkPackagedLocatorWithFragment() {
    interchangeScore = wrap(JSON.stringify(interchangeValue));
    changed.score.sha256 = (await interchangeScore.identify()).sha256;
    return validateOstfp(make([["fragment.xml", fragment]]), limits);
  }
});

for (const [role, example] of [
  ["dsp", "04-portable-dsp"], ["expression", "03-musical-expression"],
  ["reproducibility", "09-reproducibility"], ["generation", "10-generative-portable-project"],
]) {
  test(`OSTFP resource structure checks ${role} against the fixed schema`, async () => {
    const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
    const fixed = await readFile(new URL(`../../../reference/ostf-5.4.0/examples/${example}.ostfp`, import.meta.url));
    const clean = await validateOstfpResourceStructure(fixed, limits);
    assert.deepEqual(clean.diagnostics, []);
    const project = clean.project;
    const json = bytes => JSON.parse(new TextDecoder().decode(bytes.copyBytes()));
    const wrap = value => ByteSequence.capture(new TextEncoder().encode(JSON.stringify(value)), limits.maxExpandedBytes);
    const manifest = json(project.readMember("manifest.json"));
    const descriptor = manifest.documents.find(item => item.role === role);
    const document = json(project.readMember(descriptor.path));
    if (role === "expression") {
      document.resources.push({ id: "mapping", kind: "mapping", sha256: "a".repeat(64),
        uri: "mapping.json", byteLength: 2, mediaType: "application/json" });
    }
    const requiresDescriptionText = role === "reproducibility" || role === "generation";
    Object.assign(document.resources[0], { name: "undeclared", description: requiresDescriptionText ? "" : false });
    const nested = [];
    if (requiresDescriptionText) {
      document.resources[0].extensions = {
        "bad/key~": { version: "", data: [] },
        "org.example": { version: "1", data: { unknown: ["preserve"] } },
      };
      nested.push(["extensions/bad~1key~0", "propertyNames"], ["extensions/bad~1key~0/version", "minLength"],
        ["extensions/bad~1key~0/data", "type"]);
    }
    if (role === "reproducibility") {
      document.resources[0].decodedAudio = { sampleRateHz: 768001, audioChannels: true, frameCount: 0,
        decoderDescription: "test" };
      document.resources[0].dependencies = [null, null, "source"];
      document.resources[1].dependencies = ["source", "source"];
      nested.push(["dependencies/0", "type"], ["dependencies/1", "type"]);
      nested.push(["decodedAudio/sampleConvention", "required"], ["decodedAudio/sampleRateHz", "maximum"],
        ["decodedAudio/frameCount", "minimum"], ["decodedAudio/audioChannels", "enum"]);
    }
    const member = wrap(document);
    descriptor.sha256 = (await member.identify()).sha256;
    const members = [...manifest.documents, ...manifest.assets].map(({ path }) =>
      [path, path === descriptor.path ? member : project.readMember(path)]);
    const source = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), wrap(manifest),
      project.score.original, members, limits).copyBytes();
    const result = role === "reproducibility" ? await sdk.validateOstfp(source, limits) :
      await validateOstfpResourceStructure(source, limits);
    if (role === "reproducibility") assert.equal(result.stage, "resources");
    assert.deepEqual(result.project.original.copyBytes(), source);
    assert.deepEqual(result.diagnostics, [
      { memberPath: descriptor.path, pointer: "/resources/0/name", keyword: "additionalProperties" },
      { memberPath: descriptor.path, pointer: "/resources/0/description",
        keyword: requiresDescriptionText ? "minLength" : "type" },
      ...nested.map(([field, keyword]) => ({ memberPath: descriptor.path, pointer: `/resources/0/${field}`, keyword })),
      ...(role === "reproducibility" ?
        [{ memberPath: descriptor.path, pointer: "/resources/1/dependencies", keyword: "uniqueItems" }] : []),
    ]);
  });
}

test("SDK declares its bounded standalone Lite offer in a fresh profile", () => {
  const original = sdk.describeCapabilities();
  const profile = sdk.inspectImplementationProfile(original, 32768);
  assert.equal(profile.implementationVersion, sdk.SDK_VERSION);
  assert.deepEqual(profile.claims[0].featureIds, ["lite.expand", "lite.collapse"]);
  assert.equal(profile.claims[0].moduleVersion, "1.0.0");
  assert.equal(profile.claims[0].basis, "self-declared");
  const check = version => sdk.checkImplementationOffer(original, 32768, "standalone-lite",
    { requirements: [{ module: "lite", action: "convert", family: "OSTF", version }] });
  assert.equal(check("5.4.0").status, "unknown");
  assert.equal(check("6.0.0").status, "unsupported");
  const expected = [
    ["core-song-metadata-to-lite", "lite", "convert", "OSTF", ["5.4.0"]],
    ["project-song-metadata-to-lite", "lite", "convert", "OSTFP", ["1.4.0"]],
    ["expression-source", "expression", "read", "OSTF-Musical-Expression", ["1.0.0","1.1.0"]],
    ["expression-velocity", "expression", "render", "OSTF-Musical-Expression", ["1.0.0","1.1.0"]],
    ["serial-dsp", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-hard-clip", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-tanh", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-biquad", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-inline-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-resource-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-pcm16-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-pcm24-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-pcm32-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-float32-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-pcm8-fir", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-zero-lookahead-limiter", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-lookahead-limiter", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["serial-dsp-internal-detector-compressor", "portable-dsp", "render", "OSTF-Portable-DSP", ["1.0.0","1.1.0"]],
    ["wave-pcm-comparison", "reproducibility", "read", "OSTF-Reproducibility", ["1.0.0"]],
    ["observed-equality", "reproducibility", "write", "OSTF-Reproducibility", ["1.0.0"]],
  ];
  for (const [id, module, action, family, versions] of expected) {
    const claim = profile.claims.find(c => c.id === id);
    assert.deepEqual(claim.families, [{family, versions}]);
    assert.deepEqual(claim.actions, [action]);
    assert.equal(claim.scope, "bounded");
    assert.ok(claim.limitations.length);
    const requirement = {module, family, version: versions.at(-1), action};
    assert.equal(sdk.checkImplementationOffer(original, 32768, id, {requirements:[requirement]}).status, "unknown");
    assert.equal(sdk.checkImplementationOffer(original, 32768, id, {requirements:[{...requirement, action:"generate"}]}).status, "unsupported");
  }
  original.fill(0);
  assert.deepEqual(sdk.describeCapabilities(), profile.original.copyBytes());
});

test("offer selection keeps features, dependencies and actions inside a coherent offer", async () => {
  const bytes = await readFile(new URL("../../../examples/sdk/implementation-offers.json", import.meta.url));
  const collapse = { module: "lite", family: "OSTF-Lite", version: "1.0.0", action: "convert", featureIds: ["lite.collapse"] };
  const select = (...requirements) => sdk.selectOffer(bytes, 16384, { requirements });
  const result = select(collapse);
  assert.equal(result.selectedOfferId, "local-converter");
  assert.deepEqual(result.assessments.map(row => row.status), ["unknown", "unavailable", "declared-match"]);
  assert.deepEqual(result.assessments[0].findings.at(-1), {
    status: "unknown", code: "feature-not-declared", path: "/request/requirements/0/featureIds/0",
  });
  assert.deepEqual(result.assessments[1].findings[0], {
    status: "unavailable", code: "dependency-declared-unavailable", path: "/dependencies/remote-engine",
    targetId: "remote-engine", profilePointer: "/dependencies/0/availability",
  });
  const relocated = JSON.parse(bytes);
  const remote = { ...relocated.dependencies[0], availability: "unknown" };
  relocated.dependencies = [{ ...remote, id: "unused-engine", availability: "available" }, remote];
  const remoteCheck = sdk.checkImplementationOffer(Buffer.from(JSON.stringify(relocated)), 16384,
    "remote-converter", { requirements: [collapse] });
  assert.deepEqual(remoteCheck.findings[0], {
    status: "unknown", code: "dependency-availability-unknown", path: "/dependencies/remote-engine",
    targetId: "remote-engine", profilePointer: "/dependencies/1/availability",
  });
  assert.deepEqual(Buffer.from(result.original.copyBytes()), bytes);
  const read = { module: "basic", family: "OSTF", version: "5.4.0", action: "read" };
  assert.equal(select(read).selectedOfferId, "viewer");
  assert.equal(select(read, collapse).selectedOfferId, null);
  assert.equal(select({ ...read, moduleVersion: "2.0.0" }).assessments.at(-1).findings[0].code, "module-version-not-in-offer");
  const privateFeature = select({ ...collapse, featureIds: ["org.example.velocity"] });
  assert.equal(privateFeature.selectedOfferId, null);
  assert.equal(privateFeature.assessments[2].findings[0].code, "feature-semantics-unchecked");
  assert.throws(() => select({ ...collapse, featureIds: ["x", "x"] }), errorCode("SDK.INVALID_STRUCTURE"));
});

test("Implementation Profile inspection preserves declarations and resolves only local IDs", async () => {
  const bytes = await readFile(new URL("../../../reference/ostf-5.4.0/examples/07-implementation-profile.json", import.meta.url));
  const parsed = inspectImplementationProfile(bytes, 16384);
  assert.deepEqual(Buffer.from(parsed.original.copyBytes()), bytes);
  assert.equal(parsed.claims[0].basis, "authored-fixture");
  assert.deepEqual(parsed.claims[0].actions, ["read", "preserve"]);
  assert.deepEqual(parsed.offers[0].claimIds, [parsed.claims[0].id]);
  const assignment = { module: "basic", family: "OSTF", version: "5.4.0", action: "read" };
  const checkOffer = (requirements, limits) => checkImplementationOffer(bytes, 16384, "basic-reader-offer", { requirements, limits });
  assert.equal(checkOffer([assignment], { maxProjectBytes: 100 }).status, "declared-match");
  assert.equal(checkOffer([assignment, { ...assignment, action: "write" }]).status, "unsupported");
  assert.equal(checkOffer([{ ...assignment, version: "5.3.0" }]).findings[0].code, "claim-not-in-offer");
  assert.equal(checkOffer([assignment], { maxProjectBytes: 10485761 }).findings[0].code, "limit-not-met");
  assert.equal(checkOffer([assignment], { sampleRatesHz: [48000] }).status, "unknown");
  const value = JSON.parse(bytes);
  const inspect = () => inspectImplementationProfile(Buffer.from(JSON.stringify(value)), 16384);
  value.offers[0].claimIds = ["missing"];
  assert.throws(inspect, errorCode("SDK.UNRESOLVED_RESOURCE"));
  value.offers[0].claimIds = [value.claims[0].id];
  value.claims[0].families[0].versions = ["5.x"];
  assert.throws(inspect, errorCode("SDK.INVALID_STRUCTURE"));
  value.claims[0].families[0].versions = ["5.4.0"];
  value.claims[0].scope = "bounded";
  assert.throws(inspect, errorCode("SDK.INVALID_STRUCTURE"));
  value.claims[0].limitations = ["Only the selected Score family."];
  value.claims[0].basis = "reported-observation";
  value.claims[0].evidence = [{ document: { sha256: "a".repeat(64), byteLength: 1, mediaType: "application/json" },
    recordId: "observation", recordType: "claim" }];
  assert.throws(inspect, errorCode("SDK.INVALID_STRUCTURE"));
  value.claims[0].evidence[0].recordType = "observation";
  assert.deepEqual(inspect().claims[0].evidenceRecordTypes, ["observation"]);
  value.claims[0].limits = { maxFrames: 100, sampleRatesHz: [96000, 44100, 48000], audioChannels: [1] };
  value.claims.push({ ...value.claims[0], id: "second", limits: { maxFrames: 80, sampleRatesHz: [48000, 96000], audioChannels: [2] } });
  value.offers[0].claimIds.push("second");
  value.offers[0].limits = { maxFrames: 90, sampleRatesHz: [44100, 48000] };
  value.offers.push({ id: "independent", claimIds: ["second"], dependencyIds: [] });
  value.dependencies = [{ id: "engine", kind: "engine", identifier: "fixture-engine", availability: "unavailable" }];
  value.claims[0].dependencyIds = ["engine"];
  value.offers[0].dependencyIds = ["engine"];
  const [combined, independent] = inspect().offers;
  assert.deepEqual(combined.effectiveLimits, { maxFrames: 80, sampleRatesHz: [48000], audioChannels: [] });
  assert.deepEqual(combined.emptyLimitIntersections, ["audioChannels"]);
  assert.deepEqual(independent.effectiveLimits, { maxFrames: 80, sampleRatesHz: [48000, 96000], audioChannels: [2] });
  assert.deepEqual(independent.emptyLimitIntersections, []);
  assert.deepEqual(combined.requiredDependencies.map(({ id, availability }) => [id, availability]), [["engine", "unavailable"]]);
  assert.deepEqual(independent.requiredDependencies, []);
  const offered = (offerId, requirement, limits) =>
    checkImplementationOffer(Buffer.from(JSON.stringify(value)), 16384, offerId, { requirements: [requirement], limits });
  assert.equal(offered("independent", assignment, { sampleRatesHz: [48000] }).findings[0].code, "bounded-claim-scope");
  assert.ok(offered(value.offers[0].id, assignment).findings.some(row => row.code === "dependency-declared-unavailable"));
  assert.equal(offered(value.offers[0].id, assignment).status, "unsupported");
  value.claims[0].actions = [...value.claims[0].actions, "write"];
  assert.equal(offered("independent", { ...assignment, action: "write" }).findings[0].code, "claim-not-in-offer");
  value.claims[0].limits.audioChannels = [2];
  assert.equal(offered(value.offers[0].id, assignment).status, "unavailable");
  value.claims[1].module = "generative";
  value.claims[1].actions = ["generate"];
  assert.ok(offered("independent", { ...assignment, module: "generative", action: "generate" }).findings
    .some(row => row.code === "generation-offer-unresolved"));
  for (const limits of [{ audioChannels: [2, 2] }, { sampleRatesHz: [768001] }, { maxFrames: 0 },
    { maxFrames: true }, { audioChannels: [] }, { undeclared: 1 }]) {
    value.offers[0].limits = limits;
    assert.throws(inspect, errorCode("SDK.INVALID_STRUCTURE"));
  }
});

test("Reproducibility graph reports independent cycle components within the finding limit", async () => {
  const fixture = JSON.parse(await readFile(new URL("../../fixtures/reproducibility-cycles.json", import.meta.url)));
  const rows = Object.entries(fixture.dependencies);
  for (const role of ["resources", "processes"]) {
    const report = { profile: "OSTF-Reproducibility", profileVersion: "1.0.0", resources: [] };
    if (role === "resources") {
      report.resources = rows.map(([id, dependencies]) => ({ id, dependencies }));
    } else {
      report.environments = [{ id: "env", software: [{ id: "tool" }] }];
      report.processes = rows.map(([id, dependsOnProcessIds]) => ({ id, dependsOnProcessIds,
        environmentId: "env", softwareId: "tool", inputResourceIds: [], outputResourceIds: [] }));
    }
    const bytes = Buffer.from(JSON.stringify(report));
    const all = validateReproducibilityGraph(bytes, 65536, 2);
    assert.equal(all.truncated, false);
    assert.equal(all.findings.length, 2);
    for (const [i, component] of fixture.components.entries()) {
      assert.deepEqual([...all.findings[i].message.matchAll(/"([^"]+)"/g)].map(match => match[1]).sort(), component);
    }
    const limited = validateReproducibilityGraph(bytes, 65536, 1);
    assert.deepEqual(limited.findings, all.findings.slice(0, 1));
    assert.equal(limited.truncated, true);
  }
  const resources = Array.from({ length: 12000 }, (_, i) => ({
    id: `row-${i}`, dependencies: [`row-${Math.min(i + 1, 11999)}`],
  }));
  const large = Buffer.from(JSON.stringify({ profile: "OSTF-Reproducibility", profileVersion: "1.0.0", resources }));
  const result = validateReproducibilityGraph(large, 2000000, 1);
  assert.equal(result.findings.length, 1);
  assert.match(result.findings[0].message, /"row-11999"/);
  assert.equal(result.truncated, false);
});

test("6.0 OSTFP validation locates Reproducibility cycles and caps the findings", async () => {
  const score = await readFile(new URL("../../../examples/sdk/midi-take-selection.candidate.ostf", import.meta.url));
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 5 };
  const project = await sdk.packageScore(score, limits, "validation", "Validation");
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const path = "evidence/report.json";
  const capture = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limits.maxExpandedBytes);
  const resources = Array.from({ length: 33 }, (_, i) => ({
    id: `loop-${i}`, uri: `evidence/${i}.json`, kind: "evidence", mediaType: "application/json",
    byteLength: 0, sha256: "0".repeat(64), dependencies: [`loop-${i}`],
  }));
  const report = capture({ profile: "OSTF-Reproducibility", profileVersion: "1.1.0", id: "validation",
    score: { formatVersion: "6.0.0", sha256: manifest.score.sha256 }, resources });
  manifest.documents = [{ id: "report", role: "reproducibility", family: "OSTF-Reproducibility", version: "1.1.0",
    path, sha256: (await report.identify()).sha256 }];
  const archive = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), capture(manifest),
    project.score.original, [[path, report]], limits).copyBytes();
  await assert.rejects(sdk.inspectEditionOstfp(archive, limits), errorCode("SDK.INVALID_MANIFEST"));
  const checked = await validation.validateEditionOstfp(archive, limits);
  assert.equal(checked.error.code, "SDK.INVALID_MANIFEST");
  assert.equal(checked.errorMemberPath, path);
  assert.equal(checked.project, null);
  assert.deepEqual(checked.diagnostics.slice(0, -1), resources.slice(1).reverse().map((_, i) => ({
    memberPath: path, pointer: `/resources/${32 - i}/dependencies`, keyword: "SDK.INVALID_STRUCTURE",
  })));
  assert.deepEqual(checked.diagnostics.at(-1), { memberPath: path, pointer: "", keyword: "SDK.RESOURCE_LIMIT" });
  manifest.documents[0].sha256 = "0".repeat(64);
  const staleArchive = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), capture(manifest),
    project.score.original, [[path, report]], limits).copyBytes();
  const stale = await validation.validateEditionOstfp(staleArchive, limits);
  assert.equal(stale.error.code, "SDK.INVALID_MANIFEST");
  assert.equal(stale.errorMemberPath, path);
  assert.equal(stale.errorPointer, null);
  assert.equal(stale.project, null);
  assert.deepEqual(stale.diagnostics, []);
  const preflight = await sdk.preflightEditionOstfp(staleArchive, limits);
  assert.deepEqual(preflight.findings, [{
    code: "SDK.INVALID_MANIFEST", cause: "Member SHA-256 mismatch.", memberPath: path,
    manifestPointer: "/documents/0/sha256", targetId: "report",
  }]);
  assert.equal(preflight.operations.read.status, "blocked");
  assert.equal(preflight.operations.preserve.status, "ready");
});

test("Implementation Profile evidence preserves the exact report and distinguishes record types", async () => {
  const root = new URL("../../../reference/ostf-5.4.0/examples/", import.meta.url);
  const profile = JSON.parse(await readFile(new URL("07-implementation-profile.json", root)));
  const project = await inspectOstfp(await readFile(new URL("09-reproducibility.ostfp", root)),
    { maxArchiveBytes: 262144, maxExpandedBytes: 262144, maxMembers: 30 });
  const report = project.readMember("reproducibility.json").copyBytes();
  const claim = profile.claims[0];
  const encode = value => Buffer.from(JSON.stringify(value));
  const graphLimits = { maxArchiveBytes: 262144, maxExpandedBytes: 262144, maxMembers: 30 };
  const validGraph = await validateOstfp(project.original.copyBytes(), graphLimits);
  assert.equal(validGraph.error, null);
  assert.deepEqual(validGraph.diagnostics, []);
  const brokenGraph = JSON.parse(Buffer.from(report));
  brokenGraph.observations[0].claimId = "missing-claim";
  brokenGraph.observations[0].environmentId = "missing-environment";
  const brokenMember = ByteSequence.capture(encode(brokenGraph), graphLimits.maxExpandedBytes);
  const graphManifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const reportDescriptor = graphManifest.documents.find(row => row.role === "reproducibility");
  reportDescriptor.sha256 = (await brokenMember.identify()).sha256;
  const graphMembers = [...graphManifest.documents, ...graphManifest.assets].map(({ path }) =>
    [path, path === reportDescriptor.path ? brokenMember : project.readMember(path)]);
  const brokenZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(encode(graphManifest), graphLimits.maxExpandedBytes),
    project.score.original, graphMembers, graphLimits).copyBytes();
  const brokenResult = await validateOstfp(brokenZip, graphLimits);
  assert.equal(brokenResult.stage, "reproducibility-graph");
  assert.deepEqual(brokenResult.diagnostics,
    ["claimId", "environmentId"].map(field => ({ memberPath: reportDescriptor.path,
      pointer: `/observations/0/${field}`, keyword: "SDK.UNRESOLVED_RESOURCE" })));
  const capped = validateReproducibilityGraph(brokenMember.copyBytes(), graphLimits.maxExpandedBytes, 1);
  assert.deepEqual(capped.findings.map(finding => finding.pointer), ["/observations/0/claimId"]);
  assert.equal(capped.truncated, true);
  assert.equal(validateReproducibilityGraph(brokenMember.copyBytes(), graphLimits.maxExpandedBytes, 2).truncated, false);
  assert.deepEqual(brokenResult.original.copyBytes(), brokenZip);
  const cyclicGraph = JSON.parse(Buffer.from(report));
  for (let i = 0; i < 33; i++) {
    const id = `loop-${i}`;
    cyclicGraph.resources.push({ ...cyclicGraph.resources[0], id, dependencies: [id] });
  }
  const cyclicMember = ByteSequence.capture(encode(cyclicGraph), graphLimits.maxExpandedBytes);
  reportDescriptor.sha256 = (await cyclicMember.identify()).sha256;
  const cyclicZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(encode(graphManifest), graphLimits.maxExpandedBytes), project.score.original,
    graphMembers.map(([path, member]) => [path, path === reportDescriptor.path ? cyclicMember : member]), graphLimits).copyBytes();
  const cyclicResult = await validateOstfp(cyclicZip, graphLimits);
  assert.equal(cyclicResult.stage, "reproducibility-graph");
  assert.equal(cyclicResult.diagnostics.length, 33);
  assert.equal(cyclicResult.diagnostics.at(-1).keyword, "SDK.RESOURCE_LIMIT");
  await assert.rejects(inspectOstfp(cyclicZip, graphLimits), errorCode("SDK.INVALID_MANIFEST"));
  const externalGraph = JSON.parse(Buffer.from(report));
  for (let i = 0; i < 33; i++) {
    externalGraph.resources.push({ ...externalGraph.resources[0], id: `retained-${i}`, uri: `evidence/retained-${i}.json` });
  }
  const externalMember = ByteSequence.capture(encode(externalGraph), graphLimits.maxExpandedBytes);
  reportDescriptor.sha256 = (await externalMember.identify()).sha256;
  const externalZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(encode(graphManifest), graphLimits.maxExpandedBytes), project.score.original,
    graphMembers.map(([path, member]) => [path, path === reportDescriptor.path ? externalMember : member]), graphLimits).copyBytes();
  const externalResult = await validateOstfp(externalZip, graphLimits);
  assert.equal(externalResult.error, null);
  assert.deepEqual(externalResult.diagnostics, []);
  assert.equal(externalResult.evidenceAvailability.unbound.length, 32);
  assert.equal(externalResult.evidenceAvailability.truncated, true);
  assert.equal(externalResult.evidenceAvailability.unbound[0].resourceId, "retained-0");
  const validator = installedSdk
    ? [resolve(installedSdk, "bin", "ostf-validate.mjs")]
    : process.features.typescript === "transform"
      ? ["--experimental-transform-types", fileURLToPath(new URL("../../../tools/check_typescript_sdk_source.mjs", import.meta.url)), "--validator"]
      : [fileURLToPath(new URL("../bin/ostf-validate.mjs", import.meta.url))];
  const graphDirectory = await mkdtemp(join(tmpdir(), "ostf-reproducibility-"));
  const graphInput = join(graphDirectory, "broken.ostfp");
  try {
    await writeFile(graphInput, brokenZip);
    const cli = spawnSync(process.execPath, [...validator, graphInput], { encoding: "utf8" });
    assert.equal(cli.status, 1, cli.stderr);
    assert.deepEqual(JSON.parse(cli.stdout).diagnostics, brokenResult.diagnostics);
    await writeFile(graphInput, externalZip);
    const available = spawnSync(process.execPath, [...validator, graphInput], { encoding: "utf8" });
    assert.equal(available.status, 0, available.stderr);
    assert.deepEqual(JSON.parse(available.stdout).evidenceAvailability, externalResult.evidenceAvailability);
  } finally {
    await unlink(graphInput);
    await rmdir(graphDirectory);
  }
  const reference = async (bytes, recordType, recordId) => ({
    document: { ...await identifyBytes(bytes, 65536), mediaType: "application/json" }, recordType, recordId,
  });
  const inspect = (bytes, index = 0) => inspectImplementationProfileEvidence(encode(profile), 16384,
    claim.id, index, bytes, 65536);
  claim.basis = "reported-observation";
  claim.evidence = [await reference(report, "observation", "expected-retention"), await reference(report, "claim", "retain-a")];
  const observation = await inspect(report);
  assert.equal(observation.status, "observation-reference");
  assert.equal(observation.basis, "authored-fixture");
  assert.equal(observation.observedStatus, "not-run");
  assert.equal(observation.linkedClaimId, "retain-a");
  assert.deepEqual(observation.report.copyBytes(), report);
  assert.equal((await inspect(report, 1)).status, "claim-reference");
  await assert.rejects(inspect(Buffer.concat([report, Buffer.from("\n")])), errorCode("SDK.STALE_ARTIFACT"));
  const sameLength = report.slice();
  sameLength[0] ^= 1;
  await assert.rejects(inspect(sameLength), errorCode("SDK.STALE_ARTIFACT"));
  claim.evidence[0].recordId = "retain-a";
  await assert.rejects(inspect(report), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const forged = JSON.parse(Buffer.from(report));
  forged.observations[0].status = "met";
  const forgedBytes = encode(forged);
  claim.evidence[0] = await reference(forgedBytes, "observation", "expected-retention");
  await assert.rejects(inspect(forgedBytes), errorCode("SDK.INVALID_STRUCTURE"));
  const opaque = Buffer.from("external report");
  claim.evidence[0] = await reference(opaque, "external-report", "opaque-id");
  assert.equal((await inspect(opaque)).status, "artifact-only");
  const supplied = new Map(["reference-a", "reference-b"].map(id => [id, project.readMember(`resources/${id}.json`).copyBytes()]));
  const verify = (bytes, resources = supplied, budget = 65536) => verifyImplementationObservationBindings(encode(profile), 16384,
    claim.id, 0, bytes, 65536, resources, 65536, budget);
  claim.evidence[0] = await reference(report, "observation", "expected-retention");
  await assert.rejects(verify(report), errorCode("SDK.UNSUPPORTED_FORMAT"));
  // Synthetic executed-report shape for binding checks only.
  const executed = JSON.parse(Buffer.from(report));
  const record = executed.observations[0];
  delete record.expectedOutcome;
  Object.assign(record, { basis: "execution", status: "met", observer: "binding-test",
    observedAt: "2026-11-28T00:00:00Z", environmentId: executed.environments[0].id, evidenceResourceIds: ["reference-b"] });
  executed.claims[0].reference = { resourceId: "reference-b" };
  const executedBytes = encode(executed);
  claim.evidence[0] = await reference(executedBytes, "observation", "expected-retention");
  const bindings = await verify(executedBytes);
  const scopedGraph = JSON.parse(Buffer.from(executedBytes));
  const baseResource = scopedGraph.resources.find(row => row.id === "reference-a");
  baseResource.dependencies = ["needed-state"];
  scopedGraph.resources.push({ ...baseResource, id: "needed-state", dependencies: [] },
    { ...baseResource, id: "unrelated", dependencies: [] });
  const scopedMember = ByteSequence.capture(encode(scopedGraph), graphLimits.maxExpandedBytes);
  reportDescriptor.sha256 = (await scopedMember.identify()).sha256;
  const scopedZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(encode(graphManifest), graphLimits.maxExpandedBytes), project.score.original,
    graphMembers.map(([path, data]) => [path, path === reportDescriptor.path ? scopedMember : data]), graphLimits);
  const scopedProject = await inspectOstfp(scopedZip.copyBytes(), graphLimits);
  const scopedReference = await reference(scopedMember.copyBytes(), "observation", "expected-retention");
  claim.evidence[0] = scopedReference;
  const availability = await inspectPackagedObservationAvailability(encode(profile), 16384, claim.id, 0,
    scopedProject, reportDescriptor.path, 65536);
  assert.deepEqual(availability.resources, [
    { resourceId: "reference-a", status: "bound" }, { resourceId: "reference-b", status: "bound" },
    { resourceId: "needed-state", status: "unbound" },
  ]);
  const direct = await inspectPackagedObservationAvailability(encode(profile), 16384, claim.id, 0,
    scopedProject, reportDescriptor.path, 65536, { includeDependencies: false });
  assert.deepEqual(direct.resources, availability.resources.slice(0, 2));
  const packagedArgs = [encode(profile), 16384, claim.id, 0, scopedProject, reportDescriptor.path, 65536, 65536];
  await assert.rejects(recomputePackagedObservation(...packagedArgs, 65536), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(recomputePackagedObservation(...packagedArgs, 25, undefined, { includeDependencies: false }),
    errorCode("SDK.RESOURCE_LIMIT"));
  const packagedComparison = await recomputePackagedObservation(...packagedArgs, 65536, undefined, { includeDependencies: false });
  assert.equal(packagedComparison.computedStatus, "unmet");
  assert.deepEqual(packagedComparison.bindings.map(row => row.resourceId), ["reference-a", "reference-b"]);
  const stateBytes = supplied.get("reference-a");
  const combinedLimit = stateBytes.length * 2 + supplied.get("reference-b").length;
  const useExternal = (entries, budget = combinedLimit) => recomputePackagedObservation(...packagedArgs, budget,
    undefined, { externalResources: new Map(entries) });
  const mixedEvidence = await useExternal([["needed-state", stateBytes]]);
  assert.equal(mixedEvidence.computedStatus, packagedComparison.computedStatus);
  assert.deepEqual(mixedEvidence.externallySuppliedResourceIds, ["needed-state"]);
  await assert.rejects(useExternal([["needed-state", stateBytes]], combinedLimit - 1), errorCode("SDK.RESOURCE_LIMIT"));
  await assert.rejects(useExternal([["needed-state", Buffer.alloc(stateBytes.length)]]), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(useExternal([["reference-a", stateBytes]]), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(useExternal([["unrelated", stateBytes]]), errorCode("SDK.INVALID_ARGUMENT"));
  claim.evidence[0] = await reference(executedBytes, "observation", "expected-retention");
  assert.equal(bindings.observedStatus, "met");
  assert.deepEqual(bindings.bindings.map(row => row.resourceId), ["reference-a", "reference-b"]);
  assert.deepEqual(bindings.bindings[1].original.copyBytes(), supplied.get("reference-b"));
  await assert.rejects(verify(executedBytes, new Map([["reference-a", supplied.get("reference-a")]])),
    errorCode("SDK.UNRESOLVED_RESOURCE"));
  const badResources = new Map(supplied);
  badResources.set("reference-b", Uint8Array.from(supplied.get("reference-b"), byte => byte ^ 1));
  await assert.rejects(verify(executedBytes, badResources), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verify(executedBytes, supplied, 25), errorCode("SDK.RESOURCE_LIMIT"));
  const recompute = async (document, resources = supplied) => {
    const bytes = encode(document);
    claim.evidence[0] = await reference(bytes, "observation", "expected-retention");
    return recomputeImplementationObservationEquality(encode(profile), 16384, claim.id, 0, bytes, 65536, resources, 65536, 65536);
  };
  const byteComparison = await recompute(executed);
  assert.equal(byteComparison.observedStatus, "met");
  assert.equal(byteComparison.computedStatus, "unmet");
  assert.equal(byteComparison.matchesReportedStatus, false);
  assert.deepEqual(byteComparison.measurementConsistency, { status: "missing" });
  const reported = { metric: "bytes-equal", unit: "boolean", value: false };
  for (const [measurements, expected] of [
    [[reported], { status: "match", reportedValue: false }],
    [[{ ...reported, value: true }], { status: "mismatch", reportedValue: true }],
    [[{ ...reported, unit: "bytes" }], { status: "invalid" }],
    [[{ ...reported, value: 0 }], { status: "invalid" }],
    [[{ ...reported, metric: "json-value-equal" }], { status: "missing" }],
    [[reported, reported], { status: "ambiguous" }],
    [[], { status: "invalid" }],
  ]) {
    record.measurements = measurements;
    const comparison = await recompute(executed);
    assert.deepEqual(comparison.measurementConsistency, expected);
    assert.equal(comparison.matchesReportedStatus, false);
  }
  delete record.measurements;
  const target = executed.claims[0];
  const byteSelector = { kind: "byte-range", range: { offset: 0, length: 1 } };
  target.subject.selector = byteSelector;
  target.reference.selector = byteSelector;
  assert.equal((await recompute(executed)).computedStatus, "met");
  target.criterion.kind = "json-value-equal";
  delete target.subject.selector;
  delete target.reference.selector;
  assert.equal((await recompute(executed)).computedStatus, "met");
  target.subject.selector = { kind: "json-pointer", pointer: "/tempo" };
  target.reference.selector = { kind: "json-pointer", pointer: "/tempo" };
  assert.equal((await recompute(executed)).matchesReportedStatus, true);
  target.reference.selector.pointer = "/missing";
  await assert.rejects(recompute(executed), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const selectedBytes = Buffer.from('{"records":[{"id":"row","value":120}]}');
  const alternate = Buffer.from('{"records":[{"value":120.0,"id":"row"}]}');
  const localResources = new Map([["reference-a", selectedBytes], ["reference-b", alternate]]);
  for (const resource of executed.resources) Object.assign(resource, await identifyBytes(localResources.get(resource.id), 65536));
  target.subject.selector = target.reference.selector = { kind: "local-id", collectionPointer: "/records", id: "row" };
  assert.equal((await recompute(executed, localResources)).computedStatus, "met");
  for (const [text, code] of [
    ['{"records":[{"id":"row"},{"id":"row"}]}', "SDK.UNRESOLVED_RESOURCE"],
    ['{"records":[{"id":"row","value":120.000000000000000001}]}', "SDK.NUMBER_RANGE"],
    ['{"records":[{"id":"row","value":"\\ud800"}]}', "SDK.INVALID_JSON"],
  ]) {
    const bytes = Buffer.from(text);
    localResources.set("reference-b", bytes);
    Object.assign(executed.resources.find(row => row.id === "reference-b"), await identifyBytes(bytes, 65536));
    await assert.rejects(recompute(executed, localResources), errorCode(code));
  }
  target.criterion.kind = "bytes-equal";
  delete target.reference;
  delete target.subject.selector;
  assert.equal((await recompute(executed, localResources)).computedStatus, "met");
  const pcm = JSON.parse(await readFile(new URL("../../fixtures/pcm-observation-comparison.json", import.meta.url), "utf8"));
  const wave = (samples, rate = pcm.sampleRateHz, channels = pcm.audioChannels, bits = 16) => {
    const width = bits / 8, size = samples.length * width, alignment = channels * width;
    const bytes = Buffer.alloc(44 + size + size % 2);
    bytes.write("RIFF", 0);
    bytes.writeUInt32LE(bytes.length - 8, 4);
    bytes.write("WAVEfmt ", 8);
    bytes.writeUInt32LE(16, 16);
    bytes.writeUInt16LE(1, 20);
    bytes.writeUInt16LE(channels, 22);
    bytes.writeUInt32LE(rate, 24);
    bytes.writeUInt32LE(rate * alignment, 28);
    bytes.writeUInt16LE(alignment, 32);
    bytes.writeUInt16LE(bits, 34);
    bytes.write("data", 36);
    bytes.writeUInt32LE(size, 40);
    samples.forEach((sample, index) => bytes.writeIntLE(sample, 44 + index * width, width));
    return bytes;
  };
  const audio = new Map([["reference-a", wave(pcm.subjectSamples)], ["reference-b", wave(pcm.referenceSamples)]]);
  for (const resource of executed.resources) {
    Object.assign(resource, await identifyBytes(audio.get(resource.id), 65536), {
      mediaType: "audio/wav", decodedAudio: { sampleRateHz: pcm.sampleRateHz, audioChannels: pcm.audioChannels, frameCount: 2,
        sampleConvention: "normalized-linear-amplitude", decoderDescription: pcmWaveS16leDecoder },
    });
  }
  target.reference = { resourceId: "reference-b" };
  target.criterion = { kind: "pcm-max-absolute-error", alignment: "none", tolerance: 0.5 };
  const comparePcm = async (maxFrames = 2, document = executed, resources = audio) => {
    const bytes = encode(document);
    claim.evidence[0] = await reference(bytes, "observation", "expected-retention");
    return recomputeImplementationObservationPcm(encode(profile), 16384, claim.id, 0, bytes, 65536, resources, 65536, 65536, maxFrames);
  };
  const depths = JSON.parse(await readFile(new URL("../../fixtures/pcm-depth-comparison.json", import.meta.url), "utf8"));
  for (const testCase of depths.cases) {
    const document = structuredClone(executed);
    const resources = new Map();
    for (const [role, id] of [["subject", "reference-a"], ["reference", "reference-b"]]) {
      const bits = testCase[role + "Bits"];
      const samples = testCase[role];
      const bytes = wave(samples, depths.sampleRateHz, testCase.channels, bits);
      resources.set(id, bytes);
      const descriptor = document.resources.find(row => row.id === id);
      Object.assign(descriptor, await identifyBytes(bytes, 65536));
      const declaredBits = role === "subject" ? testCase.declaredSubjectBits ?? bits : bits;
      Object.assign(descriptor.decodedAudio, { audioChannels: testCase.channels, frameCount: samples.length / testCase.channels,
        decoderDescription: `ostf-sdk-riff-wave-s${declaredBits}le-v1` });
    }
    for (const kind of ["pcm-max-absolute-error", "pcm-root-mean-square-error"]) {
      document.claims[0].criterion = { kind, alignment: "none", tolerance: testCase.tolerance ?? 0, ...(testCase.window && { window: testCase.window }) };
      const compare = () => comparePcm(testCase.subject.length / testCase.channels, document, resources);
      if (testCase.error) {
        await assert.rejects(compare, errorCode(testCase.error), testCase.name);
      } else {
        const result = await compare();
        const steps = kind === "pcm-max-absolute-error" ? testCase.maxIn24BitSteps : testCase.rmsIn24BitSteps;
        assert.equal(result.computedValue, steps / 8388608, testCase.name);
        assert.equal(result.computedStatus, steps / 8388608 <= (testCase.tolerance ?? 0) ? "met" : "unmet");
        assert.equal(result.comparedFrames, testCase.window?.frameCount ?? testCase.subject.length / testCase.channels);
      }
    }
  }
  const peak = await comparePcm();
  assert.equal(peak.computedValue, pcm.expectedMaximum);
  assert.equal(peak.computedStatus, "met");
  const pcmManifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const pcmReport = ByteSequence.capture(encode(executed), 65536);
  pcmManifest.documents.find(row => row.path === reportDescriptor.path).sha256 = (await pcmReport.identify()).sha256;
  const pcmMembers = new Map([[reportDescriptor.path, pcmReport]]);
  for (const [id, bytes] of audio) {
    const binding = pcmManifest.bindings.find(row => row.resourceKind === "reproducibilityResource" && row.resourceId === id);
    const asset = pcmManifest.assets.find(row => row.id === binding.assetId);
    const member = ByteSequence.capture(bytes, 65536);
    Object.assign(asset, { sha256: (await member.identify()).sha256, sizeBytes: member.byteLength, mediaType: "audio/wav" });
    pcmMembers.set(asset.path, member);
  }
  const pcmZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(encode(pcmManifest), graphLimits.maxExpandedBytes), project.score.original,
    [...pcmManifest.documents, ...pcmManifest.assets].map(({ path }) => [path, pcmMembers.get(path) ?? project.readMember(path)]),
    graphLimits);
  const pcmProject = await inspectOstfp(pcmZip.copyBytes(), graphLimits);
  const pcmArgs = [encode(profile), 16384, claim.id, 0, pcmProject, reportDescriptor.path, 65536, 65536, 65536];
  await assert.rejects(recomputePackagedObservation(...pcmArgs), errorCode("SDK.INVALID_ARGUMENT"));
  assert.equal((await recomputePackagedObservation(...pcmArgs, 2)).computedValue, pcm.expectedMaximum);
  const mixed = pcm.mixedPackage;
  const externalBinding = pcmManifest.bindings.find(row =>
    row.resourceKind === "reproducibilityResource" && row.resourceId === mixed.externalResourceId);
  pcmManifest.bindings = pcmManifest.bindings.filter(row => row !== externalBinding);
  pcmManifest.assets = pcmManifest.assets.filter(row => row.id !== externalBinding.assetId);
  const mixedZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(encode(pcmManifest), graphLimits.maxExpandedBytes), project.score.original,
    [...pcmManifest.documents, ...pcmManifest.assets].map(({ path }) => [path, pcmMembers.get(path) ?? project.readMember(path)]),
    graphLimits);
  const mixedPcm = await inspectOstfp(mixedZip.copyBytes(), graphLimits);
  const mixedArgs = [encode(profile), 16384, claim.id, 0, mixedPcm, reportDescriptor.path, 65536, 65536];
  const externalWave = audio.get(mixed.externalResourceId);
  const mixedOptions = { externalResources: new Map([[mixed.externalResourceId, externalWave]]) };
  const mixedPeak = await recomputePackagedObservation(...mixedArgs, mixed.totalByteLength, mixed.frameCount, mixedOptions);
  assert.equal(mixedPeak.computedValue, pcm.expectedMaximum);
  assert.equal(mixedPeak.comparedFrames, mixed.frameCount);
  assert.deepEqual(mixedPeak.bindings.map(row => row.resourceId), [mixed.localResourceId, mixed.externalResourceId]);
  assert.deepEqual(mixedPeak.externallySuppliedResourceIds, [mixed.externalResourceId]);
  await assert.rejects(recomputePackagedObservation(...mixedArgs, mixed.totalByteLength, mixed.frameCount),
    errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(recomputePackagedObservation(...mixedArgs, mixed.totalByteLength - 1, mixed.frameCount, mixedOptions),
    errorCode("SDK.RESOURCE_LIMIT"));
  await assert.rejects(recomputePackagedObservation(...mixedArgs, mixed.totalByteLength, mixed.frameCount - 1, mixedOptions),
    errorCode("SDK.RESOURCE_LIMIT"));
  const modifiedWave = Buffer.from(externalWave);
  modifiedWave[modifiedWave.length - 1] ^= 1;
  await assert.rejects(recomputePackagedObservation(...mixedArgs, mixed.totalByteLength, mixed.frameCount,
    { externalResources: new Map([[mixed.externalResourceId, modifiedWave]]) }), errorCode("SDK.STALE_ARTIFACT"));
  const offset = mixed.offsetRms;
  const offsetWave = wave(offset.referenceSamples);
  const offsetReport = JSON.parse(encode(executed));
  const offsetClaim = offsetReport.claims[0];
  offsetClaim.criterion = { kind: "pcm-root-mean-square-error", alignment: "none", tolerance: offset.tolerance };
  offsetClaim.subject.selector = { kind: "audio-frames", window: offset.subjectWindow };
  offsetClaim.reference.selector = { kind: "audio-frames", window: offset.referenceWindow };
  Object.assign(offsetReport.resources.find(row => row.id === mixed.externalResourceId), await identifyBytes(offsetWave, 65536));
  offsetReport.observations[0].measurements = [{ metric: offsetClaim.criterion.kind, unit: "normalized-linear-amplitude",
    value: offset.expectedRms, comparedFrames: offset.subjectWindow.frameCount, comparedChannels: pcm.audioChannels }];
  const offsetMember = ByteSequence.capture(encode(offsetReport), 65536);
  pcmManifest.documents.find(row => row.path === reportDescriptor.path).sha256 = (await offsetMember.identify()).sha256;
  pcmMembers.set(reportDescriptor.path, offsetMember);
  const offsetZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    ByteSequence.capture(encode(pcmManifest), graphLimits.maxExpandedBytes), project.score.original,
    [...pcmManifest.documents, ...pcmManifest.assets].map(({ path }) => [path, pcmMembers.get(path) ?? project.readMember(path)]),
    graphLimits);
  const offsetProject = await inspectOstfp(offsetZip.copyBytes(), graphLimits);
  claim.evidence[0] = await reference(offsetMember.copyBytes(), "observation", "expected-retention");
  const offsetArgs = [encode(profile), 16384, claim.id, 0, offsetProject, reportDescriptor.path, 65536, 65536];
  const offsetOptions = { externalResources: new Map([[mixed.externalResourceId, offsetWave]]) };
  const offsetResult = await recomputePackagedObservation(...offsetArgs, mixed.totalByteLength, 1, offsetOptions);
  assert.equal(offsetResult.computedValue, offset.expectedRms);
  assert.equal(offsetResult.computedStatus, "met");
  assert.equal(offsetResult.comparedFrames, 1);
  assert.equal(offsetResult.measurementConsistency.status, "match");
  await assert.rejects(recomputePackagedObservation(...offsetArgs, mixed.totalByteLength - 1, 1, offsetOptions),
    errorCode("SDK.RESOURCE_LIMIT"));
  let auditProject;
  const recomputeVariant = async (bytes, evidence = {}, byteLimit = mixed.totalByteLength) => {
    const rejectedMember = ByteSequence.capture(encode(offsetReport), 65536);
    pcmManifest.documents.find(row => row.path === reportDescriptor.path).sha256 = (await rejectedMember.identify()).sha256;
    pcmMembers.set(reportDescriptor.path, rejectedMember);
    const rejectedZip = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
      ByteSequence.capture(encode(pcmManifest), graphLimits.maxExpandedBytes), project.score.original,
      [...pcmManifest.documents, ...pcmManifest.assets].map(({ path }) => [path, pcmMembers.get(path) ?? project.readMember(path)]),
      graphLimits);
    const rejected = await inspectOstfp(rejectedZip.copyBytes(), graphLimits);
    auditProject = rejected;
    claim.evidence[0] = await reference(rejectedMember.copyBytes(), "observation", "expected-retention");
    return recomputePackagedObservation(encode(profile), 16384, claim.id, 0, rejected,
      reportDescriptor.path, 65536, 65536, byteLimit, 2,
      { externalResources: new Map([[mixed.externalResourceId, bytes]]), ...evidence });
  };
  for (const invalidWindow of offset.invalidReferenceWindows) {
    offsetClaim.reference.selector.window = invalidWindow.window;
    await assert.rejects(recomputeVariant(offsetWave), error => {
      assert.ok(errorCode(invalidWindow.code)(error));
      assert.equal(error.pointer, invalidWindow.pointer);
      assert.equal(error instanceof PcmComparisonUnavailableError, Boolean(invalidWindow.mismatch));
      assert.deepEqual(error.mismatch, invalidWindow.mismatch);
      return true;
    });
  }
  offsetClaim.reference.selector.window = offset.referenceWindow;
  offsetReport.resources.push({ ...offsetReport.resources.find(row => row.id === mixed.localResourceId), id: "extra-audit-resource" });
  for (const incompatible of offset.incompatibleReferences) {
    const bytes = wave(incompatible.samples, incompatible.sampleRateHz, incompatible.audioChannels);
    const descriptor = offsetReport.resources.find(row => row.id === mixed.externalResourceId);
    Object.assign(descriptor, await identifyBytes(bytes, 65536));
    Object.assign(descriptor.decodedAudio, { sampleRateHz: incompatible.sampleRateHz, audioChannels: incompatible.audioChannels });
    let savedAudit;
    let auditReport;
    await assert.rejects(recomputeVariant(bytes), error => {
      assert.ok(error instanceof PcmComparisonUnavailableError);
      assert.equal(error.diagnostic.code, "SDK.UNSUPPORTED_FORMAT");
      assert.equal(error.message, incompatible.message);
      assert.deepEqual(error.mismatch, incompatible.mismatch);
      assert.deepEqual(error.externallySuppliedResourceIds, [mixed.externalResourceId]);
      assert.deepEqual(error.verifiedEvidence.bindings[1].original.copyBytes(), new Uint8Array(bytes));
      assert.equal(error.verifiedEvidence.observedStatus, "met");
      assert.equal("computedStatus" in error.verifiedEvidence, false);
      const audit = JSON.parse(JSON.stringify(error.toAuditRecord()));
      savedAudit = audit;
      auditReport = error.verifiedEvidence.report.copyBytes();
      assert.equal(audit.kind, "ostf-sdk-pcm-comparison-audit");
      assert.equal(audit.comparison, "unavailable");
      assert.equal(audit.observationId, "expected-retention");
      assert.equal(audit.reportedStatus, "met");
      assert.deepEqual(audit.reportIdentity, error.verifiedEvidence.reportIdentity);
      assert.deepEqual(audit.verifiedResources, error.verifiedEvidence.bindings.map(({ resourceId, identity }) =>
        ({ resourceId, identity })));
      assert.deepEqual(audit.externallySuppliedResourceIds, [mixed.externalResourceId]);
      assert.equal("computedValue" in audit, false);
      return true;
    });
    const inputs = new Map([[mixed.localResourceId, audio.get(mixed.localResourceId)], [mixed.externalResourceId, bytes]]);
    const rechecked = await verifyPcmAuditRecord(savedAudit, auditReport, 65536, inputs, 65536, mixed.totalByteLength);
    assert.equal(rechecked.scope, "pcm-audit-listed-identities");
    assert.deepEqual(rechecked.verifiedResources, savedAudit.verifiedResources);
    const checkScope = (audit, options) => verifyPcmAuditScope(audit, encode(profile), 16384, claim.id, 0,
      auditReport, 65536, inputs, 65536, 65536, options);
    const scopedAudit = await checkScope(savedAudit);
    assert.equal(scopedAudit.scope, "pcm-audit-selected-identities");
    assert.deepEqual(scopedAudit.evidenceScope, {
      includeDependencies: true, includeProcessResources: false, includeObservationEnvironmentResources: false,
    });
    assert.deepEqual(scopedAudit.evidenceScope, savedAudit.evidenceScope);
    const { evidenceScope, ...legacyAudit } = savedAudit;
    assert.equal((await checkScope(legacyAudit, { includeDependencies: true })).scope, scopedAudit.scope);
    await assert.rejects(checkScope(savedAudit, { includeDependencies: false }), errorCode("SDK.INVALID_ARGUMENT"));
    await assert.rejects(checkScope({ ...savedAudit, evidenceScope: { ...evidenceScope, includeDependencies: 1 } }),
      errorCode("SDK.INVALID_STRUCTURE"));
    const incomplete = { ...savedAudit, verifiedResources: savedAudit.verifiedResources.slice(0, 1) };
    assert.equal((await verifyPcmAuditRecord(incomplete, auditReport, 65536, inputs, 65536, 65536)).verifiedResources.length, 1);
    await assert.rejects(checkScope(incomplete), errorCode("SDK.UNRESOLVED_RESOURCE"));
    inputs.set("extra-audit-resource", audio.get(mixed.localResourceId));
    await assert.rejects(checkScope({ ...savedAudit, verifiedResources: [...savedAudit.verifiedResources,
      { ...savedAudit.verifiedResources[0], resourceId: "extra-audit-resource" }] }), errorCode("SDK.INVALID_STRUCTURE"));
    await assert.rejects(verifyPcmAuditRecord({ ...savedAudit, reportedStatus: "unmet" }, auditReport, 65536,
      inputs, 65536, mixed.totalByteLength), errorCode("SDK.STALE_ARTIFACT"));
    inputs.delete(mixed.externalResourceId);
    await assert.rejects(verifyPcmAuditRecord(savedAudit, auditReport, 65536, inputs, 65536,
      mixed.totalByteLength), errorCode("SDK.UNRESOLVED_RESOURCE"));
  }
  const auditFixture = mixed.auditScope;
  const pcmObservation = offsetReport.observations[0];
  const observedEnvironment = offsetReport.environments.find(row => row.id === pcmObservation.environmentId);
  observedEnvironment.configurationResourceIds = [auditFixture.environmentResourceId];
  const processEnvironment = { ...observedEnvironment, id: "audit-processing-env", configurationResourceIds: [] };
  offsetReport.environments.push(processEnvironment);
  offsetReport.processes = [{
    id: "audit-comparison-step", kind: "comparison", recordKind: "recipe", limitations: [],
    environmentId: processEnvironment.id, softwareId: processEnvironment.software[0].id,
    inputResourceIds: [mixed.localResourceId], outputResourceIds: [], parameterResourceId: auditFixture.processResourceId,
  }];
  pcmObservation.processId = offsetReport.processes[0].id;
  const externalScopeBytes = new Map(Object.entries(auditFixture.payloads).map(([id, value]) => [id, Buffer.from(value)]));
  for (const [resourceId, bytes] of externalScopeBytes) {
    offsetReport.resources.push({ id: resourceId, kind: "state", uri: `evidence/${resourceId}.json`,
      mediaType: "application/json", ...await identifyBytes(bytes, 65536),
      ...(resourceId === auditFixture.processResourceId && { dependencies: [auditFixture.dependencyResourceId] }) });
  }
  const incompatible = offset.incompatibleReferences[1];
  const referenceWave = wave(incompatible.samples, incompatible.sampleRateHz, incompatible.audioChannels);
  externalScopeBytes.set(mixed.externalResourceId, referenceWave);
  let persistedAudit, persistedReport, unpinnedAudit;
  await assert.rejects(recomputeVariant(referenceWave, {
    includeDependencies: true, includeProcessResources: true, includeObservationEnvironmentResources: true,
    externalResources: externalScopeBytes,
  }, 65536), error => {
    assert.ok(error instanceof PcmComparisonUnavailableError);
    persistedAudit = JSON.parse(JSON.stringify(error.toAuditRecord()));
    unpinnedAudit = error.toAuditRecord({ includePackageIdentity: false });
    persistedReport = error.verifiedEvidence.report.copyBytes();
    return true;
  });
  const auditInputs = new Map([...externalScopeBytes, [mixed.localResourceId, audio.get(mixed.localResourceId)]]);
  const verifyPersisted = audit => verifyPcmAuditScope(audit, encode(profile), 16384, claim.id, 0,
    persistedReport, 65536, auditInputs, 65536, 65536);
  const verifiedScope = await verifyPersisted(persistedAudit);
  assert.deepEqual(verifiedScope.evidenceScope, {
    includeDependencies: true, includeProcessResources: true, includeObservationEnvironmentResources: true,
  });
  assert.deepEqual(new Set(verifiedScope.verifiedResources.map(row => row.resourceId)), new Set(auditInputs.keys()));
  const checkOrigins = audit => verifyPackagedPcmAuditOrigins(audit, auditProject, reportDescriptor.path, 65536);
  const origins = await checkOrigins(persistedAudit);
  assert.equal(origins.scope, "pcm-audit-package-origins");
  assert.deepEqual(origins.packageIdentity, await auditProject.original.identify());
  assert.deepEqual(origins.packageIdentity, persistedAudit.packageIdentity);
  const verifyFromPackage = (audit, externalResources, budget = 65536, project = auditProject) =>
    verifyPackagedPcmAudit(audit, encode(profile), 16384, claim.id, 0, project, reportDescriptor.path, 65536,
      65536, budget, { externalResources });
  const unified = await verifyFromPackage(persistedAudit, externalScopeBytes);
  assert.equal(unified.scope, "pcm-audit-package-evidence");
  assert.deepEqual(unified.origins, origins);
  assert.deepEqual(unified.verifiedResources, verifiedScope.verifiedResources);
  const auditCliDirectory = await mkdtemp(join(tmpdir(), "ostf-pcm-audit-"));
  const written = [];
  try {
    const store = async (name, bytes) => {
      const path = join(auditCliDirectory, name);
      await writeFile(path, bytes);
      written.push(path);
      return path;
    };
    const auditPath = await store("audit.json", encode(persistedAudit));
    const profilePath = await store("profile.json", encode(profile));
    const packagePath = await store("evidence.ostfp", auditProject.original.copyBytes());
    const cliArgs = ["--pcm-audit", auditPath, profilePath, claim.id, "0", packagePath, reportDescriptor.path];
    const externalPairs = [];
    for (const [id, bytes] of externalScopeBytes) externalPairs.push(id, await store(`${id}.bin`, bytes));
    const runAudit = (pairs, options = [], selectedAudit = auditPath) =>
      spawnSync(process.execPath, [...validator, "--pcm-audit", ...options, selectedAudit, ...cliArgs.slice(2), ...pairs],
        { encoding: "utf8" });
    const passed = runAudit(externalPairs);
    assert.equal(passed.status, 0, passed.stderr || passed.stdout);
    assert.deepEqual(JSON.parse(passed.stdout).auditVerification, unified);
    await checkPcmAuditCliCases({ directory: auditCliDirectory, store, runAudit, externalPairs, externalResources: externalScopeBytes });
    const { evidenceScope: savedScope, ...legacyRecord } = persistedAudit;
    assert.equal(savedScope.includeDependencies, true);
    const legacyPath = await store("legacy-audit.json", encode(legacyRecord));
    const legacyWithoutScope = runAudit(externalPairs, [], legacyPath);
    assert.equal(legacyWithoutScope.status, 1);
    assert.equal(JSON.parse(legacyWithoutScope.stdout).error.code, "SDK.INVALID_STRUCTURE");
    const legacyScoped = runAudit(externalPairs, ["--scope", "dependencies,process,environment"], legacyPath);
    assert.equal(legacyScoped.status, 0, legacyScoped.stderr || legacyScoped.stdout);
    assert.deepEqual(JSON.parse(legacyScoped.stdout).auditVerification, unified);
    const conflict = runAudit(externalPairs, ["--scope", "direct"]);
    assert.equal(conflict.status, 1);
    assert.equal(JSON.parse(conflict.stdout).error.code, "SDK.INVALID_ARGUMENT");
    assert.equal(runAudit(externalPairs, ["--scope", "process,process"]).status, 2);
  } finally {
    for (const path of written) await unlink(path);
    await rmdir(auditCliDirectory);
  }
  const missingRef = new Map(externalScopeBytes);
  missingRef.delete(mixed.externalResourceId);
  await assert.rejects(verifyFromPackage(persistedAudit, missingRef), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(verifyFromPackage(persistedAudit, externalScopeBytes, 1), errorCode("SDK.RESOURCE_LIMIT"));
  const changedRef = new Map(externalScopeBytes);
  changedRef.set(mixed.externalResourceId, Buffer.alloc(referenceWave.byteLength));
  await assert.rejects(verifyFromPackage(persistedAudit, changedRef), errorCode("SDK.STALE_ARTIFACT"));
  const omitted = auditFixture.dependencyResourceId;
  const incompleteAudit = { ...persistedAudit,
    verifiedResources: persistedAudit.verifiedResources.filter(row => row.resourceId !== omitted),
    externallySuppliedResourceIds: persistedAudit.externallySuppliedResourceIds.filter(id => id !== omitted) };
  const incompleteBytes = new Map(externalScopeBytes);
  incompleteBytes.delete(omitted);
  await checkOrigins(incompleteAudit);
  await assert.rejects(verifyFromPackage(incompleteAudit, incompleteBytes), errorCode("SDK.UNRESOLVED_RESOURCE"));
  assert.equal("packageIdentity" in unpinnedAudit, false);
  const reformattedManifest = ByteSequence.capture(
    Buffer.concat([Buffer.from(auditProject.readMember("manifest.json").copyBytes()), Buffer.from("\n")]),
    graphLimits.maxExpandedBytes);
  const repackedAuditZip = writeStoredOstfp(auditProject.scorePath, auditProject.readMember("mimetype"),
    reformattedManifest, auditProject.score.original,
    auditProject.memberPaths.filter(path => !["mimetype", "manifest.json", auditProject.scorePath].includes(path))
      .map(path => [path, auditProject.readMember(path)]), graphLimits);
  const repackedAuditProject = await inspectOstfp(repackedAuditZip.copyBytes(), graphLimits);
  const repackedOrigins = await verifyPackagedPcmAuditOrigins(unpinnedAudit, repackedAuditProject, reportDescriptor.path, 65536);
  assert.deepEqual(repackedOrigins.resources, origins.resources);
  assert.equal("packageIdentity" in repackedOrigins, false);
  const repackedEvidence = await verifyFromPackage(unpinnedAudit, externalScopeBytes, 65536, repackedAuditProject);
  assert.deepEqual(repackedEvidence.origins, repackedOrigins);
  assert.deepEqual(repackedEvidence.verifiedResources, unified.verifiedResources);
  assert.equal(Object.hasOwn(repackedEvidence, "computedValue"), false);
  await assert.rejects(verifyFromPackage(persistedAudit, externalScopeBytes, 65536, repackedAuditProject),
    errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyPackagedPcmAuditOrigins(persistedAudit, repackedAuditProject, reportDescriptor.path, 65536),
    error => errorCode("SDK.STALE_ARTIFACT")(error) && error.message === "Package bytes differ from the audit identity.");
  assert.deepEqual(origins.resources.filter(row => row.status === "bound").map(row => row.resourceId), [mixed.localResourceId]);
  assert.deepEqual(origins.resources.filter(row => row.status === "unbound").map(row => row.resourceId),
    persistedAudit.externallySuppliedResourceIds);
  await assert.rejects(checkOrigins({ ...persistedAudit,
    externallySuppliedResourceIds: [mixed.localResourceId, ...persistedAudit.externallySuppliedResourceIds] }),
  errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(checkOrigins({ ...persistedAudit, externallySuppliedResourceIds: [] }), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyPackagedPcmAuditOrigins(persistedAudit, project, reportDescriptor.path, 65536),
    errorCode("SDK.STALE_ARTIFACT"));
  for (const omittedId of Object.keys(auditFixture.payloads)) {
    const incomplete = { ...persistedAudit, verifiedResources: persistedAudit.verifiedResources.filter(row => row.resourceId !== omittedId) };
    await assert.rejects(verifyPersisted(incomplete), errorCode("SDK.UNRESOLVED_RESOURCE"));
  }
  await assert.rejects(comparePcm(1), errorCode("SDK.RESOURCE_LIMIT"));
  target.criterion = { kind: "pcm-root-mean-square-error", alignment: "none", tolerance: 0.3 };
  const rms = await comparePcm();
  assert.equal(rms.computedValue, pcm.expectedRms);
  assert.equal(rms.computedStatus, "unmet");
  const measured = { metric: target.criterion.kind, unit: "normalized-linear-amplitude",
    value: pcm.expectedRms, comparedFrames: 2, comparedChannels: 2 };
  executed.observations[0].measurements = [measured];
  assert.equal((await comparePcm()).measurementConsistency.status, "match");
  measured.comparedFrames = 1;
  assert.equal((await comparePcm()).measurementConsistency.status, "mismatch");
  measured.comparedFrames = 0;
  assert.equal((await comparePcm()).measurementConsistency.status, "invalid");
  delete executed.observations[0].measurements;
  target.subject.selector = { kind: "audio-frames", window: { startFrame: 1, frameCount: 1 } };
  target.reference.selector = { kind: "audio-frames", window: { startFrame: 0, frameCount: 1 } };
  assert.equal((await comparePcm(1)).computedValue, 0.5);
  target.criterion.window = { startFrame: 0, frameCount: 1 };
  await assert.rejects(comparePcm(), errorCode("SDK.INVALID_STRUCTURE"));
  delete target.criterion.window;
  executed.resources[1].decodedAudio.frameCount = 3;
  await assert.rejects(comparePcm(), errorCode("SDK.STALE_ARTIFACT"));
  const method = Buffer.from("Scoped evaluation method v1");
  executed.resources.push({ ...executed.resources[0], id: "method", ...await identifyBytes(method, 65536) });
  const verifyExternal = async resources => {
    const bytes = encode(executed);
    claim.evidence[0] = await reference(bytes, "observation", "expected-retention");
    return verify(bytes, resources);
  };
  target.criterion = { kind: "identified-method", methodResourceId: "method", resultUnit: "points",
    comparison: "greater-or-equal", threshold: 3 };
  const external = new Map([...audio, ["method", method]]);
  await assert.rejects(verifyExternal(audio), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(verifyExternal(new Map([...audio, ["method", Buffer.alloc(method.length)]])), errorCode("SDK.STALE_ARTIFACT"));
  const evaluated = await verifyExternal(external);
  assert.equal(evaluated.externalCriterion.threshold, 3);
  assert.deepEqual(evaluated.bindings.at(-1).original.copyBytes(), new Uint8Array(method));
  assert.equal(evaluated.reportedMethodMeasurement.status, "missing");
  for (const [value, unit, status] of [[3, "points", "match"], [2, "points", "mismatch"], [3, "seconds", "invalid"]]) {
    record.measurements = [{ metric: "identified-method", unit, value }];
    assert.equal((await verifyExternal(external)).reportedMethodMeasurement.status, status);
  }
  delete record.measurements;
  target.criterion = { kind: "human-protocol", protocolResourceId: "method", question: "Was the cue audible?" };
  await assert.rejects(verifyExternal(external), errorCode("SDK.INVALID_STRUCTURE"));
  record.basis = "human-decision";
  delete record.environmentId;
  assert.equal((await verifyExternal(external)).externalCriterion.question, target.criterion.question);
  const [subject, evidence, protocol] = executed.resources;
  protocol.dependencies = ["state"];
  subject.dependencies = ["state"];
  const state = { ...protocol, id: "state", dependencies: [evidence.id] };
  executed.resources.push(state);
  const all = new Map([...external, ["state", method]]);
  const verifyClosure = async (resources = all, budget = 65536) => {
    const bytes = encode(executed);
    claim.evidence[0] = await reference(bytes, "observation", "expected-retention");
    return verifyImplementationObservationBindings(encode(profile), 16384, claim.id, 0, bytes, 65536,
      resources, 65536, budget, true);
  };
  assert.equal((await verifyExternal(external)).bindings.length, 3);
  const closure = await verifyClosure();
  assert.equal(closure.scope, "implementation-observation-transitive-bindings");
  assert.deepEqual(closure.directResourceIds, ["reference-a", "reference-b", "method"]);
  assert.deepEqual(closure.bindings.find(row => row.resourceId === "state").dependencies, [evidence.id]);
  assert.equal(closure.bindings.filter(row => row.resourceId === "state").length, 1);
  const total = [...all.values()].reduce((sum, bytes) => sum + bytes.length, 0);
  await verifyClosure(all, total);
  await assert.rejects(verifyClosure(all, total - 1), errorCode("SDK.RESOURCE_LIMIT"));
  await assert.rejects(verifyClosure(external), errorCode("SDK.UNRESOLVED_RESOURCE"));
  state.dependencies = [protocol.id];
  await assert.rejects(verifyClosure(), errorCode("SDK.INVALID_STRUCTURE"));
  state.dependencies = ["absent"];
  await assert.rejects(verifyClosure(), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const environment = executed.environments[0];
  const softwareId = environment.software[0].id;
  const stage = { id: "stage", environmentId: environment.id, softwareId,
    inputResourceIds: [subject.id], outputResourceIds: [evidence.id] };
  const comparison = { ...stage, id: "comparison", dependsOnProcessIds: ["stage"] };
  executed.processes = [stage, comparison];
  record.processId = "comparison";
  const checked = (await verifyExternal(external)).provenance;
  assert.deepEqual(checked.map(row => row.processId), ["comparison", "stage"]);
  assert.deepEqual(checked[1].resourceIds, [subject.id, evidence.id]);
  stage.dependsOnProcessIds = ["comparison"];
  await assert.rejects(verifyExternal(external), errorCode("SDK.INVALID_STRUCTURE"));
  delete stage.dependsOnProcessIds;
  stage.softwareId = "wrong-software";
  await assert.rejects(verifyExternal(external), errorCode("SDK.UNRESOLVED_RESOURCE"));
  stage.softwareId = softwareId;
  stage.randomStreamIds = ["rng"];
  environment.randomStreams = [{ id: "rng", seedResourceId: state.id }];
  assert.ok((await verifyExternal(external)).provenance[1].resourceIds.includes(state.id));
  environment.randomStreams[0].seedResourceId = "missing-seed";
  await assert.rejects(verifyExternal(external), errorCode("SDK.UNRESOLVED_RESOURCE"));
  environment.randomStreams[0].seedResourceId = state.id;
  const verifyProcessBytes = async (resources, budget = 65536, followDependencies = false) => {
    const bytes = encode(executed);
    claim.evidence[0] = await reference(bytes, "observation", "expected-retention");
    return verifyImplementationObservationBindings(encode(profile), 16384, claim.id, 0, bytes, 65536,
      resources, 65536, budget, followDependencies, true);
  };
  const pinned = await verifyProcessBytes(all, total);
  assert.deepEqual(pinned.processResourceIds, [subject.id, evidence.id, state.id]);
  assert.equal(pinned.bindings.filter(row => row.resourceId === state.id).length, 1);
  await assert.rejects(verifyProcessBytes(external), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(verifyProcessBytes(all, total - 1), errorCode("SDK.RESOURCE_LIMIT"));
  await assert.rejects(verifyProcessBytes(new Map([...all, [state.id, Buffer.alloc(method.length)]])), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyProcessBytes(all, total, true), errorCode("SDK.UNRESOLVED_RESOURCE"));
  delete subject.dependencies;
  delete protocol.dependencies;
  state.dependencies = [evidence.id];
  const combined = await verifyProcessBytes(all, total, true);
  assert.ok(combined.directResourceIds.includes(state.id));
  assert.deepEqual(combined.bindings.find(row => row.resourceId === state.id).dependencies, [evidence.id]);
  delete record.processId;
  const verifyEnvironment = async (resources, budget = 65536) => {
    const bytes = encode(executed);
    claim.evidence[0] = await reference(bytes, "observation", "expected-retention");
    return verifyImplementationObservationBindings(encode(profile), 16384, claim.id, 0, bytes, 65536,
      resources, 65536, budget, true, false, true);
  };
  assert.deepEqual((await verifyEnvironment(external)).observationEnvironmentResourceIds, []);
  record.environmentId = environment.id;
  environment.configurationResourceIds = [state.id];
  environment.software[0].artifactResourceId = state.id;
  const environmentResult = await verifyEnvironment(all, total);
  assert.deepEqual(environmentResult.observationEnvironmentResourceIds, [state.id]);
  assert.deepEqual(environmentResult.bindings.find(row => row.resourceId === state.id).dependencies, [evidence.id]);
  await assert.rejects(verifyEnvironment(external), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(verifyEnvironment(all, total - 1), errorCode("SDK.RESOURCE_LIMIT"));
  environment.randomStreams[0].initialStateResourceId = "absent";
  await assert.rejects(verifyEnvironment(all), errorCode("SDK.UNRESOLVED_RESOURCE"));
  delete environment.randomStreams[0].initialStateResourceId;
  delete target.subject.selector;
  delete target.reference.selector;
  executed.resources[1].decodedAudio.frameCount = 2;
  const evidenceOptions = { includeObservationEnvironmentResources: true, includeDependencies: true };
  const recomputeWithEnvironment = async (pcmComparison, resources) => {
    const bytes = encode(executed);
    claim.evidence[0] = await reference(bytes, "observation", "expected-retention");
    const args = [encode(profile), 16384, claim.id, 0, bytes, 65536, resources, 65536, total];
    return pcmComparison ? recomputeImplementationObservationPcm(...args, 2, evidenceOptions)
      : recomputeImplementationObservationEquality(...args, evidenceOptions);
  };
  target.criterion = { kind: "bytes-equal" };
  assert.deepEqual((await recomputeWithEnvironment(false, all)).observationEnvironmentResourceIds, [state.id]);
  await assert.rejects(recomputeWithEnvironment(false, external), errorCode("SDK.UNRESOLVED_RESOURCE"));
  target.criterion = { kind: "pcm-max-absolute-error", alignment: "none", tolerance: 0.5 };
  assert.equal((await recomputeWithEnvironment(true, all)).computedValue, pcm.expectedMaximum);
  await assert.rejects(recomputeWithEnvironment(true, external), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const fixedGraph = validateReproducibilityGraph(report, 65536);
  assert.deepEqual(fixedGraph.original.copyBytes(), new Uint8Array(report));
  assert.ok(fixedGraph.observationCount > 0);
  assert.equal(validateReproducibilityGraph(encode(executed), 65536).provenance.length, 2);
  stage.dependsOnProcessIds = ["comparison"];
  assert.throws(() => validateReproducibilityGraph(encode(executed), 65536), errorCode("SDK.INVALID_STRUCTURE"));
  delete stage.dependsOnProcessIds;
  record.claimId = "missing-claim";
  assert.throws(() => validateReproducibilityGraph(encode(executed), 65536),
    error => errorCode("SDK.UNRESOLVED_RESOURCE")(error) && error.pointer === "/observations/0/claimId");
  subject.dependencies = ["missing-resource"];
  stage.softwareId = "missing-software";
  comparison.dependsOnProcessIds = ["missing-process"];
  const failures = validateReproducibilityGraph(encode(executed), 65536, 8);
  assert.deepEqual(failures.findings.map(item => item.pointer), ["/resources/0/dependencies/0",
    "/processes/0/softwareId", "/processes/1/dependsOnProcessIds/0", "/observations/0/claimId"]);
  assert.deepEqual(failures.provenance, []);
  subject.dependencies.push(evidence.id, evidence.id);
  evidence.dependencies = [evidence.id];
  const withCycle = validateReproducibilityGraph(encode(executed), 65536, 8).findings;
  assert.equal(withCycle[1].pointer, "/resources/0/dependencies/2");
  assert.match(withCycle[2].message, /Cyclic Reproducibility resource dependencies/);
  assert.ok(withCycle[2].message.includes(JSON.stringify(evidence.id)));
  assert.ok(!withCycle[2].message.includes(JSON.stringify(subject.id)));
});

test("fixed 0.7 checkpoint matches the shared byte vector and rejects corrupt records", async () => {
  const fixture = JSON.parse(await readFile(new URL("../../fixtures/baseline-session-checkpoint.json", import.meta.url), "utf8"));
  const limits = { maxArchiveBytes: 16384, maxExpandedBytes: 16384, maxMembers: 10 };
  const cap = 16384, documentCap = 4096;
  const score = Buffer.from(fixture.scoreUtf8), snapshot = Buffer.from(fixture.snapshotUtf8), event = Buffer.from(fixture.eventUtf8);
  let row, writes = 0;
  const storage = {
    async read() { return row; },
    async replace(_, revision, bytes) {
      if (revision !== row?.revision) return { state: "conflict" };
      row = { revision: String(++writes), bytes };
      return { state: "saved", revision: row.revision };
    },
  };
  const args = [limits, documentCap, "host"];
  assert.equal((await initializeBaselineSessionHistory(storage, "session", cap, score, snapshot, ...args)).state, "saved");
  assert.deepEqual(await row.bytes.identify(), fixture.prepared);
  assert.equal((await commitBaselineSessionStateEvent(storage, "session", cap, event, ...args)).state, "saved");
  assert.deepEqual(await row.bytes.identify(), fixture.accepted);
  const accepted = Buffer.from(row.bytes.copyBytes());
  const eventFrame = accepted.subarray(fixture.prepared.byteLength);
  const truncated = accepted.subarray(0, -1);
  const impossibleLength = Buffer.from(accepted);
  impossibleLength.writeUInt32BE(0xffffffff, 8);
  const wrongVersion = Buffer.from(accepted);
  wrongVersion[7] = 2;
  const emptyRecord = Buffer.concat([accepted, Buffer.alloc(4)]);
  const duplicated = Buffer.concat([accepted, eventFrame]);
  for (const raw of [truncated, impossibleLength, wrongVersion, emptyRecord, duplicated]) {
    row = { revision: "corrupt", bytes: ByteSequence.capture(raw, cap) };
    await assert.rejects(readBaselineSessionHistory(storage, "session", cap, ...args), errorCode("SDK.INVALID_STRUCTURE"));
    await assert.rejects(commitBaselineSessionStateEvent(storage, "session", cap, event, ...args), errorCode("SDK.INVALID_STRUCTURE"));
  }
  const wrongScore = Buffer.from(accepted);
  const title = Buffer.from(JSON.parse(fixture.scoreUtf8).song.title);
  const titleOffset = wrongScore.indexOf(title, 12);
  assert.ok(titleOffset >= 12);
  title[title.length - 1] ^= 1;
  title.copy(wrongScore, titleOffset);
  row = { revision: "wrong-score", bytes: ByteSequence.capture(wrongScore, cap) };
  await assert.rejects(readBaselineSessionHistory(storage, "session", cap, ...args), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(commitBaselineSessionStateEvent(storage, "session", cap, event, ...args), errorCode("SDK.STALE_ARTIFACT"));
  assert.equal(writes, 2);
});

test("Special Tracks resolves scoped lyrics, vocal and chorus targets", async () => {
  const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
  const track = core.tracks[0];
  const clip = track.clips[0];
  clip.vocalPerformances = [{ id: "phrase-performance", voiceId: "voice", noteIds: [clip.notes[0].id] }];
  core.lyrics = { ...core.lyrics, documents: [{ id: "words" }, { id: "other" }],
    voices: [{ id: "voice", documentId: "words", trackId: track.id }] };
  for (const version of ["5.4.0", "6.0.0-draft.1", "6.0.0"]) {
    const input = Buffer.from(JSON.stringify({ ...core, version }));
    const report = sdk.validateCoreVocalReferences(input, 262144);
    assert.deepEqual(report.documentIds, ["words", "other"]);
    assert.deepEqual(report.voiceIds, ["voice"]);
    assert.deepEqual(Buffer.from(report.core.original.copyBytes()), input);
    const broken = JSON.parse(input.toString());
    broken.tracks[0].clips[0].vocalPerformances[0].voiceId = "absent";
    assert.throws(() => sdk.validateCoreVocalReferences(Buffer.from(JSON.stringify(broken)), 262144),
      errorCode("SDK.UNRESOLVED_RESOURCE"));
  }
  const danglingVoice = structuredClone({ ...core, version: "6.0.0" });
  danglingVoice.tracks[0].clips[0].vocalPerformances[0].voiceId = "absent";
  assert.throws(() => sdk.inspectNativeCoreCandidate(Buffer.from(JSON.stringify(danglingVoice)), 262144),
    errorCode("SDK.UNRESOLVED_RESOURCE"));
  core.specialTracks = { profileVersion: "1.0.0", id: "parts", tracks: [
    { id: "group", name: "", kind: "chorus", memberTrackIds: ["vocal"] },
    { id: "text", name: "", kind: "lyrics", documentId: "words", voiceIds: ["voice"] },
    { id: "vocal", name: "", kind: "vocal", voiceId: "voice" },
  ] };
  const recording = Buffer.from("524946462800000057415645666d7420100000000100010080bb00000077010002001000646174610400000000c00040", "hex");
  const recordingIdentity = await identifyBytes(recording, recording.byteLength);
  core.resources = [{ id: "recording", kind: "audio", uri: "recording.wav", sha256: recordingIdentity.sha256 }];
  const bytes = Buffer.from(JSON.stringify(core));
  assert.deepEqual(Buffer.from(validateCoreSpecialTrackReferences(bytes, 262144).core.original.copyBytes()), bytes);
  const limits = { maxArchiveBytes: 262144, maxExpandedBytes: 262144, maxMembers: 10 };
  const wrap = data => ByteSequence.capture(data, limits.maxExpandedBytes);
  const score = wrap(bytes);
  const danglingScore = wrap(Buffer.from(JSON.stringify(danglingVoice)));
  const danglingManifest = { packageFormat: "OSTFP", packageVersion: "2.0.0", projectId: "dangling-voice",
    title: "Dangling voice", score: { path: "score.ostf", format: "OSTF", version: "6.0.0",
      sha256: (await danglingScore.identify()).sha256 }, documents: [], assets: [], bindings: [] };
  const danglingArchive = writeStoredOstfp("score.ostf", wrap(Buffer.from("application/vnd.ostf-project+zip")),
    wrap(Buffer.from(JSON.stringify(danglingManifest))), danglingScore, [], limits);
  await assert.rejects(sdk.inspectNativeOstfpCandidate(danglingArchive.copyBytes(), limits), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const legacyDangling = wrap(Buffer.from(JSON.stringify({ ...danglingVoice, version: "5.4.0" })));
  const legacyManifest = { ...danglingManifest, packageVersion: "1.4.0",
    score: { ...danglingManifest.score, version: "5.4.0", sha256: (await legacyDangling.identify()).sha256 } };
  const legacyArchive = writeStoredOstfp("score.ostf", wrap(Buffer.from("application/vnd.ostf-project+zip")),
    wrap(Buffer.from(JSON.stringify(legacyManifest))), legacyDangling, [], limits);
  const legacyVocal = await validateOstfp(legacyArchive.copyBytes(), limits);
  assert.equal(legacyVocal.stage, "core-vocal-references");
  assert.equal(legacyVocal.error.code, "SDK.UNRESOLVED_RESOURCE");
  assert.deepEqual(legacyVocal.original.copyBytes(), legacyArchive.copyBytes());
  const corePreflight = await inspectCoreMigrationSource(legacyDangling.copyBytes(), limits.maxExpandedBytes);
  assert.ok(corePreflight.blockers.some(item => item.code === "vocal-references-unverified"));
  const packagePreflight = await inspectOstfpMigrationSource(legacyArchive.copyBytes(), limits);
  const vocalBlocker = planNativeOstfpMigration(packagePreflight).blockers.find(item => item.code === "vocal-references-unverified");
  assert.equal(vocalBlocker.path, "score.ostf");
  assert.equal(vocalBlocker.pointer, "/tracks/0/clips/0/vocalPerformances/0/voiceId");
  const review = await sdk.extractOstfpMigrationReviewCompanions(legacyArchive.copyBytes(), limits, legacyDangling.byteLength);
  assert.equal(review.entries.length, 1);
  assert.equal(review.entries[0].blocker.path, "score.ostf");
  assert.deepEqual(review.entries[0].bytes.copyBytes(), legacyDangling.copyBytes());
  await assert.rejects(sdk.extractOstfpMigrationReviewCompanions(legacyArchive.copyBytes(), limits,
    legacyDangling.byteLength - 1), errorCode("SDK.RESOURCE_LIMIT"));
  assert.equal(vocalBlocker.diagnostic.code, "SDK.UNRESOLVED_RESOURCE");
  await assert.rejects(migrateOstfpToNativeDraft(legacyArchive.copyBytes(), limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const corrected = JSON.parse(Buffer.from(review.entries[0].bytes.copyBytes()));
  corrected.tracks[0].clips[0].vocalPerformances[0].voiceId = "voice";
  const correctedScore = wrap(Buffer.from(JSON.stringify(corrected)));
  const correctedManifest = { ...legacyManifest, score: { ...legacyManifest.score,
    sha256: (await correctedScore.identify()).sha256 } };
  const correctedArchive = writeStoredOstfp("score.ostf", wrap(Buffer.from("application/vnd.ostf-project+zip")),
    wrap(Buffer.from(JSON.stringify(correctedManifest))), correctedScore, [], limits);
  const correctedPlan = planNativeOstfpMigration(await inspectOstfpMigrationSource(correctedArchive.copyBytes(), limits));
  assert.equal(correctedPlan.eligible, true);
  const correctedDraft = await migrateOstfpToNativeDraft(correctedArchive.copyBytes(), limits);
  const correctedCandidate = await sdk.migrateDraftOstfpToCandidate(correctedDraft.output.copyBytes(), limits);
  const migratedVocal = sdk.validateCoreVocalReferences(correctedCandidate.inspection.score.original.copyBytes(), limits.maxExpandedBytes);
  assert.deepEqual(migratedVocal.voiceIds, ["voice"]);
  const recoveredCorrection = await sdk.restoreCandidateMigrationSource(correctedCandidate.output.copyBytes(), limits, limits);
  assert.deepEqual(recoveredCorrection.output.copyBytes(), correctedArchive.copyBytes());
  assert.deepEqual(legacyVocal.original.copyBytes(), legacyArchive.copyBytes());
  const unrelated = wrap(Buffer.from("Independent attachment"));
  const pack = async scoreBytes => {
    const manifest = { packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "special-tracks",
      title: "Special Tracks", score: { path: "score.ostf", format: "OSTF", version: "5.4.0", sha256: (await scoreBytes.identify()).sha256 },
      documents: [], assets: [{ id: "attachment", path: "voice.txt", purpose: "other", mediaType: "text/plain",
        sha256: (await unrelated.identify()).sha256, sizeBytes: unrelated.byteLength }, { id: "audio", path: "recording.wav", purpose: "audioSource", mediaType: "audio/wav",
        sha256: recordingIdentity.sha256, sizeBytes: recordingIdentity.byteLength }],
      bindings: [{ documentPath: "score.ostf", resourceKind: "coreResource", resourceId: "recording", assetId: "audio" }] };
    return writeStoredOstfp("score.ostf", wrap(Buffer.from("application/vnd.ostf-project+zip")),
      wrap(Buffer.from(JSON.stringify(manifest))), scoreBytes, [["voice.txt", unrelated], ["recording.wav", wrap(recording)]], limits).copyBytes();
  };
  const packaged = await pack(score);
  const opened = await inspectOstfp(packaged, limits);
  const validation = await validateOstfp(packaged, limits);
  assert.equal(validation.stage, "interchange", JSON.stringify(validation.diagnostics));
  const extracted = validateCoreSpecialTrackReferences(opened.score.original.copyBytes(), limits.maxExpandedBytes);
  assert.deepEqual(extracted.core.original.copyBytes(), score.copyBytes());
  const migrated = await migrateOstfpToNativeDraft(packaged, limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(migrated.output.copyBytes(), limits);
  const edited = await sdk.replaceCandidateScoreTitle(candidate.output.copyBytes(), limits, "Updated vocal score");
  const reopened = await sdk.inspectNativeOstfpCandidate(edited.output.copyBytes(), limits);
  const vocal = sdk.validateCoreVocalReferences(reopened.score.original.copyBytes(), limits.maxExpandedBytes);
  assert.deepEqual(vocal.documentIds, ["words", "other"]);
  assert.deepEqual(vocal.voiceIds, ["voice"]);
  assert.deepEqual(reopened.readMember("voice.txt").copyBytes(), unrelated.copyBytes());
  assert.deepEqual(Buffer.from(reopened.resolveResource("score.ostf", "coreResource", "recording").copyBytes()), recording);
  const updatedCore = JSON.parse(Buffer.from(vocal.core.original.copyBytes()));
  assert.equal(updatedCore.song.title, "Updated vocal score");
  assert.deepEqual(updatedCore.lyrics, core.lyrics);
  if (process.env.OSTF_TEST_PYTHON) {
    const pythonSource = process.env.OSTF_TEST_INSTALLED_PYTHON ??
      fileURLToPath(new URL("../../python/src", import.meta.url));
    const exchanged = spawnSync(process.env.OSTF_TEST_PYTHON, ["-I", "-c", `
import json
import sys

sys.path.insert(0, sys.argv[1])
from ostf_sdk import (
    OstfpLimits, inspect_native_ostfp_candidate, replace_candidate_score_title,
    validate_core_vocal_references,
)

limits = OstfpLimits(max_archive_bytes=262144, max_expanded_bytes=262144, max_members=10)
source = sys.stdin.buffer.read()
project = inspect_native_ostfp_candidate(source, limits)
score = project.score.original.copy_bytes()
assert json.loads(score)["song"]["title"] == "Updated vocal score"
vocal = validate_core_vocal_references(score, limits.max_expanded_bytes)
assert vocal.document_ids == ("words", "other")
assert vocal.voice_ids == ("voice",)
resource = project.resolve_resource(project.score_path, "coreResource", "recording")
from io import BytesIO
import wave

with wave.open(BytesIO(resource.copy_bytes()), "rb") as audio:
    assert (audio.getframerate(), audio.getnchannels(), audio.getsampwidth(), audio.getnframes()) == (48000, 1, 2, 2)
    assert audio.readframes(2) == bytes.fromhex("00c00040")
edited = replace_candidate_score_title(source, limits, "Edited in Python")
sys.stdout.buffer.write(edited["output"].copy_bytes())
`, pythonSource], { input: edited.output.copyBytes(), timeout: 30000 });
    assert.equal(exchanged.status, 0, exchanged.error?.message ?? exchanged.stderr?.toString());
    const fromPython = await sdk.inspectNativeOstfpCandidate(exchanged.stdout, limits);
    const scoreFromPython = fromPython.score.original.copyBytes();
    assert.equal(JSON.parse(Buffer.from(scoreFromPython)).song.title, "Edited in Python");
    assert.deepEqual(sdk.validateCoreVocalReferences(scoreFromPython, limits.maxExpandedBytes).voiceIds, ["voice"]);
    const audio = fromPython.resolveResource(fromPython.scorePath, "coreResource", "recording");
    assert.deepEqual(Buffer.from(audio.copyBytes()), recording);
    const { inspectPcmWave } = await importSdk("generation_exchange.js");
    const wave = inspectPcmWave(audio);
    assert.deepEqual(wave, { channels: 1, sampleRate: 48000, alignment: 2, bits: 16, frameCount: 2, dataOffset: 44 });
    const frames = Buffer.from(audio.copyRange(wave.dataOffset, 4, 4));
    assert.deepEqual([frames.readInt16LE(0), frames.readInt16LE(2)], [-16384, 16384]);
    assert.deepEqual(fromPython.readMember("voice.txt").copyBytes(), unrelated.copyBytes());
  }
  const projected = await projectDraftOstfpToBaseline(migrated.output.copyBytes(), limits);
  const projectedCore = validateCoreSpecialTrackReferences(projected.inspection.score.original.copyBytes(), limits.maxExpandedBytes);
  assert.deepEqual(projectedCore.core.original.copyBytes(), score.copyBytes());
  const restored = await restoreDraftMigrationSource(migrated.output.copyBytes(), limits, limits);
  assert.deepEqual(restored.output.copyBytes(), packaged);
  core.specialTracks.tracks[1].documentId = "other";
  const verify = () => validateCoreSpecialTrackReferences(Buffer.from(JSON.stringify(core)), 262144);
  assert.throws(verify, errorCode("SDK.UNRESOLVED_RESOURCE"));
  core.specialTracks.tracks[1].documentId = "words";
  core.specialTracks.tracks[0].memberTrackIds = ["text"];
  assert.throws(verify, errorCode("SDK.UNRESOLVED_RESOURCE"));
  core.specialTracks.tracks[0].memberTrackIds = ["vocal"];
  core.specialTracks.id = clip.notes[0].id;
  assert.throws(verify, errorCode("SDK.INVALID_STRUCTURE"));
  core.specialTracks.id = "parts";
  core.song.alternateTitles = [{ id: "parts", title: "A title" }];
  const collisionArchive = await pack(wrap(Buffer.from(JSON.stringify(core))));
  const staged = await validateOstfp(collisionArchive, limits);
  assert.equal(staged.stage, "special-tracks");
  assert.equal(staged.error.code, "SDK.INVALID_STRUCTURE");
  assert.deepEqual(staged.original.copyBytes(), collisionArchive);
  const preflight = await inspectOstfpMigrationSource(collisionArchive, limits);
  const plan = planNativeOstfpMigration(preflight);
  assert.equal(plan.eligible, false);
  assert.deepEqual(plan.blockers, [{ code: "special-track-references-unverified", path: "score.ostf",
    pointer: "/specialTracks", diagnostic: staged.error }]);
  const standalonePreflight = await inspectCoreMigrationSource(Buffer.from(JSON.stringify(core)), limits.maxExpandedBytes);
  assert.deepEqual(standalonePreflight.specialTrackDiagnostic, staged.error);
  const cliDir = await mkdtemp(join(tmpdir(), "ostf-special-track-plan-"));
  const cliSource = join(cliDir, "collision.ostfp"), cliOutput = join(cliDir, "draft.ostfp");
  const cliCommand = installedSdk ? [join(installedSdk, "bin", "ostf-convert.mjs")]
    : process.features.typescript === "transform"
    ? ["--experimental-transform-types", fileURLToPath(new URL("../../../tools/check_typescript_sdk_source.mjs", import.meta.url)), "--converter"]
    : [fileURLToPath(new URL("../bin/ostf-convert.mjs", import.meta.url))];
  try {
    await writeFile(cliSource, collisionArchive);
    for (const args of [["plan-migration", cliSource], ["migrate-draft", cliSource, cliOutput]]) {
      const run = spawnSync(process.execPath, [...cliCommand, ...args], { encoding: "utf8" });
      assert.equal(run.status, 1, run.stderr);
      const report = JSON.parse(run.stdout);
      assert.deepEqual(report.blockers, plan.blockers);
      assert.deepEqual(report.sourceIdentity, preflight.archiveIdentity);
    }
    assert.deepEqual(new Uint8Array(await readFile(cliSource)), collisionArchive);
    await assert.rejects(readFile(cliOutput), { code: "ENOENT" });
  } finally {
    await unlink(cliSource);
    await unlink(cliOutput).catch(error => { if (error.code !== "ENOENT") throw error; });
    await rmdir(cliDir);
  }
  await assert.rejects(migrateOstfpToNativeDraft(collisionArchive, limits), errorCode("SDK.INVALID_STRUCTURE"));
  const draftScore = wrap(Buffer.from(JSON.stringify({ ...core, version: "6.0.0-draft.1" })));
  const draftProject = migrated.inspection;
  const draftManifest = JSON.parse(Buffer.from(draftProject.readMember("manifest.json").copyBytes()));
  draftManifest.score.sha256 = (await draftScore.identify()).sha256;
  const reserved = new Set(["mimetype", "manifest.json", draftProject.scorePath]);
  const draftCollision = writeStoredOstfp(draftProject.scorePath, draftProject.readMember("mimetype"),
    wrap(Buffer.from(JSON.stringify(draftManifest))), draftScore,
    draftProject.memberPaths.filter(path => !reserved.has(path)).map(path => [path, draftProject.readMember(path)]), limits);
  await assert.rejects(projectDraftOstfpToBaseline(draftCollision.copyBytes(), limits), errorCode("SDK.INVALID_STRUCTURE"));
  delete core.song.alternateTitles;
  core.phraseLibrary = { templates: [{ id: "template", notes: [{ id: "parts" }] }], instances: [] };
  core.presentation = { roleDefinitions: [], appearance: { objectColors: [{ target: { type: "track", id: "parts" } }] } };
  core.document = { id: "parts" };
  assert.doesNotThrow(verify);
  core.phraseLibrary.templates[0].id = "parts";
  assert.throws(verify, /\/phraseLibrary\/templates\/0\/id/);
  core.phraseLibrary.templates[0].id = "template";
  core.presentation.roleDefinitions = [{ id: "parts" }];
  assert.throws(verify, /\/presentation\/roleDefinitions\/0\/id/);
  core.presentation.roleDefinitions = [];
  core.clipChoices = { groups: [{ id: "choices", candidates: [{ id: "parts" }] }] };
  assert.throws(verify, /\/clipChoices\/groups\/0\/candidates\/0\/id/);
  delete core.clipChoices;
  clip.vocalPerformances[0].noteIds = ["absent-note"];
  assert.throws(verify, errorCode("SDK.UNRESOLVED_RESOURCE"));
});

test("staged OSTFP validation rejects stale Expression and DSP dependencies", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/10-generative-portable-project.ostfp", import.meta.url));
  const clean = await validateOstfp(source, limits);
  assert.equal(clean.stage, "generation-context");
  assert.deepEqual(clean.diagnostics, []);
  assert.equal(clean.error, null);
  const project = clean.project;
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const expression = manifest.documents.find(row => row.role === "expression");
  const generation = manifest.documents.find(row => row.role === "generation");
  const wrap = bytes => ByteSequence.capture(bytes, limits.maxExpandedBytes);
  const edited = wrap(Buffer.concat([project.readMember(expression.path).copyBytes(), Buffer.from("\n")]));
  expression.sha256 = (await edited.identify()).sha256;
  const members = [...manifest.documents, ...manifest.assets].map(({ path }) =>
    [path, path === expression.path ? edited : project.readMember(path)]);
  const derivative = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    wrap(Buffer.from(JSON.stringify(manifest))), project.score.original, members, limits).copyBytes();
  const report = await validateOstfp(derivative, limits);
  assert.equal(report.stage, "generation-context");
  assert.deepEqual(report.diagnostics, [{ memberPath: generation.path, pointer: "/contexts/0/projectResourceId",
    keyword: "SDK.STALE_ARTIFACT" }]);
  assert.deepEqual(report.original.copyBytes(), derivative);

  const dsp = manifest.documents.find(row => row.role === "dsp");
  const asset = manifest.assets.find(row => row.id === "package-two-tap-coefficients");
  const coefficients = Buffer.from(project.readMember(asset.path).copyBytes());
  coefficients.writeDoubleLE(coefficients.readDoubleLE(0) + 0.25, 0);
  const editedAsset = wrap(coefficients);
  asset.sha256 = (await editedAsset.identify()).sha256;
  const dspDocument = JSON.parse(Buffer.from(project.readMember(dsp.path).copyBytes()));
  dspDocument.resources.find(row => row.id === "two-tap-coefficients").sha256 = asset.sha256;
  const editedDsp = wrap(Buffer.from(JSON.stringify(dspDocument)));
  dsp.sha256 = (await editedDsp.identify()).sha256;
  expression.sha256 = (await project.readMember(expression.path).identify()).sha256;
  const replacements = new Map([[asset.path, editedAsset], [dsp.path, editedDsp]]);
  const dspMembers = [...manifest.documents, ...manifest.assets].map(({ path }) =>
    [path, replacements.get(path) ?? project.readMember(path)]);
  const dspDerivative = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    wrap(Buffer.from(JSON.stringify(manifest))), project.score.original, dspMembers, limits).copyBytes();
  const dspReport = await validateOstfp(dspDerivative, limits);
  assert.equal(dspReport.stage, "generation-context");
  assert.deepEqual(dspReport.diagnostics, report.diagnostics);
  assert.deepEqual(dspReport.original.copyBytes(), dspDerivative);
  assert.deepEqual(dspReport.project.resolveResource(dsp.path, "dspResource", "two-tap-coefficients").copyBytes(),
    editedAsset.copyBytes());
  const snapshot = await inspectOstfp(project.readMember("contexts/base.ostfp").copyBytes(), limits);
  assert.notDeepEqual(snapshot.resolveResource(dsp.path, "dspResource", "two-tap-coefficients").copyBytes(),
    editedAsset.copyBytes());

  const withExternal = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  withExternal.externalAssets = [{ id: "remote-history", uri: "https://example.invalid/history.json",
    purpose: "other", onMissing: "warn", authorizationRequired: true }];
  const repackParent = () => writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    wrap(Buffer.from(JSON.stringify(withExternal))), project.score.original,
    [...withExternal.documents, ...withExternal.assets].map(({ path }) => [path, project.readMember(path)]),
    limits).copyBytes();
  const parent = await validateOstfp(repackParent(), limits);
  assert.equal(parent.stage, "generation-context");
  assert.equal(parent.error, null);
  assert.deepEqual(parent.diagnostics, []);
  assert.deepEqual(parent.project.unresolvedExternalAssetIds, ["remote-history"]);
  const inventory = await sdk.inspectOstfpHostInventory(parent.project);
  assert.deepEqual(inventory.externalAssets, withExternal.externalAssets);
  assert.deepEqual(inventory.unresolvedExternalAssetIds, ["remote-history"]);
  withExternal.bindings = withExternal.bindings.filter(row => row.resourceId !== "two-tap-coefficients");
  const missing = await validateBaselineActiveGenerationContext(repackParent(), limits, limits);
  assert.equal(missing.diagnostics[0]?.code, "SDK.UNRESOLVED_RESOURCE");

  const nestedManifest = JSON.parse(Buffer.from(snapshot.readMember("manifest.json").copyBytes()));
  nestedManifest.externalAssets = withExternal.externalAssets;
  const nestedBytes = writeStoredOstfp(snapshot.scorePath, snapshot.readMember("mimetype"),
    wrap(Buffer.from(JSON.stringify(nestedManifest))), snapshot.score.original,
    [...nestedManifest.documents, ...nestedManifest.assets].map(({ path }) => [path, snapshot.readMember(path)]), limits);
  const parentManifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const snapshotAsset = parentManifest.assets.find(row => row.path === "contexts/base.ostfp");
  const genDescriptor = parentManifest.documents.find(row => row.role === "generation");
  const genDocument = JSON.parse(Buffer.from(project.readMember(genDescriptor.path).copyBytes()));
  const active = genDocument.contexts.find(row => row.id === genDocument.activeContextId);
  const resource = genDocument.resources.find(row => row.id === active.projectResourceId);
  const nestedIdentity = await nestedBytes.identify();
  Object.assign(snapshotAsset, { sha256: nestedIdentity.sha256, sizeBytes: nestedIdentity.byteLength });
  Object.assign(resource, nestedIdentity);
  const genMember = wrap(Buffer.from(JSON.stringify(genDocument)));
  genDescriptor.sha256 = (await genMember.identify()).sha256;
  const nestedReplacements = new Map([[snapshotAsset.path, nestedBytes], [genDescriptor.path, genMember]]);
  const nestedDerivative = writeStoredOstfp(project.scorePath, project.readMember("mimetype"),
    wrap(Buffer.from(JSON.stringify(parentManifest))), project.score.original,
    [...parentManifest.documents, ...parentManifest.assets].map(({ path }) =>
      [path, nestedReplacements.get(path) ?? project.readMember(path)]), limits).copyBytes();
  const unresolved = await validateOstfp(nestedDerivative, limits);
  assert.equal(unresolved.stage, "generation-context");
  assert.deepEqual(unresolved.diagnostics, [{ memberPath: genDescriptor.path, pointer: "/contexts/0/projectResourceId",
    keyword: "SDK.UNRESOLVED_RESOURCE" }]);
  assert.deepEqual(unresolved.original.copyBytes(), nestedDerivative);
});

test("Manifest resolves shared bytes within distinct document scopes", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const fixed = await readFile(new URL("../../../reference/ostf-5.4.0/examples/04-portable-dsp.ostfp", import.meta.url));
  const baseline = await inspectOstfp(fixed, limits);
  const json = bytes => JSON.parse(new TextDecoder().decode(bytes.copyBytes()));
  const wrap = value => ByteSequence.capture(new TextEncoder().encode(JSON.stringify(value)), limits.maxExpandedBytes);
  const manifest = json(baseline.readMember("manifest.json"));
  const dspBinding = manifest.bindings.find(binding => binding.resourceKind === "dspResource");
  const asset = manifest.assets.find(item => item.id === dspBinding.assetId);
  const coreBinding = { ...dspBinding, resourceKind: "coreResource", documentPath: baseline.scorePath };
  const core = json(baseline.score.original);
  core.resources.push({ id: coreBinding.resourceId, kind: "other", uri: "alternate/location.bin",
    sha256: asset.sha256 });
  const score = wrap(core);
  manifest.score.sha256 = (await score.identify()).sha256;
  const updated = new Map();
  for (const role of ["productionSession", "dsp"]) {
    const descriptor = manifest.documents.find(item => item.role === role);
    const document = json(baseline.readMember(descriptor.path));
    document.score.sha256 = manifest.score.sha256;
    if (role === "productionSession") {
      document.assets[0]["unknown/key"] = true;
      document.assets.push({ id: "retained-state", purpose: "other", uri: "state.bin",
        sha256: "a".repeat(64), audioChannels: 1 });
    }
    if (document.productionSha256 !== undefined) {
      document.productionSha256 = manifest.documents.find(item => item.role === "productionSession").sha256;
    }
    const bytes = wrap(document);
    descriptor.sha256 = (await bytes.identify()).sha256;
    updated.set(descriptor.path, bytes);
  }
  const members = [...manifest.documents, ...manifest.assets].map(({ path }) => [path, updated.get(path) ?? baseline.readMember(path)]);
  const inspect = binding => inspectOstfp(writeStoredOstfp(baseline.scorePath, baseline.readMember("mimetype"),
    wrap({ ...manifest, bindings: [...manifest.bindings, ...binding] }), score, members, limits).copyBytes(), limits);
  const project = await inspect([coreBinding]);
  const report = await validateOstfpResourceStructure(project.original.copyBytes(), limits);
  assert.deepEqual(report.diagnostics, [
    { memberPath: "production.json", pointer: "/assets/0/unknown~1key", keyword: "additionalProperties" },
    { memberPath: "production.json", pointer: "/assets/1/audioChannels", keyword: "not" },
  ]);
  for (const { documentPath, resourceKind, resourceId } of [coreBinding, dspBinding]) {
    assert.deepEqual(project.resolveResource(documentPath, resourceKind, resourceId).copyBytes(),
      baseline.readMember(asset.path).copyBytes());
  }
  await assert.rejects(inspect([coreBinding, coreBinding]), error => error.diagnostic?.code === "SDK.INVALID_MANIFEST"
    && error.pointer === `/bindings/${manifest.bindings.length + 1}`
    && error.message === "Binding resource is declared more than once for this document and kind.");
  await assert.rejects(inspect([{ ...coreBinding, assetId: "package-source-audio" }]), /disagrees with the packaged asset/);
});

test("edition duplicate binding preserves project bytes and reports the target", async () => {
  const limits = { maxArchiveBytes: 120000, maxExpandedBytes: 120000, maxMembers: 16 };
  const original = await readFile(new URL("../../../examples/sdk/portable-gain-audio-region.ostfp", import.meta.url));
  const project = await sdk.inspectEditionOstfp(original, limits);
  const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
  const binding = manifest.bindings.find(row => row.resourceId === "recording");
  const other = manifest.assets.find(row => row.id !== binding.assetId);
  const members = [...manifest.documents, ...manifest.assets].map(({ path }) => [path, project.readMember(path)]);
  const pointer = `/bindings/${manifest.bindings.length}`;
  const cause = "Binding resource is declared more than once for this document and kind.";
  for (const assetId of [binding.assetId, other.id]) {
    const data = ByteSequence.capture(Buffer.from(JSON.stringify({
      ...manifest, bindings: [...manifest.bindings, { ...binding, assetId }],
    })), limits.maxExpandedBytes);
    const archive = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), data, project.score.original, members, limits);
    const input = archive.copyBytes();
    const checked = await sdk.validateEditionOstfp(input, limits);
    assert.equal(checked.project, null);
    assert.equal(checked.error.code, "SDK.INVALID_MANIFEST");
    assert.equal(checked.error.message, cause);
    assert.equal(checked.errorMemberPath, "manifest.json");
    assert.equal(checked.errorPointer, pointer);
    assert.equal(checked.errorTargetId, "recording");
    const opening = await sdk.preflightEditionOstfp(input, limits);
    assert.deepEqual(opening.findings, [{ code: "SDK.INVALID_MANIFEST", memberPath: "manifest.json",
      pointer, targetId: "recording", cause }]);
    assert.equal(opening.operations.read.status, "blocked");
    assert.equal(opening.operations.preserve.status, "ready");
    assert.deepEqual(opening.originalIdentity, await archive.identify());
    assert.deepEqual(input, archive.copyBytes());
  }
  assert.equal((await sdk.validateEditionOstfp(original, limits)).errorTargetId, undefined);
});

test("draft Audio Model checks bound source identity and frame limits", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  const fixed = await readFile(new URL("../../../reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp", import.meta.url));
  const original = await inspectOstfp(fixed, limits);
  const object = bytes => JSON.parse(new TextDecoder().decode(bytes.copyBytes()));
  const wrap = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
  const asset = object(original.readMember("production.json")).assets.find(item => item.id === "retained-audio");
  const wave = original.resolveResource("production.json", "productionAsset", asset.id);
  const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
  const score = wrap(JSON.stringify({ ...core, version: "6.0.0-draft.1", document: { id: "audio-song", revisionId: "revision.1" },
    performancePlans: [{ id: "linear", mode: "orderedFinite", defaultRealization: "fixed",
      visits: [{ id: "first", ordinal: 0, sourceRange: { start: 0, duration: 960 }, parts: [] }] }] }));
  const scoreDigest = (await score.identify()).sha256;
  const range = { sourceId: "recording", startFrame: asset.frameCount - 1, frameCount: 1, channels: [0] };
  const model = { id: "audio-model", profileVersion: "1.0.0", sources: [{ id: "recording", assetId: asset.id,
    assetSha256: asset.sha256, role: "original", decoding: "pcm-container" }],
    objects: [{ id: "object-1", kind: "mixture", sourceRange: range, provenance: "authored", isolation: "not-separated" }],
    representations: [{ id: "waveform", kind: "waveform", objectId: "object-1", waveform: range }] };
  const outputBytes = wave.copyBytes();
  outputBytes[outputBytes.length - 1] ^= 1;
  const outputWave = ByteSequence.capture(outputBytes, limits.maxExpandedBytes);
  const outputAsset = { ...asset, id: "render-audio", sha256: (await outputWave.identify()).sha256 };
  const proxyAsset = { ...asset, id: "proxy-audio" };
  const configBytes = wrap('{"analysisMode":"fixture"}');
  const configAsset = { id: "engine-settings", purpose: "other", uri: "settings.json", mediaType: "application/json",
    byteLength: configBytes.byteLength, sha256: (await configBytes.identify()).sha256 };
  const make = async (audioModel, bind = true, audioRegions = [], extraMaterials = [], legacy = false,
    productionExtras = {}, scoreBytes = score, candidate = false) => {
    const scoreVersion = candidate ? "6.0.0" : legacy ? "5.4.0" : "6.0.0-draft.1";
    const profileVersion = candidate ? "0.8.0" : legacy ? "0.7.0" : "0.8.0-draft.1";
    const projectScore = legacy || candidate ? wrap(JSON.stringify({ ...core, version: scoreVersion })) : scoreBytes;
    const projectScoreDigest = (await projectScore.identify()).sha256;
    const materials = [{ asset, bytes: wave, path: "retained.wav" }];
    if (audioRegions.length) materials.push({ asset: outputAsset, bytes: outputWave, path: "render.wav" },
      { asset: configAsset, bytes: configBytes, path: "settings.json" }, { asset: proxyAsset, bytes: wave, path: "proxy.wav" });
    materials.push(...extraMaterials);
    const scopedAudioModel = (legacy || candidate) && audioModel.renders ? { ...audioModel,
      renders: audioModel.renders.map(render => ({ ...render, scoreSha256: projectScoreDigest })) } : audioModel;
    const production = wrap(JSON.stringify({ profile: "OSTF-Production-Session", profileVersion,
      score: { formatVersion: scoreVersion, sha256: projectScoreDigest }, assets: materials.map(item => item.asset),
      audioModel: scopedAudioModel, audioRegions, ...productionExtras,
      channels: [
        { id: "master", kind: "master", audioChannels: 2, gainDb: 0, pan: 0, mute: false, solo: false, soloSafe: false, deviceIds: [] },
        { id: "track", kind: "audioTrack", outputChannelId: "master", audioChannels: asset.audioChannels, gainDb: 0, pan: 0,
          mute: false, solo: false, soloSafe: false, deviceIds: [] },
        { id: "second-track", kind: "audioTrack", outputChannelId: "master", audioChannels: asset.audioChannels, gainDb: 0, pan: 0,
          mute: false, solo: false, soloSafe: false, deviceIds: [] },
      ] }));
    const manifest = { packageFormat: "OSTFP", packageVersion: candidate ? "2.0.0" : legacy ? "1.4.0" : "2.0.0-draft.1", projectId: "audio-scope", title: "Audio scope",
      score: { path: "score.json", format: "OSTF", version: scoreVersion, sha256: projectScoreDigest },
      documents: [{ id: "mix", path: "production.json", role: "productionSession", family: "OSTF-Production-Session",
        version: profileVersion, sha256: (await production.identify()).sha256 }],
      assets: materials.map(({ asset, bytes, path }) => ({ id: asset.id, path, purpose: asset.purpose,
        mediaType: asset.mediaType, sizeBytes: bytes.byteLength, sha256: asset.sha256 })),
      bindings: bind ? materials.map(({ asset }) => ({ documentPath: "production.json", resourceKind: "productionAsset",
        resourceId: asset.id, assetId: asset.id })) : [] };
    return writeStoredOstfp("score.json", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(manifest)), projectScore,
      [["production.json", production], ...materials.map(({ path, bytes }) => [path, bytes])], limits).copyBytes();
  };
  const opened = await inspectNativeOstfpDraft(await make(model), limits);
  assert.deepEqual(opened.resolveResource("production.json", "productionAsset", asset.id).copyBytes(), wave.copyBytes());
  const audioDiagnostic = async (archive, code, pointer) => {
    const validation = await validateDraftAudioModel(archive, limits);
    assert.deepEqual(validation.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
      [[code, "production.json", pointer]]);
  };
  assert.deepEqual((await validateDraftAudioModel(await make(model), limits)).diagnostics, []);
  await assert.rejects(inspectNativeOstfpDraft(await make(model, false), limits), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await audioDiagnostic(await make(model, false), "SDK.UNRESOLVED_RESOURCE", "/audioModel/sources/0/assetId");
  const wrongHash = structuredClone(model);
  wrongHash.sources[0].assetSha256 = "0".repeat(64);
  await assert.rejects(inspectNativeOstfpDraft(await make(wrongHash), limits), errorCode("SDK.STALE_ARTIFACT"));
  await audioDiagnostic(await make(wrongHash), "SDK.STALE_ARTIFACT", "/audioModel/sources/0/assetSha256");
  const overrun = structuredClone(model);
  overrun.representations[0].waveform = { ...range, frameCount: 2 };
  await assert.rejects(inspectNativeOstfpDraft(await make(overrun), limits), errorCode("SDK.INVALID_MANIFEST"));
  await audioDiagnostic(await make(overrun), "SDK.INVALID_MANIFEST", "/audioModel/representations/0/waveform/frameCount");
  const analyzed = structuredClone(model);
  const engine = { id: "test/analysis", version: "1" };
  analyzed.analyses = [{ id: "analysis", engine, tasks: ["pitch"], inputs: [range], status: "complete" }];
  analyzed.hypotheses = [{ id: "hypothesis", analysisId: "analysis", groupId: "pitch", selected: true, selectionAuthority: "engine" }];
  Object.assign(analyzed.objects[0], { provenance: "estimated", analysisId: "analysis", hypothesisId: "hypothesis" });
  analyzed.editPlans = [{ id: "plan", inputSourceIds: ["recording"], analysisIds: ["analysis"],
    hypothesisIds: ["hypothesis"], operations: [], state: "ready" }];
  await inspectNativeOstfpDraft(await make(analyzed), limits);
  const conflicting = structuredClone(analyzed);
  conflicting.hypotheses.push({ ...conflicting.hypotheses[0], id: "alternative" });
  await assert.rejects(inspectNativeOstfpDraft(await make(conflicting), limits), errorCode("SDK.INVALID_MANIFEST"));
  analyzed.renders = [{ id: "render", editPlanId: "plan", scoreSha256: "0".repeat(64), engine,
    mode: "replacement", stage: "pre-channel-processing", determinism: "stored-output-only" }];
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed), limits), errorCode("SDK.STALE_ARTIFACT"));
  await audioDiagnostic(await make(analyzed), "SDK.STALE_ARTIFACT", "/audioModel/renders/0/scoreSha256");
  analyzed.sources.push({ id: "rendered", assetId: outputAsset.id, assetSha256: outputAsset.sha256,
    role: "rendered", decoding: "pcm-container", derivedFromSourceIds: ["recording"] });
  const region = { channelId: "track", startTick: 0, durationTicks: 1, sourceStartFrame: range.startFrame,
    sourceFrameCount: 1, playbackMode: "fit", gainDb: 0, mute: false };
  const audioRegions = [{ ...region, id: "input", sourceAssetId: asset.id, mute: true },
    { ...region, id: "output", sourceAssetId: outputAsset.id }];
  Object.assign(analyzed.renders[0], { scoreSha256: scoreDigest, inputs: [{ sourceId: "recording", assetSha256: asset.sha256 }],
    output: { sourceId: "rendered", startFrame: range.startFrame, frameCount: 1 },
    coveredAudioRegionIds: ["input"], outputAudioRegionIds: ["output"] });
  const rendered = await inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits);
  assert.deepEqual(rendered.resolveResource("production.json", "productionAsset", outputAsset.id).copyBytes(), outputBytes);
  analyzed.renders[0].inputs = [];
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Incomplete Audio Model render source closure/);
  analyzed.renders[0].inputs = [{ sourceId: "recording", assetSha256: asset.sha256 }];
  analyzed.analyses[0].engine = { ...engine, configurationAssetId: configAsset.id, configurationSha256: configAsset.sha256 };
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Incomplete Audio Model render configuration closure/);
  analyzed.renders[0].dataInputs = [{ assetId: configAsset.id, assetSha256: configAsset.sha256 }];
  await inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits);
  analyzed.analyses[0].engine.configurationSha256 = "0".repeat(64);
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), errorCode("SDK.STALE_ARTIFACT"));
  analyzed.analyses[0].engine.configurationSha256 = configAsset.sha256;
  analyzed.sources.push({ id: "proxy", assetId: proxyAsset.id, assetSha256: proxyAsset.sha256,
    role: "analysis-proxy", decoding: "pcm-container", derivedFromSourceIds: ["recording"] });
  const proxy = { proxySourceId: "proxy", originalSourceId: "recording",
    originalOffsetFrames: { numerator: 1, denominator: 2 }, originalFramesPerProxyFrame: { numerator: 1, denominator: 1 },
    channelMatrix: Array.from({ length: asset.audioChannels }, (_, row) =>
      Array.from({ length: asset.audioChannels }, (_, column) => Number(row === column))) };
  analyzed.analyses[0].proxyMaps = [proxy];
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Incomplete Audio Model render source closure/);
  analyzed.renders[0].inputs.push({ sourceId: "proxy", assetSha256: proxyAsset.sha256 });
  await inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits);
  proxy.originalOffsetFrames = { numerator: 2, denominator: 4 };
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Unreduced Audio Model proxy rational/);
  proxy.originalOffsetFrames = { numerator: 1, denominator: 1 };
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Audio Model proxy map exceeds original source/);
  proxy.originalOffsetFrames = { numerator: 0, denominator: 1 };
  proxy.channelMatrix = [];
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Invalid Audio Model proxy channel matrix/);
  const independent = structuredClone(analyzed);
  independent.decompositions = [{ id: "independent-decomposition", analysisId: "analysis", hypothesisId: "hypothesis",
    input: range, components: [{ objectId: "object-1", representationId: "waveform", role: "signal", gainLinear: 1, delayFrames: 0 }],
    mixing: "linear-sum", reconstruction: "sample-consistent",
    evidence: { domain: "normalized-decoded-pcm", comparedFrames: 2, maxAbsoluteError: 0, method: "Fixture declaration" } }];
  independent.editPlans[0].operations = [{ id: "bad-gain", kind: "gain", gainDb: "loud",
    targetObjectId: "object-1", coordinateSpace: "original-source-frames" }];
  independent.renders[0].scoreSha256 = "0".repeat(64);
  const independentAudit = await validateDraftAudioModel(await make(independent, true, audioRegions), limits);
  assert.deepEqual(independentAudit.diagnostics.map(({ documentPath, pointer }) => [documentPath, pointer]), [
    ["production.json", "/audioModel/analyses/0/proxyMaps/0/channelMatrix"],
    ["production.json", "/audioModel/decompositions/0/evidence/comparedFrames"],
    ["production.json", "/audioModel/editPlans/0/operations/0/gainDb"],
  ]);

  delete analyzed.analyses[0].proxyMaps;
  analyzed.objects.push({ id: "replacement", kind: "mixture", sourceRange: { ...range, sourceId: "proxy" },
    provenance: "authored", isolation: "not-separated" });
  analyzed.representations.push({ id: "replacement-wave", kind: "waveform", objectId: "replacement",
    waveform: { ...range, sourceId: "proxy" } });
  const operation = { targetObjectId: "object-1", coordinateSpace: "original-source-frames" };
  const warp = { ...operation, id: "warp", kind: "time-warp", pitchPolicy: "preserve",
    anchors: [{ sourceFrame: range.startFrame, outputOffsetFrame: 0 },
      { sourceFrame: range.startFrame + range.frameCount, outputOffsetFrame: 2 }] };
  const plan = analyzed.editPlans[0];
  plan.operations = [{ ...operation, id: "gain", kind: "gain", gainDb: -3 }, warp,
    { ...operation, id: "replace", kind: "replace", replacementRepresentationId: "replacement-wave" }];
  await inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits);
  const replacementInput = analyzed.renders[0].inputs.pop();
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Incomplete Audio Model render source closure/);
  analyzed.renders[0].inputs.push(replacementInput);
  plan.hypothesisIds = [];
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /does not pin the operation object hypothesis/);
  plan.hypothesisIds = ["hypothesis"];
  plan.operations.push({ ...operation, id: "reverse", kind: "reverse" });
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Repeated Audio Model time operation/);
  plan.operations.pop();
  warp.anchors[1].outputOffsetFrame = 0;
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Non-increasing Audio Model warp anchors/);
  await audioDiagnostic(await make(analyzed, true, audioRegions), "SDK.INVALID_MANIFEST",
    "/audioModel/editPlans/0/operations/1/anchors/1/outputOffsetFrame");

  const curve = { sourceId: "recording", unit: "hertz", interpolation: "linear", outside: "undefined",
    points: [{ frame: range.startFrame, value: 440 }, { frame: asset.frameCount, value: null }] };
  const stft = { sourceId: "recording", startFrame: range.startFrame, frameCount: 1,
    fftSize: 2, hopFrames: 1, window: "rectangular", windowPeriodic: false, normalization: "inverse",
    centering: "center", padding: "zero", sidedness: "one-sided", dtype: "float32le",
    axisOrder: ["channel", "time", "frequency"], dimensions: [asset.audioChannels, 1, 2] };
  const maskData = Buffer.alloc(asset.audioChannels * 8);
  maskData.writeFloatLE(1, 0);
  const maskBytes = wrap(maskData);
  const maskAsset = { id: "mask", purpose: "other", uri: "mask.f32", mediaType: "application/octet-stream",
    byteLength: maskBytes.byteLength, sha256: (await maskBytes.identify()).sha256 };
  const maskPackage = (candidate = false, extraMaterials = []) => make(analyzed, true, audioRegions,
    [{ asset: maskAsset, bytes: maskBytes, path: maskAsset.uri }, ...extraMaterials], false, {}, score, candidate);
  analyzed.representations.push({ id: "curve", objectId: "object-1", kind: "curve", curve },
    { id: "mask", objectId: "object-1", kind: "stft-mask", assetId: maskAsset.id, stft });
  plan.operations = [{ ...operation, id: "pitch", kind: "pitch-curve", curveRepresentationId: "curve" },
    { ...operation, id: "mask", kind: "spectral-mask", maskRepresentationId: "mask" }];
  analyzed.renders[0].inputs = [{ sourceId: "recording", assetSha256: asset.sha256 }];
  await assert.rejects(inspectNativeOstfpDraft(await maskPackage(), limits), /representation data/);
  analyzed.renders[0].dataInputs.push({ assetId: maskAsset.id, assetSha256: maskAsset.sha256 });
  await inspectNativeOstfpDraft(await maskPackage(), limits);
  const validCandidateMask = await maskPackage(true);
  stft.window = "asset";
  const candidateMissingWindowId = await maskPackage(true);
  stft.windowAssetId = "invalid window";
  const candidateInvalidWindowId = await maskPackage(true);
  stft.windowAssetId = "window";
  const candidateMissingWindow = await maskPackage(true);
  const buildWindowPackage = async (data, { pinRenderInput = true, renderInputDigest } = {}) => {
    const bytes = wrap(data);
    const windowAsset = { ...maskAsset, id: "window", uri: "window.f64", byteLength: bytes.byteLength,
      sha256: (await bytes.identify()).sha256 };
    if (pinRenderInput) {
      analyzed.renders[0].dataInputs.push({ assetId: windowAsset.id, assetSha256: renderInputDigest ?? windowAsset.sha256 });
    }
    try {
      return await maskPackage(true, [{ asset: windowAsset, bytes, path: windowAsset.uri }]);
    } finally {
      if (pinRenderInput) analyzed.renders[0].dataInputs.pop();
    }
  };
  const windowData = Buffer.alloc(16);
  windowData.writeDoubleLE(1, 8);
  const candidateWindow = await buildWindowPackage(windowData);
  const candidateShortWindow = await buildWindowPackage(windowData.subarray(0, 8));
  const signedWindowData = Buffer.from(windowData);
  signedWindowData.writeDoubleLE(-0.5, 0);
  signedWindowData.writeDoubleLE(1.5, 8);
  const candidateSignedWindow = await buildWindowPackage(signedWindowData);
  const candidateNonfiniteWindows = [];
  for (const coefficient of [NaN, Infinity, -Infinity]) {
    const nonfinite = Buffer.from(windowData);
    nonfinite.writeDoubleLE(coefficient, 0);
    candidateNonfiniteWindows.push(await buildWindowPackage(nonfinite));
  }
  for (const [archive, expected] of [[candidateWindow, windowData], [candidateSignedWindow, signedWindowData]]) {
    const resolved = await inspectNativeOstfpCandidate(archive, limits);
    assert.deepEqual(Buffer.from(resolved.resolveResource("production.json", "productionAsset", "window").copyBytes()), expected);
  }
  const candidateUnpinnedWindow = await buildWindowPackage(windowData, { pinRenderInput: false });
  const candidateStaleWindowPin = await buildWindowPackage(windowData, { renderInputDigest: "0".repeat(64) });
  delete stft.windowAssetId;
  stft.window = "rectangular";
  const removeBindings = async (archive, resourceIds) => {
    const view = await inspectNativeOstfpCandidate(archive, limits);
    const manifest = JSON.parse(Buffer.from(view.readMember("manifest.json").copyBytes()));
    manifest.bindings = manifest.bindings.filter(binding => !resourceIds.includes(binding.resourceId));
    const reserved = new Set(["mimetype", "manifest.json", view.scorePath]);
    return writeStoredOstfp(view.scorePath, view.readMember("mimetype"), wrap(JSON.stringify(manifest)),
      view.score.original, view.memberPaths.filter(path => !reserved.has(path)).map(path => [path, view.readMember(path)]),
      limits).copyBytes();
  };
  const unboundCandidateMask = await removeBindings(validCandidateMask, [maskAsset.id]);
  const unboundCandidatePayloads = await removeBindings(candidateWindow, [maskAsset.id, "window"]);
  stft.windowAssetId = maskAsset.id;
  const redundantWindowAsset = await maskPackage();
  const candidateRedundantWindowAsset = await maskPackage(true);
  delete stft.windowAssetId;
  plan.unresolvedObjectIds = ["lost-object"];
  const contradictoryReadyPlan = await maskPackage();
  const candidateContradictoryReadyPlan = await maskPackage(true);
  delete plan.unresolvedObjectIds;
  const maskPointer = "/audioModel/representations/" + analyzed.representations.findIndex(entry => entry.id === "mask");
  const stftPointers = new Map([
    [unboundCandidateMask, maskPointer + "/assetId"],
    ...[candidateMissingWindowId, candidateInvalidWindowId, candidateMissingWindow, candidateShortWindow, ...candidateNonfiniteWindows]
      .map(archive => [archive, maskPointer + "/stft/windowAssetId"]),
  ]);
  const pythonCases = [];
  for (const [archive, message, candidate, code = "SDK.INVALID_MANIFEST"] of [
    [redundantWindowAsset, "Audio Model STFT window asset has no role.", false],
    [contradictoryReadyPlan, "Invalid Audio Model plan state.", false],
    [validCandidateMask, "", true],
    [candidateWindow, "", true],
    [candidateSignedWindow, "", true],
    ...candidateNonfiniteWindows.map(archive => [archive, "Invalid Audio Model STFT coefficient.", true]),
    [candidateMissingWindowId, "Audio Model STFT asset window requires a windowAssetId.", true],
    [candidateInvalidWindowId, "Invalid manifest identifier.", true],
    [candidateMissingWindow, "Missing Audio Model STFT payload.", true, "SDK.UNRESOLVED_RESOURCE"],
    [candidateShortWindow, "Audio Model STFT payload byte length mismatch.", true],
    [candidateUnpinnedWindow, "Incomplete Audio Model render configuration closure or representation data.", true],
    [candidateStaleWindowPin, "Invalid Audio Model render data pin.", true],
    [unboundCandidateMask, "Missing Audio Model STFT payload.", true, "SDK.UNRESOLVED_RESOURCE"],
    [candidateRedundantWindowAsset, "Audio Model STFT window asset has no role.", true],
    [candidateContradictoryReadyPlan, "Invalid Audio Model plan state.", true],
  ]) {
    const inspect = candidate ? inspectNativeOstfpCandidate : inspectNativeOstfpDraft;
    if (message) {
      await assert.rejects(inspect(archive, limits), error => error.diagnostic?.code === code && error.message === message);
    } else {
      const reopened = await inspect(archive, limits);
      assert.deepEqual(reopened.original.copyBytes(), archive);
      assert.deepEqual(reopened.resolveResource("production.json", "productionAsset", maskAsset.id).copyBytes(),
        maskBytes.copyBytes());
    }
    const pointer = stftPointers.get(archive);
    if (pointer) {
      const audit = await validateCandidateAudioModel(archive, limits);
      assert.deepEqual(audit.diagnostics, [{ code, message, documentPath: "production.json", pointer }]);
    }
    if (process.env.OSTF_TEST_PYTHON) pythonCases.push({
      archive: Buffer.from(archive).toString("base64"), message, candidate, code, pointer,
    });
  }
  if (pythonCases.length > 0) {
    const pythonSource = process.env.OSTF_TEST_INSTALLED_PYTHON ??
      fileURLToPath(new URL("../../python/src", import.meta.url));
    const matrix = fileURLToPath(new URL("../../../tools/check_audio_model_cases.py", import.meta.url));
    const result = spawnSync(process.env.OSTF_TEST_PYTHON, ["-I", matrix, pythonSource], {
      input: JSON.stringify({ cases: pythonCases, limits, mask: Buffer.from(maskBytes.copyBytes()).toString("hex") }),
      encoding: "utf8", timeout: 120000,
    });
    assert.equal(result.status, 0, result.error?.message ?? result.stderr);
    assert.equal(Number(result.stdout.trim()), pythonCases.length);
  }
  const audioAuditDirectory = await mkdtemp(join(tmpdir(), "ostf-candidate-audio-audit-"));
  const audioAuditPath = join(audioAuditDirectory, "project.ostfp");
  try {
    await writeFile(audioAuditPath, unboundCandidatePayloads);
    const expected = {
      reportVersion: 1, stage: "audio-model",
      ...await validateCandidateAudioModel(unboundCandidatePayloads, limits), error: null,
    };
    assert.deepEqual(expected.diagnostics.map(item => [item.code, item.pointer]), [
      ["SDK.UNRESOLVED_RESOURCE", maskPointer + "/assetId"],
      ["SDK.UNRESOLVED_RESOURCE", maskPointer + "/stft/windowAssetId"],
    ]);
    assert.equal(expected.deferredRenders.length, 1);
    assert.deepEqual(expected.deferredRenders[0].blockedBy, expected.diagnostics[0]);
    const args = ["--audio-model", "--auto", audioAuditPath];
    const validator = installedSdk ? join(installedSdk, "bin", "ostf-validate.mjs")
      : fileURLToPath(new URL("../bin/ostf-validate.mjs", import.meta.url));
    const ts = spawnSync(process.execPath, [validator, ...args], { encoding: "utf8", timeout: 30000 });
    assert.equal(ts.status, 1, ts.error?.message ?? ts.stderr);
    assert.deepEqual(JSON.parse(ts.stdout), expected);
    if (process.env.OSTF_TEST_PYTHON) {
      const pythonSource = process.env.OSTF_TEST_INSTALLED_PYTHON ?? fileURLToPath(new URL("../../python/src", import.meta.url));
      const py = spawnSync(process.env.OSTF_TEST_PYTHON, ["-I", "-c",
        "import sys; sys.path.insert(0, sys.argv[1]); from ostf_sdk.validate_cli import main; raise SystemExit(main(sys.argv[2:]))",
        pythonSource, ...args], { encoding: "utf8", timeout: 30000 });
      assert.equal(py.status, 1, py.error?.message ?? py.stderr);
      assert.deepEqual(JSON.parse(py.stdout), expected);
    }
    assert.deepEqual(new Uint8Array(await readFile(audioAuditPath)), unboundCandidatePayloads);
    if (process.env.OSTF_TEST_PYTHON) {
      console.log("Audio Model CLI verified both STFT diagnostics, deferred Render and input preservation");
    }
  } finally {
    await unlink(audioAuditPath);
    await rmdir(audioAuditDirectory);
  }
  curve.unit = "decibels";
  await assert.rejects(inspectNativeOstfpDraft(await maskPackage(), limits), /curve has incompatible source or unit/);
  curve.unit = "hertz";
  stft.padding = "none";
  await assert.rejects(inspectNativeOstfpDraft(await maskPackage(), limits), /STFT dimensions disagree/);
  stft.padding = "zero";
  maskData.writeFloatLE(1.25, 0);
  const invalidMask = wrap(maskData);
  const invalidAsset = { ...maskAsset, sha256: (await invalidMask.identify()).sha256 };
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions,
    [{ asset: invalidAsset, bytes: invalidMask, path: invalidAsset.uri }]), limits), /Invalid Audio Model STFT coefficient/);

  analyzed.representations.pop();
  const parameters = wrap('{"strength":0.5}');
  const parameterAsset = { ...configAsset, id: "parameters", uri: "parameters.json",
    byteLength: parameters.byteLength, sha256: (await parameters.identify()).sha256 };
  const engineOperationPackage = () => make(analyzed, true, audioRegions,
    [{ asset: parameterAsset, bytes: parameters, path: parameterAsset.uri }]);
  const feature = "fixture:denoise";
  analyzed.processors = [{ engine, features: [{ feature, version: "1.0.0", actions: ["render"], materialDomains: ["unpitched"] }] }];
  analyzed.requirements = [{ feature: "audio.gain", version: "1.0.0", actions: ["read"], onUnsupported: "reject" }];
  plan.requirements = [{ feature, version: "1.0.0", actions: ["render"], onUnsupported: "reject" }];
  plan.operations = [{ ...operation, id: "engine", kind: "engine-operation", feature, engine: analyzed.analyses[0].engine,
    parametersAssetId: parameterAsset.id }];
  analyzed.renders[0].dataInputs = [{ assetId: configAsset.id, assetSha256: configAsset.sha256 }];
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, audioRegions), limits), /Unbound Audio Model operation parameters/);
  await assert.rejects(inspectNativeOstfpDraft(await engineOperationPackage(), limits), /representation data/);
  analyzed.renders[0].dataInputs.push({ assetId: parameterAsset.id, assetSha256: parameterAsset.sha256 });
  await inspectNativeOstfpDraft(await engineOperationPackage(), limits);
  plan.requirements[0].actions = ["read"];
  await assert.rejects(inspectNativeOstfpDraft(await engineOperationPackage(), limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
  plan.requirements[0].onUnsupported = "preserve";
  await inspectNativeOstfpDraft(await engineOperationPackage(), limits);
  analyzed.processors[0].features[0].materialDomains = ["unpitched", "unpitched"];
  await assert.rejects(inspectNativeOstfpDraft(await engineOperationPackage(), limits), /Invalid Audio Model capability enumeration/);
  analyzed.processors[0].features[0].materialDomains = ["unpitched"];
  analyzed.representations.push({ id: "opaque", objectId: "object-1", kind: "opaque", assetId: parameterAsset.id,
    mediaType: "application/json", formatId: "fixture:latent", formatVersion: "1.0", engine });
  const preserved = await inspectNativeOstfpDraft(await engineOperationPackage(), limits);
  assert.deepEqual(preserved.resolveResource("production.json", "productionAsset", parameterAsset.id).copyBytes(), parameters.copyBytes());
  const doubled = audioRegions.map(region => ({ ...region, mute: false }));
  await assert.rejects(inspectNativeOstfpDraft(await make(analyzed, true, doubled,
    [{ asset: parameterAsset, bytes: parameters, path: parameterAsset.uri }]), limits), /Invalid Audio Model replacement playback selection/);
  plan.state = "unresolved";
  plan.unresolvedObjectIds = ["lost-object"];
  plan.operations[0].targetObjectId = "lost-object";
  await assert.rejects(inspectNativeOstfpDraft(await engineOperationPackage(), limits), /Unresolved Audio Model render must remain inactive/);
  const muted = audioRegions.map(region => ({ ...region, mute: true }));
  await inspectNativeOstfpDraft(await make(analyzed, true, muted,
    [{ asset: parameterAsset, bytes: parameters, path: parameterAsset.uri }]), limits);

  const difference = structuredClone(model);
  difference.sources.push({ id: "difference", assetId: outputAsset.id, assetSha256: outputAsset.sha256,
    role: "rendered", decoding: "pcm-container", derivedFromSourceIds: ["recording"] });
  difference.editPlans = [{ id: "plan", inputSourceIds: ["recording"], analysisIds: [], hypothesisIds: [],
    operations: [{ ...operation, id: "gain", kind: "gain", gainDb: -3 }], state: "ready" }];
  difference.renders = [{ id: "delta", editPlanId: "plan", scoreSha256: scoreDigest, engine,
    inputs: [{ sourceId: "recording", assetSha256: asset.sha256 }], coveredAudioRegionIds: ["input"],
    outputAudioRegionIds: ["output"], output: { sourceId: "difference", startFrame: 0, frameCount: outputAsset.frameCount },
    mode: "delta", stage: "pre-channel-processing", determinism: "stored-output-only" }];
  const deltaRegions = audioRegions.map(region => ({ ...region, playbackMode: "native", mute: false,
    sourceStartFrame: 0, sourceFrameCount: asset.frameCount }));
  const deltaPackage = () => make(difference, true, deltaRegions);
  const verifiedDelta = await inspectNativeOstfpDraft(await deltaPackage(), limits);
  assert.deepEqual(verifiedDelta.inspectPlaybackAt(0).regions.map(region => region.status), ["bound", "bound"]);
  assert.deepEqual(verifiedDelta.inspectVisitPlayback("linear", "first", 0, 1000).playback.regions.map(region => region.status), ["bound", "bound"]);
  const intervalAudit = verifiedDelta.validateVisitAudioModel("linear", "first", 1000, 10);
  assert.ok(intervalAudit.checkedIntervals > 1);
  assert.throws(() => verifiedDelta.validateVisitAudioModel("linear", "first", 1000, 1),
    /Visit interval limit exceeded/);
  const renderBase = verifiedDelta.original.copyBytes();
  const renderedScore = verifiedDelta.score.original.copyBytes();
  assert.deepEqual((await inspectDraftCandidateRenderDependencies(renderBase, limits, renderedScore)).dependencies, []);
  const changedRenderScore = JSON.parse(new TextDecoder().decode(renderedScore));
  changedRenderScore.tracks[0].clips[0].notes[0].pitch = 62;
  const changedRenderBytes = Buffer.from(JSON.stringify(changedRenderScore));
  const renderDependencies = await inspectDraftCandidateRenderDependencies(renderBase, limits, changedRenderBytes);
  assert.deepEqual(renderDependencies.dependencies, [{
    renderId: "delta", documentPath: "production.json", pointer: "/audioModel/renders/0/scoreSha256",
    previousScoreSha256: scoreDigest, candidateScoreSha256: (await identifyBytes(changedRenderBytes, limits.maxExpandedBytes)).sha256,
    outputAssetId: outputAsset.id, outputIdentity: await outputWave.identify(),
  }]);
  assert.deepEqual(renderDependencies.original.copyBytes(), renderBase);
  const replacementBytes = outputWave.copyBytes();
  replacementBytes[replacementBytes.length - 1] ^= 2;
  const replacementWave = ByteSequence.capture(replacementBytes, limits.maxExpandedBytes);
  const replacementAsset = { ...outputAsset, id: "new-render-asset", sha256: (await replacementWave.identify()).sha256 };
  const replacementModel = structuredClone(difference);
  replacementModel.renders[0].id = "new-delta";
  replacementModel.renders[0].scoreSha256 = renderDependencies.candidateScoreIdentity.sha256;
  const replacementSource = replacementModel.sources.find(source => source.id === replacementModel.renders[0].output.sourceId);
  replacementModel.sources.push({ ...replacementSource, id: "new-output", assetId: replacementAsset.id, assetSha256: replacementAsset.sha256 });
  replacementModel.renders[0].output.sourceId = "new-output";
  const replacementRegions = deltaRegions.map(region => region.id === "output"
    ? { ...region, sourceAssetId: replacementAsset.id } : region);
  const replacement = await make(replacementModel, true, replacementRegions,
    [{ asset: replacementAsset, bytes: replacementWave, path: "new-render.wav" }], false, {}, wrap(changedRenderBytes));
  const replacementCheck = await verifyDraftCandidateRenderReplacement(renderBase, limits, replacement, limits, changedRenderBytes,
    "delta", "new-delta");
  assert.equal(replacementCheck.assetId, replacementAsset.id);
  assert.deepEqual(replacementCheck.outputIdentity, await replacementWave.identify());
  await assert.rejects(verifyDraftCandidateRenderReplacement(renderBase, limits, replacement, limits, renderedScore,
    "delta", "new-delta"), errorCode("SDK.STALE_ARTIFACT"));
  const reusedModel = structuredClone(difference);
  reusedModel.renders[0].id = "new-delta";
  reusedModel.renders[0].scoreSha256 = renderDependencies.candidateScoreIdentity.sha256;
  const reused = await make(reusedModel, true, deltaRegions, [], false, {}, wrap(changedRenderBytes));
  await assert.rejects(verifyDraftCandidateRenderReplacement(renderBase, limits, reused, limits, changedRenderBytes,
    "delta", "new-delta"), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const renderContext = Buffer.from(JSON.stringify(await authorDraftEvidence(renderBase, limits,
    { id: "render.base", kind: "generation-context" })));
  const renderRequest = Buffer.from(JSON.stringify(await authorDraftGenerationRequest(renderBase, limits, renderContext, 4096,
    { id: "render.request", trackId: "lite.melody", startTick: 320, durationTicks: 240, instruction: "Propose a note" })));
  const replacementBase = { project: renderBase, context: renderContext };
  const packageEvidence = async (project, id) => {
    const context = Buffer.from(JSON.stringify(await authorDraftEvidence(project, limits, { id, kind: "generation-context" })));
    const artifacts = { project, context };
    const outcome = Buffer.from(JSON.stringify(await authorDraftGenerationOutcome(replacementBase, artifacts, limits,
      renderRequest, 4096, "replacement.outcome")));
    return { artifacts, outcome };
  };
  const supplied = await packageEvidence(replacement, "replace.context");
  const packageCheck = await verifyDraftRenderReplacementPackageScope(replacementBase, supplied.artifacts, limits,
    renderRequest, supplied.outcome, 4096, "delta", "new-delta");
  assert.equal(packageCheck.scope, "draft-render-replacement-package-difference");
  assert.equal(packageCheck.changes[0].action, "update");
  const withRenderDependents = async (source, modify) => {
    const view = await inspectNativeOstfpDraft(source, limits);
    const manifest = object(view.readMember("manifest.json"));
    const reserved = new Set(["mimetype", "manifest.json", view.scorePath]);
    const members = view.memberPaths.filter(path => !reserved.has(path)).map(path => [path, view.readMember(path)]);
    const productionSha256 = manifest.documents.find(doc => doc.role === "productionSession").sha256;
    for (const [role, profile, fields] of [
      ["expression", "OSTF-Musical-Expression", { vocabularies: [], resources: [], lanes: [] }],
      ["dsp", "OSTF-Portable-DSP", { graphs: [], resources: [] }],
    ]) {
      const value = { profile, profileVersion: "1.1.0-draft.1", id: role, ...fields,
        score: { formatVersion: "6.0.0-draft.1", sha256: manifest.score.sha256 }, productionSha256 };
      modify?.(value, role);
      const bytes = wrap(JSON.stringify(value));
      const path = role + ".json";
      manifest.documents.push({ role, id: role, path, family: profile, version: "1.1.0-draft.1", sha256: (await bytes.identify()).sha256 });
      members.push([path, bytes]);
    }
    return writeStoredOstfp(view.scorePath, view.readMember("mimetype"), wrap(JSON.stringify(manifest)),
      view.score.original, members, limits).copyBytes();
  };
  const dependentSource = await withRenderDependents(renderBase);
  const dependentContext = Buffer.from(JSON.stringify(await authorDraftEvidence(dependentSource, limits,
    { id: "dependent.base", kind: "generation-context" })));
  const dependentBase = { project: dependentSource, context: dependentContext };
  const dependentRequest = Buffer.from(JSON.stringify(await authorDraftGenerationRequest(dependentSource, limits, dependentContext, 4096,
    { id: "dependent.request", trackId: "lite.melody", startTick: 320, durationTicks: 240, instruction: "Propose a note" })));
  const checkDependents = async (memberBytes, id) => {
    const output = { project: memberBytes, context: Buffer.from(JSON.stringify(await authorDraftEvidence(memberBytes, limits,
      { id, kind: "generation-context" }))) };
    const outcome = Buffer.from(JSON.stringify(await authorDraftGenerationOutcome(dependentBase, output, limits,
      dependentRequest, 4096, "dependent.outcome")));
    return verifyDraftRenderReplacementPackageScope(dependentBase, output, limits,
      dependentRequest, outcome, 4096, "delta", "new-delta");
  };
  const dependentResult = await checkDependents(await withRenderDependents(replacement), "dependent.result");
  assert.deepEqual(dependentResult.rebound, ["expression.json", "dsp.json"]);
  await assert.rejects(checkDependents(await withRenderDependents(replacement, (value, role) => {
    if (role === "expression") value.id = "changed-expression";
  }), "dependent.changed"), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const expandedScope = await make(replacementModel, true, replacementRegions,
    [{ asset: replacementAsset, bytes: replacementWave, path: "new-render.wav" }], false, { notes: "Unrelated edit" }, wrap(changedRenderBytes));
  const expanded = await packageEvidence(expandedScope, "expanded.context");
  await assert.rejects(verifyDraftRenderReplacementPackageScope(replacementBase, expanded.artifacts, limits,
    renderRequest, expanded.outcome, 4096, "delta", "new-delta"), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const { SqliteEfficientCheckpointStorage } = await importSdk("../storage/sqlite.mjs");
  const renderCheckpointDir = await mkdtemp(join(tmpdir(), "ostf-replacement-adoption-"));
  const renderDatabase = join(renderCheckpointDir, "checkpoint.sqlite");
  const checkpointLimit = Math.max(renderBase.byteLength, replacement.byteLength) + 4096;
  const checkpoints = new SqliteEfficientCheckpointStorage(renderDatabase, checkpointLimit);
  try {
    await initializeDraftAdoption(checkpoints, "render-replacement", renderBase, limits, checkpointLimit);
    const adopt = (id, result = supplied) => adoptDraftRenderReplacementCandidate(checkpoints, "render-replacement",
      checkpointLimit, id, replacementBase, result.artifacts, limits, renderRequest, result.outcome, 4096, "delta", "new-delta");
    await assert.rejects(adopt("invalid", expanded), errorCode("SDK.UNSUPPORTED_FORMAT"));
    assert.deepEqual((await readDraftAdoption(checkpoints, "render-replacement", checkpointLimit)).project.copyBytes(), renderBase);
    const accepted = await adopt("replacement.1");
    assert.equal(accepted.state, "adopted");
    assert.deepEqual(accepted.receipt.renderReplacement, { previousRenderId: "delta", replacementRenderId: "new-delta" });
    assert.equal((await adopt("replacement.1")).replayed, true);
    assert.equal((await adopt("replacement.stale")).state, "conflict");
    const current = await readDraftAdoption(checkpoints, "render-replacement", checkpointLimit);
    assert.deepEqual(current.project.copyBytes(), replacement);
    assert.equal(current.receipts.length, 1);
  } finally {
    checkpoints.close();
    await unlink(renderDatabase);
    await rmdir(renderCheckpointDir);
  }
  await assert.rejects(authorDraftGenerationCandidate({ project: renderBase, context: renderContext }, limits, renderRequest,
    changedRenderBytes, { contextId: "render.result", outcomeId: "render.outcome", maxDocumentBytes: 4096 }),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && error.message.includes("production.json: delta"));
  deltaRegions[0].mute = true;
  await assert.rejects(inspectNativeOstfpDraft(await deltaPackage(), limits), /Invalid Audio Model delta playback selection/);
  await audioDiagnostic(await deltaPackage(), "SDK.INVALID_MANIFEST", "/audioModel/renders/0/outputAudioRegionIds");
  deltaRegions[0].mute = false;
  deltaRegions[1].gainDb = -1;
  await assert.rejects(inspectNativeOstfpDraft(await deltaPackage(), limits), /Invalid Audio Model delta sample grid or output gain/);
  deltaRegions[1].gainDb = 0;
  deltaRegions[1].startTick = 1;
  await assert.rejects(inspectNativeOstfpDraft(await deltaPackage(), limits), /Invalid Audio Model delta sample grid or output gain/);
  deltaRegions[1].startTick = 0;
  const partial = structuredClone(difference);
  partial.sources.push({ ...partial.sources[0], id: "bad-source", assetSha256: "0".repeat(64) },
    { ...partial.sources[0], id: "derived-bad", derivedFromSourceIds: ["bad-source"] },
    { ...partial.sources[0], id: "cycle-a", derivedFromSourceIds: ["cycle-b"] },
    { ...partial.sources[0], id: "cycle-b", derivedFromSourceIds: ["cycle-a"] },
    { ...partial.sources[0], id: "cycle-child", derivedFromSourceIds: ["cycle-a"] },
    { ...partial.sources[0], id: "missing-parent", derivedFromSourceIds: ["absent"] });
  partial.objects.push({ ...partial.objects[0], id: "bad-object", sourceRange: { ...range, startFrame: asset.frameCount } });
  partial.representations.push({ ...partial.representations[0], id: "bad-wave", waveform: { ...range, frameCount: 2 } });
  partial.editPlans.push(
    { ...partial.editPlans[0], id: "source-plan", inputSourceIds: ["derived-bad"] },
    { ...partial.editPlans[0], id: "object-plan", operations: [{ ...operation, id: "gain", kind: "gain", gainDb: -1, targetObjectId: "bad-object" }] },
    { ...partial.editPlans[0], id: "wave-plan", operations: [{ ...operation, id: "replace", kind: "replace", replacementRepresentationId: "bad-wave" }] },
    { ...partial.editPlans[0], id: "cycle-plan", inputSourceIds: ["cycle-child"] },
    { ...partial.editPlans[0], id: "missing-parent-plan", inputSourceIds: ["missing-parent"] },
  );
  const stale = { ...partial.renders[0], scoreSha256: "0".repeat(64) };
  partial.renders = partial.editPlans.map(plan => ({ ...stale, id: plan.id, editPlanId: plan.id }));
  const branchAudit = await validateDraftAudioModel(await make(partial, true, deltaRegions), limits);
  assert.deepEqual(branchAudit.diagnostics.map(item => item.pointer), [
    "/audioModel/sources/2/assetSha256",
    "/audioModel/sources/7/derivedFromSourceIds/0",
    "/audioModel/sources",
    "/audioModel/objects/1/sourceRange/startFrame",
    "/audioModel/representations/1/waveform/frameCount",
    "/audioModel/renders/0/scoreSha256",
  ]);
  assert.deepEqual(branchAudit.deferredRenders, [
    ["source-plan", 1, 0],
    ["object-plan", 2, 3],
    ["wave-plan", 3, 4],
    ["cycle-plan", 4, 2],
    ["missing-parent-plan", 5, 1],
  ].map(([renderId, renderIndex, causeIndex]) => ({
    renderId, documentPath: "production.json", pointer: `/audioModel/renders/${renderIndex}`,
    blockedBy: branchAudit.diagnostics[causeIndex],
  })));
  await assert.rejects(inspectNativeOstfpDraft(await make(partial, true, deltaRegions), limits), /Audio Model source digest mismatch: bad-source/);
  const objectCycle = structuredClone(difference);
  objectCycle.objects[0].parentObjectIds = ["cycle-object"];
  objectCycle.objects.push({ ...objectCycle.objects[0], id: "cycle-object", parentObjectIds: undefined, supersedesObjectIds: ["object-1"] });
  const objectCycleAudit = await validateDraftAudioModel(await make(objectCycle, true, deltaRegions), limits);
  assert.equal(objectCycleAudit.diagnostics[0].pointer, "/audioModel/objects");
  assert.equal(objectCycleAudit.deferredRenders[0].blockedBy.pointer, "/audioModel/objects");
  objectCycle.objects[1].supersedesObjectIds = ["missing-object"];
  const missingObjectAudit = await validateDraftAudioModel(await make(objectCycle, true, deltaRegions), limits);
  assert.equal(missingObjectAudit.diagnostics[0].pointer, "/audioModel/objects/1/supersedesObjectIds/0");
  assert.equal(missingObjectAudit.deferredRenders[0].blockedBy.pointer, "/audioModel/objects/1/supersedesObjectIds/0");
  const supersession = structuredClone(difference);
  const analysisSnapshot = (id, supersedesAnalysisIds) => ({ id, engine, tasks: ["pitch"], inputs: [range], status: "complete", supersedesAnalysisIds });
  supersession.analyses = [
    analysisSnapshot("after-cycle", ["analysis-cycle-a"]),
    analysisSnapshot("analysis-cycle-a", ["analysis-cycle-b"]),
    analysisSnapshot("analysis-cycle-b", ["analysis-cycle-a"]),
    analysisSnapshot("analysis-missing", ["absent-analysis"]),
    analysisSnapshot("analysis-ok", []),
  ];
  const planSnapshot = (id, supersedesPlanIds, analysisIds = []) => ({
    ...difference.editPlans[0], id, analysisIds, ...(supersedesPlanIds ? { supersedesPlanIds } : {}),
  });
  supersession.editPlans = [
    planSnapshot("uses-cyclic-analysis", undefined, ["after-cycle"]),
    planSnapshot("uses-missing-analysis", undefined, ["analysis-missing"]),
    planSnapshot("after-plan-cycle", ["plan-cycle-a"]),
    planSnapshot("plan-cycle-a", ["plan-cycle-b"]),
    planSnapshot("plan-cycle-b", ["plan-cycle-a"]),
    planSnapshot("missing-prior-plan", ["absent-plan"]),
    planSnapshot("independent", undefined, ["analysis-ok"]),
  ];
  supersession.renders = supersession.editPlans.map(plan => ({ ...stale, id: plan.id, editPlanId: plan.id }));
  const supersessionAudit = await validateDraftAudioModel(await make(supersession, true, deltaRegions), limits);
  assert.deepEqual(supersessionAudit.diagnostics.map(item => item.pointer), [
    "/audioModel/analyses/3/supersedesAnalysisIds/0",
    "/audioModel/analyses",
    "/audioModel/editPlans/5/supersedesPlanIds/0",
    "/audioModel/editPlans",
    "/audioModel/renders/6/scoreSha256",
  ]);
  assert.deepEqual(supersessionAudit.deferredRenders.map(item => [item.renderId, item.blockedBy.pointer]), [
    ["uses-cyclic-analysis", "/audioModel/analyses"],
    ["uses-missing-analysis", "/audioModel/analyses/3/supersedesAnalysisIds/0"],
    ["after-plan-cycle", "/audioModel/editPlans"],
    ["plan-cycle-a", "/audioModel/editPlans"],
    ["plan-cycle-b", "/audioModel/editPlans"],
    ["missing-prior-plan", "/audioModel/editPlans/5/supersedesPlanIds/0"],
  ]);
  const candidate = { ...deltaRegions[0], id: "candidate", mute: true };
  const group = { id: "group", channelId: "track", startTick: 0, durationTicks: 1, activeCompId: null,
    takes: [{ id: "take", kind: "take", audioRegionIds: [candidate.id] }],
    comps: [{ id: "original", compRegions: [{ id: "slice", kind: "source", startTick: 0, durationTicks: 1,
      takeId: "take", audioRegionId: candidate.id }], outputAudioRegionIds: ["output"], outputMode: "rendered" }],
    visitSelections: [{ performancePlanId: "linear", visitId: "first", compId: "original" }] };
  const visitModel = structuredClone(difference);
  visitModel.renders[0].mode = "replacement";
  const visitRegions = [{ ...deltaRegions[0], channelId: "second-track" }, { ...deltaRegions[1], mute: true }, candidate];
  const visitOverride = await inspectNativeOstfpDraft(await make(visitModel, true, visitRegions, [], false,
    { audioTakeGroups: [group] }), limits);
  assert.throws(() => visitOverride.inspectVisitPlayback("linear", "first", 0, 1000), /Invalid Audio Model render selection at playback point/);

  const delayedGroup = structuredClone(group);
  delayedGroup.startTick = 1;
  delayedGroup.comps[0].compRegions[0].startTick = 1;
  const delayedRegions = visitRegions.map(region => region.id === "input"
    ? { ...region, durationTicks: 2 } : { ...region, startTick: 1 });
  const delayed = await inspectNativeOstfpDraft(await make(visitModel, true, delayedRegions, [], false,
    { audioTakeGroups: [delayedGroup] }), limits);
  delayed.inspectVisitPlayback("linear", "first", 0, 1000);
  assert.throws(() => delayed.validateVisitAudioModel("linear", "first", 1000, 10),
    error => {
      assert.ok(error instanceof AudioModelPlaybackError);
      assert.equal(error.reason, "selection-conflict");
      assert.equal(error.renderId, "delta");
      assert.equal(error.editPlanId, "plan");
      assert.equal(error.sourceTick, 1);
      assert.deepEqual(error.interval, { planId: "linear", visitId: "first", startTick: 1, endTick: 2 });
      return true;
    });
  const unresolvedVisitModel = structuredClone(visitModel);
  const unresolvedPlan = unresolvedVisitModel.editPlans[0];
  unresolvedPlan.state = "unresolved";
  unresolvedPlan.unresolvedObjectIds = ["lost-object"];
  unresolvedPlan.operations[0].targetObjectId = "lost-object";
  const unresolvedVisit = await inspectNativeOstfpDraft(await make(unresolvedVisitModel, true,
    delayedRegions.map(region => region.id === "input" ? { ...region, mute: true } : region),
    [], false, { audioTakeGroups: [delayedGroup] }), limits);
  assert.throws(() => unresolvedVisit.validateVisitAudioModel("linear", "first", 1000, 10),
    error => error instanceof AudioModelPlaybackError && error.reason === "unresolved-plan" &&
      error.interval?.startTick === 1 && error.interval?.endTick === 2);

  const automatedRegions = deltaRegions.map(region => ({ ...region, durationTicks: 3, mute: true }));
  const muteLane = { id: "mute-output", target: { kind: "audioRegion", audioRegionId: "output", parameter: "mute" },
    valueType: "boolean", interpolation: "step", points: [{ atTick: 1, value: false }, { atTick: 2, value: true }] };
  const automatedVisit = await inspectNativeOstfpDraft(await make(visitModel, true, automatedRegions, [], false,
    { automation: [muteLane] }), limits);
  automatedVisit.inspectVisitPlayback("linear", "first", 0, 1000);
  automatedVisit.inspectVisitPlayback("linear", "first", 2, 1000);
  assert.throws(() => automatedVisit.validateVisitAudioModel("linear", "first", 1000, 10),
    error => error instanceof AudioModelPlaybackError && error.reason === "participant-mute-automation" &&
      error.interval?.startTick === 1 && error.interval?.endTick === 2);
  muteLane.points[0].value = true;
  const mutedVisit = await inspectNativeOstfpDraft(await make(visitModel, true, automatedRegions, [], false,
    { automation: [muteLane] }), limits);
  assert.ok(mutedVisit.validateVisitAudioModel("linear", "first", 1000, 10).checkedIntervals >= 3);

  const separated = structuredClone(model);
  separated.analyses = [{ id: "separation", engine, tasks: ["source-separation"], inputs: [range], status: "complete" }];
  separated.hypotheses = [{ id: "alternative", analysisId: "separation", groupId: "mix", selected: false, selectionAuthority: "user" }];
  const component = { objectId: "object-1", representationId: "waveform", role: "residual",
    gainLinear: 1, delayFrames: 0, channelMatrix: [[1]] };
  const evidence = { domain: "normalized-decoded-pcm", comparedFrames: 1, maxAbsoluteError: 0,
    method: "Fixture declaration for an identity component" };
  const decomposition = { id: "decomposition", analysisId: "separation", hypothesisId: "alternative",
    input: range, components: [component], mixing: "linear-sum", reconstruction: "sample-consistent", evidence };
  separated.decompositions = [decomposition];
  await inspectNativeOstfpDraft(await make(separated), limits);
  decomposition.components.push({ ...component, gainLinear: -1, delayFrames: -1 });
  await assert.rejects(inspectNativeOstfpDraft(await make(separated), limits), /multiple residuals/);
  decomposition.components.pop();
  component.channelMatrix = [[1, 0]];
  await assert.rejects(inspectNativeOstfpDraft(await make(separated), limits), /Invalid Audio Model decomposition channel matrix/);
  component.channelMatrix = [[1]];
  evidence.comparedFrames = 2;
  await assert.rejects(inspectNativeOstfpDraft(await make(separated), limits), /Invalid Audio Model reconstruction evidence/);
  delete decomposition.evidence;
  Object.assign(decomposition, { reconstruction: "unknown", mixing: "nonlinear-process", processAssetId: configAsset.id });
  await assert.rejects(inspectNativeOstfpDraft(await make(separated), limits), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await inspectNativeOstfpDraft(await make(separated, true, [], [{ asset: configAsset, bytes: configBytes, path: "settings.json" }]), limits);
  separated.objects[0].parentObjectIds = ["parent-object"];
  separated.objects[0].supersedesObjectIds = ["old-object"];
  const scopedOperation = { ...operation, id: "shared-op", kind: "gain", gainDb: -1 };
  separated.editPlans = ["edit-one", "edit-two"].map(id => ({ id, inputSourceIds: ["recording"],
    analysisIds: [], hypothesisIds: [], operations: [scopedOperation], state: "ready" }));
  separated.analyses[0].supersedesAnalysisIds = ["analysis-prior"];
  separated.analyses.push(analysisSnapshot("analysis-prior", []));
  separated.editPlans[0].supersedesPlanIds = ["edit-two"];
  separated.objects[0].relatedEntities = [
    { domain: "core", type: "note", id: "lite.note.1.1", ownerId: "lite.clip.1" },
    { domain: "production", type: "asset", id: asset.id },
    { domain: "audio", type: "operation", id: "shared-op", ownerId: "edit-two" },
  ];
  separated.objects.push({ ...model.objects[0], id: "parent-object" }, { ...model.objects[0], id: "old-object" });
  const wrongOwner = structuredClone(separated);
  wrongOwner.objects[0].relatedEntities[2].ownerId = "missing-plan";
  await audioDiagnostic(await make(wrongOwner, true, [], [{ asset: configAsset, bytes: configBytes, path: "settings.json" }]),
    "SDK.UNRESOLVED_RESOURCE", "/audioModel/objects/0/relatedEntities/2");
  const legacy = await make(separated, true, [], [{ asset: configAsset, bytes: configBytes, path: "settings.json" }], true);
  const migratedAudio = await migrateOstfpToNativeDraft(legacy, limits);
  assert.deepEqual(object(migratedAudio.inspection.readMember("production.json")).audioModel, separated);
  assert.deepEqual(migratedAudio.inspection.resolveResource("production.json", "productionAsset", asset.id).copyBytes(), wave.copyBytes());
  assert.deepEqual(migratedAudio.inspection.readMember(migratedAudio.inspection.history.entries[0].path).copyBytes(), legacy);
  const restoredAudio = await projectDraftOstfpToBaseline(migratedAudio.output.copyBytes(), limits);
  const contextInput = { id: "new-generation", contextId: "active", snapshotUri: "snapshot.ostfp", maxDocumentBytes: 4096 };
  const generationContext = await authorBaselineGenerationContext(restoredAudio.output.copyBytes(), limits, contextInput);
  const contextValue = object(generationContext.output);
  assert.equal(contextValue.profileVersion, "1.1.0");
  assert.equal(contextValue.activeContextId, "active");
  assert.equal(contextValue.contexts[0].projectResourceId, contextValue.resources[0].id);
  assert.equal(contextValue.resources[0].sha256, restoredAudio.outputIdentity.sha256);
  assert.equal(contextValue.contexts[0].productionSha256, (await restoredAudio.inspection.readMember("production.json").identify()).sha256);
  assert.equal(contextValue.contexts[0].scoreSha256, generationContext.scoreIdentity.sha256);
  assert.deepEqual(generationContext.snapshot.copyBytes(), restoredAudio.output.copyBytes());
  assert.ok(!Object.hasOwn(contextValue, "requests") && !Object.hasOwn(contextValue, "candidates"));
  const historyProject = await readFile(new URL("../../../reference/ostf-5.4.0/examples/10-generative-portable-project.ostfp", import.meta.url));
  await assert.rejects(authorBaselineGenerationContext(historyProject, limits, contextInput), errorCode("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(authorBaselineGenerationContext(restoredAudio.output.copyBytes(), limits,
    { ...contextInput, maxDocumentBytes: 1 }), errorCode("SDK.RESOURCE_LIMIT"));
  assert.deepEqual(restoredAudio.inspection.resolveResource("production.json", "productionAsset", asset.id).copyBytes(), wave.copyBytes());
  assert.deepEqual(restoredAudio.inspection.readMember("settings.json").copyBytes(), configBytes.copyBytes());
  assert.deepEqual(object(restoredAudio.inspection.readMember("production.json")).audioModel, separated);
  const attachInput = { ...contextInput, documentPath: "generation/context.json",
    snapshotPath: "generation/snapshot.ostfp", assetId: "generation-snapshot" };
  const baselineBytes = restoredAudio.output.copyBytes();
  const attachedGeneration = await attachBaselineGenerationContext(baselineBytes, limits, baselineBytes, limits, attachInput);
  assert.deepEqual(attachedGeneration.original.copyBytes(), baselineBytes);
  assert.deepEqual(attachedGeneration.inspection.readMember(attachInput.documentPath).copyBytes(), generationContext.output.copyBytes());
  assert.deepEqual(attachedGeneration.inspection.resolveResource(attachInput.documentPath, "generationResource",
    "context-project").copyBytes(), baselineBytes);
  assert.deepEqual(attachedGeneration.inspection.readMember("production.json").copyBytes(),
    restoredAudio.inspection.readMember("production.json").copyBytes());
  await assert.rejects(attachBaselineGenerationContext(fixed, limits, baselineBytes, limits, attachInput),
    errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(attachBaselineGenerationContext(baselineBytes, limits, baselineBytes, limits,
    { ...attachInput, snapshotPath: "PRODUCTION.JSON" }), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(attachBaselineGenerationContext(attachedGeneration.output.copyBytes(), limits, baselineBytes, limits,
    { ...attachInput, documentPath: "another.json", snapshotPath: "another.ostfp", id: "another", assetId: "another-asset" }),
    errorCode("SDK.INVALID_ARGUMENT"));
  const generationValidation = await validateBaselineActiveGenerationContext(attachedGeneration.output.copyBytes(), limits, limits);
  assert.equal(generationValidation.status, "match");
  assert.deepEqual(generationValidation.snapshotIdentity, restoredAudio.outputIdentity);
  assert.equal((await validateBaselineActiveGenerationContext(baselineBytes, limits, limits)).status, "absent");
  const generationView = attachedGeneration.inspection;
  const variant = async (modify) => {
    const manifest = object(generationView.readMember("manifest.json"));
    const context = object(generationView.readMember(attachInput.documentPath));
    modify(manifest, context);
    const editedDocument = wrap(JSON.stringify(context));
    manifest.documents.find(row => row.role === "generation").sha256 = (await editedDocument.identify()).sha256;
    const fixedPaths = new Set(["mimetype", "manifest.json", generationView.scorePath]);
    const extra = generationView.memberPaths.filter(path => !fixedPaths.has(path)).map(path =>
      [path, path === attachInput.documentPath ? editedDocument : generationView.readMember(path)]);
    return writeStoredOstfp(generationView.scorePath, generationView.readMember("mimetype"),
      wrap(JSON.stringify(manifest)), generationView.score.original, extra, limits).copyBytes();
  };
  const missingBinding = await variant(manifest => {
    manifest.bindings = manifest.bindings.filter(row => row.resourceKind !== "generationResource");
  });
  const unresolvedContext = await validateBaselineActiveGenerationContext(missingBinding, limits, limits);
  assert.equal(unresolvedContext.diagnostics[0]?.code, "SDK.UNRESOLVED_RESOURCE");
  assert.equal(unresolvedContext.diagnostics[0]?.pointer, "/contexts/0/projectResourceId");
  const staleContext = await variant((_, context) => { context.contexts[0].scoreSha256 = "0".repeat(64); });
  const staleValidation = await validateBaselineActiveGenerationContext(staleContext, limits, limits);
  assert.equal(staleValidation.diagnostics[0]?.code, "SDK.STALE_ARTIFACT");
  assert.equal(staleValidation.diagnostics[0]?.documentPath, attachInput.documentPath);
  const stagedContext = await validateOstfp(staleContext, limits);
  assert.equal(stagedContext.stage, "generation-context");
  assert.deepEqual(stagedContext.diagnostics, [{ keyword: "SDK.STALE_ARTIFACT",
    memberPath: attachInput.documentPath, pointer: "/contexts/0/projectResourceId" }]);
  assert.deepEqual(stagedContext.original.copyBytes(), staleContext);
  const missingContext = await variant((_, context) => { context.activeContextId = "missing"; });
  assert.equal((await validateBaselineActiveGenerationContext(missingContext, limits, limits)).diagnostics[0]?.pointer,
    "/activeContextId");
  const withAudioEvidence = await attachDraftPackageEvidence(migratedAudio.output.copyBytes(), limits,
    "generation", "audio-evidence", "generation.json", 16384);
  const retitledAudio = await replaceDraftScoreTitleAndReissueEvidence(withAudioEvidence.copyBytes(), limits,
    "新しい題名", { generation: "audio-title" }, 16384);
  const retitledView = await inspectNativeOstfpDraft(retitledAudio.output.copyBytes(), limits);
  assert.equal(retitledView.score.title, "新しい題名");
  assert.deepEqual(object(retitledView.readMember("production.json")).audioModel, separated);
  const addSubtitle = await setDraftScoreSubtitleAndReissueEvidence(retitledAudio.output.copyBytes(), limits,
    "副題", { generation: "audio-subtitle" }, 16384);
  const emptySubtitle = await setDraftScoreSubtitleAndReissueEvidence(addSubtitle.output.copyBytes(), limits,
    "", { generation: "audio-empty-subtitle" }, 16384);
  const emptyView = await inspectNativeOstfpDraft(emptySubtitle.output.copyBytes(), limits);
  assert.equal(object(emptyView.score.original).song.subtitle, "");
  const clearSubtitle = await setDraftScoreSubtitleAndReissueEvidence(emptySubtitle.output.copyBytes(), limits,
    null, { generation: "audio-no-subtitle" }, 16384);
  const clearedView = await inspectNativeOstfpDraft(clearSubtitle.output.copyBytes(), limits);
  assert.deepEqual(clearedView.score.original.copyBytes(), retitledView.score.original.copyBytes());
  assert.deepEqual(clearedView.readMember("production.json").copyBytes(), retitledView.readMember("production.json").copyBytes());
  assert.deepEqual(clearedView.readMember(clearedView.history.entries[0].path).copyBytes(), legacy);
  assert.deepEqual(clearedView.resolveResource("production.json", "productionAsset", asset.id).copyBytes(), wave.copyBytes());
  difference.renders[0].id = "migration-render-1";
  difference.renders[0].determinism = "same-engine-asserted";
  const legacyRender = await make(difference, true, deltaRegions, [], true);
  const renderWithOpaqueHostData = await make(difference, true, deltaRegions, [], true, {
    hostExtensions: [{ namespace: "org.example.review", version: "1.0", data: { mode: "fixture" } }],
  });
  const opaqueRenderSource = await inspectOstfpMigrationSource(renderWithOpaqueHostData, limits);
  const opaqueRenderPlan = planNativeOstfpMigration(opaqueRenderSource, { reissueAudioRenders: true });
  assert.equal(opaqueRenderPlan.eligible, false);
  assert.ok(opaqueRenderPlan.blockers.some(entry =>
    entry.code === "draft-production-review-required" && entry.path === "production.json"));
  assert.deepEqual(opaqueRenderPlan.original.copyBytes(), renderWithOpaqueHostData);
  const baselineAudit = await validateOstfpAudioModel(legacyRender, limits);
  assert.equal(baselineAudit.scope, "ostfp-5.4-audio-model");
  assert.deepEqual(baselineAudit.diagnostics, []);
  const expandedInputs = structuredClone(difference);
  expandedInputs.sources.push({ ...expandedInputs.sources[0], id: "additional-input" });
  expandedInputs.renders[0].inputs.push({ sourceId: "additional-input", assetSha256: asset.sha256 });
  const expandedArchive = await make(expandedInputs, true, deltaRegions, [], true);
  assert.deepEqual((await validateOstfpAudioModel(expandedArchive, limits)).diagnostics, []);
  expandedInputs.renders[0].inputs[1].assetSha256 = "0".repeat(64);
  const invalidPin = await validateOstfpAudioModel(await make(expandedInputs, true, deltaRegions, [], true), limits);
  assert.equal(invalidPin.diagnostics[0]?.code, "SDK.STALE_ARTIFACT");
  assert.equal(invalidPin.diagnostics[0]?.pointer, "/audioModel/renders/0/inputs/1/assetSha256");
  const displaced = deltaRegions.map(region => region.id === "output" ? { ...region, startTick: 1 } : region);
  const subsetArchive = await make(difference, true, displaced, [], true);
  const subsetAudit = await validateOstfpAudioModel(subsetArchive, limits);
  assert.equal(subsetAudit.diagnostics[0]?.code, "SDK.UNSUPPORTED_FORMAT");
  assert.equal(subsetAudit.diagnostics[0]?.pointer, "/audioModel/renders/0/outputAudioRegionIds");
  const legacyRenderSource = await inspectOstfpMigrationSource(legacyRender, limits);
  const renderReview = planNativeOstfpMigration(legacyRenderSource);
  assert.ok(renderReview.blockers.some(item => item.code === "draft-production-review-required"));
  const legacyProduction = legacyRenderSource.inspection.readMember("production.json");
  const extractedRender = await sdk.extractOstfpMigrationReviewCompanions(legacyRender, limits, legacyProduction.byteLength);
  assert.deepEqual(extractedRender.original.copyBytes(), legacyRender);
  assert.equal(extractedRender.entries.length, 1);
  assert.equal(extractedRender.entries[0].blocker.code, "draft-production-review-required");
  assert.equal(extractedRender.entries[0].blocker.path, "production.json");
  assert.deepEqual(extractedRender.entries[0].bytes.copyBytes(), legacyProduction.copyBytes());
  await assert.rejects(sdk.extractOstfpMigrationReviewCompanions(legacyRender, limits, legacyProduction.byteLength - 1),
    errorCode("SDK.RESOURCE_LIMIT"));
  if (process.env.OSTF_TEST_PYTHON) {
    const pythonSource = process.env.OSTF_TEST_INSTALLED_PYTHON ??
      fileURLToPath(new URL("../../python/src", import.meta.url));
    const result = spawnSync(process.env.OSTF_TEST_PYTHON, ["-I", "-c", `
import json, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, SdkError, extract_ostfp_migration_review_companions, inspect_ostfp_migration_source
max_archive, max_expanded, max_members = json.loads(sys.argv[2])
limits = OstfpLimits(max_archive_bytes=max_archive, max_expanded_bytes=max_expanded, max_members=max_members)
archive = sys.stdin.buffer.read()
production = inspect_ostfp_migration_source(archive, limits).inspection.read_member("production.json").copy_bytes()
extracted = extract_ostfp_migration_review_companions(archive, limits, len(production))
entry, = extracted.entries
assert entry.blocker.code == "draft-production-review-required" and entry.blocker.path == "production.json"
assert entry.bytes.copy_bytes() == production and extracted.original.copy_bytes() == archive
try:
    extract_ostfp_migration_review_companions(archive, limits, len(production) - 1)
except SdkError as error:
    assert error.diagnostic.code == "SDK.RESOURCE_LIMIT"
else:
    raise AssertionError("Too-small review extraction limit was accepted")
`, pythonSource, JSON.stringify([limits.maxArchiveBytes, limits.maxExpandedBytes, limits.maxMembers])],
    { input: legacyRender, encoding: "utf8", timeout: 30000 });
    assert.equal(result.status, 0, result.error?.message ?? result.stderr);
  }
  const options = { reissueAudioRenders: true };
  assert.equal(planNativeOstfpMigration(legacyRenderSource, options).eligible, true);
  const migratedRender = await migrateOstfpToNativeDraft(legacyRender, limits, options);
  await assert.rejects(migrateDraftOstfpToCandidate(migratedRender.output.copyBytes(), limits),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /stored Audio Model renders/u.test(error.message));
  const candidateRender = await migrateDraftOstfpToCandidate(migratedRender.output.copyBytes(), limits, options);
  const candidateRecord = object(candidateRender.inspection.readMember("production.json")).audioModel.renders[0];
  assert.equal(candidateRecord.determinism, "stored-output-only");
  const candidateLink = candidateRecord.extensions["org.ostf.render-candidate-migration"].data;
  const candidateHistory = candidateRender.inspection.history.entries.find(row => row.id === candidateLink.sourceHistoryId);
  assert.deepEqual(candidateRender.inspection.readMember(candidateHistory.path).copyBytes(), migratedRender.output.copyBytes());
  assert.deepEqual(candidateRender.inspection.resolveResource("production.json", "productionAsset", asset.id).copyBytes(),
    wave.copyBytes());
  const verifiedCandidate = await verifyCandidateAudioRenderMigration(candidateRender.output.copyBytes(), limits, candidateHistory.id, limits);
  assert.deepEqual(verifiedCandidate.outputIdentity, candidateRender.outputIdentity);
  await assert.rejects(verifyCandidateAudioRenderMigration(candidateRender.output.copyBytes(), limits, candidateHistory.id,
    { ...limits, maxArchiveBytes: migratedRender.output.byteLength - 1 }),
  error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
  const candidateView = candidateRender.inspection;
  const editedManifest = { ...object(candidateView.readMember("manifest.json")), title: "Changed after migration" };
  const reserved = new Set(["mimetype", "manifest.json", candidateView.scorePath]);
  const editedArchive = writeStoredOstfp(candidateView.scorePath, candidateView.readMember("mimetype"),
    ByteSequence.capture(Buffer.from(JSON.stringify(editedManifest)), limits.maxExpandedBytes), candidateView.score.original,
    candidateView.memberPaths.filter(path => !reserved.has(path)).map(path => [path, candidateView.readMember(path)]), limits);
  await assert.rejects(verifyCandidateAudioRenderMigration(editedArchive.copyBytes(), limits, candidateHistory.id, limits),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
  await assert.rejects(projectCandidateOstfpToBaseline(editedArchive.copyBytes(), limits),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
  const renderWithGeneration = await attachDraftPackageEvidence(migratedRender.output.copyBytes(), limits,
    "generation", "render-context", "generation.json", limits.maxExpandedBytes);
  const renderWithEvidence = await attachDraftPackageEvidence(renderWithGeneration.copyBytes(), limits,
    "reproducibility", "render-claim", "claim.json", limits.maxExpandedBytes);
  const combinedCandidate = await migrateDraftOstfpToCandidate(renderWithEvidence.copyBytes(), limits, options);
  const combinedHistory = combinedCandidate.inspection.history.entries;
  assert.equal(combinedHistory.length, migratedRender.inspection.history.entries.length + 1);
  const combinedSource = combinedHistory.find(row => row.id === candidateHistory.id);
  assert.deepEqual(combinedCandidate.inspection.readMember(combinedSource.path).copyBytes(), renderWithEvidence.copyBytes());
  const combinedClaim = object(combinedCandidate.inspection.readMember("claim.json"));
  assert.equal(combinedClaim.assertion, "unknown");
  assert.ok(combinedClaim.subject.history.some(row => row.id === combinedSource.id));
  assert.ok(combinedClaim.subject.documents.every(row => row.family !== combinedClaim.profile));
  const combinedReplay = await verifyCandidateAudioRenderMigration(combinedCandidate.output.copyBytes(), limits, combinedSource.id, limits);
  assert.deepEqual(combinedReplay.outputIdentity, combinedCandidate.outputIdentity);
  const evidenceCap = combinedCandidate.inspection.readMember("generation.json").byteLength +
    combinedCandidate.inspection.readMember("claim.json").byteLength;
  const baselineCandidate = await projectCandidateOstfpToBaseline(combinedCandidate.output.copyBytes(), limits,
    { maxArchivedEvidenceBytes: evidenceCap });
  const baselineRender = object(baselineCandidate.inspection.readMember("production.json")).audioModel.renders[0];
  assert.equal(baselineRender.determinism, "stored-output-only");
  assert.deepEqual(baselineRender.extensions["org.ostf.render-baseline-projection"].data.sourceArchive, combinedCandidate.outputIdentity);
  assert.deepEqual(baselineCandidate.inspection.resolveResource("production.json", "productionAsset", asset.id).copyBytes(), wave.copyBytes());
  assert.equal(baselineCandidate.archivedEvidence.extractedBytes, evidenceCap);
  const replayOptions = { candidateSource: true, maxArchivedEvidenceBytes: evidenceCap };
  const verifiedBaseline = await verifyBaselineAudioRenderProjection(baselineCandidate.output.copyBytes(), limits,
    baselineRender.id, combinedCandidate.output.copyBytes(), limits, replayOptions);
  const auditedBaseline = await validateBaselineAudioRenderProjections(baselineCandidate.output.copyBytes(), limits,
    combinedCandidate.output.copyBytes(), limits, replayOptions);
  assert.deepEqual(auditedBaseline.verified, [verifiedBaseline]);
  assert.deepEqual(auditedBaseline.diagnostics, []);
  if (process.env.OSTF_TEST_PYTHON) {
    const result = spawnSync(process.env.OSTF_TEST_PYTHON, ["-I", "-c", `
import sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import OstfpLimits, migrate_draft_ostfp_to_candidate, project_candidate_ostfp_to_baseline, verify_candidate_audio_render_migration
from ostf_sdk import validate_baseline_audio_render_projections, verify_baseline_audio_render_projection
limits = OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
result = migrate_draft_ostfp_to_candidate(sys.stdin.buffer.read(), limits, reissue_audio_renders=True)
verified = verify_candidate_audio_render_migration(result.output.copy_bytes(), limits, sys.argv[2], limits)
assert verified.output_identity == result.output_identity
print(verified.output_identity.sha256)
baseline = project_candidate_ostfp_to_baseline(result.output.copy_bytes(), limits,
    max_archived_evidence_bytes=int(sys.argv[3]))
verified_baseline = verify_baseline_audio_render_projection(baseline.output.copy_bytes(), limits, sys.argv[4],
    result.output.copy_bytes(), limits, candidate_source=True, max_archived_evidence_bytes=int(sys.argv[3]))
audited = validate_baseline_audio_render_projections(baseline.output.copy_bytes(), limits,
    result.output.copy_bytes(), limits, candidate_source=True, max_archived_evidence_bytes=int(sys.argv[3]))
assert audited.verified == (verified_baseline,)
assert audited.diagnostics == ()
print(baseline.output_identity.sha256)
`, fileURLToPath(new URL("../../python/src", import.meta.url)), combinedSource.id, String(evidenceCap), baselineRender.id],
    { input: Buffer.from(renderWithEvidence.copyBytes()), encoding: "utf8" });
    if (result.error) throw result.error;
    assert.equal(result.status, 0, result.stderr);
    assert.deepEqual(result.stdout.trim().split(/\r?\n/u), [combinedCandidate.outputIdentity.sha256, baselineCandidate.outputIdentity.sha256]);
  }
  const historical = await inspectDraftHistoryProject(migratedRender.inspection, "source", limits);
  assert.deepEqual(historical.project.original.copyBytes(), legacyRender);
  const oldRender = object(historical.project.inspection.readMember("production.json")).audioModel.renders[0];
  const newProduction = object(migratedRender.inspection.readMember("production.json"));
  assert.deepEqual(newProduction.audioModel.renders[0], { ...oldRender, id: "migration-render-2",
    scoreSha256: newProduction.score.sha256, determinism: "stored-output-only",
    extensions: { "org.ostf.render-migration": { version: "1.0.0", data: {
      sourceHistoryId: "source", productionPath: "production.json", renderId: oldRender.id, scoreSha256: oldRender.scoreSha256,
    } } } });
  assert.notEqual(oldRender.scoreSha256, newProduction.score.sha256);
  assert.deepEqual(migratedRender.inspection.resolveResource("production.json", "productionAsset", outputAsset.id).copyBytes(), outputBytes);
  const verified = await verifyDraftAudioRenderMigration(migratedRender.inspection, "migration-render-2", limits);
  assert.equal(verified.originalRenderId, oldRender.id);
  assert.deepEqual(verified.outputIdentity, await outputWave.identify());
  assert.deepEqual(verified.historyIdentity, await historical.project.original.identify());
  const cliDir = await mkdtemp(join(tmpdir(), "ostf-render-migration-"));
  const cliSource = join(cliDir, "legacy.ostfp"), cliOutput = join(cliDir, "draft.ostfp");
  const cliCandidate = join(cliDir, "candidate.ostfp");
  const cliCommand = installedSdk ? [join(installedSdk, "bin", "ostf-convert.mjs")]
    : process.features.typescript === "transform"
    ? ["--experimental-transform-types", fileURLToPath(new URL("../../../tools/check_typescript_sdk_source.mjs", import.meta.url)), "--converter"]
    : [fileURLToPath(new URL("../bin/ostf-convert.mjs", import.meta.url))];
  const runCli = (...args) => spawnSync(process.execPath, [...cliCommand, ...args], { encoding: "utf8" });
  try {
    await writeFile(cliSource, legacyRender);
    const refused = runCli("plan-migration", cliSource);
    assert.equal(refused.status, 1);
    assert.ok(JSON.parse(refused.stdout).blockers.some(row => row.code === "draft-production-review-required"));
    const plan = runCli("plan-migration", cliSource, "--reissue-audio-renders");
    assert.equal(plan.status, 0, plan.stderr);
    assert.equal(JSON.parse(plan.stdout).reissueAudioRenders, true);
    const written = runCli("migrate-draft", cliSource, cliOutput, "--reissue-audio-renders");
    assert.equal(written.status, 0, written.stderr);
    assert.deepEqual(JSON.parse(written.stdout).identity, migratedRender.outputIdentity);
    assert.deepEqual(new Uint8Array(await readFile(cliOutput)), migratedRender.output.copyBytes());
    const audited = runCli("verify-render-migrations", cliOutput);
    assert.equal(audited.status, 0, audited.stderr);
    assert.deepEqual(JSON.parse(audited.stdout), { reportVersion: 1, operation: "verify-render-migrations",
      status: "verified", verified: [verified], diagnostics: [] });
    assert.deepEqual(new Uint8Array(await readFile(cliOutput)), migratedRender.output.copyBytes());
    const fixedWithoutMigrationRender = await migrateOstfpToNativeDraft(fixed, limits);
    await writeFile(cliOutput, fixedWithoutMigrationRender.output.copyBytes());
    const absent = runCli("verify-render-migrations", cliOutput);
    assert.equal(absent.status, 1, absent.stderr);
    assert.deepEqual(JSON.parse(absent.stdout), { reportVersion: 1, operation: "verify-render-migrations",
      status: "absent", verified: [], diagnostics: [] });
    assert.equal(runCli("plan-migration", cliSource, "--reissue-audio-renders", "--reissue-audio-renders").status, 2);
    await writeFile(cliOutput, renderWithEvidence.copyBytes());
    const candidateCommands = [process.env.OSTF_TEST_INSTALLED_NPM
      ? (...args) => spawnSync(process.execPath, [join(process.env.OSTF_TEST_INSTALLED_NPM, "bin", "ostf-convert.mjs"), ...args],
        { encoding: "utf8" })
      : runCli];
    if (process.env.OSTF_TEST_PYTHON) {
      const installedPython = process.env.OSTF_TEST_INSTALLED_PYTHON;
      const entry = installedPython
        ? "import importlib.metadata as m, sys; sys.path.insert(0, sys.argv.pop(1)); entry = next(e for e in m.distribution('ostf-sdk-development').entry_points if e.group == 'console_scripts' and e.name == 'ostf-convert'); sys.exit(entry.load()(sys.argv[1:]))"
        : "import sys; sys.path.insert(0, sys.argv.pop(1)); from ostf_sdk.convert_cli import main; sys.exit(main(sys.argv[1:]))";
      candidateCommands.push((...args) => spawnSync(process.env.OSTF_TEST_PYTHON, ["-I", "-c",
        entry, installedPython ?? fileURLToPath(new URL("../../python/src", import.meta.url)), ...args], { encoding: "utf8" }));
    }
    const productionReviewOutput = join(cliDir, "production-review.json");
    const productionReviewReport = { reportVersion: 1, operation: "extract-migration-review",
      path: "production.json", code: "draft-production-review-required",
      sourceIdentity: await extractedRender.original.identify(), identity: await legacyProduction.identify() };
    for (const run of candidateCommands) {
      const args = ["extract-migration-review", cliSource, "production.json", productionReviewOutput];
      try {
        const review = run(...args);
        assert.equal(review.status, 0, review.stderr);
        assert.deepEqual(JSON.parse(review.stdout), productionReviewReport);
        const repeated = run(...args);
        assert.equal(repeated.status, 1);
        assert.match(repeated.stderr, /^CLI\.OUTPUT_EXISTS:/u);
        assert.deepEqual(new Uint8Array(await readFile(productionReviewOutput)), legacyProduction.copyBytes());
        assert.deepEqual(new Uint8Array(await readFile(cliSource)), legacyRender);
        await unlink(productionReviewOutput);
        const nonReview = run("extract-migration-review", cliSource, "score.json", productionReviewOutput);
        assert.equal(nonReview.status, 1);
        assert.match(nonReview.stderr, /^SDK\.UNRESOLVED_RESOURCE:/u);
        await assert.rejects(readFile(productionReviewOutput), { code: "ENOENT" });
      } finally {
        await unlink(productionReviewOutput).catch(error => { if (error.code !== "ENOENT") throw error; });
      }
    }
    await writeFile(cliSource, renderWithOpaqueHostData);
    const blockedDraftOutput = join(cliDir, "blocked-render.ostfp");
    for (const run of candidateCommands) {
      const plan = run("plan-migration", cliSource, "--reissue-audio-renders");
      assert.equal(plan.status, 1, plan.stderr);
      const report = JSON.parse(plan.stdout);
      assert.equal(report.reissueAudioRenders, true);
      assert.ok(report.blockers.some(entry =>
        entry.code === "draft-production-review-required" && entry.path === "production.json"));
      const blocked = run("migrate-draft", cliSource, blockedDraftOutput, "--reissue-audio-renders");
      assert.equal(blocked.status, 1);
      const blockedReport = JSON.parse(blocked.stdout);
      assert.equal(blockedReport.eligible, false);
      assert.deepEqual(blockedReport.blockers, report.blockers);
      await assert.rejects(readFile(blockedDraftOutput), { code: "ENOENT" });
      const existingOutput = Buffer.from("existing output");
      await writeFile(blockedDraftOutput, existingOutput);
      try {
        const blockedWithExistingOutput = run("migrate-draft", cliSource, blockedDraftOutput, "--reissue-audio-renders");
        assert.equal(blockedWithExistingOutput.status, 1);
        assert.deepEqual(await readFile(blockedDraftOutput), existingOutput);
      } finally {
        await unlink(blockedDraftOutput);
      }
      assert.deepEqual(new Uint8Array(await readFile(cliSource)), renderWithOpaqueHostData);
    }
    await writeFile(cliSource, baselineCandidate.output.copyBytes());
    const projectionCommand = "verify-candidate-render-projection";
    const refusedOutput = join(cliDir, "refused-subtitle.ostfp");
    for (const run of candidateCommands) {
      const conversion = run("migrate-candidate", cliOutput, cliCandidate, "--reissue-audio-renders");
      assert.equal(conversion.status, 0, conversion.stderr);
      assert.deepEqual(JSON.parse(conversion.stdout).identity, combinedCandidate.outputIdentity);
      const replay = run("verify-candidate-render", cliCandidate, combinedSource.id);
      assert.equal(replay.status, 0, replay.stderr);
      assert.deepEqual(JSON.parse(replay.stdout), { reportVersion: 1, operation: "verify-candidate-render",
        status: "verified", verified: combinedReplay, error: null });
      const checked = run(projectionCommand, cliSource, cliCandidate, "--max-archived-evidence-bytes", String(evidenceCap));
      assert.equal(checked.status, 0, checked.stderr);
      const { draftIdentity, ...record } = verifiedBaseline;
      assert.deepEqual(JSON.parse(checked.stdout), { reportVersion: 1, operation: projectionCommand,
        status: "verified", verified: [{ ...record, sourceIdentity: draftIdentity }], diagnostics: [] });
      await writeFile(cliCandidate, editedArchive.copyBytes());
      const wrongSource = run(projectionCommand, cliSource, cliCandidate, "--max-archived-evidence-bytes", String(evidenceCap));
      assert.equal(wrongSource.status, 1, wrongSource.stderr);
      assert.equal(JSON.parse(wrongSource.stdout).diagnostics[0].code, "SDK.STALE_ARTIFACT");
      const refusedReplay = run("verify-candidate-render", cliCandidate, candidateHistory.id);
      assert.equal(refusedReplay.status, 1, refusedReplay.stderr);
      assert.equal(JSON.parse(refusedReplay.stdout).error.code, "SDK.STALE_ARTIFACT");
      const renderBytes = candidateRender.output.copyBytes();
      await writeFile(cliCandidate, renderBytes);
      try {
        const subtitle = run("set-candidate-score-subtitle", cliCandidate, "Edited Render subtitle", refusedOutput);
        assert.equal(subtitle.status, 1, subtitle.stderr);
        assert.match(subtitle.stderr, /SDK\.UNSUPPORTED_FORMAT.*separate review of stored Audio Model renders/u);
        await assert.rejects(readFile(refusedOutput), { code: "ENOENT" });
        assert.deepEqual(new Uint8Array(await readFile(cliCandidate)), renderBytes);
        const preserved = run("verify-candidate-render", cliCandidate, candidateHistory.id);
        assert.equal(preserved.status, 0, preserved.stderr);
        assert.deepEqual(JSON.parse(preserved.stdout).verified, verifiedCandidate);
      } finally {
        await unlink(refusedOutput).catch(error => { if (error.code !== "ENOENT") throw error; });
      }
      await unlink(cliCandidate);
    }
  } finally {
    for (const file of [cliOutput, cliSource, cliCandidate]) {
      await unlink(file).catch(error => { if (error.code !== "ENOENT") throw error; });
    }
    await rmdir(cliDir);
  }
  const catalogEdit = await replaceDraftPackageTitleAndReissueEvidence(migratedRender.output.copyBytes(), limits, "New catalog title", {}, 16384);
  const catalogView = await inspectNativeOstfpDraft(catalogEdit.output.copyBytes(), limits);
  assert.equal(object(catalogView.readMember("manifest.json")).title, "New catalog title");
  assert.deepEqual(catalogView.score.original.copyBytes(), migratedRender.inspection.score.original.copyBytes());
  assert.deepEqual(await verifyDraftAudioRenderMigration(catalogView, "migration-render-2", limits), verified);
  await assert.rejects(replaceDraftScoreTitleAndReissueEvidence(migratedRender.output.copyBytes(), limits, "New score title", {}, 16384),
    /separate review of stored Audio Model renders/);
  await assert.rejects(setDraftScoreSubtitleAndReissueEvidence(migratedRender.output.copyBytes(), limits, "Subtitle", {}, 16384),
    /separate review of stored Audio Model renders/);
  const scoreEdit = await replaceDraftScoreTitleAndReissueEvidence(migratedRender.output.copyBytes(), limits, "Edited render title", {},
    16384, { reissueAudioRenders: true });
  const scoreEditView = await inspectNativeOstfpDraft(scoreEdit.output.copyBytes(), limits);
  const priorSnapshot = await inspectDraftHistorySnapshot(scoreEditView, scoreEdit.renderHistoryId, limits);
  assert.deepEqual(priorSnapshot.project.original.copyBytes(), migratedRender.output.copyBytes());
  assert.deepEqual(verified, await verifyDraftAudioRenderMigration(priorSnapshot.project, "migration-render-2", limits));
  assert.equal(scoreEditView.history.sourceHistoryId, "source");
  assert.equal(scoreEditView.score.title, "Edited render title");
  const scoreEditedRender = object(scoreEditView.readMember("production.json")).audioModel.renders[0];
  assert.notEqual(scoreEditedRender.id, "migration-render-2");
  assert.equal(scoreEditedRender.determinism, "stored-output-only");
  assert.equal(scoreEditedRender.scoreSha256, (await scoreEditView.score.original.identify()).sha256);
  assert.deepEqual(scoreEditedRender.extensions["org.ostf.render-score-edit"].data, {
    sourceHistoryId: scoreEdit.renderHistoryId, productionPath: "production.json", renderId: "migration-render-2",
    scoreSha256: newProduction.audioModel.renders[0].scoreSha256, field: "title",
  });
  assert.deepEqual(scoreEditView.resolveResource("production.json", "productionAsset", outputAsset.id).copyBytes(), outputBytes);
  const verifiedScoreEdit = await verifyDraftAudioRenderScoreEdit(scoreEditView, scoreEditedRender.id, limits);
  assert.equal(verifiedScoreEdit.originalRenderId, "migration-render-2");
  assert.deepEqual(verifiedScoreEdit.historyIdentity, await migratedRender.output.identify());
  assert.deepEqual(verifiedScoreEdit.outputIdentity, await outputWave.identify());
  const renderedBaseline = await projectDraftOstfpToBaseline(scoreEdit.output.copyBytes(), limits);
  const projectedRender = object(renderedBaseline.inspection.readMember("production.json")).audioModel.renders[0];
  const sourceRender = object(scoreEditView.readMember("production.json")).audioModel.renders[0];
  assert.notEqual(projectedRender.id, sourceRender.id);
  assert.equal(projectedRender.determinism, "stored-output-only");
  assert.equal(projectedRender.scoreSha256, (await renderedBaseline.inspection.score.original.identify()).sha256);
  assert.deepEqual(projectedRender.extensions, { "org.ostf.render-baseline-projection": { version: "1.0.0", data: {
    sourceArchive: renderedBaseline.originalIdentity, productionPath: "production.json",
    renderId: sourceRender.id, scoreSha256: sourceRender.scoreSha256,
  } } });
  assert.deepEqual((await validateOstfpAudioModel(renderedBaseline.output.copyBytes(), limits)).diagnostics, []);
  assert.deepEqual(renderedBaseline.inspection.resolveResource("production.json", "productionAsset", outputAsset.id).copyBytes(),
    scoreEditView.resolveResource("production.json", "productionAsset", outputAsset.id).copyBytes());
  const checkedProjection = await verifyBaselineAudioRenderProjection(renderedBaseline.output.copyBytes(), limits,
    projectedRender.id, scoreEdit.output.copyBytes(), limits);
  assert.equal(checkedProjection.sourceRenderId, sourceRender.id);
  assert.deepEqual(checkedProjection.baselineIdentity, renderedBaseline.outputIdentity);
  await assert.rejects(verifyBaselineAudioRenderProjection(renderedBaseline.output.copyBytes(), limits,
    projectedRender.id, migratedRender.output.copyBytes(), limits),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT" && error.pointer.endsWith("/data/sourceArchive"));
  const projectedView = renderedBaseline.inspection;
  const fixedMembers = new Set(["mimetype", "manifest.json", projectedView.scorePath]);
  const entries = projectedView.memberPaths.filter(path => !fixedMembers.has(path)).reverse()
    .map(path => [path, projectedView.readMember(path)]);
  const repacked = writeStoredOstfp(projectedView.scorePath, projectedView.readMember("mimetype"),
    projectedView.readMember("manifest.json"), projectedView.score.original, entries, limits);
  await verifyBaselineAudioRenderProjection(repacked.copyBytes(), limits, projectedRender.id, scoreEdit.output.copyBytes(), limits);
  const alteredManifest = object(projectedView.readMember("manifest.json"));
  alteredManifest.title = "Changed metadata";
  const alteredProjection = writeStoredOstfp(projectedView.scorePath, projectedView.readMember("mimetype"),
    wrap(JSON.stringify(alteredManifest)), projectedView.score.original, entries, limits);
  await assert.rejects(verifyBaselineAudioRenderProjection(alteredProjection.copyBytes(), limits,
    projectedRender.id, scoreEdit.output.copyBytes(), limits),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT" && error.documentPath === "manifest.json");
  const batch = await validateBaselineAudioRenderProjections(repacked.copyBytes(), limits, scoreEdit.output.copyBytes(), limits);
  assert.deepEqual(batch.diagnostics, []);
  assert.deepEqual(batch.verified.map(item => item.renderId), [projectedRender.id]);
  const twoRenderModel = structuredClone(difference);
  twoRenderModel.renders.push({ ...twoRenderModel.renders[0], id: "second-delta" });
  const twoRenderDraft = await make(twoRenderModel, true, deltaRegions);
  const twoRenderProjection = await projectDraftOstfpToBaseline(twoRenderDraft, limits);
  const twoRenderAudit = await validateBaselineAudioRenderProjections(twoRenderProjection.output.copyBytes(),
    limits, twoRenderDraft, limits);
  assert.deepEqual(twoRenderAudit.diagnostics, []);
  assert.deepEqual(twoRenderAudit.verified.map(item => item.sourceRenderId), twoRenderModel.renders.map(render => render.id));
  const substitutedManifest = object(projectedView.readMember("manifest.json"));
  const renderedAsset = substitutedManifest.assets.find(entry => entry.id === outputAsset.id);
  const substitutedBytes = projectedView.readMember(renderedAsset.path).copyBytes();
  substitutedBytes[substitutedBytes.length - 1] ^= 1;
  const substitutedAsset = ByteSequence.capture(substitutedBytes, limits.maxExpandedBytes);
  renderedAsset.sha256 = (await substitutedAsset.identify()).sha256;
  const substitutedProduction = object(projectedView.readMember("production.json"));
  substitutedProduction.assets.find(entry => entry.id === outputAsset.id).sha256 = renderedAsset.sha256;
  substitutedProduction.audioModel.sources.find(entry => entry.assetId === outputAsset.id).assetSha256 = renderedAsset.sha256;
  const substitutedDocument = wrap(JSON.stringify(substitutedProduction));
  substitutedManifest.documents.find(entry => entry.path === "production.json").sha256 = (await substitutedDocument.identify()).sha256;
  const substituted = writeStoredOstfp(projectedView.scorePath, projectedView.readMember("mimetype"),
    wrap(JSON.stringify(substitutedManifest)), projectedView.score.original,
    entries.map(([path, member]) => [path, path === renderedAsset.path ? substitutedAsset
      : path === "production.json" ? substitutedDocument : member]), limits);
  assert.deepEqual((await validateOstfpAudioModel(substituted.copyBytes(), limits)).diagnostics, []);
  const substitutedAudit = await validateBaselineAudioRenderProjections(substituted.copyBytes(), limits,
    scoreEdit.output.copyBytes(), limits);
  assert.deepEqual(substitutedAudit.verified, []);
  assert.equal(substitutedAudit.diagnostics[0]?.code, "SDK.STALE_ARTIFACT");
  assert.ok([renderedAsset.path, "production.json"].includes(substitutedAudit.diagnostics[0]?.documentPath));
  const withRenderSessionSnapshot = await authorDraftSessionSnapshot(twoRenderDraft, limits,
    { sessionId: "render.session", authorityParticipantId: "host", performancePlanId: "linear", visitId: "first" }, 4096);
  const renderSessionArchive = await attachDraftSessionSnapshot(twoRenderDraft, limits,
    Buffer.from(JSON.stringify(withRenderSessionSnapshot)), 4096, "render.session", "session.json");
  const renderSessionOptions = { participants: [{ participantId: "host", kind: "human", assignedTrackIds: [] }],
    maxDocumentBytes: 4096 };
  const mixedProjection = await projectDraftOstfpToBaseline(renderSessionArchive.copyBytes(), limits,
    { preparedSession: renderSessionOptions });
  const mixedSession = await verifyBaselinePreparedSessionProjection(mixedProjection.output.copyBytes(), limits,
    renderSessionArchive.copyBytes(), limits, renderSessionOptions);
  assert.deepEqual(mixedSession.sessionIdentity, mixedProjection.preparedSession.outputIdentity);
  const mixedAudit = await validateBaselineAudioRenderProjections(mixedProjection.output.copyBytes(), limits,
    renderSessionArchive.copyBytes(), limits);
  assert.deepEqual(mixedAudit.diagnostics, []);
  assert.deepEqual(mixedAudit.verified.map(item => item.sourceRenderId), twoRenderModel.renders.map(render => render.id));
  const withArchivedContext = await attachDraftPackageEvidence(twoRenderDraft, limits,
    "generation", "prior-generation", "prior-generation.json", 16384);
  const archivalOptions = { maxArchivedEvidenceBytes: 16384 };
  const legacyContextBase = await projectDraftOstfpToBaseline(withArchivedContext.copyBytes(), limits, archivalOptions);
  const archivedRenderAudit = await validateBaselineAudioRenderProjections(legacyContextBase.output.copyBytes(), limits,
    withArchivedContext.copyBytes(), limits, archivalOptions);
  assert.deepEqual(archivedRenderAudit.diagnostics, []);
  assert.equal(archivedRenderAudit.verified.length, 2);
  const verifiedArchivedRender = await verifyBaselineAudioRenderProjection(legacyContextBase.output.copyBytes(), limits,
    archivedRenderAudit.verified[0].renderId, withArchivedContext.copyBytes(), limits, archivalOptions);
  assert.equal(verifiedArchivedRender.sourceRenderId, twoRenderModel.renders[0].id);
  const reissuedContext = await attachBaselineGenerationContext(legacyContextBase.output.copyBytes(), limits,
    legacyContextBase.output.copyBytes(), limits, attachInput);
  assert.equal((await validateBaselineActiveGenerationContext(reissuedContext.output.copyBytes(), limits, limits)).status, "match");
  assert.ok(!reissuedContext.inspection.memberPaths.includes("prior-generation.json"));
  assert.deepEqual(legacyContextBase.archivedEvidence.entries[0].bytes.copyBytes(),
    (await inspectNativeOstfpDraft(withArchivedContext.copyBytes(), limits)).readMember("prior-generation.json").copyBytes());
  const scoreAudit = await validateDraftAudioRenderScoreEdits(scoreEdit.output.copyBytes(), limits, limits);
  assert.deepEqual(scoreAudit.verified, [verifiedScoreEdit]);
  assert.deepEqual(scoreAudit.diagnostics, []);
  const scoreAuditLimited = await validateDraftAudioRenderScoreEdits(scoreEdit.output.copyBytes(), limits, { ...limits, maxArchiveBytes: 1 });
  assert.deepEqual(scoreAuditLimited.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
    [["SDK.RESOURCE_LIMIT", "manifest.json", "/history/1"]]);
  const subtitleEdit = await setDraftScoreSubtitleAndReissueEvidence(await deltaPackage(), limits, "Saved audio", {},
    16384, { reissueAudioRenders: true });
  const subtitleView = await inspectNativeOstfpDraft(subtitleEdit.output.copyBytes(), limits);
  assert.equal(subtitleView.history.sourceHistoryId, null);
  assert.equal(object(subtitleView.score.original).song.subtitle, "Saved audio");
  const subtitleRender = object(subtitleView.readMember("production.json")).audioModel.renders[0];
  assert.equal((await verifyDraftAudioRenderScoreEdit(subtitleView, subtitleRender.id, limits)).originalRenderId, difference.renders[0].id);
  await assert.rejects(inspectDraftHistorySnapshot(subtitleView, subtitleEdit.renderHistoryId,
    { ...limits, maxArchiveBytes: 1 }), errorCode("SDK.RESOURCE_LIMIT"));
  const audit = await validateDraftAudioRenderMigrations(migratedRender.output.copyBytes(), limits, limits);
  assert.deepEqual(audit.verified, [verified]);
  assert.deepEqual(audit.diagnostics, []);
  const historyLimit = { ...limits, maxArchiveBytes: legacyRender.byteLength - 1 };
  await assert.rejects(verifyDraftAudioRenderMigration(migratedRender.inspection, "migration-render-2",
    historyLimit), errorCode("SDK.RESOURCE_LIMIT"));
  const limitedAudit = await validateDraftAudioRenderMigrations(migratedRender.output.copyBytes(), limits, historyLimit);
  assert.deepEqual(limitedAudit.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
    [["SDK.RESOURCE_LIMIT", "manifest.json", "/history/0"]]);
  const repackMigrated = async (editProduction, editManifest, view = migratedRender.inspection, editScore) => {
    let production = view.readMember("production.json");
    let score = view.score.original;
    if (editScore) {
      const value = object(score);
      editScore(value);
      score = wrap(JSON.stringify(value));
    }
    const scoreSha = (await score.identify()).sha256;
    if (editProduction || editScore) {
      const value = object(production);
      if (editScore) {
        value.score.sha256 = scoreSha;
        value.audioModel.renders.forEach(render => { render.scoreSha256 = scoreSha; });
      }
      editProduction?.(value);
      production = wrap(JSON.stringify(value));
    }
    const manifest = object(view.readMember("manifest.json"));
    manifest.documents.find(item => item.role === "productionSession").sha256 = (await production.identify()).sha256;
    manifest.score.sha256 = scoreSha;
    editManifest?.(manifest);
    const entries = view.memberPaths.filter(path => !["mimetype", "manifest.json", view.scorePath].includes(path))
      .map(path => [path, path === "production.json" ? production : view.readMember(path)]);
    const archive = writeStoredOstfp(view.scorePath, view.readMember("mimetype"), wrap(JSON.stringify(manifest)), score, entries, limits);
    return inspectNativeOstfpDraft(archive.copyBytes(), limits);
  };
  const twoFields = await repackMigrated(undefined, undefined, scoreEditView, value => {
    value.song.subtitle = "Unrecorded edit";
  });
  const twoFieldsAudit = await validateDraftAudioRenderScoreEdits(twoFields.original.copyBytes(), limits, limits);
  assert.deepEqual(twoFieldsAudit.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
    [["SDK.STALE_ARTIFACT", "score.json", ""]]);
  const fakeOldId = await repackMigrated(value => {
    value.audioModel.renders[0].extensions["org.ostf.render-score-edit"].data.renderId = "another-render";
  }, undefined, scoreEditView);
  const fakeOldIdAudit = await validateDraftAudioRenderScoreEdits(fakeOldId.original.copyBytes(), limits, limits);
  assert.deepEqual(fakeOldIdAudit.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
    [["SDK.STALE_ARTIFACT", "production.json", ""]]);
  const chainZipLimits = { ...limits, maxArchiveBytes: 8000000, maxExpandedBytes: 8000000 };
  const twiceEdited = await setDraftScoreSubtitleAndReissueEvidence(scoreEdit.output.copyBytes(), chainZipLimits, "Second edit", {}, 16384,
    { reissueAudioRenders: true });
  const chainView = await inspectNativeOstfpDraft(twiceEdited.output.copyBytes(), chainZipLimits);
  const chainRender = object(chainView.readMember("production.json")).audioModel.renders[0];
  const chainLimits = { historyLimits: chainZipLimits, maxHops: 3, maxTotalArchiveBytes: 16000000, maxTotalExpandedBytes: 16000000 };
  const chain = await inspectDraftAudioRenderProvenance(chainView, chainRender.id, chainLimits);
  assert.equal(chain.status, "baseline");
  assert.equal(chain.renderId, oldRender.id);
  assert.deepEqual(chain.hops.map(item => item.kind), ["score-edit", "score-edit", "migration"]);
  assert.equal(chain.historyArchiveBytes, scoreEdit.output.byteLength + migratedRender.output.byteLength + legacyRender.byteLength);
  const hopLimited = await inspectDraftAudioRenderProvenance(chainView, chainRender.id, { ...chainLimits, maxHops: 1 });
  assert.equal(hopLimited.status, "incomplete");
  assert.equal(hopLimited.diagnostic.hopIndex, 1);
  const traceDir = await mkdtemp(join(tmpdir(), "ostf-render-trace-"));
  const traceSource = join(traceDir, "trace.ostfp");
  try {
    await writeFile(traceSource, chainView.original.copyBytes());
    const traced = runCli("trace-render", traceSource, chainRender.id);
    assert.equal(traced.status, 0, traced.stderr);
    assert.deepEqual(JSON.parse(traced.stdout), { reportVersion: 1, operation: "trace-render", ...chain });
    const truncated = runCli("trace-render", traceSource, chainRender.id, "--max-hops", "1");
    assert.equal(truncated.status, 1, truncated.stderr);
    assert.deepEqual(JSON.parse(truncated.stdout), { reportVersion: 1, operation: "trace-render", ...hopLimited });
    assert.equal(runCli("trace-render", traceSource, chainRender.id, "--max-hops", "-1").status, 2);
    assert.deepEqual(new Uint8Array(await readFile(traceSource)), chainView.original.copyBytes());
    await writeFile(traceSource, subtitleView.original.copyBytes());
    const unlinked = runCli("trace-render", traceSource, subtitleRender.id);
    assert.equal(unlinked.status, 1, unlinked.stderr);
    assert.equal(JSON.parse(unlinked.stdout).status, "unlinked");
  } finally {
    await unlink(traceSource);
    await rmdir(traceDir);
  }
  const byteLimited = await inspectDraftAudioRenderProvenance(chainView, chainRender.id,
    { ...chainLimits, maxTotalArchiveBytes: scoreEdit.output.byteLength + migratedRender.output.byteLength - 1 });
  assert.equal(byteLimited.hops.length, 1);
  assert.equal(byteLimited.diagnostic.code, "SDK.RESOURCE_LIMIT");
  const expandedLimited = await inspectDraftAudioRenderProvenance(chainView, chainRender.id,
    { ...chainLimits, maxTotalExpandedBytes: hopLimited.historyExpandedBytes });
  assert.equal(expandedLimited.hops.length, 1);
  assert.equal(expandedLimited.diagnostic.code, "SDK.RESOURCE_LIMIT");
  assert.equal((await inspectDraftAudioRenderProvenance(subtitleView, subtitleRender.id, chainLimits)).status, "unlinked");
  const editedOverFake = await setDraftScoreSubtitleAndReissueEvidence(fakeOldId.original.copyBytes(), chainZipLimits, "Edit over stale evidence", {},
    16384, { reissueAudioRenders: true });
  const editedOverFakeView = await inspectNativeOstfpDraft(editedOverFake.output.copyBytes(), chainZipLimits);
  const editedOverFakeId = object(editedOverFakeView.readMember("production.json")).audioModel.renders[0].id;
  const failedChain = await inspectDraftAudioRenderProvenance(editedOverFakeView, editedOverFakeId, chainLimits);
  assert.equal(failedChain.status, "incomplete");
  assert.equal(failedChain.hops.length, 1);
  assert.equal(failedChain.diagnostic.hopIndex, 1);
  assert.equal(failedChain.diagnostic.documentPath, "production.json");
  assert.equal(failedChain.diagnostic.code, "SDK.STALE_ARTIFACT");
  const wrongHistory = await repackMigrated(value => {
    value.audioModel.renders[0].extensions["org.ostf.render-migration"].data.sourceHistoryId = "another";
  });
  await assert.rejects(verifyDraftAudioRenderMigration(wrongHistory, "migration-render-2", limits), errorCode("SDK.INVALID_MANIFEST"));
  const wrongHistoryAudit = await validateDraftAudioRenderMigrations(wrongHistory.original.copyBytes(), limits, limits);
  assert.deepEqual(wrongHistoryAudit.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
    [["SDK.INVALID_MANIFEST", "production.json", "/audioModel/renders/0/extensions/org.ostf.render-migration/data/sourceHistoryId"]]);
  const altered = await repackMigrated(value => { value.audioModel.renders[0].notes = "Unrelated to the historical record"; });
  await assert.rejects(verifyDraftAudioRenderMigration(altered, "migration-render-2", limits), errorCode("SDK.STALE_ARTIFACT"));
  const alteredAudit = await validateDraftAudioRenderMigrations(altered.original.copyBytes(), limits, limits);
  assert.deepEqual(alteredAudit.verified, []);
  assert.deepEqual(alteredAudit.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
    [["SDK.STALE_ARTIFACT", "production.json", ""]]);
  const unbound = await repackMigrated(undefined, manifest => {
    manifest.bindings = manifest.bindings.filter(binding => binding.resourceId !== configAsset.id);
  });
  const unboundAudit = await validateDraftAudioRenderMigrations(unbound.original.copyBytes(), limits, limits);
  assert.deepEqual(unboundAudit.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]),
    [["SDK.STALE_ARTIFACT", "manifest.json", "/bindings"]]);
  const staleRender = await make(difference, true, deltaRegions, [], true, { audioModel: difference });
  const staleAudit = await validateOstfpAudioModel(staleRender, limits);
  assert.equal(staleAudit.diagnostics[0]?.code, "SDK.STALE_ARTIFACT");
  await inspectOstfp(staleRender, limits);
  assert.equal(planNativeOstfpMigration(await inspectOstfpMigrationSource(staleRender, limits), options).eligible, false);
});

test("draft Notation part ownership and Interchange source byte bindings", async () => {
  const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
  const wrap = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
  const asset = wrap("fixture source");
  const { sha256, byteLength } = await asset.identify();
  const scoreValue = { ...core, version: "6.0.0-draft.1", resources: [{ id: "source", kind: "other", uri: "urn:example:source", sha256 }],
    notation: { profileVersion: "1.0.0", id: "notation", parts: [{ id: "p", name: "Part", order: 0 }, { id: "other", name: "Other", order: 1 }],
      staves: [{ id: "st", partId: "p", number: 1, kind: "standard" }], voices: [{ id: "v", partId: "p", defaultStaffId: "st" }],
      measures: [{ id: "m", partId: "p", order: 0, label: "1", durationQuarter: { numerator: 4, denominator: 1 } }],
      events: [{ id: "written", kind: "rest", partId: "p", staffId: "st", voiceId: "v", measureId: "m",
        offsetQuarter: { numerator: 11, denominator: 3 }, durationQuarter: { numerator: 1, denominator: 3 } }],
      marks: [{ id: "mark", kind: "words", code: "text", anchor: { measureId: "m", offsetQuarter: { numerator: 4, denominator: 1 } } }] },
    interchange: { profileVersion: "1.0.0", id: "interchange", sources: [{ id: "import", resourceId: "source", format: "musicxml",
      sha256, mediaType: "application/xml", importMethod: "attached", originalPreserved: true }],
      bindings: [{ id: "map", sourceId: "import", locator: { kind: "xmlId", value: "note1" }, status: "mapped",
        targets: [{ domain: "core", type: "note", id: "lite.note.1.1", ownerId: "lite.clip.1" }] }], fragments: [], conversions: [] } };
  const score = wrap(JSON.stringify(scoreValue));
  assert.deepEqual(inspectNativeCoreDraft(score.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), score.copyBytes());
  const malformed = structuredClone(scoreValue);
  malformed.notation.voices[0].partId = "other";
  assert.throws(() => inspectNativeCoreDraft(wrap(JSON.stringify(malformed)).copyBytes(), limits.maxExpandedBytes), errorCode("SDK.INVALID_STRUCTURE"));
  malformed.notation.voices[0].partId = "p";
  malformed.interchange.sources[0].sha256 = "0".repeat(64);
  assert.throws(() => inspectNativeCoreDraft(wrap(JSON.stringify(malformed)).copyBytes(), limits.maxExpandedBytes), errorCode("SDK.STALE_ARTIFACT"));
  const check = (value, code) => assert.throws(() => inspectNativeCoreDraft(wrap(JSON.stringify(value)).copyBytes(), limits.maxExpandedBytes), errorCode(code));
  const beyond = structuredClone(scoreValue);
  beyond.notation.marks[0].anchor.offsetQuarter.numerator = 9;
  check(beyond, "SDK.INVALID_STRUCTURE");
  const longEvent = structuredClone(scoreValue);
  longEvent.notation.events[0].durationQuarter.numerator = 2;
  check(longEvent, "SDK.INVALID_STRUCTURE");
  const graceCycle = structuredClone(scoreValue);
  graceCycle.notation.events[0].durationQuarter = { numerator: 0, denominator: 1 };
  graceCycle.notation.events[0].grace = { anchorEventId: "written", placement: "before", order: 0 };
  check(graceCycle, "SDK.INVALID_STRUCTURE");
  const relationScore = structuredClone(scoreValue);
  relationScore.musicalModel = { profileVersion: "1.0.0", id: "model", objects: [], clocks: [], timeMaps: [], occurrences: [],
    relations: [{ id: "rel", type: "alignedWith", status: "confirmed", from: [{ domain: "notation", type: "event", id: "written" }],
      to: [{ domain: "core", type: "note", id: "lite.note.1.1", ownerId: "lite.clip.1" }] }] };
  const relationBytes = wrap(JSON.stringify(relationScore));
  assert.deepEqual(inspectNativeCoreDraft(relationBytes.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), relationBytes.copyBytes());
  relationScore.musicalModel.relations[0].timeMapIds = ["missing"];
  check(relationScore, "SDK.UNRESOLVED_RESOURCE");
  relationScore.musicalModel.relations[0].status = "stale";
  const staleRelation = wrap(JSON.stringify(relationScore));
  assert.deepEqual(inspectNativeCoreDraft(staleRelation.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), staleRelation.copyBytes());
  const clockScore = structuredClone(scoreValue);
  clockScore.performancePlans = [{ id: "plan", mode: "orderedFinite", defaultRealization: "fixed",
    visits: [{ id: "first", ordinal: 0, sourceRange: { start: 0, duration: 960 } }] }];
  clockScore.musicalModel = { profileVersion: "1.0.0", id: "model", objects: [], relations: [],
    clocks: [{ id: "source", role: "sourceScore", unit: "tick", ppq: core.ppq }, { id: "performed", role: "performance", unit: "tick", ppq: core.ppq,
      owner: { domain: "core", type: "performancePlan", id: "plan" } }],
    occurrences: [{ id: "occurrence", performancePlanId: "plan", visitId: "first" }],
    timeMaps: [{ id: "map", fromClockId: "source", toClockId: "performed", kind: "sourceToPerformance", interpolation: "linear",
      status: "valid", accuracy: "exact", occurrenceId: "occurrence", anchors: [
        { source: { numerator: 0, denominator: 1 }, target: { numerator: 1, denominator: 3 } },
        { source: { numerator: 1, denominator: 1 }, target: { numerator: 1, denominator: 2 } },
      ] }] };
  const clockBytes = wrap(JSON.stringify(clockScore));
  assert.deepEqual(inspectNativeCoreDraft(clockBytes.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), clockBytes.copyBytes());
  const projectTime = (numerator, denominator) => evaluateDraftCoreTimeMap(clockBytes.copyBytes(), limits.maxExpandedBytes, "map", { numerator, denominator });
  assert.deepEqual(projectTime(1, 2).coordinate, { numerator: 5n, denominator: 12n });
  assert.deepEqual(projectTime(0, 1).coordinate, { numerator: 1n, denominator: 3n });
  assert.deepEqual(projectTime(1, 1).coordinate, { numerator: 1n, denominator: 2n });
  assert.throws(() => projectTime(2, 1), errorCode("SDK.OUT_OF_BOUNDS"));
  assert.throws(() => projectTime(2, 4), errorCode("SDK.INVALID_STRUCTURE"));
  const staleMap = structuredClone(clockScore);
  staleMap.musicalModel.timeMaps[0].status = "stale";
  assert.throws(() => evaluateDraftCoreTimeMap(wrap(JSON.stringify(staleMap)).copyBytes(), limits.maxExpandedBytes, "map",
    { numerator: 1, denominator: 2 }), errorCode("SDK.STALE_ARTIFACT"));
  const wrongPpq = structuredClone(clockScore);
  wrongPpq.musicalModel.clocks[0].ppq += 1;
  check(wrongPpq, "SDK.INVALID_STRUCTURE");
  const missingVisit = structuredClone(clockScore);
  missingVisit.musicalModel.occurrences[0].visitId = "missing";
  check(missingVisit, "SDK.UNRESOLVED_RESOURCE");
  const nonmonotonic = structuredClone(clockScore);
  nonmonotonic.musicalModel.timeMaps[0].anchors[1].target.denominator = 4;
  check(nonmonotonic, "SDK.INVALID_STRUCTURE");
  const unreduced = structuredClone(clockScore);
  unreduced.musicalModel.timeMaps[0].anchors[1].target = { numerator: 2, denominator: 4 };
  check(unreduced, "SDK.INVALID_STRUCTURE");
  const wrongOwner = structuredClone(scoreValue);
  wrongOwner.interchange.bindings[0].targets[0].ownerId = "another-clip";
  check(wrongOwner, "SDK.INVALID_STRUCTURE");
  wrongOwner.interchange.bindings[0].status = "stale";
  const staleBytes = wrap(JSON.stringify(wrongOwner));
  assert.deepEqual(inspectNativeCoreDraft(staleBytes.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), staleBytes.copyBytes());
  const manifest = { packageFormat: "OSTFP", packageVersion: "2.0.0-draft.1", projectId: "notation", title: "Notation",
    score: { format: "OSTF", version: "6.0.0-draft.1", path: "score.json", sha256: (await score.identify()).sha256 },
    documents: [], assets: [{ id: "source-bytes", path: "source.xml", purpose: "other", sha256, sizeBytes: byteLength, mediaType: "application/xml" }] };
  const archive = bindings => writeStoredOstfp("score.json", wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify({ ...manifest, bindings })), score, [["source.xml", asset]], limits).copyBytes();
  await assert.rejects(inspectNativeOstfpDraft(archive([]), limits), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const project = await inspectNativeOstfpDraft(archive([{ documentPath: "score.json", resourceKind: "coreResource", resourceId: "source", assetId: "source-bytes" }]), limits);
  assert.deepEqual(project.resolveResource("score.json", "coreResource", "source").copyBytes(), asset.copyBytes());
  const clockManifest = { ...manifest, score: { ...manifest.score, sha256: (await clockBytes.identify()).sha256 },
    bindings: [{ documentPath: "score.json", resourceKind: "coreResource", resourceId: "source", assetId: "source-bytes" }] };
  const clockArchive = writeStoredOstfp("score.json", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(clockManifest)), clockBytes,
    [["source.xml", asset]], limits);
  assert.deepEqual(await evaluateDraftOstfpTimeMap(clockArchive.copyBytes(), limits, "map", { numerator: 1, denominator: 2 }), projectTime(1, 2));
});

test("draft migration retains authored Expression reports without applying their proposals", async () => {
  const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/03-musical-expression.ostfp", import.meta.url));
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
  const baseline = await inspectOstfp(source, limits);
  const { inspection } = await migrateOstfpToNativeDraft(source, limits);
  const decode = bytes => new TextDecoder().decode(bytes.copyBytes());
  const before = JSON.parse(decode(baseline.readMember("expression.json")));
  const after = JSON.parse(decode(inspection.readMember("expression.json")));
  assert.equal(after.score.sha256, (await inspection.score.original.identify()).sha256);
  assert.deepEqual(after.reports, before.reports);
  assert.deepEqual(after.interpretations, before.interpretations);
  assert.equal(decode(inspection.score.original), decode(baseline.score.original).replace('"5.4.0"', '"6.0.0-draft.1"'));
  const manifest = JSON.parse(decode(baseline.readMember("manifest.json")));
  const wrap = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limits.maxExpandedBytes);
  before.reports[0].evaluations[0].mappingId = "missing";
  const malformedReport = wrap(before);
  manifest.documents[0].sha256 = (await malformedReport.identify()).sha256;
  const invalidArchive = writeStoredOstfp(baseline.scorePath, baseline.readMember("mimetype"), wrap(manifest),
    baseline.score.original, [["expression.json", malformedReport]], limits);
  const plan = planNativeOstfpMigration(await inspectOstfpMigrationSource(invalidArchive.copyBytes(), limits));
  assert.equal(plan.eligible, false);
  assert.ok(plan.blockers.some(item => item.code === "draft-companion-review-required"));
});

test("draft migration preserves authored DSP supplements and selected retained audio", async () => {
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
  for (const name of ["04-portable-dsp", "05-dsp-fallback"]) {
    const source = await readFile(new URL(`../../../reference/ostf-5.4.0/examples/${name}.ostfp`, import.meta.url));
    const original = await inspectOstfp(source, limits);
    const { inspection } = await migrateOstfpToNativeDraft(source, limits);
    assert.deepEqual(inspection.readMember("example.json").copyBytes(), original.readMember("example.json").copyBytes());
    assert.deepEqual(inspection.storedRenderers, original.storedRenderers);
    assert.deepEqual(inspection.readMember(inspection.history.entries[0].path).copyBytes(), new Uint8Array(source));
    if (name === "05-dsp-fallback") {
      assert.deepEqual(inspection.storedRenderers.alternatives[0].savedRegionIds, ["retained-region"]);
      const retained = view => view.resolveResource("production.json", "productionAsset", "retained-audio").copyBytes();
      assert.deepEqual(retained(inspection), retained(original));
    }
  }
});

test("draft history binds exact archive bytes and rejects conflicting claims", async () => {
  const input = new URL("../../../reference/ostf-5.4.0/examples/10-generative-portable-project.ostfp", import.meta.url);
  const member = ByteSequence.capture(await readFile(input), 32768);
  const path = "history/source.ostfp";
  const members = new Map([[path, member], ["history/other.ostfp", member]]);
  const entry = { id: "source", path, kind: "project", formatVersion: "1.4.0", ...await member.identify() };
  const manifest = { packageFormat: "OSTFP", packageVersion: "2.0.0-draft.1", history: [entry], migration: { sourceHistoryId: "source" } };
  assert.equal((await validateNativeOstfpHistory(manifest, members, [])).sourceHistoryId, "source");
  const invalid = errorCode("SDK.INVALID_MANIFEST");
  await assert.rejects(validateNativeOstfpHistory(manifest, members, [path.toUpperCase()]), invalid);
  await assert.rejects(validateNativeOstfpHistory({ ...manifest, history: [entry, { ...entry, path: "history/other.ostfp" }] }, members, []), invalid);
  for (const changes of [{ id: "other" }, { kind: "core" }, { sha256: "0".repeat(64) }, { path: "history/missing.ostfp" }]) {
    await assert.rejects(validateNativeOstfpHistory({ ...manifest, history: [{ ...entry, ...changes }] }, members, []), invalid);
  }
  const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8 };
  const wrap = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
  const score = wrap(JSON.stringify({ ...core, version: "6.0.0-draft.1", extensions: { preserved: true } }));
  const packageManifest = { ...manifest, projectId: "migration", title: "Migration", documents: [], assets: [], bindings: [],
    score: { path: "score.json", format: "OSTF", version: "6.0.0-draft.1", sha256: (await score.identify()).sha256 } };
  const makeArchive = (value, scoreMember = score) => writeStoredOstfp("score.json", wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify(value)), scoreMember, [[path, member]], limits).copyBytes();
  const archive = makeArchive(packageManifest);
  const opened = await inspectNativeOstfpDraft(archive, limits);
  assert.deepEqual(opened.original.copyBytes(), archive);
  assert.deepEqual(opened.score.original.copyBytes(), score.copyBytes());
  assert.deepEqual(opened.readMember(path).copyBytes(), member.copyBytes());
  assert.equal(opened.history.sourceHistoryId, "source");
  const sessionScore = wrap(JSON.stringify({ ...core, version: "6.0.0-draft.1", document: { id: "song", revisionId: "revision.1" },
    performancePlans: [{ id: "play", mode: "orderedFinite", visits: [
      { id: "second", ordinal: 1, sourceRange: { start: 480, duration: 960 } },
      { id: "first", ordinal: 0, sourceRange: { start: 0, duration: 960 } },
      { id: "third", ordinal: 2, sourceRange: { start: 0, duration: 480 } }] }] }));
  const sessionArchive = makeArchive({ ...packageManifest, score: { ...packageManifest.score,
    sha256: (await sessionScore.identify()).sha256 } }, sessionScore);
  const sessionInput = { sessionId: "session.new", authorityParticipantId: "host", performancePlanId: "play", visitId: "second" };
  const validBoundary = "a".repeat(128);
  const boundaryManifest = { ...packageManifest, projectId: validBoundary,
    score: { ...packageManifest.score, sha256: (await sessionScore.identify()).sha256 } };
  await inspectNativeOstfpDraft(makeArchive(boundaryManifest, sessionScore), limits);
  await assert.rejects(inspectNativeOstfpDraft(makeArchive({ ...boundaryManifest, projectId: validBoundary + "a" }, sessionScore), limits),
    errorCode("SDK.INVALID_MANIFEST"));
  const boundarySession = await authorDraftSessionSnapshot(sessionArchive, limits, { ...sessionInput, sessionId: validBoundary }, 4096);
  assert.equal(boundarySession.sessionId, validBoundary);
  await assert.rejects(authorDraftSessionSnapshot(sessionArchive, limits, { ...sessionInput, sessionId: validBoundary + "a" }, 4096),
    errorCode("SDK.INVALID_ARGUMENT"));
  const session = await authorDraftSessionSnapshot(sessionArchive, limits, sessionInput, 4096);
  const sessionBytes = Buffer.from(JSON.stringify(session, null, 2));
  const checkedSession = await verifyDraftSessionSnapshot(sessionArchive, limits, sessionBytes, 4096);
  assert.deepEqual(checkedSession.original.copyBytes(), new Uint8Array(sessionBytes));
  assert.deepEqual(session.score, await sessionScore.identify());
  const baselineSessionScore = Buffer.from(new TextDecoder().decode(sessionScore.copyBytes()).replace("6.0.0-draft.1", "5.4.0"));
  const participants = [{ participantId: "host", kind: "human", assignedTrackIds: [core.tracks[0].id] }];
  const prepared = await authorBaselinePreparedSession(sessionArchive, limits, sessionBytes, baselineSessionScore, participants, 4096);
  const authored = JSON.parse(new TextDecoder().decode(prepared.output.copyBytes()));
  assert.deepEqual(authored, { profile: "OSTF-Distributed-Session-0.7", recordType: "snapshot",
    sessionId: session.sessionId, documentId: session.documentId, revisionId: session.revisionId,
    performancePlanId: "play", scoreSha256: prepared.scoreIdentity.sha256, sessionStatus: "prepared", stateRevision: 0,
    authorityParticipantId: "host", participants });
  assert.deepEqual(prepared.anchor, { visitId: "second", sourceTick: 480, performanceTick: 960 });
  await assert.rejects(authorBaselinePreparedSession(sessionArchive, limits, sessionBytes,
    Buffer.concat([baselineSessionScore, Buffer.from(" ")]), participants, 4096), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(authorBaselinePreparedSession(sessionArchive, limits, sessionBytes, baselineSessionScore,
    [{ ...participants[0], participantId: "guest" }], 4096), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(authorBaselinePreparedSession(sessionArchive, limits, sessionBytes, baselineSessionScore,
    [{ ...participants[0], assignedTrackIds: ["missing"] }], 4096), errorCode("SDK.INVALID_ARGUMENT"));
  const sessionPath = "session/prepared.json";
  const attached = await attachDraftSessionSnapshot(sessionArchive, limits, sessionBytes, 4096, "session-doc", sessionPath);
  const attachedView = await inspectNativeOstfpDraft(attached.copyBytes(), limits);
  assert.deepEqual(attachedView.readMember(sessionPath).copyBytes(), new Uint8Array(sessionBytes));
  assert.deepEqual(attachedView.readMember(path).copyBytes(), member.copyBytes());
  assert.deepEqual(attachedView.score.original.copyBytes(), sessionScore.copyBytes());
  const boundSessionContext = Buffer.from(JSON.stringify(await authorDraftEvidence(attached.copyBytes(), limits,
    { id: "session.context", kind: "generation-context" })));
  const sessionBase = { project: attached.copyBytes(), context: boundSessionContext };
  const sessionRequest = Buffer.from(JSON.stringify(await authorDraftGenerationRequest(sessionBase.project, limits, boundSessionContext, 4096,
    { id: "session.request", trackId: "lite.melody", startTick: 320, durationTicks: 240, instruction: "Propose a note" })));
  const revisedSessionScore = JSON.parse(new TextDecoder().decode(sessionScore.copyBytes()));
  revisedSessionScore.tracks[0].clips[0].notes[0].pitch = 62;
  const authoredSessionCandidate = await authorDraftGenerationCandidate(sessionBase, limits, sessionRequest,
    Buffer.from(JSON.stringify(revisedSessionScore)), { contextId: "session.candidate", outcomeId: "session.outcome", maxDocumentBytes: 4096 });
  assert.deepEqual(authoredSessionCandidate.verification.rebound, [sessionPath]);
  const candidateView = await inspectNativeOstfpDraft(authoredSessionCandidate.candidate.copyBytes(), limits);
  const candidateSnapshot = JSON.parse(new TextDecoder().decode(candidateView.readMember(sessionPath).copyBytes()));
  assert.deepEqual(candidateSnapshot, { ...session, score: await candidateView.score.original.identify() });
  const alteredSession = wrap(JSON.stringify({ ...candidateSnapshot, authorityParticipantId: "alternate" }));
  const candidateManifest = JSON.parse(new TextDecoder().decode(candidateView.readMember("manifest.json").copyBytes()));
  candidateManifest.documents.find(row => row.path === sessionPath).sha256 = (await alteredSession.identify()).sha256;
  const candidateReserved = new Set(["mimetype", "manifest.json", candidateView.scorePath]);
  const alteredCandidate = writeStoredOstfp(candidateView.scorePath, candidateView.readMember("mimetype"),
    wrap(JSON.stringify(candidateManifest)), candidateView.score.original, candidateView.memberPaths
      .filter(path => !candidateReserved.has(path)).map(path => [path, path === sessionPath ? alteredSession : candidateView.readMember(path)]), limits);
  const alteredBytes = alteredCandidate.copyBytes();
  const alteredArtifacts = { project: alteredBytes, context: Buffer.from(JSON.stringify(await authorDraftEvidence(alteredBytes, limits,
    { id: "session.altered", kind: "generation-context" }))) };
  const alteredOutcome = Buffer.from(JSON.stringify(await authorDraftGenerationOutcome(sessionBase, alteredArtifacts,
    limits, sessionRequest, 4096, "session.altered-outcome")));
  await assert.rejects(verifyDraftGenerationPackageScope(sessionBase, alteredArtifacts, limits, sessionRequest, alteredOutcome, 4096),
    errorCode("SDK.UNSUPPORTED_FORMAT"));
  const sessionOptions = { preparedSession: { participants, maxDocumentBytes: 4096 } };
  await assert.rejects(projectDraftOstfpToBaseline(attached.copyBytes(), limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(projectDraftOstfpToBaseline(sessionArchive, limits, sessionOptions), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const sessionProjection = await projectDraftOstfpToBaseline(attached.copyBytes(), limits, sessionOptions);
  const baselineView = await inspectOstfp(sessionProjection.output.copyBytes(), limits);
  const baselineManifest = JSON.parse(new TextDecoder().decode(baselineView.readMember("manifest.json").copyBytes()));
  const sessionDescriptor = baselineManifest.documents.find(item => item.role === "distributedSession");
  assert.equal(sessionDescriptor.family, "OSTF-Distributed-Session-0.7");
  assert.equal(sessionDescriptor.version, "0.7");
  assert.equal(sessionDescriptor.sha256, prepared.outputIdentity.sha256);
  assert.deepEqual(baselineView.readMember(sessionPath).copyBytes(), prepared.output.copyBytes());
  assert.deepEqual(sessionProjection.preparedSession.anchor, prepared.anchor);
  assert.deepEqual(sessionProjection.original.copyBytes(), attached.copyBytes());
  const verifiedSession = await verifyBaselinePreparedSessionProjection(sessionProjection.output.copyBytes(), limits,
    attached.copyBytes(), limits, sessionOptions.preparedSession);
  assert.deepEqual(verifiedSession.sessionIdentity, prepared.outputIdentity);
  assert.deepEqual(verifiedSession.draftIdentity, await attached.identify());
  await assert.rejects(verifyBaselinePreparedSessionProjection(sessionProjection.output.copyBytes(), limits,
    attached.copyBytes(), limits, { ...sessionOptions.preparedSession,
      participants: [{ ...participants[0], assignedTrackIds: [] }] }),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT" && error.documentPath === sessionPath);
  const provenanceInput = { id: "projection.report", draftUri: "draft.ostfp", baselineUri: "baseline.ostfp",
    maxDocumentBytes: 4096, preparedSession: sessionOptions.preparedSession };
  const provenance = await authorBaselineProjectionProvenance(sessionProjection.output.copyBytes(), limits,
    attached.copyBytes(), limits, provenanceInput);
  const provenanceValue = JSON.parse(new TextDecoder().decode(provenance.report.copyBytes()));
  assert.equal(provenanceValue.profile, "OSTF-Reproducibility");
  assert.equal(provenanceValue.profileVersion, "1.0.0");
  assert.deepEqual(provenanceValue.score, { formatVersion: "5.4.0", sha256: provenance.scoreIdentity.sha256 });
  assert.deepEqual(provenanceValue.resources.map(({ sha256, byteLength }) => ({ sha256, byteLength })),
    [await attached.identify(), sessionProjection.outputIdentity]);
  assert.deepEqual(provenanceValue.resources[1].dependencies, ["draft-source"]);
  assert.ok(!Object.hasOwn(provenanceValue, "claims") && !Object.hasOwn(provenanceValue, "observations"));
  await assert.rejects(authorBaselineProjectionProvenance(sessionProjection.output.copyBytes(), limits,
    attached.copyBytes(), limits, { ...provenanceInput, maxDocumentBytes: 1 }), errorCode("SDK.RESOURCE_LIMIT"));
  await assert.rejects(authorBaselineProjectionProvenance(sessionProjection.output.copyBytes(), limits,
    attached.copyBytes(), limits, { ...provenanceInput, preparedSession: { ...sessionOptions.preparedSession,
      participants: [{ ...participants[0], assignedTrackIds: [] }] } }), errorCode("SDK.STALE_ARTIFACT"));
  const generated = await attachDraftPackageEvidence(attached.copyBytes(), limits, "generation", "context-bound", "evidence/context.json", 8192);
  const withClaim = await attachDraftPackageEvidence(generated.copyBytes(), limits, "reproducibility", "claim-bound", "evidence/claim.json", 8192);
  await assert.rejects(projectDraftOstfpToBaseline(withClaim.copyBytes(), limits, sessionOptions),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" &&
      error.message.includes("generation-subject-reissue-required") &&
      error.message.includes("reproducibility-subject-reissue-required") &&
      !error.message.includes("distributed-session-state-projection-required"));
  const preflight = await inspectDraftOstfpBaselineCompanions(withClaim.copyBytes(), limits);
  assert.equal(preflight.scope, "draft-ostfp-baseline-companions");
  assert.deepEqual(preflight.originalIdentity, await withClaim.identify());
  assert.deepEqual(preflight.blockers.map(({ code, path, pointer }) => [code, path, pointer]), [
    ["distributed-session-state-projection-required", sessionPath, "/documents/0"],
    ["generation-subject-reissue-required", "evidence/context.json", "/documents/1"],
    ["reproducibility-subject-reissue-required", "evidence/claim.json", "/documents/2"],
  ]);
  await assert.rejects(projectDraftOstfpToBaseline(withClaim.copyBytes(), limits),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" &&
      preflight.blockers.every(item => error.message.includes(item.code + " at " + item.path)));
  assert.deepEqual((await inspectDraftOstfpBaselineCompanions(sessionArchive, limits)).blockers, []);
  const generatedView = await inspectNativeOstfpDraft(generated.copyBytes(), limits);
  const evidenceView = await inspectNativeOstfpDraft(withClaim.copyBytes(), limits);
  const evidenceMembers = ["evidence/context.json", "evidence/claim.json"];
  const evidenceBudget = evidenceMembers.reduce((total, memberPath) => total + evidenceView.readMember(memberPath).byteLength, 0);
  const archiveOptions = { ...sessionOptions, maxArchivedEvidenceBytes: evidenceBudget };
  const projectedEvidence = await projectDraftOstfpToBaseline(withClaim.copyBytes(), limits, archiveOptions);
  assert.deepEqual(projectedEvidence.original.copyBytes(), withClaim.copyBytes());
  assert.deepEqual(projectedEvidence.archivedEvidence.entries.map(entry => entry.blocker.path), evidenceMembers);
  assert.equal(projectedEvidence.archivedEvidence.extractedBytes, evidenceBudget);
  for (const entry of projectedEvidence.archivedEvidence.entries) {
    assert.deepEqual(entry.bytes.copyBytes(), evidenceView.readMember(entry.blocker.path).copyBytes());
    assert.ok(!projectedEvidence.inspection.memberPaths.includes(entry.blocker.path));
  }
  assert.deepEqual(projectedEvidence.inspection.readMember(sessionPath).copyBytes(), prepared.output.copyBytes());
  await assert.rejects(projectDraftOstfpToBaseline(withClaim.copyBytes(), limits,
    { ...archiveOptions, maxArchivedEvidenceBytes: evidenceBudget - 1 }), errorCode("SDK.RESOURCE_LIMIT"));
  const checkedArchivedSession = await verifyBaselinePreparedSessionProjection(projectedEvidence.output.copyBytes(), limits,
    withClaim.copyBytes(), limits, sessionOptions.preparedSession, { maxArchivedEvidenceBytes: evidenceBudget });
  assert.deepEqual(checkedArchivedSession.sessionIdentity, prepared.outputIdentity);
  const archivedReport = await authorBaselineProjectionProvenance(projectedEvidence.output.copyBytes(), limits,
    withClaim.copyBytes(), limits, { ...provenanceInput, maxArchivedEvidenceBytes: evidenceBudget });
  assert.deepEqual(archivedReport.draftIdentity, await withClaim.identify());
  const archivedPaths = [sessionPath, "evidence/context.json", "evidence/claim.json"];
  const archiveBudget = archivedPaths.reduce((total, memberPath) => total + evidenceView.readMember(memberPath).byteLength, 0);
  const extraction = await extractDraftOstfpBaselineBlockedCompanions(withClaim.copyBytes(), limits, archiveBudget);
  assert.equal(extraction.extractedBytes, archiveBudget);
  assert.deepEqual(extraction.original.copyBytes(), withClaim.copyBytes());
  assert.deepEqual(extraction.originalIdentity, preflight.originalIdentity);
  assert.deepEqual(extraction.entries.map(entry => entry.blocker), preflight.blockers);
  for (const entry of extraction.entries) {
    const member = evidenceView.readMember(entry.blocker.path);
    assert.deepEqual(entry.bytes.copyBytes(), member.copyBytes());
    assert.deepEqual(entry.identity, await member.identify());
    entry.bytes.copyBytes().fill(0);
    assert.deepEqual(entry.bytes.copyBytes(), member.copyBytes());
  }
  await assert.rejects(extractDraftOstfpBaselineBlockedCompanions(withClaim.copyBytes(), limits, archiveBudget - 1),
    errorCode("SDK.RESOURCE_LIMIT"));
  const empty = await extractDraftOstfpBaselineBlockedCompanions(sessionArchive, limits, 0);
  assert.deepEqual(empty.entries, []);
  const readObject = value => JSON.parse(new TextDecoder().decode(value.copyBytes()));
  assert.deepEqual(evidenceView.readMember("evidence/context.json").copyBytes(), generatedView.readMember("evidence/context.json").copyBytes());
  const embeddedContext = readObject(evidenceView.readMember("evidence/context.json"));
  const embeddedClaim = readObject(evidenceView.readMember("evidence/claim.json"));
  assert.deepEqual(embeddedContext.subject, embeddedClaim.subject);
  assert.deepEqual(embeddedContext.subject.documents.map(document => document.role), ["distributedSession"]);
  assert.equal(embeddedClaim.assertion, "unknown");
  const recursiveManifest = readObject(evidenceView.readMember("manifest.json"));
  const recursiveReport = wrap(JSON.stringify({ ...embeddedContext, subject: recursiveManifest }));
  const editedOuter = structuredClone(recursiveManifest);
  editedOuter.documents.find(document => document.role === "generation").sha256 = (await recursiveReport.identify()).sha256;
  const recursiveMembers = evidenceView.memberPaths.filter(name => !["mimetype", "manifest.json", evidenceView.scorePath].includes(name))
    .map(name => [name, name === "evidence/context.json" ? recursiveReport : evidenceView.readMember(name)]);
  const recursivePackage = writeStoredOstfp(evidenceView.scorePath, evidenceView.readMember("mimetype"),
    wrap(JSON.stringify(editedOuter)), evidenceView.score.original, recursiveMembers, limits);
  await assert.rejects(inspectNativeOstfpDraft(recursivePackage.copyBytes(), limits), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyDraftSessionSnapshot(sessionArchive, limits,
    Buffer.from(JSON.stringify({ ...session, stateRevision: 1 })), 4096), errorCode("SDK.STALE_ARTIFACT"));
  const reissued = await replaceDraftPackageTitleAndReissueEvidence(withClaim.copyBytes(), limits, "改訂した題名",
    { generation: "context-reissued", reproducibility: "claim-reissued" }, 8192);
  const editedEvidence = await inspectNativeOstfpDraft(reissued.output.copyBytes(), limits);
  assert.deepEqual(reissued.original.copyBytes(), withClaim.copyBytes());
  assert.deepEqual(editedEvidence.score.original.copyBytes(), evidenceView.score.original.copyBytes());
  for (const unchanged of [path, sessionPath]) {
    assert.deepEqual(editedEvidence.readMember(unchanged).copyBytes(), evidenceView.readMember(unchanged).copyBytes());
  }
  for (const report of reissued.reissued) {
    assert.notEqual(report.oldId, report.id);
    assert.deepEqual(report.original.copyBytes(), evidenceView.readMember(report.path).copyBytes());
    assert.deepEqual(report.identity, await editedEvidence.readMember(report.path).identify());
    assert.equal(readObject(editedEvidence.readMember(report.path)).subject.title, "改訂した題名");
  }
  await assert.rejects(replaceDraftPackageTitleAndReissueEvidence(withClaim.copyBytes(), limits, "New title",
    { generation: "context-bound", reproducibility: "claim-reissued" }, 8192), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(replaceDraftPackageTitleAndReissueEvidence(withClaim.copyBytes(), limits, "New title",
    { generation: "context-reissued" }, 8192), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(replaceDraftScoreTitleAndReissueEvidence(withClaim.copyBytes(), limits, "New score title",
    { generation: "context-reissued", reproducibility: "claim-reissued" }, 8192), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const staleManifest = { ...readObject(evidenceView.readMember("manifest.json")), title: "Changed subject" };
  const staleEvidence = writeStoredOstfp(evidenceView.scorePath, evidenceView.readMember("mimetype"), wrap(JSON.stringify(staleManifest)),
    evidenceView.score.original, [path, sessionPath, "evidence/context.json", "evidence/claim.json"].map(name => [name, evidenceView.readMember(name)]), limits);
  await assert.rejects(inspectNativeOstfpDraft(staleEvidence.copyBytes(), limits), errorCode("SDK.STALE_ARTIFACT"));
  assert.equal((await verifyDraftSessionSnapshot(attached.copyBytes(), limits, sessionBytes, 4096)).binding.sessionId, session.sessionId);
  await assert.rejects(attachDraftSessionSnapshot(attached.copyBytes(), limits, sessionBytes, 4096, "other-doc", "other.json"),
    errorCode("SDK.INVALID_MANIFEST"));
  await assert.rejects(attachDraftSessionSnapshot(sessionArchive, limits, sessionBytes, 4096, "session-doc", path.toUpperCase()),
    errorCode("SDK.INVALID_MANIFEST"));
  assert.deepEqual(checkedSession.anchor, { visitId: "second", sourceTick: 480, performanceTick: 960 });
  const event = { profile: session.profile, profileVersion: session.profileVersion, recordType: "event",
    sessionId: session.sessionId, issuerParticipantId: "host" };
  const start = { ...event, eventId: "start", kind: "sessionStarted", prior: await checkedSession.original.identify(),
    baseStateRevision: 0, resultStateRevision: 1, position: { ...checkedSession.anchor, clockId: "clock", utcEpochMs: 120000 } };
  const startBytes = Buffer.from(JSON.stringify(start));
  const stopBytes = Buffer.from(JSON.stringify({ ...event, eventId: "stop", kind: "sessionStopped",
    prior: await identifyBytes(startBytes, 4096), baseStateRevision: 1, resultStateRevision: 2 }));
  assert.equal((await verifyDraftSessionLifecycle(sessionArchive, limits, sessionBytes, [startBytes, stopBytes], 4096, "host")).sessionStatus, "stopped");
  const replayedSession = await verifyDraftSessionLifecycle(sessionArchive, limits, sessionBytes,
    [startBytes, startBytes, stopBytes, startBytes, stopBytes], 4096, "host");
  assert.equal(replayedSession.stateRevision, 2);
  const rosterSnapshot = Buffer.from(JSON.stringify(await authorDraftSessionSnapshot(sessionArchive, limits, {
    ...sessionInput, participants: [{ participantId: "host", kind: "human", assignedTrackIds: [] },
      { participantId: "guest", kind: "human", assignedTrackIds: [] }],
  }, 4096)));
  const assignment = { ...event, eventId: "assign", kind: "assignmentChanged", participantId: "guest",
    assignedTrackIds: [core.tracks[0].id], prior: await identifyBytes(rosterSnapshot, 4096),
    baseStateRevision: 0, resultStateRevision: 1 };
  const assigned = await verifyDraftSessionLifecycle(sessionArchive, limits, rosterSnapshot,
    [Buffer.from(JSON.stringify(assignment))], 4096, "host");
  assert.equal(assigned.stateRevision, 1);
  assert.equal(assigned.sessionStatus, "prepared");
  assert.equal(assigned.visitId, "second");
  assert.deepEqual(assigned.participants[1].assignedTrackIds, assignment.assignedTrackIds);
  const assignmentBytes = Buffer.from(JSON.stringify(assignment));
  const rosterStart = Buffer.from(JSON.stringify({ ...start, prior: await identifyBytes(assignmentBytes, 4096),
    baseStateRevision: 1, resultStateRevision: 2 }));
  const cleared = Buffer.from(JSON.stringify({ ...assignment, eventId: "clear", assignedTrackIds: [],
    prior: await identifyBytes(rosterStart, 4096), baseStateRevision: 2, resultStateRevision: 3 }));
  const rosterSwitch = { ...event, eventId: "switch-after-clear", kind: "visitChanged", targetVisitId: "third",
    prior: await identifyBytes(cleared, 4096), baseStateRevision: 3, resultStateRevision: 4,
    position: { visitId: "third", sourceTick: 0, performanceTick: 1920, clockId: "clock", utcEpochMs: 120001 } };
  const verifyRosterSwitch = value => verifyDraftSessionLifecycle(sessionArchive, limits, rosterSnapshot,
    [assignmentBytes, rosterStart, cleared, cleared, Buffer.from(JSON.stringify(value))], 4096, "host");
  const advanced = await verifyRosterSwitch(rosterSwitch);
  assert.equal(advanced.stateRevision, 4);
  assert.equal(advanced.sessionStatus, "playing");
  assert.equal(advanced.visitId, "third");
  assert.deepEqual(advanced.participants[1].assignedTrackIds, []);
  assert.deepEqual(advanced.events.map(entry => Buffer.from(entry.copyBytes())),
    [assignmentBytes, rosterStart, cleared, Buffer.from(JSON.stringify(rosterSwitch))]);
  const lifecycleEvidence = [{ eventId: "assign", effectivePerformanceTick: 960 },
    { eventId: "start", uncertaintyMs: 2 }, { eventId: "clear", effectivePerformanceTick: 960 },
    { eventId: "switch-after-clear", uncertaintyMs: 3 }, { eventId: "end", effectivePerformanceTick: 2000 }];
  const projectedSwitchBytes = Buffer.from(JSON.stringify(rosterSwitch));
  const projectedStopBytes = Buffer.from(JSON.stringify({ ...event, eventId: "end", kind: "sessionStopped",
    prior: await identifyBytes(projectedSwitchBytes, 4096), baseStateRevision: 4, resultStateRevision: 5 }));
  const projectLifecycle = evidence => projectDraftSessionLifecycleToBaseline(sessionArchive, limits, rosterSnapshot,
    [assignmentBytes, rosterStart, cleared, cleared, projectedSwitchBytes, projectedStopBytes],
    baselineSessionScore, 4096, "host", "baseline-reissued", evidence);
  const projectedLifecycle = await projectLifecycle(lifecycleEvidence);
  const baselineEvents = projectedLifecycle.events.map(row => JSON.parse(Buffer.from(row.output.copyBytes())));
  assert.equal(JSON.parse(Buffer.from(projectedLifecycle.output.copyBytes())).sessionId, "baseline-reissued");
  assert.deepEqual(baselineEvents.map(row => row.resultStateRevision), [1, 2, 3, 4, 5]);
  assert.equal(baselineEvents[1].payload.position.epochUtc, "1970-01-01T00:02:00.000Z");
  assert.equal(baselineEvents[1].payload.position.uncertaintyMs, 2);
  assert.deepEqual(baselineEvents[2].payload.assignedTrackIds, []);
  assert.equal(baselineEvents[3].effectivePerformanceTick, 1920);
  assert.deepEqual(baselineEvents[4].payload, { changeKind: "sessionStopped" });
  assert.equal(baselineEvents[4].effectivePerformanceTick, 2000);
  const baselineSnapshot = projectedLifecycle.output.copyBytes();
  for (const [revision, row] of projectedLifecycle.events.entries()) {
    const inspected = await inspectBaselineSessionStateEvent(baselineSessionScore, baselineSnapshot,
      row.output.copyBytes(), limits.maxExpandedBytes, 4096, "host", revision);
    assert.equal(inspected.resultStateRevision, revision + 1);
    assert.equal(inspected.changeKind, baselineEvents[revision].payload.changeKind);
    assert.deepEqual(inspected.original.copyBytes(), row.output.copyBytes());
  }
  const firstBaselineEvent = projectedLifecycle.events[0].output.copyBytes();
  const receive = (scoreBytes, eventBytes, authority, revision, acceptedEvent) => inspectBaselineSessionStateEvent(scoreBytes,
    baselineSnapshot, eventBytes, limits.maxExpandedBytes, 4096, authority, revision, acceptedEvent);
  await assert.rejects(receive(baselineSessionScore, firstBaselineEvent, "guest", 0), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(receive(baselineSessionScore, firstBaselineEvent, "host", 1), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(receive(Buffer.concat([baselineSessionScore, Buffer.from("\n")]),
    firstBaselineEvent, "host", 0), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(receive(baselineSessionScore,
    Buffer.from(JSON.stringify({ ...baselineEvents[0], issuerParticipantId: "guest" })), "host", 0), errorCode("SDK.STALE_ARTIFACT"));
  const reordered = Object.fromEntries(Object.entries(baselineEvents[0]).reverse());
  const retried = Buffer.from(JSON.stringify(reordered, null, 2));
  const replay = await receive(baselineSessionScore, retried, "host", 5, firstBaselineEvent);
  assert.equal(replay.replayed, true);
  assert.equal(replay.resultStateRevision, 5);
  assert.deepEqual(replay.acceptedOriginal.copyBytes(), firstBaselineEvent);
  assert.deepEqual(Buffer.from(replay.original.copyBytes()), retried);
  const receivedHistory = projectedLifecycle.events.map(row => row.output.copyBytes());
  const verifyHistory = events => verifyBaselineSessionStateHistory(baselineSessionScore, baselineSnapshot, events, limits, 4096, "host");
  const history = await verifyHistory([...receivedHistory, retried]);
  assert.equal(history.sessionStatus, "stopped");
  assert.equal(history.stateRevision, 5);
  assert.equal(history.position.visitId, "third");
  assert.deepEqual(history.participants[1].assignedTrackIds, []);
  assert.deepEqual(history.events.map(row => row.copyBytes()), receivedHistory);
  const wrongClock = { ...baselineEvents[3], payload: { ...baselineEvents[3].payload,
    position: { ...baselineEvents[3].payload.position, clockDomainId: "other-clock" } } };
  await assert.rejects(verifyHistory([...receivedHistory.slice(0, 3), Buffer.from(JSON.stringify(wrongClock))]),
    errorCode("SDK.STALE_ARTIFACT"));
  const afterStop = { ...baselineEvents[0], eventId: "after-stop", baseStateRevision: 5, resultStateRevision: 6 };
  await assert.rejects(verifyHistory([...receivedHistory, Buffer.from(JSON.stringify(afterStop))]), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(receive(baselineSessionScore, retried, "guest", 5, firstBaselineEvent), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(receive(baselineSessionScore, retried, "host", 5), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(receive(baselineSessionScore, Buffer.from(JSON.stringify({ ...reordered, effectivePerformanceTick: 961 })),
    "host", 5, firstBaselineEvent), errorCode("SDK.IDEMPOTENCY_CONFLICT"));
  const changeEvent = baselineEvents[3];
  for (const [altered, code] of [
    [{ ...baselineEvents[0], payload: { ...baselineEvents[0].payload, assignedTrackIds: ["absent"] } }, "SDK.UNRESOLVED_RESOURCE"],
    [{ ...changeEvent, payload: { ...changeEvent.payload, position: { ...changeEvent.payload.position, sourceTick: 1 } } }, "SDK.STALE_ARTIFACT"],
    [{ ...changeEvent, payload: { ...changeEvent.payload, position: { ...changeEvent.payload.position, tempoBpm: 999 } } }, "SDK.STALE_ARTIFACT"],
    [{ ...changeEvent, payload: { ...changeEvent.payload, position: { ...changeEvent.payload.position, epochUtc: "2026-02-30T00:00:00Z" } } }, "SDK.INVALID_STRUCTURE"],
  ]) {
    await assert.rejects(receive(baselineSessionScore, Buffer.from(JSON.stringify(altered)), "host",
      altered.baseStateRevision), errorCode(code));
  }
  await assert.rejects(projectLifecycle(lifecycleEvidence.slice(1)), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(projectLifecycle([...lifecycleEvidence, lifecycleEvidence[0]]), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(projectLifecycle([...lifecycleEvidence, { eventId: "unused", uncertaintyMs: 0 }]),
    errorCode("SDK.INVALID_ARGUMENT"));
  for (const replacement of [{ eventId: "start", uncertaintyMs: -1 }, { eventId: "start", uncertaintyMs: Infinity },
    { eventId: "start", uncertaintyMs: 2, effectivePerformanceTick: 960 }]) {
    await assert.rejects(projectLifecycle(lifecycleEvidence.map(row => row.eventId === "start" ? replacement : row)),
      errorCode("SDK.INVALID_ARGUMENT"));
  }
  await assert.rejects(verifyRosterSwitch({ ...rosterSwitch, position: { ...rosterSwitch.position, utcEpochMs: 120000 } }),
    errorCode("SDK.STALE_ARTIFACT"));
  const pinnedRoster = JSON.parse(rosterSnapshot).participants;
  await authorBaselinePreparedSession(sessionArchive, limits, rosterSnapshot, baselineSessionScore, pinnedRoster, 4096);
  await assert.rejects(authorBaselinePreparedSession(sessionArchive, limits, rosterSnapshot, baselineSessionScore,
    assigned.participants, 4096), errorCode("SDK.STALE_ARTIFACT"));
  for (const [change, code] of [[{ participantId: "absent" }, "SDK.UNRESOLVED_RESOURCE"],
    [{ assignedTrackIds: ["absent"] }, "SDK.UNRESOLVED_RESOURCE"],
    [{ position: start.position }, "SDK.STALE_ARTIFACT"], [{ issuerParticipantId: "guest" }, "SDK.STALE_ARTIFACT"]]) {
    await assert.rejects(verifyDraftSessionLifecycle(sessionArchive, limits, rosterSnapshot,
      [Buffer.from(JSON.stringify({ ...assignment, ...change }))], 4096, "host"), errorCode(code));
  }
  assert.equal(replayedSession.sessionStatus, "stopped");
  assert.deepEqual(replayedSession.events.map(entry => Buffer.from(entry.copyBytes())), [startBytes, stopBytes]);
  await assert.rejects(verifyDraftSessionLifecycle(sessionArchive, limits, sessionBytes,
    [startBytes, stopBytes, Buffer.from(JSON.stringify(start, null, 2))], 4096, "host"), errorCode("SDK.IDEMPOTENCY_CONFLICT"));
  await assert.rejects(verifyDraftSessionLifecycle(sessionArchive, limits, sessionBytes,
    [startBytes, stopBytes, Buffer.from(JSON.stringify({ ...start, eventId: "stale-new" }))], 4096, "host"),
    errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyDraftSessionLifecycle(sessionArchive, limits, sessionBytes, [startBytes], 4096, "guest"), errorCode("SDK.INVALID_ARGUMENT"));
  await assert.rejects(verifyDraftSessionLifecycle(sessionArchive, limits, sessionBytes, [stopBytes], 4096, "host"), errorCode("SDK.STALE_ARTIFACT"));
  const initialSnapshot = Buffer.from(JSON.stringify(await authorDraftSessionSnapshot(sessionArchive, limits,
    { ...sessionInput, visitId: "first" }, 4096)));
  const firstStart = Buffer.from(JSON.stringify({ ...start, prior: await identifyBytes(initialSnapshot, 4096),
    position: { ...start.position, visitId: "first", sourceTick: 0, performanceTick: 0 } }));
  const changedVisit = { ...event, eventId: "switch", kind: "visitChanged", prior: await identifyBytes(firstStart, 4096),
    baseStateRevision: 1, resultStateRevision: 2, targetVisitId: "second", position: { ...start.position, utcEpochMs: 121000 } };
  const verifySwitch = value => verifyDraftSessionLifecycle(sessionArchive, limits, initialSnapshot,
    [firstStart, Buffer.from(JSON.stringify(value))], 4096, "host");
  const switched = await verifySwitch(changedVisit);
  const skippedVisit = { ...changedVisit, eventId: "skip", targetVisitId: "third",
    position: { ...changedVisit.position, visitId: "third", sourceTick: 0, performanceTick: 1920 } };
  const skipped = await verifySwitch(skippedVisit);
  assert.equal(skipped.visitId, "third");
  assert.equal(skipped.stateRevision, 2);
  const skipBytes = Buffer.from(JSON.stringify(skippedVisit));
  const back = { ...changedVisit, eventId: "back", prior: await identifyBytes(skipBytes, 4096),
    baseStateRevision: 2, resultStateRevision: 3, position: { ...changedVisit.position, utcEpochMs: 123000 } };
  await assert.rejects(verifyDraftSessionLifecycle(sessionArchive, limits, initialSnapshot,
    [firstStart, skipBytes, Buffer.from(JSON.stringify(back))], 4096, "host"), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifySwitch({ ...skippedVisit, targetVisitId: "absent" }), errorCode("SDK.STALE_ARTIFACT"));
  assert.equal(switched.sessionStatus, "playing");
  assert.equal(switched.visitId, "second");
  for (const value of [{ ...changedVisit, targetVisitId: "first" },
    { ...changedVisit, position: { ...changedVisit.position, clockId: "different" } },
    { ...changedVisit, position: { ...changedVisit.position, utcEpochMs: 119999 } }]) {
    await assert.rejects(verifySwitch(value), errorCode("SDK.STALE_ARTIFACT"));
  }
  const malformedPlan = JSON.parse(new TextDecoder().decode(sessionScore.copyBytes()));
  malformedPlan.performancePlans[0].visits[1].sourceRange.duration = 0;
  const malformedSessionScore = wrap(JSON.stringify(malformedPlan));
  const malformedSessionArchive = makeArchive({ ...packageManifest, score: { ...packageManifest.score,
    sha256: (await malformedSessionScore.identify()).sha256 } }, malformedSessionScore);
  await assert.rejects(authorDraftSessionSnapshot(malformedSessionArchive, limits, { ...sessionInput, visitId: "first" }, 4096),
    errorCode("SDK.INVALID_STRUCTURE"));
  for (const extra of [0, 1]) {
    const boundary = JSON.parse(new TextDecoder().decode(sessionScore.copyBytes()));
    boundary.timeline.duration = 3840;
    boundary.performancePlans[0].visits[0].sourceRange = { start: 3839, duration: 1 + extra };
    const boundaryScore = wrap(JSON.stringify(boundary));
    const boundaryArchive = makeArchive({ ...packageManifest, score: { ...packageManifest.score,
      sha256: (await boundaryScore.identify()).sha256 } }, boundaryScore);
    const authored = authorDraftSessionSnapshot(boundaryArchive, limits, sessionInput, 4096);
    if (extra === 0) await authored;
    else await assert.rejects(authored,
      error => errorCode("SDK.INVALID_STRUCTURE")(error) && /exceeds the Timeline duration/.test(error.message));
  }
  for (const ordinal of [undefined, 0, 3]) {
    const invalid = JSON.parse(new TextDecoder().decode(sessionScore.copyBytes()));
    invalid.performancePlans[0].visits[0].ordinal = ordinal;
    const invalidScore = wrap(JSON.stringify(invalid));
    const invalidArchive = makeArchive({ ...packageManifest, score: { ...packageManifest.score,
      sha256: (await invalidScore.identify()).sha256 } }, invalidScore);
    await assert.rejects(authorDraftSessionSnapshot(invalidArchive, limits, sessionInput, 4096),
      error => errorCode("SDK.INVALID_STRUCTURE")(error) && /Visit ordinals/.test(error.message));
  }
  await assert.rejects(verifyDraftSessionSnapshot(sessionArchive, limits, Buffer.from(JSON.stringify({ ...session, stateRevision: 1 })), 4096),
    errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(authorDraftSessionSnapshot(sessionArchive, limits, { ...sessionInput, visitId: "missing" }, 4096),
    errorCode("SDK.INVALID_STRUCTURE"));
  const context = await authorDraftEvidence(archive, limits, { id: "context.new", kind: "generation-context", historyId: "source" });
  assert.deepEqual(context.subject.artifact, await opened.original.identify());
  assert.deepEqual(context.subject.score, await opened.score.original.identify());
  assert.deepEqual(context.historicalSource.artifact, await member.identify());
  assert.notDeepEqual(context.subject.artifact, context.historicalSource.artifact);
  assert.equal(Object.hasOwn(context, "assertion"), false);
  const claim = await authorDraftEvidence(archive, limits, { id: "claim.new", kind: "reproducibility-claim" });
  assert.equal(claim.assertion, "unknown");
  const evidence = Buffer.from(JSON.stringify(context, null, 2));
  const verified = await verifyDraftEvidence(archive, limits, evidence, evidence.length);
  assert.deepEqual(verified.original.copyBytes(), new Uint8Array(evidence));
  assert.deepEqual(verified.binding, context);
  const requestInput = { id: "request.new", trackId: "lite.melody", startTick: 0, durationTicks: 480, instruction: "旋律を提案" };
  const scopeVectors = JSON.parse(await readFile(new URL("../../fixtures/draft-generation-scope-cases.json", import.meta.url), "utf8"));
  for (const { name, startTick, durationTicks, code } of scopeVectors.author) {
    const result = authorDraftGenerationRequest(archive, limits, evidence, 4096, { ...requestInput, startTick, durationTicks });
    if (code === null) {
      const accepted = await result;
      assert.equal(accepted.scope.startTick + accepted.scope.durationTicks, Number.MAX_SAFE_INTEGER, name);
    } else await assert.rejects(result, errorCode(code), name);
  }
  const unicodeRequest = await authorDraftGenerationRequest(archive, limits, evidence, 4096, { ...requestInput, instruction: "Propose 🎼" });
  assert.equal(unicodeRequest.instruction, "Propose 🎼");
  await assert.rejects(authorDraftGenerationRequest(archive, limits, evidence, 4096,
    { ...requestInput, instruction: "Bad " + String.fromCharCode(0xd800) }), errorCode("SDK.INVALID_ARGUMENT"));
  const requested = await authorDraftGenerationRequest(archive, limits, evidence, 4096, requestInput);
  const encode = value => Buffer.from(JSON.stringify(value));
  const verifiedRequest = await verifyDraftGenerationRequest(archive, limits, evidence, encode(requested), 4096);
  assert.deepEqual(verifiedRequest.binding, requested);
  assert.deepEqual(requested.baseContext.artifact, await verified.original.identify());
  const resultArchive = makeArchive({ ...packageManifest, title: "Candidate fixture" });
  const resultContext = await authorDraftEvidence(resultArchive, limits, { id: "context.output", kind: "generation-context" });
  const base = { project: archive, context: evidence };
  const output = { project: resultArchive, context: encode(resultContext) };
  const requestBytes = encode(requested);
  const openArchive = makeArchive({ ...packageManifest, externalAssets: [{ id: "remote",
    uri: "https://example.invalid/asset", purpose: "other", onMissing: "warn", authorizationRequired: true }] });
  const openContext = encode(await authorDraftEvidence(openArchive, limits,
    { id: "context.open", kind: "generation-context" }));
  assert.deepEqual((await verifyDraftEvidence(openArchive, limits, openContext, 4096)).project.unresolvedExternalAssetIds, ["remote"]);
  await assert.rejects(authorDraftGenerationRequest(openArchive, limits, openContext, 4096, requestInput),
    errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(authorDraftGenerationOutcome(base, { project: openArchive, context: openContext },
    limits, requestBytes, 4096, "outcome.open"), errorCode("SDK.UNRESOLVED_RESOURCE"));
  const outcome = await authorDraftGenerationOutcome(base, output, limits, requestBytes, 4096, "outcome.new");
  for (const { name, startTick, code } of scopeVectors.request) {
    const malformed = encode({ ...requested, scope: { ...requested.scope, startTick } });
    await assert.rejects(verifyDraftGenerationRequest(archive, limits, evidence, malformed, 4096), errorCode(code), name);
  }
  for (const { name, requestSuffix, code } of scopeVectors.outcome) {
    const spelling = Buffer.concat([requestBytes, Buffer.from(requestSuffix)]);
    const result = verifyDraftGenerationOutcome(base, output, limits, spelling, encode(outcome), 4096);
    if (code === null) assert.deepEqual((await result).binding, outcome, name);
    else await assert.rejects(result, errorCode(code), name);
  }
  const checkedOutcome = await verifyDraftGenerationOutcome(base, output, limits, requestBytes, encode(outcome), 4096);
  assert.deepEqual(checkedOutcome.binding, outcome);
  assert.deepEqual(outcome.request.artifact, await verifiedRequest.original.identify());
  const candidate = JSON.parse(new TextDecoder().decode(score.copyBytes()));
  candidate.tracks[0].clips[0].notes[0].pitch = 62;
  const changedScore = wrap(JSON.stringify(candidate));
  const changedArchive = makeArchive({ ...packageManifest, score: { ...packageManifest.score,
    sha256: (await changedScore.identify()).sha256 } }, changedScore);
  const changed = { project: changedArchive, context: encode(await authorDraftEvidence(changedArchive, limits,
    { id: "context.changed", kind: "generation-context" })) };
  const narrowOutcome = await authorDraftGenerationOutcome(base, changed, limits, requestBytes, 4096, "outcome.narrow");
  await assert.rejects(verifyDraftGenerationNoteScope(base, changed, limits, requestBytes, encode(narrowOutcome), 4096),
    errorCode("SDK.UNSUPPORTED_FORMAT"));
  const wider = encode(await authorDraftGenerationRequest(archive, limits, evidence, 4096, { ...requestInput, id: "request.wider", durationTicks: 560 }));
  const widerOutcome = await authorDraftGenerationOutcome(base, changed, limits, wider, 4096, "outcome.wider");
  const difference = await verifyDraftGenerationNoteScope(base, changed, limits, wider, encode(widerOutcome), 4096);
  assert.deepEqual(difference.changes, [{ clipId: "lite.clip.1", noteId: "lite.note.1.1", action: "update" }]);
  const packageDifference = await verifyDraftGenerationPackageScope(base, changed, limits, wider, encode(widerOutcome), 4096);
  assert.deepEqual(packageDifference.changes, difference.changes);
  assert.deepEqual(packageDifference.candidateIdentity, await identifyBytes(changedArchive, limits.maxArchiveBytes));
  const { SqliteEfficientCheckpointStorage } = await importSdk("../storage/sqlite.mjs");
  const directory = await mkdtemp(join(tmpdir(), "ostf-adoption-"));
  const database = join(directory, "checkpoint.sqlite");
  let store;
  try {
    store = new SqliteEfficientCheckpointStorage(database, 131072);
    assert.equal((await initializeDraftAdoption(store, "candidate-test", archive, limits, 131072)).state, "saved");
    const sessionNamespace = "baseline-history";
    assert.equal((await initializeBaselineSessionHistory(store, sessionNamespace, 131072, baselineSessionScore,
      baselineSnapshot, limits, 4096, "host")).state, "saved");
    const competing = Buffer.from(JSON.stringify({ ...baselineEvents[0], eventId: "other-assignment" }));
    let enteredReplace, releaseReplace;
    const entered = new Promise(resolve => { enteredReplace = resolve; });
    const release = new Promise(resolve => { releaseReplace = resolve; });
    const delayed = { read: name => store.read(name), async replace(...args) {
      enteredReplace();
      await release;
      return store.replace(...args);
    } };
    const competingWrite = commitBaselineSessionStateEvent(delayed, sessionNamespace, 131072, competing, limits, 4096, "host");
    await Promise.race([entered, competingWrite]);
    try {
      const winner = await commitBaselineSessionStateEvent(store, sessionNamespace, 131072, firstBaselineEvent, limits, 4096, "host");
      assert.equal(winner.state, "saved");
      assert.equal(winner.stateRevision, 1);
    } finally {
      releaseReplace();
    }
    assert.equal((await competingWrite).state, "conflict");
    const storedSession = await readBaselineSessionHistory(store, sessionNamespace, 131072, limits, 4096, "host");
    assert.deepEqual(storedSession.history.events.map(row => row.copyBytes()), [firstBaselineEvent]);
    const sessionReplay = await commitBaselineSessionStateEvent(store, sessionNamespace, 131072, retried, limits, 4096, "host");
    assert.equal(sessionReplay.state, "replayed");
    assert.equal(sessionReplay.revision, storedSession.revision);
    await assert.rejects(commitBaselineSessionStateEvent(store, sessionNamespace, 131072, competing, limits, 4096, "host"),
      errorCode("SDK.STALE_ARTIFACT"));
    const sessionUncertain = { read: name => store.read(name), async replace(...args) {
      await store.replace(...args);
      throw Error("Acknowledgement lost");
    } };
    const secondSessionEvent = receivedHistory[1];
    const reconciledSession = await commitBaselineSessionStateEvent(sessionUncertain, sessionNamespace, 131072,
      secondSessionEvent, limits, 4096, "host");
    assert.equal(reconciledSession.state, "saved");
    assert.equal(reconciledSession.reconciled, true);
    const beforeRejection = await readDraftAdoption(store, "candidate-test", 131072);
    const unresolvedOutput = { project: openArchive, context: openContext };
    const unresolvedOutcome = encode({ ...outcome, outputContext: {
      id: "context.open", artifact: await ByteSequence.capture(openContext, 4096).identify(),
    } });
    await assert.rejects(adoptDraftGenerationCandidate(store, "candidate-test", 131072, "reject.unresolved",
      base, unresolvedOutput, limits, requestBytes, unresolvedOutcome, 4096), errorCode("SDK.UNRESOLVED_RESOURCE"));
    await assert.rejects(adoptDraftRenderReplacementCandidate(store, "candidate-test", 131072, "reject.render",
      base, unresolvedOutput, limits, requestBytes, unresolvedOutcome, 4096, "render.old", "render.new"),
    errorCode("SDK.UNRESOLVED_RESOURCE"));
    const afterRejection = await readDraftAdoption(store, "candidate-test", 131072);
    assert.equal(afterRejection.revision, beforeRejection.revision);
    assert.deepEqual(afterRejection.project.copyBytes(), beforeRejection.project.copyBytes());
    assert.deepEqual(afterRejection.receipts, beforeRejection.receipts);
    const adopt = (storage, id, document = encode(widerOutcome)) => adoptDraftGenerationCandidate(storage, "candidate-test", 131072,
      id, base, changed, limits, wider, document, 4096);
    const uncertain = { read: namespace => store.read(namespace), async replace(...args) {
      await store.replace(...args);
      throw Error("Acknowledgement lost");
    } };
    assert.equal((await adopt(uncertain, "choose.1")).replayed, false);
    store.close();
    store = undefined;
    store = new SqliteEfficientCheckpointStorage(database, 131072);
    const recoveredSession = await readBaselineSessionHistory(store, sessionNamespace, 131072, limits, 4096, "host");
    assert.equal(recoveredSession.history.sessionStatus, "playing");
    assert.deepEqual(recoveredSession.history.events.map(row => row.copyBytes()), [firstBaselineEvent, secondSessionEvent]);
    const replay = await adopt(store, "choose.1");
    assert.equal(replay.replayed, true);
    const saved = await readDraftAdoption(store, "candidate-test", 131072);
    assert.deepEqual(saved.project.copyBytes(), changedArchive);
    assert.equal(saved.receipts.length, 1);
    assert.equal((await adopt(store, "choose.2")).state, "conflict");
    await assert.rejects(adopt(store, "choose.1", Buffer.from(JSON.stringify(widerOutcome, null, 2))), errorCode("SDK.IDEMPOTENCY_CONFLICT"));
  } finally {
    store?.close();
    await unlink(database);
    await rmdir(directory);
  }
  await assert.rejects(verifyDraftGenerationPackageScope(base, output, limits, requestBytes, encode(outcome), 4096),
    errorCode("SDK.UNSUPPORTED_FORMAT"));
  const productionPath = "production.json";
  const makeWithProduction = async (scoreMember, notes = "Keep this text") => {
    const scoreIdentity = await scoreMember.identify();
    const production = wrap(JSON.stringify({ profile: "OSTF-Production-Session", profileVersion: "0.8.0-draft.1",
      score: { formatVersion: "6.0.0-draft.1", sha256: scoreIdentity.sha256 }, notes,
      channels: [{ id: "master", kind: "master", audioChannels: 2, gainDb: 0, pan: 0, mute: false, solo: false, soloSafe: false, deviceIds: [] }] }));
    const documents = [{ id: "mix", role: "productionSession", path: productionPath, family: "OSTF-Production-Session",
      version: "0.8.0-draft.1", sha256: (await production.identify()).sha256 }];
    return writeStoredOstfp("score.json", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify({ ...packageManifest,
      score: { ...packageManifest.score, sha256: scoreIdentity.sha256 }, documents })), scoreMember,
      [[path, member], [productionPath, production]], limits).copyBytes();
  };
  const makeScopeArchive = async (scoreMember, notes, assetByte) => {
    const scoreSha = (await scoreMember.identify()).sha256;
    const bytes = wrap(assetByte);
    const { sha256, byteLength } = await bytes.identify();
    const asset = { id: "settings", purpose: "other", uri: "settings.bin", mediaType: "application/octet-stream", sha256, byteLength };
    const production = wrap(JSON.stringify({ profile: "OSTF-Production-Session", profileVersion: "0.8.0-draft.1",
      score: { formatVersion: "6.0.0-draft.1", sha256: scoreSha }, notes, assets: [asset],
      channels: [{ id: "master", kind: "master", audioChannels: 2, gainDb: 0, pan: 0, mute: false,
        solo: false, soloSafe: false, deviceIds: [] }] }));
    const manifest = { ...packageManifest, score: { ...packageManifest.score, sha256: scoreSha },
      documents: [{ id: "mix", path: productionPath, role: "productionSession", family: "OSTF-Production-Session",
        version: "0.8.0-draft.1", sha256: (await production.identify()).sha256 }],
      assets: [{ id: asset.id, path: asset.uri, purpose: asset.purpose, mediaType: asset.mediaType, sha256, sizeBytes: byteLength }],
      bindings: [{ documentPath: productionPath, resourceKind: "productionAsset", resourceId: asset.id, assetId: asset.id }] };
    return writeStoredOstfp("score.json", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(manifest)), scoreMember,
      [[path, member], [productionPath, production], [asset.uri, bytes]], limits).copyBytes();
  };
  const pair = async (project, id) => ({ project, context: encode(await authorDraftEvidence(project, limits, { id, kind: "generation-context" })) });
  const sharedBase = await pair(await makeScopeArchive(score, "Retained", "A"), "scope.base");
  for (const { name, startTick, durationTicks, productionNotes, assetByte, code } of scopeVectors.package) {
    const result = await pair(await makeScopeArchive(changedScore, productionNotes, assetByte), "scope.result");
    const request = encode(await authorDraftGenerationRequest(sharedBase.project, limits, sharedBase.context, 4096,
      { ...requestInput, startTick, durationTicks }));
    const outcome = encode(await authorDraftGenerationOutcome(sharedBase, result, limits, request, 4096, "scope.outcome"));
    const verified = verifyDraftGenerationPackageScope(sharedBase, result, limits, request, outcome, 4096);
    if (code !== null) await assert.rejects(verified, errorCode(code), name);
    else {
      const accepted = await verified;
      assert.deepEqual(accepted.rebound, [productionPath], name);
      assert.deepEqual(accepted.changes, [{ clipId: "lite.clip.1", noteId: "lite.note.1.1", action: "update" }], name);
    }
  }
  const productionBase = await pair(await makeWithProduction(score), "context.production-base");
  const productionCandidate = await pair(await makeWithProduction(changedScore), "context.production-output");
  const productionRequest = encode(await authorDraftGenerationRequest(productionBase.project, limits, productionBase.context, 4096,
    { ...requestInput, durationTicks: 560 }));
  const productionOutcome = encode(await authorDraftGenerationOutcome(productionBase, productionCandidate, limits, productionRequest, 4096, "production.outcome"));
  assert.deepEqual((await verifyDraftGenerationPackageScope(productionBase, productionCandidate, limits, productionRequest, productionOutcome, 4096)).rebound,
    [productionPath]);
  const changedProduction = await pair(await makeWithProduction(changedScore, "Unauthorized change"), "context.production-changed");
  const changedOutcome = encode(await authorDraftGenerationOutcome(productionBase, changedProduction, limits, productionRequest, 4096, "production.changed"));
  await assert.rejects(verifyDraftGenerationPackageScope(productionBase, changedProduction, limits, productionRequest, changedOutcome, 4096),
    errorCode("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(verifyDraftGenerationOutcome(base, output, limits, Buffer.from(JSON.stringify(requested, null, 2)), encode(outcome), 4096),
    errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyDraftGenerationOutcome(base, output, limits, requestBytes, encode({ ...outcome, outputContext: outcome.baseContext }), 4096),
    errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(authorDraftGenerationOutcome(base, { project: archive, context: encode({ ...context, id: "context.other" }) },
    limits, requestBytes, 4096, "outcome.new"), errorCode("SDK.INVALID_STRUCTURE"));
  const stale = { ...requested, scope: { ...requested.scope, ppq: requested.scope.ppq + 1 } };
  await assert.rejects(verifyDraftGenerationRequest(archive, limits, evidence, encode(stale), 4096), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyDraftGenerationRequest(archive, limits, encode(context), encode(requested), 4096), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(authorDraftGenerationRequest(archive, limits, evidence, 4096, { ...requestInput, trackId: "missing" }), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(authorDraftGenerationRequest(archive, limits, evidence, 4096, { ...requestInput, startTick: Number.MAX_SAFE_INTEGER }), errorCode("SDK.INVALID_ARGUMENT"));
  const verify = value => verifyDraftEvidence(archive, limits, Buffer.from(JSON.stringify(value)), 4096);
  for (const key of ["artifact", "score"]) {
    const subject = { ...context.subject, [key]: { ...context.subject[key], sha256: "0".repeat(64) } };
    await assert.rejects(verify({ ...context, subject }), errorCode("SDK.STALE_ARTIFACT"));
  }
  await assert.rejects(verify({ ...context, historicalSource: { id: "source", artifact: context.subject.artifact } }),
    errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verify({ ...claim, assertion: "supported" }), errorCode("SDK.STALE_ARTIFACT"));
  await assert.rejects(verifyDraftEvidence(archive, limits, evidence, evidence.length - 1), errorCode("SDK.RESOURCE_LIMIT"));
  await assert.rejects(authorDraftEvidence(archive, limits, { id: "context.new", kind: "generation-context", historyId: "missing" }),
    errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(inspectDraftHistoryProject(opened, "source", limits), errorCode("SDK.RESOURCE_LIMIT"));
  const historicalLimits = { ...limits, maxMembers: 100, maxExpandedBytes: 2000000 };
  const historical = await inspectDraftHistoryProject(opened, "source", historicalLimits);
  assert.deepEqual(historical.project.archiveIdentity, await member.identify());
  assert.deepEqual(historical.evidenceProfiles.map(item => [item.role, item.path]), [["generation", "generation.json"]]);
  const generation = historical.project.inspection.readMember("generation.json");
  const parsedGeneration = JSON.parse(new TextDecoder().decode(generation.copyBytes()));
  assert.equal(parsedGeneration.score.sha256, (await historical.project.inspection.score.original.identify()).sha256);
  assert.notEqual(parsedGeneration.score.sha256, (await opened.score.original.identify()).sha256);
  await assert.rejects(inspectDraftHistoryProject(opened, "missing", limits), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(inspectDraftHistoryProject(opened, "source", { ...limits, maxArchiveBytes: 1024 }), errorCode("SDK.RESOURCE_LIMIT"));
  for (const name of ["09-reproducibility", "10-generative-portable-project", "12-generation-candidate"]) {
    const evidenceSource = await readFile(new URL(`../../../reference/ostf-5.4.0/examples/${name}.ostfp`, import.meta.url));
    const preflight = await inspectOstfpMigrationSource(evidenceSource, historicalLimits);
    assert.ok(planNativeOstfpMigration(preflight).blockers.some(item => item.code === "draft-evidence-reissue-required"));
  }
  await assert.rejects(inspectOstfp(archive, limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(inspectNativeOstfpDraft(makeArchive({ ...packageManifest, history: [] }), limits), invalid);
});

test("migration preflight preserves legacy bytes and reports missing source dependencies", async () => {
  const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
  const limits = { maxArchiveBytes: 16384, maxExpandedBytes: 16384, maxMembers: 8 };
  const bytes = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
  const legacy = bytes(JSON.stringify({ format: "OSTF", version: "5.3.0", unknown: { payload: 1 } }));
  const standalone = await inspectCoreMigrationSource(legacy.copyBytes(), limits.maxExpandedBytes);
  assert.equal(standalone.inventoryStatus, "declared-only");
  assert.deepEqual(standalone.original.copyBytes(), legacy.copyBytes());
  const current = await inspectCoreMigrationSource(Buffer.from(JSON.stringify({
    ...core, song: { ...core.song, primaryMelodyTrackId: "missing" },
    resources: [{ id: "media", kind: "audio", uri: "urn:media" }],
  })), limits.maxExpandedBytes);
  assert.equal(current.songReferenceDiagnostic.code, "SDK.UNRESOLVED_RESOURCE");
  assert.ok(current.blockers.some(item => item.code === "standalone-resource-unverified"));
  const makePackage = async (score, packageVersion, version, externalAssets) => {
    const manifest = { packageFormat: "OSTFP", packageVersion, projectId: "migration", title: "Migration",
      score: { format: "OSTF", version, path: "score.json", sha256: (await score.identify()).sha256 },
      documents: [], assets: [], bindings: [], ...(externalAssets ? { externalAssets } : {}) };
    return writeStoredOstfp("score.json", bytes("application/vnd.ostf-project+zip"),
      bytes(JSON.stringify(manifest)), score, [], limits);
  };
  const oldZip = await makePackage(legacy, "1.3.0", "5.3.0");
  const oldPackage = await inspectOstfpMigrationSource(oldZip.copyBytes(), limits);
  assert.equal(oldPackage.inventoryStatus, "declared-only");
  assert.deepEqual(oldPackage.original.copyBytes(), oldZip.copyBytes());
  const missing = await makePackage(bytes(JSON.stringify(core)), "1.4.0", "5.4.0",
    [{ id: "absent", uri: "https://example.invalid/asset", purpose: "audioSource", onMissing: "fail", authorizationRequired: true }]);
  const inspected = await inspectOstfpMigrationSource(missing.copyBytes(), limits);
  assert.equal(inspected.packageDiagnostic.code, "SDK.UNRESOLVED_RESOURCE");
  assert.deepEqual(inspected.original.copyBytes(), missing.copyBytes());
  const currentZip = await makePackage(bytes(JSON.stringify(core)), "1.4.0", "5.4.0");
  const plan = planNativeOstfpMigration(await inspectOstfpMigrationSource(currentZip.copyBytes(), limits));
  assert.equal(plan.eligible, true);
  assert.equal(planNativeOstfpMigration(oldPackage).eligible, false);
  assert.equal(planNativeOstfpMigration(inspected).eligible, false);
  assert.equal(await matchesMigrationHistoryMember(plan.original, plan.historyIdentity), true);
  assert.equal(await matchesMigrationHistoryMember(plan.original, { ...plan.historyIdentity, byteLength: 0 }), false);
  assert.equal(await matchesMigrationHistoryMember(plan.original, { ...plan.historyIdentity, sha256: "0".repeat(64) }), false);
  const originalScoreText = JSON.stringify({ ...core, extensions: { opaque: "保持" } }, null, 2).replace('"5.4.0"', '"5.4.\\u0030"');
  const originalScoreBytes = Buffer.from(originalScoreText);
  const standaloneDraft = await migrateCoreToNativeDraft(originalScoreBytes, limits.maxExpandedBytes);
  assert.deepEqual(standaloneDraft.original.copyBytes(), new Uint8Array(originalScoreBytes));
  assert.deepEqual(await standaloneDraft.output.identify(), standaloneDraft.outputIdentity);
  assert.equal(new TextDecoder().decode(standaloneDraft.output.copyBytes()), originalScoreText.replace('"5.4.\\u0030"', '"6.0.0-draft.1"'));
  assert.equal(inspectNativeCoreDraft(standaloneDraft.output.copyBytes(), limits.maxExpandedBytes).version, "6.0.0-draft.1");
  const projection = await projectDraftCoreToBaseline(standaloneDraft.output.copyBytes(), limits.maxExpandedBytes);
  assert.equal(new TextDecoder().decode(projection.output.copyBytes()), originalScoreText.replace('"5.4.\\u0030"', '"5.4.0"'));
  assert.deepEqual(projection.originalIdentity, standaloneDraft.outputIdentity);
  assert.deepEqual(await projection.output.identify(), projection.outputIdentity);
  const escapedDraft = Buffer.from(new TextDecoder().decode(standaloneDraft.output.copyBytes())
    .replace('"6.0.0-draft.1"', '"6.0.0-draft.\\u0031"'));
  await assert.rejects(projectDraftCoreToBaseline(escapedDraft, limits.maxExpandedBytes), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const offsetScore = structuredClone(core);
  offsetScore.version = "6.0.0-draft.1";
  offsetScore.tracks[0].trackType = "mixed";
  const offsetClip = offsetScore.tracks[0].clips[0];
  offsetClip.start = 240;
  offsetClip.notes[0] = { id: "pickup", start: -120, duration: 60, pitch: 60, pitchRole: "fixedTrigger", velocity: 90,
    velocityDeviation: -10, channel: 16 };
  offsetScore.soundSlots.push({ id: "kick", name: "Kick" });
  offsetClip.notes.push({ id: "drum", start: 0, duration: 60, soundSlotId: "kick" });
  const offsetBytes = bytes(JSON.stringify(offsetScore));
  assert.deepEqual(inspectNativeCoreDraft(offsetBytes.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), offsetBytes.copyBytes());
  const voiceScore = structuredClone(core);
  voiceScore.version = "6.0.0-draft.1";
  const track = voiceScore.tracks[0];
  const noteId = track.clips[0].notes[0].id;
  voiceScore.midi = { buses: [{ id: "voice-bus", name: "Voice" }] };
  track.midi = { busId: "voice-bus", mode: "singleChannel", channel: 1 };
  voiceScore.lyrics = { documents: [{ id: "lyrics" }], phrases: [{ id: "phrase", documentId: "lyrics", text: "あ" }],
    units: [{ id: "unit", phraseId: "phrase", text: "あ" }], voices: [{ id: "lead", trackId: track.id, documentId: "lyrics" }],
    alignments: [{ id: "alignment", unitIds: ["unit"], noteIds: [noteId], voiceId: "lead" }] };
  track.clips[0].start = 240;
  track.clips[0].midiEvents = [{ id: "program", start: -120, type: "programChange", program: 0 }];
  track.clips[0].vocalPerformances = [{ id: "performance", voiceId: "lead", noteIds: [noteId],
    phonemeEvents: [{ id: "phoneme", unitId: "unit", noteId, alphabet: "ipa", symbol: "a", start: 320, duration: 120 }],
    pitchCurves: [{ id: "curve", targetNoteId: noteId, unit: "cents", interpolation: "linear", points: [{ at: 320, value: 0 }] }] }];
  voiceScore.specialTracks = { profileVersion: "1.0.0", id: "performers", tracks: [
    { id: "text", name: "Lyrics", kind: "lyrics", documentId: "lyrics", voiceIds: ["lead"] },
    { id: "vocal", name: "Vocal", kind: "vocal", voiceId: "lead" },
    { id: "group", name: "Chorus", kind: "chorus", memberTrackIds: ["vocal"] },
  ] };
  const voiceBytes = bytes(JSON.stringify(voiceScore));
  assert.deepEqual(inspectNativeCoreDraft(voiceBytes.copyBytes(), limits.maxExpandedBytes).original.copyBytes(), voiceBytes.copyBytes());
  for (const [mutate, code] of [[value => { value.tracks[0].midi.busId = "missing"; }, "SDK.UNRESOLVED_RESOURCE"],
    [value => { value.lyrics.units[0].phraseId = "missing"; }, "SDK.UNRESOLVED_RESOURCE"],
    [value => { value.tracks[0].clips[0].midiEvents[0].start = -241; }, "SDK.INVALID_STRUCTURE"],
    [value => { value.tracks[0].clips[0].vocalPerformances[0].phonemeEvents[0].unitId = "missing"; }, "SDK.UNRESOLVED_RESOURCE"],
    [value => { value.tracks[0].clips[0].vocalPerformances[0].pitchCurves[0].targetNoteId = "missing"; }, "SDK.UNRESOLVED_RESOURCE"],
    [value => { value.specialTracks.tracks[2].memberTrackIds = ["text"]; }, "SDK.INVALID_STRUCTURE"],
    [value => { value.tracks[0].clips[0].notes[0].pitchRole = "fixedTrigger"; }, "SDK.INVALID_STRUCTURE"],
    [value => { value.tracks[0].clips[0].vocalPerformances[0].noteIds = ["missing"]; }, "SDK.UNRESOLVED_RESOURCE"]]) {
    const malformed = structuredClone(voiceScore);
    mutate(malformed);
    assert.throws(() => inspectNativeCoreDraft(bytes(JSON.stringify(malformed)).copyBytes(), limits.maxExpandedBytes), errorCode(code));
  }
  for (const [changes, diagnostic] of [[{ start: -241 }, "SDK.INVALID_STRUCTURE"], [{ pitch: 128 }, "SDK.INVALID_STRUCTURE"],
    [{ soundSlotId: "kick" }, "SDK.INVALID_STRUCTURE"], [{ velocityDeviation: 100 }, "SDK.INVALID_STRUCTURE"],
    [{ pitch: undefined, pitchRole: undefined, soundSlotId: "missing" }, "SDK.UNRESOLVED_RESOURCE"]]) {
    const malformed = structuredClone(offsetScore);
    Object.assign(malformed.tracks[0].clips[0].notes[0], changes);
    assert.throws(() => inspectNativeCoreDraft(bytes(JSON.stringify(malformed)).copyBytes(), limits.maxExpandedBytes), errorCode(diagnostic));
  }
  for (const timeline of [{ ...core.timeline, tempoChanges: [] },
    { ...core.timeline, tempoChanges: [{ at: 0, bpm: 0 }] },
    { ...core.timeline, meterChanges: [{ at: 0, numerator: 4, denominator: 4, beatGroups: [2, 1] }] }]) {
    const invalidClock = bytes(JSON.stringify({ ...core, version: "6.0.0-draft.1", timeline }));
    assert.throws(() => inspectNativeCoreDraft(invalidClock.copyBytes(), limits.maxExpandedBytes), errorCode("SDK.INVALID_STRUCTURE"));
  }
  assert.throws(() => inspectNativeCoreDraft(originalScoreBytes, limits.maxExpandedBytes), errorCode("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(migrateCoreToNativeDraft(legacy.copyBytes(), limits.maxExpandedBytes), errorCode("SDK.UNSUPPORTED_FORMAT"));
  await assert.rejects(migrateCoreToNativeDraft(Buffer.from(JSON.stringify({ ...core, resources: [{ id: "unbound" }] })), limits.maxExpandedBytes), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const editable = await makePackage(bytes(originalScoreText), "1.4.0", "5.4.0");
  const migrated = await migrateOstfpToNativeDraft(editable.copyBytes(), limits);
  const baselineProjection = await projectDraftOstfpToBaseline(migrated.output.copyBytes(), limits);
  assert.deepEqual(baselineProjection.omittedHistoryIds, ["source"]);
  assert.equal(baselineProjection.inspection.score.version, "5.4.0");
  assert.deepEqual(baselineProjection.originalIdentity, migrated.outputIdentity);
  assert.deepEqual(await baselineProjection.output.identify(), baselineProjection.outputIdentity);
  assert.ok(!baselineProjection.inspection.memberPaths.includes("history/source.ostfp"));
  const [history] = migrated.inspection.history.entries;
  assert.deepEqual(migrated.inspection.readMember(history.path).copyBytes(), editable.copyBytes());
  assert.equal(new TextDecoder().decode(migrated.inspection.score.original.copyBytes()),
    originalScoreText.replace('"5.4.\\u0030"', '"6.0.0-draft.1"'));
  assert.deepEqual(await migrated.output.identify(), migrated.outputIdentity);
  await assert.rejects(migrateOstfpToNativeDraft(editable.copyBytes(), { ...limits, maxMembers: 3 }), errorCode("SDK.RESOURCE_LIMIT"));
  await assert.rejects(migrateOstfpToNativeDraft(missing.copyBytes(), limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const baseline = await inspectOstfp(currentZip.copyBytes(), limits);
  const manifest = JSON.parse(new TextDecoder().decode(baseline.readMember("manifest.json").copyBytes()));
  const family = "OSTF-Production-Session";
  const path = "production.json";
  const makeProduction = async (hostExtensions, includeDependents = false) => {
    const production = bytes(JSON.stringify({ profile: family, profileVersion: "0.7.0",
      score: { formatVersion: "5.4.0", sha256: manifest.score.sha256 },
      channels: [{ id: "master", kind: "master", audioChannels: 2, gainDb: 0, pan: 0, mute: false, solo: false, soloSafe: false, deviceIds: [] }],
      ...(hostExtensions ? { hostExtensions } : {}) }));
    const documents = [{ id: "mix", role: "productionSession", path, family, version: "0.7.0", sha256: (await production.identify()).sha256 }];
    const members = [[path, production]];
    if (includeDependents) {
      for (const [role, profile, fields] of [
        ["expression", "OSTF-Musical-Expression", { vocabularies: [], resources: [], lanes: [] }],
        ["dsp", "OSTF-Portable-DSP", { graphs: [], resources: [] }],
      ]) {
        const companion = bytes(JSON.stringify({ profile, profileVersion: "1.0.0", id: role, ...fields,
          score: { formatVersion: "5.4.0", sha256: manifest.score.sha256 }, productionSha256: documents.at(-1).sha256 }));
        const memberPath = `${role}.json`;
        documents.unshift({ id: role, role, path: memberPath, family: profile, version: "1.0.0", sha256: (await companion.identify()).sha256 });
        members.unshift([memberPath, companion]);
      }
    }
    return writeStoredOstfp(baseline.scorePath, baseline.readMember("mimetype"), bytes(JSON.stringify({ ...manifest, documents })),
      baseline.score.original, members, limits);
  };
  const productionZip = await makeProduction();
  const moved = await migrateOstfpToNativeDraft(productionZip.copyBytes(), limits);
  const migratedProduction = moved.inspection.readMember(path);
  const movedProduction = JSON.parse(new TextDecoder().decode(migratedProduction.copyBytes()));
  const movedManifest = JSON.parse(new TextDecoder().decode(moved.inspection.readMember("manifest.json").copyBytes()));
  assert.equal(movedProduction.profileVersion, "0.8.0-draft.1");
  assert.equal(movedProduction.score.formatVersion, "6.0.0-draft.1");
  assert.equal(movedProduction.score.sha256, movedManifest.score.sha256);
  assert.equal(movedManifest.documents[0].sha256, (await migratedProduction.identify()).sha256);
  assert.deepEqual(moved.inspection.readMember(moved.inspection.history.entries[0].path).copyBytes(), productionZip.copyBytes());
  const reviewZip = await makeProduction([{ host: "example" }]);
  const review = planNativeOstfpMigration(await inspectOstfpMigrationSource(reviewZip.copyBytes(), limits));
  assert.ok(review.blockers.some(item => item.code === "draft-production-review-required"));
  const withDependents = await makeProduction(undefined, true);
  const rewired = await migrateOstfpToNativeDraft(withDependents.copyBytes(), limits);
  const baseBytes = rewired.output.copyBytes();
  const contextBytes = Buffer.from(JSON.stringify(await authorDraftEvidence(baseBytes, limits,
    { id: "candidate.base", kind: "generation-context" })));
  const requestBytes = Buffer.from(JSON.stringify(await authorDraftGenerationRequest(baseBytes, limits, contextBytes, 4096,
    { id: "candidate.request", trackId: "lite.melody", startTick: 320, durationTicks: 240, instruction: "Propose a note" })));
  const revisedScore = JSON.parse(new TextDecoder().decode(rewired.inspection.score.original.copyBytes()));
  revisedScore.tracks[0].clips[0].notes[0].pitch = 62;
  const candidate = await authorDraftGenerationCandidate({ project: baseBytes, context: contextBytes }, limits, requestBytes,
    Buffer.from(JSON.stringify(revisedScore)), { contextId: "candidate.output", outcomeId: "candidate.outcome", maxDocumentBytes: 4096 });
  assert.deepEqual(new Set(candidate.verification.rebound), new Set([path, "dsp.json", "expression.json"]));
  assert.equal(candidate.verification.changes[0].action, "update");
  const rechecked = await verifyDraftGenerationPackageScope({ project: baseBytes, context: contextBytes },
    { project: candidate.candidate.copyBytes(), context: candidate.context.copyBytes() }, limits,
    requestBytes, candidate.outcome.copyBytes(), 4096);
  assert.deepEqual(rechecked.candidateIdentity, candidate.verification.candidateIdentity);
  const { SqliteEfficientCheckpointStorage } = await importSdk("../storage/sqlite.mjs");
  const adoptionDir = await mkdtemp(join(tmpdir(), "ostf-authored-adoption-"));
  const database = join(adoptionDir, "checkpoint.sqlite");
  const checkpointLimit = 262144;
  const storage = new SqliteEfficientCheckpointStorage(database, checkpointLimit);
  try {
    await initializeDraftAdoption(storage, "authored", baseBytes, limits, checkpointLimit);
    const adopt = id => adoptDraftGenerationCandidate(storage, "authored", checkpointLimit, id,
      { project: baseBytes, context: contextBytes }, { project: candidate.candidate.copyBytes(), context: candidate.context.copyBytes() },
      limits, requestBytes, candidate.outcome.copyBytes(), 4096);
    const accepted = await adopt("accept.1");
    assert.equal(accepted.state, "adopted");
    assert.equal(accepted.replayed, false);
    assert.equal((await adopt("accept.1")).replayed, true);
    assert.equal((await adopt("accept.stale")).state, "conflict");
    const current = await readDraftAdoption(storage, "authored", checkpointLimit);
    assert.deepEqual(current.project.copyBytes(), candidate.candidate.copyBytes());
    assert.equal(current.receipts.length, 1);
  } finally {
    storage.close();
    await unlink(database);
    await rmdir(adoptionDir);
  }
  const actualProduction = await rewired.inspection.readMember(path).identify();
  for (const role of ["dsp", "expression"]) {
    const member = rewired.inspection.readMember(`${role}.json`);
    const value = JSON.parse(new TextDecoder().decode(member.copyBytes()));
    assert.equal(value.profileVersion, "1.1.0-draft.1");
    assert.equal(value.productionSha256, actualProduction.sha256);
    assert.equal(value.score.sha256, (await rewired.inspection.score.original.identify()).sha256);
  }
  const restored = await projectDraftOstfpToBaseline(rewired.output.copyBytes(), limits);
  const restoredProduction = await restored.inspection.readMember(path).identify();
  for (const role of ["dsp", "expression"]) {
    const value = JSON.parse(new TextDecoder().decode(restored.inspection.readMember(`${role}.json`).copyBytes()));
    assert.equal(value.profileVersion, "1.0.0");
    assert.equal(value.productionSha256, restoredProduction.sha256);
    assert.equal(value.score.sha256, (await restored.inspection.score.original.identify()).sha256);
  }
  const withEvidence = await attachDraftPackageEvidence(rewired.output.copyBytes(), limits, "generation", "generation.original", "generation.json", 8192);
  await assert.rejects(projectDraftOstfpToBaseline(withEvidence.copyBytes(), limits), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const evidenceBase = withEvidence.copyBytes();
  const evidenceContext = Buffer.from(JSON.stringify(await authorDraftEvidence(evidenceBase, limits,
    { id: "evidence.base", kind: "generation-context" })));
  const evidenceRequest = Buffer.from(JSON.stringify(await authorDraftGenerationRequest(evidenceBase, limits, evidenceContext, 4096,
    { id: "evidence.request", trackId: "lite.melody", startTick: 320, durationTicks: 240, instruction: "Propose a note" })));
  await assert.rejects(authorDraftGenerationCandidate({ project: evidenceBase, context: evidenceContext }, limits, evidenceRequest,
    Buffer.from(JSON.stringify(revisedScore)), { contextId: "evidence.result", outcomeId: "evidence.outcome", maxDocumentBytes: 4096 }),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && error.message.includes("generation.json"));
  const evidenceLimits = { maxArchiveBytes: 262144, maxExpandedBytes: 262144, maxMembers: 64 };
  const bothEvidence = await attachDraftPackageEvidence(evidenceBase, evidenceLimits,
    "reproducibility", "repro.original", "repro.json", 8192);
  const bothBytes = bothEvidence.copyBytes();
  const bothContext = Buffer.from(JSON.stringify(await authorDraftEvidence(bothBytes, evidenceLimits,
    { id: "both.base", kind: "generation-context" })));
  const bothBase = { project: bothBytes, context: bothContext };
  const bothRequest = Buffer.from(JSON.stringify(await authorDraftGenerationRequest(bothBytes, evidenceLimits, bothContext, 8192,
    { id: "both.request", trackId: "lite.melody", startTick: 320, durationTicks: 240, instruction: "Propose a note" })));
  const evidenceCandidateInput = { contextId: "both.result", outcomeId: "both.outcome", maxDocumentBytes: 8192 };
  await assert.rejects(authorDraftGenerationCandidate(bothBase, evidenceLimits, bothRequest, Buffer.from(JSON.stringify(revisedScore)),
    { ...evidenceCandidateInput, evidenceIds: { generation: "generation.original", reproducibility: "repro.new" } }),
    errorCode("SDK.INVALID_ARGUMENT"));
  const evidenceCandidate = await authorDraftGenerationCandidate(bothBase, evidenceLimits, bothRequest, Buffer.from(JSON.stringify(revisedScore)),
    { ...evidenceCandidateInput, evidenceIds: { generation: "generation.candidate", reproducibility: "repro.candidate" } });
  const evidenceCandidateView = await inspectNativeOstfpDraft(evidenceCandidate.candidate.copyBytes(), evidenceLimits);
  const emittedGeneration = JSON.parse(new TextDecoder().decode(evidenceCandidateView.readMember("generation.json").copyBytes()));
  const emittedRepro = JSON.parse(new TextDecoder().decode(evidenceCandidateView.readMember("repro.json").copyBytes()));
  assert.equal(emittedGeneration.id, "generation.candidate");
  assert.equal(emittedRepro.id, "repro.candidate");
  assert.equal(emittedRepro.assertion, "unknown");
  assert.deepEqual(emittedGeneration.subject, emittedRepro.subject);
  assert.equal(emittedGeneration.subject.score.sha256, (await evidenceCandidateView.score.original.identify()).sha256);
  assert.ok(!emittedGeneration.subject.documents.some(document => document.family === "OSTF-Draft-Package-Evidence"));
  assert.ok(evidenceCandidate.verification.rebound.includes("generation.json") && evidenceCandidate.verification.rebound.includes("repro.json"));
  const evidenceReplay = await verifyDraftGenerationPackageScope(bothBase,
    { project: evidenceCandidate.candidate.copyBytes(), context: evidenceCandidate.context.copyBytes() },
    evidenceLimits, bothRequest, evidenceCandidate.outcome.copyBytes(), 8192);
  assert.deepEqual(evidenceReplay.candidateIdentity, evidenceCandidate.verification.candidateIdentity);
  const edited = await replaceDraftScoreTitleAndReissueEvidence(withEvidence.copyBytes(), limits, "新しい曲名", { generation: "generation.new" }, 8192);
  const editedInspection = await inspectNativeOstfpDraft(edited.output.copyBytes(), limits);
  const asObject = bytes => JSON.parse(new TextDecoder().decode(bytes.copyBytes()));
  const editedManifest = asObject(editedInspection.readMember("manifest.json"));
  assert.equal(editedInspection.score.title, "新しい曲名");
  assert.equal(editedManifest.title, "Migration");
  assert.deepEqual(new Set(edited.rebound), new Set([path, "dsp.json", "expression.json"]));
  const productionDigest = (await editedInspection.readMember(path).identify()).sha256;
  for (const role of ["dsp", "expression"]) {
    const document = asObject(editedInspection.readMember(`${role}.json`));
    assert.equal(document.productionSha256, productionDigest);
    assert.equal(document.score.sha256, editedManifest.score.sha256);
  }
  const recreated = asObject(editedInspection.readMember("generation.json"));
  assert.equal(recreated.subject.score.sha256, editedManifest.score.sha256);
  assert.equal(recreated.subject.documents.find(doc => doc.role === "productionSession").sha256, productionDigest);
  assert.deepEqual(edited.original.copyBytes(), withEvidence.copyBytes());
  for (const [memberPath, corrupt, message] of [[path, document => { document.channels = []; }, "at least one channel"],
    [path, document => { document.channels[0].gainDb = 25; }, "channel fields"],
    [path, document => { document.channels[0].kind = "track"; document.channels[0].trackId = "missing"; }, "Core Track binding"],
    [path, document => { document.channels[0].sends = [{ id: "send", targetChannelId: "bus", gainDb: 0, preFader: false }]; }, "Draft Production send"],
    ["expression.json", document => { delete document.id; }, "Draft Expression"],
    ["dsp.json", document => { document.score.extra = true; }, "Draft Score pin"]]) {
    const sourceView = rewired.inspection;
    const document = asObject(sourceView.readMember(memberPath));
    corrupt(document);
    const replacement = bytes(JSON.stringify(document));
    const manifest = asObject(sourceView.readMember("manifest.json"));
    manifest.documents.find(doc => doc.path === memberPath).sha256 = (await replacement.identify()).sha256;
    const reserved = new Set(["mimetype", "manifest.json", sourceView.scorePath]);
    const members = sourceView.memberPaths.filter(member => !reserved.has(member)).map(member =>
      [member, member === memberPath ? replacement : sourceView.readMember(member)]);
    const invalidDraft = writeStoredOstfp(sourceView.scorePath, sourceView.readMember("mimetype"), bytes(JSON.stringify(manifest)),
      sourceView.score.original, members, limits);
    await assert.rejects(inspectNativeOstfpDraft(invalidDraft.copyBytes(), limits),
      error => errorCode("SDK.INVALID_MANIFEST")(error) && error.message.includes(message));
  }
});

test("complete-byte identities match shared independent vectors", async () => {
  for (const item of vectors.cases) {
    const bytes = new Uint8Array(Buffer.from(item.hex, "hex"));
    assert.deepEqual(await identifyBytes(bytes, bytes.byteLength), {
      sha256: item.sha256,
      byteLength: item.byteLength,
    });
  }
});

test("caller and exported-buffer changes cannot retarget a frozen artifact", async () => {
  const input = new TextEncoder().encode("abc");
  const sequence = ByteSequence.capture(input, 3);
  const pendingIdentity = identifyBytes(input, 3);
  input[0] = 120;
  const exported = sequence.copyBytes();
  exported[1] = 121;
  assert.deepEqual([...sequence.copyBytes()], [97, 98, 99]);
  assert.deepEqual(await pendingIdentity, await sequence.identify());
  assert.equal((await sequence.identify()).sha256, vectors.cases[1].sha256);
});

test("subarray capture identifies only the selected view", async () => {
  const backing = new Uint8Array([0, 97, 98, 99, 255]);
  const sequence = ByteSequence.capture(backing.subarray(1, 4), 3);
  assert.equal((await sequence.identify()).sha256, vectors.cases[1].sha256);
});

test("byte identity does not canonicalize equivalent parsed JSON values", async () => {
  const a = new TextEncoder().encode('{"tempo":120}');
  const b = new TextEncoder().encode('{ "tempo": 120.0 }\n');
  assert.deepEqual(JSON.parse(new TextDecoder().decode(a)), JSON.parse(new TextDecoder().decode(b)));
  assert.notEqual((await identifyBytes(a, 100)).sha256, (await identifyBytes(b, 100)).sha256);
});

test("resource limits and invalid counts reject without a truncated success", () => {
  const source = new Uint8Array([1, 2, 3]);
  assert.throws(() => ByteSequence.capture(source, 2), errorCode("SDK.RESOURCE_LIMIT"));
  for (const value of [-1, 1.5, Number.NaN, Infinity, Number.MAX_SAFE_INTEGER + 1, true]) {
    assert.throws(() => ByteSequence.capture(source, value), errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("range boundaries never silently clamp", () => {
  const sequence = ByteSequence.capture(new Uint8Array([1, 2, 3]), 3);
  assert.deepEqual([...sequence.copyRange(1, 2, 2)], [2, 3]);
  assert.deepEqual([...sequence.copyRange(3, 0, 0)], []);
  assert.throws(() => sequence.copyRange(2, 2, 2), errorCode("SDK.OUT_OF_BOUNDS"));
  assert.throws(() => sequence.copyRange(4, 0, 0), errorCode("SDK.OUT_OF_BOUNDS"));
  assert.throws(() => sequence.copyRange(0, 3, 2), errorCode("SDK.RESOURCE_LIMIT"));
});

test("shared backing is rejected rather than represented as an atomic snapshot", () => {
  if (typeof SharedArrayBuffer !== "undefined") {
    assert.throws(
      () => ByteSequence.capture(new Uint8Array(new SharedArrayBuffer(3)), 3),
      errorCode("SDK.UNSUPPORTED_BUFFER"),
    );
  }
});

const liteVectors = JSON.parse(await readFile(new URL("../../fixtures/lite-cases.json", import.meta.url), "utf8"));

test("Lite conversion matches shared numeric, Unicode and byte-boundary expectations", async () => {
  for (const item of liteVectors.cases) {
    const raw = new TextEncoder().encode(item.sourceJson);
    const convert = (limit) => convertLiteToCore(raw, raw.byteLength, limit, 16);
    if (item.errorCode) {
      await assert.rejects(() => convert(4096), errorCode(item.errorCode), item.id);
      continue;
    }
    const result = await convert(4096);
    const bytes = result.output.copyBytes();
    const text = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
    assert.ok(text.includes(item.title), item.id);
    const core = JSON.parse(text);
    assert.equal(core.song.title, item.title, item.id);
    assert.equal(core.timeline.tempoChanges[0].bpm, item.tempo, item.id);
    const note = core.tracks[0].clips[0].notes[0];
    assert.equal(note.start, item.noteStart, item.id);
    assert.equal(note.duration, item.noteDuration, item.id);
    assert.deepEqual(result.original.copyBytes(), raw, item.id);
    assert.equal(result.outputIdentity.byteLength, bytes.byteLength, item.id);
    assert.deepEqual((await convert(bytes.byteLength)).output.copyBytes(), bytes, item.id);
    await assert.rejects(() => convert(bytes.byteLength - 1), errorCode("SDK.RESOURCE_LIMIT"), item.id);
  }
});

test("practice chart preserves the first note timing and empty lyric phrase", async () => {
  const chart = await readFile(new URL("../../../examples/sdk/practice.ostfl", import.meta.url));
  const locations = { sourceUri: "practice.ostfl", outputUri: "practice.ostf" };
  const expanded = await convertLiteToCore(chart, chart.byteLength, 4096, 16, locations);
  const core = JSON.parse(new TextDecoder().decode(expanded.output.copyBytes()));
  const note = core.tracks[0].clips[0].notes[0];
  assert.deepEqual([core.ppq, core.timeline.duration, note.start, note.duration], [960, 5760, 320, 240]);
  assert.equal(Object.hasOwn(note, "velocity"), false);
  assert.deepEqual(core.harmony.chords.map(chord => chord.id), ["lite.chord.1.1"]);
  assert.deepEqual(core.lyrics.phrases.map(phrase => phrase.text), [""]);
  assert.deepEqual(expanded.report.source, { uri: locations.sourceUri,
    ...await identifyBytes(chart, chart.byteLength), mediaType: "application/json" });
  const restored = await convertCoreToLite(expanded.output.copyBytes(), 4096, 4096, 16);
  assert.deepEqual(JSON.parse(new TextDecoder().decode(restored.output.copyBytes())),
    { ...JSON.parse(chart.toString("utf8")), melodyName: "Melody" });
});

const collapseVectors = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));

function strictScoreLossCases() {
  const { core, additionalTrack, parallelLyrics, writtenPerformance } = collapseVectors;
  const written = structuredClone(core);
  written.tracks[0].clips[0].midiEvents = writtenPerformance.midiEvents;
  written.notation = writtenPerformance.notation;
  return [
    [{ ...core, tracks: [...core.tracks, additionalTrack] }, [["/tracks", "multiple-tracks"]]],
    [{ ...core, song: { ...core.song, primaryLyricDocumentId: "lite.lyrics" }, lyrics: parallelLyrics },
      [["/lyrics/documents", "lyrics-structure"], ["/lyrics/phrases", "lyrics-structure"]]],
    [written, [["/tracks/0/clips/0/midiEvents", "midi-expression"], ["/notation", "notation-data"]]],
  ];
}

test("strict Lite collapse reports actual output and bounded source-only refusals", async () => {
  const { core, canonicalLite, sourceUri, outputUri, refusals } = collapseVectors;
  const encoder = new TextEncoder();
  const convert = (raw) => convertCoreToLite(raw, raw.byteLength, 4096, 128, { sourceUri, outputUri });
  const raw = encoder.encode(JSON.stringify(core));
  const result = await convert(raw);
  const output = result.output.copyBytes();
  assert.deepEqual(JSON.parse(new TextDecoder().decode(output)), canonicalLite);
  assert.equal(result.report.status, "completed");
  assert.equal(result.report.direction, "collapse");
  assert.equal(result.report.policy, "strict");
  assert.deepEqual(result.report.losses, []);
  assert.deepEqual(result.report.source, { uri: sourceUri, ...await identifyBytes(raw, raw.byteLength), mediaType: "application/json" });
  assert.deepEqual(result.report.output, { uri: outputUri, ...await identifyBytes(output, output.byteLength), mediaType: "application/json" });

  for (const { bars, canonical } of collapseVectors.barPatterns) {
    const song = { format: "OSTF-Lite", version: "1.0.0", title: "Cadence",
      sections: [{ name: "A", bars: bars.length, chords: bars }] };
    const input = encoder.encode(JSON.stringify(song));
    const expanded = await convertLiteToCore(input, input.byteLength, 4096, 128);
    const collapsed = await convert(expanded.output.copyBytes());
    const section = JSON.parse(new TextDecoder().decode(collapsed.output.copyBytes())).sections[0];
    if (canonical === null) assert.equal(Object.hasOwn(section, "chords"), false);
    else assert.deepEqual(section.chords, canonical);
    const replay = await convertLiteToCore(collapsed.output.copyBytes(), 4096, 4096, 128);
    assert.deepEqual(replay.output.copyBytes(), expanded.output.copyBytes());
  }

  for (const [score, expected] of strictScoreLossCases()) {
    const input = encoder.encode(JSON.stringify(score));
    const identity = await identifyBytes(input, input.byteLength);
    await assert.rejects(convert(input), error => {
      assert.ok(error instanceof LiteCollapseError);
      assert.equal(error.report.source.sha256, identity.sha256);
      assert.equal(Object.hasOwn(error.report, "output"), false);
      assert.deepEqual(error.report.losses.map(({ pointer, code }) => [pointer, code]), expected);
      return true;
    });
  }
  for (const item of refusals) {
    const changed = structuredClone(core);
    const clip = changed.tracks[0].clips[0];
    const [note] = clip.notes;
    clip.notes = Array.from({ length: item.replacementNotes }, (_, i) => ({ ...note, id: "authored.note." + (i + 1) }));
    const input = encoder.encode(JSON.stringify(changed));
    const identity = await identifyBytes(input, input.byteLength);
    await assert.rejects(() => convert(input), (error) => {
      assert.ok(error instanceof LiteCollapseError, item.id);
      assert.equal(error.truncated, item.truncated);
      assert.equal(error.report.status, "rejected");
      assert.ok(!Object.hasOwn(error.report, "output"));
      assert.deepEqual(error.report.source, { uri: sourceUri, ...identity, mediaType: "application/json" });
      assert.deepEqual(error.report.losses.map(({ code, pointer, documentPath }) => [code, pointer, documentPath]),
        Array.from({ length: item.recordedLosses }, (_, i) =>
          ["identity-change", "/tracks/0/clips/0/notes/" + i + "/id", sourceUri]));
      return true;
    });
  }
});

test("strict OSTFP collapse identifies the archive and reports separate document findings", async () => {
  const { core, canonicalLite, wrapper, sourceUri, outputUri } = collapseVectors;
  const encoder = new TextEncoder();
  const limits = { maxArchiveBytes: 262144, maxExpandedBytes: 262144, maxMembers: 80 };
  const locations = { sourceUri, outputUri };
  const bytes = (text) => ByteSequence.capture(encoder.encode(text), limits.maxExpandedBytes);
  async function packageBytes(score, title, scorePath = wrapper.scorePath, supplementCount = 0) {
    const scoreBytes = bytes(JSON.stringify(score));
    const supplement = bytes("{}");
    const { sha256 } = await supplement.identify();
    const documents = Array.from({ length: supplementCount }, (_, i) => ({
      id: "extra." + i, path: "extra/" + i + ".json", role: "supplement", family: "Example-Supplement", version: "1.0.0", sha256,
    }));
    const manifest = {
      packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: wrapper.projectId, title,
      score: { path: scorePath, format: "OSTF", version: "5.4.0", sha256: (await scoreBytes.identify()).sha256 },
      documents, assets: [], bindings: [],
    };
    return writeStoredOstfp(scorePath, bytes("application/vnd.ostf-project+zip"),
      bytes(JSON.stringify(manifest)), scoreBytes, documents.map(doc => [doc.path, supplement]), limits).copyBytes();
  }
  const convert = (raw) => convertOstfpToLite(raw, limits, wrapper.projectId, 4096, 16, locations);
  const raw = await packageBytes(core, core.song.title);
  const result = await convert(raw);
  assert.deepEqual(JSON.parse(new TextDecoder().decode(result.output.copyBytes())), canonicalLite);
  assert.deepEqual(result.original.copyBytes(), raw);
  assert.deepEqual(result.sourceIdentity, await identifyBytes(raw, raw.byteLength));
  assert.equal(result.report.source.mediaType, "application/vnd.ostf-project+zip");
  const outcome = await sdk.convertOstfpToLiteResult(raw, limits, wrapper.projectId, 4096, 16, locations);
  assert.equal(outcome.status, "complete");
  assert.deepEqual(outcome.report, result.report);
  assert.deepEqual(outcome.candidate.copyBytes(), result.output.copyBytes());
  await assert.rejects(convertOstfpToLite(raw, limits, null, 4096, 16, locations), error => {
    assert.ok(error instanceof LiteCollapseError);
    assert.deepEqual(error.report.losses.map(loss => [loss.documentPath, loss.pointer, loss.code]),
      [["manifest.json", "/projectId", "identity-change"]]);
    return true;
  });

  const annotated = structuredClone(core);
  Object.assign(annotated.song, { subtitle: "Rehearsal", languages: ["ja"] });
  const nested = "music/rehearsal.ostf";
  const nestedProject = await packageBytes(annotated, annotated.song.title, nested);
  const project = (source, fields, id = wrapper.projectId) =>
    projectOstfpToLite(source, limits, id, 4096, 16, fields, locations);
  const fields = ["subtitle", "languages"];
  const projected = await project(nestedProject, fields);
  assert.deepEqual(JSON.parse(new TextDecoder().decode(projected.output.copyBytes())), canonicalLite);
  assert.deepEqual(projected.original.copyBytes(), nestedProject);
  assert.deepEqual(projected.report.source, { uri: sourceUri, ...await identifyBytes(nestedProject, nestedProject.byteLength),
    mediaType: "application/vnd.ostf-project+zip" });
  assert.deepEqual(projected.report.losses.map(l => [l.documentPath, l.pointer, l.severity]),
    fields.map(key => [nested, "/song/" + key, "information-loss"]));
  const companion = await packageBytes(annotated, annotated.song.title, nested, 1);
  for (const [source, omissions, id, expected] of [
    [nestedProject, ["subtitle"], wrapper.projectId, [[nested, "/song/languages"]]],
    [nestedProject, fields, "other", [["manifest.json", "/projectId"]]],
    [companion, fields, wrapper.projectId, [["manifest.json", "/documents"], ["extra/0.json", ""]]],
  ]) {
    await assert.rejects(project(source, omissions, id), error => {
      assert.ok(error instanceof LiteCollapseError);
      assert.equal(error.report.policy, "allow-loss");
      assert.equal(error.report.status, "rejected");
      assert.equal("output" in error.report, false);
      assert.deepEqual(error.report.losses.map(l => [l.documentPath, l.pointer]), expected);
      return true;
    });
  }
  await assert.rejects(project(nestedProject, []), error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
  await assert.rejects(project(nestedProject, fields, null), error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
  await assert.rejects(sdk.convertOstfpToLiteResult(nestedProject, limits, null, 4096, 16, locations, fields),
    error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");

  const changed = structuredClone(core);
  changed.tracks[0].clips[0].notes[0].id = wrapper.differentNoteId;
  await assert.rejects(() => packageBytes(changed, wrapper.differentTitle).then(convert), (error) => {
    assert.ok(error instanceof LiteCollapseError);
    assert.deepEqual(error.report.losses.map(({ documentPath, pointer }) => [documentPath, pointer]), wrapper.expectedRefusals);
    assert.ok(!Object.hasOwn(error.report, "output"));
    return true;
  });

  const scorePath = "arrangement/melody.ostf";
  for (const [score, scoreLosses] of strictScoreLossCases()) {
    const input = await packageBytes(score, wrapper.differentTitle, scorePath);
    const identity = await identifyBytes(input, input.byteLength);
    await assert.rejects(convert(input), error => {
      assert.ok(error instanceof LiteCollapseError);
      assert.deepEqual(error.report.source, { uri: sourceUri, ...identity, mediaType: "application/vnd.ostf-project+zip" });
      assert.equal(Object.hasOwn(error.report, "output"), false);
      assert.deepEqual(error.report.losses.map(({ documentPath, pointer, code }) => [documentPath, pointer, code]),
        [["manifest.json", "/title", "unsupported-field"], ...scoreLosses.map(loss => [scorePath, ...loss])]);
      return true;
    });
  }
  for (const count of [63, 64]) {
    const source = await packageBytes(core, core.song.title, wrapper.scorePath, count);
    await assert.rejects(convert(source), error => {
      assert.ok(error instanceof LiteCollapseError);
      assert.equal(error.truncated, count === 64);
      assert.equal(error.report.losses.length, 64);
      assert.equal(error.report.losses.at(-1).documentPath, "extra/62.json");
      return true;
    });
  }
  for (const { archive, paths, projectId } of collapseVectors.fixedPackageCompanions) {
    const source = await readFile(new URL("../../../reference/ostf-5.4.0/examples/" + archive, import.meta.url));
    const identity = await identifyBytes(source, source.byteLength);
    await assert.rejects(convertOstfpToLite(source, limits, projectId, 4096, 10000, locations), error => {
      assert.ok(error instanceof LiteCollapseError);
      assert.equal(error.truncated, false);
      assert.deepEqual(error.report.source, { uri: sourceUri, ...identity, mediaType: "application/vnd.ostf-project+zip" });
      assert.equal(Object.hasOwn(error.report, "output"), false);
      const omitted = error.report.losses.filter(loss => loss.code === "unsupported-companion");
      assert.deepEqual(omitted.map(loss => [loss.documentPath, loss.pointer]),
        [["manifest.json", "/documents"], ...paths.map(path => [path, ""])]);
      return true;
    });
  }
});

test("allow-loss projection records each explicitly omitted field and preserves original bytes", async () => {
  const { core, canonicalLite, metadataProjection, sourceUri, outputUri } = collapseVectors;
  const changed = structuredClone(core);
  changed.song.subtitle = metadataProjection.subtitle;
  changed.song.languages = metadataProjection.languages;
  const raw = new TextEncoder().encode(JSON.stringify(changed));
  const convert = (fields) => projectCoreToLite(raw, raw.byteLength, 4096, 16, fields, { sourceUri, outputUri });
  const result = await convert(metadataProjection.omit);
  assert.deepEqual(JSON.parse(new TextDecoder().decode(result.output.copyBytes())), canonicalLite);
  assert.deepEqual(result.original.copyBytes(), raw);
  assert.equal(result.report.policy, "allow-loss");
  assert.deepEqual(result.report.losses.map(({ pointer }) => pointer), metadataProjection.expectedPointers);
  const identity = await identifyBytes(raw, raw.byteLength);
  await assert.rejects(() => convert(["subtitle"]), error => {
    assert.ok(error instanceof LiteCollapseError);
    const { report } = error;
    assert.equal(error.pointer, "/song/languages");
    assert.equal(report.policy, "allow-loss");
    assert.equal(report.status, "rejected");
    assert.deepEqual(report.source, { uri: sourceUri, ...identity, mediaType: "application/json" });
    assert.equal("output" in report, false);
    assert.deepEqual(report.losses.map(({ documentPath, pointer, severity }) => [documentPath, pointer, severity]),
      [[sourceUri, "/song/languages", "not-representable"]]);
    assert.match(report.details, /Requested Song omissions: subtitle\./);
    return true;
  });
});

test("Core-to-Lite result keeps invalid requests and limits as SDK errors", async () => {
  const source = new TextEncoder().encode(JSON.stringify(collapseVectors.core));
  const locations = { sourceUri: "source.ostf", outputUri: "chart.ostfl" };
  const convert = sdk.convertCoreToLiteResult;
  await assert.rejects(convert(source, 65536, 4096, 16, locations, []),
    { diagnostic: { code: "SDK.INVALID_ARGUMENT", message: "Specify distinct Song subtitle, description, or languages fields to omit." } });
  await assert.rejects(convert(source, 65536, 0, 16, locations),
    error => error instanceof SdkError && error.diagnostic.code === "SDK.RESOURCE_LIMIT");
  await assert.rejects(convert(Uint8Array.of(123), 65536, 4096, 16, locations),
    error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_JSON");
});

test("installed Lite conversion and package validation enforce edition and precision boundaries", async () => {
  const { convertOstfpToLiteResult } = await importSdk("conversion-entry.js");
  const { validateOstfp, validateEditionOstfp } = await importSdk("validation-entry.js");
  const { core, canonicalLite } = collapseVectors;
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
  const locations = { sourceUri: "rehearsal.ostfp", outputUri: "chart.ostfl" };
  const encode = value => new TextEncoder().encode(value);
  const pack = async (bytes, title) =>
    (await sdk.packageScore(bytes, limits, "rehearsal", title)).original.copyBytes();
  const baseline = await pack(encode(JSON.stringify(core)), core.song.title);
  const candidateScore = await readFile(new URL("../../../examples/sdk/decimal-clocks.candidate.ostf", import.meta.url));
  const candidate = await pack(candidateScore, JSON.parse(candidateScore).song.title);
  const convert = bytes => convertOstfpToLiteResult(bytes, limits, "rehearsal", 4096, 16, locations);

  const baselineReport = await validateOstfp(baseline, limits);
  const candidateReport = await validateEditionOstfp(candidate, limits);
  for (const [report, bytes] of [[baselineReport, baseline], [candidateReport, candidate]]) {
    assert.equal(report.error, null);
    assert.deepEqual(report.diagnostics, []);
    assert.deepEqual(Buffer.from(report.project.original.copyBytes()), Buffer.from(bytes));
  }
  assert.equal((await validateOstfp(candidate, limits)).error.code, "SDK.UNSUPPORTED_FORMAT");
  assert.equal((await validateEditionOstfp(baseline, limits)).error.code, "SDK.UNSUPPORTED_FORMAT");

  const complete = await convert(baseline);
  assert.equal(complete.status, "complete");
  assert.deepEqual(complete.report.losses, []);
  assert.deepEqual(JSON.parse(Buffer.from(complete.candidate.copyBytes())), canonicalLite);
  await assert.rejects(convert(candidate), error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");

  const precise = await pack(encode(JSON.stringify(core).replace('"bpm":120', '"bpm":120.50000000000000001')),
    core.song.title);
  assert.equal((await validateOstfp(precise, limits)).error, null);
  await assert.rejects(convert(precise), error => error.diagnostic.code === "SDK.NUMBER_RANGE");
});

test("Lite reports use the selected file locations at invocation", async () => {
  const encode = value => new TextEncoder().encode(JSON.stringify(value));
  const { canonicalLite, core } = collapseVectors;
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
  const chart = encode(canonicalLite);
  const score = encode(core);
  const annotated = encode({ ...core, song: { ...core.song, subtitle: "Rehearsal" } });
  const wrapper = (await sdk.packageScore(score, limits, "rehearsal", core.song.title)).original.copyBytes();
  const project = (await sdk.packageScore(annotated, limits, "rehearsal", core.song.title)).original.copyBytes();
  const conversions = [
    ["chart.ostfl", loc => convertLiteToCore(chart, 65536, 65536, 512, loc)],
    ["score.ostf", loc => convertCoreToLite(score, 65536, 65536, 512, loc)],
    ["notes.ostf", loc => projectCoreToLite(annotated, 65536, 65536, 512, ["subtitle"], loc)],
    ["wrapper.ostfp", loc => convertOstfpToLite(wrapper, limits, "rehearsal", 65536, 512, loc)],
    ["project.ostfp", loc => projectOstfpToLite(project, limits, "rehearsal", 65536, 512, ["subtitle"], loc)],
  ];
  for (const [sourceUri, convert] of conversions) {
    const host = { sourceUri, outputUri: "first-output.json" };
    const locations = Object.create({
      get sourceUri() { return host.sourceUri; },
      get outputUri() { return host.outputUri; },
    });
    const pending = convert(locations);
    host.sourceUri = "second-input.json";
    host.outputUri = "second-output.json";
    const { report } = await pending;
    assert.equal(report.source.uri, sourceUri);
    assert.equal(report.output.uri, "first-output.json");
    if (sourceUri === "notes.ostf") assert.equal(report.losses[0].documentPath, sourceUri);
    if (sourceUri === "project.ostfp") assert.equal(report.losses[0].documentPath, "score.ostf");
  }
  const locations = { sourceUri: "first-project.ostfp", outputUri: "first-output.json" };
  const refused = convertOstfpToLite(project, limits, "rehearsal", 65536, 512, locations);
  locations.sourceUri = "second-project.ostfp";
  await assert.rejects(refused, error => {
    assert.equal(error.report.source.uri, "first-project.ostfp");
    assert.equal("output" in error.report, false);
    return true;
  });
});

test("inventory response retains envelope and inventory bytes with separate binding evidence", async () => {
  const fixture = JSON.parse(await readFile(new URL("../../fixtures/efficient-inventory-cases.json", import.meta.url), "utf8"));
  const { messageId, inReplyTo, projectId, scorePath, assetPath, assetId, resourceId, mediaType } = fixture;
  const encoder = new TextEncoder();
  const encode = (value) => encoder.encode(JSON.stringify(value));
  const identity = (raw) => identifyBytes(raw, raw.byteLength);
  const asset = encoder.encode(fixture.assetText);
  const assetIdentity = await identity(asset);
  const score = encode({ ...collapseVectors.core, resources: [
    { id: resourceId, kind: "audio", uri: assetPath, mediaType, ...assetIdentity },
  ] });
  const scoreIdentity = await identity(score);
  const manifest = {
    packageFormat: "OSTFP", packageVersion: "1.4.0", projectId, title: collapseVectors.core.song.title,
    score: { path: scorePath, format: "OSTF", version: "5.4.0", sha256: scoreIdentity.sha256 },
    documents: [],
    assets: [{ id: assetId, path: assetPath, purpose: "audioSource", sha256: assetIdentity.sha256,
      mediaType, sizeBytes: assetIdentity.byteLength }],
    bindings: [{ documentPath: scorePath, resourceKind: "coreResource", resourceId, assetId }],
  };
  const manifestBytes = encode(manifest);
  const value = {
    format: "OSTF-Transfer-Inventory", version: "1.0.0", projectId, kind: "full-project", closure: "closed",
    manifestPath: "manifest.json", manifest,
    members: [
      { path: "manifest.json", mediaType: "application/json", blob: await identity(manifestBytes) },
      { path: scorePath, mediaType: "application/json", blob: scoreIdentity },
      { path: assetPath, mediaType, blob: assetIdentity },
    ],
  };
  const inventory = encoder.encode(JSON.stringify(value, null, 2) + "\n");
  const record = { ...(await identity(inventory)), dataBase64: Buffer.from(inventory).toString("base64"), value };
  const message = { protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0",
    messageId, inReplyTo, operation: "inventory", payload: { record } };
  const local = new Map([["manifest.json", ByteSequence.capture(manifestBytes, 4096)],
    [scorePath, ByteSequence.capture(score, 4096)]]);
  const raw = encode(message);
  const result = await inspectEfficientInventoryResponse(raw, 65536, 16384, local);
  assert.equal(result.messageId, messageId);
  assert.equal(result.inReplyTo, inReplyTo);
  assert.deepEqual(result.original.copyBytes(), raw);
  assert.deepEqual(result.inventoryBytes.copyBytes(), inventory);
  assert.deepEqual(result.availability.map(({ path, status }) => [path, status]), fixture.expectedMemberStates);
  assert.deepEqual(result.bindingEvidence.map(({ status }) => status), [fixture.expectedBindingStatus]);
  const fragment = inspectEfficientFragmentRequest(encode({
    protocol: message.protocol, protocolVersion: message.protocolVersion, messageId: "fragment.1",
    operation: "fragmentRequest", payload: {
      inventory: result.inventoryIdentity, maxBytes: 4096, includeDeclaredDependencies: true,
      selectors: [
        { id: "title", documentPath: scorePath, pointer: "/song/title", purpose: "context" },
        { id: "missing", documentPath: scorePath, pointer: "/tracks/01", purpose: "context" },
        { id: "resource", documentPath: scorePath, pointer: "/resources/0", purpose: "dependency" },
        { id: "track", documentPath: scorePath, pointer: "/tracks/0", purpose: "target",
          entity: { domain: "core", type: "track", id: "lite.melody" } },
      ],
    },
  }), 4096, 8);
  const payload = JSON.parse(new TextDecoder().decode((await resolveEfficientFragment(fragment, result, local, 4096)).copyBytes()));
  assert.equal(payload.entries[0].value, manifest.title);
  assert.equal(payload.entries[0].documentSha256, scoreIdentity.sha256);
  assert.equal(payload.omissions[0].reason, "not-found");
  assert.equal(payload.selectionComplete, false);
  assert.equal(payload.dependencyClosure, "incomplete");
  assert.equal(payload.entries[2].value.id, "lite.melody");
  const response = { protocol: message.protocol, protocolVersion: message.protocolVersion,
    messageId: "fragment.reply", inReplyTo: fragment.messageId, operation: "fragment", payload };
  const inspected = inspectEfficientFragmentResponse(encode(response), 4096, fragment, result);
  assert.equal(inspected.entryCount, 3);
  assert.equal(inspected.omissionCount, 1);
  assert.deepEqual(payload.dependencyMembers, [{ path: assetPath, mediaType, blob: assetIdentity }]);
  const verified = await verifyEfficientFragmentValues(encode(response), 4096, fragment, result, local);
  assert.deepEqual(verified.valueEvidence.map(({ status }) => status), ["verified", "verified", "verified"]);
  const altered = structuredClone(response);
  altered.payload.entries[0].value = "different title";
  const mismatch = await verifyEfficientFragmentValues(encode(altered), 4096, fragment, result, local);
  assert.equal(mismatch.valueEvidence[0].status, "value-mismatch");
  assert.throws(() => inspectEfficientFragmentResponse(encode({
    ...response, payload: { ...payload, entries: [...payload.entries, payload.entries[0]] },
  }), 4096, fragment, result), errorCode("SDK.INVALID_STRUCTURE"));
  await assert.rejects(() => resolveEfficientFragment(fragment, result, local, 1), errorCode("SDK.RESOURCE_LIMIT"));
  const bind = async (value) => {
    const bytes = encoder.encode(JSON.stringify(value, null, 2));
    return { ...(await identity(bytes)), dataBase64: Buffer.from(bytes).toString("base64"), value };
  };
  const snapshot = await bind({ ...value, kind: "musical-snapshot" });
  const pin = { sha256: snapshot.sha256, byteLength: snapshot.byteLength };
  const proposalValue = {
    id: "proposal.1", origin: "authored-fixture", baseInventory: pin, resultInventory: pin,
    documents: [], assets: [], recipes: [{
      output: assetIdentity, segments: [{ kind: "literal", ...assetIdentity, dataBase64: Buffer.from(asset).toString("base64") }],
    }],
  };
  const propose = async (value, inventories, localDocuments) => inspectEfficientProposal(encode({
    protocol: message.protocol, protocolVersion: message.protocolVersion, messageId: "propose.1", operation: "propose",
    payload: { transactionId: "transaction.1", idempotencyKey: "retry key", proposal: await bind(value), inventories },
  }), 65536, 16384, 16384, [], localDocuments);
  const proposal = await propose(proposalValue, [snapshot]);
  assert.equal(proposal.baseInventoryPresent, true);
  assert.equal(proposal.resultInventoryPresent, true);
  assert.equal(proposal.recipeOutputsChecked, true);
  assert.equal(proposal.memberChangesChecked, true);
  const proposalMessage = encode({ protocol: message.protocol, protocolVersion: message.protocolVersion,
    messageId: "stage.1", operation: "propose",
    payload: { transactionId: "transaction.1", idempotencyKey: "retry key",
      proposal: await bind(proposalValue), inventories: [snapshot] } });
  const stagingLimits = { maxArchiveBytes: 16384, maxExpandedBytes: 16384, maxMembers: 8 };
  const held = new Map([
    [(await identity(manifestBytes)).sha256, ByteSequence.capture(manifestBytes, 4096)],
    [scoreIdentity.sha256, ByteSequence.capture(score, 4096)],
  ]);
  const check = () => checkEfficientProposalResources(proposalMessage, 65536, 16384, 16384, [], held, stagingLimits);
  const waiting = await check();
  assert.deepEqual(waiting.missingBlobs, [assetIdentity]);
  const transactions = new EfficientTransactionStore(1, "caller.service");
  const initial = transactions.retain(proposal, waiting);
  assert.equal(initial.phase, "waiting-resources");
  assert.throws(() => transactions.accept(proposal.transactionId, proposal.proposalIdentity),
    errorCode("SDK.INVALID_ARGUMENT"));
  assert.strictEqual(transactions.refresh(proposal.transactionId, waiting), initial);
  held.set(assetIdentity.sha256, ByteSequence.capture(asset, 4096));
  const preflight = await check();
  assert.equal(preflight.state, "local-checks-passed");
  assert.strictEqual(transactions.retain(proposal, preflight), initial);
  const localReady = transactions.refresh(proposal.transactionId, preflight);
  assert.deepEqual([localReady.phase, localReady.sequence], ["awaiting-host", 1]);
  assert.throws(() => makeEfficientProposalStatus(localReady, "status.early", 4096), errorCode("SDK.INVALID_ARGUMENT"));
  const ready = transactions.accept(proposal.transactionId, proposal.proposalIdentity);
  assert.deepEqual([ready.phase, ready.sequence], ["ready", 2]);
  assert.strictEqual(transactions.accept(proposal.transactionId, proposal.proposalIdentity), ready);
  const checkpoint = transactions.checkpoint(4096).copyBytes();
  const restored = EfficientTransactionStore.restore(checkpoint, 4096, 1, "caller.service");
  assert.equal(restored.query(proposal.transactionId, proposal.proposalIdentity).phase, "awaiting-host");
  assert.throws(() => restored.accept(proposal.transactionId, proposal.proposalIdentity), errorCode("SDK.INVALID_ARGUMENT"));
  assert.equal(restored.refresh(proposal.transactionId, waiting).phase, "awaiting-host");
  restored.refresh(proposal.transactionId, preflight);
  assert.equal(restored.accept(proposal.transactionId, proposal.proposalIdentity).sequence, 3);
  assert.throws(() => EfficientTransactionStore.restore(checkpoint, 4096, 1, "other.service"),
    errorCode("SDK.INVALID_STRUCTURE"));
  const duplicate = JSON.parse(new TextDecoder().decode(checkpoint));
  duplicate.records.push(duplicate.records[0]);
  assert.throws(() => EfficientTransactionStore.restore(encode(duplicate), 4096, 2, "caller.service"),
    errorCode("SDK.INVALID_STRUCTURE"));
  assert.throws(() => transactions.retain({ ...proposal, idempotencyKey: "another key" }, preflight),
    errorCode("SDK.IDEMPOTENCY_CONFLICT"));
  const requestPayload = { transactionId: proposal.transactionId, proposalSha256: proposal.proposalIdentity.sha256 };
  const transactionRequest = (operation) => encode({
    protocol: message.protocol, protocolVersion: message.protocolVersion,
    messageId: operation + ".1", operation, payload: requestPayload,
  });
  const query = inspectEfficientTransactionRequest(transactionRequest("statusRequest"), 4096, "statusRequest");
  assert.strictEqual(transactions.queryDigest(query.transactionId, query.proposalSha256), ready);
  assert.throws(() => transactions.queryDigest(query.transactionId, "0".repeat(64)), errorCode("SDK.STALE_ARTIFACT"));
  const status = JSON.parse(new TextDecoder().decode(makeEfficientProposalStatus(ready, "status.1", 4096, query.messageId).copyBytes()));
  assert.equal(status.inReplyTo, query.messageId);
  assert.equal(status.payload.state, "ready");
  assert.deepEqual(status.payload.missingBlobs, []);
  const discard = inspectEfficientTransactionRequest(transactionRequest("discard"), 4096, "discard");
  const retained = transactions.queryDigest(discard.transactionId, discard.proposalSha256);
  const ended = transactions.end(discard.transactionId, retained.proposal, "discarded", "host discarded");
  const discarded = JSON.parse(new TextDecoder().decode(makeEfficientProposalStatus(ended, "status.2", 4096, discard.messageId).copyBytes()));
  assert.equal(discarded.payload.diagnostics[0].code, "already-terminal");
  assert.equal(discarded.payload.sequence, 3);
  const inspectStatus = (wire) => inspectEfficientProposalStatus(encode(wire), 4096);
  const receivedReady = inspectStatus(status);
  const receivedDiscarded = inspectStatus(discarded);
  assert.strictEqual(advanceEfficientProposalStatus(receivedReady, receivedDiscarded), receivedDiscarded);
  assert.strictEqual(advanceEfficientProposalStatus(receivedDiscarded, receivedReady), receivedDiscarded);
  assert.strictEqual(advanceEfficientProposalStatus(receivedReady, inspectStatus({ ...status, messageId: "repeat.1" })), receivedReady);
  assert.throws(() => advanceEfficientProposalStatus(receivedDiscarded, inspectStatus({
    ...status, payload: { ...status.payload, sequence: 3 },
  })), errorCode("SDK.INVALID_STRUCTURE"));
  assert.throws(() => advanceEfficientProposalStatus(receivedDiscarded, inspectStatus({
    ...status, payload: { ...status.payload, sequence: 4 },
  })), errorCode("SDK.INVALID_STRUCTURE"));
  assert.deepEqual([ended.phase, ended.sequence], ["discarded", 3]);
  assert.strictEqual(transactions.retain(proposal, preflight), ended);
  const restoredEnded = EfficientTransactionStore.restore(transactions.checkpoint(4096).copyBytes(), 4096, 1, "caller.service");
  assert.deepEqual(restoredEnded.retain(proposal, preflight), ended);
  assert.strictEqual(transactions.refresh(proposal.transactionId, waiting), ended);
  assert.throws(() => transactions.retain({ ...proposal, transactionId: "other", idempotencyKey: "other" }, preflight),
    errorCode("SDK.RESOURCE_LIMIT"));
  held.set(assetIdentity.sha256, ByteSequence.capture(encoder.encode("broken"), 4096));
  await assert.rejects(check, errorCode("SDK.INVALID_STRUCTURE"));
  const changedAsset = await identity(encoder.encode("new asset"));
  const changedView = structuredClone(snapshot.value);
  Object.assign(changedView.manifest.assets[0], { sha256: changedAsset.sha256, sizeBytes: changedAsset.byteLength });
  changedView.members.find((member) => member.path === assetPath).blob = changedAsset;
  changedView.members.find((member) => member.path === "manifest.json").blob = await identity(encode(changedView.manifest));
  const changedSnapshot = await bind(changedView);
  const resultInventory = { sha256: changedSnapshot.sha256, byteLength: changedSnapshot.byteLength };
  const undeclared = { ...proposalValue, resultInventory, recipes: [] };
  await assert.rejects(() => propose(undeclared, [snapshot, changedSnapshot]), errorCode("SDK.INVALID_STRUCTURE"));
  const declared = { ...undeclared, assets: [{
    path: assetPath, operation: "replace", expectedSha256: assetIdentity.sha256, resultSha256: changedAsset.sha256,
  }] };
  assert.equal((await propose(declared, [snapshot, changedSnapshot])).memberChangesChecked, true);
  await assert.rejects(() => propose({ ...proposalValue, documents: [{
    path: scorePath, operation: "replace", expectedSha256: scoreIdentity.sha256, resultSha256: scoreIdentity.sha256,
    allowedPointers: ["/song/~3"], protectedPointers: [],
  }] }, []), errorCode("SDK.INVALID_STRUCTURE"));
  assert.equal((await propose(proposalValue, [])).recipeOutputsChecked, false);
  const revisedCore = JSON.parse(new TextDecoder().decode(score));
  revisedCore.song.title = "proposed title";
  const revisedScore = encode(revisedCore);
  const revisedIdentity = await identity(revisedScore);
  const revisedView = structuredClone(snapshot.value);
  revisedView.manifest.score.sha256 = revisedIdentity.sha256;
  revisedView.members.find((member) => member.path === scorePath).blob = revisedIdentity;
  revisedView.members.find((member) => member.path === "manifest.json").blob = await identity(encode(revisedView.manifest));
  const revisedSnapshot = await bind(revisedView);
  const documentChange = { path: scorePath, operation: "replace", expectedSha256: scoreIdentity.sha256,
    resultSha256: revisedIdentity.sha256, allowedPointers: ["/song/title"], protectedPointers: ["/ppq"] };
  const revision = { ...proposalValue, recipes: [], resultInventory: {
    sha256: revisedSnapshot.sha256, byteLength: revisedSnapshot.byteLength,
  }, documents: [documentChange] };
  const documents = { before: new Map([[scorePath, ByteSequence.capture(score, 4096)]]),
    after: new Map([[scorePath, ByteSequence.capture(revisedScore, 4096)]]) };
  assert.deepEqual((await propose(revision, [snapshot, revisedSnapshot], documents)).documentScopes,
    [{ path: scorePath, status: "checked" }]);
  assert.deepEqual((await propose(revision, [snapshot, revisedSnapshot])).documentScopes,
    [{ path: scorePath, status: "not-available" }]);
  await assert.rejects(() => propose({ ...revision, documents: [{ ...documentChange, protectedPointers: ["/song"] }] },
    [snapshot, revisedSnapshot], documents), errorCode("SDK.INVALID_STRUCTURE"));
  await assert.rejects(() => propose({ ...revision, documents: [{ ...documentChange, allowedPointers: ["/timeline"] }] },
    [snapshot, revisedSnapshot], documents), errorCode("SDK.INVALID_STRUCTURE"));
  const copySource = encoder.encode("!" + new TextDecoder().decode(revisedScore));
  const copyIdentity = await identity(copySource);
  const manifestResult = encode(revisedView.manifest);
  const manifestIdentity = await identity(manifestResult);
  const withRecipes = { ...revision, recipes: [
    { output: revisedIdentity, segments: [
      { kind: "copy", source: copyIdentity, offset: 1, byteLength: revisedScore.byteLength },
    ] },
    { output: manifestIdentity, segments: [
      { kind: "literal", ...manifestIdentity, dataBase64: Buffer.from(manifestResult).toString("base64") },
    ] },
  ] };
  held.set(assetIdentity.sha256, ByteSequence.capture(asset, 4096));
  const recipeMessage = encode({ protocol: message.protocol, protocolVersion: message.protocolVersion,
    messageId: "recipe.1", operation: "propose", payload: { transactionId: "transaction.recipe",
      idempotencyKey: "recipe key", proposal: await bind(withRecipes), inventories: [snapshot, revisedSnapshot] } });
  const checkRecipes = () => checkEfficientProposalResources(recipeMessage, 65536, 16384, 16384, [], held, stagingLimits);
  assert.deepEqual((await checkRecipes()).missingBlobs, [copyIdentity]);
  held.set(copyIdentity.sha256, ByteSequence.capture(copySource, 4096));
  const reconstructed = await checkRecipes();
  assert.equal(reconstructed.state, "local-checks-passed");
  assert.deepEqual(reconstructed.documentScopes, [{ path: scorePath, status: "checked" }]);
  assert.equal(held.has(revisedIdentity.sha256), false);
  const candidate = await inspectEfficientProposal(recipeMessage, 65536, 16384, 16384);
  const commitTransactions = new EfficientTransactionStore(2, "commit.host");
  commitTransactions.retain(candidate, reconstructed);
  commitTransactions.accept(candidate.transactionId, candidate.proposalIdentity);
  const host = new EfficientCommitHost(candidate.baseInventory, 4);
  let authorizationChecks = 0;
  const receipt = host.commit(commitTransactions, candidate, "commit-key", () => {
    authorizationChecks++;
    return true;
  });
  assert.equal(receipt.outcome, "applied");
  const commit = inspectEfficientCommitRequest(encode({
    protocol: message.protocol, protocolVersion: message.protocolVersion, messageId: "commit.1", operation: "commit",
    payload: { transactionId: candidate.transactionId, proposalSha256: candidate.proposalIdentity.sha256,
      idempotencyKey: "commit-key" },
  }), 4096);
  const resultWire = makeEfficientCommitResult(commit, "commit.reply", 4096, revisedSnapshot.sha256,
    { outcome: receipt.outcome, resultInventorySha256: receipt.resultInventorySha256, diagnostics: [] });
  assert.equal(inspectEfficientCommitResult(resultWire.copyBytes(), 4096, commit, revisedSnapshot.sha256).outcome, "applied");
  assert.throws(() => inspectEfficientCommitResult(resultWire.copyBytes(), 4096, commit, "0".repeat(64)),
    errorCode("SDK.INVALID_STRUCTURE"));
  const uncertainWire = makeEfficientCommitResult(commit, "commit.unknown", 4096, revisedSnapshot.sha256,
    { outcome: "unknown", diagnostics: [{ code: "outcome-unknown", message: "Recover from retained state." }] });
  assert.equal(inspectEfficientCommitResult(uncertainWire.copyBytes(), 4096, commit, revisedSnapshot.sha256).outcome, "unknown");
  assert.throws(() => makeEfficientCommitResult(commit, "commit.unknown", 4096, revisedSnapshot.sha256,
    { outcome: "unknown", diagnostics: [{ code: "internal-error", message: "Missing outcome evidence." }] }),
    errorCode("SDK.INVALID_STRUCTURE"));
  assert.equal(host.current().inventoryIdentity.sha256, revisedSnapshot.sha256);
  assert.equal(commitTransactions.query(candidate.transactionId, candidate.proposalIdentity).phase, "applied");
  assert.strictEqual(host.commit(commitTransactions, candidate, "commit-key", () => false), receipt);
  assert.equal(authorizationChecks, 1);
  assert.equal(commitTransactions.end(candidate.transactionId, candidate.proposalIdentity, "discarded", "late discard").phase, "applied");
  const other = { ...candidate, transactionId: "transaction.stale", idempotencyKey: "stale key" };
  commitTransactions.retain(other, reconstructed);
  commitTransactions.accept(other.transactionId, other.proposalIdentity);
  assert.equal(host.commit(commitTransactions, other, "new-key", () => true).diagnostic, "stale-base");
  assert.throws(() => host.commit(commitTransactions, other, "commit-key", () => true), errorCode("SDK.IDEMPOTENCY_CONFLICT"));
  const joint = host.checkpoint(commitTransactions, 16384).copyBytes();
  const recovered = EfficientCommitHost.restore(joint, 16384, 4, 2, "commit.host", host.current());
  assert.equal(recovered.transactions.query(candidate.transactionId, candidate.proposalIdentity).phase, "applied");
  assert.deepEqual(recovered.host.commit(recovered.transactions, candidate, "commit-key", () => false), receipt);
  assert.equal(recovered.host.recover(candidate.transactionId, candidate.proposalIdentity.sha256, "unknown-key").outcome, "unknown");
  assert.throws(() => EfficientCommitHost.restore(joint, 16384, 4, 2, "commit.host", candidate.baseInventory),
    errorCode("SDK.INVALID_STRUCTURE"));
  const broken = JSON.parse(new TextDecoder().decode(joint));
  broken.receipts = broken.receipts.filter((item) => item.outcome !== "applied");
  assert.throws(() => EfficientCommitHost.restore(encode(broken), 16384, 4, 2, "commit.host", host.current()),
    errorCode("SDK.INVALID_STRUCTURE"));
  const foreignRecipe = structuredClone(proposalValue);
  foreignRecipe.recipes[0].output.sha256 = "0".repeat(64);
  await assert.rejects(() => propose(foreignRecipe, [snapshot]), errorCode("SDK.INVALID_STRUCTURE"));
  message.payload.record.value = { ...value, kind: "musical-snapshot" };
  await assert.rejects(() => inspectEfficientInventoryResponse(encode(message), 65536, 16384),
    errorCode("SDK.INVALID_STRUCTURE"));
});

test("authorized blob range replies reproduce fixed Efficient Exchange transfers", async () => {
  const fixture = JSON.parse(await readFile(new URL("../../../reference/ostf-5.4.0/examples/08-efficient-exchange.json", import.meta.url)));
  const messages = fixture.scenarios.flatMap(scenario => scenario.messages);
  const limits = { maxBlobBytes: 1024, maxChunkBytes: 400, maxMessageBytes: 2048 };
  const encode = value => Buffer.from(JSON.stringify(value));
  for (const replyId of ["ex-004", "ex-010"]) {
    const expected = messages.find(message => message.messageId === replyId);
    const request = messages.find(message => message.messageId === expected.inReplyTo);
    const blob = fixture.artifacts.find(row => row.sha256 === request.payload.blob.sha256);
    const original = sdk.ByteSequence.capture(Buffer.from(blob.dataBase64, "base64"), limits.maxBlobBytes);
    let calls = 0;
    const authorize = async inspected => {
      calls++;
      assert.deepEqual(inspected.blob, request.payload.blob);
      assert.equal(inspected.offset, request.payload.offset);
      assert.equal(inspected.byteLength, request.payload.byteLength);
      return original;
    };
    const serve = (resolver, bounds = limits) => sdk.readBlobRange(encode(request), replyId, resolver, bounds);
    const reply = await serve(authorize);
    assert.deepEqual(JSON.parse(Buffer.from(reply.copyBytes())), expected);
    assert.deepEqual((await serve(authorize, { ...limits, maxMessageBytes: reply.byteLength })).copyBytes(), reply.copyBytes());
    for (const smaller of [{ maxMessageBytes: reply.byteLength - 1 }, { maxChunkBytes: request.payload.byteLength - 1 },
      { maxBlobBytes: original.byteLength - 1 }]) {
      await assert.rejects(serve(authorize, { ...limits, ...smaller }), errorCode("SDK.RESOURCE_LIMIT"));
    }
    assert.equal(calls, 2);
    await assert.rejects(serve(() => null), errorCode("SDK.UNRESOLVED_RESOURCE"));
    const altered = original.copyBytes();
    altered[altered.length - 1] ^= 1;
    await assert.rejects(serve(() => sdk.ByteSequence.capture(altered, original.byteLength)), errorCode("SDK.INVALID_STRUCTURE"));
  }
  const empty = sdk.ByteSequence.capture(new Uint8Array(), 0);
  const request = encode({ protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0", operation: "blobRequest",
    messageId: "empty", payload: { blob: await empty.identify(), offset: 0, byteLength: 0 } });
  const reply = await sdk.readBlobRange(request, "empty-reply", () => empty, { ...limits, maxBlobBytes: 0, maxChunkBytes: 0 });
  const checked = await sdk.restoreEfficientBlobChunk(request, reply.copyBytes(), limits.maxMessageBytes, 0);
  assert.equal(checked.chunk.byteLength, 0);
});

test("blob assembly follows the shared coverage and identity vectors", async () => {
  const vectors = JSON.parse(await readFile(new URL("../../fixtures/efficient-blob-cases.json", import.meta.url), "utf8"));
  const encoder = new TextEncoder();
  const encode = (value) => encoder.encode(JSON.stringify(value));
  const protocol = { protocol: "OSTF-Efficient-Exchange", protocolVersion: "1.0.0" };
  for (const item of vectors.cases) {
    const whole = encoder.encode(item.whole);
    const blob = await identifyBytes(whole, whole.byteLength);
    const chunks = [];
    const requests = [];
    for (const [i, [offset, content]] of item.pieces.entries()) {
      const bytes = encoder.encode(content);
      const range = { blob, offset, byteLength: bytes.byteLength };
      const messageId = "request." + i;
      const request = inspectEfficientBlobRequest(encode({ ...protocol, messageId, operation: "blobRequest", payload: range }), 4096, 32);
      requests.push(request.original.copyBytes());
      const { sha256 } = await identifyBytes(bytes, bytes.byteLength);
      chunks.push(await inspectEfficientBlobChunk(encode({ ...protocol, messageId: "reply." + i, inReplyTo: messageId,
        operation: "blobChunk", payload: { ...range, chunkSha256: sha256, dataBase64: Buffer.from(bytes).toString("base64") } }),
      4096, request));
    }
    const assemble = () => assembleEfficientBlob(blob, chunks, 32, 8);
    if (item.incompletePrefix !== undefined) {
      await assert.rejects(
        () => assembleEfficientBlob(blob, chunks.slice(0, item.incompletePrefix), 32, 8),
        (error) => errorCode("SDK.INVALID_STRUCTURE")(error) && error.message.includes("incomplete"),
        item.id,
      );
      await assert.rejects(
        () => restoreEfficientBlobChunk(requests[1], chunks[0].original.copyBytes(), 4096, 32),
        (error) => errorCode("SDK.INVALID_STRUCTURE")(error) && error.message.includes("/inReplyTo"),
        item.id,
      );
      for (let i = 0; i < item.incompletePrefix; i++) {
        chunks[i] = await restoreEfficientBlobChunk(requests[i], chunks[i].original.copyBytes(), 4096, 32);
      }
    }
    if (item.error) {
      const text = { overlap: "overlapping", coverage: "incomplete", "whole-digest": "/blob/sha256" }[item.error];
      await assert.rejects(assemble, (error) => errorCode("SDK.INVALID_STRUCTURE")(error) && error.message.includes(text), item.id);
    } else {
      assert.equal(new TextDecoder().decode((await assemble()).copyBytes()), item.expected, item.id);
    }
  }
});

test("BlobRecipe verifies copy source, literal bytes and complete result", async () => {
  const encoder = new TextEncoder();
  const source = ByteSequence.capture(encoder.encode("abcdef"), 6);
  const sourceIdentity = await source.identify();
  const literal = encoder.encode("!");
  const output = encoder.encode("bc!");
  const recipe = {
    output: await identifyBytes(output, output.byteLength),
    segments: [
      { kind: "copy", source: sourceIdentity, offset: 1, byteLength: 2 },
      { kind: "literal", ...(await identifyBytes(literal, literal.byteLength)), dataBase64: "IQ==" },
    ],
  };
  const inputs = new Map([[sourceIdentity.sha256, source]]);
  const reconstruct = (value, blobs = inputs, maxOutput = 3) =>
    reconstructEfficientBlobRecipe(encoder.encode(JSON.stringify(value)), 4096, maxOutput, 2, blobs);
  assert.deepEqual((await reconstruct(recipe)).copyBytes(), output);
  await assert.rejects(() => reconstruct(recipe, new Map()), errorCode("SDK.UNRESOLVED_RESOURCE"));
  await assert.rejects(() => reconstruct(recipe, inputs, 2), errorCode("SDK.RESOURCE_LIMIT"));
  const aliased = new Map([[sourceIdentity.sha256, ByteSequence.capture(encoder.encode("xbcdef"), 6)]]);
  await assert.rejects(() => reconstruct(recipe, aliased), errorCode("SDK.INVALID_STRUCTURE"));
  const wrongLiteral = structuredClone(recipe);
  wrongLiteral.segments[1].dataBase64 = "Ig==";
  await assert.rejects(() => reconstruct(wrongLiteral), errorCode("SDK.INVALID_STRUCTURE"));
  const wrongResult = { ...recipe, output: { ...recipe.output, sha256: "0".repeat(64) } };
  await assert.rejects(() => reconstruct(wrongResult), errorCode("SDK.INVALID_STRUCTURE"));
});

test("SQLite checkpoint CAS survives a reopen and reconciles uncertain acknowledgement", async () => {
  const { SqliteEfficientCheckpointStorage } = await importSdk("../storage/sqlite.mjs");
  const directory = await mkdtemp(join(tmpdir(), "ostf-checkpoint-"));
  const path = join(directory, "checkpoint.sqlite");
  const encode = (text) => ByteSequence.capture(new TextEncoder().encode(text), 64);
  let storage;
  try {
    storage = new SqliteEfficientCheckpointStorage(path, 64);
    const first = await saveEfficientCheckpoint(storage, "session", undefined, encode("first"), 64);
    assert.deepEqual(first, { state: "saved", revision: "1", reconciled: false });
    assert.deepEqual(await saveEfficientCheckpoint(storage, "session", undefined, encode("stale"), 64), { state: "conflict" });
    const disconnected = {
      read: (namespace) => storage.read(namespace),
      replace: async (...args) => {
        await storage.replace(...args);
        throw new Error("lost acknowledgement");
      },
    };
    const second = await saveEfficientCheckpoint(disconnected, "session", first.revision, encode("second"), 64);
    assert.deepEqual(second, { state: "saved", revision: "2", reconciled: true });
    const unavailable = { read: async () => undefined, replace: async () => { throw new Error("unavailable"); } };
    assert.deepEqual(await saveEfficientCheckpoint(unavailable, "session", second.revision, encode("third"), 64),
      { state: "unknown" });
    const reused = {
      revision: second.revision,
      get bytes() {
        queueMicrotask(() => { this.revision = "other-revision"; });
        return encode("second");
      },
    };
    let writes = 0;
    let reads = 0;
    const reuseAfterRead = {
      replace: async () => {
        writes++;
        throw new Error("lost acknowledgement");
      },
      read: async () => {
        reads++;
        return reused;
      },
    };
    assert.deepEqual(await saveEfficientCheckpoint(reuseAfterRead, "session", first.revision, encode("second"), 64),
      { state: "saved", revision: second.revision, reconciled: true });
    assert.equal(reused.revision, "other-revision");
    assert.equal(writes, 1);
    assert.equal(reads, 1);
    const conflicting = { ...reuseAfterRead, replace: async () => ({ state: "conflict" }) };
    assert.deepEqual(await saveEfficientCheckpoint(conflicting, "session", first.revision, encode("second"), 64),
      { state: "conflict" });
    assert.equal(reads, 1);
    storage.close();
    storage = new SqliteEfficientCheckpointStorage(path, 64);
    const reopened = await storage.read("session");
    assert.equal(reopened.revision, "2");
    assert.equal(new TextDecoder().decode(reopened.bytes.copyBytes()), "second");
  } finally {
    storage?.close();
    await unlink(path);
    await rmdir(directory);
  }
});

test("SQLite checkpoint receipts bind a committed operation after later identical saves", async () => {
  const { DatabaseSync } = await import("node:sqlite");
  const { SqliteEfficientCheckpointStorage } = await importSdk("../storage/sqlite.mjs");
  const directory = await mkdtemp(join(tmpdir(), "ostf-checkpoint-receipt-"));
  const path = join(directory, "checkpoint.sqlite");
  const data = ByteSequence.capture(new TextEncoder().encode("same bytes"), 64);
  const otherData = ByteSequence.capture(new TextEncoder().encode("other data"), 64);
  let storage;
  try {
    storage = new SqliteEfficientCheckpointStorage(path, 64);
    const first = await storage.replace("session", undefined, data, "save-1");
    const next = await storage.replace("session", first.revision, data, "save-2");
    assert.notEqual(next.revision, first.revision);
    assert.deepEqual(await storage.replace("session", first.revision, data, "conflict"), { state: "conflict" });
    storage.close();
    storage = new SqliteEfficientCheckpointStorage(path, 64);

    assert.deepEqual(await storage.readSaveReceipt("session", undefined, data, "save-1"), first);
    const identity = await data.identify();
    assert.deepEqual(await storage.readSaveReceipt("session", undefined, identity, "save-1"), first);
    await assert.rejects(storage.readSaveReceipt("session", undefined, {
      ...identity, sha256: identity.sha256.toUpperCase(),
    }, "save-1"), errorCode("SDK.INVALID_ARGUMENT"));
    await assert.rejects(storage.readSaveReceipt("session", undefined, {
      ...identity, byteLength: identity.byteLength + 1,
    }, "save-1"), errorCode("SDK.IDEMPOTENCY_CONFLICT"));
    assert.deepEqual(await storage.replace("session", undefined, data, "save-1"), first);
    assert.equal(await storage.readSaveReceipt("other", undefined, data, "save-1"), undefined);
    assert.equal(await storage.readSaveReceipt("session", first.revision, data, "conflict"), undefined);
    await assert.rejects(storage.replace("session", undefined, otherData, "save-1"),
      errorCode("SDK.IDEMPOTENCY_CONFLICT"));
    await assert.rejects(storage.readSaveReceipt("session", first.revision, data, "save-1"),
      errorCode("SDK.IDEMPOTENCY_CONFLICT"));
    const failure = new DatabaseSync(path);
    try {
      failure.exec(`CREATE TRIGGER fail_receipt BEFORE INSERT ON ostf_checkpoint_receipts
        WHEN NEW.operation_id = 'broken' BEGIN SELECT RAISE(ABORT, 'receipt failure'); END`);
      failure.exec(`CREATE TRIGGER skip_receipt BEFORE INSERT ON ostf_checkpoint_receipts
        WHEN NEW.operation_id = 'skipped' BEGIN SELECT RAISE(IGNORE); END`);
      failure.exec(`CREATE TRIGGER remove_receipt AFTER INSERT ON ostf_checkpoint_receipts
        WHEN NEW.operation_id = 'removed' BEGIN DELETE FROM ostf_checkpoint_receipts
        WHERE namespace = NEW.namespace AND operation_id = NEW.operation_id; END`);
    } finally {
      failure.close();
    }
    await assert.rejects(storage.replace("session", next.revision, otherData, "broken"), /receipt failure/);
    assert.equal(await storage.readSaveReceipt("session", next.revision, otherData, "broken"), undefined);
    for (const operationId of ["skipped", "removed"]) {
      await assert.rejects(storage.replace("session", next.revision, otherData, operationId),
        errorCode("SDK.INVALID_STRUCTURE"));
      assert.equal(await storage.readSaveReceipt("session", next.revision, otherData, operationId), undefined);
    }
    const retained = await storage.read("session");
    assert.equal(retained.revision, next.revision);
    assert.deepEqual(retained.bytes.copyBytes(), data.copyBytes());
    const superseded = await storage.replace("session", next.revision, otherData, "save-3");
    assert.deepEqual(await storage.readSaveReceipt("session", undefined, identity, "save-1"), first);
    assert.equal((await storage.read("session")).revision, superseded.revision);
  } finally {
    storage?.close();
    await unlink(path);
    await rmdir(directory);
  }
});

test("static tanh renders the declared transfer curve and stops at the first failing frame", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-tanh.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
  const source = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = source.readMember("dsp.json").copyBytes();
  assert.deepEqual(Buffer.from(template), await readFile(new URL("examples/sdk/serial-tanh.dsp.json", root)));
  const values = {"-0": -0, "min-normal": 2 ** -1022, "-min-normal": -(2 ** -1022),
    "max-finite": Number.MAX_VALUE, "-max-finite": -Number.MAX_VALUE, infinity: Infinity};
  for (const sample of fixture.cases) {
    const channels = sample.channels ?? 2;
    const doc = JSON.parse(Buffer.from(template));
    const graph = doc.graphs[0], node = graph.nodes[0];
    graph.channels = graph.inputs[0].channels = node.channels = channels;
    Object.assign(node, sample.set);
    const fixed = await rebindTestCompanion(source, doc, limits, "dsp");
    const draft = await sdk.migrateOstfpToNativeDraft(fixed.original.copyBytes(), limits);
    const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
    const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
    const input = Buffer.alloc(sample.input.length * 8);
    sample.input.forEach((value, i) => input.writeDoubleLE(typeof value === "string" ? values[value] : value, i * 8));
    for (const project of [fixed, current]) {
      const result = await sdk.renderPortableDspSerial(project, fixture.graph, input, {
        sampleRateHz: 48000, channels, includeTail: false, maxFrames: sample.input.length / channels,
        maxNodeSamples: sample.input.length, maxDelaySamples: 0,
      });
      assert.equal(result.status, sample.failure ? "partial" : "complete", sample.name);
      assert.deepEqual(result.failure, sample.failure, sample.name);
      assert.equal(result.completedFrames, sample.output.length / channels, sample.name);
      const output = Buffer.from(result.output.copyBytes());
      assert.equal(output.length, sample.output.length * 8, sample.name);
      sample.output.forEach((expected, i) => {
        const actual = output.readDoubleLE(i * 8);
        if (expected === 0 || Math.abs(expected) <= 2 ** -1022 || node.mix === 0) {
          assert.equal(actual, expected, sample.name);
        } else {
          const tolerance = 2 ** -48 * node.ceiling * node.mix;
          assert.ok(Math.abs(actual - expected) <= tolerance, sample.name);
        }
      });
    }
  }
});

test("Lite filenames identify user locations while content selects the format", async () => {
  const chart = await readFile(new URL("../../../examples/sdk/practice.ostfl", import.meta.url));
  const expand = (bytes, sourceUri) => convertLiteToCore(bytes, 65536, 65536, 64,
    { sourceUri, outputUri: "song.ostf" });
  const canonical = await expand(chart, "song.ostfl");
  for (const name of ["song.ostfl.json", "song.ostf.json"]) {
    const legacy = await expand(chart, name);
    assert.deepEqual(legacy.output.copyBytes(), canonical.output.copyBytes());
    assert.deepEqual(legacy.report.source, { ...canonical.report.source, uri: name });
  }
  for (const name of ["song.ostfl", "song.ostf.json"]) {
    await assert.rejects(expand(canonical.output.copyBytes(), name), errorCode("SDK.INVALID_STRUCTURE"));
  }
  const newer = Buffer.from(JSON.stringify({ ...JSON.parse(chart), version: "6.0.0" }));
  await assert.rejects(expand(newer, "song.ostfl"), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("Production send IDs identify a send across the entire mixer", async () => {
  const source = await readFile(new URL("../../../examples/sdk/mixer-sends/two-sends.ostfp", import.meta.url));
  const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 8 };
  const original = await sdk.openProject(source, limits);
  const report = original.productionRouting;
  assert.deepEqual(report.issues, []);
  assert.equal(report.cycleStatus, "not-detected");
  assert.deepEqual(report.edges.filter(e => e.kind === "send").map(e => [e.sourceChannelId, e.targetChannelId, e.enabled]),
    [["melody", "parallel", true], ["source", "parallel", false]]);

  const doc = JSON.parse(Buffer.from(original.readMember("production.json").copyBytes()));
  doc.channels[1].sends[0].id = doc.channels[0].sends[0].id;
  const member = ByteSequence.capture(Buffer.from(JSON.stringify(doc)), limits.maxExpandedBytes);
  const manifest = JSON.parse(Buffer.from(original.readMember("manifest.json").copyBytes()));
  manifest.documents[0].sha256 = (await member.identify()).sha256;
  const bytes = writeStoredOstfp(original.scorePath, original.readMember("mimetype"),
    ByteSequence.capture(Buffer.from(JSON.stringify(manifest)), limits.maxExpandedBytes), original.score.original,
    [["production.json", member], ["assets/phrase.wav", original.readMember("assets/phrase.wav")]], limits).copyBytes();
  const inspected = await sdk.openProject(bytes, limits);
  assert.deepEqual(inspected.productionRouting.issues, [{ path: "/channels/1/sends/0", code: "duplicate-send-id" }]);
  assert.equal(inspected.productionRouting.cycleStatus, "indeterminate");
  assert.deepEqual(inspected.original.copyBytes(), bytes);
});

test("external session compares large artifacts without copying entire buffers", async t => {
  const chunk = 64 * 1024;
  const source = new Uint8Array(2 * chunk + 1).fill(17);
  const original = sdk.ByteSequence.capture(source, source.length);
  const identical = sdk.ByteSequence.capture(source, source.length);
  source[source.length - 1] = 23;
  const changed = sdk.ByteSequence.capture(source, source.length);
  const compareRanges = [];
  const copyRange = sdk.ByteSequence.prototype.copyRange;
  t.mock.method(sdk.ByteSequence.prototype, "copyRange", function (offset, length, limit) {
    compareRanges.push([offset, length]);
    assert.ok(length <= chunk);
    return copyRange.call(this, offset, length, limit);
  });
  t.mock.method(sdk.ByteSequence.prototype, "copyBytes", () => assert.fail("Unexpected whole-artifact copy"));

  const session = new sdk.ExternalOstfSession("bounded-compare", original, artifact => new Map([["score", artifact]]));
  try {
    const grant = session.join("score", new Map([["replace", (_artifact, payload) => payload]]));
    assert.equal(session.reloadSaved(1, identical), 1);
    assert.deepEqual(compareRanges.splice(0), [[0, chunk], [0, chunk], [chunk, chunk], [chunk, chunk],
      [2 * chunk, 1], [2 * chunk, 1]]);
    assert.equal(session.notice(grant.subscriptionId, 1), undefined);
    await assert.rejects(session.apply(grant.subscriptionId, 1, "change", "replace", identical),
      errorCode("SDK.INVALID_ARGUMENT"));
    assert.equal(session.revision, 1);
    assert.equal(await session.apply(grant.subscriptionId, 1, "change", "replace", changed), 2);
    assert.equal(session.read(grant.subscriptionId, 2).view, changed);
    assert.equal(session.undo(), 3);
    assert.equal(session.read(grant.subscriptionId, 3).view, original);
  } finally {
    session.close();
  }
});

test("inspects full-width extensible integer PCM and rejects incompatible descriptors", async () => {
  const { inspectPcmWave } = await importSdk("generation_exchange.js");
  const stereoPcm24 = Buffer.from(
    "524946464200000057415645666d742028000000feff020080bb0000006504000600180016001800" +
    "030000000100000000001000800000aa00389b716461746106000000010000ffff7f", "hex",
  );
  const inspect = (bytes) => inspectPcmWave(sdk.ByteSequence.capture(bytes, bytes.length));
  const expected = { channels: 2, sampleRate: 48000, alignment: 6, bits: 24, frameCount: 1, dataOffset: 68 };
  assert.deepEqual(inspect(stereoPcm24), expected);
  for (const [offset, value] of [[36, 23], [38, 20], [40, 1], [44, 3]]) {
    const rejected = Buffer.from(stereoPcm24);
    rejected[offset] = value;
    assert.equal(inspect(rejected), undefined, `changed byte at ${offset}`);
  }
  const unassigned = Buffer.from(stereoPcm24);
  unassigned.writeUInt32LE(0, 40);
  assert.deepEqual(inspect(unassigned), expected);
});

test("serial inline FIR preserves tap order, channel history and execution bounds", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-inline-fir.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
  const project = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const embedded = Buffer.from(project.readMember("dsp.json").copyBytes());
  assert.deepEqual(embedded, await readFile(new URL("examples/sdk/serial-inline-fir.dsp.json", root)));
  const template = JSON.parse(embedded);
  const f64 = values => {
    const bytes = Buffer.alloc(values.length * 8);
    values.forEach((value, i) => bytes.writeDoubleLE(value === "max-finite" ? Number.MAX_VALUE : value, i * 8));
    return bytes;
  };
  for (const variant of fixture.cases) {
    const doc = structuredClone(template);
    const graph = doc.graphs[0];
    const {channels, kernel} = variant;
    graph.channels = graph.inputs[0].channels = graph.nodes[0].channels = channels;
    graph.nodes[0].kernel.coefficients = kernel;
    graph.tailFrames = variant.tailFrames ?? 0;
    const fixed = variant === fixture.cases[0] ? project : await rebindTestCompanion(project, doc, limits, "dsp");
    const maxFrames = variant.input.length / channels + graph.tailFrames;
    const options = {channels, sampleRateHz: 48000, includeTail: graph.tailFrames > 0,
      maxFrames, maxNodeSamples: maxFrames * channels * kernel.length, maxDelaySamples: channels * kernel.length};
    const input = f64(variant.input);
    const render = (source, bounds = options) => sdk.renderPortableDspSerial(source, fixture.graph, input, bounds);
    if (variant.error) {
      await assert.rejects(render(fixed), errorCode(variant.error), variant.name);
      continue;
    }
    const draft = await sdk.migrateOstfpToNativeDraft(fixed.original.copyBytes(), limits);
    const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
    const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
    for (const key of ["maxFrames", "maxNodeSamples", "maxDelaySamples"]) {
      await assert.rejects(render(current, {...options, [key]: options[key] - 1}), errorCode("SDK.RESOURCE_LIMIT"), key);
    }
    for (const edition of [fixed, current, current]) {
      const result = await render(edition);
      assert.equal(result.status, variant.failure ? "partial" : "complete", variant.name);
      assert.equal(result.completedFrames, variant.output.length / channels, variant.name);
      assert.deepEqual(result.failure, variant.failure ?? null, variant.name);
      assert.deepEqual(Buffer.from(result.output.copyBytes()), f64(variant.output), variant.name);
    }
  }
});

test("serial WAV FIR decodes a pinned Production audio window per channel", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-wav-fir.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 10};
  const fixed = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = Buffer.from(fixed.readMember("dsp.json").copyBytes());
  assert.deepEqual(template, await readFile(new URL("examples/sdk/serial-wav-fir.dsp.json", root)));
  const options = {channels: 2, sampleRateHz: 48000, includeTail: true, maxFrames: 2, maxNodeSamples: 8, maxDelaySamples: 4};
  const input = Buffer.alloc(16);
  fixture.input.forEach((value, index) => input.writeDoubleLE(value, index * 8));
  const draft = await sdk.migrateOstfpToNativeDraft(fixed.original.copyBytes(), limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
  for (const project of [fixed, current]) {
    for (const [graphId, values] of Object.entries(fixture.outputs)) {
      const result = await sdk.renderPortableDspSerial(project, graphId, input, options);
      assert.equal(result.status, "complete", graphId);
      const pcm = Buffer.from(result.output.copyBytes());
      assert.deepEqual(values, values.map((_, i) => pcm.readDoubleLE(i * 8)), graphId);
      for (const key of ["maxDelaySamples", "maxNodeSamples"]) {
        await assert.rejects(sdk.renderPortableDspSerial(project, graphId, input, {...options, [key]: options[key] - 1}),
          errorCode("SDK.RESOURCE_LIMIT"), key);
      }
    }
  }
  for (const variant of fixture.errors) {
    const doc = JSON.parse(template);
    const graph = doc.graphs.find(g => g.id === "parallel");
    Object.assign(graph.nodes[0].kernel, variant.kernel);
    const rate = graph.sampleRateHz = variant.rate ?? options.sampleRateHz;
    if (variant.removePin) delete doc.productionSha256;
    const project = await rebindTestCompanion(fixed, doc, limits, "dsp", manifest => {
      if (variant.removeBinding) manifest.bindings = manifest.bindings.filter(row => row.resourceId !== "stereo-ir");
    });
    await assert.rejects(sdk.renderPortableDspSerial(project, graph.id, input, {...options, sampleRateHz: rate}),
      errorCode(variant.code), variant.name);
  }
});

async function checkSerialWidePcmFir(bits) {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL(`sdk/fixtures/serial-wav${bits}-fir.json`, root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 24};
  const fixed = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = Buffer.from(fixed.readMember("dsp.json").copyBytes());
  assert.deepEqual(template, await readFile(new URL(`examples/sdk/serial-wav${bits}-fir.dsp.json`, root)));
  const options = {channels: 2, sampleRateHz: 48000, includeTail: true, maxFrames: 2, maxNodeSamples: 8, maxDelaySamples: 4};
  const input = Buffer.alloc(16);
  fixture.input.forEach((value, index) => input.writeDoubleLE(value, index * 8));
  const render = (project, graphId) => sdk.renderPortableDspSerial(project, graphId, input, options);
  const draft = await sdk.migrateOstfpToNativeDraft(fixed.original.copyBytes(), limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
  for (const project of [fixed, current]) {
    for (const id of [...fixture.equivalentGraphs, fixture.extremaGraph]) {
      const values = id === fixture.extremaGraph ? fixture.extremaOutput : fixture.equivalentOutput;
      const result = await render(project, id);
      assert.equal(result.status, "complete", id);
      const pcm = Buffer.from(result.output.copyBytes());
      assert.deepEqual(values, values.map((_, i) => pcm.readDoubleLE(i * 8)), id);
    }
  }
  for (const asset of fixture.unsupportedAssets) {
    const doc = JSON.parse(template);
    const graph = doc.graphs.find(g => g.id === fixture.extremaGraph);
    graph.nodes[0].kernel.assetId = asset;
    const project = await rebindTestCompanion(fixed, doc, limits, "dsp");
    await assert.rejects(render(project, graph.id), errorCode("SDK.UNSUPPORTED_FORMAT"), asset);
  }
}

test("serial PCM24 FIR preserves signed width and matches equivalent PCM16", () => checkSerialWidePcmFir(24));
test("serial PCM32 FIR preserves signed width and matches equivalent PCM", () => checkSerialWidePcmFir(32));

test("serial Float32 FIR reads only finite samples in the selected WAV window", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-wav-float-fir.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 26};
  const fixed = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = Buffer.from(fixed.readMember("dsp.json").copyBytes());
  assert.deepEqual(template, await readFile(new URL("examples/sdk/serial-wav-float-fir.dsp.json", root)));
  const {inspectPcmWave} = await importSdk("generation_exchange.js");
  assert.equal(inspectPcmWave(fixed.resolveResource("production.json", "productionAsset", "classic-f32")), undefined);
  assert.equal(inspectPcmWave(fixed.resolveResource("production.json", "productionAsset", "extensible-f32")), undefined);
  const options = {channels: 2, sampleRateHz: 48000, includeTail: true, maxFrames: 2, maxNodeSamples: 8, maxDelaySamples: 4};
  const input = Buffer.alloc(16);
  fixture.input.forEach((value, i) => input.writeDoubleLE(value, i * 8));
  const render = (project, graph) => sdk.renderPortableDspSerial(project, graph, input, options);
  const draft = await sdk.migrateOstfpToNativeDraft(fixed.original.copyBytes(), limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
  for (const project of [fixed, current]) {
    for (const [graph, values] of Object.entries(fixture.outputs)) {
      const result = await render(project, graph);
      assert.equal(result.status, "complete", graph);
      const pcm = Buffer.from(result.output.copyBytes());
      assert.deepEqual(values, values.map((_, i) => pcm.readDoubleLE(i * 8)), graph);
    }
  }
  for (const startFrame of fixture.nonFiniteStartFrames) {
    const doc = JSON.parse(template);
    const graph = doc.graphs.find(g => g.id === "parallel-f32");
    graph.nodes[0].kernel.startFrame = startFrame;
    const modified = await rebindTestCompanion(fixed, doc, limits, "dsp");
    await assert.rejects(render(modified, graph.id), errorCode("SDK.INVALID_STRUCTURE"));
  }
});

test("serial PCM8 FIR removes unsigned bias and honors RIFF padding", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-wav8-fir.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16};
  const fixed = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  assert.deepEqual(Buffer.from(fixed.readMember("dsp.json").copyBytes()),
    await readFile(new URL("examples/sdk/serial-wav8-fir.dsp.json", root)));
  const asset = fixed.readMember(fixture.wavMember);
  const {inspectWaveSamples} = await importSdk("generation_exchange.js");
  const wave = inspectWaveSamples(asset, true);
  assert.equal(wave.bits, 8);
  assert.equal(wave.frameCount, fixture.sampleBytes.length);
  assert.deepEqual([...asset.copyRange(wave.dataOffset, wave.frameCount, wave.frameCount)], fixture.sampleBytes);
  const withoutPad = Buffer.from(asset.copyRange(0, asset.byteLength - 1, asset.byteLength));
  withoutPad.writeUInt32LE(withoutPad.length - 8, 4);
  assert.equal(inspectWaveSamples(ByteSequence.capture(withoutPad, withoutPad.length), true), undefined);
  const draft = await sdk.migrateOstfpToNativeDraft(fixed.original.copyBytes(), limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
  const input = Buffer.alloc(16);
  fixture.input.forEach((value, i) => input.writeDoubleLE(value, i * 8));
  const options = {channels: 2, sampleRateHz: 48000, includeTail: true, maxFrames: 3, maxNodeSamples: 18, maxDelaySamples: 6};
  for (const project of [fixed, current]) {
    const result = await sdk.renderPortableDspSerial(project, fixture.graph, input, options);
    assert.equal(result.status, "complete");
    const pcm = Buffer.from(result.output.copyBytes());
    const expected = Buffer.alloc(fixture.output.length * 8);
    fixture.output.forEach((value, i) => expected.writeDoubleLE(value, i * 8));
    assert.deepEqual(pcm, expected);
  }
});

test("serial sample-peak limiter links channels and preserves complete frames", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-limiter.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
  const fixed = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = Buffer.from(fixed.readMember("dsp.json").copyBytes());
  assert.deepEqual(template, await readFile(new URL("examples/sdk/serial-limiter.dsp.json", root)));
  for (const variant of fixture.cases) {
    const doc = JSON.parse(template);
    const graph = doc.graphs[0];
    const channels = variant.channels;
    graph.channels = graph.inputs[0].channels = channels;
    graph.nodes[0] = {id: "shape", kind: "limiter", channels, ...variant.set};
    graph.tailFrames = variant.tailFrames ?? 0;
    graph.compensationFrames = variant.compensationFrames ?? 0;
    if (variant.withGainAndDelay) {
      graph.nodes.push({id: "level", kind: "gain", channels, gain: 2}, {id: "late", kind: "delay", channels, delayFrames: 1});
      graph.connections[0].to.id = "level";
      graph.connections[1].from.id = "late";
      for (const [from, to] of [["level", "shape"], ["shape", "late"]]) {
        graph.connections.push({from: {kind: "node", id: from}, to: {kind: "node", id: to, port: "in"}});
      }
    }
    if (variant.exampleGraph) {
      const bundled = doc.graphs.find(candidate => candidate.id === variant.exampleGraph);
      assert.deepEqual(bundled.nodes, graph.nodes);
      assert.equal(bundled.compensationFrames, graph.compensationFrames);
      assert.equal(bundled.tailFrames, graph.tailFrames);
    }
    const project = variant === fixture.cases[0] || variant.exampleGraph ? fixed : await rebindTestCompanion(fixed, doc, limits, "dsp");
    const samples = Buffer.alloc(variant.input.length * 8);
    variant.input.forEach((value, i) => samples.writeDoubleLE(value, i * 8));
    const maxFrames = variant.input.length / channels + graph.tailFrames;
    const options = {channels, sampleRateHz: 48000, includeTail: graph.tailFrames > 0,
      maxFrames, maxNodeSamples: maxFrames * channels * graph.nodes.length,
      maxDelaySamples: variant.maxDelaySamples ?? (variant.withGainAndDelay ? channels : 0)};
    const render = source => sdk.renderPortableDspSerial(source, variant.exampleGraph ?? fixture.graph, samples, options);
    if (variant.error) {
      await assert.rejects(render(project), errorCode(variant.error), variant.name);
      continue;
    }
    const draft = await sdk.migrateOstfpToNativeDraft(project.original.copyBytes(), limits);
    const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
    const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
    for (const source of [project, current, current]) {
      const result = await render(source);
      assert.equal(result.status, variant.failure ? "partial" : "complete", variant.name);
      assert.equal(result.completedFrames, variant.output.length / channels, variant.name);
      assert.equal(result.compensationFrames, graph.compensationFrames, variant.name);
      assert.deepEqual(result.failure, variant.failure ?? null, variant.name);
      const pcm = Buffer.from(result.output.copyBytes());
      for (const [i, expected] of variant.output.entries()) {
        const actual = pcm.readDoubleLE(i * 8);
        if (variant.tolerance && expected !== 0) assert.ok(Math.abs(actual - expected) <= variant.tolerance, variant.name);
        else assert.equal(actual, expected, variant.name);
      }
    }
  }
});

test("serial compressor handles linked detection, knees and independent times", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-compressor.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
  const fixed = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = Buffer.from(fixed.readMember("dsp.json").copyBytes());
  assert.deepEqual(template, await readFile(new URL("examples/sdk/serial-compressor.dsp.json", root)));
  const keyed = JSON.parse(template);
  const keyedGraph = keyed.graphs[0];
  keyedGraph.inputs.push({id: "key", binding: "sidechain", required: true, channels: keyedGraph.channels});
  keyedGraph.connections.push({from: {kind: "input", id: "key"},
    to: {kind: "node", id: keyedGraph.nodes[0].id, port: "detector"}});
  const keyedProject = await rebindTestCompanion(fixed, keyed, limits, "dsp");
  const signal = Buffer.alloc(keyedGraph.channels * 8);
  const invocation = {channels: keyedGraph.channels, sampleRateHz: 48000, includeTail: false,
    maxFrames: 1, maxNodeSamples: 16, maxDelaySamples: 0};
  for (const [supplied, code, pointer] of [[{}, "SDK.UNRESOLVED_RESOURCE", "/invocation/sidechain"],
    [{sidechain: {portId: "other", inputF64le: signal}}, "SDK.INVALID_ARGUMENT", "/invocation/sidechain/portId"]]) {
    await assert.rejects(sdk.renderPortableDspSerial(keyedProject, fixture.graph, signal, {...invocation, ...supplied}),
      error => error.diagnostic?.code === code && error.pointer === pointer);
  }
  for (const variant of fixture.cases) {
    const doc = JSON.parse(template);
    const graph = doc.graphs[0];
    const channels = variant.channels;
    graph.channels = graph.inputs[0].channels = channels;
    graph.nodes[0] = {id: "shape", kind: "compressor", channels, ...variant.set};
    if (variant.externalDetector) {
      graph.connections.push({from: {kind: "input", id: "main"}, to: {kind: "node", id: "shape", port: "detector"}});
    }
    const project = variant === fixture.cases[0] ? fixed : await rebindTestCompanion(fixed, doc, limits, "dsp");
    const samples = Buffer.alloc(variant.input.length * 8);
    variant.input.forEach((value, index) => samples.writeDoubleLE(value, index * 8));
    const options = {channels, sampleRateHz: 48000, includeTail: false,
      maxFrames: variant.input.length / channels, maxNodeSamples: variant.input.length, maxDelaySamples: 0};
    const render = source => sdk.renderPortableDspSerial(source, fixture.graph, samples, options);
    if (variant.error) {
      await assert.rejects(render(project), errorCode(variant.error), variant.name);
      continue;
    }
    const draft = await sdk.migrateOstfpToNativeDraft(project.original.copyBytes(), limits);
    const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
    const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
    for (const source of [project, current, current]) {
      const result = await render(source);
      assert.equal(result.status, variant.failure ? "partial" : "complete", variant.name);
      assert.deepEqual(result.failure, variant.failure ?? null, variant.name);
      assert.equal(result.completedFrames, variant.output.length / channels, variant.name);
      const pcm = Buffer.from(result.output.copyBytes());
      for (const [index, expected] of variant.output.entries()) {
        const actual = pcm.readDoubleLE(index * 8);
        if (expected === 0) assert.equal(actual, 0, variant.name);
        else assert.ok(Math.abs(actual - expected) <= variant.tolerance * Math.max(1, Math.abs(expected)), variant.name);
      }
    }
  }
});

test("serial resource FIR uses only the explicit binary64 package binding", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-resource-fir.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
  const fixed = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const template = Buffer.from(fixed.readMember("dsp.json").copyBytes());
  assert.deepEqual(template, await readFile(new URL("examples/sdk/serial-resource-fir.dsp.json", root)));
  const bytes = Buffer.from(fixed.readMember(fixture.resourceMember).copyBytes());
  assert.deepEqual(fixture.coefficients, fixture.coefficients.map((_, i) => bytes.readDoubleLE(i * 8)));
  const options = {channels: 1, sampleRateHz: 48000, includeTail: true, maxFrames: 3, maxNodeSamples: 9, maxDelaySamples: 3};
  const input = Buffer.alloc(8);
  input.writeDoubleLE(fixture.input[0]);
  const render = (source, bounds = options) => sdk.renderPortableDspSerial(source, fixture.graph, input, bounds);
  const draft = await sdk.migrateOstfpToNativeDraft(fixed.original.copyBytes(), limits);
  const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
  for (const source of [fixed, current]) {
    const result = await render(source);
    assert.equal(result.status, "complete");
    const output = Buffer.from(result.output.copyBytes());
    assert.deepEqual(fixture.output, fixture.output.map((_, i) => output.readDoubleLE(i * 8)));
    await assert.rejects(render(source, {...options, maxNodeSamples: 8}), errorCode("SDK.RESOURCE_LIMIT"));
    await assert.rejects(render(source, {...options, maxDelaySamples: 2}), errorCode("SDK.RESOURCE_LIMIT"));
  }
  const capture = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), 65536);
  for (const [mode, code] of Object.entries(fixture.errors)) {
    const manifest = JSON.parse(Buffer.from(fixed.readMember("manifest.json").copyBytes()));
    const doc = JSON.parse(template);
    let resource = fixed.readMember(fixture.resourceMember);
    if (mode === "unbound") manifest.bindings = [];
    if (mode === "wrong-kind") doc.resources[0].kind = "other";
    if (mode === "wrong-count") doc.graphs[0].nodes[0].kernel.coefficientCount = fixture.coefficientCount - 1;
    if (mode === "non-finite") {
      const altered = Buffer.from(bytes);
      altered.writeDoubleLE(NaN);
      resource = ByteSequence.capture(altered, altered.length);
      const digest = (await resource.identify()).sha256;
      doc.resources[0].sha256 = manifest.assets[0].sha256 = digest;
    }
    const dsp = capture(doc);
    manifest.documents[0].sha256 = (await dsp.identify()).sha256;
    const zip = writeStoredOstfp(fixed.scorePath, fixed.readMember("mimetype"), capture(manifest), fixed.score.original,
      [["dsp.json", dsp], [fixture.resourceMember, resource]], limits);
    const variant = await sdk.inspectOstfp(zip.copyBytes(), limits);
    await assert.rejects(render(variant), errorCode(code), mode);
  }
});

test("serial biquad follows ordered float64 arithmetic and preserves complete frames", async () => {
  const root = new URL("../../../", import.meta.url);
  const fixture = JSON.parse(await readFile(new URL("sdk/fixtures/serial-biquad.json", root)));
  const limits = {maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 8};
  const project = await sdk.inspectOstfp(await readFile(new URL(fixture.project, root)), limits);
  const embedded = Buffer.from(project.readMember("dsp.json").copyBytes());
  assert.deepEqual(embedded, await readFile(new URL("examples/sdk/serial-biquad.dsp.json", root)));
  const template = JSON.parse(embedded);
  const f64 = values => {
    const bytes = Buffer.alloc(values.length * 8);
    values.forEach((value, i) => bytes.writeDoubleLE(value === "max-finite" ? Number.MAX_VALUE : value, i * 8));
    return bytes;
  };
  for (const variant of fixture.cases) {
    const doc = structuredClone(template);
    const graph = doc.graphs[0];
    const {channels} = variant;
    graph.channels = graph.inputs[0].channels = channels;
    graph.nodes[0] = {id: graph.nodes[0].id, kind: "biquad", channels, ...variant.set};
    graph.tailFrames = variant.tailFrames ?? 0;
    if (variant.withGainAndDelay) {
      // The connections determine processing order even when nodes are declared out of order.
      graph.nodes.unshift({id: "late", kind: "delay", channels, delayFrames: 1});
      graph.nodes.push({id: "level", kind: "gain", channels, gain: 0.5});
      graph.connections[0].to.id = "level";
      graph.connections[1].from.id = "late";
      for (const [from, to] of [["level", "shape"], ["shape", "late"]]) {
        graph.connections.push({from: {kind: "node", id: from}, to: {kind: "node", id: to, port: "in"}});
      }
    }
    const modified = variant === fixture.cases[0] ? project : await rebindTestCompanion(project, doc, limits, "dsp");
    const maxFrames = variant.input.length / channels + graph.tailFrames;
    const options = {channels, sampleRateHz: 48000, includeTail: graph.tailFrames > 0,
      maxFrames, maxNodeSamples: maxFrames * channels * graph.nodes.length,
      maxDelaySamples: variant.withGainAndDelay ? channels : 0};
    const render = (source, bounds = options) => sdk.renderPortableDspSerial(source, fixture.graph, f64(variant.input), bounds);
    if (variant.error) await assert.rejects(render(modified), errorCode(variant.error), variant.name);
    else {
      const draft = await sdk.migrateOstfpToNativeDraft(modified.original.copyBytes(), limits);
      const candidate = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
      const current = await sdk.inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
      if (variant.withGainAndDelay) {
        for (const key of ["maxFrames", "maxNodeSamples", "maxDelaySamples"]) {
          await assert.rejects(render(current, {...options, [key]: options[key] - 1}), errorCode("SDK.RESOURCE_LIMIT"), key);
        }
      }
      for (const source of [modified, modified, current]) {
        const result = await render(source);
        assert.equal(result.status, variant.failure ? "partial" : "complete", variant.name);
        assert.equal(result.completedFrames, variant.output.length / channels, variant.name);
        assert.deepEqual(result.failure, variant.failure ?? null, variant.name);
        assert.deepEqual(Buffer.from(result.output.copyBytes()), f64(variant.output), variant.name);
      }
    }
  }
});

test("candidate Score metadata edits retain exact opaque Manifest decimals", async () => {
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
  const core = await readFile(new URL("../../../examples/sdk/empty-score.ostf", import.meta.url));
  const original = await sdk.packageScore(core, limits, "metadata-edit", "Manifest title");
  const manifestText = Buffer.from(original.readMember("manifest.json").copyBytes()).toString("utf8");
  const exact = manifestText.slice(0, -1) + ',"metadata":{"amount":0.50000000000000000001,"ready":true}}';
  const manifest = ByteSequence.capture(Buffer.from(exact), limits.maxExpandedBytes);
  const archive = writeStoredOstfp(original.scorePath, original.readMember("mimetype"), manifest, original.score.original, [], limits);
  let project = await sdk.inspectNativeOstfpCandidate(archive.copyBytes(), limits);
  for (const edit of [
    bytes => sdk.replaceCandidateScoreTitle(bytes, limits, "Edited title"),
    bytes => sdk.setCandidateScoreSubtitle(bytes, limits, "Edited subtitle"),
    bytes => sdk.setCandidateScoreSubtitle(bytes, limits, null),
  ]) {
    const edited = await edit(project.original.copyBytes());
    assert.deepEqual(edited.original.copyBytes(), project.original.copyBytes());
    const next = await sdk.inspectNativeOstfpCandidate(edited.output.copyBytes(), limits);
    const before = Buffer.from(project.readMember("manifest.json").copyBytes()).toString("utf8");
    const after = Buffer.from(next.readMember("manifest.json").copyBytes()).toString("utf8");
    const oldPin = (await project.score.original.identify()).sha256;
    const newPin = (await next.score.original.identify()).sha256;
    assert.notEqual(newPin, oldPin);
    assert.equal(after, before.replace(oldPin, newPin));
    assert.deepEqual(next.readMember("mimetype").copyBytes(), project.readMember("mimetype").copyBytes());
    project = next;
  }
  assert.equal(project.score.title, "Edited title");
  assert.equal(Object.hasOwn(JSON.parse(Buffer.from(project.score.original.copyBytes())).song, "subtitle"), false);
});

test("OSTFP host inventory and supplied assets tolerate exact opaque Manifest decimals", async () => {
  const limits = { maxArchiveBytes: 100_000, maxExpandedBytes: 100_000, maxMembers: 3 };
  const supplied = Buffer.from("verified external media");
  const external = { id: "remote-media", uri: "https://example.invalid/media.wav", purpose: "audioSource",
    onMissing: "warn", authorizationRequired: true, sha256: (await identifyBytes(supplied, 100)).sha256 };
  const { sha256: _, ...unpinned } = { ...external, id: "unpinned" };
  for (const [path, version] of [
    ["../../../reference/ostf-5.4.0/examples/02-expanded-song.ostf", "1.4.0"],
    ["../../../examples/sdk/empty-score.ostf", "2.0.0"],
  ]) {
    const score = await readFile(new URL(path, import.meta.url));
    const packed = await sdk.packageScore(score, limits, "host-inventory", "Host inventory");
    const raw = Buffer.from(packed.readMember("manifest.json").copyBytes()).toString("utf8");
    const manifest = Buffer.from(raw.slice(0, -1) + ',"metadata":{"confidence":0.50000000000000000001},' +
      '"externalAssets":' + JSON.stringify([unpinned, external]) + "}");
    const source = writeStoredOstfp(packed.scorePath, packed.readMember("mimetype"),
      ByteSequence.capture(manifest, limits.maxExpandedBytes), packed.score.original, [], limits);
    const project = await sdk.openProject(source.copyBytes(), limits);
    const inventory = await sdk.inspectOstfpHostInventory(project);
    assert.equal(inventory.packageVersion, version);
    assert.deepEqual(inventory.externalAssets, [unpinned, external]);
    assert.deepEqual(inventory.unresolvedExternalAssetIds, [unpinned.id, external.id]);
    assert.deepEqual(inventory.identity, await source.identify());
    const checked = await sdk.inspectSuppliedOstfpExternalAsset(project, external.id, supplied, 100);
    assert.deepEqual(checked.archiveIdentity, inventory.identity);
    assert.equal(checked.identity.sha256, external.sha256);
    assert.deepEqual(Buffer.from(checked.bytes.copyBytes()), supplied);
    assert.equal((await sdk.inspectSuppliedOstfpExternalAsset(project, unpinned.id, supplied, 100)).declaredSha256, null);
    await assert.rejects(sdk.inspectSuppliedOstfpExternalAsset(project, external.id, Buffer.from("wrong"), 100),
      error => error.diagnostic?.code === "SDK.STALE_ARTIFACT" && error.pointer === "/externalAssets/1/sha256");
    await assert.rejects(sdk.inspectSuppliedOstfpExternalAsset(project, "undeclared", supplied, 100),
      error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE" && error.pointer === "/externalAssets");
    assert.deepEqual(Buffer.from(project.readMember("manifest.json").copyBytes()), manifest);
  }
});

test("notation melody survives a fresh OSTFP with one attack and no ties on rests", async () => {
  const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
  const expected = await readFile(new URL("../../../examples/sdk/notation-melody/tied.ostf", import.meta.url));
  const note = { id: "held", startTick: 1440, endTickExclusive: 2400, pitch: 61 };
  const bytes = sdk.stageNotationMelody(2, [note]).copyBytes();
  assert.deepEqual(Buffer.from(bytes), expected);
  const project = await sdk.packageScore(bytes, limits, "study", "Melody");
  const saved = (await sdk.openProject(project.original.copyBytes(), limits)).score.original.copyBytes();
  assert.deepEqual(saved, bytes);
  const { notation } = JSON.parse(new TextDecoder().decode(saved));
  assert.deepEqual(notation.spans.map(s => [s.kind, s.start.eventId, s.end.eventId]),
    [["tie", "event:held:0", "event:held:1"]]);
  assert.equal(sdk.readCoreNoteWindow(saved, 0, 3840, 200000, 100000).length, 1);
  assert.throws(() => sdk.stageNotationMelody(2, [note, note], saved), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody chords tie each pitch and preserve the default rejection of overlaps", async () => {
  const place = (pitch, i) => ({ id: ["root", "third", "fifth"][i] ?? "n" + i,
    pitch, startTick: 1440, endTickExclusive: 2400 });
  const triad = [60, 64, 67].map(place);
  const expected = await readFile(new URL("../../../examples/sdk/notation-melody/triad.ostf", import.meta.url));
  const stage = (notes, source) => sdk.stageNotationMelody(2, notes, source, true).copyBytes();
  const bytes = stage([...triad].reverse());
  assert.deepEqual(Buffer.from(bytes), expected);
  const { events, spans } = JSON.parse(expected).notation;
  assert.deepEqual(events.filter(e => e.kind === "note").map(e => e.chordGroup),
    ["chord:1440", "chord:1440", "chord:1440", "chord:1920", "chord:1920", "chord:1920"]);
  assert.ok(events.filter(e => e.kind === "rest").every(e => !("chordGroup" in e)));
  assert.deepEqual(spans.map(s => [s.start.eventId, s.end.eventId]),
    triad.map(n => ["event:" + n.id + ":0", "event:" + n.id + ":1"]));
  const limits = { maxArchiveBytes: 200000, maxExpandedBytes: 200000, maxMembers: 3 };
  const project = await sdk.packageScore(bytes, limits, "study", "Triad");
  const saved = (await sdk.openProject(project.original.copyBytes(), limits)).score.original.copyBytes();
  assert.deepEqual(stage(triad, saved), bytes);
  assert.deepEqual(stage([triad[0]], saved), sdk.stageNotationMelody(2, [triad[0]]).copyBytes());
  assert.throws(() => sdk.stageNotationMelody(2, triad), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => sdk.stageNotationMelody(2, [], bytes), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const eight = Array.from({ length: 8 }, (_, i) => place(60 + i, i));
  assert.equal(sdk.readCoreNoteWindow(stage(eight), 0, 3840, 200000, 100000).length, 8);
  for (const bad of [[...eight, place(68, 8)], [triad[0], place(60, 1)],
    [triad[0], { ...triad[1], startTick: 1680 }], [triad[0], { ...triad[1], endTickExclusive: 2160 }]]) {
    assert.throws(() => stage(bad, bytes), errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody keeps the lower voice independent on one staff", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/voices.ostf", import.meta.url));
  const score = JSON.parse(file);
  const { events, spans, voices } = score.notation;
  assert.deepEqual(voices.map(v => v.defaultStaffId), ["staff", "staff"]);
  assert.deepEqual(spans.map(s => [s.start.eventId, s.end.eventId]), [["event:pedal:0", "event:pedal:1"]]);
  const written = id => events.filter(e => e.voiceId === id && e.kind === "note");
  assert.deepEqual(written("voice").map(e => e.stem), Array(7).fill("up"));
  assert.deepEqual(written("lower-voice").map(e => e.stem), Array(3).fill("down"));
  const placements = score.tracks.map(t => t.clips[0].notes.map(n => ({
    id: n.id, pitch: n.pitch, startTick: n.start, endTickExclusive: n.start + n.duration
  })));
  const [upper, lower] = placements;
  const stage = (bass, source = file) => sdk.stageNotationMelody(2, upper, source, false, bass).copyBytes();
  assert.deepEqual(Buffer.from(stage(lower)), file);
  assert.throws(() => stage(undefined), errorCode("SDK.UNSUPPORTED_FORMAT"));
  assert.throws(() => stage([upper[0]]), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => stage([...lower, { ...upper[3], id: "clash" }]), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => stage(lower, Buffer.from(file.toString().replace('"stem":"down"', '"stem":"up"'))),
    errorCode("SDK.UNSUPPORTED_FORMAT"));
  const cleared = JSON.parse(new TextDecoder().decode(stage([])));
  assert.deepEqual(cleared.tracks[0], score.tracks[0]);
  assert.deepEqual(cleared.notation.spans, []);
  assert.deepEqual(cleared.notation.events.filter(e => e.voiceId === "lower-voice").map(e => e.fullMeasureRest),
    [true, true]);
  const chord = (id, pitch) => [0, 4].map(i => ({ id: id + i, pitch: pitch + i, startTick: 1440, endTickExclusive: 2400 }));
  const both = sdk.stageNotationMelody(2, chord("top", 72), undefined, true, chord("base", 48)).copyBytes();
  const notation = JSON.parse(new TextDecoder().decode(both)).notation;
  assert.equal(new Set(notation.events.map(e => e.chordGroup).filter(Boolean)).size, 4);
  assert.equal(notation.spans.length, 4);
});

test("notation melody grand staff separates hand assignment from staff placement", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/piano.ostf", import.meta.url));
  const { notation, tracks } = JSON.parse(file);
  const [right, left] = tracks.map(t => t.clips[0].notes.map(n => ({
    id: n.id, pitch: n.pitch, startTick: n.start, endTickExclusive: n.start + n.duration
  })));
  assert.deepEqual(notation.staves.map(s => [s.partId, s.initialAttributes.clef]),
    [["part", { sign: "G", line: 2 }], ["part", { sign: "F", line: 4 }]]);
  assert.deepEqual(notation.voices.map(v => v.defaultStaffId), ["staff", "bass"]);
  const display = notation.events.filter(e => e.id.startsWith("event:inner:c:"));
  assert.deepEqual(display.map(e => [e.voiceId, e.staffId]), [["lower-voice", "staff"], ["lower-voice", "staff"]]);
  assert.deepEqual(notation.events.filter(e => e.id.startsWith("event:bass-g:")).map(e => e.staffId), ["bass", "bass"]);
  const stage = (ids, source = file) => sdk.stagePianoScore(2, right, left, ids, source).copyBytes();
  assert.deepEqual(Buffer.from(stage(["inner:c"])), file);
  const swapped = JSON.parse(new TextDecoder().decode(stage(["r1"])));
  assert.deepEqual(swapped.tracks, tracks);
  assert.equal(swapped.notation.events.find(e => e.id === "event:r1:0").staffId, "bass");
  assert.deepEqual(swapped.notation.spans, notation.spans);
  for (const ids of [["missing"], ["inner:c", "inner:c"], ["clip"], [null]]) {
    assert.throws(() => stage(ids), errorCode("SDK.INVALID_ARGUMENT"));
  }
  const edited = Buffer.from(file.toString().replace('"line":4', '"line":3'));
  assert.throws(() => stage([], edited), errorCode("SDK.UNSUPPORTED_FORMAT"));
  assert.throws(() => sdk.stageNotationMelody(2, right, file, true, left), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const old = sdk.stageNotationMelody(2, right, undefined, true, left).copyBytes();
  assert.deepEqual(Buffer.from(stage(["inner:c"], old)), file);
});

test("notation melody dotted values preserve playback and stop at barlines", async () => {
  const stage = (end, dotted, source, start = 0) => sdk.stageNotationMelody(2,
    [{ id: "n", startTick: start, endTickExclusive: end, pitch: 60 }], source, false, undefined, dotted).copyBytes();
  const decode = data => JSON.parse(new TextDecoder().decode(data));
  for (const [ticks, type, dots, numerator, denominator] of [
    [120, "16th", 0, 1, 4], [360, "eighth", 1, 3, 4], [720, "quarter", 1, 3, 2],
    [840, "quarter", 2, 7, 4], [1440, "half", 1, 3, 1], [1680, "half", 2, 7, 2]
  ]) {
    const data = stage(ticks, true);
    const { events, spans } = decode(data).notation;
    assert.deepEqual(events[0].value, { type, dots });
    assert.deepEqual(events[0].durationQuarter, { numerator, denominator });
    assert.ok(events.slice(1).every(e => e.kind === "rest" && e.value.dots === 0));
    assert.deepEqual(spans, []);
    assert.deepEqual(stage(ticks, undefined, data), data);
  }
  const original = stage(1440);
  const dotted = stage(1440, true, original);
  assert.deepEqual(decode(dotted).tracks, decode(original).tracks);
  assert.equal(decode(original).notation.spans.length, 1);
  assert.deepEqual(stage(1440, false, dotted), original);
  const split = decode(stage(2640, true, undefined, 1440)).notation;
  assert.deepEqual(split.events.filter(e => e.kind === "note").map(e => e.value.dots), [0, 1]);
  assert.equal(split.spans.length, 1);
  for (const [ticks, option] of [[120, false], [60, true], [720, 1]]) {
    assert.throws(() => stage(ticks, option), errorCode("SDK.INVALID_ARGUMENT"));
  }
  const edited = new TextEncoder().encode(JSON.stringify(decode(dotted)).replace('"dots":1', '"dots":2'));
  assert.throws(() => stage(1440, true, edited), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/rhythm.ostf", import.meta.url));
  const [right, left] = JSON.parse(file).tracks.map(t => t.clips[0].notes.map(n => ({
    id: n.id, pitch: n.pitch, startTick: n.start, endTickExclusive: n.start + n.duration
  })));
  assert.deepEqual(Buffer.from(sdk.stagePianoScore(2, right, left, ["inner"], file).copyBytes()), file);
});

test("notation melody tuplets: exact ratios, rests, tied holds and staff placement", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/tuplets.ostf", import.meta.url));
  const { tracks, notation } = JSON.parse(file);
  const [right, left] = tracks.map(t => t.clips[0].notes.map(n => ({
    id: n.id, pitch: n.pitch, startTick: n.start, endTickExclusive: n.start + n.duration
  })));
  const piano = (source, beats) => sdk.stagePianoScore(1, right, left, [], source, false, beats).copyBytes();
  assert.deepEqual(Buffer.from(piano(undefined, [["lower", 0, 5], ["melody", 0, 3]])), file);
  assert.deepEqual(Buffer.from(piano(file)), file);
  assert.deepEqual(notation.spans.map(s => s.eventIds.length), [4, 5]);
  const [triplet, quintuplet] = notation.spans;
  assert.deepEqual(triplet.eventIds, ["event:c:0", "event:e:0", "rest:160", "event:g:0"]);
  for (const span of [triplet, quintuplet]) {
    const actual = span === triplet ? 3 : 5;
    assert.equal(span.tuplet.normal, actual - 1);
    assert.equal(span.start.eventId, span.eventIds[0]);
    assert.equal(span.end.eventId, span.eventIds.at(-1));
    for (const id of span.eventIds) {
      const event = notation.events.find(e => e.id === id);
      assert.deepEqual(event.durationQuarter, { numerator: 1, denominator: actual });
      assert.deepEqual(event.value.timeModification, { actual, normal: actual - 1 });
    }
  }
  const held = [{ id: "held", startTick: 0, endTickExclusive: 1920, pitch: 60 }];
  const stage = (groups, source) => sdk.stageNotationMelody(1, held, source, false, undefined, false, groups).copyBytes();
  const original = stage([]);
  const split = stage([["melody", 480, 3], ["melody", 960, 5]], original);
  const score = JSON.parse(new TextDecoder().decode(split));
  assert.equal(score.notation.spans.filter(s => s.kind === "tie").length, 9);
  assert.equal(sdk.readCoreNoteWindow(split, 0, 1920, 200000, 100000).length, 1);
  assert.deepEqual(stage([], split), original);
  for (const bad of [[["lower", 0, 3]], [["melody", 240, 3]], [["melody", 0, 7]],
    [["melody", 0, 3], ["melody", 0, 5]], [["melody", 1920, 5]]]) {
    assert.throws(() => stage(bad), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(() => piano(file, []), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => piano(Buffer.from(file.toString().replace('"normal":2', '"normal":1'))),
    errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody key changes preserve tied spellings and reset accidentals", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/spelling.ostf", import.meta.url));
  const spell = sdk.stageNotationSpelling;
  const keys = [[0, 1], [1, -1]];
  const original = spell(file, [], []).copyBytes();
  const score = JSON.parse(file);
  assert.deepEqual(score.notation.staves.map(s => s.initialAttributes.key.fifths), [1, 1]);
  assert.deepEqual(score.notation.attributeChanges.map(c => [c.measureId, c.attributes.key.fifths]), [["bar:1", -1]]);
  assert.deepEqual(score.notation.events.slice(0, 8).map(e => e.accidental?.code ?? "-"),
    ["-", "natural", "-", "flat", "-", "flat", "-", "natural"]);
  assert.deepEqual(score.notation.events.slice(3, 5).map(e => e.writtenPitch.step), ["D", "D"]);
  assert.deepEqual(JSON.parse(new TextDecoder().decode(original)).tracks, score.tracks);
  assert.deepEqual(Buffer.from(spell(original, keys, [["held", "D"]]).copyBytes()), file);
  for (const [k, names] of [[[[1, 0]], []], [[[0, 8]], []], [[[0, 0], [0, 1]], []], [keys, [["held", "G"]]],
    [keys, [["absent", "C"]]], [keys, [["held", "C"], ["held", "D"]]], [[], [["held", "D"]]]]) {
    assert.throws(() => spell(file, k, names), errorCode("SDK.INVALID_ARGUMENT"));
  }
  const tampered = Buffer.from(file.toString().replace('"code":"natural"', '"code":"sharp"'));
  assert.throws(() => spell(tampered, keys, []), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody accidentals follow staff time across voices and octaves", () => {
  const note = (id, startTick, pitch) => ({ id, startTick, endTickExclusive: startTick + 240, pitch });
  const upper = [note("high", 240, 61), note("octave", 480, 73), note("cancel", 720, 60)];
  const lower = [note("early", 0, 61), note("back", 960, 61)];
  const marks = source => Object.fromEntries(JSON.parse(new TextDecoder().decode(
    sdk.stageNotationSpelling(source, [[0, 0]], []).copyBytes())).notation.events
    .filter(e => e.kind === "note").map(e => [e.id, e.accidental?.code ?? "-"]));
  assert.deepEqual(marks(sdk.stageNotationMelody(1, upper, undefined, false, lower).copyBytes()), {
    "event:early:0": "sharp", "event:high:0": "-", "event:octave:0": "sharp",
    "event:cancel:0": "natural", "event:back:0": "sharp"
  });
  const piano = marks(sdk.stagePianoScore(1, upper, lower, []).copyBytes());
  assert.equal(piano["event:high:0"], "sharp");
  assert.equal(piano["event:back:0"], "-");
});

test("notation melody transposition preserves playback and changes keys, octaves and ties", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/transpose.ostf", import.meta.url));
  const transpose = sdk.stageNotationTransposition;
  const decode = bytes => JSON.parse(new TextDecoder().decode(bytes));
  const { notation, tracks } = decode(file);
  assert.equal(notation.staves[0].initialAttributes.key.fifths, 2);
  assert.equal(notation.attributeChanges[0].attributes.key.fifths, 1);
  assert.deepEqual(notation.events.slice(3, 5).map(e => [e.writtenPitch.step, e.soundingPitch.step]),
    [["B", "A"], ["B", "A"]]);
  const tenor = transpose(file, -1, -2, -1).copyBytes();
  const first = decode(tenor).notation.events[0];
  assert.deepEqual([first.writtenPitch.step, first.writtenPitch.octave, first.soundingPitch.octave], ["D", 5, 4]);
  assert.deepEqual(decode(tenor).tracks, tracks);
  assert.deepEqual(Buffer.from(transpose(tenor, -1, -2).copyBytes()), file);
  assert.deepEqual(Buffer.from(transpose(file, -1, -2).copyBytes()), file);
  const concert = transpose(file, 0, 0).copyBytes();
  assert.equal(decode(concert).notation.staves[0].initialAttributes.key.fifths, 0);
  assert.deepEqual(Buffer.from(transpose(concert, -1, -2).copyBytes()), file);
  for (const args of [[1, 0], [-1, -2.5], [-1, -2, 3], [7, 12]]) {
    assert.throws(() => transpose(file, ...args), errorCode("SDK.INVALID_ARGUMENT"));
  }
  const extreme = sdk.stageNotationSpelling(concert, [[0, 7]], []).copyBytes();
  assert.throws(() => transpose(extreme, -1, -2), errorCode("SDK.INVALID_ARGUMENT"));
  const tampered = Buffer.from(file.toString().replace('"diatonic":-1', '"diatonic":0'));
  assert.throws(() => transpose(tampered, 0, 0), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody double accidentals and unkeyed piano transposition", async () => {
  const source = sdk.stageNotationMelody(1, [{ id: "d", pitch: 62, startTick: 0, endTickExclusive: 480 }]).copyBytes();
  for (const [step, code] of [["C", "double-sharp"], ["E", "flat-flat"]]) {
    const data = sdk.stageNotationSpelling(source, [[0, 0]], [["d", step]]).copyBytes();
    assert.equal(JSON.parse(new TextDecoder().decode(data)).notation.events[0].accidental.code, code);
    assert.deepEqual(sdk.stageNotationSpelling(data, [], []).copyBytes(), source);
  }
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/tuplets.ostf", import.meta.url));
  const part = sdk.stageNotationTransposition(file, -1, -2).copyBytes();
  const score = JSON.parse(new TextDecoder().decode(part));
  assert.deepEqual(score.notation.staves.map(s => s.initialAttributes.transpose.chromatic.numerator), [-2, -2]);
  assert.ok(score.notation.staves.every(s => !s.initialAttributes.key));
  assert.deepEqual(Buffer.from(sdk.stageNotationTransposition(part, 0, 0).copyBytes()), file);
});

test("notation melody beams split, restore, and validate exact membership", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/beams.ostf", import.meta.url));
  const beam = sdk.stageNotationBeams;
  const auto = beam(file).copyBytes();
  assert.deepEqual(Buffer.from(beam(auto, ["event:n2:0"]).copyBytes()), file);
  const changed = JSON.parse(file);
  assert.equal(changed.notation.spans[5].beamHook, "backward");
  changed.notation.spans[5].beamHook = "forward";
  assert.throws(() => beam(Buffer.from(JSON.stringify(changed))), errorCode("SDK.UNSUPPORTED_FORMAT"));
  for (const ids of [["bad"], ["event:n0:0"], ["event:n2:0", "event:n2:0"]]) {
    assert.throws(() => beam(file, ids), errorCode("SDK.INVALID_ARGUMENT"));
  }
  const part = sdk.stageNotationTransposition(file, -1, -2).copyBytes();
  assert.deepEqual(Buffer.from(sdk.stageNotationTransposition(part, 0, 0).copyBytes()), file);
});

test("notation melody beams group chords, rests and independent tuplets", () => {
  const note = (id, startTick, duration, pitch = 60) => ({ id, startTick, endTickExclusive: startTick + duration, pitch });
  const upper = [note("a", 0, 240), note("b", 0, 240, 64), note("c", 240, 240),
    note("d", 480, 120), note("e", 720, 240)];
  const lower = Array.from({length: 5}, (_, i) => note("l" + i, i * 96, 96));
  const base = sdk.stagePianoScore(1, upper, lower, ["b"], undefined, true, [["lower", 0, 5]]).copyBytes();
  const result = sdk.stageNotationBeams(base).copyBytes();
  const spans = JSON.parse(new TextDecoder().decode(result)).notation.spans;
  assert.deepEqual(spans.filter(s => s.beamLevel).map(s => s.eventIds.length), [3, 5, 5]);
  assert.deepEqual(sdk.stagePianoScore(1, upper, lower, ["b"], result).copyBytes(), result);
});

test("notation melody mixed meters preserve ties, local tuplets, keys and whole-bar rests", () => {
  const meters = [[0,9,8], [1,3,4], [2,6,8]];
  const notes = [{ id: "held", startTick: 1920, endTickExclusive: 2320, pitch: 61 },
    { id: "next", startTick: 2320, endTickExclusive: 2640, pitch: 63 }];
  const base = sdk.stagePianoScore(3, notes, [], [], undefined, false, [["melody",2160,3]], meters).copyBytes();
  const keyed = sdk.stageNotationSpelling(base, [[0,0],[1,-2]], []).copyBytes();
  const part = sdk.stageNotationTransposition(keyed, -1, -2).copyBytes();
  const score = JSON.parse(new TextDecoder().decode(part));
  assert.deepEqual(score.timeline.meterChanges.map(m => m.at), [0,2160,3600]);
  assert.deepEqual(score.notation.measures[0].durationQuarter, {numerator:9, denominator:2});
  assert.equal(score.notation.events.filter(e => e.fullMeasureRest).length, 4);
  assert.deepEqual(score.notation.spans.filter(s => s.kind === "tie").map(s => s.end.eventId),
    ["event:held:1", "event:next:1"]);
  assert.equal(score.notation.events.find(e => e.id === "event:held:1").measureId, "bar:1");
  assert.deepEqual(sdk.stagePianoScore(3, notes, [], [], part).copyBytes(), part);
  assert.deepEqual(sdk.stageNotationTransposition(part, 0, 0).copyBytes(), keyed);
});

test("notation melody validates meter replacements and old 4/4 bytes", () => {
  const stage = (meters, notes = [], source, tuplets) =>
    sdk.stageNotationMelody(2, notes, source, false, undefined, false, tuplets, meters).copyBytes();
  const old = stage(undefined);
  assert.deepEqual(stage([[0,4,4]]), old);
  const changed = stage([[0,6,8],[1,9,8]], [], old);
  assert.deepEqual(stage([[0,4,4]], [], changed), old);
  for (const map of [[], [[1,3,4]], [[0,5,4]], [[0,4,4],[0,6,8]], [[0,9,8],[2,3,4]]]) {
    assert.throws(() => stage(map), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(() => stage([[0,6,8]], [], old, [["melody",0,3]]), errorCode("SDK.INVALID_ARGUMENT"));
  const late = [{id:"late", startTick:3360, endTickExclusive:3840, pitch:60}];
  assert.throws(() => stage([[0,3,4]], late, stage(undefined, late)), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody additive groups change beams without moving playback", () => {
  const stage = meters => {
    const notes = Array.from({ length: 12 }, (_, i) => ({
      id: "p" + i, startTick: i * 240, endTickExclusive: (i + 1) * 240, pitch: 60
    }));
    const base = sdk.stageNotationMelody(2, notes, undefined, false, undefined, false, [], meters);
    return JSON.parse(new TextDecoder().decode(sdk.stageNotationBeams(base.copyBytes()).copyBytes()));
  };
  const plain = stage([[0,5,8],[1,7,8]]);
  const custom = stage([[0,5,8,[2,3]],[1,7,8,[2,3,2]]]);
  assert.deepEqual(plain.tracks, custom.tracks);
  assert.deepEqual(plain.timeline, custom.timeline);
  assert.deepEqual(plain.notation.spans.map(s => s.eventIds.length), [3,2,2,2,3]);
  assert.deepEqual(custom.notation.spans.map(s => s.eventIds.length), [2,3,2,3,2]);
  assert.deepEqual(custom.notation.attributeChanges[0].attributes.meter.groups[0].beats, [2,3,2]);
});

test("notation melody pickup is a short measure with a timed downbeat", () => {
  const notes = [{id:"held", startTick:0, endTickExclusive:720, pitch:60}];
  const stage = (pickup, source, meters = [[0,5,8,[3,2]]], tuplets) =>
    sdk.stagePianoScore(2, notes, [], [], source, false, tuplets, meters, pickup).copyBytes();
  const part = stage(480);
  const score = JSON.parse(new TextDecoder().decode(part));
  assert.equal(score.timeline.barOrigin, 480);
  assert.equal(score.timeline.duration, 1680);
  assert.equal(score.notation.measures[0].implicit, true);
  assert.deepEqual(score.notation.measures.map(m => m.label), ["0","1"]);
  assert.equal(score.notation.spans[0].end.eventId, "event:held:1");
  assert.deepEqual(sdk.stagePianoScore(2, notes, [], [], part).copyBytes(), part);
  assert.deepEqual(stage(0, part), stage(0));
  for (const p of [-240,120,1200,1440]) assert.throws(() => stage(p), errorCode("SDK.INVALID_ARGUMENT"));
  for (const row of [[0,5,8,[2,2]], [0,5,8,[1,4]], [0,4,4,[2,2]], [0,7,8,[]]]) {
    assert.throws(() => stage(0, undefined, [row]), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(() => stage(480, undefined, [[0,4,4]], [["melody",0,3]]), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody ending preserves piano notes, ties, spelling and both clip limits", () => {
  const upper = [{ id:"held", startTick:1680, endTickExclusive:2640, pitch:61 }];
  const piano = source => sdk.stagePianoScore(2, upper, [], [], source).copyBytes();
  const original = piano();
  const end = sdk.stageNotationEnding;
  const closed = end(original, 720, "light-light").copyBytes();
  const score = JSON.parse(new TextDecoder().decode(closed));
  assert.equal(score.timeline.duration, 2640);
  assert.deepEqual(score.tracks.map(t => t.clips[0].duration), [2640,2640]);
  assert.deepEqual(score.notation.measures[1].durationQuarter, {numerator:3, denominator:2});
  assert.equal(score.notation.measures[1].rightBarline, "light-light");
  assert.equal(score.notation.spans[0].end.eventId, "event:held:1");
  assert.equal(score.notation.events.at(-1).fullMeasureRest, true);
  assert.deepEqual(piano(closed), closed);
  const keyed = sdk.stageNotationSpelling(closed, [[0,1]], []).copyBytes();
  const part = sdk.stageNotationTransposition(keyed, -1, -2).copyBytes();
  assert.deepEqual(sdk.stageNotationTransposition(part, 0, 0).copyBytes(), keyed);
  assert.deepEqual(end(closed, 0, "regular").copyBytes(), original);
  for (const ticks of [-240, 120, 480, 1920, 2160]) {
    assert.throws(() => end(original, ticks), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(() => end(original, 720, "bad"), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody ending respects complete tuplets and the first beats of an additive bar", async () => {
  const end = sdk.stageNotationEnding;
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/ending.ostf", import.meta.url));
  assert.deepEqual(Buffer.from(end(end(file, 0, "regular").copyBytes(), 720).copyBytes()), file);
  assert.deepEqual(Buffer.from(sdk.stageNotationBeams(file).copyBytes()), file);
  const triplet = sdk.stageNotationMelody(1, [], undefined, false, undefined, false, [["melody",480,3]]).copyBytes();
  assert.throws(() => end(triplet, 720), errorCode("SDK.INVALID_ARGUMENT"));
  assert.deepEqual(end(end(triplet, 960).copyBytes(), 0, "regular").copyBytes(), triplet);
  const pickup = sdk.stageNotationMelody(1, [], undefined, false, undefined, false, [], undefined, 480).copyBytes();
  assert.throws(() => end(pickup, 240), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody repeats link alternate endings to an exact finite plan", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/repeats.ostf", import.meta.url));
  const repeat = sdk.stageNotationRepeats;
  const original = repeat(file, []).copyBytes();
  assert.deepEqual(Buffer.from(repeat(original, [[1,3,2,2,4]]).copyBytes()), file);
  const gates = sdk.readCoreVisitNoteWindow(file, "notation-repeat", 0, 11520, 200000, 10000);
  assert.deepEqual(gates.map(g => g.note.id), ["n0","n1","n2","n1","n3","n4"]);
  const score = JSON.parse(file);
  assert.deepEqual(score.notation.navigation.slice(2).map(m => m.passes), [[1],[2]]);
  assert.equal(score.notation.navigation[1].targetId, score.notation.navigation[0].id);
  score.performancePlans[0].visits[0].sourceRange.duration--;
  assert.throws(() => repeat(Buffer.from(JSON.stringify(score)), []), errorCode("SDK.UNSUPPORTED_FORMAT"));
  for (const rows of [[[0,2,1]], [[0,2,9]], [[0,6,2]], [[0,3,2],[2,4,2]], [[0,3,2,0,4]],
    [[0,3,3,1,4]], [[0,3,2,2,3]], [[0,3,2,2,5],[4,5,2]]]) {
    assert.throws(() => repeat(file, rows), errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody repeated piano gates cut only on jumps and rebuild after a closing edit", () => {
  const held = [{ id:"held", pitch:60, startTick:1680, endTickExclusive:4080 }];
  const base = sdk.stagePianoScore(4, held, [], []).copyBytes();
  const part = sdk.stageNotationRepeats(base, [[0,2,3],[2,4,2]]).copyBytes();
  const gates = sdk.readCoreVisitNoteWindow(part, "notation-repeat", 0, 19200, 200000, 10000);
  assert.deepEqual(gates.map(g => [g.performanceStartTick,g.performanceEndTick]),
    [[1680,3840],[5520,7680],[9360,11760]]);
  assert.deepEqual(sdk.stagePianoScore(4, held, [], [], part).copyBytes(), part);
  const short = sdk.stageNotationEnding(part, 960).copyBytes();
  const score = JSON.parse(new TextDecoder().decode(short));
  assert.equal(score.performancePlans[0].visits.at(-1).sourceRange.duration, 2880);
  assert.equal(score.notation.navigation.at(-1).anchor.offsetQuarter.numerator, 2);
  assert.deepEqual(sdk.stageNotationEnding(short, 0, "regular").copyBytes(), part);
  assert.throws(() => sdk.stagePianoScore(3, held, [], [], part), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody D.S. al Coda resolves targets and replaces a jump with D.C. al Fine", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/jump.ostf", import.meta.url));
  const jump = sdk.stageNotationJump;
  const base = jump(file, 0).copyBytes();
  assert.deepEqual(Buffer.from(jump(base, 5, 3, 1, 5).copyBytes()), file);
  const order = b => sdk.readCoreVisitNoteWindow(b, "notation-repeat", 0, 50000, 200000, 10000)
    .map(g => Number(g.note.id.slice(1)));
  assert.deepEqual(order(file), [0,1,2,3,4,1,2,5]);
  assert.deepEqual(order(jump(file, 6, 2).copyBytes()), [0,1,2,3,4,5,0,1]);
  assert.deepEqual(order(jump(file, 4, 0, 2).copyBytes()), [0,1,2,3,2,3,4,5]);
  const score = JSON.parse(file);
  const marks = score.notation.navigation;
  assert.equal(marks[1].targetId, marks[0].id);
  assert.equal(marks[2].targetId, marks[3].id);
  marks[2].targetId = marks[0].id;
  assert.throws(() => jump(Buffer.from(JSON.stringify(score)), 0), errorCode("SDK.UNSUPPORTED_FORMAT"));
  for (const args of [[0,1],[7],[5,5],[5,2,2],[5,1,-1],[5,0,null,5],[5,2,null,4],[5,2,1,6]]) {
    assert.throws(() => jump(file, ...args), errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody jump returns through second endings and retains independent edits", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/repeats.ostf", import.meta.url));
  const jump = sdk.stageNotationJump;
  const part = jump(file, 5).copyBytes();
  const gates = sdk.readCoreVisitNoteWindow(part, "notation-repeat", 0, 40000, 200000, 10000);
  assert.deepEqual(gates.map(g => g.note.id), ["n0","n1","n2","n1","n3","n4","n0","n1","n3","n4"]);
  assert.deepEqual(Buffer.from(jump(part, 0).copyBytes()), file);
  assert.deepEqual(sdk.stageNotationRepeats(part, []).copyBytes(), jump(sdk.stageNotationRepeats(file, []).copyBytes(), 5).copyBytes());
  const shortened = sdk.stageNotationEnding(part, 960).copyBytes();
  assert.deepEqual(sdk.stageNotationEnding(shortened, 0, "regular").copyBytes(), part);
  assert.throws(() => jump(file, 3), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => jump(file, 5, 0, 2), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => jump(file, 5, 3), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody marks round trip, validate chords and preserve playback plans", async () => {
  const marks = sdk.stageNotationMarks;
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/marks.ostf", import.meta.url));
  const n = JSON.parse(file).notation;
  assert.deepEqual(n.marks.map(m => m.code), ["ostf:p","ostf:staccato","ostf:f","ostf:accent","ostf:mp","ostf:tenuto"]);
  assert.deepEqual(n.spans.map(s => s.hairpinType), ["crescendo","diminuendo"]);
  assert.deepEqual(n.spans[0].end, n.spans[1].start);
  const repeat = sdk.stageNotationRepeats(file, [[0,2,2]]).copyBytes();
  const jumped = sdk.stageNotationJump(repeat, 2, 1).copyBytes();
  const linear = sdk.stageNotationJump(jumped, 0).copyBytes();
  assert.deepEqual(Buffer.from(sdk.stageNotationRepeats(linear, []).copyBytes()), file);
  const base = marks(file, [], []).copyBytes();
  assert.deepEqual(JSON.parse(Buffer.from(base)).tracks, JSON.parse(file).tracks);
  const bad = JSON.parse(file);
  bad.notation.marks[0].anchor.edge = "end";
  assert.throws(() => marks(Buffer.from(JSON.stringify(bad)), [], []), errorCode("SDK.UNSUPPORTED_FORMAT"));
  for (const points of [[["n0","f"],["n0","p"]], [["n0","accent"],["n0","accent"]], [["missing","f"]], [["n0","loud"]]]) {
    assert.throws(() => marks(file, points, []), errorCode("SDK.INVALID_ARGUMENT"));
  }
  for (const spans of [[["n1","n0","crescendo"]], [["n0","n2","crescendo"],["n1","n3","diminuendo"]], [["n0","n1","bad"]]]) {
    assert.throws(() => marks(file, [], spans), errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody marks follow ties and cross-staff edits without losing anchors", () => {
  const a = {id:"a:x", pitch:60, startTick:1680, endTickExclusive:2400};
  const b = {...a, id:"b", pitch:64};
  const lower = [{...a, id:"l", pitch:48}];
  const base = sdk.stagePianoScore(2, [a,b], lower, []).copyBytes();
  const mark = sdk.stageNotationMarks;
  const part = mark(base, [["a:x","mp"],["l","f"]], [["a:x","a:x","crescendo"],["l","l","diminuendo"]]).copyBytes();
  const moved = sdk.stagePianoScore(2, [{...a, endTickExclusive:1920}], lower, ["a:x"], part).copyBytes();
  const notation = bytes => JSON.parse(Buffer.from(bytes)).notation;
  const pin = bytes => notation(bytes).spans.find(s => s.id === "hairpin:a:x");
  assert.deepEqual(pin(part).end, {eventId:"event:a:x:1",edge:"end"});
  assert.deepEqual(pin(moved).end, {eventId:"event:a:x:0",edge:"end"});
  assert.equal(notation(moved).marks[0].staffId, "bass");
  assert.throws(() => mark(base, [["a:x","p"],["b","f"]], []), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => mark(base, [], [["a:x","l","crescendo"]]), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => sdk.stagePianoScore(2, [b], lower, [], part), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody phrasing and dynamics edit independently and retain playback", async () => {
  const load = name => readFile(new URL("../../../examples/sdk/notation-melody/" + name + ".ostf", import.meta.url));
  const file = await load("phrasing"), base = await load("marks");
  const phrase = sdk.stageNotationPhrasing;
  assert.deepEqual(Buffer.from(phrase(file, [], []).copyBytes()), base);
  const bare = sdk.stageNotationMarks(file, [], []).copyBytes();
  const score = JSON.parse(Buffer.from(bare));
  assert.deepEqual(score.notation.marks.map(m => m.kind), ["ornament","breath","ornament","fermata"]);
  assert.deepEqual(score.notation.spans.map(s => s.id), ["slur:rise","slur:fall"]);
  assert.deepEqual(score.tracks, JSON.parse(base).tracks);
  const jump = sdk.stageNotationJump(file, 2, 1).copyBytes();
  assert.deepEqual(Buffer.from(sdk.stageNotationJump(jump, 0).copyBytes()), file);
  score.notation.spans[0].end.edge = "start";
  assert.throws(() => phrase(Buffer.from(JSON.stringify(score)), [], []), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody slurs follow tied releases across staves and reject stale or conflicting anchors", () => {
  const note = (id,startTick,endTickExclusive) => ({id,startTick,endTickExclusive,pitch:60});
  const upper = [note("a",0,480),note("b",480,960),note("held:x",1680,2400)];
  const lower = [note("low",480,960)];
  const piano = (notes, source) => sdk.stagePianoScore(2, notes, lower, ["held:x"], source).copyBytes();
  const base = piano(upper), phrase = sdk.stageNotationPhrasing;
  const slur = ["outer","a","held:x","above"];
  const part = phrase(base, [["held:x","fermata"],["held:x","trill"]], [slur,["inner","b","held:x","below"]]).copyBytes();
  const n = JSON.parse(Buffer.from(part)).notation;
  assert.deepEqual(n.spans.map(s => s.kind), ["tie","slur","slur"]);
  assert.deepEqual(n.spans[1].end, {eventId:"event:held:x:1",edge:"end"});
  assert.deepEqual(n.marks[0].anchor, n.spans[1].end);
  assert.equal(n.marks[0].staffId, "bass");
  assert.equal(n.marks[1].anchor.eventId, "event:held:x:0");
  const shorter = piano([...upper.slice(0,2),note("held:x",1680,1920)],part);
  assert.equal(JSON.parse(Buffer.from(shorter)).notation.spans[0].end.eventId, "event:held:x:0");
  assert.deepEqual(piano(upper,shorter),part);
  for (const rows of [[["x","a","low","auto"]],[["x","b","a","auto"]],[["x","a","b","bad"]],
    [slur,["outer","b","held:x","auto"]],[slur,["other","a","held:x","below"]]]) {
    assert.throws(() => phrase(base, [], rows), errorCode("SDK.INVALID_ARGUMENT"));
  }
  for (const rows of [[["a","trill"],["a","trill"]],[["missing","turn"]],[["a","f"]]]) {
    assert.throws(() => phrase(base, rows, []), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(() => piano(upper.slice(1),part), errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody grace order, pitch and canonical anchors", async () => {
  const load = name => readFile(new URL("../../../examples/sdk/notation-melody/" + name + ".ostf", import.meta.url));
  const file = await load("grace"), base = await load("phrasing");
  const grace = sdk.stageNotationGraceNotes;
  assert.deepEqual(Buffer.from(grace(file, []).copyBytes()), base);
  const score = JSON.parse(file), events = score.notation.events.slice(-4);
  assert.deepEqual(events.map(e => e.grace.order), [0,0,1,0]);
  for (const e of events) assert.deepEqual(e.durationQuarter, {numerator:0,denominator:1});
  const keyed = sdk.stageNotationSpelling(file, [[0,1]], []).copyBytes();
  const part = sdk.stageNotationTransposition(keyed, -1, -2).copyBytes();
  assert.equal(JSON.parse(Buffer.from(part)).notation.events.at(-1).soundingPitch.step, "B");
  assert.deepEqual(sdk.stageNotationTransposition(part, 0, 0).copyBytes(), keyed);
  events[2].grace.order = 0;
  assert.throws(() => grace(Buffer.from(JSON.stringify(score)), []), errorCode("SDK.UNSUPPORTED_FORMAT"));
  const row = ["id","n0","before",60,"quarter",false];
  for (const rows of [[row,row], ...["","missing","bad",128,"64th",1].map((x,i) =>
    [row.map((v,j) => i === j ? x : v)])]) {
    assert.throws(() => grace(base, rows), errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody grace follows a cross-staff release", () => {
  const piano = (end, source) => sdk.stagePianoScore(2,
    [{id:"held:x",startTick:1680,endTickExclusive:end,pitch:60}],
    [{id:"low",startTick:0,endTickExclusive:480,pitch:48}], ["held:x"], source).copyBytes();
  const part = sdk.stageNotationGraceNotes(piano(2400), [["g:0","held:x","after",61,"16th",true]]).copyBytes();
  const last = b => JSON.parse(Buffer.from(b)).notation.events.at(-1);
  assert.equal(last(part).grace.anchorEventId, "event:held:x:1");
  assert.equal(last(part).staffId, "bass");
  const shorter = piano(1920,part);
  assert.equal(last(shorter).grace.anchorEventId, "event:held:x:0");
  assert.deepEqual(piano(2400,shorter),part);
});

test("notation melody grace accidentals use release order, key and octave", () => {
  const note = (id, startTick) => ({id, startTick, endTickExclusive:startTick+480, pitch:65});
  const base = sdk.stageNotationMelody(2, [note("a",0),note("b",480),note("c",1920)]).copyBytes();
  const rows = [["first","b","before",66,"16th",true], ["tail","a","after",66,"16th",false],
    ["high","b","before",78,"16th",true], ["again","c","before",66,"eighth",false]];
  const file = sdk.stageNotationGraceNotes(base,rows).copyBytes();
  const signs = bytes => Object.fromEntries(JSON.parse(Buffer.from(bytes)).notation.events
    .filter(e => e.writtenPitch).map(e => [e.id,e.accidental?.code ?? "-"]));
  assert.deepEqual(signs(file), {
    "event:a:0":"-", "event:b:0":"natural", "event:c:0":"natural",
    "grace:first":"-", "grace:tail":"sharp", "grace:high":"sharp", "grace:again":"sharp"
  });
  const keyed = sdk.stageNotationSpelling(file, [[0,1]], []).copyBytes();
  assert.deepEqual(signs(keyed), {...signs(file), "event:a:0":"natural", "grace:high":"-", "grace:again":"-"});
  assert.deepEqual(sdk.stageNotationGraceNotes(file,[]).copyBytes(),base);
  const bad = JSON.parse(Buffer.from(file));
  bad.notation.events.at(-1).accidental.code = "flat";
  assert.throws(() => sdk.stageNotationGraceNotes(Buffer.from(JSON.stringify(bad)),[]), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody courtesy signs survive respelling and reject stale targets", async () => {
  const load = name => readFile(new URL("../../../examples/sdk/notation-melody/" + name + ".ostf", import.meta.url));
  const file = await load("courtesy"), base = await load("grace-accidentals");
  const set = sdk.stageNotationCourtesyAccidentals;
  const sign = (bytes,id) => JSON.parse(Buffer.from(bytes)).notation.events.find(e => e.id === id).accidental;
  assert.deepEqual(Buffer.from(set(file, []).copyBytes()), base);
  assert.deepEqual(sign(file,"grace:run2"), {code:"sharp",cautionary:true,parentheses:true});
  const respelled = sdk.stageNotationSpelling(file, [[0,0]], [["n0","B"]]).copyBytes();
  assert.deepEqual(sign(respelled,"event:n0:0"), {code:"sharp",cautionary:true});
  const phrase = sdk.stageNotationPhrasing(file, [], []).copyBytes();
  assert.deepEqual(sign(phrase,"event:n4:0"), {code:"natural",cautionary:true,bracket:true});
  const row = ["note","n2","parentheses"];
  const single = set(file,[row]).copyBytes();
  assert.deepEqual(sign(single,"grace:run2"), {code:"sharp"});
  const shifted = sdk.stageNotationTransposition(single,-1,-2).copyBytes();
  assert.deepEqual(sign(shifted,"event:n2:0"), {code:"sharp",cautionary:true,parentheses:true});
  assert.deepEqual(sdk.stageNotationTransposition(shifted,0,0).copyBytes(),single);
  for (const rows of [[row,row],[["grace","n2","plain"]],[["note","n0","bad"]],[["rest","n0","plain"]],[[]]]) {
    assert.throws(() => set(base,rows), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(() => sdk.stageNotationGraceNotes(file,[]), errorCode("SDK.INVALID_ARGUMENT"));
  const bad = JSON.parse(file);
  bad.notation.events.at(-2).accidental.code = "natural";
  assert.throws(() => set(Buffer.from(JSON.stringify(bad)),[]), errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody barline courtesy stays on its measure across tie regrouping", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/tied-courtesy.ostf", import.meta.url));
  const note = (startTick, endTickExclusive = 4320) => ({id:"held:0", startTick, endTickExclusive, pitch:66});
  const set = sdk.stageNotationCourtesyAccidentals;
  const base = sdk.stageNotationMelody(3,[note(1680)]).copyBytes();
  assert.deepEqual(set(file,[]).copyBytes(),base);
  const changed = sdk.stageNotationMelody(3,[note(240)],file).copyBytes();
  const signs = b => JSON.parse(Buffer.from(b)).notation.events.filter(e => e.accidental?.cautionary);
  assert.notEqual(signs(changed)[0].id,signs(file)[0].id);
  assert.deepEqual(signs(changed).map(e => [e.measureId,e.offsetQuarter.numerator,e.accidental]), [
    ["bar:1",0,{code:"sharp",cautionary:true,parentheses:true}],
    ["bar:2",0,{code:"sharp",cautionary:true,bracket:true}]
  ]);
  assert.deepEqual(Buffer.from(sdk.stageNotationMelody(3,[note(1680)],changed).copyBytes()),file);
  const flat = sdk.stageNotationSpelling(file,[[0,-1]],[["held:0","G"]]).copyBytes();
  assert.deepEqual(signs(flat).map(e => e.accidental.code),["flat","flat"]);
  const row = ["tie","held:0","plain",1];
  for (const rows of [[row,row],[row.slice(0,3)],[["note","held:0","plain",1]],
    ...[0,3,true,1.5,"1"].map(m => [["tie","held:0","plain",m]])]) {
    assert.throws(() => set(base,rows), errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(() => sdk.stageNotationMelody(3,[note(1680,3840)],file), errorCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => sdk.stageNotationMelody(3,[note(1680)],file,false,undefined,undefined,undefined,[[0,3,4]]),
    errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody within-bar courtesy uses exact local ticks across regrouping", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/within-bar-courtesy.ostf", import.meta.url));
  const set = sdk.stageNotationCourtesyAccidentals;
  const signs = b => JSON.parse(Buffer.from(b)).notation.events.filter(e => e.accidental?.cautionary);
  assert.deepEqual(signs(file).map(e => [e.offsetQuarter,e.accidental]), [
    [{numerator:1,denominator:3},{code:"sharp",cautionary:true,parentheses:true}],
    [{numerator:2,denominator:3},{code:"sharp",cautionary:true,bracket:true}]
  ]);
  const flat = sdk.stageNotationSpelling(file,[[0,-1]],[["held:0","G"]]).copyBytes();
  assert.deepEqual(signs(flat).map(e => e.accidental.code),["flat","flat"]);
  const melody = (startTick,source,dotted=false) => sdk.stageNotationMelody(2,
    [{id:"a:0",startTick,endTickExclusive:2640,pitch:62}],source,false,undefined,dotted).copyBytes();
  const base = melody(240), bar = ["tie","a:0","plain",1], inside = [...bar,480];
  const part = set(base,[bar,inside]).copyBytes();
  const changed = melody(1680,part);
  assert.notEqual(signs(part)[1].id,signs(changed)[1].id);
  assert.deepEqual(signs(changed).map(e => [e.measureId,e.offsetQuarter.numerator]), [["bar:1",0],["bar:1",1]]);
  assert.deepEqual(melody(240,changed),part);
  assert.deepEqual(set(base,[[...bar,0],inside]).copyBytes(),part);
  assert.throws(() => melody(240,part,true), errorCode("SDK.INVALID_ARGUMENT"));
  for (const rows of [[bar,[...bar,0]],[inside,inside], ...[-1,0.5,1,481,true,"480",null].map(x => [[...bar,x]])]) {
    assert.throws(() => set(base,rows), errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody grouped tuplets keep local subdivisions and manual breaks", () => {
  const meters = [[0,4,4],[1,5,8,[3,2]],[2,7,8,[2,3,2]]];
  const note = (id,startTick,endTickExclusive,pitch) => ({id,startTick,endTickExclusive,pitch});
  for (const n of [3,5]) {
    const step = 480/n;
    const beats = [["melody",1200,n],["lower",2880,n]];
    const raw = sdk.stagePianoScore(3,[note("a",480,1680,60)],[note("b",1680,3360,48)],["a"],
      undefined,true,beats,meters,480).copyBytes();
    const source = sdk.stageNotationBeams(raw,["event:a:2","event:b:3"]).copyBytes();
    const cuts = [["a",240],["b",240],["a",720+step],["b",1200+step]];
    const changed = sdk.stageNotationSplits(source,cuts).copyBytes();
    assert.deepEqual(changed,sdk.stageNotationBeams(changed,["event:a:4","event:b:4"]).copyBytes());
    assert.deepEqual(JSON.parse(Buffer.from(changed)).tracks,JSON.parse(Buffer.from(source)).tracks);
    assert.deepEqual(sdk.stageNotationSplits(changed,[]).copyBytes(),source);
    sdk.stagePianoScore(1,[note("n",720+step,1200,60)],[],[],undefined,false,[["melody",720,n]],[[0,5,8]]);
    assert.throws(()=>sdk.stageNotationSplits(source,[["a",840]]),errorCode("SDK.INVALID_ARGUMENT"));
  }
  for (const tick of [0,480,960]) {
    assert.throws(()=>sdk.stagePianoScore(1,[],[],[],undefined,false,[["melody",tick,3]],[[0,5,8]]),
      errorCode("SDK.INVALID_ARGUMENT"));
  }
  assert.throws(()=>sdk.stagePianoScore(2,[],[],[],undefined,false,[["lower",0,5]],[[0,5,8]],480),
    errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody splits preserve primary beam positions and grace attachments", () => {
  const note = (id,startTick,endTickExclusive,pitch) => ({id,startTick,endTickExclusive,pitch});
  const chord = [note("held:a",0,360,60),note("held:b",0,360,64),note("tail",360,480,62)];
  const other = [note("one",0,240,48),note("two",240,480,50)];
  const split = (data,ticks) => sdk.stageNotationSplits(data,ticks.map(t=>["held:a",t])).copyBytes();
  const beam = (data,cuts) => sdk.stageNotationBeams(data,cuts).copyBytes();
  const parse = data => JSON.parse(Buffer.from(data));
  for (const hands of [[chord,other],[other,chord]]) {
    const raw = sdk.stagePianoScore(1,...hands,["held:a"],undefined,true).copyBytes();
    const ornate = sdk.stageNotationGraceNotes(raw,[
      ["pre","held:a","before",59,"16th",true],["post","held:a","after",61,"eighth",false]
    ]).copyBytes();
    const cuts = ["event:tail:0","event:two:0"];
    const source = beam(ornate,cuts);
    const first = split(source,[120]);
    assert.deepEqual(first,beam(first,cuts));
    assert.deepEqual(split(first,[]),source);
    const protectedScore = beam(split(source,[240]),[...cuts,"event:held:b:1"]);
    const changed = split(protectedScore,[120,240]);
    assert.deepEqual(changed,beam(changed,[...cuts,"event:held:b:2"]));
    assert.deepEqual(parse(changed).tracks,parse(source).tracks);
    assert.deepEqual(parse(changed).notation.events.filter(e=>e.grace).map(e=>e.grace.anchorEventId),
      ["event:held:a:0","event:held:a:2"]);
    assert.deepEqual(split(changed,[240]),protectedScore);
    assert.throws(()=>split(protectedScore,[]),
      e=>e.diagnostic.code==="SDK.INVALID_ARGUMENT" && e.pointer==="/notation/spans");
  }
});

test("notation melody splits preserve playback, chord rhythm and relative offsets", () => {
  const chord = (start,source) => sdk.stageNotationMelody(2, [60,64].map(pitch =>
    ({id:"n:"+pitch,startTick:start,endTickExclusive:start+960,pitch})),source,true).copyBytes();
  const base = chord(0), split = sdk.stageNotationSplits;
  const part = split(base,[["n:60",120],["n:64",480]]).copyBytes();
  const score = b => JSON.parse(Buffer.from(b));
  assert.deepEqual(score(part).tracks,score(base).tracks);
  const notes = b => score(b).notation.events.filter(e => e.kind === "note");
  assert.deepEqual(notes(part).map(e => e.writtenPitch.step),["C","E","C","E","C","E","C","E"]);
  assert.equal(score(part).notation.spans.filter(s => s.kind === "tie").length,6);
  const moved = chord(1920,part);
  assert.equal(notes(moved)[2].measureId,"bar:1");
  assert.deepEqual(notes(moved)[2].offsetQuarter,{numerator:1,denominator:4});
  assert.deepEqual(chord(0,moved),part);
  assert.deepEqual(split(part,[]).copyBytes(),base);
  for (const rows of [[["n:60",120],["n:60",120]],[["x",480]], ...[0,-1,119,120.5,960,true].map(x=>[["n:60",x]])]) {
    assert.throws(() => split(base,rows),errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody splits retain dotted grouping, tuplets and dependent signs", () => {
  const split = sdk.stageNotationSplits, sign = sdk.stageNotationCourtesyAccidentals;
  const note = {id:"a",startTick:0,endTickExclusive:720,pitch:61};
  const base = sdk.stageNotationMelody(1,[note],undefined,false,undefined,true).copyBytes();
  const part = split(base,[["a",480]]).copyBytes();
  const marked = sign(part,[["tie","a","parentheses",0,480]]).copyBytes();
  assert.throws(() => split(marked,[]),errorCode("SDK.INVALID_ARGUMENT"));
  assert.deepEqual(split(sign(marked,[]).copyBytes(),[]).copyBytes(),base);
  assert.throws(() => sdk.stageNotationMelody(1,[{...note,endTickExclusive:480}],part),errorCode("SDK.INVALID_ARGUMENT"));
  const triplet = sdk.stageNotationMelody(1,[note],undefined,false,undefined,true,[["melody",0,3]]).copyBytes();
  assert.throws(() => split(triplet,[["a",120]]),errorCode("SDK.INVALID_ARGUMENT"));
  assert.deepEqual(split(split(triplet,[["a",160]]).copyBytes(),[]).copyBytes(),triplet);
  const stale = Buffer.from(Buffer.from(part).toString().replace("splitd:480:","splitd:240:"));
  assert.throws(() => split(stale,[]),errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody rests divide, merge and restore each voice independently", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/rests.ostf", import.meta.url));
  const rests = sdk.stageNotationRests;
  const lower = b => JSON.parse(Buffer.from(b)).notation.events.filter(e => e.voiceId === "lower-voice");
  const base = rests(file,[]).copyBytes();
  assert.equal(lower(base).length,1);
  assert.equal(lower(base)[0].fullMeasureRest,true);
  assert.deepEqual(lower(file).map(e => e.value),Array(2).fill({type:"quarter",dots:1}));
  const divided = rests(file,[["lower",0,720,720],["lower",0,0,480],["lower",0,480,240]]).copyBytes();
  assert.deepEqual(lower(divided).map(e => e.value.type),["quarter","eighth","quarter"]);
  assert.deepEqual(Buffer.from(rests(divided,[["lower",0,0,720],["lower",0,720,720]]).copyBytes()),file);
  const split = sdk.stageNotationSplits(file,[["lead",120]]).copyBytes();
  assert.deepEqual(lower(split),lower(file));
  assert.deepEqual(Buffer.from(sdk.stageNotationSplits(split,[]).copyBytes()),file);
  for (const rows of [[["melody",0,0,240]],[["lower",0,480,480]],[["lower",0,1200,480]],
    [["lower",0,0,480],["lower",0,240,240]],[["lower",0,0,600]],[["lower",0,1,120]],[["lower",1,0,120]]]) {
    assert.throws(() => rests(file,rows),errorCode("SDK.INVALID_ARGUMENT"));
  }
});

test("notation melody rest positions reject notes and tuplets and respect pickups", () => {
  const rests = sdk.stageNotationRests;
  const base = sdk.stageNotationMelody(2,[],undefined,false,undefined,false,[["melody",480,3]],[[0,4,4]],480).copyBytes();
  const row = ["melody",0,120,360];
  const part = rests(base,[row,["melody",1,480,960]]).copyBytes();
  assert.deepEqual(rests(part,[]).copyBytes(),base);
  for (const bad of [["melody",0,0,720],["melody",1,0,240],["lower",0,0,240],["melody",0,0,true]]) {
    assert.throws(() => rests(base,[bad]),errorCode("SDK.INVALID_ARGUMENT"));
  }
  const note = {id:"new",startTick:0,endTickExclusive:240,pitch:60};
  assert.throws(() => sdk.stageNotationMelody(2,[note],part),errorCode("SDK.INVALID_ARGUMENT"));
  const stale = Buffer.from(Buffer.from(part).toString().replace("rest-group:120","rest-group:121"));
  assert.throws(() => rests(stale,[]),errorCode("SDK.UNSUPPORTED_FORMAT"));
});

test("notation melody multi-measure rests retain events and reject stale display ranges", async () => {
  const file = await readFile(new URL("../../../examples/sdk/notation-melody/multi-rests.ostf", import.meta.url));
  const set = sdk.stageNotationMultiMeasureRests, read = sdk.readNotationMultiMeasureRests;
  const base = set(file,[]).copyBytes();
  assert.deepEqual(read(base),[]);
  assert.deepEqual(read(file),[[1,5]]);
  const plain = JSON.parse(Buffer.from(base)), grouped = JSON.parse(file);
  const ext = grouped.notation.extensions["io.github.yoh-nak.ostf.multimeasure-rests"];
  assert.deepEqual(ext.data.groups,[["bar:1","bar:2","bar:3","bar:4"]]);
  delete grouped.notation.extensions;
  assert.deepEqual(grouped,plain);
  const native = await readFile(new URL("../../../examples/sdk/notation-melody/native-multi-rests.ostf", import.meta.url));
  assert.deepEqual(Buffer.from(set(base,[[1,5]]).copyBytes()),native);
  assert.deepEqual(Buffer.from(set(file,read(file)).copyBytes()),file);
  const convert = sdk.exportNotationMultiMeasureRests;
  assert.deepEqual(Buffer.from(convert(file,"d6-113")[0].copyBytes()),native);
  for (const score of [file,native]) {
    const warning = ["OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS"];
    assert.deepEqual(convert(score,"ostf-6.0.0"),[null,warning]);
    const [flat, diagnostics] = convert(score,"ostf-6.0.0",true);
    assert.deepEqual(diagnostics,warning);
    assert.deepEqual(flat.copyBytes(),base);
  }
  assert.deepEqual(convert(base,"ostf-6.0.0")[1],[]);
  assert.throws(() => convert(file,"unknown"));
  assert.throws(() => convert(file,"ostf-6.0.0",1));
  assert.deepEqual(read(native),[[1,5]]);
  assert.deepEqual(set(native,[]).copyBytes(),base);
  const updated = JSON.parse(native);
  assert.equal(updated.notation.extensions,undefined);
  assert.deepEqual(updated.notation.spans,[{id:"multi-rest:1",kind:"other",code:"ostf:multi-measure-rest",
    start:{measureId:"bar:1",offsetQuarter:{numerator:0,denominator:1}},
    end:{measureId:"bar:4",offsetQuarter:{numerator:4,denominator:1}}}]);
  for (const mutate of [n => n.extensions = JSON.parse(file).notation.extensions,
    n => n.spans[0].end.offsetQuarter.numerator = 3, n => n.spans[0].start.measureId = "bar:0",
    n => n.spans[0].code = "unknown:rest", n => n.spans.push(n.spans[0])]) {
    const copy = JSON.parse(native);
    mutate(copy.notation);
    assert.throws(() => read(Buffer.from(JSON.stringify(copy))),errorCode("SDK.UNSUPPORTED_FORMAT"));
  }
  updated.notation.spans = [];
  assert.deepEqual(updated,plain);
  const marked = sdk.stageNotationMarks(file,[["return","p"]],[]).copyBytes();
  assert.deepEqual(read(marked),[[1,5]]);
  for (const rows of [[[0,2]],[[4,6]],[[1,2]],[[1,4],[3,5]],[[3,5],[1,3]],[[1,3.5]],[[1,7]]]) {
    assert.throws(() => set(base,rows),errorCode("SDK.INVALID_ARGUMENT"));
  }
  for (const bad of [file.toString().replace('"bar:2","bar:3"','"bar:4","bar:3"'),
    file.toString().replace('"version":"1.0.0","data"','"version":"2.0.0","data"')]) {
    assert.throws(() => read(Buffer.from(bad)),errorCode("SDK.UNSUPPORTED_FORMAT"));
  }
});

test("notation melody proposes silent ranges without touching existing groups", async () => {
  const read = sdk.readNotationMultiMeasureRests, set = sdk.stageNotationMultiMeasureRests;
  const piano = sdk.stagePianoScore(10,[],[{id:"low",startTick:3840,endTickExclusive:4320,pitch:48}],[]).copyBytes();
  const manual = sdk.stageNotationRests(piano,[["lower",5,0,480]]).copyBytes();
  const saved = set(manual,[[6,8]]).copyBytes();
  const expected = [[0,2],[3,5],[6,8],[8,10]];
  assert.deepEqual(read(saved,true),expected);
  assert.deepEqual(read(saved),[[6,8]]);
  const accepted = set(saved,read(saved,true)).copyBytes();
  assert.deepEqual(read(accepted,true),expected);
  assert.deepEqual(set(accepted,[[6,8]]).copyBytes(),saved);
  const blank = sdk.stageNotationMelody(8,[]).copyBytes();
  const split = sdk.stageNotationSpelling(blank,[[0,0],[3,1]],[]).copyBytes();
  assert.deepEqual(read(sdk.stageNotationRepeats(split,[[1,6,2]]).copyBytes(),true),[[1,3],[3,6],[6,8]]);
  const bars = sdk.stageNotationMelody(6,[],undefined,false,undefined,false,[],[[0,4,4],[3,3,4]],480).copyBytes();
  assert.deepEqual(read(sdk.stageNotationEnding(bars,480).copyBytes(),true),[[1,3],[3,5]]);
  const legacy = await readFile(new URL("../../../examples/sdk/notation-melody/multi-rests.ostf",import.meta.url));
  assert.deepEqual(Buffer.from(set(legacy,read(legacy,true)).copyBytes()),legacy);
  assert.throws(()=>read(blank,1),errorCode("SDK.INVALID_ARGUMENT"));
});

test("notation melody multi-measure rests respect both hands, changes and navigation", () => {
  const set = sdk.stageNotationMultiMeasureRests, read = sdk.readNotationMultiMeasureRests;
  const piano = sdk.stagePianoScore(4,[],[],[]).copyBytes();
  const part = set(piano,[[0,4]]).copyBytes();
  const bad = fn => assert.throws(fn,errorCode("SDK.INVALID_ARGUMENT"));
  bad(() => sdk.stagePianoScore(4,[],[{id:"low",startTick:1920,endTickExclusive:2400,pitch:48}],[],part));
  bad(() => sdk.stageNotationRests(part,[["lower",2,0,480]]));
  bad(() => sdk.stageNotationSpelling(part,[[0,0],[2,1]],[]));
  bad(() => sdk.stageNotationRepeats(part,[[1,3,2]]));
  bad(() => sdk.stageNotationEnding(part,480));
  assert.deepEqual(read(sdk.stageNotationRepeats(part,[[0,4,2]]).copyBytes()),[[0,4]]);
  const bars = sdk.stageNotationMelody(5,[],undefined,false,undefined,false,[],[[0,4,4],[3,3,4]],480).copyBytes();
  bad(() => set(bars,[[0,3]]));
  bad(() => set(bars,[[1,5]]));
  assert.deepEqual(read(set(bars,[[1,3],[3,5]]).copyBytes()),[[1,3],[3,5]]);
});
