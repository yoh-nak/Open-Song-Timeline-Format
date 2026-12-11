import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtemp, readFile, unlink, rmdir, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { checkPcmAuditCliCases } from "./check_pcm_audit_cli_cases.mjs";

function withLocalFileUri(record) {
  assert.doesNotMatch(record.uri, /[?#]/u, "A CLI file location has no query or fragment");
  return { ...record, uri: pathToFileURL(fileURLToPath(record.uri)).href };
}

const [npmDirectory, python, pythonSite] = process.argv.slice(2);
if (!npmDirectory || process.argv.length > 5) {
  console.error("Usage: node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [PYTHON [PYTHON_SITE_DIR]]");
  process.exit(2);
}
const packageDirectory = resolve(npmDirectory);
const metadata = JSON.parse(await readFile(join(packageDirectory, "package.json"), "utf8"));
assert.equal(metadata.bin["ostf-validate"], "./bin/ostf-validate.mjs");
assert.equal(metadata.bin["ostf-convert"], "./bin/ostf-convert.mjs");
const { ByteSequence, DraftOstfpScaleHost, compareDraftVisitDurationLimit, inspectNativeOstfpDraft, inspectOstfp, inspectOstfpVelocityEditScope, PcmComparisonUnavailableError, pcmWaveS16leDecoder, pcmWaveS24leDecoder,
  encodeDraftToolProposalRequest, inspectCore, negotiateDraftTool, parseDraftNoteSplits, parseDraftToolDescription, parseDraftVelocityChanges, recomputePackagedObservation, writeDraftCoreNoteVelocities,
  encodeDraftScaleContext, readDraftScaleContext, stageDraftScaleAdditions, writeDraftCoreScaleAdditions,
  writeOstfpNoteSplits, writeOstfpNoteVelocities, migrateOstfpToNativeDraft, migrateDraftOstfpToCandidate, projectCandidateCoreToBaseline,
  inspectNativeOstfpCandidate, inspectOstfpHostInventory, replaceCandidateScoreTitle, setCandidateScoreSubtitle, projectCandidateOstfpToBaseline, attachDraftPackageEvidence,
  authorDraftSessionSnapshot, attachDraftSessionSnapshot, saveEfficientCheckpoint, stageDraftNoteSplits } =
  await import(pathToFileURL(join(packageDirectory, "dist", "index.js")));
const { writeStoredOstfp } = await import(pathToFileURL(join(packageDirectory, "dist", "zip.js")));
const operation = { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: ["edit-transaction"] };
const host = { revisions: [1], operations: [operation] };
let descriptor = JSON.stringify(host);
let nativeProposal;
let toolClassId = "fixture-utility";
let instrumentClassId = "fixture-instrument";
const {
  OSTF_VST3_PROBE: probe, OSTF_VST3_FIXTURE: module,
} = process.env;
if (probe || module) {
  assert.ok(probe && module, "Set both OSTF_VST3_PROBE and OSTF_VST3_FIXTURE");
  const result = spawnSync(resolve(probe), [resolve(module), "--fixture"], { encoding: "utf8", timeout: 30000 });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
  const prefix = "OSTF Tools descriptor: ";
  const lines = result.stdout.split(/\r?\n/u).filter(line => line.startsWith(prefix));
  assert.equal(lines.length, 1);
  descriptor = lines[0].slice(prefix.length);
  const proposalPrefix = "OSTF Tools proposal: ";
  const proposals = result.stdout.split(/\r?\n/u).filter(line => line.startsWith(proposalPrefix));
  assert.equal(proposals.length, 1);
  nativeProposal = proposals[0].slice(proposalPrefix.length);
  const classIdFrom = prefix => {
    const matches = result.stdout.split(/\r?\n/u).filter(line => line.startsWith(prefix));
    assert.equal(matches.length, 1);
    const id = matches[0].slice(prefix.length);
    assert.match(id, /^[0-9A-F]{32}$/u);
    return id;
  };
  toolClassId = classIdFrom("OSTF Tools class ID: ");
  instrumentClassId = classIdFrom("Ordinary VST3 class ID: ");
}
const capability = parseDraftToolDescription(Buffer.from(descriptor));
const agreement = negotiateDraftTool(host, capability, operation.target, new Set(operation.requiredHostFeatures));
assert.deepEqual(agreement, { revision: 1, operations: [operation.operation] });
assert.equal(negotiateDraftTool(host, capability, operation.target, new Set()), null);
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import json, sys
site, descriptor, host_json = sys.argv[1:]
if site:
    sys.path.insert(0, site)
from ostf_sdk import negotiate_draft_tool, parse_draft_tool_description
host = json.loads(host_json)
tool = parse_draft_tool_description(descriptor.encode())
operation = host["operations"][0]
assert negotiate_draft_tool(host, tool, operation["target"], operation["requiredHostFeatures"]) == {
    "revision": 1, "operations": [operation["operation"]],
}
assert negotiate_draft_tool(host, tool, operation["target"], []) is None
`, pythonSite ? resolve(pythonSite) : "", descriptor, JSON.stringify(host)], { encoding: "utf8", timeout: 30000 });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log(`Installed OSTF Tools negotiation verified (${probe ? "native Windows fixture" : "JSON fixture"})`);
const fixture = JSON.parse(await readFile(new URL("../sdk/fixtures/lite-collapse-cases.json", import.meta.url), "utf8"));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const bytes = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
const decimalScore = JSON.stringify({ ...fixture.core, timeline: { ...fixture.core.timeline, tempoChanges: [{ at: 0, bpm: 62.5 }] },
  performancePlans: [{ id: "plan", mode: "orderedFinite", defaultRealization: "fixed",
    visits: [{ id: "visit", ordinal: 0, parts: [], sourceRange: { start: 0, duration: 960 } }] }] });
const decimalOffer = '{"maxDurationSeconds":0.96}';
const candidateDecimalScore = JSON.stringify({ ...JSON.parse(decimalScore), version: "6.0.0" });
const withoutDuration = JSON.parse(candidateDecimalScore);
delete withoutDuration.timeline.duration;
const unboundedDecimalScore = JSON.stringify(withoutDuration);
for (const source of [decimalScore, candidateDecimalScore, unboundedDecimalScore]) {
  const compare = offer => compareDraftVisitDurationLimit(Buffer.from(source), Buffer.from(offer), limits.maxExpandedBytes,
    { performancePlanId: "plan", visitId: "visit", startTick: 0, durationTicks: 960 });
  assert.equal(compare(decimalOffer), "within-limit");
  assert.equal(compare('{"maxDurationSeconds":0.959999999999999999}'), "incompatible");
}
withoutDuration.timeline.sections = [
  { id: "early", start: 0, duration: 480 },
  { id: "late", start: 960, duration: 480 },
];
withoutDuration.timeline.tempoChanges.push({ at: 960, bpm: 125 });
const visit = withoutDuration.performancePlans[0].visits[0];
delete visit.sourceRange;
visit.sourceSectionIds = ["late", "early"];
visit.ordinal = 1;
withoutDuration.performancePlans[0].visits.push({
  id: "prior", ordinal: 0, parts: [], sourceRange: { start: 0, duration: 480 },
});
const reorderedDecimalScore = JSON.stringify(withoutDuration);
const compareReordered = (offer, startTick = 720, durationTicks = 720) => compareDraftVisitDurationLimit(
  Buffer.from(reorderedDecimalScore), Buffer.from(offer), limits.maxExpandedBytes,
  { performancePlanId: "plan", visitId: "visit", startTick, durationTicks },
);
assert.equal(compareReordered('{"maxDurationSeconds":0.60}'), "within-limit");
assert.equal(compareReordered('{"maxDurationSeconds":0.599999999999999999}'), "incompatible");
for (const start of [479, 721]) {
  assert.throws(() => compareReordered(decimalOffer, start),
    error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
}
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import sys
site, score, candidate, unbounded, reordered, offer = sys.argv[1:]
if site:
    sys.path.insert(0, site)
from ostf_sdk import SdkError, compare_draft_visit_duration_limit
for source in (score, candidate, unbounded):
    args = dict(performance_plan_id="plan", visit_id="visit", start_tick=0, duration_ticks=960)
    assert compare_draft_visit_duration_limit(source.encode(), offer.encode(), 65536, **args) == "within-limit"
    assert compare_draft_visit_duration_limit(source.encode(), b'{"maxDurationSeconds":0.959999999999999999}',
                                             65536, **args) == "incompatible"
range_args = dict(performance_plan_id="plan", visit_id="visit", start_tick=720, duration_ticks=720)
assert compare_draft_visit_duration_limit(reordered.encode(), b'{"maxDurationSeconds":0.60}',
                                         65536, **range_args) == "within-limit"
assert compare_draft_visit_duration_limit(reordered.encode(), b'{"maxDurationSeconds":0.599999999999999999}',
                                         65536, **range_args) == "incompatible"
for start in (479, 721):
    try:
        compare_draft_visit_duration_limit(reordered.encode(), offer.encode(), 65536,
                                           **dict(range_args, start_tick=start))
    except SdkError as error:
        assert error.diagnostic.code == "SDK.UNRESOLVED_RESOURCE"
    else:
        raise AssertionError("range outside the selected Visit was accepted")
`, pythonSite ? resolve(pythonSite) : "", decimalScore, candidateDecimalScore, unboundedDecimalScore, reorderedDecimalScore, decimalOffer], { encoding: "utf8", timeout: 30000 });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log("Installed draft decimal duration API verified");
const original = bytes("<score-partwise/>");
const identity = await original.identify();
const core = bytes(JSON.stringify({ ...fixture.core, resources: [
  { id: "original", kind: "text", uri: "materials/source.xml", sha256: identity.sha256 },
], interchange: { profileVersion: "1.0.0", id: "map", bindings: [], fragments: [], conversions: [],
  sources: [{ id: "import", resourceId: "original", format: "musicxml", sha256: identity.sha256,
    mediaType: "application/xml", importMethod: "attached", originalPreserved: true }] } }));
const scorePath = "score.ostf";
const manifest = bytes(JSON.stringify({
  packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "cli-smoke", title: "CLI smoke",
  score: { path: scorePath, format: "OSTF", version: "5.4.0", sha256: (await core.identify()).sha256 },
  documents: [],
  assets: [{ id: "asset", path: "materials/source.xml", purpose: "scoreAttachment", mediaType: "application/xml",
    sha256: identity.sha256, sizeBytes: identity.byteLength }],
  bindings: [{ documentPath: scorePath, resourceId: "original", assetId: "asset", resourceKind: "coreResource" }],
}));
const archive = writeStoredOstfp(scorePath, bytes("application/vnd.ostf-project+zip"), manifest, core,
  [["materials/source.xml", original]], limits);
const sourceIdentity = await archive.identify();
assert.deepEqual(await inspectOstfpVelocityEditScope(archive.copyBytes(), limits), {
  archiveIdentity: sourceIdentity, packageReviewRequired: false, reviews: [],
});
if (python) {
  const result = spawnSync(resolve(python), ["-I", "-c", `
import base64, sys
site, archive, sha256 = sys.argv[1:]
if site:
    sys.path.insert(0, site)
from ostf_sdk import OstfpLimits, inspect_ostfp_velocity_edit_scope
payload = base64.b64decode(archive)
report = inspect_ostfp_velocity_edit_scope(payload, OstfpLimits(
    max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16))
assert report.archive_identity.sha256 == sha256
assert report.archive_identity.byte_length == len(payload)
assert not report.package_review_required and report.reviews == ()
`, pythonSite ? resolve(pythonSite) : "", Buffer.from(archive.copyBytes()).toString("base64"), sourceIdentity.sha256],
  { encoding: "utf8", timeout: 30000 });
  assert.equal(result.status, 0, result.error?.message ?? result.stderr);
}
console.log("Installed OSTFP velocity edit preflight API verified");
const interop = JSON.parse(await readFile(new URL("../sdk/fixtures/draft-interop-cases.json", import.meta.url), "utf8"));
const prior = await inspectNativeOstfpDraft(Buffer.from(interop.replacement.base.project, "base64"), limits);
const parse = member => JSON.parse(Buffer.from(member.copyBytes()).toString("utf8"));
const draftManifest = parse(prior.readMember("manifest.json"));
const productionDescriptor = draftManifest.documents.find(row => row.role === "productionSession");
const production = parse(prior.readMember(productionDescriptor.path));
const migrationNamespace = "org.ostf.render-migration";
production.audioModel.renders[0].extensions = { [migrationNamespace]: { version: "1.0.0", data: {
  sourceHistoryId: "missing-history", productionPath: productionDescriptor.path,
  renderId: "historic-render", scoreSha256: draftManifest.score.sha256,
} } };
const productionBytes = bytes(JSON.stringify(production));
productionDescriptor.sha256 = (await productionBytes.identify()).sha256;
const reserved = new Set(["mimetype", "manifest.json", prior.scorePath]);
const trailing = prior.memberPaths.filter(path => !reserved.has(path))
  .map(path => [path, path === productionDescriptor.path ? productionBytes : prior.readMember(path)]);
const snapshotIdentity = await prior.original.identify();
const snapshotPath = "history/pre-edit.ostfp";
draftManifest.history = [{ id: "pre-edit", path: snapshotPath, kind: "project",
  formatVersion: "2.0.0-draft.1", ...snapshotIdentity }];
trailing.push([snapshotPath, prior.original]);
const invalidProvenance = writeStoredOstfp(prior.scorePath, prior.readMember("mimetype"), bytes(JSON.stringify(draftManifest)),
  prior.score.original, trailing, limits);

function wave(samples, rate, channels) {
  const result = Buffer.alloc(44 + samples.length * 2);
  result.write("RIFF", 0);
  result.writeUInt32LE(result.length - 8, 4);
  result.write("WAVEfmt ", 8);
  result.writeUInt32LE(16, 16);
  result.writeUInt16LE(1, 20);
  result.writeUInt16LE(channels, 22);
  result.writeUInt32LE(rate, 24);
  result.writeUInt32LE(rate * channels * 2, 28);
  result.writeUInt16LE(channels * 2, 32);
  result.writeUInt16LE(16, 34);
  result.write("data", 36);
  result.writeUInt32LE(result.length - 44, 40);
  samples.forEach((sample, i) => result.writeInt16LE(sample, 44 + 2 * i));
  return result;
}

async function createAuditFixture(referencePackage) {
  const root = new URL("../reference/ostf-5.4.0/examples/", import.meta.url);
  const pcm = JSON.parse(await readFile(new URL("../sdk/fixtures/pcm-observation-comparison.json", import.meta.url)));
  const { localResourceId, externalResourceId, frameCount, offsetRms } = pcm.mixedPackage;
  const alternate = offsetRms.incompatibleReferences[1];
  const local = bytes(await readFile(new URL("../examples/sdk/pcm-depth/take-24.wav", import.meta.url)));
  const external = bytes(wave(alternate.samples, alternate.sampleRateHz, alternate.audioChannels));
  const project = await inspectOstfp(referencePackage, limits);
  const manifestValue = parse(project.readMember("manifest.json"));
  const descriptor = manifestValue.documents.find(row => row.role === "reproducibility");
  const report = parse(project.readMember(descriptor.path));
  const observation = report.observations[0];
  delete observation.expectedOutcome;
  Object.assign(observation, { status: "met", basis: "execution", observer: "synthetic-cli-test",
    observedAt: "2026-11-28T00:00:00Z", environmentId: report.environments[0].id, evidenceResourceIds: [externalResourceId] });
  const observedClaim = report.claims.find(row => row.id === observation.claimId);
  observedClaim.reference = { resourceId: externalResourceId };
  observedClaim.criterion = { kind: "pcm-max-absolute-error", alignment: "none", tolerance: 0.5 };
  for (const [id, artifact, sampleRateHz, audioChannels, decoderDescription] of [
    [localResourceId, local, pcm.sampleRateHz, pcm.audioChannels, pcmWaveS24leDecoder],
    [externalResourceId, external, alternate.sampleRateHz, alternate.audioChannels, pcmWaveS16leDecoder],
  ]) {
    Object.assign(report.resources.find(row => row.id === id), await artifact.identify(), { mediaType: "audio/wav",
      decodedAudio: { sampleRateHz, audioChannels, frameCount, sampleConvention: "normalized-linear-amplitude",
        decoderDescription } });
  }
  const binding = id => manifestValue.bindings.find(row => row.resourceKind === "reproducibilityResource" && row.resourceId === id);
  const localAsset = manifestValue.assets.find(row => row.id === binding(localResourceId).assetId);
  const removed = binding(externalResourceId);
  manifestValue.bindings = manifestValue.bindings.filter(row => row !== removed);
  manifestValue.assets = manifestValue.assets.filter(row => row.id !== removed.assetId);
  Object.assign(localAsset, { mediaType: "audio/wav", sizeBytes: local.byteLength, sha256: (await local.identify()).sha256 });
  const reportBytes = bytes(JSON.stringify(report));
  descriptor.sha256 = (await reportBytes.identify()).sha256;
  const profile = JSON.parse(await readFile(new URL("07-implementation-profile.json", root)));
  const profileClaim = profile.claims[0];
  profileClaim.basis = "reported-observation";
  profileClaim.evidence = [{ document: { ...await reportBytes.identify(), mediaType: "application/json" },
    recordType: "observation", recordId: observation.id }];
  const profileBytes = Buffer.from(JSON.stringify(profile));
  const members = [...manifestValue.documents, ...manifestValue.assets].map(({ path }) =>
    [path, path === descriptor.path ? reportBytes : path === localAsset.path ? local : project.readMember(path)]);
  const archive = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), bytes(JSON.stringify(manifestValue)),
    project.score.original, members, limits);
  const inspected = await inspectOstfp(archive.copyBytes(), limits);
  const externalResources = new Map([[externalResourceId, external.copyBytes()]]);
  try {
    await recomputePackagedObservation(profileBytes, 65536, profileClaim.id, 0, inspected,
      descriptor.path, 65536, 65536, 65536, frameCount, { externalResources });
  } catch (error) {
    if (!(error instanceof PcmComparisonUnavailableError) || error.mismatch.field !== "audioChannels") throw error;
    return { archive, profileBytes, claimId: profileClaim.id, path: descriptor.path, audit: error.toAuditRecord(), externalResources };
  }
  throw new Error("Expected the synthetic mixed-channel comparison to be unavailable.");
}

const directory = await mkdtemp(join(tmpdir(), "ostf-installed-cli-"));
const source = join(directory, "source.ostfp");
const output = join(directory, "original.xml");
const draft = join(directory, "draft.ostfp");
const restored = join(directory, "restored.ostfp");
const blocked = join(directory, "reproducibility.ostfp");
const invalidRender = join(directory, "invalid-render.ostfp");
const auditFiles = [];
try {
  await writeFile(source, archive.copyBytes());
  const referencePackage = await readFile(new URL("../reference/ostf-5.4.0/examples/09-reproducibility.ostfp", import.meta.url));
  await writeFile(blocked, referencePackage);
  await writeFile(invalidRender, invalidProvenance.copyBytes());
  const pcmAudit = await createAuditFixture(referencePackage);
  const store = async (name, contents) => {
    const path = join(directory, name);
    if (!auditFiles.includes(path)) auditFiles.push(path);
    await writeFile(path, contents);
    return path;
  };
  const liteReference = new URL("../reference/ostf-5.4.0/examples/06-lite-loss-report.json", import.meta.url);
  const authoredLite = JSON.parse(await readFile(liteReference, "utf8"));
  const richSource = fileURLToPath(new URL(authoredLite.source.uri, liteReference));
  const wrapperScore = bytes(JSON.stringify(fixture.core));
  const wrapperManifest = { packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: fixture.wrapper.projectId,
    title: fixture.core.song.title, score: { path: scorePath, format: "OSTF", version: "5.4.0",
      sha256: (await wrapperScore.identify()).sha256 }, documents: [], assets: [], bindings: [] };
  const wrapper = writeStoredOstfp(scorePath, bytes("application/vnd.ostf-project+zip"),
    bytes(JSON.stringify(wrapperManifest)), wrapperScore, [], limits);
  const liteInput = await store("lite-wrapper.ostfp", wrapper.copyBytes());
  const extension = { operation: "example.org/quantize-clip-v1", target: "clip-selection", requiredHostFeatures: ["edit-transaction"] };
  if (probe && capability.operations.some(entry => entry.operation === extension.operation)) {
    const extensionAgreement = negotiateDraftTool({ revisions: [1], operations: [extension] }, capability,
      extension.target, new Set(extension.requiredHostFeatures));
    assert.deepEqual(extensionAgreement, { revision: 1, operations: [extension.operation] });
    const request = async (name, payload) => {
      const path = await store(name, payload);
      return spawnSync(resolve(probe), [resolve(module), "--class-id", toolClassId, "--proposal-request", path],
        { encoding: "utf8", timeout: 30000 });
    };
    const encodeRequest = (entry, input) => encodeDraftToolProposalRequest(
      { revisions: [1], operations: [entry] }, capability, entry.target,
      new Set(entry.requiredHostFeatures), entry.operation, Buffer.from(input));
    const velocityReply = await request("shared-velocity.json",
      encodeRequest(operation, '[{"noteId":"n1","before":60},{"noteId":"n2","before":null}]'));
    const prefix = /^OSTF Tools shared proposal: (.+)$/mu;
    assert.equal(velocityReply.status, 0, velocityReply.error?.message ?? velocityReply.stderr);
    assert.equal(prefix.exec(velocityReply.stdout)?.[1], nativeProposal);
    const extensionInput = '{"clipId":"clip1","startTick":121}';
    const encodedExtension = encodeRequest(extension, extensionInput);
    if (python) {
      const encoded = spawnSync(resolve(python), ["-I", "-c", `
import json, sys
site, descriptor, operation_json, input_json = sys.argv[1:]
if site:
    sys.path.insert(0, site)
from ostf_sdk import encode_draft_tool_proposal_request, parse_draft_tool_description, parse_draft_tool_proposal_request
operation = json.loads(operation_json)
request = encode_draft_tool_proposal_request({"revisions": [1], "operations": [operation]},
    parse_draft_tool_description(descriptor.encode()), operation["target"], operation["requiredHostFeatures"],
    operation["operation"], input_json.encode())
assert parse_draft_tool_proposal_request(request)["input"] == json.loads(input_json)
sys.stdout.buffer.write(request)
`, pythonSite ? resolve(pythonSite) : "", descriptor, JSON.stringify(extension), extensionInput], { timeout: 30000 });
      assert.equal(encoded.status, 0, encoded.error?.message ?? encoded.stderr?.toString());
      assert.deepEqual(encoded.stdout, Buffer.from(encodedExtension));
    }
    const extensionReply = await request("shared-extension.json", encodedExtension);
    assert.equal(extensionReply.status, 0, extensionReply.error?.message ?? extensionReply.stderr);
    assert.deepEqual(JSON.parse(prefix.exec(extensionReply.stdout)?.[1]), { clipId: "clip1", startTick: 120 });
    const rejected = await request("shared-unavailable.json", JSON.stringify({
      revision: extensionAgreement.revision, operation: "example.org/unavailable-v1", target: extension.target, input: {},
    }));
    assert.equal(rejected.status, 4, rejected.error?.message ?? rejected.stderr);
    assert.doesNotMatch(rejected.stdout, prefix);
    console.log("Native shared OSTF proposal transport matched legacy velocity and carried an extension operation");
  }
  const candidateLimits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
  const candidateSource = await readFile(new URL("../reference/ostf-5.4.0/examples/04-portable-dsp.ostfp", import.meta.url));
  const candidateDraft = await migrateOstfpToNativeDraft(candidateSource, candidateLimits);
  const candidate = await migrateDraftOstfpToCandidate(candidateDraft.output.copyBytes(), candidateLimits);
  const addExternalAsset = async onMissing => {
    const project = candidate.inspection;
    const manifest = JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
    manifest.externalAssets = [{ id: "external-preview", uri: "https://example.invalid/preview.wav",
      purpose: "other", onMissing, authorizationRequired: true }];
    const basePaths = new Set(["mimetype", "manifest.json", project.scorePath]);
    const members = project.memberPaths.filter(path => !basePaths.has(path)).map(path => [path, project.readMember(path)]);
    const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), bytes(JSON.stringify(manifest)),
      project.score.original, members, candidateLimits);
    return { path: await store(`candidate-external-${onMissing}.ostfp`, output.copyBytes()), output };
  };
  const externalWarn = await addExternalAsset("warn");
  const externalFail = await addExternalAsset("fail");
  const memo = bytes("Local memo bytes");
  const memoIdentity = await memo.identify();
  const unboundScore = bytes(JSON.stringify({
    ...JSON.parse(decimalScore), version: "6.0.0",
    resources: [{ id: "unbound-memo", kind: "text", uri: "memo.txt", sha256: memoIdentity.sha256 }],
  }));
  const resourceManifest = {
    packageFormat: "OSTFP", packageVersion: "2.0.0", projectId: "unbound", title: "Unbound resource",
    score: { path: "score.ostf", format: "OSTF", version: "6.0.0", sha256: (await unboundScore.identify()).sha256 },
    documents: [], assets: [], bindings: [],
  };
  const mime = bytes("application/vnd.ostf-project+zip");
  const unboundArchive = writeStoredOstfp("score.ostf", mime, bytes(JSON.stringify(resourceManifest)), unboundScore, [], candidateLimits);
  const unboundPath = await store("candidate-unbound.ostfp", unboundArchive.copyBytes());
  const finiteBaselinePath = await store("finite-baseline.ostf", decimalScore);
  const takeScoreCases = [];
  const takeScore = JSON.parse(await readFile(new URL("../examples/sdk/midi-take-selection.candidate.ostf", import.meta.url)));
  const takeMember = "arrangement/melody.ostf";
  const fixedTakeProjection = await projectCandidateCoreToBaseline(bytes(JSON.stringify(takeScore)).copyBytes(), limits.maxExpandedBytes);
  const fixedTakeScore = JSON.parse(Buffer.from(fixedTakeProjection.output.copyBytes()));
  for (const selection of ["silent-comp", "absent"]) {
    takeScore.takeGroups[0].activeCompId = selection;
    const score = bytes(JSON.stringify(takeScore));
    const manifest = { packageFormat: "OSTFP", packageVersion: "2.0.0", projectId: "takes", title: "MIDI takes",
      score: { path: takeMember, format: "OSTF", version: "6.0.0", sha256: (await score.identify()).sha256 },
      documents: [], bindings: [], assets: [] };
    const archive = writeStoredOstfp(takeMember, mime, bytes(JSON.stringify(manifest)), score, [], limits);
    fixedTakeScore.takeGroups[0].activeCompId = selection;
    const fixedScore = bytes(JSON.stringify(fixedTakeScore));
    const fixedManifest = { ...manifest, packageVersion: "1.4.0", score: {
      ...manifest.score, version: "5.4.0", sha256: (await fixedScore.identify()).sha256 } };
    const fixedArchive = writeStoredOstfp(takeMember, mime, bytes(JSON.stringify(fixedManifest)), fixedScore, [], limits);
    takeScoreCases.push({ selection, corePath: await store(`midi-${selection}.ostf`, score.copyBytes()),
      packagePath: await store(`midi-${selection}.ostfp`, archive.copyBytes()),
      fixedPath: await store(`midi-fixed-${selection}.ostfp`, fixedArchive.copyBytes()) });
  }
  const cropCases = [];
  const cropAudio = bytes(wave(Array(100).fill(0), 48000, 1));
  const cropAudioHash = (await cropAudio.identify()).sha256;
  for (const [scoreText, packageVersion, profileVersion] of [
    [decimalScore, "1.4.0", "0.7.0"], [candidateDecimalScore, "2.0.0", "0.8.0"],
  ]) {
    const score = bytes(scoreText);
    const version = JSON.parse(scoreText).version;
    const scoreHash = (await score.identify()).sha256;
    const take = { id: "source", channelId: "track", sourceAssetId: "audio", startTick: 0,
      durationTicks: 3, sourceStartFrame: 0, sourceFrameCount: 100, playbackMode: "fit",
      pitchPolicy: "followRate", gainDb: 0, mute: true };
    const production = bytes(JSON.stringify({
      profile: "OSTF-Production-Session", profileVersion, score: { formatVersion: version, sha256: scoreHash },
      channels: [{ id: "track", kind: "track", trackId: fixture.core.tracks[0].id, outputChannelId: "master" },
        { id: "master", kind: "master" }].map(channel => ({ ...channel, deviceIds: [], audioChannels: 2,
        gainDb: 0, pan: 0, mute: false, solo: false, soloSafe: false })),
      devices: [], assets: [{ id: "audio", purpose: "audioSource", uri: "source.wav", sha256: cropAudioHash,
        byteLength: cropAudio.byteLength, mediaType: "audio/wav", audioChannels: 1, sampleRateHz: 48000, frameCount: 100 }],
      audioRegions: [take, { ...take, id: "output", startTick: 1, durationTicks: 1,
        sourceStartFrame: 33, sourceFrameCount: 34, mute: false }],
      audioTakeGroups: [{ id: "group", channelId: "track", startTick: 0, durationTicks: 3, activeCompId: "comp",
        takes: [{ id: "take", kind: "take", audioRegionIds: ["source"] }],
        comps: [{ id: "comp", outputMode: "regions", outputAudioRegionIds: ["output"], compRegions: [
          { id: "before", kind: "silence", startTick: 0, durationTicks: 1 },
          { id: "middle", kind: "source", startTick: 1, durationTicks: 1, takeId: "take", audioRegionId: "source" },
          { id: "after", kind: "silence", startTick: 2, durationTicks: 1 },
        ] }] }],
    }));
    const manifest = bytes(JSON.stringify({ packageFormat: "OSTFP", packageVersion, projectId: "crop", title: "Crop",
      score: { path: scorePath, format: "OSTF", version, sha256: scoreHash },
      documents: [{ id: "production", path: "production.json", role: "productionSession", family: "OSTF-Production-Session",
        version: profileVersion, sha256: (await production.identify()).sha256 }],
      assets: [{ id: "audio", purpose: "audioSource", path: "source.wav", mediaType: "audio/wav",
        sizeBytes: cropAudio.byteLength, sha256: cropAudioHash }],
      bindings: [{ documentPath: "production.json", resourceKind: "productionAsset", resourceId: "audio", assetId: "audio" }] }));
    const archive = writeStoredOstfp(scorePath, mime, manifest, score,
      [["production.json", production], ["source.wav", cropAudio]], limits);
    const content = Buffer.from(archive.copyBytes());
    cropCases.push({ path: await store(`fractional-crop-${version}.ostfp`, content), content });
  }
  const memoBinding = { documentPath: "score.ostf", resourceKind: "coreResource", resourceId: "unbound-memo", assetId: "memo" };
  const memoDescriptor = { id: "memo", path: "memo.txt", purpose: "other", mediaType: "text/plain",
    sha256: memoIdentity.sha256, sizeBytes: memoIdentity.byteLength };
  const boundArchive = writeStoredOstfp("score.ostf", mime, bytes(JSON.stringify({
    ...resourceManifest, assets: [memoDescriptor], bindings: [memoBinding],
  })), unboundScore, [["memo.txt", memo]], candidateLimits);
  const boundPath = await store("candidate-bound.ostfp", boundArchive.copyBytes());
  const candidatePath = await store("candidate.ostfp", candidate.output.copyBytes());
  const malformedCandidateScore = JSON.parse(Buffer.from(candidate.inspection.score.original.copyBytes()));
  malformedCandidateScore.ppq = 0;
  const malformedCandidateCorePath = await store("auto-invalid-candidate-score.ostf", JSON.stringify(malformedCandidateScore));
  const candidateMembers = candidate.inspection;
  const candidateManifestBytes = candidateMembers.readMember("manifest.json").copyBytes();
  const candidateManifestValue = JSON.parse(Buffer.from(candidateManifestBytes));
  const referenceCases = [];
  for (const [name, tracks] of [["empty", []], ["unresolved-vocal", [
    { id: "choir", name: "Choir", kind: "chorus", memberTrackIds: ["missing-vocal"] },
  ]]]) {
    const score = { ...JSON.parse(Buffer.from(candidateMembers.score.original.copyBytes())),
      specialTracks: { id: "special", profileVersion: "1.0.0", tracks } };
    const data = ByteSequence.capture(Buffer.from(JSON.stringify(score)), candidateLimits.maxExpandedBytes);
    const declaration = { packageFormat: "OSTFP", packageVersion: "2.0.0", projectId: "special-tracks",
      title: "Special Tracks", score: { ...candidateManifestValue.score, sha256: (await data.identify()).sha256 },
      documents: [], assets: [], bindings: [] };
    const archive = writeStoredOstfp(candidateMembers.scorePath, candidateMembers.readMember("mimetype"),
      ByteSequence.capture(Buffer.from(JSON.stringify(declaration)), candidateLimits.maxExpandedBytes), data, [], candidateLimits);
    referenceCases.push({
      expected: tracks.length ? "SDK.UNRESOLVED_RESOURCE" : null,
      core: await store(`special-${name}.ostf`, data.copyBytes()),
      package: await store(`special-${name}.ostfp`, archive.copyBytes()),
    });
  }
  const { core: vocalScore } = JSON.parse(await readFile(new URL("../sdk/fixtures/lite-collapse-cases.json", import.meta.url)));
  const vocalClip = vocalScore.tracks[0].clips[0];
  vocalClip.vocalPerformances = [{ id: "vocal-performance", voiceId: "missing-voice", noteIds: [vocalClip.notes[0].id] }];
  const vocalCases = [];
  const vocalScorePath = "arrangement/vocal.ostf";
  for (const [scoreVersion, packageVersion] of [["5.4.0", "1.4.0"], ["6.0.0", "2.0.0"]]) {
    const scorePath = scoreVersion === "6.0.0" ? vocalScorePath : "score.ostf";
    const score = bytes(JSON.stringify({ ...vocalScore, version: scoreVersion }));
    const manifest = { packageFormat: "OSTFP", packageVersion, projectId: "vocal-references",
      title: "Vocal references", score: { path: scorePath, format: "OSTF", version: scoreVersion,
        sha256: (await score.identify()).sha256 }, documents: [], assets: [], bindings: [] };
    const archive = writeStoredOstfp(scorePath, mime, bytes(JSON.stringify(manifest)), score, [], candidateLimits);
    vocalCases.push({
      candidate: scoreVersion === "6.0.0",
      core: await store(`vocal-${scoreVersion}.ostf`, score.copyBytes()),
      package: await store(`vocal-${scoreVersion}.ostfp`, archive.copyBytes()),
    });
  }
  const candidateScore = JSON.parse(Buffer.from(candidateMembers.score.original.copyBytes()));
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
  for (const [name, fields, expected] of [
    ["missing-clock", { musicalModel: model }, "SDK.UNRESOLVED_RESOURCE"],
    ["resolved-clock", { musicalModel: { ...model, timeMaps: [{ ...model.timeMaps[0], toClockId: "target-clock" }] } }, null],
    ["missing-anchor", { notation }, "SDK.UNRESOLVED_RESOURCE"],
    ["resolved-anchor", { notation: { ...notation, spans: [{ ...notation.spans[0],
      start: { measureId: "measure", offsetQuarter: zero } }] } }, null],
  ]) {
    const data = bytes(JSON.stringify({ ...candidateScore, ...fields }));
    const declaration = { packageFormat: "OSTFP", packageVersion: "2.0.0", projectId: "score-references",
      title: "Score references", score: { ...candidateManifestValue.score, sha256: (await data.identify()).sha256 },
      documents: [], assets: [], bindings: [] };
    const archive = writeStoredOstfp(candidateMembers.scorePath, mime, bytes(JSON.stringify(declaration)), data, [], candidateLimits);
    referenceCases.push({ expected,
      core: await store(name + ".ostf", data.copyBytes()),
      package: await store(name + ".ostfp", archive.copyBytes()),
    });
  }
  const productionDeclaration = candidateManifestValue.documents.find(doc => doc.role === "productionSession");
  const reproPath = "evidence/report.json";
  const reproDocument = {
    profile: "OSTF-Reproducibility", profileVersion: "1.1.0", id: "validation",
    score: { formatVersion: "6.0.0", sha256: candidateManifestValue.score.sha256 }, resources: [],
  };
  const reproCases = [];
  const resourceWithDependency = dependency => ({
    id: "self", kind: "evidence", uri: "result.json", mediaType: "application/json",
    byteLength: 0, sha256: "0".repeat(64), dependencies: [dependency],
  });
  for (const [name, fields, finding] of [
    ["cycle", { resources: [resourceWithDependency("self")] },
      { pointer: "/resources/0/dependencies", keyword: "SDK.INVALID_STRUCTURE" }],
    ["missing-dependency", { resources: [resourceWithDependency("absent")] },
      { pointer: "/resources/0/dependencies/0", keyword: "SDK.UNRESOLVED_RESOURCE" }],
    ["invalid-claims", { claims: {} }],
  ]) {
    const member = bytes(JSON.stringify({ ...reproDocument, ...fields }));
    const declaration = { packageFormat: "OSTFP", packageVersion: "2.0.0", projectId: "repro-validation",
      title: "Reproducibility validation", score: candidateManifestValue.score, assets: [], bindings: [],
      documents: [{ id: "report", role: "reproducibility", family: reproDocument.profile,
        version: reproDocument.profileVersion, path: reproPath, sha256: (await member.identify()).sha256 }] };
    const archive = writeStoredOstfp(candidateMembers.scorePath, mime, bytes(JSON.stringify(declaration)),
      candidateMembers.score.original, [[reproPath, member]], candidateLimits).copyBytes();
    reproCases.push({ path: await store("repro-" + name + ".ostfp", archive), archive, finding });
  }
  const originalProduction = JSON.parse(Buffer.from(candidateMembers.readMember(productionDeclaration.path).copyBytes()));
  const autoCases = [];
  for (const [name, changeDeclaration, changeProduction, expectedStage, expectedCode] of [
    ["unsupported-manifest", declaration => { declaration.packageVersion = "2.0.0-draft.1"; }, null, "format-detection", "SDK.UNSUPPORTED_FORMAT"],
    ["mixed-score", declaration => { declaration.score.version = "5.4.0"; }, null, "candidate-package", "SDK.UNSUPPORTED_FORMAT"],
    ["mixed-production-descriptor", declaration => { declaration.documents.find(doc => doc.role === "productionSession").version = "0.7.0"; },
      null, "candidate-package", "SDK.INVALID_MANIFEST"],
    ["mixed-production-body", null, production => { production.profileVersion = "0.8.0-draft.1"; },
      "candidate-package", "SDK.INVALID_MANIFEST"],
    ["mixed-production-score-pin", null, production => { production.score.formatVersion = "5.4.0"; },
      "candidate-package", "SDK.INVALID_MANIFEST"],
  ]) {
    const declaration = structuredClone(candidateManifestValue);
    changeDeclaration?.(declaration);
    let updatedProduction;
    if (changeProduction) {
      const production = structuredClone(originalProduction);
      changeProduction(production);
      updatedProduction = ByteSequence.capture(Buffer.from(JSON.stringify(production)), candidateLimits.maxExpandedBytes);
      declaration.documents.find(doc => doc.path === productionDeclaration.path).sha256 = (await updatedProduction.identify()).sha256;
    }
    const reserved = new Set(["mimetype", "manifest.json", candidateMembers.scorePath]);
    const trailing = candidateMembers.memberPaths.filter(path => !reserved.has(path)).map(path =>
      [path, path === productionDeclaration.path && updatedProduction ? updatedProduction : candidateMembers.readMember(path)]);
    const archive = writeStoredOstfp(candidateMembers.scorePath, candidateMembers.readMember("mimetype"),
      ByteSequence.capture(Buffer.from(JSON.stringify(declaration)), candidateLimits.maxExpandedBytes),
      candidateMembers.score.original, trailing, candidateLimits);
    autoCases.push({ path: await store(`auto-${name}.ostfp`, archive.copyBytes()), expectedStage, expectedCode });
  }
  const candidateCorePath = await store("candidate.ostf", candidate.inspection.score.original.copyBytes());
  const draftCorePath = await store("draft.ostf", candidateDraft.inspection.score.original.copyBytes());
  const candidateCoreOutput = join(directory, "candidate-cli.ostf");
  auditFiles.push(candidateCoreOutput);
  const sourceDspProject = await inspectOstfp(candidateSource, candidateLimits);
  const autoBaselineCorePath = await store("auto-baseline-score.ostf", sourceDspProject.score.original.copyBytes());
  const escapedCandidate = await store("escaped-candidate.ostf",
    Buffer.from(candidate.inspection.score.original.copyBytes()).toString("utf8").replace('"6.0.0"', '"\\u0036.0.0"'));
  const candidateDraftPath = await store("candidate-draft.ostfp", candidateDraft.output.copyBytes());
  const candidateCliOutput = join(directory, "candidate-cli.ostfp");
  auditFiles.push(candidateCliOutput);
  const candidateTitle = "Candidate acceptance title";
  const candidateEdit = await replaceCandidateScoreTitle(candidate.output.copyBytes(), candidateLimits, candidateTitle);
  const expectedProjection = await projectCandidateOstfpToBaseline(candidateEdit.output.copyBytes(), candidateLimits);
  const projectedCandidatePath = join(directory, "candidate-projected.ostfp");
  auditFiles.push(projectedCandidatePath);
  const evidenceDraft = await attachDraftPackageEvidence(candidateDraft.output.copyBytes(), candidateLimits, "generation",
    "fixture-evidence", "generation.json", candidateLimits.maxExpandedBytes);
  const evidenceCandidate = await migrateDraftOstfpToCandidate(evidenceDraft.copyBytes(), candidateLimits);
  const evidencePath = await store("candidate-evidence.ostfp", evidenceCandidate.output.copyBytes());
  const evidenceMember = evidenceCandidate.inspection.readMember("generation.json");
  const preparedScore = bytes(JSON.stringify({ ...JSON.parse(decimalScore), version: "6.0.0-draft.1",
    document: { id: "session-score", revisionId: "r1" } }));
  const sessionBase = writeStoredOstfp("score.ostf", bytes("application/vnd.ostf-project+zip"), bytes(JSON.stringify({
    packageFormat: "OSTFP", packageVersion: "2.0.0-draft.1", projectId: "session", title: "Session",
    score: { path: "score.ostf", format: "OSTF", version: "6.0.0-draft.1", sha256: (await preparedScore.identify()).sha256 },
    documents: [], assets: [], bindings: [],
  })), preparedScore, [], candidateLimits);
  const sessionOptions = { participants: [{ participantId: "host", kind: "human", assignedTrackIds: [] }], maxDocumentBytes: 4096 };
  const snapshot = await authorDraftSessionSnapshot(sessionBase.copyBytes(), candidateLimits, {
    sessionId: "session", authorityParticipantId: "host", performancePlanId: "plan", visitId: "visit",
    participants: sessionOptions.participants,
  }, sessionOptions.maxDocumentBytes);
  const sessionDraft = await attachDraftSessionSnapshot(sessionBase.copyBytes(), candidateLimits,
    Buffer.from(JSON.stringify(snapshot)), sessionOptions.maxDocumentBytes, "prepared", "session.json");
  const sessionCandidate = await migrateDraftOstfpToCandidate(sessionDraft.copyBytes(), candidateLimits);
  const sessionCandidatePath = await store("candidate-session.ostfp", sessionCandidate.output.copyBytes());
  const sessionView = sessionCandidate.inspection;
  const invalidSessionManifest = JSON.parse(Buffer.from(sessionView.readMember("manifest.json").copyBytes()));
  const sessionRecord = JSON.parse(Buffer.from(sessionView.readMember("session.json").copyBytes()));
  sessionRecord.score.byteLength += 1;
  const invalidSessionBytes = bytes(JSON.stringify(sessionRecord));
  invalidSessionManifest.documents.find(document => document.role === "distributedSession").sha256 =
    (await invalidSessionBytes.identify()).sha256;
  const sessionReserved = new Set(["mimetype", "manifest.json", sessionView.scorePath]);
  const invalidSessionMembers = sessionView.memberPaths.filter(path => !sessionReserved.has(path))
    .map(path => [path, path === "session.json" ? invalidSessionBytes : sessionView.readMember(path)]);
  const invalidSession = writeStoredOstfp(sessionView.scorePath, sessionView.readMember("mimetype"),
    bytes(JSON.stringify(invalidSessionManifest)), sessionView.score.original, invalidSessionMembers, candidateLimits);
  const invalidSessionPath = await store("candidate-invalid-session.ostfp", invalidSession.copyBytes());
  const sessionOptionsPath = await store("session-options.json", JSON.stringify(sessionOptions));
  const expectedSessionProjection = await projectCandidateOstfpToBaseline(sessionCandidate.output.copyBytes(), candidateLimits,
    { preparedSession: sessionOptions });
  const extractedEvidencePath = join(directory, "retained-evidence.json");
  auditFiles.push(extractedEvidencePath);
  const candidateReport = { reportVersion: 1, stage: "candidate-package", diagnostics: [], error: null,
    candidatePackage: { packageVersion: "2.0.0", archive: candidate.outputIdentity,
      score: { path: candidate.inspection.scorePath, version: "6.0.0", ...await candidate.inspection.score.original.identify() } } };
  const velocity = JSON.parse(await readFile(new URL("../sdk/fixtures/tool-velocity-core-cases.json", import.meta.url), "utf8"));
  assert.ok(agreement.operations.includes("edit-note-velocity"));
  const originalScore = bytes(velocity.source);
  if (probe) {
    const authored = parse(originalScore);
    const chord = { id: "host-chord", start: 240, duration: 480, label: "G", root: { step: "G", alter: 0 }, intervals: [0, 4, 7] };
    authored.harmony.chords.push(chord);
    const score = bytes(JSON.stringify(authored));
    const manifest = bytes(JSON.stringify({
      packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "scale-smoke", title: "Scale smoke",
      score: { path: scorePath, format: "OSTF", version: "5.4.0", sha256: (await score.identify()).sha256 },
      documents: [], assets: [], bindings: [],
    }));
    const archive = writeStoredOstfp(scorePath, bytes("application/vnd.ostf-project+zip"), manifest, score, [], limits);
    const archiveHost = new DraftOstfpScaleHost(archive.copyBytes(), limits);
    const context = await archiveHost.select(480, 960);
    const contextPath = await store("scale-context.json", encodeDraftScaleContext(context));
    const scaleOperation = { operation: "edit-scale", target: "harmony-range", requiredHostFeatures: ["edit-transaction"] };
    assert.deepEqual(negotiateDraftTool({ revisions: [1], operations: [scaleOperation] }, capability, scaleOperation.target,
      new Set(scaleOperation.requiredHostFeatures)), { revision: 1, operations: [scaleOperation.operation] });
    const result = spawnSync(resolve(probe), [resolve(module), "--class-id", toolClassId, "--scale-context", contextPath],
      { encoding: "utf8", timeout: 30000 });
    assert.equal(result.status, 0, result.error?.message ?? result.stderr);
    const proposal = /^OSTF Tools scale proposal: (.+)$/mu.exec(result.stdout)?.[1];
    assert.ok(proposal);
    const staged = stageDraftScaleAdditions(Buffer.from(proposal), 480, 960, 1, 1, authored.harmony.scales);
    const saved = await writeDraftCoreScaleAdditions(score.copyBytes(), await score.identify(), limits.maxExpandedBytes,
      480, 960, Buffer.from(JSON.stringify(staged)));
    const reopened = readDraftScaleContext(saved.output.copyBytes(), limits.maxExpandedBytes, 480, 960);
    assert.deepEqual(reopened.chords, [chord]);
    assert.deepEqual(reopened.scales, [{ id: "scale.g", start: 480, duration: 480, tonic: chord.root, intervals: [0, 2, 4, 7, 9] }]);
    const payload = Buffer.from(proposal);
    const foreignHost = new DraftOstfpScaleHost(archive.copyBytes(), limits);
    await assert.rejects(foreignHost.stage(context, payload), /another host/u);
    const transaction = await archiveHost.stage(context, payload);
    const concurrent = await archiveHost.stage(context, payload);
    assert.deepEqual(archiveHost.snapshot().archive.copyBytes(), archive.copyBytes());
    const committed = archiveHost.commit(transaction);
    const savedPath = await store("native-scale.ostfp", committed.archive.copyBytes());
    const reopenedProject = await inspectOstfp(await readFile(savedPath), limits);
    assert.deepEqual(reopenedProject.score.original.copyBytes(), saved.output.copyBytes());
    assert.throws(() => archiveHost.commit(concurrent), /base revision has changed/u);
    assert.throws(() => archiveHost.commit(transaction), /already consumed/u);
    const undone = archiveHost.undo();
    assert.equal(undone.revision, committed.revision + 1);
    assert.deepEqual(undone.archive.copyBytes(), archive.copyBytes());
    await assert.rejects(archiveHost.stage(context, payload), /base revision has changed/u);
    const draftScaleProject = await migrateOstfpToNativeDraft(archive.copyBytes(), limits);
    const candidateScaleProject = await migrateDraftOstfpToCandidate(draftScaleProject.output.copyBytes(), limits);
    const candidateScaleSource = candidateScaleProject.output.copyBytes();
    const candidateScaleHost = new DraftOstfpScaleHost(candidateScaleSource, limits, { candidate: true });
    const candidateSelection = await candidateScaleHost.select(480, 960);
    const candidateRequest = encodeDraftScaleContext(candidateSelection);
    assert.deepEqual(candidateRequest, encodeDraftScaleContext(context));
    const candidateEdit = await candidateScaleHost.stage(candidateSelection, payload);
    const competingCandidateEdit = await candidateScaleHost.stage(candidateSelection, payload);
    const candidateSaved = candidateScaleHost.commit(candidateEdit).archive.copyBytes();
    const candidateReopened = await inspectNativeOstfpCandidate(candidateSaved, limits);
    const candidateHarmony = readDraftScaleContext(candidateReopened.score.original.copyBytes(), limits.maxExpandedBytes, 480, 960);
    assert.deepEqual(candidateHarmony.chords, reopened.chords);
    assert.deepEqual(candidateHarmony.scales, reopened.scales);
    assert.throws(() => candidateScaleHost.commit(competingCandidateEdit), /base revision has changed/u);
    assert.deepEqual(candidateScaleHost.undo().archive.copyBytes(), candidateScaleSource);
    if (python) {
      const originalPath = await store("scale-original.ostfp", archive.copyBytes());
      const proposalPath = await store("native-scale-proposal.json", payload);
      const candidateSourcePath = await store("native-scale-candidate-original.ostfp", candidateScaleSource);
      const candidateSavedPath = await store("native-scale-candidate-edited.ostfp", candidateSaved);
      const pythonResult = spawnSync(resolve(python), ["-I", "-c", `
import sys
from pathlib import Path
site, *round_trips = sys.argv[1:]
if site:
    sys.path.insert(0, site)
from ostf_sdk import DraftOstfpScaleHost, OstfpLimits, SdkError, inspect_ostfp, inspect_native_ostfp_candidate

def require_error(action, code):
    try:
        action()
    except SdkError as error:
        assert error.diagnostic.code == code
    else:
        raise AssertionError(f"Expected {code}")

limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)

def check_round_trip(candidate, archive_path, expected_path, proposal):
    inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
    original = Path(archive_path).read_bytes()
    host = DraftOstfpScaleHost(original, limits, candidate=candidate)
    selection = host.select(480, 960)
    assert selection.context.chords[0]["id"] == "host-chord"
    foreign = DraftOstfpScaleHost(original, limits, candidate=candidate)
    require_error(lambda: foreign.stage(selection, proposal), "SDK.INVALID_ARGUMENT")
    transaction = host.stage(selection, proposal)
    concurrent = host.stage(selection, proposal)
    discarded = host.stage(selection, proposal)
    assert host.discard(discarded) and not host.discard(discarded)
    assert host.snapshot().archive.copy_bytes() == original
    committed = host.commit(transaction)
    expected = inspect(Path(expected_path).read_bytes(), limits)
    actual = inspect(committed.archive.copy_bytes(), limits)
    assert actual.score.original.copy_bytes() == expected.score.original.copy_bytes()
    if "scale-production.json" in expected.member_paths:
        for member in ("scale-production.json", "scale-state.bin"):
            assert actual.read_member(member).copy_bytes() == expected.read_member(member).copy_bytes()
    require_error(lambda: host.commit(concurrent), "SDK.STALE_ARTIFACT")
    require_error(lambda: host.commit(transaction), "SDK.INVALID_ARGUMENT")
    undone = host.undo()
    assert undone.revision == committed.revision + 1
    assert undone.archive.copy_bytes() == original
    require_error(lambda: host.stage(selection, proposal), "SDK.STALE_ARTIFACT")

for offset in range(0, len(round_trips), 5):
    proposal_path, baseline, baseline_saved, candidate, candidate_saved = round_trips[offset:offset + 5]
    proposal = Path(proposal_path).read_bytes()
    check_round_trip(False, baseline, baseline_saved, proposal)
    check_round_trip(True, candidate, candidate_saved, proposal)
`, pythonSite ? resolve(pythonSite) : "", proposalPath, originalPath, savedPath, candidateSourcePath, candidateSavedPath,
      ], { encoding: "utf8", timeout: 30000 });
      assert.equal(pythonResult.status, 0, pythonResult.error?.message ?? pythonResult.stderr);
    }
    console.log("Native VST3 Scale proposal committed, reopened and undone in baseline and candidate OSTFP");
  }
  const proposal = nativeProposal ?? JSON.stringify(velocity.changes);
  const changes = parseDraftVelocityChanges(Buffer.from(proposal));
  const edit = writeDraftCoreNoteVelocities(originalScore.copyBytes(), limits.maxExpandedBytes,
    velocity.target, velocity.selection, changes);
  const editedScorePath = await store("edited-velocity.ostf", edit.output.copyBytes());
  const reopenedScore = inspectCore(await readFile(editedScorePath), limits.maxExpandedBytes);
  assert.equal(Buffer.from(reopenedScore.original.copyBytes()).toString(), velocity.expected);

  const scoreHash = (await originalScore.identify()).sha256;
  const stateBytes = bytes(Uint8Array.of(0, 255, 42));
  const stateHash = (await stateBytes.identify()).sha256;
  const productionPath = "production.json";
  const productionForEdit = bytes(JSON.stringify({
    profile: "OSTF-Production-Session", profileVersion: "0.7.0",
    score: { formatVersion: "5.4.0", sha256: scoreHash },
    channels: [
      { id: "track", kind: "track", trackId: velocity.target.trackId, outputChannelId: "master", deviceIds: ["tool", "instrument"] },
      { id: "master", kind: "master", deviceIds: [] },
    ].map(channel => ({ audioChannels: 2, gainDb: 0, pan: 0, mute: false, solo: false, soloSafe: false, ...channel })),
    devices: [
      { id: "instrument", role: "instrument", enabled: true, bypass: false,
        plugin: { format: "vst3", pluginId: instrumentClassId, name: "Fixture instrument" } },
      { id: "tool", role: "utility", enabled: true, bypass: false, onUnavailable: "preserveAndBypass", stateAssetId: "state",
        plugin: { format: "vst3", pluginId: toolClassId, name: "Fixture utility" } },
    ],
    assets: [{ id: "state", purpose: "pluginState", uri: "state.bin", sha256: stateHash, byteLength: stateBytes.byteLength }],
  }));
  const velocityManifest = bytes(JSON.stringify({
    packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "velocity-smoke", title: "Velocity smoke",
    score: { path: scorePath, format: "OSTF", version: "5.4.0", sha256: scoreHash },
    documents: [{ id: "production", path: productionPath, role: "productionSession", family: "OSTF-Production-Session",
      version: "0.7.0", sha256: (await productionForEdit.identify()).sha256 }],
    assets: [{ id: "local-state", path: "state.bin", purpose: "pluginState", mediaType: "application/octet-stream",
      sha256: stateHash, sizeBytes: stateBytes.byteLength }],
    bindings: [{ documentPath: productionPath, resourceKind: "productionAsset", resourceId: "state", assetId: "local-state" }],
  }));
  const velocityArchive = writeStoredOstfp(scorePath, bytes("application/vnd.ostf-project+zip"), velocityManifest, originalScore,
    [[productionPath, productionForEdit], ["state.bin", stateBytes]], limits);
  const checkSavedChain = project => {
    const chain = project.inspectProductionDeviceChain("track");
    assert.deepEqual(chain.map(slot => slot.deviceId), ["tool", "instrument"]);
    assert.deepEqual(chain.map(slot => slot.plugin.pluginId), [toolClassId, instrumentClassId]);
    assert.equal(chain[0].onUnavailable, "preserveAndBypass");
    assert.deepEqual(chain[0].stateBytes.copyBytes(), stateBytes.copyBytes());
  };
  checkSavedChain(await inspectOstfp(velocityArchive.copyBytes(), limits));
  const editScope = await inspectOstfpVelocityEditScope(velocityArchive.copyBytes(), limits);
  const editedArchive = await writeOstfpNoteVelocities(velocityArchive.copyBytes(), editScope.archiveIdentity, limits,
    velocity.target, velocity.selection, changes);
  const editedArchivePath = await store("edited-velocity.ostfp", editedArchive.copyBytes());
  const reopenedArchive = await inspectOstfp(await readFile(editedArchivePath), limits);
  assert.equal(Buffer.from(reopenedArchive.score.original.copyBytes()).toString(), velocity.expected);
  checkSavedChain(reopenedArchive);
  if (probe) {
    const [tool, instrument] = reopenedArchive.inspectProductionDeviceChain("track");
    const reload = (id, ...options) => spawnSync(resolve(probe), [resolve(module), "--fixture", "--class-id", id, ...options],
      { encoding: "utf8", timeout: 30000 });
    const selectedTool = reload(tool.plugin.pluginId.toLowerCase());
    assert.equal(selectedTool.status, 0, selectedTool.error?.message ?? selectedTool.stderr);
    assert.ok(selectedTool.stdout.includes(`OSTF Tools class ID: ${toolClassId}`));
    assert.ok(selectedTool.stdout.includes(`OSTF Tools proposal: ${nativeProposal}`));
    assert.ok(selectedTool.stdout.includes("ordinary audio components: 0"));
    const statePath = await store("reopened-component-state.bin", tool.stateBytes.copyBytes());
    const restored = reload(tool.plugin.pluginId, "--state", statePath);
    assert.equal(restored.status, 0, restored.error?.message ?? restored.stderr);
    assert.ok(restored.stdout.includes("VST3 component state applied"));
    const restoredLine = restored.stdout.split(/\r?\n/u).find(line => line.startsWith("OSTF Tools proposal: "));
    const restoredChanges = JSON.parse(restoredLine.slice("OSTF Tools proposal: ".length));
    assert.equal(restoredChanges.find(change => change.noteId === "n1").after, 66);
    const badState = await store("invalid-component-state.bin", Uint8Array.of(0, 255, 43));
    const rejected = reload(tool.plugin.pluginId, "--state", badState);
    assert.equal(rejected.status, 4, rejected.error?.message ?? rejected.stderr);
    assert.ok(rejected.stderr.includes("VST3 component rejected saved state"));
    const selectedInstrument = reload(instrument.plugin.pluginId);
    assert.equal(selectedInstrument.status, 3, selectedInstrument.error?.message ?? selectedInstrument.stderr);
    assert.ok(selectedInstrument.stdout.includes(`Ordinary VST3 class ID: ${instrumentClassId}`));
    const unknown = reload("00000000000000000000000000000000");
    assert.equal(unknown.status, 3, unknown.error?.message ?? unknown.stderr);
    assert.ok(unknown.stdout.includes("OSTF Tools components: 0; ordinary audio components: 0"));
  }
  console.log("Installed TypeScript host saved and reopened scoped velocity edits in OSTF and OSTFP");
  if (python) {
    const velocityPath = await store("velocity-proposal.json", JSON.stringify(velocity));
    const proposalPath = await store("velocity-changes.json", proposal);
    const inputArchivePath = await store("velocity-input.ostfp", velocityArchive.copyBytes());
    const pythonScorePath = join(directory, "python-edited-velocity.ostf");
    const pythonArchivePath = join(directory, "python-edited-velocity.ostfp");
    let splitProposal = Buffer.from(JSON.stringify([{ noteId: "n2", strokes: [
      { startTick: 800, endTick: 900, velocity: 70 }, { startTick: 920, endTick: 1040, velocity: 80 },
    ] }]));
    let splitNoteIds = ["n2"];
    let splitNewIds = ["n2.split"];
    const nativeSplit = probe && capability.operations.some(entry => entry.operation === "split-notes");
    if (nativeSplit) {
      const splitModule = resolve(module);
      const splitCapability = capability;
      const splitClass = toolClassId;
      const splitOperation = { operation: "split-notes", target: "note-selection", requiredHostFeatures: ["edit-transaction"] };
      assert.deepEqual(negotiateDraftTool({ revisions: [1], operations: [splitOperation] }, splitCapability,
        splitOperation.target, new Set(splitOperation.requiredHostFeatures)), { revision: 1, operations: ["split-notes"] });
      const vector = JSON.parse(await readFile(new URL("../sdk/fixtures/tool-note-split-cases.json", import.meta.url)));
      const selection = await store("native-note-split-selection.json", JSON.stringify(vector.selection));
      const result = spawnSync(resolve(probe), [splitModule, "--class-id", splitClass, "--note-split-selection", selection],
        { encoding: "utf8", timeout: 30000 });
      assert.equal(result.status, 0, result.error?.message ?? result.stderr);
      const payload = /^OSTF Tools note split proposal: (.+)$/mu.exec(result.stdout)?.[1];
      assert.ok(payload, "Native note-split fixture must return a proposal");
      splitProposal = Buffer.from(payload);
      const parsed = parseDraftNoteSplits(splitProposal, vector.selection);
      assert.deepEqual(parsed, vector.proposal);
      splitNoteIds = vector.selection.map(note => note.noteId);
      splitNewIds = parsed.flatMap(group => group.strokes.slice(1).map((_, index) => `${group.noteId}.split.${index + 1}`));
    }
    const splitPath = await store("split-proposal.json", splitProposal);
    const tsSplit = await writeOstfpNoteSplits(velocityArchive.copyBytes(), editScope.archiveIdentity, limits,
      velocity.target.trackId, velocity.target.clipId, splitNoteIds, splitProposal, splitNewIds);
    const tsSplitPath = await store("typescript-split.ostfp", tsSplit.copyBytes());
    const pySplitPath = join(directory, "python-split.ostfp");
    const splitDraft = await migrateOstfpToNativeDraft(velocityArchive.copyBytes(), limits);
    const splitCandidate = await migrateDraftOstfpToCandidate(splitDraft.output.copyBytes(), limits);
    const candidateSplit = await writeOstfpNoteSplits(splitCandidate.output.copyBytes(), splitCandidate.outputIdentity, limits,
      velocity.target.trackId, velocity.target.clipId, splitNoteIds, splitProposal, splitNewIds, { candidate: true });
    const candidateInputPath = await store("candidate-split-source.ostfp", splitCandidate.output.copyBytes());
    const candidateTsPath = await store("typescript-candidate-split.ostfp", candidateSplit.copyBytes());
    const candidatePyPath = join(directory, "python-candidate-split.ostfp");
    auditFiles.push(pythonScorePath, pythonArchivePath, pySplitPath, candidatePyPath);
    const result = spawnSync(resolve(python), ["-I", "-c", `
import json, sys
from pathlib import Path
site, fixture_path, proposal_path, archive_path, ts_score, ts_archive, py_score, py_archive, split_path, ts_split, py_split, candidate_input, candidate_ts, candidate_py, split_ids = sys.argv[1:]
if site:
    sys.path.insert(0, site)
from ostf_sdk import (OstfpLimits, inspect_core, inspect_native_ostfp_candidate, inspect_ostfp, inspect_ostfp_velocity_edit_scope,
                      parse_draft_velocity_changes, write_draft_core_note_velocities, write_ostfp_note_splits, write_ostfp_note_velocities)
fixture = json.loads(Path(fixture_path).read_text(encoding="utf-8"))
args = {"track_id": fixture["target"]["trackId"], "clip_id": fixture["target"]["clipId"],
        "selected_note_ids": fixture["selection"],
        "changes": parse_draft_velocity_changes(Path(proposal_path).read_bytes())}
limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=16)
expected = fixture["expected"].encode()
score = write_draft_core_note_velocities(fixture["source"].encode(), limits.max_expanded_bytes, **args)
Path(py_score).write_bytes(score.output.copy_bytes())
archive = Path(archive_path).read_bytes()
scope = inspect_ostfp_velocity_edit_scope(archive, limits)
edited = write_ostfp_note_velocities(archive, scope.archive_identity, limits, **args)
Path(py_archive).write_bytes(edited.copy_bytes())
for path in (ts_score, py_score):
    assert inspect_core(Path(path).read_bytes(), limits.max_expanded_bytes).original.copy_bytes() == expected
for path in (ts_archive, py_archive):
    project = inspect_ostfp(Path(path).read_bytes(), limits)
    assert project.score.original.copy_bytes() == expected
    chain = project.inspect_production_device_chain("track")
    assert [slot.device_id for slot in chain] == ["tool", "instrument"]
    assert chain[0].on_unavailable == "preserveAndBypass"
    assert chain[0].state_bytes.copy_bytes() == bytes([0, 255, 42])
selected_ids, new_ids = json.loads(split_ids)
split = write_ostfp_note_splits(archive, scope.archive_identity, limits, args["track_id"], args["clip_id"],
                              selected_ids, Path(split_path).read_bytes(), new_ids)
Path(py_split).write_bytes(split.copy_bytes())
assert (inspect_ostfp(Path(ts_split).read_bytes(), limits).score.original.copy_bytes()
        == inspect_ostfp(split.copy_bytes(), limits).score.original.copy_bytes())
candidate = inspect_native_ostfp_candidate(Path(candidate_input).read_bytes(), limits)
split = write_ostfp_note_splits(candidate.original.copy_bytes(), candidate.original.identify(), limits,
                              args["track_id"], args["clip_id"], selected_ids, Path(split_path).read_bytes(), new_ids, candidate=True)
Path(candidate_py).write_bytes(split.copy_bytes())
reopened = inspect_native_ostfp_candidate(Path(candidate_ts).read_bytes(), limits)
assert reopened.score.original.copy_bytes() == inspect_native_ostfp_candidate(split.copy_bytes(), limits).score.original.copy_bytes()
assert reopened.inspect_production_device_chain("track")[0].state_bytes.copy_bytes() == bytes([0, 255, 42])
`, pythonSite ? resolve(pythonSite) : "", velocityPath, proposalPath, inputArchivePath, editedScorePath, editedArchivePath,
      pythonScorePath, pythonArchivePath, splitPath, tsSplitPath, pySplitPath, candidateInputPath, candidateTsPath, candidatePyPath,
      JSON.stringify([splitNoteIds, splitNewIds])],
    { encoding: "utf8", timeout: 30000 });
    assert.equal(result.status, 0, result.error?.message ?? result.stderr);
    assert.equal(Buffer.from(inspectCore(await readFile(pythonScorePath), limits.maxExpandedBytes).original.copyBytes()).toString(),
      velocity.expected);
    const fromPython = await inspectOstfp(await readFile(pythonArchivePath), limits);
    checkSavedChain(fromPython);
    assert.equal(Buffer.from(fromPython.score.original.copyBytes()).toString(), velocity.expected);
    const pythonSplit = await inspectOstfp(await readFile(pySplitPath), limits);
    const typescriptSplit = await inspectOstfp(tsSplit.copyBytes(), limits);
    assert.deepEqual(pythonSplit.score.original.copyBytes(), typescriptSplit.score.original.copyBytes());
    const candidateFromPython = await inspectNativeOstfpCandidate(await readFile(candidatePyPath), limits);
    const candidateFromTypeScript = await inspectNativeOstfpCandidate(candidateSplit.copyBytes(), limits);
    assert.deepEqual(candidateFromPython.score.original.copyBytes(), candidateFromTypeScript.score.original.copyBytes());
    checkSavedChain(candidateFromPython);
    if (nativeSplit) {
      const notes = parse(candidateFromPython.score.original).tracks
        .find(track => track.id === velocity.target.trackId).clips
        .find(clip => clip.id === velocity.target.clipId).notes;
      const originalNotes = parse(originalScore).tracks
        .find(track => track.id === velocity.target.trackId).clips
        .find(clip => clip.id === velocity.target.clipId).notes;
      const originalSelection = originalNotes.filter(note => splitNoteIds.includes(note.id))
        .map(note => ({ noteId: note.id, startTick: note.start, endTick: note.start + note.duration }));
      const reservedIds = originalNotes.map(note => note.id);
      const plan = stageDraftNoteSplits(splitProposal, originalSelection, 0, 0, reservedIds, splitNewIds);
      const replacements = new Map(plan.map(group => [group.sourceNoteId, group.notes]));
      const noteFields = ({ id, start, duration, velocity }) => [id, start, duration, velocity];
      assert.deepEqual(notes.map(noteFields), originalNotes.flatMap(note => replacements.has(note.id)
        ? replacements.get(note.id).map(stroke => [stroke.noteId, stroke.startTick, stroke.endTick - stroke.startTick, stroke.velocity])
        : [noteFields(note)]));
      for (const note of originalNotes.filter(note => !replacements.has(note.id))) {
        assert.deepEqual(notes.find(saved => saved.id === note.id), note);
      }
      console.log("Installed SDKs saved and reopened the native note-split fixture proposal in baseline and candidate OSTFP");
      const { SqliteEfficientCheckpointStorage } = await import(pathToFileURL(join(packageDirectory, "storage", "sqlite.mjs")));
      const checkpointPath = join(directory, "native-note-split.sqlite");
      auditFiles.push(checkpointPath);
      const storage = new SqliteEfficientCheckpointStorage(checkpointPath, limits.maxArchiveBytes);
      const original = splitCandidate.output;
      try {
        const namespace = "active-project";
        const saved = await saveEfficientCheckpoint(storage, namespace, undefined, original, limits.maxArchiveBytes);
        assert.equal(saved.state, "saved");
        const other = await saveEfficientCheckpoint(storage, "other-project", undefined, original, limits.maxArchiveBytes);
        assert.equal(other.state, "saved");
        const commit = await saveEfficientCheckpoint(storage, namespace, saved.revision, candidateSplit, limits.maxArchiveBytes);
        assert.equal(commit.state, "saved");
        assert.deepEqual(await saveEfficientCheckpoint(storage, namespace, saved.revision, candidateSplit, limits.maxArchiveBytes),
          { state: "conflict" });
        assert.throws(() => stageDraftNoteSplits(splitProposal, originalSelection, 0, 1, reservedIds, splitNewIds),
          error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
        const committed = await storage.read(namespace);
        assert.deepEqual(committed.bytes.copyBytes(), candidateSplit.copyBytes());
        assert.deepEqual((await storage.read("other-project")).bytes.copyBytes(), original.copyBytes());
        const undo = await saveEfficientCheckpoint(storage, namespace, commit.revision, original, limits.maxArchiveBytes);
        assert.equal(undo.state, "saved");
        assert.deepEqual((await storage.read("other-project")).bytes.copyBytes(), original.copyBytes());
      } finally {
        storage.close();
      }
      const reopenedStore = new SqliteEfficientCheckpointStorage(checkpointPath, limits.maxArchiveBytes);
      try {
        assert.deepEqual((await reopenedStore.read("active-project")).bytes.copyBytes(), original.copyBytes());
      } finally {
        reopenedStore.close();
      }
      console.log("Native note-split fixture host rejected a stale commit and restored the exact candidate OSTFP after reopening its checkpoint");
    }
    console.log("Installed TypeScript and Python hosts reopened each other's OSTF and OSTFP velocity edits");
    console.log("Installed SDKs reopened each other's baseline and candidate OSTFP Note splits with identical Score bytes");
  }
  const auditPath = await store("audit.json", JSON.stringify(pcmAudit.audit));
  const profilePath = await store("profile.json", pcmAudit.profileBytes);
  const pcmPackagePath = await store("pcm-audit.ostfp", pcmAudit.archive.copyBytes());
  const auditSelection = [profilePath, pcmAudit.claimId, "0", pcmPackagePath, pcmAudit.path];
  const externalPairs = [];
  for (const [id, data] of pcmAudit.externalResources) externalPairs.push(id, await store(`audit-${id}.bin`, data));
  let pythonAuditPath;
  if (python) {
    const exportScript = fileURLToPath(new URL("./export_test_pcm_audit.py", import.meta.url));
    const emitted = spawnSync(resolve(python), ["-I", exportScript, pythonSite ? resolve(pythonSite) : "",
      ...auditSelection, ...externalPairs], { encoding: "utf8", timeout: 30000 });
    assert.equal(emitted.status, 0, emitted.error?.message ?? emitted.stderr);
    assert.deepEqual(JSON.parse(emitted.stdout), pcmAudit.audit);
    pythonAuditPath = await store("python-audit.json", emitted.stdout);
  }
  const editExample = fileURLToPath(new URL("../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs", import.meta.url));
  const runHostEdit = digest => spawnSync(process.execPath, [
    editExample, boundPath, digest, "unbound-memo", "Host saved subtitle", candidateCliOutput,
    join(packageDirectory, "dist", "index.js"),
  ], { encoding: "utf8", timeout: 30000 });
  const boundIdentity = await boundArchive.identify();
  const staleEdit = runHostEdit((await unboundArchive.identify()).sha256);
  assert.equal(staleEdit.status, 1, staleEdit.error?.message ?? staleEdit.stderr);
  assert.equal(JSON.parse(staleEdit.stderr).code, "SDK.STALE_ARTIFACT");
  await assert.rejects(readFile(candidateCliOutput), { code: "ENOENT" });
  const hostEdit = runHostEdit(boundIdentity.sha256);
  assert.equal(hostEdit.status, 0, hostEdit.error?.message ?? hostEdit.stderr);
  const savedHostBytes = await readFile(candidateCliOutput);
  const hostEditedProject = await inspectNativeOstfpCandidate(savedHostBytes, candidateLimits);
  assert.deepEqual(JSON.parse(hostEdit.stdout), { sourceIdentity: boundIdentity,
    identity: await hostEditedProject.original.identify(), resourceId: "unbound-memo", assetIdentity: memoIdentity, rebound: [] });
  const occupiedHostEdit = runHostEdit(boundIdentity.sha256);
  assert.equal(occupiedHostEdit.status, 1, occupiedHostEdit.error?.message ?? occupiedHostEdit.stderr);
  assert.match(occupiedHostEdit.stderr, /EEXIST/u);
  assert.deepEqual(await readFile(candidateCliOutput), savedHostBytes);
  assert.deepEqual(new Uint8Array(await readFile(boundPath)), boundArchive.copyBytes());
  await unlink(candidateCliOutput);
  const targets = [["npm", process.execPath, name => [join(packageDirectory, metadata.bin[name])]]];
  if (python) {
    targets.push(["Python", resolve(python), name => [
      "-I", "-c",
      "import importlib.metadata as m, sys; site, name, *args = sys.argv[1:]; sys.path[:0] = [site] if site else []; entry = next(e for e in m.distribution('ostf-sdk-development').entry_points if e.group == 'console_scripts' and e.name == name); sys.exit(entry.load()(args))",
      pythonSite ? resolve(pythonSite) : "",
      name,
    ]]);
  }
  for (const [label, executable, launcher] of targets) {
    const run = (name, ...args) => spawnSync(executable, [...launcher(name), ...args], {
      cwd: directory, encoding: "utf8", timeout: 30000,
    });
    const validated = run("ostf-validate", source);
    const liteOutput = join(directory, label + "-song ~#%.ostfl");
    auditFiles.push(liteOutput);
    const collapseLite = (path, ...options) => run("ostf-convert", "collapse-package-lite", path, liteOutput, ...options);
    const refusedLite = collapseLite(richSource);
    assert.equal(refusedLite.status, 1, refusedLite.error?.message ?? refusedLite.stderr);
    const refusedReport = JSON.parse(refusedLite.stdout);
    assert.equal(refusedReport.basis, "implementation-report");
    assert.equal(refusedReport.status, "rejected");
    assert.equal(Object.hasOwn(refusedReport, "output"), false);
    assert.deepEqual(withLocalFileUri(refusedReport.source), { ...authoredLite.source, uri: pathToFileURL(richSource).href });
    for (const expected of authoredLite.losses) {
      const pointer = expected.code === "identity-change" ? "/projectId" : expected.pointer;
      assert.ok(refusedReport.losses.some(loss => loss.code === expected.code &&
        loss.documentPath === expected.documentPath && loss.pointer === pointer));
    }
    await assert.rejects(readFile(liteOutput), { code: "ENOENT" });
    const wrapperArgs = ["--wrapper-project-id", fixture.wrapper.projectId];
    const acceptedLite = collapseLite(liteInput, ...wrapperArgs);
    assert.equal(acceptedLite.status, 0, acceptedLite.error?.message ?? acceptedLite.stderr);
    const acceptedBytes = await readFile(liteOutput);
    assert.deepEqual(JSON.parse(acceptedBytes), fixture.canonicalLite);
    assert.deepEqual(withLocalFileUri(JSON.parse(acceptedLite.stdout).output), { uri: pathToFileURL(liteOutput).href,
      ...await bytes(acceptedBytes).identify(), mediaType: "application/json" });
    const occupiedLite = collapseLite(liteInput, ...wrapperArgs);
    assert.equal(occupiedLite.status, 1);
    assert.match(occupiedLite.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(await readFile(liteOutput), acceptedBytes);
    assert.equal(validated.status, 0, validated.error?.message ?? validated.stderr);
    assert.deepEqual(JSON.parse(validated.stdout), { reportVersion: 1, stage: "interchange", diagnostics: [], error: null });
    for (const { path, content } of cropCases) {
      const crop = run("ostf-validate", "--audio-take-groups", "--auto", path);
      assert.equal(crop.status, 1, crop.error?.message ?? crop.stderr);
      assert.deepEqual(JSON.parse(crop.stdout), { reportVersion: 1, stage: "audio-take-groups",
        scope: "ostfp-audio-take-group-selection", productionPresent: true, error: null, diagnostics: [{
          code: "crop-phase-differs", documentPath: "production.json", subjectId: "output", pointer: "/audioRegions/1",
          cropCheck: { groupId: "group", compId: "comp", outputRegionId: "output", candidateRegionId: "source",
            status: "differs", gainStatus: "exact", fadeStatus: "exact", idealFrameRange: {
              start: { numerator: "100", denominator: "3" }, end: { numerator: "200", denominator: "3" } } },
        }] });
      assert.deepEqual(await readFile(path), content);
    }
    console.log(`${label}: fractional Audio Comp frame ranges verified on fixed and candidate packages`);
    for (const { selection, corePath, packagePath, fixedPath } of takeScoreCases) {
      for (const [flag, path, memberPath] of [["--auto-core", corePath, null], ["--auto", packagePath, takeMember]]) {
        const before = await readFile(path);
        const result = run("ostf-validate", flag, path);
        assert.equal(result.status, selection === "absent" ? 1 : 0, result.error?.message ?? result.stderr);
        const report = JSON.parse(result.stdout);
        assert.equal(report.stage, memberPath === null ? "candidate-core" : "candidate-package");
        assert.equal(report.error, null);
        assert.deepEqual(report.diagnostics, selection === "absent" ? [
          { memberPath, keyword: "unresolved-active-comp", pointer: "/takeGroups/0/activeCompId" },
        ] : []);
        assert.deepEqual(await readFile(path), before);
      }
      const eligible = selection === "silent-comp";
      const fixedInput = await readFile(fixedPath);
      const plan = run("ostf-convert", "plan-migration", fixedPath);
      assert.equal(plan.status, eligible ? 0 : 1, plan.error?.message ?? plan.stderr);
      const report = JSON.parse(plan.stdout);
      assert.equal(report.eligible, eligible);
      assert.deepEqual(report.blockers, eligible ? [] : [
        { code: "unresolved-active-comp", path: takeMember, pointer: "/takeGroups/0/activeCompId" } ]);
      const output = join(directory, `${label}-migrated-${selection}.ostfp`);
      const runMigration = () => run("ostf-convert", "migrate-draft", fixedPath, output);
      const migrated = runMigration();
      assert.equal(migrated.status, eligible ? 0 : 1, migrated.error?.message ?? migrated.stderr);
      assert.deepEqual(JSON.parse(migrated.stdout).blockers, report.blockers);
      if (eligible) {
        auditFiles.push(output);
        const project = await inspectNativeOstfpDraft(await readFile(output), limits);
        const saved = JSON.parse(Buffer.from(project.score.original.copyBytes()));
        assert.equal(saved.takeGroups[0].activeCompId, selection);
      } else {
        await assert.rejects(readFile(output), { code: "ENOENT" });
        await store(`${label}-migrated-${selection}.ostfp`, "keep existing output");
        const occupied = runMigration();
        assert.equal(occupied.status, 1);
        assert.deepEqual(JSON.parse(occupied.stdout).blockers, report.blockers);
        assert.equal(await readFile(output, "utf8"), "keep existing output");
      }
      assert.deepEqual(await readFile(fixedPath), fixedInput);
    }
    console.log(`${label}: candidate MIDI Take Group selection verified for Core and packaged Score`);
    console.log(`${label}: fixed MIDI Comp migration preserved the selection or reported the unresolved reference before writing`);
    const validatedCandidate = run("ostf-validate", "--candidate", candidatePath);
    assert.equal(validatedCandidate.status, 0, validatedCandidate.error?.message ?? validatedCandidate.stderr);
    assert.deepEqual(JSON.parse(validatedCandidate.stdout), candidateReport);
    for (const [path, expected] of [[source, JSON.parse(validated.stdout)], [candidatePath, candidateReport]]) {
      const automatic = run("ostf-validate", "--auto", path);
      assert.equal(automatic.status, 0, automatic.error?.message ?? automatic.stderr);
      assert.deepEqual(JSON.parse(automatic.stdout), expected);
    }
    const performancePlan = {
      planId: "plan", defaultRealization: "fixed",
      visits: [{ visitId: "visit", sourceTick: 0, performanceTick: 0 }],
      visitSegments: [{ visitId: "visit", segments: [
        { sourceStartTick: 0, performanceStartTick: 0, durationTicks: 960 },
      ] }],
      visitParts: [[]],
    };
    for (const [mode, path] of [["--auto-core", finiteBaselinePath], ["--auto", unboundPath]]) {
      const plan = run("ostf-validate", "--performance-plan", "plan", mode, path);
      assert.equal(plan.status, 0, plan.error?.message ?? plan.stderr);
      assert.deepEqual(JSON.parse(plan.stdout),
        { reportVersion: 1, stage: "performance-plan", diagnostics: [], error: null, performancePlan });
      const absent = run("ostf-validate", "--performance-plan", "absent-plan", mode, path);
      assert.equal(absent.status, 1, absent.error?.message ?? absent.stderr);
      const rejected = JSON.parse(absent.stdout);
      assert.equal(rejected.stage, "performance-plan");
      assert.equal(rejected.error.code, "SDK.INVALID_STRUCTURE");
      assert.equal(rejected.performancePlan, undefined);
    }
    console.log(`${label}: finite Performance Plan validation verified for baseline Score and candidate OSTFP`);
    for (const [path, preparedSessionRoute] of [[sessionCandidatePath, {
      planId: "plan", visitId: "visit", anchorIndex: 0, route: performancePlan,
    }], [unboundPath, null], [source, null]]) {
      const result = run("ostf-validate", "--prepared-session-route", "--auto", path);
      assert.equal(result.status, 0, result.error?.message ?? result.stderr);
      assert.deepEqual(JSON.parse(result.stdout), {
        reportVersion: 1, stage: "prepared-session-route", diagnostics: [], error: null, preparedSessionRoute,
      });
    }
    const invalidPrepared = run("ostf-validate", "--prepared-session-route", "--auto", invalidSessionPath);
    assert.equal(invalidPrepared.status, 1, invalidPrepared.error?.message ?? invalidPrepared.stderr);
    assert.deepEqual(JSON.parse(invalidPrepared.stdout), {
      reportVersion: 1, stage: "prepared-session-route", diagnostics: [],
      error: { code: "SDK.STALE_ARTIFACT", message: "Candidate snapshot does not match the supplied Score and prepared state." },
    });
    assert.deepEqual(new Uint8Array(await readFile(invalidSessionPath)), invalidSession.copyBytes());
    console.log(label + ": prepared session route, absence and invalid snapshot verified");
    for (const [path, scope] of [[source, "ostfp-5.4-audio-model"], [unboundPath, "candidate-audio-model"]]) {
      const result = run("ostf-validate", "--audio-model", "--auto", path);
      assert.equal(result.status, 0, result.error?.message ?? result.stderr);
      assert.deepEqual(JSON.parse(result.stdout), {
        reportVersion: 1, stage: "audio-model", scope, diagnostics: [], deferredRenders: [], error: null,
      });
    }
    const draftAudioAudit = run("ostf-validate", "--audio-model", "--auto", candidateDraftPath);
    assert.equal(draftAudioAudit.status, 1, draftAudioAudit.error?.message ?? draftAudioAudit.stderr);
    const draftAudioReport = JSON.parse(draftAudioAudit.stdout);
    assert.equal(draftAudioReport.stage, "format-detection");
    assert.equal(draftAudioReport.error.code, "SDK.UNSUPPORTED_FORMAT");
    console.log(label + ": Audio Model audit format detection verified");
    for (const { path, expectedStage, expectedCode } of autoCases) {
      const automatic = run("ostf-validate", "--auto", path);
      assert.equal(automatic.status, 1, automatic.error?.message ?? automatic.stderr);
      const report = JSON.parse(automatic.stdout);
      assert.equal(report.stage, expectedStage);
      assert.equal(report.error.code, expectedCode);
      assert.equal(report.candidatePackage, undefined);
      if (expectedStage === "candidate-package") {
        const explicit = run("ostf-validate", "--candidate", path);
        assert.equal(explicit.status, 1);
        assert.deepEqual(JSON.parse(explicit.stdout), report);
      }
    }
    const candidateInventory = run("ostf-validate", "--candidate-inventory", candidatePath);
    assert.equal(candidateInventory.status, 0, candidateInventory.error?.message ?? candidateInventory.stderr);
    assert.deepEqual(JSON.parse(candidateInventory.stdout),
      { ...candidateReport, inventory: await inspectOstfpHostInventory(candidate.inspection) });
    const inventoryExample = fileURLToPath(new URL("../examples/sdk/candidate_host_inventory.mjs", import.meta.url));
    const hostInventory = input => spawnSync(process.execPath, [
      inventoryExample, input, executable, ...launcher("ostf-validate"),
    ], { encoding: "utf8", timeout: 30000 });
    const host = hostInventory(candidatePath);
    assert.equal(host.status, 0, host.error?.message ?? host.stderr);
    const inventory = JSON.parse(candidateInventory.stdout).inventory;
    assert.deepEqual(JSON.parse(host.stdout), { packageVersion: "2.0.0", scoreVersion: "6.0.0",
      archive: candidate.outputIdentity, localBindingCount: inventory.bindings.length,
      unboundResources: inventory.unboundResources, unresolvedExternalAssetIds: [],
      requiredOpaqueDocumentPaths: [], migrationSource: inventory.history.entries.find(row => row.id === "source") });
    const hostUnbound = hostInventory(unboundPath);
    assert.equal(hostUnbound.status, 0, hostUnbound.error?.message ?? hostUnbound.stderr);
    assert.deepEqual(JSON.parse(hostUnbound.stdout), { packageVersion: "2.0.0", scoreVersion: "6.0.0",
      archive: await unboundArchive.identify(), localBindingCount: 0,
      unboundResources: [{ documentPath: "score.ostf", resourceKind: "coreResource", resourceId: "unbound-memo" }],
      unresolvedExternalAssetIds: [], requiredOpaqueDocumentPaths: [], migrationSource: null });
    const unboundEdit = run("ostf-convert", "set-candidate-score-subtitle", unboundPath, "Metadata only", candidateCliOutput);
    assert.equal(unboundEdit.status, 0, unboundEdit.error?.message ?? unboundEdit.stderr);
    const editedUnboundHost = hostInventory(candidateCliOutput);
    assert.equal(editedUnboundHost.status, 0, editedUnboundHost.error?.message ?? editedUnboundHost.stderr);
    const editedUnboundReport = JSON.parse(unboundEdit.stdout);
    assert.deepEqual(editedUnboundReport.sourceIdentity, await unboundArchive.identify());
    assert.deepEqual(JSON.parse(editedUnboundHost.stdout),
      { ...JSON.parse(hostUnbound.stdout), archive: editedUnboundReport.identity });
    const unboundProjection = run("ostf-convert", "project-candidate", candidateCliOutput, projectedCandidatePath);
    assert.equal(unboundProjection.status, 1, unboundProjection.stderr);
    assert.match(unboundProjection.stderr, /SDK\.UNRESOLVED_RESOURCE/u);
    await assert.rejects(readFile(projectedCandidatePath), { code: "ENOENT" });
    assert.deepEqual(new Uint8Array(await readFile(unboundPath)), unboundArchive.copyBytes());
    await unlink(candidateCliOutput);
    const hostBound = hostInventory(boundPath);
    assert.equal(hostBound.status, 0, hostBound.error?.message ?? hostBound.stderr);
    assert.deepEqual(JSON.parse(hostBound.stdout), { ...JSON.parse(hostUnbound.stdout),
      archive: await boundArchive.identify(), localBindingCount: 1, unboundResources: [] });
    const boundEdit = run("ostf-convert", "set-candidate-score-subtitle", boundPath, "Metadata only", candidateCliOutput);
    assert.equal(boundEdit.status, 0, boundEdit.error?.message ?? boundEdit.stderr);
    const boundProjection = run("ostf-convert", "project-candidate", candidateCliOutput, projectedCandidatePath);
    assert.equal(boundProjection.status, 0, boundProjection.error?.message ?? boundProjection.stderr);
    const projectedMemo = await inspectOstfp(await readFile(projectedCandidatePath), candidateLimits);
    assert.equal(projectedMemo.score.version, "5.4.0");
    assert.equal(JSON.parse(Buffer.from(projectedMemo.score.original.copyBytes())).song.subtitle, "Metadata only");
    assert.deepEqual(projectedMemo.resolveResource("score.ostf", "coreResource", "unbound-memo").copyBytes(), memo.copyBytes());
    const projectedManifest = JSON.parse(Buffer.from(projectedMemo.readMember("manifest.json").copyBytes()));
    assert.deepEqual(projectedManifest.assets, [memoDescriptor]);
    assert.deepEqual(projectedManifest.bindings, [memoBinding]);
    await unlink(candidateCliOutput);
    await unlink(projectedCandidatePath);
    const hostWithExternal = hostInventory(externalWarn.path);
    assert.equal(hostWithExternal.status, 0, hostWithExternal.error?.message ?? hostWithExternal.stderr);
    assert.deepEqual(JSON.parse(hostWithExternal.stdout), { ...JSON.parse(host.stdout),
      archive: await externalWarn.output.identify(), unresolvedExternalAssetIds: ["external-preview"] });
    const hostMissingRequired = hostInventory(externalFail.path);
    assert.equal(hostMissingRequired.status, 1, hostMissingRequired.error?.message ?? hostMissingRequired.stderr);
    assert.equal(hostMissingRequired.stdout, "");
    assert.equal(JSON.parse(hostMissingRequired.stderr).code, "SDK.UNRESOLVED_RESOURCE");
    const externalSubtitle = run("ostf-convert", "set-candidate-score-subtitle", externalWarn.path, "External asset retained", candidateCliOutput);
    assert.equal(externalSubtitle.status, 0, externalSubtitle.stderr);
    const externalProjection = run("ostf-convert", "project-candidate", candidateCliOutput, projectedCandidatePath);
    assert.equal(externalProjection.status, 0, externalProjection.stderr);
    const originalExternal = await inspectNativeOstfpCandidate(externalWarn.output.copyBytes(), candidateLimits);
    const declarations = project => JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes())).externalAssets;
    const editedExternal = await inspectNativeOstfpCandidate(await readFile(candidateCliOutput), candidateLimits);
    assert.deepEqual(declarations(editedExternal), declarations(originalExternal));
    assert.deepEqual(editedExternal.unresolvedExternalAssetIds, ["external-preview"]);
    assert.equal(JSON.parse(Buffer.from(editedExternal.score.original.copyBytes())).song.subtitle, "External asset retained");
    const projectedExternal = await inspectOstfp(await readFile(projectedCandidatePath), candidateLimits);
    assert.equal(projectedExternal.score.version, "5.4.0");
    assert.deepEqual(declarations(projectedExternal), declarations(originalExternal));
    assert.deepEqual(projectedExternal.unresolvedExternalAssetIds, ["external-preview"]);
    assert.equal(JSON.parse(Buffer.from(projectedExternal.score.original.copyBytes())).song.subtitle, "External asset retained");
    assert.deepEqual(new Uint8Array(await readFile(externalWarn.path)), externalWarn.output.copyBytes());
    await unlink(candidateCliOutput);
    await unlink(projectedCandidatePath);
    for (const [operation, ...args] of [
      ["set-candidate-score-subtitle", "External asset required"],
      ["project-candidate"],
    ]) {
      const refused = run("ostf-convert", operation, externalFail.path, ...args, candidateCliOutput);
      assert.equal(refused.status, 1, refused.stderr);
      assert.match(refused.stderr, /SDK\.UNRESOLVED_RESOURCE/u);
      await assert.rejects(readFile(candidateCliOutput), { code: "ENOENT" });
    }
    const rejectedHost = hostInventory(source);
    assert.equal(rejectedHost.status, 1, rejectedHost.error?.message ?? rejectedHost.stderr);
    assert.equal(rejectedHost.stdout, "");
    assert.equal(JSON.parse(rejectedHost.stderr).code, "SDK.UNSUPPORTED_FORMAT");
    const baselineInventory = run("ostf-validate", "--candidate-inventory", source);
    assert.equal(baselineInventory.status, 1);
    const rejectedInventory = JSON.parse(baselineInventory.stdout);
    assert.equal(rejectedInventory.error.code, "SDK.UNSUPPORTED_FORMAT");
    assert.equal(rejectedInventory.inventory, undefined);
    const restoredSnapshotPath = join(directory, label + "-restored-candidate-snapshot.ostfp");
    auditFiles.push(restoredSnapshotPath);
    const snapshotContainerPath = join(directory, label + "-candidate-snapshot-container.ostfp");
    auditFiles.push(snapshotContainerPath);
    const appendedSnapshot = run("ostf-convert", "append-candidate-snapshot", candidatePath,
      "candidate-snapshot", "history/candidate-snapshot.ostfp", snapshotContainerPath);
    assert.equal(appendedSnapshot.status, 0, appendedSnapshot.error?.message ?? appendedSnapshot.stderr);
    assert.deepEqual(JSON.parse(appendedSnapshot.stdout).sourceIdentity, candidate.outputIdentity);
    const restoreArgs = ["restore-candidate-snapshot", snapshotContainerPath, "candidate-snapshot", restoredSnapshotPath];
    const restoredSnapshot = run("ostf-convert", ...restoreArgs);
    assert.equal(restoredSnapshot.status, 0, restoredSnapshot.error?.message ?? restoredSnapshot.stderr);
    assert.deepEqual(await readFile(restoredSnapshotPath), Buffer.from(candidate.output.copyBytes()));
    const duplicateSnapshot = run("ostf-convert", ...restoreArgs);
    assert.equal(duplicateSnapshot.status, 1);
    assert.match(duplicateSnapshot.stderr, /CLI\.OUTPUT_EXISTS/u);
    const reissuedSnapshotPath = join(directory, label + "-reissued-snapshot.ostfp");
    const retrievedEvidencePath = join(directory, label + "-restored-evidence-snapshot.ostfp");
    auditFiles.push(reissuedSnapshotPath, retrievedEvidencePath);
    const archivedEvidence = run("ostf-convert", "append-candidate-snapshot-with-evidence", evidencePath,
      "evidence-checkpoint", "history/evidence-checkpoint.ostfp", "fixture-evidence-v2", "-", reissuedSnapshotPath);
    assert.equal(archivedEvidence.status, 0, archivedEvidence.error?.message ?? archivedEvidence.stderr);
    assert.equal(JSON.parse(archivedEvidence.stdout).reissued[0].id, "fixture-evidence-v2");
    const retrievedEvidence = run("ostf-convert", "restore-candidate-snapshot", reissuedSnapshotPath,
      "evidence-checkpoint", retrievedEvidencePath);
    assert.equal(retrievedEvidence.status, 0, retrievedEvidence.error?.message ?? retrievedEvidence.stderr);
    assert.deepEqual(await readFile(retrievedEvidencePath), await readFile(evidencePath));
    const reissuedPath = join(directory, label + "-reissued-candidate.ostfp");
    auditFiles.push(reissuedPath);
    const reissueArgs = ["reissue-candidate-package-title", evidencePath, "Reissued Manifest title", "fixture-evidence-v2", "-", reissuedPath];
    const reissue = run("ostf-convert", ...reissueArgs);
    assert.equal(reissue.status, 0, reissue.error?.message ?? reissue.stderr);
    const reissueReport = JSON.parse(reissue.stdout);
    assert.deepEqual(reissueReport.reissued.map(({ role, oldId, id }) => ({ role, oldId, id })),
      [{ role: "generation", oldId: parse(evidenceMember).id, id: "fixture-evidence-v2" }]);
    const reissuedBytes = await readFile(reissuedPath);
    const reopenedReissue = await inspectNativeOstfpCandidate(reissuedBytes, candidateLimits);
    assert.deepEqual(reopenedReissue.score.original.copyBytes(), evidenceCandidate.inspection.score.original.copyBytes());
    const duplicateReissue = run("ostf-convert", ...reissueArgs);
    assert.equal(duplicateReissue.status, 1);
    assert.match(duplicateReissue.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(await readFile(reissuedPath), reissuedBytes);
    const validatedCandidateCore = run("ostf-validate", "--candidate-core", candidateCorePath);
    assert.equal(validatedCandidateCore.status, 0, validatedCandidateCore.error?.message ?? validatedCandidateCore.stderr);
    assert.deepEqual(JSON.parse(validatedCandidateCore.stdout), { reportVersion: 1, stage: "candidate-core", diagnostics: [], error: null,
      candidateCore: { version: "6.0.0", ...await candidate.inspection.score.original.identify() } });
    for (const { path, archive, finding } of reproCases) {
      const result = run("ostf-validate", "--candidate-inventory", path);
      assert.equal(result.status, 1, result.error?.message ?? result.stderr);
      const report = JSON.parse(result.stdout);
      assert.equal(report.stage, "candidate-package");
      if (finding) {
        assert.equal(report.error?.code, "SDK.INVALID_MANIFEST");
        assert.equal(report.errorMemberPath, reproPath);
        assert.deepEqual(report.diagnostics, [{ memberPath: reproPath, ...finding }]);
      } else {
        assert.deepEqual(report.diagnostics, []);
        assert.equal(report.error.code, "SDK.INVALID_STRUCTURE");
        assert.equal(report.errorMemberPath, reproPath);
        assert.equal(report.errorPointer, "/claims");
      }
      assert.equal(report.candidatePackage, undefined);
      assert.equal(report.inventory, undefined);
      assert.deepEqual(new Uint8Array(await readFile(path)), archive);
    }
    console.log(`${label}: 6.0 Reproducibility diagnostics locate the member and JSON Pointer`);
    for (const fixture of referenceCases) {
      for (const [path, stage, mode, autoMode] of [
        [fixture.core, "candidate-core", "--candidate-core", "--auto-core"],
        [fixture.package, "candidate-package", "--candidate", "--auto"],
      ]) {
        const explicit = run("ostf-validate", mode, path);
        const automatic = run("ostf-validate", autoMode, path);
        const status = fixture.expected === null ? 0 : 1;
        assert.equal(explicit.status, status, explicit.error?.message ?? explicit.stderr);
        assert.equal(automatic.status, status, automatic.error?.message ?? automatic.stderr);
        const report = JSON.parse(explicit.stdout);
        assert.equal(report.stage, stage);
        assert.equal(report.error?.code ?? null, fixture.expected);
        assert.deepEqual(JSON.parse(automatic.stdout), report);
      }
    }
    console.log(`${label}: candidate Special Tracks, Musical Model and Notation reference diagnostics verified for Core and OSTFP`);
    for (const fixture of vocalCases) {
      const coreArgs = fixture.candidate ? ["--candidate-core", fixture.core] : ["--core", fixture.core];
      const packageArgs = fixture.candidate ? ["--candidate", fixture.package] : [fixture.package];
      for (const [args, stage] of [
        [coreArgs, fixture.candidate ? "candidate-core" : "core-vocal-references"],
        [packageArgs, fixture.candidate ? "candidate-package" : "core-vocal-references"],
      ]) {
        const invalid = run("ostf-validate", ...args);
        assert.equal(invalid.status, 1, invalid.error?.message ?? invalid.stderr);
        const report = JSON.parse(invalid.stdout);
        assert.equal(report.stage, stage);
        assert.equal(report.error?.code, "SDK.UNRESOLVED_RESOURCE");
        if (stage === "candidate-package") {
          assert.equal(report.errorMemberPath, vocalScorePath);
          assert.equal(report.errorPointer, "/tracks/0/clips/0/vocalPerformances/0/voiceId");
          const automatic = run("ostf-validate", "--auto", fixture.package);
          assert.equal(automatic.status, 1, automatic.error?.message ?? automatic.stderr);
          assert.deepEqual(JSON.parse(automatic.stdout), report);
        }
      }
    }
    console.log(`${label}: baseline and candidate Validators rejected dangling Voices without Special Tracks`);
    const legacyVocal = vocalCases.find(fixture => !fixture.candidate);
    const originalVocalPackage = await readFile(legacyVocal.package);
    const blockedVocalOutput = join(directory, label + "-blocked-vocal-migration.ostfp");
    for (const args of [
      ["plan-migration", legacyVocal.package],
      ["migrate-draft", legacyVocal.package, blockedVocalOutput],
    ]) {
      const refused = run("ostf-convert", ...args);
      assert.equal(refused.status, 1, refused.error?.message ?? refused.stderr);
      const report = JSON.parse(refused.stdout);
      assert.deepEqual(report.sourceIdentity, await bytes(originalVocalPackage).identify());
      const blocker = report.blockers.find(item => item.code === "vocal-references-unverified");
      assert.equal(blocker?.path, "score.ostf");
      assert.equal(blocker.pointer, "/tracks/0/clips/0/vocalPerformances/0/voiceId");
      assert.equal(blocker.diagnostic.code, "SDK.UNRESOLVED_RESOURCE");
    }
    await assert.rejects(readFile(blockedVocalOutput), { code: "ENOENT" });
    assert.deepEqual(await readFile(legacyVocal.package), originalVocalPackage);
    const vocalReviewPath = join(directory, label + "-vocal-review.ostf");
    auditFiles.push(vocalReviewPath);
    const reviewArgs = ["extract-migration-review", legacyVocal.package, "score.ostf", vocalReviewPath];
    const vocalReview = run("ostf-convert", ...reviewArgs);
    assert.equal(vocalReview.status, 0, vocalReview.error?.message ?? vocalReview.stderr);
    const vocalReviewReport = JSON.parse(vocalReview.stdout);
    assert.equal(vocalReviewReport.code, "vocal-references-unverified");
    assert.deepEqual(vocalReviewReport.sourceIdentity, await bytes(originalVocalPackage).identify());
    const originalVocalScore = await readFile(legacyVocal.core);
    assert.deepEqual(vocalReviewReport.identity, await bytes(originalVocalScore).identify());
    assert.deepEqual(await readFile(vocalReviewPath), originalVocalScore);
    const occupiedVocalReview = run("ostf-convert", ...reviewArgs);
    assert.equal(occupiedVocalReview.status, 1);
    assert.match(occupiedVocalReview.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(await readFile(vocalReviewPath), originalVocalScore);
    const unknownVocalReview = join(directory, label + "-unknown-review.ostf");
    const unknownReview = run("ostf-convert", "extract-migration-review", legacyVocal.package,
      "missing.ostf", unknownVocalReview);
    assert.equal(unknownReview.status, 1);
    assert.match(unknownReview.stderr, /SDK\.UNRESOLVED_RESOURCE.*No migration review member/u);
    await assert.rejects(readFile(unknownVocalReview), { code: "ENOENT" });
    console.log(`${label}: Converter preserved the migration input and extracted the exact Score for review`);
    for (const [path, mode, status] of [[autoBaselineCorePath, "--core", 0], [candidateCorePath, "--candidate-core", 0],
      [malformedCandidateCorePath, "--candidate-core", 1]]) {
      const explicit = run("ostf-validate", mode, path);
      const automatic = run("ostf-validate", "--auto-core", path);
      assert.equal(explicit.status, status, explicit.error?.message ?? explicit.stderr);
      assert.equal(automatic.status, status, automatic.error?.message ?? automatic.stderr);
      assert.deepEqual(JSON.parse(automatic.stdout), JSON.parse(explicit.stdout));
    }
    const automaticDraftCore = run("ostf-validate", "--auto-core", draftCorePath);
    assert.equal(automaticDraftCore.status, 1);
    assert.deepEqual(JSON.parse(automaticDraftCore.stdout), { reportVersion: 1, stage: "format-detection", diagnostics: [],
      error: { code: "SDK.UNSUPPORTED_FORMAT", message: "Expected an OSTF Core 5.4.0 or 6.0.0 Score." } });
    const wrongCandidateCoreVersion = run("ostf-validate", "--candidate-core", draftCorePath);
    assert.equal(wrongCandidateCoreVersion.status, 1, wrongCandidateCoreVersion.error?.message ?? wrongCandidateCoreVersion.stderr);
    assert.equal(JSON.parse(wrongCandidateCoreVersion.stdout).error.code, "SDK.UNSUPPORTED_FORMAT");
    const convertedCore = run("ostf-convert", "migrate-candidate-core", draftCorePath, candidateCoreOutput);
    assert.equal(convertedCore.status, 0, convertedCore.error?.message ?? convertedCore.stderr);
    assert.deepEqual(JSON.parse(convertedCore.stdout), { reportVersion: 1, operation: "migrate-candidate-core",
      sourceIdentity: await candidateDraft.inspection.score.original.identify(),
      identity: await candidate.inspection.score.original.identify(), targetScoreVersion: "6.0.0" });
    const occupiedCore = run("ostf-convert", "migrate-candidate-core", draftCorePath, candidateCoreOutput);
    assert.equal(occupiedCore.status, 1);
    assert.match(occupiedCore.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(new Uint8Array(await readFile(candidateCoreOutput)), candidate.inspection.score.original.copyBytes());
    await unlink(candidateCoreOutput);
    const wrongCore = run("ostf-convert", "migrate-candidate-core", candidateCorePath, candidateCoreOutput);
    assert.equal(wrongCore.status, 1);
    assert.match(wrongCore.stderr, /SDK\.UNSUPPORTED_FORMAT/u);
    await assert.rejects(readFile(candidateCoreOutput), { code: "ENOENT" });
    const projectedCore = run("ostf-convert", "project-candidate-core", candidateCorePath, candidateCoreOutput);
    assert.equal(projectedCore.status, 0, projectedCore.error?.message ?? projectedCore.stderr);
    assert.deepEqual(JSON.parse(projectedCore.stdout), { reportVersion: 1, operation: "project-candidate-core",
      sourceIdentity: await candidate.inspection.score.original.identify(),
      identity: await sourceDspProject.score.original.identify(), targetScoreVersion: "5.4.0" });
    assert.deepEqual(new Uint8Array(await readFile(candidateCoreOutput)), sourceDspProject.score.original.copyBytes());
    await unlink(candidateCoreOutput);
    const refusedProjection = run("ostf-convert", "project-candidate-core", escapedCandidate, candidateCoreOutput);
    assert.equal(refusedProjection.status, 1);
    assert.match(refusedProjection.stderr, /SDK\.UNSUPPORTED_FORMAT/u);
    await assert.rejects(readFile(candidateCoreOutput), { code: "ENOENT" });
    const wrongCandidateVersion = run("ostf-validate", "--candidate", source);
    assert.equal(wrongCandidateVersion.status, 1, wrongCandidateVersion.error?.message ?? wrongCandidateVersion.stderr);
    assert.equal(JSON.parse(wrongCandidateVersion.stdout).error.code, "SDK.UNSUPPORTED_FORMAT");
    const convertedCandidate = run("ostf-convert", "migrate-candidate", candidateDraftPath, candidateCliOutput);
    assert.equal(convertedCandidate.status, 0, convertedCandidate.error?.message ?? convertedCandidate.stderr);
    assert.deepEqual(JSON.parse(convertedCandidate.stdout), { reportVersion: 1, operation: "migrate-candidate",
      sourceIdentity: candidate.originalIdentity, identity: candidate.outputIdentity,
      targetPackageVersion: "2.0.0", targetScoreVersion: "6.0.0" });
    const occupiedCandidate = run("ostf-convert", "migrate-candidate", candidateDraftPath, candidateCliOutput);
    assert.equal(occupiedCandidate.status, 1);
    assert.match(occupiedCandidate.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(new Uint8Array(await readFile(candidateCliOutput)), candidate.output.copyBytes());
    await unlink(candidateCliOutput);
    const coreTitleOperation = "set-candidate-core-title";
    const editedCore = run("ostf-convert", coreTitleOperation, candidateCorePath, candidateTitle, candidateCoreOutput);
    assert.equal(editedCore.status, 0, editedCore.error?.message ?? editedCore.stderr);
    const expectedCore = (await inspectNativeOstfpCandidate(candidateEdit.output.copyBytes(), candidateLimits)).score.original;
    assert.deepEqual(JSON.parse(editedCore.stdout), { reportVersion: 1, operation: coreTitleOperation,
      sourceIdentity: await candidate.inspection.score.original.identify(), identity: await expectedCore.identify() });
    const occupiedCoreTitle = run("ostf-convert", coreTitleOperation, candidateCorePath, candidateTitle, candidateCoreOutput);
    assert.equal(occupiedCoreTitle.status, 1);
    assert.match(occupiedCoreTitle.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(new Uint8Array(await readFile(candidateCoreOutput)), expectedCore.copyBytes());
    await unlink(candidateCoreOutput);
    const editedCorePath = await store("candidate-edited.ostf", expectedCore.copyBytes());
    const projectedEditedCore = run("ostf-convert", "project-candidate-core", editedCorePath, candidateCoreOutput);
    assert.equal(projectedEditedCore.status, 0, projectedEditedCore.error?.message ?? projectedEditedCore.stderr);
    const expectedBaselineScore = expectedProjection.inspection.score.original;
    assert.deepEqual(JSON.parse(projectedEditedCore.stdout), { reportVersion: 1, operation: "project-candidate-core",
      sourceIdentity: await expectedCore.identify(), identity: await expectedBaselineScore.identify(), targetScoreVersion: "5.4.0" });
    assert.deepEqual(new Uint8Array(await readFile(candidateCoreOutput)), expectedBaselineScore.copyBytes());
    await unlink(candidateCoreOutput);
    let subtitleInput = candidatePath;
    let coreSubtitleInput = candidateCorePath;
    let coreSubtitleIdentity = await candidate.inspection.score.original.identify();
    for (const subtitle of ["補足 🎼", "Updated subtitle", null]) {
      const expected = await setCandidateScoreSubtitle(await readFile(subtitleInput), candidateLimits, subtitle);
      const operation = subtitle === null ? "remove-candidate-score-subtitle" : "set-candidate-score-subtitle";
      const command = [operation, subtitleInput, ...(subtitle === null ? [] : [subtitle]), candidateCliOutput];
      const edited = run("ostf-convert", ...command);
      assert.equal(edited.status, 0, edited.error?.message ?? edited.stderr);
      assert.deepEqual(JSON.parse(edited.stdout), { reportVersion: 1, operation,
        sourceIdentity: await expected.original.identify(), identity: await expected.output.identify(), rebound: expected.rebound });
      const occupied = run("ostf-convert", ...command);
      assert.equal(occupied.status, 1);
      assert.match(occupied.stderr, /CLI\.OUTPUT_EXISTS/u);
      const bytes = await readFile(candidateCliOutput);
      assert.deepEqual(new Uint8Array(bytes), expected.output.copyBytes());
      subtitleInput = await store("candidate-subtitle.ostfp", bytes);
      const score = (await inspectNativeOstfpCandidate(bytes, candidateLimits)).score.original;
      const coreOperation = subtitle === null ? "remove-candidate-core-subtitle" : "set-candidate-core-subtitle";
      const coreCommand = [coreOperation, coreSubtitleInput, ...(subtitle === null ? [] : [subtitle]), candidateCoreOutput];
      const coreEdit = run("ostf-convert", ...coreCommand);
      assert.equal(coreEdit.status, 0, coreEdit.error?.message ?? coreEdit.stderr);
      const scoreIdentity = await score.identify();
      assert.deepEqual(JSON.parse(coreEdit.stdout), { reportVersion: 1, operation: coreOperation,
        sourceIdentity: coreSubtitleIdentity, identity: scoreIdentity });
      const occupiedCore = run("ostf-convert", ...coreCommand);
      assert.equal(occupiedCore.status, 1);
      assert.match(occupiedCore.stderr, /CLI\.OUTPUT_EXISTS/u);
      const coreBytes = await readFile(candidateCoreOutput);
      assert.deepEqual(new Uint8Array(coreBytes), score.copyBytes());
      coreSubtitleInput = await store("candidate-subtitle.ostf", coreBytes);
      coreSubtitleIdentity = scoreIdentity;
      await unlink(candidateCoreOutput);
      await unlink(candidateCliOutput);
      const coreProjection = run("ostf-convert", "project-candidate-core", coreSubtitleInput, candidateCoreOutput);
      assert.equal(coreProjection.status, 0, coreProjection.error?.message ?? coreProjection.stderr);
      const packageProjection = run("ostf-convert", "project-candidate", subtitleInput, projectedCandidatePath);
      assert.equal(packageProjection.status, 0, packageProjection.error?.message ?? packageProjection.stderr);
      const projectedPackage = await inspectOstfp(await readFile(projectedCandidatePath), candidateLimits);
      const baselineScore = await readFile(candidateCoreOutput);
      assert.deepEqual(new Uint8Array(baselineScore), projectedPackage.score.original.copyBytes());
      const song = JSON.parse(baselineScore).song;
      assert.equal(song.subtitle, subtitle ?? undefined);
      await unlink(candidateCoreOutput);
      await unlink(projectedCandidatePath);
      if (subtitle !== null) {
        const identity = await expected.output.identify();
        const unchanged = run("ostf-convert", operation, subtitleInput, subtitle, candidateCliOutput);
        assert.equal(unchanged.status, 0, unchanged.stderr);
        assert.deepEqual(JSON.parse(unchanged.stdout), { reportVersion: 1, operation,
          sourceIdentity: identity, identity, rebound: [] });
        assert.deepEqual(await readFile(candidateCliOutput), bytes);
        const occupiedUnchanged = run("ostf-convert", operation, subtitleInput, subtitle, candidateCliOutput);
        assert.equal(occupiedUnchanged.status, 1);
        assert.match(occupiedUnchanged.stderr, /CLI\.OUTPUT_EXISTS/u);
        assert.deepEqual(await readFile(candidateCliOutput), bytes);
        await unlink(candidateCliOutput);
      } else {
        const absent = run("ostf-convert", operation, subtitleInput, candidateCliOutput);
        assert.equal(absent.status, 1, absent.stderr);
        assert.match(absent.stderr, /SDK\.UNSUPPORTED_FORMAT.*existing subtitle/u);
        await assert.rejects(readFile(candidateCliOutput), { code: "ENOENT" });
      }
    }
    const unchangedTitleOperation = "set-candidate-score-title";
    const unchangedTitle = run("ostf-convert", unchangedTitleOperation, candidatePath, candidate.inspection.score.title, candidateCliOutput);
    assert.equal(unchangedTitle.status, 0, unchangedTitle.stderr);
    assert.deepEqual(JSON.parse(unchangedTitle.stdout), { reportVersion: 1, operation: unchangedTitleOperation,
      sourceIdentity: candidate.outputIdentity, identity: candidate.outputIdentity, rebound: [] });
    assert.deepEqual(new Uint8Array(await readFile(candidateCliOutput)), candidate.output.copyBytes());
    await unlink(candidateCliOutput);
    for (const [path, original] of [
      [evidencePath, evidenceCandidate.output],
      [sessionCandidatePath, sessionCandidate.output],
    ]) {
      const refused = run("ostf-convert", "set-candidate-score-subtitle", path, "Requires dependency review", candidateCliOutput);
      assert.equal(refused.status, 1, refused.stderr);
      assert.match(refused.stderr, /SDK\.UNSUPPORTED_FORMAT.*separate review/iu);
      await assert.rejects(readFile(candidateCliOutput), { code: "ENOENT" });
      assert.deepEqual(new Uint8Array(await readFile(path)), original.copyBytes());
    }
    const editedCandidate = run("ostf-convert", "set-candidate-score-title", candidatePath, candidateTitle, candidateCliOutput);
    assert.equal(editedCandidate.status, 0, editedCandidate.error?.message ?? editedCandidate.stderr);
    assert.deepEqual(JSON.parse(editedCandidate.stdout), { reportVersion: 1, operation: "set-candidate-score-title",
      sourceIdentity: candidate.outputIdentity, identity: await candidateEdit.output.identify(), rebound: candidateEdit.rebound });
    const occupiedEdit = run("ostf-convert", "set-candidate-score-title", candidatePath, candidateTitle, candidateCliOutput);
    assert.equal(occupiedEdit.status, 1);
    assert.match(occupiedEdit.stderr, /CLI\.OUTPUT_EXISTS/u);
    const saved = await inspectNativeOstfpCandidate(await readFile(candidateCliOutput), candidateLimits);
    assert.equal(saved.score.title, candidateTitle);
    assert.deepEqual(saved.original.copyBytes(), candidateEdit.output.copyBytes());
    const projectedCandidate = run("ostf-convert", "project-candidate", candidateCliOutput, projectedCandidatePath);
    assert.equal(projectedCandidate.status, 0, projectedCandidate.error?.message ?? projectedCandidate.stderr);
    assert.deepEqual(JSON.parse(projectedCandidate.stdout), { reportVersion: 1, operation: "project-candidate",
      sourceIdentity: expectedProjection.originalIdentity, identity: expectedProjection.outputIdentity,
      targetPackageVersion: "1.4.0", targetScoreVersion: "5.4.0", omittedHistoryIds: ["source"] });
    const occupiedProjection = run("ostf-convert", "project-candidate", candidateCliOutput, projectedCandidatePath);
    assert.equal(occupiedProjection.status, 1);
    assert.match(occupiedProjection.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(new Uint8Array(await readFile(projectedCandidatePath)), expectedProjection.output.copyBytes());
    await unlink(projectedCandidatePath);
    const insufficientEvidence = run("ostf-convert", "project-candidate", evidencePath, projectedCandidatePath,
      "--max-archived-evidence-bytes", String(evidenceMember.byteLength - 1));
    assert.equal(insufficientEvidence.status, 1);
    assert.match(insufficientEvidence.stderr, /SDK\.RESOURCE_LIMIT/u);
    await assert.rejects(readFile(projectedCandidatePath), { code: "ENOENT" });
    const projectedEvidence = run("ostf-convert", "project-candidate", evidencePath, projectedCandidatePath,
      "--max-archived-evidence-bytes", String(evidenceMember.byteLength));
    assert.equal(projectedEvidence.status, 0, projectedEvidence.error?.message ?? projectedEvidence.stderr);
    assert.deepEqual(JSON.parse(projectedEvidence.stdout).archivedEvidence,
      [{ path: "generation.json", role: "generation", identity: await evidenceMember.identify() }]);
    const extractedEvidence = run("ostf-convert", "extract-candidate-evidence", evidencePath, "generation.json", extractedEvidencePath);
    assert.equal(extractedEvidence.status, 0, extractedEvidence.error?.message ?? extractedEvidence.stderr);
    assert.deepEqual(JSON.parse(extractedEvidence.stdout).identity, await evidenceMember.identify());
    assert.deepEqual(new Uint8Array(await readFile(extractedEvidencePath)), evidenceMember.copyBytes());
    assert.deepEqual(new Uint8Array(await readFile(evidencePath)), evidenceCandidate.output.copyBytes());
    await unlink(extractedEvidencePath);
    await unlink(projectedCandidatePath);
    const projectedSession = run("ostf-convert", "project-candidate", sessionCandidatePath, projectedCandidatePath,
      "--prepared-session", sessionOptionsPath);
    assert.equal(projectedSession.status, 0, projectedSession.error?.message ?? projectedSession.stderr);
    assert.deepEqual(JSON.parse(projectedSession.stdout).preparedSession,
      { identity: expectedSessionProjection.preparedSession.outputIdentity, anchor: expectedSessionProjection.preparedSession.anchor });
    assert.deepEqual(new Uint8Array(await readFile(projectedCandidatePath)), expectedSessionProjection.output.copyBytes());
    await unlink(projectedCandidatePath);
    await unlink(candidateCliOutput);
    // Each installed CLI consumes the record emitted by the other binding when both are present.
    const peerAuditPath = label === "npm" && pythonAuditPath ? pythonAuditPath : auditPath;
    const runAudit = pairs => run("ostf-validate", "--pcm-audit", peerAuditPath, ...auditSelection, ...pairs);
    const verifiedAudit = runAudit(externalPairs);
    assert.equal(verifiedAudit.status, 0, verifiedAudit.error?.message ?? (verifiedAudit.stderr || verifiedAudit.stdout));
    const verification = JSON.parse(verifiedAudit.stdout).auditVerification;
    assert.equal(verification.scope, "pcm-audit-package-evidence");
    assert.deepEqual(verification.verifiedResources, pcmAudit.audit.verifiedResources);
    assert.deepEqual(verification.origins.packageIdentity, pcmAudit.audit.packageIdentity);
    if (pythonAuditPath) console.log(`${label}: verified peer mixed-depth PCM audit (stereo versus mono)`);
    await checkPcmAuditCliCases({ directory, store, runAudit, externalPairs, externalResources: pcmAudit.externalResources });
    const converted = run("ostf-convert", "extract-original", source, "import", output);
    assert.equal(converted.status, 0, converted.error?.message ?? converted.stderr);
    assert.deepEqual(JSON.parse(converted.stdout).identity, identity);
    assert.deepEqual(new Uint8Array(await readFile(output)), original.copyBytes());
    const occupied = run("ostf-convert", "extract-original", source, "import", output);
    assert.equal(occupied.status, 1, occupied.error?.message ?? occupied.stderr);
    assert.match(occupied.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(new Uint8Array(await readFile(output)), original.copyBytes());
    await unlink(output);
    const plan = run("ostf-convert", "plan-migration", source);
    assert.equal(plan.status, 0, plan.error?.message ?? plan.stderr);
    assert.deepEqual(JSON.parse(plan.stdout).sourceIdentity, sourceIdentity);
    const refused = run("ostf-convert", "migrate-draft", blocked, draft);
    assert.equal(refused.status, 1, refused.error?.message ?? refused.stderr);
    assert.deepEqual(JSON.parse(refused.stdout).blockers, [
      { code: "draft-evidence-reissue-required", path: "reproducibility.json" },
    ]);
    await assert.rejects(readFile(draft), { code: "ENOENT" });
    const staged = run("ostf-convert", "migrate-draft", source, draft);
    assert.equal(staged.status, 0, staged.error?.message ?? staged.stderr);
    assert.deepEqual(JSON.parse(staged.stdout).identity, await bytes(await readFile(draft)).identify());
    const absent = run("ostf-convert", "verify-render-migrations", draft);
    assert.equal(absent.status, 1, absent.error?.message ?? absent.stderr);
    assert.deepEqual(JSON.parse(absent.stdout), { reportVersion: 1, operation: "verify-render-migrations",
      status: "absent", verified: [], diagnostics: [] });
    const invalid = run("ostf-convert", "verify-render-migrations", invalidRender);
    assert.equal(invalid.status, 1, invalid.error?.message ?? invalid.stderr);
    const audit = JSON.parse(invalid.stdout);
    assert.equal(audit.status, "invalid");
    assert.deepEqual(audit.verified, []);
    assert.deepEqual(audit.diagnostics.map(({ code, documentPath, pointer }) => [code, documentPath, pointer]), [
      ["SDK.INVALID_MANIFEST", productionDescriptor.path, `/audioModel/renders/0/extensions/${migrationNamespace}/data/sourceHistoryId`],
    ]);
    assert.deepEqual(new Uint8Array(await readFile(invalidRender)), invalidProvenance.copyBytes());
    const trace = run("ostf-convert", "trace-render", invalidRender, production.audioModel.renders[0].id);
    assert.equal(trace.status, 1, trace.error?.message ?? trace.stderr);
    const traced = JSON.parse(trace.stdout);
    assert.equal(traced.status, "incomplete");
    assert.deepEqual(traced.hops, []);
    assert.equal(traced.diagnostic.pointer, audit.diagnostics[0].pointer);
    const unlinked = run("ostf-convert", "restore-snapshot", invalidRender, "missing-history", output);
    assert.equal(unlinked.status, 1);
    assert.match(unlinked.stderr, /SDK\.UNRESOLVED_RESOURCE/u);
    await assert.rejects(readFile(output), { code: "ENOENT" });
    const snapshot = run("ostf-convert", "restore-snapshot", invalidRender, "pre-edit", output);
    assert.equal(snapshot.status, 0, snapshot.error?.message ?? snapshot.stderr);
    assert.deepEqual(JSON.parse(snapshot.stdout), { reportVersion: 1, operation: "restore-snapshot", historyId: "pre-edit",
      identity: snapshotIdentity });
    assert.deepEqual(new Uint8Array(await readFile(output)), prior.original.copyBytes());
    const occupiedSnapshot = run("ostf-convert", "restore-snapshot", invalidRender, "pre-edit", output);
    assert.equal(occupiedSnapshot.status, 1);
    assert.match(occupiedSnapshot.stderr, /CLI\.OUTPUT_EXISTS/u);
    await unlink(output);
    const wrongVersion = run("ostf-convert", "verify-render-migrations", source);
    assert.equal(wrongVersion.status, 1, wrongVersion.error?.message ?? wrongVersion.stderr);
    const wrongVersionAudit = JSON.parse(wrongVersion.stdout);
    assert.equal(wrongVersionAudit.status, "invalid");
    assert.equal(wrongVersionAudit.diagnostics.length, 1);
    assert.equal(wrongVersionAudit.diagnostics[0].code, "SDK.UNSUPPORTED_FORMAT");
    assert.equal(wrongVersionAudit.diagnostics[0].documentPath, null);
    const restore = run("ostf-convert", "restore-source", draft, restored);
    assert.equal(restore.status, 0, restore.error?.message ?? restore.stderr);
    assert.deepEqual(JSON.parse(restore.stdout), { reportVersion: 1, operation: "restore-source", historyId: "source",
      identity: sourceIdentity });
    assert.deepEqual(new Uint8Array(await readFile(restored)), archive.copyBytes());
    const occupiedRestore = run("ostf-convert", "restore-source", draft, restored);
    assert.equal(occupiedRestore.status, 1);
    assert.match(occupiedRestore.stderr, /CLI\.OUTPUT_EXISTS/u);
    assert.deepEqual(new Uint8Array(await readFile(restored)), archive.copyBytes());
    await unlink(restored);
    await unlink(draft);
    console.log(`${label}: Validator (baseline and candidate), PCM audit, extraction, migration, Render audit, restoration and non-overwrite verified`);
  }
} finally {
  for (const item of [output, source, draft, restored, blocked, invalidRender, ...auditFiles]) {
    await unlink(item).catch(error => { if (error.code !== "ENOENT") throw error; });
  }
  await rmdir(directory);
}
