import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { mkdtemp, readFile, rm, rmdir, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import test from "node:test";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdkModule = name => installed
  ? pathToFileURL(resolve(installed, "dist", name)).href
  : new URL(`../dist/${name}`, import.meta.url).href;
const tools = installed ? await import(sdkModule("tools-entry.js")) : await import("ostf-sdk-development/tools");
const sdk = await import(sdkModule("index.js"));

const { ByteSequence, DraftVelocityHost, draftVst3ToolDiscoveryId, inspectCore, inspectOstfp, inspectOstfpProductionHostExtension,
  OstfpVelocityEditReviewError, inspectOstfpVelocityEditScope, parseDraftVelocityChanges, resolveDraftVelocityScope, writeDraftCoreNoteVelocities, writeOstfpNoteVelocities } = sdk;
const { writeStoredOstfp } = await import(sdkModule("zip.js"));
const { writeOstfpCompOutputVelocities, writeOstfpNoteSplits } = sdk;
const { validateOstfpAudioTakeGroups, parseDraftNoteSplits, stageDraftNoteSplits, writeDraftCoreNoteSplits } = sdk;
const { negotiateDraftTool, parseDraftToolDescription } = tools;

async function assertAudioTakeGroupsCli(input, report) {
  const inputDir = await mkdtemp(join(tmpdir(), "ostf-take-diagnostic-"));
  const inputPath = join(inputDir, "input.ostfp");
  try {
    await writeFile(inputPath, input.copyBytes());
    const cli = spawnSync(process.execPath, [fileURLToPath(sdkModule("../bin/ostf-validate.mjs")),
      "--audio-take-groups", "--auto", inputPath], { encoding: "utf8" });
    assert.equal(cli.status, report.diagnostics.length ? 1 : 0, cli.stderr);
    assert.deepEqual(JSON.parse(cli.stdout), { reportVersion: 1, stage: "audio-take-groups", ...report, error: null });
    assert.deepEqual(await readFile(inputPath), Buffer.from(input.copyBytes()));
  } finally {
    await rm(inputPath, { force: true });
    await rmdir(inputDir);
  }
}

test("shared tool requests carry only negotiated operations and preserve input JSON", () => {
  for (const [name, value] of Object.entries(tools)) assert.equal(value, sdk[name], name);
  const { host, tool } = JSON.parse(readFileSync(new URL("../../fixtures/tool-negotiation-cases.json", import.meta.url)));
  const { encodeDraftToolProposalRequest: encode, parseDraftToolProposalRequest: parse } = tools;
  const operation = "example.org/quantize-clip-v1";
  const target = "clip-selection";
  const features = new Set(["edit-transaction"]);
  const input = Buffer.from('{"clipId":"clip1", "startTick":1.21e2}');
  const wire = encode(host, tool, target, features, operation, input);
  assert.equal(Buffer.from(wire).toString(), `{"revision":2,"operation":"${operation}","target":"${target}","input":${input}}`);
  assert.deepEqual(parse(wire), { revision: 2, operation, target, input: { clipId: "clip1", startTick: 121 } });
  const hasCode = code => error => error.diagnostic?.code === code;
  assert.throws(() => encode(host, tool, target, new Set(), operation, input), hasCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => encode(host, tool, "note-selection", features, operation, input), hasCode("SDK.INVALID_ARGUMENT"));
  assert.throws(() => encode(host, tool, target, features, operation, Buffer.alloc(65536)), hasCode("SDK.RESOURCE_LIMIT"));
  assert.throws(() => encode(host, tool, target, features, operation, Buffer.from('null,"extra":1')),
    hasCode("SDK.INVALID_STRUCTURE"));
  assert.throws(() => parse(Buffer.from('{"revision":1,"operation":"a","target":"b","input":null,"input":1}')),
    hasCode("SDK.DUPLICATE_KEY"));
});

test("standalone Note split rewrites only the selected direct Note", async () => {
  const { source, target } = JSON.parse(readFileSync(new URL("../../fixtures/tool-velocity-core-cases.json", import.meta.url)));
  const bytes = Buffer.from(source);
  const identity = await ByteSequence.capture(bytes, 100000).identify();
  const proposal = Buffer.from(JSON.stringify([{ noteId: "n2", strokes: [
    { startTick: 800, endTick: 900, velocity: 70 }, { startTick: 920, endTick: 1040, velocity: 80 },
  ] }]));
  const edited = await writeDraftCoreNoteSplits(bytes, identity, 100000, target.trackId, target.clipId, ["n2"], proposal, ["n2.split"]);
  const selected = ["n2"];
  const newIds = ["n2.split"];
  const noteProposal = Buffer.from(proposal);
  const pending = writeDraftCoreNoteSplits(bytes, identity, 100000, target.trackId, target.clipId, selected, noteProposal, newIds);
  noteProposal.fill(0);
  selected[0] = "n1";
  newIds[0] = "later.split";
  assert.deepEqual((await pending).output.copyBytes(), edited.output.copyBytes());
  const mutableIdentity = { ...identity, sha256: "0".repeat(64) };
  const stale = writeDraftCoreNoteSplits(bytes, mutableIdentity, 100000, target.trackId, target.clipId, ["n2"], proposal, ["n2.split"]);
  mutableIdentity.sha256 = identity.sha256;
  await assert.rejects(stale, error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const text = Buffer.from(edited.output.copyBytes()).toString();
  const notes = JSON.parse(text).tracks[0].clips[0].notes;
  assert.deepEqual(notes.slice(1, 3), [{ id: "n2", start: 800, duration: 100, pitch: 60, velocity: 70 },
    { id: "n2.split", start: 920, duration: 120, pitch: 60, velocity: 80 }]);
  assert.equal(text, source.replace(/\{\s*"id": "n2"[^}]*\}/u, notes.slice(1, 3).map(note => JSON.stringify(note)).join(",")));
  const withRelease = Buffer.from(source.replace('"id": "n2"', '"id": "n2", "releaseVelocity": 0'));
  const releaseIdentity = await ByteSequence.capture(withRelease, 100000).identify();
  const released = await writeDraftCoreNoteSplits(withRelease, releaseIdentity, 100000,
    target.trackId, target.clipId, ["n2"], proposal, ["n2.split"]);
  assert.deepEqual(JSON.parse(Buffer.from(released.output.copyBytes())).tracks[0].clips[0].notes
    .slice(1, 3).map(note => note.releaseVelocity), [0, 0]);
  for (const [attributes, accepted] of [
    [{ probability: 0, velocity: 70, velocityDeviation: -12 }, true],
    [{ probability: 1, velocity: 70, velocityDeviation: 0 }, true],
    [{ probability: 0.5 }, false],
    [{ velocity: 40, velocityDeviation: 47 }, true],
    [{ velocity: 40, velocityDeviation: 50 }, false],
    [{ velocityDeviation: 0 }, false],
  ]) {
    const modified = Buffer.from(source.replace(/\{\s*"id": "n2"[^}]*\}/u,
      row => JSON.stringify({ ...JSON.parse(row), ...attributes })));
    const pin = await ByteSequence.capture(modified, 100000).identify();
    const save = writeDraftCoreNoteSplits(modified, pin, 100000, target.trackId, target.clipId, ["n2"], proposal, ["n2.split"]);
    if (accepted) {
      const strokes = JSON.parse(Buffer.from((await save).output.copyBytes())).tracks[0].clips[0].notes.slice(1, 3);
      for (const stroke of strokes) {
        assert.equal(stroke.probability, attributes.probability);
        assert.equal(stroke.velocityDeviation, attributes.velocityDeviation);
      }
    } else {
      await assert.rejects(save, error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
    }
  }
  await assert.rejects(writeDraftCoreNoteSplits(bytes, identity, 100000, target.trackId, target.clipId, ["n1"], proposal, ["n2.split"]),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
});

test("Note split validation checks ordered strokes against the selected Note intervals", () => {
  const { selection, proposal } = JSON.parse(readFileSync(new URL("../../fixtures/tool-note-split-cases.json", import.meta.url)));
  const encode = value => Buffer.from(JSON.stringify(value));
  assert.deepEqual(parseDraftNoteSplits(encode(proposal), selection), proposal);
  assert.deepEqual(stageDraftNoteSplits(encode(proposal), selection, 7, 7, ["existing"], ["n1.split.1"]),
    [{ sourceNoteId: "n1", notes: [{ ...proposal[0].strokes[0], noteId: "n1" },
      { ...proposal[0].strokes[1], noteId: "n1.split.1" }] }]);
  assert.throws(() => stageDraftNoteSplits(encode(proposal), selection, 7, 8, [], ["n1.split.1"]),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  for (const ids of [[], ["existing"], ["n2"]]) {
    assert.throws(() => stageDraftNoteSplits(encode(proposal), selection, 7, 7, ["existing"], ids),
      error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  }
  const [group] = proposal;
  assert.throws(() => parseDraftNoteSplits(encode([{ ...group, noteId: "unselected" }]), selection),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  for (const stroke of [{ ...group.strokes[1], startTick: 409 }, { ...group.strokes[1], endTick: 561 },
    { ...group.strokes[1], velocity: 128 }]) {
    assert.throws(() => parseDraftNoteSplits(encode([{ ...group, strokes: [group.strokes[0], stroke] }]), selection),
      error => error.diagnostic.code === "SDK.INVALID_STRUCTURE");
  }
});
const { inspectDraftCoreCompNoteLinks, parseDraftScaleAdditions, planDraftVelocityClipEdits, resolveDraftCoreCompOutputNotes, resolveDraftCoreVelocityCompSpans, resolveDraftVelocityCompSpans, resolveDraftVelocityOwnerNotes, resolveDraftVelocityOwnerSpans, resolveDraftVelocityTargetRange, stageDraftScaleAdditions, writeDraftCoreCompOutputVelocities, writeDraftCoreScaleAdditions, writeDraftCoreVelocityBatch, writeOstfpScaleAdditions, writeOstfpVelocityBatch } = sdk;

test("Scale additions stay inside the host range", async () => {
  const { encodeDraftScaleContext, readDraftScaleContext } = sdk;
  const scale = { id: "scale.1", start: 480, duration: 480, tonic: { step: "C", alter: 0 }, intervals: [0, 2, 4, 7, 9] };
  const encode = value => Buffer.from(JSON.stringify(value));
  assert.deepEqual(parseDraftScaleAdditions(encode([scale]), 480, 960), [scale]);
  for (const rows of [[{ ...scale, duration: 481 }], [{ ...scale, intervals: [2, 4] }], [scale, scale]]) {
    assert.throws(() => parseDraftScaleAdditions(encode(rows), 480, 960), error => error.diagnostic.code === "SDK.INVALID_STRUCTURE");
  }
  const adjacent = { id: "old", start: 0, duration: 480 };
  assert.deepEqual(stageDraftScaleAdditions(encode([scale]), 480, 960, 3, 3, [adjacent]), [scale]);
  for (const existing of [[null], [{ start: 0, duration: 480 }], [adjacent, adjacent]]) {
    assert.throws(() => stageDraftScaleAdditions(encode([scale]), 480, 960, 3, 3, existing),
      /Invalid or ambiguous existing Scale ID/u);
  }
  assert.throws(() => stageDraftScaleAdditions(encode([scale]), 480, 960, 3, 4, []),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  for (const existing of [{ ...adjacent, duration: 481 }, { ...adjacent, id: scale.id }]) {
    assert.throws(() => stageDraftScaleAdditions(encode([scale]), 480, 960, 3, 3, [existing]),
      error => error.diagnostic.code === "SDK.INVALID_STRUCTURE");
  }
  const { source } = JSON.parse(readFileSync(new URL("../../fixtures/tool-velocity-core-cases.json", import.meta.url)));
  const bytes = Buffer.from(source);
  const contextScore = JSON.parse(source);
  const lead = { id: "lead", start: 0, duration: 481, label: "C" };
  contextScore.harmony.chords = [{ ...lead, id: "before", duration: 480 }, lead, { ...lead, id: "after", start: 960 }];
  const contextBytes = encode(contextScore);
  const context = readDraftScaleContext(contextBytes, 100000, 480, 960);
  assert.deepEqual(context.chords, [lead]);
  assert.deepEqual(JSON.parse(Buffer.from(encodeDraftScaleContext({ ...context, revision: 4 }))),
    { ppq: contextScore.ppq, startTick: 480, endTick: 960, chords: [lead], scales: [] });
  assert.throws(() => encodeDraftScaleContext({ ...context, chords: [{ ...lead, label: "和".repeat(23000) }] }),
    error => error.diagnostic.code === "SDK.RESOURCE_LIMIT");
  assert.equal(context.ppq, contextScore.ppq);
  assert.deepEqual(Buffer.from(context.original.copyBytes()), contextBytes);
  contextScore.harmony.chords.push(lead);
  assert.throws(() => readDraftScaleContext(encode(contextScore), 100000, 480, 960), /ambiguous Chord/u);
  const identity = await ByteSequence.capture(bytes, 100000).identify();
  const written = await writeDraftCoreScaleAdditions(bytes, identity, 100000, 480, 960, encode([scale]));
  const scaleProposal = encode([scale]);
  const pending = writeDraftCoreScaleAdditions(bytes, identity, 100000, 480, 960, scaleProposal);
  scaleProposal.fill(0);
  assert.deepEqual((await pending).output.copyBytes(), written.output.copyBytes());
  const mutableIdentity = { ...identity, sha256: "0".repeat(64) };
  const stale = writeDraftCoreScaleAdditions(bytes, mutableIdentity, 100000, 480, 960, encode([scale]));
  mutableIdentity.sha256 = identity.sha256;
  await assert.rejects(stale, error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const oversized = new Uint8Array(65537);
  await assert.rejects(writeDraftCoreScaleAdditions(bytes, identity, 100000, 480, 960, oversized),
    error => error.diagnostic.code === "SDK.RESOURCE_LIMIT");
  await assert.rejects(writeDraftCoreScaleAdditions(written.output.copyBytes(), identity, 100000, 480, 960, oversized),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  assert.equal(Buffer.from(written.output.copyBytes()).toString(), source.replace('"scales": []', `"scales": [${JSON.stringify(scale)}]`));
  assert.deepEqual(readDraftScaleContext(written.output.copyBytes(), 100000, 480, 960).scales, [scale]);
  await assert.rejects(writeDraftCoreScaleAdditions(written.output.copyBytes(), identity, 100000, 480, 960, encode([scale])),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
});

test("OSTF Tools negotiation matches cross-SDK vectors", () => {
  const fixture = JSON.parse(readFileSync(new URL("../../fixtures/tool-negotiation-cases.json", import.meta.url)));
  assert.equal(draftVst3ToolDiscoveryId, fixture.discoveryId);
  const tool = parseDraftToolDescription(Buffer.from(JSON.stringify(fixture.tool)));
  for (const row of fixture.cases) {
    assert.deepEqual(negotiateDraftTool(
      { ...fixture.host, revisions: row.hostRevisions ?? fixture.host.revisions },
      { ...tool, revisions: row.toolRevisions ?? tool.revisions },
      row.target, new Set(row.features),
    ), row.agreement);
  }
});

test("stable negotiation orders eligible alternatives, rejects holes and snapshots results", () => {
  const op = (operation, requiredHostFeatures = []) =>
    ({ operation, target: "track", requiredHostFeatures });
  const host = { revisions: [2, 1, 0, 2 ** 53], operations: [op("a"), op("b"), op("c"), op("")] };
  const tool = { revisions: [1, 2, 2 ** 53], operations: [
    op("a", ["missing"]), op("b"), op("a", ["output"]), op("b"), op("c", Array(1)), op(""),
  ] };
  const features = new Set(["output"]);
  const result = negotiateDraftTool(host, tool, "track", features);
  assert.deepEqual(result, { revision: 2, operations: ["b", "a"] });
  assert.throws(() => tools.encodeDraftToolProposalRequest(host, tool, "track", features, "c", Buffer.from("0")),
    error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  features.clear();
  tool.operations.length = 0;
  assert.deepEqual(result.operations, ["b", "a"]);
  assert.throws(() => result.operations.push("c"), TypeError);
  assert.equal(negotiateDraftTool(host, tool, "track", features), null);
});

test("OSTF Tools description rejects malformed wire data", () => {
  for (const [input, code] of [
    ['{"revisions":[true],"operations":[]}', "SDK.INVALID_STRUCTURE"],
    ['{"revisions":[1],"operations":[{"operation":"edit","target":"note-selection"}]}', "SDK.INVALID_STRUCTURE"],
    ['{"revisions":[1],"revisions":[2],"operations":[]}', "SDK.DUPLICATE_KEY"],
    [" ".repeat(65537), "SDK.RESOURCE_LIMIT"],
  ]) assert.throws(() => parseDraftToolDescription(Buffer.from(input)), error => error.diagnostic.code === code);
});

const velocity = { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: ["edit-transaction"] };
const scale = { operation: "edit-scale", target: "harmony-range", requiredHostFeatures: ["edit-transaction"] };
const host = { revisions: [1, 2], operations: [velocity, scale] };

test("velocity scopes resolve Take note onsets and retain missing authored velocities", () => {
  const notes = [{ id: "earlier", startTick: 479 }, { id: "at-start", startTick: 480 },
    { id: "inside", startTick: 750, velocity: 60 }, { id: "at-end", startTick: 960, velocity: 70 }];
  assert.deepEqual(resolveDraftVelocityScope(notes, 480, 960, 96), [
    { noteId: "at-start", startTick: 480, before: null, effectiveVelocity: 96 },
    { noteId: "inside", startTick: 750, before: 60, effectiveVelocity: 60 },
  ]);
  assert.deepEqual(resolveDraftVelocityScope(notes, 480, 960, 96, ["inside", "at-end"]).map(note => note.noteId), ["inside"]);
  assert.deepEqual(resolveDraftVelocityScope(notes, 480, 960, 96, []), []);
  assert.throws(() => resolveDraftVelocityScope(notes, 480, 960, 96, ["other-take"]),
    error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
});

test("velocity target ranges resolve Chord and Section IDs before selecting note onsets", () => {
  const { source } = JSON.parse(readFileSync(new URL("../../fixtures/tool-velocity-core-cases.json", import.meta.url)));
  const score = JSON.parse(source);
  score.harmony.chords = [{ id: "chord.1", label: "C", start: 240, duration: 720 }];
  const bytes = () => Buffer.from(JSON.stringify(score));
  assert.deepEqual(resolveDraftVelocityTargetRange(bytes(), 100000, "section", "lite.section.1"), { startTick: 0, endTick: 3840 });
  const range = resolveDraftVelocityTargetRange(bytes(), 100000, "chord", "chord.1", { startTick: 480, endTick: 800 });
  assert.deepEqual(range, { startTick: 480, endTick: 800 });
  const notes = score.tracks[0].clips[0].notes.map(note => ({ ...note, startTick: note.start }));
  assert.deepEqual(resolveDraftVelocityScope(notes, range.startTick, range.endTick, 96), []);
  assert.equal(resolveDraftVelocityTargetRange(bytes(), 100000, "chord", "chord.1", { startTick: 960, endTick: 1200 }), null);
  score.version = "6.0.0";
  assert.deepEqual(resolveDraftVelocityTargetRange(bytes(), 100000, "chord", "chord.1", { startTick: 480, endTick: 800 }), range);
  assert.deepEqual(resolveDraftVelocityTargetRange(bytes(), 100000, "section", "lite.section.1"), { startTick: 0, endTick: 3840 });
  score.harmony.chords.push({ ...score.harmony.chords[0] });
  assert.throws(() => resolveDraftVelocityTargetRange(bytes(), 100000, "chord", "chord.1"),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
});

test("adopted Take ownership partitions edit ranges without filling gaps", () => {
  const first = { trackId: "t", clipId: "c1", takeId: "a", startTick: 0, endTick: 480 };
  const second = { trackId: "t", clipId: "c2", takeId: "b", startTick: 480, endTick: 960 };
  const spans = resolveDraftVelocityOwnerSpans(240, 720, [second, first]);
  assert.deepEqual(spans, [{ ...first, startTick: 240 }, { ...second, endTick: 720 }]);
  const notes = [{ id: "boundary", startTick: 480 }];
  assert.deepEqual(spans.map(span => resolveDraftVelocityScope(notes, span.startTick, span.endTick, 96).length), [0, 1]);
  const firstSource = { ...first, notes: [{ id: "boundary", startTick: 300, velocity: 60 }] };
  const secondSource = { ...second, notes, selectedNoteIds: ["boundary"] };
  const resolved = resolveDraftVelocityOwnerNotes(240, 720, [second, first], [secondSource, firstSource], 96);
  assert.deepEqual(resolved.map(row => [row.clipId, row.takeId, row.notes[0].before]), [["c1", "a", 60], ["c2", "b", null]]);
  const targets = [{ ...first, targetTrackId: "t", targetClipId: "c1" },
    { ...second, targetTrackId: "t", targetClipId: "c2" }];
  const proposals = [{ ...first, change: { noteId: "boundary", before: 60, after: 70 } },
    { ...second, change: { noteId: "boundary", before: null, after: 80 } }];
  assert.deepEqual(planDraftVelocityClipEdits(resolved, targets, proposals).map(edit => [edit.clipId, edit.changes[0].after]),
    [["c1", 70], ["c2", 80]]);
  assert.throws(() => planDraftVelocityClipEdits(resolved, [targets[0]], proposals),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  assert.throws(() => planDraftVelocityClipEdits(resolved, [targets[0], { ...targets[1], targetClipId: "c1" }], proposals),
    error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  assert.throws(() => resolveDraftVelocityOwnerNotes(240, 720, [first, second], [firstSource], 96),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  assert.throws(() => resolveDraftVelocityOwnerNotes(240, 720, [first, second], [firstSource, firstSource], 96),
    error => error.diagnostic.code === "SDK.INVALID_STRUCTURE");
  assert.throws(() => resolveDraftVelocityOwnerSpans(240, 720, [first, { ...second, startTick: 481 }]),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  assert.throws(() => resolveDraftVelocityOwnerSpans(240, 720, [first, { ...second, startTick: 479 }]),
    error => error.diagnostic.code === "SDK.INVALID_STRUCTURE");
});
const mockComponent = descriptor => ({
  queryInterface: id => id === draftVst3ToolDiscoveryId ? descriptor : null,
});

test("independent mock host discovers tools by IID and filters operation scope and requirements", () => {
  const offer = { revisions: [1, 3], operations: [velocity, scale] };
  const discovered = mockComponent(offer).queryInterface(draftVst3ToolDiscoveryId);
  const features = new Set(["edit-transaction"]);
  assert.deepEqual(negotiateDraftTool(host, discovered, "note-selection", features),
    { revision: 1, operations: ["edit-note-velocity"] });
  assert.deepEqual(negotiateDraftTool(host, discovered, "harmony-range", features),
    { revision: 1, operations: ["edit-scale"] });
  assert.equal(negotiateDraftTool(host, discovered, "note-selection", new Set()), null);
  assert.equal(negotiateDraftTool(host, discovered, "track-event-stream", features), null);
  assert.equal(negotiateDraftTool(host, { ...discovered, revisions: [3] }, "note-selection", features), null);
  assert.equal(mockComponent(null).queryInterface(draftVst3ToolDiscoveryId), null);
});

test("independent mock host stages scoped velocity edits and commits one Undo step", () => {
  const take = { trackId: "track", clipId: "clip", takeId: "take", notes: [
    { id: "n1", velocity: 60, velocityDeviation: 5, pitch: 64 },
    { id: "n2", pitch: 65 },
    { id: "unselected", velocity: 55, pitch: 66 },
  ] };
  const host = new DraftVelocityHost(take);
  const other = new DraftVelocityHost(take);
  const code = name => error => error.diagnostic?.code === name;
  const scope = host.select(["n1", "n2"]);
  const changes = [{ noteId: "n1", before: 60, after: 70 }, { noteId: "n2", before: null, after: 50 }];
  assert.throws(() => other.stage(scope, changes), code("SDK.INVALID_ARGUMENT"));
  assert.throws(() => host.stage(scope, [changes[0], { noteId: "unselected", before: 55, after: 56 }]),
    code("SDK.INVALID_ARGUMENT"));
  assert.throws(() => host.stage(scope, [{ noteId: "n1", before: 60, after: 125 }]), code("SDK.INVALID_STRUCTURE"));
  const encode = value => Buffer.from(JSON.stringify(value));
  assert.throws(() => parseDraftVelocityChanges(encode([changes[0], changes[0]])), code("SDK.INVALID_STRUCTURE"));
  const noChanges = parseDraftVelocityChanges(encode([]));
  assert.deepEqual(noChanges, []);
  assert.throws(() => host.stage(scope, noChanges), code("SDK.INVALID_ARGUMENT"));
  assert.throws(() => parseDraftVelocityChanges(encode([{ ...changes[0], revision: 0 }])), code("SDK.INVALID_STRUCTURE"));
  const pending = host.stage(scope, parseDraftVelocityChanges(encode(changes)));
  const competing = host.stage(scope, changes);
  const discarded = host.stage(scope, changes);
  assert.equal(host.discard(discarded), true);
  assert.throws(() => host.commit(discarded), code("SDK.INVALID_ARGUMENT"));
  assert.deepEqual(host.snapshot(), { revision: 0, take });
  assert.throws(() => other.commit(pending), code("SDK.INVALID_ARGUMENT"));
  const saved = host.commit(pending);
  assert.deepEqual(saved.take.notes, [{ ...take.notes[0], velocity: 70 }, { ...take.notes[1], velocity: 50 }, take.notes[2]]);
  assert.throws(() => host.commit(pending), code("SDK.INVALID_ARGUMENT"));
  assert.throws(() => host.commit(competing), code("SDK.STALE_ARTIFACT"));
  assert.deepEqual(host.undo(), { revision: 2, take });
  assert.throws(() => host.stage(scope, changes), code("SDK.STALE_ARTIFACT"));
  assert.deepEqual(other.snapshot(), { revision: 0, take });
});

test("standalone Core saves and reopens scoped velocity changes without rewriting unrelated tokens", async () => {
  const { source: input, expected, selection, target, changes, extensionMember } =
    JSON.parse(readFileSync(new URL("../../fixtures/tool-velocity-core-cases.json", import.meta.url)));
  const result = writeDraftCoreNoteVelocities(Buffer.from(input), 100000, target, selection, changes);
  assert.equal(Buffer.from(result.original.copyBytes()).toString(), input);
  assert.equal(Buffer.from(result.output.copyBytes()).toString(), expected);
  const draft = input.replace('"version": "5.4.0"', '"version": "6.0.0-draft.1"');
  const candidate = input.replace('"version": "5.4.0"', '"version": "6.0.0"');
  for (const [version, source] of [["6.0.0-draft.1", draft], ["6.0.0", candidate]]) {
    const edited = writeDraftCoreNoteVelocities(Buffer.from(source), 100000, target, selection, changes);
    assert.equal(edited.inspection.version, version);
    assert.equal(Buffer.from(edited.output.copyBytes()).toString(), expected.replace('"version": "5.4.0"', `"version": "${version}"`));
    assert.throws(() => writeDraftCoreNoteVelocities(edited.output.copyBytes(), 100000, target, selection, changes),
      error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  }
  const { migrateCoreToNativeDraft, projectDraftCoreToBaseline } = sdk;
  const withExtension = text => text.replace("{\n", "{\n" + extensionMember);
  for (const versionSource of [input, draft, candidate]) {
    const dependent = withExtension(versionSource).replace('"unverified"', '"current"').replace('"none"', '"document"');
    assert.throws(() => writeDraftCoreNoteVelocities(Buffer.from(dependent), 100000, target, selection, changes),
      error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && error.pointer === "/extensions/org.example.annotation");
  }
  const dependentOn = (text, type, id) => withExtension(text).replace('"unverified"', '"current"')
    .replace('"scope": "none"', `"scope": "objects", "refs": ${JSON.stringify([{ type, id }])}`);
  for (const [type, id] of [["note", "n1"], ["clip", target.clipId], ["track", target.trackId], ["note", "missing"], ["section", "missing"]]) {
    assert.throws(() => writeDraftCoreNoteVelocities(Buffer.from(dependentOn(input, type, id)), 100000, target, selection, changes),
      error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && error.pointer === "/extensions/org.example.annotation");
  }
  const independent = writeDraftCoreNoteVelocities(Buffer.from(dependentOn(input, "note", "untouched")), 100000, target, selection, changes);
  assert.equal(Buffer.from(independent.output.copyBytes()).toString(), dependentOn(expected, "note", "untouched"));
  const section = writeDraftCoreNoteVelocities(Buffer.from(dependentOn(input, "section", "lite.section.1")), 100000, target, selection, changes);
  assert.equal(Buffer.from(section.output.copyBytes()).toString(), dependentOn(expected, "section", "lite.section.1"));
  const withChord = text => text.replace('"chords": []', '"chords": [{"id":"c1","start":0,"duration":960,"label":"C"}]');
  const chord = writeDraftCoreNoteVelocities(Buffer.from(dependentOn(withChord(input), "chord", "c1")), 100000, target, selection, changes);
  assert.equal(Buffer.from(chord.output.copyBytes()).toString(), dependentOn(withChord(expected), "chord", "c1"));
  const migrated = await migrateCoreToNativeDraft(Buffer.from(withExtension(input)), 100000);
  const edited = writeDraftCoreNoteVelocities(migrated.output.copyBytes(), 100000, target, selection, changes);
  const projected = await projectDraftCoreToBaseline(edited.output.copyBytes(), 100000);
  assert.equal(Buffer.from(projected.output.copyBytes()).toString(), withExtension(expected));
  const directory = await mkdtemp(join(tmpdir(), "ostf-tool-core-"));
  try {
    const path = join(directory, "edited.ostf");
    await writeFile(path, result.output.copyBytes(), { flag: "wx" });
    const reopened = inspectCore(await readFile(path), 100000);
    assert.equal(Buffer.from(reopened.original.copyBytes()).toString(), expected);
  } finally {
    await rm(join(directory, "edited.ostf"), { force: true });
    await rmdir(directory);
  }
  assert.throws(() => writeDraftCoreNoteVelocities(result.output.copyBytes(), 100000, target, selection, changes),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
});

test("velocity batch validates distinct Clip edits against one Core identity", async () => {
  const fixture = JSON.parse(readFileSync(new URL("../../fixtures/tool-velocity-core-cases.json", import.meta.url)));
  const comp = JSON.parse(readFileSync(new URL("../../fixtures/tool-adopted-velocity-cases.json", import.meta.url)));
  const score = JSON.parse(fixture.source);
  const track = score.tracks[0];
  const other = structuredClone(track.clips[0]);
  other.id = "other";
  other.start = 480;
  other.duration -= 480;
  other.notes.forEach(note => { note.id += ".other"; });
  track.clips.push(other);
  const source = Buffer.from(JSON.stringify(score));
  const identity = await ByteSequence.capture(source, 100000).identify();
  const { startTick, endTick } = resolveDraftVelocityTargetRange(source, 100000, "section", comp.sectionId, comp);
  const spans = resolveDraftVelocityCompSpans(comp.trackId, comp.compRegions, startTick, endTick);
  const adopted = structuredClone(score);
  const clipList = adopted.tracks[0].clips;
  clipList.forEach(clip => { clip.enabled = false; });
  clipList.push({ id: "output", start: 0, duration: 3840, enabled: true,
    notes: [{ ...clipList[0].notes[0], id: "output.note" }] });
  const regions = comp.compRegions.map((region, index) => ({ ...region, clipId: comp.destinations[index] }));
  adopted.takeGroups = [{ id: "group", trackId: track.id, startTick: 0, durationTicks: 3840, activeCompId: "selected",
    takes: regions.map(region => ({ id: region.takeId, clipIds: [region.clipId] })),
    comps: [{ id: "selected", outputClipIds: ["output"], noteBoundary: "truncate",
      noteLinks: [{ sourceNoteId: "n1", outputNoteId: "output.note" }], compRegions: [
      ...regions, { id: "rest", kind: "silence", startTick: 960, durationTicks: 2880 },
    ] }] }];
  const adoptedBytes = () => Buffer.from(JSON.stringify(adopted));
  assert.deepEqual(resolveDraftCoreVelocityCompSpans(adoptedBytes(), 100000, 10000, "group", "selected", startTick, endTick),
    spans.map((span, index) => ({ ...span, clipId: comp.destinations[index] })));
  const otherOutput = { ...clipList[2], id: "preview-output", enabled: false,
    notes: [{ ...clipList[2].notes[0], id: "preview.note" }] };
  clipList.push(otherOutput);
  const selectedComp = adopted.takeGroups[0].comps[0];
  adopted.takeGroups[0].comps.push({ ...selectedComp, id: "preview", outputClipIds: [otherOutput.id],
    noteLinks: [{ sourceNoteId: "n1", outputNoteId: "preview.note" }],
    compRegions: selectedComp.compRegions.map(region => ({ ...region, id: `preview.${region.id}` })) });
  const beforePreview = adoptedBytes();
  const previewIdentity = await ByteSequence.capture(beforePreview, 100000).identify();

  const extensionFor = id => ({
    "org.example.annotation": { version: "1", status: "current", dependencies: { scope: "objects", refs: [{ type: "note", id }] },
      data: { provenance: "Comp test" } },
  });
  const dependentPreview = ByteSequence.capture(Buffer.from(JSON.stringify({ ...adopted, extensions: extensionFor("preview.note") })), 100000);
  await assert.rejects(writeDraftCoreCompOutputVelocities(dependentPreview.copyBytes(), await dependentPreview.identify(),
    100000, 10000, "group", "preview", ["preview.note"], [{ noteId: "preview.note", before: 60, after: 74 }]),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && error.pointer === "/extensions/org.example.annotation");
  const independentPreview = ByteSequence.capture(Buffer.from(JSON.stringify({ ...adopted, extensions: extensionFor("n1") })), 100000);
  const independent = await writeDraftCoreCompOutputVelocities(independentPreview.copyBytes(), await independentPreview.identify(),
    100000, 10000, "group", "preview", ["preview.note"], [{ noteId: "preview.note", before: 60, after: 74 }]);

  const writtenPreview = await writeDraftCoreCompOutputVelocities(beforePreview, previewIdentity, 100000, 10000,
    "group", "preview", ["preview.note"], [{ noteId: "preview.note", before: 60, after: 74 }]);
  const expectedPreview = structuredClone(adopted);
  expectedPreview.tracks[0].clips.at(-1).notes[0].velocity = 74;
  assert.equal(Buffer.from(writtenPreview.output.copyBytes()).toString(), JSON.stringify(expectedPreview));
  assert.equal(Buffer.from(independent.output.copyBytes()).toString(), JSON.stringify({ ...expectedPreview, extensions: extensionFor("n1") }));
  assert.equal(resolveDraftCoreCompOutputNotes(writtenPreview.output.copyBytes(), 100000, 10000, "group", "preview", ["preview.note"])[0].before, 74);
  await assert.rejects(writeDraftCoreCompOutputVelocities(beforePreview, previewIdentity, 100000, 10000,
    "group", "preview", ["preview.note"], [{ noteId: "output.note", before: 60, after: 74 }]),
    error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  const previewLimits = { maxArchiveBytes: 100000, maxExpandedBytes: 100000, maxMembers: 16 };
  const previewBytes = value => ByteSequence.capture(Buffer.from(value), 100000);
  const productionText = JSON.stringify({ profile: "OSTF-Production-Session", profileVersion: "0.7.0",
    score: { formatVersion: "5.4.0", sha256: previewIdentity.sha256 },
    channels: [{ id: "master", kind: "master", audioChannels: 2, gainDb: 0, pan: 0, mute: false, solo: false,
      soloSafe: false, deviceIds: [] }] });
  const production = previewBytes(productionText);
  const previewManifest = { packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "preview", title: "Preview",
    score: { path: "score.ostf", format: "OSTF", version: "5.4.0", sha256: previewIdentity.sha256 },
    documents: [{ id: "production", path: "production.json", role: "productionSession", family: "OSTF-Production-Session",
      version: "0.7.0", sha256: (await production.identify()).sha256 }], assets: [], bindings: [] };
  const previewArchive = writeStoredOstfp("score.ostf", previewBytes("application/vnd.ostf-project+zip"),
    previewBytes(JSON.stringify(previewManifest)), previewBytes(beforePreview), [["production.json", production]], previewLimits);
  const editsPreview = [{ noteId: "preview.note", before: 60, after: 74 }];
  const previewArchiveIdentity = await previewArchive.identify();
  const savedPreview = await writeOstfpCompOutputVelocities(previewArchive.copyBytes(), previewArchiveIdentity,
    previewLimits, 10000, "group", "preview", ["preview.note"], editsPreview);
  const compSelection = ["preview.note"];
  const compChanges = structuredClone(editsPreview);
  const pendingComp = writeOstfpCompOutputVelocities(previewArchive.copyBytes(), previewArchiveIdentity,
    { ...previewLimits }, 10000, "group", "preview", compSelection, compChanges);
  compChanges[0].after = 81;
  compSelection.push("n2");
  assert.deepEqual((await pendingComp).copyBytes(), savedPreview.copyBytes());
  const reopenedPackage = await inspectOstfp(savedPreview.copyBytes(), previewLimits);
  assert.deepEqual(reopenedPackage.score.original.copyBytes(), writtenPreview.output.copyBytes());
  assert.equal(Buffer.from(reopenedPackage.readMember("production.json").copyBytes()).toString(),
    productionText.replace(previewIdentity.sha256, (await reopenedPackage.score.original.identify()).sha256));
  await assert.rejects(writeOstfpCompOutputVelocities(savedPreview.copyBytes(), previewArchiveIdentity,
    previewLimits, 10000, "group", "preview", ["preview.note"], editsPreview), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const previewDraft = await sdk.migrateOstfpToNativeDraft(previewArchive.copyBytes(), previewLimits);
  const { output: previewCandidate } = await sdk.migrateDraftOstfpToCandidate(previewDraft.output.copyBytes(), previewLimits);
  const previewCandidateIdentity = await previewCandidate.identify();
  const savedPreviewCandidate = await writeOstfpCompOutputVelocities(previewCandidate.copyBytes(), previewCandidateIdentity,
    previewLimits, 10000, "group", "preview", ["preview.note"], editsPreview, { candidate: true });
  const reopenedPreviewCandidate = await sdk.inspectNativeOstfpCandidate(savedPreviewCandidate.copyBytes(), previewLimits);
  assert.equal(resolveDraftCoreCompOutputNotes(reopenedPreviewCandidate.score.original.copyBytes(), 100000, 10000, "group", "preview", ["preview.note"])[0].before, 74);
  await assert.rejects(writeOstfpCompOutputVelocities(previewCandidate.copyBytes(), previewCandidateIdentity,
    previewLimits, 10000, "group", "preview", ["n2"], [{ noteId: "n2", before: 60, after: 74 }], { candidate: true }),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  adopted.version = "5.2.0";
  assert.deepEqual(resolveDraftCoreVelocityCompSpans(adoptedBytes(), 100000, 10000, "group", "selected", startTick, endTick),
    spans.map((span, index) => ({ ...span, clipId: comp.destinations[index] })));
  const selected = adopted.takeGroups[0].comps[0];
  assert.deepEqual(inspectDraftCoreCompNoteLinks(adoptedBytes(), 100000, 10000, "group", "selected").noteLinks, selected.noteLinks);
  assert.deepEqual(resolveDraftCoreCompOutputNotes(adoptedBytes(), 100000, 10000, "group", "selected", ["output.note"]),
    [{ trackId: track.id, clipId: "output", noteId: "output.note", before: 60 }]);
  assert.throws(() => resolveDraftCoreCompOutputNotes(adoptedBytes(), 100000, 10000, "group", "selected", ["n1"]),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  selected.noteLinks[0].outputNoteId = "missing";
  assert.throws(() => inspectDraftCoreCompNoteLinks(adoptedBytes(), 100000, 10000, "group", "selected"),
    error => error.diagnostic.code === "SDK.INVALID_STRUCTURE" && error.message.includes("unresolved-comp-note-link"));
  selected.noteLinks[0].outputNoteId = "output.note";
  adopted.takeGroups[0].comps[0].compRegions[0].clipId = "unknown";
  assert.throws(() => resolveDraftCoreVelocityCompSpans(adoptedBytes(), 100000, 10000, "group", "selected", startTick, endTick),
    error => error.diagnostic.code === "SDK.INVALID_STRUCTURE" && error.message.includes("unresolved-comp-source"));
  assert.throws(() => resolveDraftVelocityCompSpans(comp.trackId,
    [comp.compRegions[0], { kind: "silence", startTick: 480, durationTicks: 480 }], startTick, endTick),
    error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  const owners = spans.map((span, index) => ({ ...span, selectedNoteIds: [comp.noteIds[index]],
    notes: track.clips[index].notes.map(note => ({ ...note, startTick: track.clips[index].start + note.start })) }));
  const candidates = resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, comp.defaultVelocity);
  assert.deepEqual(candidates.map(span => span.notes.map(note => note.startTick)), [[320], [800]]);
  const targets = spans.map((span, index) => ({ ...span, targetTrackId: track.id, targetClipId: comp.destinations[index] }));
  const proposals = candidates.map((span, index) => ({ ...span,
    change: { noteId: span.notes[0].noteId, before: span.notes[0].before, after: comp.after[index] } }));
  const edits = planDraftVelocityClipEdits(candidates, targets, proposals);
  const batch = await writeDraftCoreVelocityBatch(source, identity, 100000, edits);
  const coreSelection = structuredClone(edits);
  const pendingCoreBatch = writeDraftCoreVelocityBatch(source, identity, 100000, coreSelection);
  coreSelection[0].changes[0].after = 83;
  coreSelection[1].selectedNoteIds.length = 0;
  assert.deepEqual((await pendingCoreBatch).output.copyBytes(), batch.output.copyBytes());
  const mutableIdentity = { ...identity, sha256: "0".repeat(64) };
  const pendingStaleCore = writeDraftCoreVelocityBatch(source, mutableIdentity, 100000, edits);
  mutableIdentity.sha256 = identity.sha256;
  await assert.rejects(pendingStaleCore, error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const changed = JSON.parse(Buffer.from(batch.output.copyBytes()));
  assert.deepEqual(changed.tracks[0].clips.map(clip => clip.notes[0].velocity), comp.after);
  assert.deepEqual(changed.tracks[0].clips.map(clip => clip.notes.slice(1)), track.clips.map(clip => clip.notes.slice(1)));
  await assert.rejects(writeDraftCoreVelocityBatch(source, identity, 100000, [edits[0], edits[0]]),
    error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  await assert.rejects(writeDraftCoreVelocityBatch(batch.output.copyBytes(), identity, 100000, edits),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const stale = { ...edits[1], changes: [{ ...edits[1].changes[0], before: 61 }] };
  await assert.rejects(writeDraftCoreVelocityBatch(source, identity, 100000, [edits[0], stale]),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  assert.deepEqual(Buffer.from(batch.original.copyBytes()), source);
  const limits = { maxArchiveBytes: 100000, maxExpandedBytes: 100000, maxMembers: 16 };
  const wrap = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
  const asset = wrap("local attachment");
  const assetIdentity = await asset.identify();
  const manifest = { packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "batch", title: "Batch",
    score: { path: "score.ostf", format: "OSTF", version: "5.4.0", sha256: identity.sha256 },
    documents: [], assets: [{ id: "local", path: "local.bin", purpose: "other", mediaType: "application/octet-stream",
      sha256: assetIdentity.sha256, sizeBytes: assetIdentity.byteLength }], bindings: [] };
  const archive = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(manifest)),
    wrap(source), [["local.bin", asset]], limits);
  const archiveIdentity = await archive.identify();
  const saved = await writeOstfpVelocityBatch(archive.copyBytes(), archiveIdentity, limits, edits);
  const packageEdits = structuredClone(edits);
  const batchLimits = { ...limits };
  const pendingBatch = writeOstfpVelocityBatch(archive.copyBytes(), archiveIdentity, batchLimits, packageEdits);
  packageEdits[0].changes[0].after = 84;
  packageEdits.splice(1);
  batchLimits.maxExpandedBytes = 0;
  assert.deepEqual((await pendingBatch).copyBytes(), saved.copyBytes());
  const reopened = await inspectOstfp(saved.copyBytes(), limits);
  assert.deepEqual(reopened.score.original.copyBytes(), batch.output.copyBytes());
  assert.deepEqual(reopened.readMember("local.bin").copyBytes(), asset.copyBytes());
  await assert.rejects(writeOstfpVelocityBatch(saved.copyBytes(), archiveIdentity, limits, edits),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  await assert.rejects(writeOstfpVelocityBatch(archive.copyBytes(), archiveIdentity, limits, [edits[0], stale]),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");

  const draft = await sdk.migrateOstfpToNativeDraft(archive.copyBytes(), limits);
  const { output: candidate } = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  const candidateIdentity = await candidate.identify();
  const before = await sdk.inspectNativeOstfpCandidate(candidate.copyBytes(), limits);
  const scoreIdentity = await before.score.original.identify();
  const expectedCandidate = await writeDraftCoreVelocityBatch(before.score.original.copyBytes(), scoreIdentity, limits.maxExpandedBytes, edits);
  const savedCandidate = await writeOstfpVelocityBatch(candidate.copyBytes(), candidateIdentity, limits, edits, { candidate: true });
  const after = await sdk.inspectNativeOstfpCandidate(savedCandidate.copyBytes(), limits);
  assert.deepEqual(after.score.original.copyBytes(), expectedCandidate.output.copyBytes());
  for (const path of before.memberPaths) {
    if (path !== before.scorePath && path !== "manifest.json") {
      assert.deepEqual(after.readMember(path).copyBytes(), before.readMember(path).copyBytes());
    }
  }
  await assert.rejects(writeOstfpVelocityBatch(candidate.copyBytes(), candidateIdentity, limits, [edits[0], stale], { candidate: true }),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  await assert.rejects(writeOstfpVelocityBatch(savedCandidate.copyBytes(), candidateIdentity, limits, edits, { candidate: true }),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");

  const extended = wrap(JSON.stringify({ ...score, extensions: {
    "org.example.annotation": { version: "1", status: "current", data: {}, dependencies: {
      scope: "objects", refs: [{ type: "note", id: edits[1].changes[0].noteId }],
    } },
  } }));
  const extendedIdentity = await extended.identify();
  const allowed = await writeDraftCoreVelocityBatch(extended.copyBytes(), extendedIdentity, 100000, [edits[0]]);
  assert.deepEqual(JSON.parse(Buffer.from(allowed.output.copyBytes())).tracks[0].clips.map(clip => clip.notes[0].velocity),
    [comp.after[0], track.clips[1].notes[0].velocity]);
  const requiresReview = error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && error.pointer === "/extensions/org.example.annotation";
  await assert.rejects(writeDraftCoreVelocityBatch(extended.copyBytes(), extendedIdentity, 100000, edits), requiresReview);
  const extendedManifest = { ...manifest, score: { ...manifest.score, sha256: extendedIdentity.sha256 } };
  const extendedArchive = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify(extendedManifest)), extended, [["local.bin", asset]], limits);
  const packageBytes = extendedArchive.copyBytes();
  await assert.rejects(writeOstfpVelocityBatch(packageBytes, await extendedArchive.identify(), limits, edits), requiresReview);
  assert.deepEqual(packageBytes, extendedArchive.copyBytes());
  const rejectedSource = await inspectOstfp(packageBytes, limits);
  assert.deepEqual(rejectedSource.score.original.copyBytes(), extended.copyBytes());
  assert.deepEqual(rejectedSource.readMember("local.bin").copyBytes(), asset.copyBytes());

});

test("OSTFP scoped tool edits round-trip with Score pins and unrelated asset bytes", async () => {
  const { readDraftScaleContext } = sdk;
  const { source, expected, selection, target, changes, extensionMember } =
    JSON.parse(readFileSync(new URL("../../fixtures/tool-velocity-core-cases.json", import.meta.url)));
  const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 32 };
  const wrap = value => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
  const authoredChord = { id: "host-chord", start: 240, duration: 480, label: "G", root: { step: "G", alter: 0 }, intervals: [0, 4, 7] };
  const withHostChord = text => text.replace('"chords": []', `"chords": [${JSON.stringify(authoredChord)}]`);
  const score = wrap(withHostChord(source));
  const asset = wrap("attachment bytes");
  const manifest = { packageFormat: "OSTFP", packageVersion: "1.4.0", projectId: "velocity", title: "Velocity",
    score: { path: "score.ostf", format: "OSTF", version: "5.4.0", sha256: (await score.identify()).sha256 },
    documents: [], assets: [{ id: "asset", path: "asset.bin", purpose: "other", mediaType: "application/octet-stream",
      sha256: (await asset.identify()).sha256, sizeBytes: asset.byteLength }], bindings: [] };
  const archive = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(manifest)), score,
    [["asset.bin", asset]], limits);
  const identity = await archive.identify();
  const splitProposal = Buffer.from(JSON.stringify([{ noteId: "n2", strokes: [
    { startTick: 800, endTick: 900, velocity: 70 }, { startTick: 920, endTick: 1040, velocity: 80 },
  ] }]));
  const split = await writeOstfpNoteSplits(archive.copyBytes(), identity, limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  const splitPackage = await inspectOstfp(split.copyBytes(), limits);
  const directSplit = await writeDraftCoreNoteSplits(score.copyBytes(), await score.identify(), limits.maxExpandedBytes,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  assert.deepEqual(splitPackage.score.original.copyBytes(), directSplit.output.copyBytes());
  const splitExtension = id => extensionMember.replace('"unverified"', '"current"')
    .replace('"scope": "none"', `"scope": "objects", "refs": [{"type":"note","id":"${id}"}]`);
  const splitWithExtension = async id => {
    const input = wrap(withHostChord(source).replace("{\n", "{\n" + splitExtension(id)));
    return writeDraftCoreNoteSplits(input.copyBytes(), await input.identify(), limits.maxExpandedBytes,
      target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  };
  await assert.rejects(splitWithExtension("n2"),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && error.pointer === "/extensions/org.example.annotation");
  const retainedExtension = await splitWithExtension("untouched");
  assert.equal(Buffer.from(retainedExtension.output.copyBytes()).toString(),
    Buffer.from(directSplit.output.copyBytes()).toString().replace("{\n", "{\n" + splitExtension("untouched")));

  const splitPackageWithExtension = async id => {
    const input = wrap(withHostChord(source).replace("{\n", "{\n" + splitExtension(id)));
    const declared = { ...manifest, score: { ...manifest.score, sha256: (await input.identify()).sha256 } };
    const extendedArchive = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"),
      wrap(JSON.stringify(declared)), input, [["asset.bin", asset]], limits);
    return writeOstfpNoteSplits(extendedArchive.copyBytes(), await extendedArchive.identify(), limits,
      target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  };
  await assert.rejects(splitPackageWithExtension("n2"),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && error.pointer === "/extensions/org.example.annotation");
  const reopenedExtension = await inspectOstfp((await splitPackageWithExtension("untouched")).copyBytes(), limits);
  assert.deepEqual(reopenedExtension.score.original.copyBytes(), retainedExtension.output.copyBytes());
  assert.deepEqual(reopenedExtension.readMember("asset.bin").copyBytes(), asset.copyBytes());

  assert.deepEqual(splitPackage.readMember("asset.bin").copyBytes(), asset.copyBytes());
  const noteProposal = Buffer.from(splitProposal);
  const noteSelection = ["n2"];
  const newIds = ["n2.split"];
  const splitLimits = { ...limits };
  const pendingSplit = writeOstfpNoteSplits(archive.copyBytes(), identity, splitLimits,
    target.trackId, target.clipId, noteSelection, noteProposal, newIds);
  noteProposal.fill(0);
  noteSelection[0] = "n1";
  newIds[0] = "later.split";
  splitLimits.maxExpandedBytes = 0;
  assert.deepEqual((await pendingSplit).copyBytes(), split.copyBytes());
  await assert.rejects(writeOstfpNoteSplits(split.copyBytes(), identity, limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const hostProject = await inspectOstfp(archive.copyBytes(), limits);
  const context = readDraftScaleContext(hostProject.score.original.copyBytes(), limits.maxExpandedBytes, 480, 960);
  assert.deepEqual(context.chords, [authoredChord]);
  const scale = { id: "scale.1", start: 480, duration: 480, tonic: context.chords[0].root, intervals: [0, 2, 4, 7, 9] };
  const wire = Buffer.from(JSON.stringify([scale]));
  const staged = stageDraftScaleAdditions(wire, 480, 960, 1, 1, context.scales);
  const proposal = Buffer.from(JSON.stringify(staged));
  const scaled = await writeOstfpScaleAdditions(archive.copyBytes(), identity, limits, 480, 960, proposal);
  const scaleProposal = Buffer.from(proposal);
  const scaleLimits = { ...limits };
  const pendingScale = writeOstfpScaleAdditions(archive.copyBytes(), identity, scaleLimits, 480, 960, scaleProposal);
  scaleProposal.fill(0);
  scaleLimits.maxExpandedBytes = 0;
  assert.deepEqual((await pendingScale).copyBytes(), scaled.copyBytes());
  const scalePackage = await inspectOstfp(scaled.copyBytes(), limits);
  const reopenedContext = readDraftScaleContext(scalePackage.score.original.copyBytes(), limits.maxExpandedBytes, 480, 960);
  assert.deepEqual(reopenedContext.chords, [authoredChord]);
  assert.deepEqual(reopenedContext.scales, [scale]);
  assert.equal(Buffer.from(scalePackage.score.original.copyBytes()).toString(),
    Buffer.from(score.copyBytes()).toString().replace('"scales": []', `"scales": [${JSON.stringify(scale)}]`));
  assert.deepEqual(scalePackage.readMember("asset.bin").copyBytes(), asset.copyBytes());
  await assert.rejects(writeOstfpScaleAdditions(scaled.copyBytes(), identity, limits, 480, 960, proposal),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const edited = await writeOstfpNoteVelocities(archive.copyBytes(), identity, limits, target, selection, changes);
  const reopened = await inspectOstfp(edited.copyBytes(), limits);
  assert.equal(Buffer.from(reopened.score.original.copyBytes()).toString(), withHostChord(expected));
  assert.deepEqual(reopened.readMember("asset.bin").copyBytes(), asset.copyBytes());
  const pinned = JSON.parse(Buffer.from(reopened.readMember("manifest.json").copyBytes()));
  assert.equal(pinned.score.sha256, (await reopened.score.original.identify()).sha256);
  const mutableChanges = changes.map(change => ({ ...change }));
  const pendingEdit = writeOstfpNoteVelocities(archive.copyBytes(), identity, limits, target, selection, mutableChanges);
  mutableChanges[0].after = 80;
  assert.deepEqual((await pendingEdit).copyBytes(), edited.copyBytes());

  const mutableTarget = { ...target };
  const mutableSelection = [...selection];
  const mutableLimits = { ...limits };
  const pendingSelection = writeOstfpNoteVelocities(archive.copyBytes(), identity, mutableLimits,
    mutableTarget, mutableSelection, changes);
  mutableTarget.clipId = "another-clip";
  mutableSelection.length = 0;
  mutableLimits.maxExpandedBytes = 0;
  assert.deepEqual((await pendingSelection).copyBytes(), edited.copyBytes());

  const draft = await sdk.migrateOstfpToNativeDraft(archive.copyBytes(), limits);
  const { output: candidate } = await sdk.migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
  const candidateIdentity = await candidate.identify();
  const savedCandidate = await writeOstfpNoteVelocities(candidate.copyBytes(), candidateIdentity, limits, target, selection, changes, { candidate: true });
  const candidateBefore = await sdk.inspectNativeOstfpCandidate(candidate.copyBytes(), limits);
  const candidateAfter = await sdk.inspectNativeOstfpCandidate(savedCandidate.copyBytes(), limits);
  for (const path of candidateBefore.memberPaths) {
    if (path !== candidateBefore.scorePath && path !== "manifest.json") {
      assert.deepEqual(candidateAfter.readMember(path).copyBytes(), candidateBefore.readMember(path).copyBytes());
    }
  }
  assert.deepEqual(candidateAfter.score.original.copyBytes(), writeDraftCoreNoteVelocities(
    candidateBefore.score.original.copyBytes(), limits.maxExpandedBytes, target, selection, changes).output.copyBytes());
  await assert.rejects(writeOstfpNoteVelocities(savedCandidate.copyBytes(), candidateIdentity, limits, target, selection, changes, { candidate: true }),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const channel = { audioChannels: 2, gainDb: 0, pan: 0, mute: false, solo: false, soloSafe: false, deviceIds: [] };
  const productionText = JSON.stringify({ profile: "OSTF-Production-Session", profileVersion: "0.7.0",
    score: { formatVersion: "5.4.0", sha256: manifest.score.sha256 },
    channels: [{ ...channel, id: "channel", kind: "track", trackId: target.trackId, outputChannelId: "master",
      sends: [{ id: "send", targetChannelId: "bus", gainDb: -6, preFader: true, enabled: true }] },
      { ...channel, id: "bus", kind: "bus", outputChannelId: "master" },
      { ...channel, id: "master", kind: "master" }],
    notes: "Mixer settings", devices: [],
    assets: [{ id: "memo", purpose: "other", uri: "asset.bin", sha256: manifest.assets[0].sha256, byteLength: asset.byteLength }],
    automation: JSON.parse(readFileSync(new URL("../../fixtures/tool-mixer-automation.json", import.meta.url))) }, null, 2);
  const production = wrap(productionText);
  const productionBinding = { documentPath: "production.json", resourceKind: "productionAsset", resourceId: "memo", assetId: "asset" };
  const withRouting = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify({
    ...manifest, bindings: [productionBinding], documents: [{ id: "production", path: "production.json", role: "productionSession",
      family: "OSTF-Production-Session", version: "0.7.0", sha256: (await production.identify()).sha256 }],
  })), score, [["production.json", production], ["asset.bin", asset]], limits);
  const sharedRoot = JSON.parse(Buffer.from(score.copyBytes()).toString());
  sharedRoot.resources = [{ id: "memo", kind: "other", uri: "asset.bin", sha256: manifest.assets[0].sha256 }];
  const sharedScore = wrap(JSON.stringify(sharedRoot));
  const sharedScoreHash = (await sharedScore.identify()).sha256;
  const sharedProductionText = productionText.replace(manifest.score.sha256, sharedScoreHash);
  const sharedProduction = wrap(sharedProductionText);
  const sharedManifest = { ...manifest, score: { ...manifest.score, sha256: sharedScoreHash },
    bindings: [{ documentPath: "score.ostf", resourceKind: "coreResource", resourceId: "memo", assetId: "asset" }, productionBinding],
    documents: [{ id: "production", path: "production.json", role: "productionSession",
      family: "OSTF-Production-Session", version: "0.7.0", sha256: (await sharedProduction.identify()).sha256 }] };
  const sharedArchive = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(sharedManifest)),
    sharedScore, [["production.json", sharedProduction], ["asset.bin", asset]], limits);
  const savedShared = await writeOstfpScaleAdditions(sharedArchive.copyBytes(), await sharedArchive.identify(), limits, 480, 960, proposal);
  const reopenedShared = await inspectOstfp(savedShared.copyBytes(), limits);
  assert.deepEqual(reopenedShared.resolveResource("score.ostf", "coreResource", "memo").copyBytes(), asset.copyBytes());
  assert.deepEqual(reopenedShared.resolveResource("production.json", "productionAsset", "memo").copyBytes(), asset.copyBytes());
  assert.throws(() => reopenedShared.resolveResource("score.ostf", "productionAsset", "memo"), /No explicit package binding/u);
  const savedManifest = JSON.parse(Buffer.from(reopenedShared.readMember("manifest.json").copyBytes()));
  assert.deepEqual(savedManifest.assets, sharedManifest.assets);
  assert.deepEqual(savedManifest.bindings, sharedManifest.bindings);
  const savedProduction = reopenedShared.readMember("production.json");
  assert.equal(Buffer.from(savedProduction.copyBytes()).toString(),
    sharedProductionText.replace(sharedScoreHash, savedManifest.score.sha256));
  assert.equal(savedManifest.documents[0].sha256, (await savedProduction.identify()).sha256);
  const sharedResult = JSON.parse(Buffer.from(reopenedShared.score.original.copyBytes()));
  assert.deepEqual(sharedResult, { ...sharedRoot, harmony: { ...sharedRoot.harmony, scales: [scale] } });
  const { migrateOstfpToNativeDraft, projectDraftOstfpToBaseline, restoreDraftMigrationSource } = sdk;
  const migratedShared = await migrateOstfpToNativeDraft(savedShared.copyBytes(), limits);
  const projectedShared = await projectDraftOstfpToBaseline(migratedShared.output.copyBytes(), limits);
  const restoredShared = await restoreDraftMigrationSource(migratedShared.output.copyBytes(), limits, limits);
  assert.deepEqual(restoredShared.output.copyBytes(), savedShared.copyBytes());
  for (const project of [migratedShared.inspection, projectedShared.inspection]) {
    assert.deepEqual(project.resolveResource("score.ostf", "coreResource", "memo").copyBytes(), asset.copyBytes());
    assert.deepEqual(project.resolveResource("production.json", "productionAsset", "memo").copyBytes(), asset.copyBytes());
  }
  const routedSplit = await writeOstfpNoteSplits(withRouting.copyBytes(), await withRouting.identify(), limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  const reopenedSplit = await inspectOstfp(routedSplit.copyBytes(), limits);
  assert.deepEqual(reopenedSplit.score.original.copyBytes(), directSplit.output.copyBytes());
  assert.deepEqual(reopenedSplit.readMember("asset.bin").copyBytes(), asset.copyBytes());
  assert.deepEqual(reopenedSplit.resolveResource("production.json", "productionAsset", "memo").copyBytes(), asset.copyBytes());
  const originalRouting = await inspectOstfp(withRouting.copyBytes(), limits);

  const combinedExtension = extensionMember.replace('"unverified"', '"current"').replace('"scope": "none"',
    `"scope": "objects", "refs": ${JSON.stringify([
      { type: "note", id: "untouched" }, { type: "section", id: "lite.section.1" }, { type: "chord", id: "host-chord" },
    ])}`);
  const extensionScore = wrap(withHostChord(source).replace("{\n", "{\n" + combinedExtension));
  const extensionScoreHash = (await extensionScore.identify()).sha256;
  const extensionProduction = wrap(productionText.replace(manifest.score.sha256, extensionScoreHash));
  const extensionManifest = JSON.parse(Buffer.from(originalRouting.readMember("manifest.json").copyBytes()));
  extensionManifest.score.sha256 = extensionScoreHash;
  extensionManifest.documents[0].sha256 = (await extensionProduction.identify()).sha256;
  const combined = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify(extensionManifest)), extensionScore, [["production.json", extensionProduction], ["asset.bin", asset]], limits);
  const combinedOutput = await writeOstfpNoteSplits(combined.copyBytes(), await combined.identify(), limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  const combinedProject = await inspectOstfp(combinedOutput.copyBytes(), limits);
  assert.equal(Buffer.from(combinedProject.score.original.copyBytes()).toString(),
    Buffer.from(directSplit.output.copyBytes()).toString().replace("{\n", "{\n" + combinedExtension));
  const combinedManifest = JSON.parse(Buffer.from(combinedProject.readMember("manifest.json").copyBytes()));
  const combinedProduction = combinedProject.readMember("production.json");
  assert.equal(combinedManifest.score.sha256, (await combinedProject.score.original.identify()).sha256);
  assert.equal(combinedManifest.documents[0].sha256, (await combinedProduction.identify()).sha256);
  assert.equal(Buffer.from(combinedProduction.copyBytes()).toString(),
    productionText.replace(manifest.score.sha256, combinedManifest.score.sha256));
  assert.deepEqual(combinedProject.resolveResource("production.json", "productionAsset", "memo").copyBytes(), asset.copyBytes());

  const wave = wrap(Buffer.from("524946462600000057415645666d7420100000000100010080bb0000007701000200100064617461020000000000", "hex"));
  const waveHash = (await wave.identify()).sha256;
  for (const [sampleRateHz, frameCount, takeStart, outputGain] of [[48000, 0], [48000, 1], [48000, 2], [0, 0], [48000, 1, 800], [48000, 1, 801], [48000, 1, 800, 0], [48000, 1, 800, -3], [48000, 1, 800, 1], [48000, 1, 800, 2], [48000, 1, 800, 3], [48000, 1, 800, 4], [48000, 1, 800, 5], [48000, 1, 800, 6], [48000, 1, 800, 7], [48000, 1, 800, 8], [48000, 1, 800, 9], [48000, 1, 800, 10], [48000, 1, 800, 11], [48000, 1, 800, 12], [48000, 1, 800, 13], [48000, 1, 800, 14], [48000, 1, 800, 15], [48000, 1, 800, 16], [48000, 1, 800, 17], [48000, 1, 800, 18]]) {
    const document = JSON.parse(productionText);
    document.assets = [{ id: "memo", purpose: "audioSource", uri: "source.wav", sha256: waveHash,
      mediaType: "audio/wav", byteLength: wave.byteLength, sampleRateHz, frameCount: 1, audioChannels: 1 }];
    if (frameCount > 0) document.audioRegions = [{ id: "region", channelId: "channel", sourceAssetId: "memo",
      startTick: 800, durationTicks: 240, sourceStartFrame: 0, sourceFrameCount: frameCount,
      playbackMode: "fit", pitchPolicy: "followRate", gainDb: 0, mute: false }];
    if (takeStart !== undefined) {
      document.audioRegions[0].mute = true;
      document.audioTakeGroups = [{ id: "group", channelId: "channel", startTick: takeStart, durationTicks: 240,
        takes: [{ id: "take1", kind: "take", audioRegionIds: ["region"] }], comps: [], activeCompId: null }];
      if (outputGain !== undefined) {
        document.audioRegions.push({ ...document.audioRegions[0], id: "output", gainDb: outputGain, mute: false });
        const group = document.audioTakeGroups[0];
        group.activeCompId = "comp";
        group.comps = [{ id: "comp", outputMode: "regions", outputAudioRegionIds: ["output"],
          compRegions: [{ id: "segment", kind: "source", startTick: 800, durationTicks: 240,
            takeId: "take1", audioRegionId: "region" }] }];
        if (outputGain > 0 && outputGain < 3) {
          document.audioRegions[0].durationTicks = 120;
          Object.assign(document.audioRegions[1], { durationTicks: outputGain === 1 ? 120 : 60, gainDb: 0 });
          group.comps[0].compRegions[0].durationTicks = 120;
          group.comps[0].compRegions.push({ id: "silence", kind: "silence", startTick: 920, durationTicks: 120 });
        }
        if (outputGain >= 3 && outputGain <= 7) {
          document.audioRegions[0].durationTicks = 140;
          document.audioRegions.push({ ...document.audioRegions[0], id: "right", startTick: 900 });
          Object.assign(document.audioRegions[1], { gainDb: outputGain === 7 ? -3 : 0, startTick: outputGain === 4 ? 801 : 800,
            durationTicks: outputGain === 4 ? 139 : 140, fadeOutTicks: 40 });
          document.audioRegions.push({ ...document.audioRegions[0], id: "right-output", startTick: 900,
            durationTicks: 140, mute: false, fadeInTicks: 40 });
          group.takes.push({ id: "take2", kind: "take", audioRegionIds: ["right"] });
          const comp = group.comps[0];
          comp.compRegions[0].durationTicks = 120;
          comp.compRegions.push({ id: "right-segment", kind: "source", startTick: 920, durationTicks: 120,
            takeId: "take2", audioRegionId: "right" });
          comp.outputAudioRegionIds.push("right-output");
          comp.transitions = [{ atTick: 920, startTick: 900, durationTicks: 40, curve: "linear" }];
          if (outputGain >= 5) {
            group.durationTicks = 360;
            const third = { ...document.audioRegions[0], id: "third", startTick: 1040, durationTicks: 120 };
            document.audioRegions.push(third, { ...third, id: "third-output", mute: false, gainDb: outputGain === 6 ? -3 : 0 });
            group.takes.push({ id: "take3", kind: "take", audioRegionIds: ["third"] });
            comp.compRegions.push({ id: "third-segment", kind: "source", startTick: 1040, durationTicks: 120,
              takeId: "take3", audioRegionId: "third" });
            comp.outputAudioRegionIds.push("third-output");
          }
        }
      }
    }
    const renderedData = Buffer.from(wave.copyBytes());
    renderedData.writeInt16LE(1, renderedData.length - 2);
    const rendered = wrap(renderedData);
    const renderedHash = (await rendered.identify()).sha256;
    if (outputGain >= 8) document.audioTakeGroups[0].comps[0].outputMode = "rendered";
    if (outputGain >= 9) {
      document.assets.push({ ...document.assets[0], id: "render", uri: "render.wav", sha256: renderedHash });
      document.audioRegions[1].sourceAssetId = "render";
    }
    let savedScore = score;
    if (outputGain >= 10) {
      const planned = JSON.parse(source);
      if (outputGain === 10) {
        planned.song.scale = { id: "song-scale", tonic: { step: "C", alter: 0 }, intervals: [0, 2, 7] };
        planned.harmony.chords = [{ id: "verse-chord", start: 200, duration: 200, label: "Cadd9/G",
          root: { step: "C", alter: 0 }, bass: { step: "G", alter: 0 }, intervals: [0, 4, 7, 14],
          voicing: { pitches: [55, 60, 60, 74], velocities: [80, null, 60, 90] } }];
        planned.harmony.scales = [
          { id: "early", start: 200, duration: 100, tonic: { step: "C", alter: 0 }, intervals: [0, 5, 7],
            targets: [{ type: "clip", id: target.clipId }, { type: "chord", id: "verse-chord" }] },
          { id: "late", start: 300, duration: 100, tonic: { step: "G", alter: 0 }, intervals: [0, 2, 7] },
        ];
        planned.song.key = { state: "tonal", tonic: { step: "C", alter: 0 }, mode: "major" };
        planned.timeline.keyChanges = [{ id: "change", at: 600, key: { state: "tonal", tonic: { step: "D", alter: 0 }, mode: "dorian" } },
          { id: "unresolved-after", at: 800, key: { state: "atonal" } }];
        planned.tracks.find(track => track.id === target.trackId).directions = [
        { id: "role-direction", type: "playingRole", start: 800, duration: 240, parameters: { role: "backing" } },
        { id: "register", type: "pitchRange", start: 800, duration: 240,
          parameters: { lowPitch: 61, highPitch: 70, constraint: "preferred" } },
        { id: "improv", type: "improvisation", start: 800, duration: 240, parameters: { adherence: "strict",
          pitchSource: { type: "explicitScale", scale: { tonic: { step: "D", alter: -1 }, intervals: [0, 2, 7] } } } },
        { id: "song-improv", type: "improvisation", start: 0, duration: 200,
          parameters: { adherence: "preferred", pitchSource: { type: "songScale" } } },
        { id: "key-improv", type: "improvisation", start: 400, duration: 400,
          parameters: { adherence: "strict", pitchSource: { type: "effectiveKeyScale" } } },
        { id: "harmony-improv", type: "improvisation", start: 200, duration: 200,
          parameters: { adherence: "strict", pitchSource: { type: "harmonyScales", scaleIds: ["late", "early"] } } },
        { id: "vendor-point", type: "vendor", at: 800,
          parameters: { namespace: "com.example.tools", name: "cue", data: { notes: ["n2"] } } },
        { id: "vendor-range", type: "vendor", start: 800, duration: 240,
          parameters: { namespace: "com.example.tools", name: "cue", version: "1", data: {} } },
        ];
      }
      if (outputGain >= 15) planned.timeline.sections = [{ id: "section", name: "Verse", start: 800, duration: 240 }];
      savedScore = wrap(JSON.stringify({ ...planned, performancePlans: [{
        id: "linear", mode: "orderedFinite", defaultRealization: "fixed", visits: [
          { id: "first", ordinal: 0, sourceRange: { start: 800, duration: 240 }, parts: [] },
          { id: "second", ordinal: 1, sourceRange: { start: 800, duration: 240 }, parts: [] },
          { id: "third", ordinal: 2, sourceRange: { start: 800, duration: 240 }, parts: outputGain === 10
            ? [{ trackId: target.trackId, realization: "fixed", role: "solo", replacesDirectionIds: ["role-direction"] }] : [] },
        ],
      }] }));
      document.score.sha256 = (await savedScore.identify()).sha256;
      document.audioTakeGroups[0].visitSelections = [{
        performancePlanId: "linear", visitId: outputGain === 11 ? "missing" : "first", compId: null,
      }, { performancePlanId: "linear", visitId: "third", compId: "comp" }];
      if (outputGain >= 12) {
        const group = document.audioTakeGroups[0];
        group.liveSelection = { mode: "weighted", candidates: [{ compId: outputGain === 14 ? "missing" : "comp", weight: 2 }] };
        group.takeSelectionHistory = [{ sequence: 1, compId: "deleted-comp" },
          { sequence: outputGain === 13 ? 1 : 2, compId: null }];
      }
      if (outputGain >= 15) {
        const group = document.audioTakeGroups[0];
        group.sectionId = outputGain === 16 ? "missing" : "section";
        document.audioRegions.push({ ...document.audioRegions[0], id: "alternate" });
        group.takes.push({ id: "derived", kind: "variation", audioRegionIds: ["alternate"],
          parentTakeId: outputGain === 17 ? "derived" : "take1",
          origin: { kind: "derived", actorId: "editor", prompt: "" },
          ratings: [{ evaluatorId: "reviewer", score: outputGain === 18 ? 2 : 0.75, comment: "" }] });
      }
    }
    const bytes = wrap(JSON.stringify(document));
    const audioManifest = JSON.parse(Buffer.from(originalRouting.readMember("manifest.json").copyBytes()));
    audioManifest.score.sha256 = document.score.sha256;
    audioManifest.documents[0].sha256 = (await bytes.identify()).sha256;
    audioManifest.assets[0] = { ...audioManifest.assets[0], path: "source.wav", purpose: "audioSource",
      mediaType: "audio/wav", sha256: waveHash, sizeBytes: wave.byteLength };
    if (outputGain >= 9) {
      audioManifest.assets.push({ ...audioManifest.assets[0], id: "render-bytes", path: "render.wav", sha256: renderedHash });
      audioManifest.bindings.push({ ...productionBinding, resourceId: "render", assetId: "render-bytes" });
    }
    const audio = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(audioManifest)),
      savedScore, [["production.json", bytes], ["source.wav", wave], ...(outputGain >= 9 ? [["render.wav", rendered]] : [])], limits);
    if (outputGain === 10) {
      const automation = ["region", "output"].map(id => ({
        id: `mute-${id}`, target: { kind: "audioRegion", audioRegionId: id, parameter: "mute" },
        valueType: "boolean", interpolation: "step", points: [{ atTick: 800, value: true }],
      }));
      const changedProduction = wrap(JSON.stringify({ ...document, automation }));
      const changedManifest = structuredClone(audioManifest);
      changedManifest.documents[0].sha256 = (await changedProduction.identify()).sha256;
      const baselineWithAutomation = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"),
        wrap(JSON.stringify(changedManifest)), savedScore,
        [["production.json", changedProduction], ["source.wav", wave], ["render.wav", rendered]], limits);
      const preserved = await inspectOstfp(baselineWithAutomation.copyBytes(), limits);
      assert.deepEqual(preserved.original.copyBytes(), baselineWithAutomation.copyBytes());
      assert.deepEqual(preserved.readMember("production.json").copyBytes(), changedProduction.copyBytes());
      const report = await sdk.validateOstfpAudioTakeGroups(baselineWithAutomation.copyBytes(), limits);
      assert.deepEqual(report.diagnostics, ["region", "output"].map((subjectId, index) => ({
        code: "managed-region-automation", documentPath: "production.json", pointer: `/automation/${index}/target/audioRegionId`, subjectId,
      })));
      await assertAudioTakeGroupsCli(baselineWithAutomation, report);
      assert.deepEqual((await sdk.validateOstfpAudioTakeGroups(audio.copyBytes(), limits)).diagnostics, []);
      const baselinePin = await audio.identify();
      const cleared = await sdk.writeOstfpAudioCompSelection(audio.copyBytes(), baselinePin, limits, "group", null);
      const reopened = await inspectOstfp(cleared.copyBytes(), limits);
      const saved = JSON.parse(Buffer.from(reopened.readMember("production.json").copyBytes()));
      assert.equal(saved.audioTakeGroups[0].activeCompId, null);
      assert.equal(saved.audioRegions.find(region => region.id === "output").mute, true);
      assert.deepEqual(saved.audioTakeGroups[0].visitSelections, document.audioTakeGroups[0].visitSelections);
      assert.deepEqual(reopened.score.original.copyBytes(), savedScore.copyBytes());
      assert.deepEqual(reopened.readMember("render.wav").copyBytes(), rendered.copyBytes());
      assert.deepEqual((await sdk.writeOstfpAudioCompSelection(cleared.copyBytes(), await cleared.identify(), limits, "group", "comp")).copyBytes(),
        audio.copyBytes());
      const model = { id: "audio-model", profileVersion: "1.0.0", sources: [{
        id: "recording", assetId: "memo", assetSha256: waveHash, role: "original", decoding: "pcm-container",
      }] };
      const baselineWithModel = async (audioModel = model, audioRegions = document.audioRegions) => {
        const production = wrap(JSON.stringify({ ...document, audioModel, audioRegions }));
        const manifest = structuredClone(audioManifest);
        manifest.documents[0].sha256 = (await production.identify()).sha256;
        return writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(manifest)),
          savedScore, [["production.json", production], ["source.wav", wave], ["render.wav", rendered]], limits);
      };
      const modeled = await baselineWithModel();
      const editedModel = await sdk.writeOstfpAudioCompSelection(modeled.copyBytes(), await modeled.identify(), limits, "group", null);
      const modeledOutput = await inspectOstfp(editedModel.copyBytes(), limits);
      assert.deepEqual(JSON.parse(Buffer.from(modeledOutput.readMember("production.json").copyBytes())).audioModel, model);
      model.sources[0].assetSha256 = renderedHash;
      const staleModel = await baselineWithModel();
      await assert.rejects(sdk.writeOstfpAudioCompSelection(staleModel.copyBytes(), await staleModel.identify(), limits, "group", null),
        error => error.diagnostic.code === "SDK.STALE_ARTIFACT" && error.pointer === "/audioModel/sources/0/assetSha256");
      model.sources[0].assetSha256 = waveHash;
      const output = document.audioRegions.find(region => region.id === "output");
      const renderModel = { ...model, sources: [...model.sources, {
        id: "stored", assetId: "render", assetSha256: renderedHash, role: "rendered", decoding: "pcm-container",
        derivedFromSourceIds: ["recording"],
      }], objects: [{ id: "recorded-object", kind: "mixture", provenance: "authored", isolation: "not-separated",
        sourceRange: { sourceId: "recording", startFrame: 0, frameCount: 1, channels: [0] } }],
      editPlans: [{ id: "edit", inputSourceIds: ["recording"], analysisIds: [], hypothesisIds: [], state: "ready",
        operations: [{ id: "gain", kind: "gain", gainDb: -3, targetObjectId: "recorded-object", coordinateSpace: "original-source-frames" }] }],
      renders: [{ id: "render", editPlanId: "edit", scoreSha256: document.score.sha256, engine: { id: "test/render", version: "1" },
        inputs: [{ sourceId: "recording", assetSha256: waveHash }], coveredAudioRegionIds: ["region"], outputAudioRegionIds: ["output"],
        output: { sourceId: "stored", startFrame: 0, frameCount: document.assets.find(asset => asset.id === "render").frameCount },
        mode: "replacement", stage: "pre-channel-processing", determinism: "stored-output-only" }] };
      const related = await baselineWithModel(renderModel);
      assert.deepEqual((await sdk.validateOstfpAudioModel(related.copyBytes(), limits)).diagnostics, []);
      const review = await sdk.inspectOstfpAudioCompSelection(related.copyBytes(), limits, "group", null);
      const pointer = "/audioModel/renders/0/outputAudioRegionIds/0";
      assert.deepEqual(review, { archiveIdentity: await related.identify(), documentPath: "production.json",
        existingCompId: "comp", requiresReview: false, renderReferences: [{ renderId: "render", regionId: "output", pointer }] });
      await assert.rejects(sdk.writeOstfpAudioCompSelection(related.copyBytes(), review.archiveIdentity, limits, "group", null),
        error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && error.pointer === pointer);
      renderModel.renders[0].outputAudioRegionIds = ["independent-output"];
      const unrelated = await baselineWithModel(renderModel,
        [...document.audioRegions, { ...output, id: "independent-output", startTick: 3000, mute: true }]);
      await assert.rejects(sdk.writeOstfpAudioCompSelection(unrelated.copyBytes(), review.archiveIdentity, limits, "group", null),
        error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
      const independentReview = await sdk.inspectOstfpAudioCompSelection(unrelated.copyBytes(), limits, "group", null);
      assert.deepEqual(independentReview.renderReferences, []);
      const updated = await sdk.writeOstfpAudioCompSelection(unrelated.copyBytes(), independentReview.archiveIdentity, limits, "group", null);
      const inspected = await inspectOstfp(updated.copyBytes(), limits);
      assert.deepEqual(JSON.parse(Buffer.from(inspected.readMember("production.json").copyBytes())).audioModel, renderModel);
      assert.deepEqual(inspected.readMember("render.wav").copyBytes(), rendered.copyBytes());
    }
    if (outputGain >= 10) {
      const save = writeOstfpNoteVelocities(audio.copyBytes(), await audio.identify(), limits, target, selection, changes);
      if (outputGain === 11) await assert.rejects(save, /unresolved-finite-visit/u);
      else if (outputGain === 13) await assert.rejects(save, /invalid-history-sequence/u);
      else if (outputGain === 14) await assert.rejects(save, /unresolved-live-comp/u);
      else if (outputGain === 16) await assert.rejects(save, /unresolved-section-anchor/u);
      else if (outputGain === 17) await assert.rejects(save, /cyclic-parent-take/u);
      else if (outputGain === 18) await assert.rejects(save, /Invalid Production Take rating/u);
      else {
        const before = await inspectOstfp(audio.copyBytes(), limits);
        const after = await inspectOstfp((await save).copyBytes(), limits);
        for (const [visit, compId, selectionSource] of [["first", null, "visit"], ["second", "comp", "saved"], ["third", "comp", "visit"]]) {
          const playback = after.inspectVisitPlayback("linear", visit, 120, 1000);
          assert.deepEqual(playback, before.inspectVisitPlayback("linear", visit, 120, 1000));
          assert.deepEqual(playback.visit.groups.map(group => [group.compId, group.source]), [[compId, selectionSource]]);
        }
        assert.deepEqual(after.resolveResource("production.json", "productionAsset", "render").copyBytes(), rendered.copyBytes());
        if (outputGain === 10) {
          const plannedDraft = await sdk.migrateOstfpToNativeDraft(audio.copyBytes(), limits);
          const plannedCandidate = await sdk.migrateDraftOstfpToCandidate(plannedDraft.output.copyBytes(), limits);
          const candidateBefore = plannedCandidate.inspection;
          const candidateSplit = await writeOstfpNoteSplits(plannedCandidate.output.copyBytes(), plannedCandidate.outputIdentity, limits,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"], { candidate: true });
          const candidateAfter = await sdk.inspectNativeOstfpCandidate(candidateSplit.copyBytes(), limits);
          const beforeAudit = await sdk.validateCandidateAudioTakeGroups(plannedCandidate.output.copyBytes(), limits);
          assert.equal(beforeAudit.productionPresent, true);
          assert.deepEqual(beforeAudit.diagnostics, []);
          assert.deepEqual(await sdk.validateCandidateAudioTakeGroups(candidateSplit.copyBytes(), limits), beforeAudit);
          for (const id of ["memo", "render"]) {
            assert.deepEqual(candidateAfter.resolveResource("production.json", "productionAsset", id).copyBytes(),
              candidateBefore.resolveResource("production.json", "productionAsset", id).copyBytes());
          }
          const invalidRegionDocument = JSON.parse(Buffer.from(candidateAfter.readMember("production.json").copyBytes()));
          const outputIndex = invalidRegionDocument.audioRegions.findIndex(region => region.id === "output");
          const packageWithProduction = async document => {
            const invalidProduction = wrap(JSON.stringify(document));
            const invalidManifest = JSON.parse(Buffer.from(candidateAfter.readMember("manifest.json").copyBytes()));
            invalidManifest.documents.find(entry => entry.role === "productionSession").sha256 =
              (await invalidProduction.identify()).sha256;
            const reserved = new Set(["mimetype", "manifest.json", candidateAfter.scorePath]);
            return writeStoredOstfp(candidateAfter.scorePath, candidateAfter.readMember("mimetype"),
              wrap(JSON.stringify(invalidManifest)), candidateAfter.score.original, candidateAfter.memberPaths
                .filter(path => !reserved.has(path))
                .map(path => [path, path === "production.json" ? invalidProduction : candidateAfter.readMember(path)]), limits);
          };
          const invalidSelection = structuredClone(invalidRegionDocument);
          invalidSelection.audioTakeGroups[0].activeCompId = null;
          const inconsistent = await packageWithProduction(invalidSelection);
          const selectionAudit = await sdk.validateCandidateAudioTakeGroups(inconsistent.copyBytes(), limits);
          assert.ok(selectionAudit.diagnostics.some(row => row.code === "conflicting-region" && row.subjectId === "output" &&
            row.documentPath === "production.json" && row.pointer === "/audioRegions/" + outputIndex + "/mute"));
          invalidSelection.audioRegions[outputIndex].mute = true;
          const consistent = await packageWithProduction(invalidSelection);
          assert.deepEqual((await sdk.validateCandidateAudioTakeGroups(consistent.copyBytes(), limits)).diagnostics, []);
          const pin = await candidateSplit.identify();
          const cleared = await sdk.writeCandidateAudioCompSelection(candidateSplit.copyBytes(), pin, limits, "group", null);
          assert.deepEqual(cleared.copyBytes(), consistent.copyBytes());
          const alternate = structuredClone(invalidRegionDocument);
          const group = alternate.audioTakeGroups[0];
          alternate.audioModel = { id: "audio-model", profileVersion: "1.0.0", sources: [{
            id: "recording", assetId: "memo", assetSha256: waveHash, role: "original", decoding: "pcm-container",
          }] };
          group.comps.push({ ...group.comps[0], id: "alternate-comp", outputAudioRegionIds: ["alternate-output"],
            compRegions: group.comps[0].compRegions.map(region => ({ ...region, id: region.id + "-alternate" })) });
          alternate.audioRegions.push({ ...alternate.audioRegions[outputIndex], id: "alternate-output", mute: true });
          const twoComps = await packageWithProduction(alternate);
          const switched = await sdk.writeCandidateAudioCompSelection(twoComps.copyBytes(), await twoComps.identify(),
            limits, "group", "alternate-comp");
          const switchedProject = await sdk.inspectNativeOstfpCandidate(switched.copyBytes(), limits);
          for (const [visit, selected, source] of [["first", null, "visit"], ["second", "alternate-comp", "saved"], ["third", "comp", "visit"]]) {
            const playback = switchedProject.inspectVisitPlayback("linear", visit, 120, 1000);
            assert.deepEqual(playback.visit.groups.map(row => [row.compId, row.source]), [[selected, source]]);
          }
          group.activeCompId = "alternate-comp";
          alternate.audioRegions[outputIndex].mute = true;
          alternate.audioRegions.at(-1).mute = false;
          assert.deepEqual(switched.copyBytes(), (await packageWithProduction(alternate)).copyBytes());
          alternate.audioModel.renders = [];
          const withEmptyRenders = await packageWithProduction(alternate);
          const restored = await sdk.writeCandidateAudioCompSelection(withEmptyRenders.copyBytes(), await withEmptyRenders.identify(),
            limits, "group", "comp");
          group.activeCompId = "comp";
          alternate.audioRegions[outputIndex].mute = false;
          alternate.audioRegions.at(-1).mute = true;
          assert.deepEqual(restored.copyBytes(), (await packageWithProduction(alternate)).copyBytes());
          const model = alternate.audioModel;
          const renderOutput = alternate.audioRegions[outputIndex];
          const renderFrames = alternate.assets.find(asset => asset.id === "render").frameCount;
          model.sources.push({ id: "stored", assetId: "render", assetSha256: renderedHash,
            role: "rendered", decoding: "pcm-container", derivedFromSourceIds: ["recording"] });
          model.objects = [{ id: "input-object", kind: "mixture", provenance: "authored", isolation: "not-separated",
            sourceRange: { sourceId: "recording", startFrame: 0, frameCount: 1, channels: [0] } }];
          model.editPlans = [{ id: "edit", inputSourceIds: ["recording"], analysisIds: [], hypothesisIds: [],
            operations: [{ id: "gain", kind: "gain", gainDb: -3, targetObjectId: "input-object",
              coordinateSpace: "original-source-frames" }], state: "ready" }];
          model.renders.push({ id: "saved-render", editPlanId: "edit", scoreSha256: alternate.score.sha256,
            engine: { id: "test/render", version: "1" },
            inputs: [{ sourceId: "recording", assetSha256: waveHash }], coveredAudioRegionIds: ["region"],
            outputAudioRegionIds: [renderOutput.id], output: { sourceId: "stored", startFrame: 0, frameCount: renderFrames },
            mode: "replacement", stage: "pre-channel-processing", determinism: "stored-output-only" });
          const related = await packageWithProduction(alternate);
          await assert.rejects(sdk.writeCandidateAudioCompSelection(related.copyBytes(), await related.identify(),
            limits, "group", "alternate-comp"), error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" &&
              error.pointer === "/audioModel/renders/0/outputAudioRegionIds/0");
          alternate.audioRegions.push({ ...renderOutput, id: "independent-render", startTick: 3000, mute: true });
          model.renders[0].outputAudioRegionIds = ["independent-render"];
          const unrelated = await packageWithProduction(alternate);
          assert.deepEqual((await sdk.validateCandidateAudioTakeGroups(unrelated.copyBytes(), limits)).diagnostics, []);
          const preserved = await sdk.writeCandidateAudioCompSelection(unrelated.copyBytes(), await unrelated.identify(),
            limits, "group", "alternate-comp");
          const preservedProject = await sdk.inspectNativeOstfpCandidate(preserved.copyBytes(), limits);
          assert.deepEqual(JSON.parse(Buffer.from(preservedProject.readMember("production.json").copyBytes())).audioModel, model);
          Object.assign(model.sources[0], { assetId: "render", assetSha256: renderedHash });
          Object.assign(model.sources[1], { assetId: "memo", assetSha256: waveHash });
          model.renders[0].inputs[0].assetSha256 = renderedHash;
          model.renders[0].coveredAudioRegionIds = [renderOutput.id];
          alternate.audioRegions.at(-1).sourceAssetId = "memo";
          const affectedInput = await packageWithProduction(alternate);
          const review = await sdk.inspectCandidateAudioCompSelection(affectedInput.copyBytes(), limits, "group", "alternate-comp");
          assert.deepEqual(review, { archiveIdentity: await affectedInput.identify(), documentPath: "production.json",
            existingCompId: "comp", requiresReview: false, renderReferences: [{
              renderId: "saved-render", regionId: renderOutput.id, pointer: "/audioModel/renders/0/coveredAudioRegionIds/0",
            }] });
          await assert.rejects(sdk.writeCandidateAudioCompSelection(affectedInput.copyBytes(), await affectedInput.identify(),
            limits, "group", "alternate-comp"), error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" &&
              error.pointer === "/audioModel/renders/0/coveredAudioRegionIds/0");
          await assert.rejects(sdk.writeCandidateAudioCompSelection(related.copyBytes(), await related.identify(),
            limits, "group", "alternate-comp", { renderIds: ["saved-render"], historyId: "comp-review" }), /Visit, live and automated/);
          const relatedProject = await sdk.inspectNativeOstfpCandidate(related.copyBytes(), limits);
          const managed = JSON.parse(Buffer.from(relatedProject.readMember("production.json").copyBytes()));
          managed.audioTakeGroups[0].visitSelections[1].compId = null;
          managed.automation = [{ id: "channel-mute", target: { kind: "channel", channelId: "channel", parameter: "mute" },
            valueType: "boolean", interpolation: "step", points: [{ atTick: 800, value: false }] }];
          const managedPackage = await packageWithProduction(managed);
          const invalidAutomation = structuredClone(managed);
          invalidAutomation.automation[0].target = { kind: "audioRegion", audioRegionId: "alternate-output", parameter: "mute" };
          const automated = await packageWithProduction(invalidAutomation);
          const automationPointer = "/automation/0/target/audioRegionId";
          const automationAudit = await sdk.validateCandidateAudioTakeGroups(automated.copyBytes(), limits);
          assert.ok(automationAudit.diagnostics.some(
            row => row.code === "managed-region-automation" && row.pointer === automationPointer &&
              row.documentPath === "production.json" && row.subjectId === "alternate-output"));
          await assertAudioTakeGroupsCli(automated, automationAudit);
          const cleanAudit = await sdk.validateCandidateAudioTakeGroups(managedPackage.copyBytes(), limits);
          assert.deepEqual(cleanAudit.diagnostics, []);
          await assertAudioTakeGroupsCli(managedPackage, cleanAudit);
          await assert.rejects(sdk.inspectCandidateAudioCompSelection(automated.copyBytes(), limits, "group", "alternate-comp"),
            error => error.diagnostic.code === "SDK.INVALID_STRUCTURE" && error.pointer === automationPointer);
          const managedRetired = await sdk.writeCandidateAudioCompSelection(managedPackage.copyBytes(), await managedPackage.identify(),
            limits, "group", "alternate-comp", { renderIds: ["saved-render"], historyId: "comp-review" });
          const managedProject = await sdk.inspectNativeOstfpCandidate(managedRetired.copyBytes(), limits);
          const managedProduction = JSON.parse(Buffer.from(managedProject.readMember("production.json").copyBytes()));
          assert.ok(!managedProduction.audioRegions.some(region => region.id === renderOutput.id));
          assert.deepEqual(managedProduction.audioTakeGroups[0].comps.map(comp => comp.id), ["alternate-comp"]);
          await assert.rejects(sdk.inspectCandidateAudioCompSelection(managedRetired.copyBytes(), limits, "group", "comp"),
            error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
          assert.deepEqual(managedProduction.audioModel.renders, []);
          assert.deepEqual(managedProduction.automation, managed.automation);
          assert.deepEqual(managedProject.readMember("history/comp-review.ostfp").copyBytes(), managedPackage.copyBytes());
          const partial = structuredClone(managed);
          partial.audioRegions.push({ ...renderOutput, id: "additional-comp-output" });
          partial.audioTakeGroups[0].comps[0].outputAudioRegionIds.push("additional-comp-output");
          const partialPackage = await packageWithProduction(partial);
          assert.deepEqual((await sdk.validateCandidateAudioTakeGroups(partialPackage.copyBytes(), limits)).diagnostics, []);
          await assert.rejects(sdk.writeCandidateAudioCompSelection(partialPackage.copyBytes(), await partialPackage.identify(),
            limits, "group", "alternate-comp", { renderIds: ["saved-render"], historyId: "partial-review" }), /every output/);
          partial.audioModel.renders.push({ ...partial.audioModel.renders[0], id: "additional-render",
            outputAudioRegionIds: ["additional-comp-output"] });
          partial.audioTakeGroups[0].visitSelections[1].compId = "alternate-comp";
          const multi = await packageWithProduction(partial);
          const multiPin = await multi.identify();
          await assert.rejects(sdk.writeCandidateAudioCompSelection(multi.copyBytes(), multiPin, limits,
            "group", "alternate-comp", { renderIds: ["saved-render"], historyId: "multi-review" }), /exactly the affected Render IDs/);
          const multiRetired = await sdk.writeCandidateAudioCompSelection(multi.copyBytes(), multiPin, limits,
            "group", "alternate-comp", { renderIds: ["saved-render", "additional-render"], historyId: "multi-review" });
          const multiProject = await sdk.inspectNativeOstfpCandidate(multiRetired.copyBytes(), limits);
          const multiProduction = JSON.parse(Buffer.from(multiProject.readMember("production.json").copyBytes()));
          assert.deepEqual(multiProduction.audioRegions.map(region => region.id), ["region", "alternate-output"]);
          assert.deepEqual(multiProduction.audioModel.renders, []);
          const visit = multiProject.inspectVisitPlayback("linear", "third", 120, 1000);
          assert.deepEqual(visit.visit.groups.map(row => [row.compId, row.source]), [["alternate-comp", "visit"]]);
          for (const id of ["memo", "render"]) {
            assert.deepEqual(multiProject.resolveResource("production.json", "productionAsset", id).copyBytes(),
              candidateAfter.resolveResource("production.json", "productionAsset", id).copyBytes());
          }
          assert.deepEqual(multiProject.readMember("history/multi-review.ostfp").copyBytes(), multi.copyBytes());
          const retired = await sdk.writeCandidateAudioCompSelection(affectedInput.copyBytes(), await affectedInput.identify(),
            limits, "group", "alternate-comp", { renderIds: ["saved-render"], historyId: "comp-review" });
          const retiredProject = await sdk.inspectNativeOstfpCandidate(retired.copyBytes(), limits);
          const retiredProduction = JSON.parse(Buffer.from(retiredProject.readMember("production.json").copyBytes()));
          assert.deepEqual(retiredProduction.audioModel, { ...model, renders: [] });
          assert.equal(retiredProduction.audioTakeGroups[0].activeCompId, "alternate-comp");
          assert.deepEqual(retiredProject.readMember("history/comp-review.ostfp").copyBytes(), affectedInput.copyBytes());
          assert.deepEqual(retiredProject.resolveResource("production.json", "productionAsset", "render").copyBytes(), rendered.copyBytes());
          await assert.rejects(sdk.writeCandidateAudioCompSelection(cleared.copyBytes(), pin, limits, "group", null),
            error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
          invalidRegionDocument.audioRegions[outputIndex].sourceFrameCount += 1;
          const invalidArchive = await packageWithProduction(invalidRegionDocument);
          const invalidAudit = await sdk.validateCandidateAudioTakeGroups(invalidArchive.copyBytes(), limits);
          assert.ok(invalidAudit.diagnostics.some(row => row.code === "region-frame-window-outside-asset" &&
            row.documentPath === "production.json" && row.pointer === `/audioRegions/${outputIndex}/sourceFrameCount`));
          const invalidView = await sdk.inspectNativeOstfpCandidate(invalidArchive.copyBytes(), limits);
          for (const id of ["memo", "render"]) {
            assert.deepEqual(invalidView.resolveResource("production.json", "productionAsset", id).copyBytes(),
              candidateAfter.resolveResource("production.json", "productionAsset", id).copyBytes());
          }
          const candidateScoreBefore = JSON.parse(Buffer.from(candidateBefore.score.original.copyBytes()));
          const candidateScoreAfter = JSON.parse(Buffer.from(candidateAfter.score.original.copyBytes()));
          assert.deepEqual(candidateScoreAfter.performancePlans, candidateScoreBefore.performancePlans);
          assert.deepEqual(candidateScoreAfter.tracks[0].directions, candidateScoreBefore.tracks[0].directions);
          candidateScoreBefore.performancePlans[0].visits[2].parts[0].replacesDirectionIds = ["missing"];
          const invalidCandidate = wrap(JSON.stringify(candidateScoreBefore));
          await assert.rejects(writeDraftCoreNoteSplits(invalidCandidate.copyBytes(), await invalidCandidate.identify(),
            limits.maxExpandedBytes, target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]),
          /Invalid playingRole Direction or Visit replacement/u);
          for (const visit of ["first", "second", "third"]) {
            assert.deepEqual(candidateAfter.inspectVisitPlayback("linear", visit, 120, 1000).visit,
              candidateBefore.inspectVisitPlayback("linear", visit, 120, 1000).visit);
          }
          assert.deepEqual(candidateAfter.resolveResource("production.json", "productionAsset", "render").copyBytes(),
            rendered.copyBytes());
          const split = await writeOstfpNoteSplits(audio.copyBytes(), await audio.identify(), limits,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
          const reopened = await inspectOstfp(split.copyBytes(), limits);
          const beforeScore = JSON.parse(Buffer.from(savedScore.copyBytes()));
          assert.deepEqual(JSON.parse(Buffer.from(reopened.score.original.copyBytes())).performancePlans, beforeScore.performancePlans);
          for (const visit of ["first", "second", "third"]) {
            assert.deepEqual(reopened.inspectVisitPlayback("linear", visit, 120, 1000).visit,
              before.inspectVisitPlayback("linear", visit, 120, 1000).visit);
          }
          assert.deepEqual(JSON.parse(Buffer.from(reopened.score.original.copyBytes())).tracks[0].directions,
            beforeScore.tracks[0].directions);
          const part = beforeScore.performancePlans[0].visits[2].parts[0];
          for (const replacement of [[], ["missing"]]) {
            part.replacesDirectionIds = replacement;
            const invalid = wrap(JSON.stringify(beforeScore));
            await assert.rejects(writeDraftCoreNoteSplits(invalid.copyBytes(), await invalid.identify(), limits.maxExpandedBytes,
              target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /Invalid playingRole Direction or Visit replacement/u);
          }
          part.replacesDirectionIds = ["role-direction"];
          const owner = beforeScore.tracks.find(track => track.id === target.trackId);
          const editedOwner = JSON.parse(Buffer.from(reopened.score.original.copyBytes())).tracks.find(track => track.id === target.trackId);
          const readPitch = track => track.clips.find(clip => clip.id === target.clipId).notes.find(note => note.id === "n2").pitch;
          assert.equal(readPitch(editedOwner), readPitch(owner));
          const params = owner.directions[1].parameters;
          params.highPitch = 59;
          const invalidPitch = wrap(JSON.stringify(beforeScore));
          await assert.rejects(writeDraftCoreNoteSplits(invalidPitch.copyBytes(), await invalidPitch.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /Invalid Note split pitch range bounds/u);
          params.highPitch = 70;
          const scale = owner.directions[2].parameters.pitchSource.scale;
          for (const intervals of [[2, 7], [0, 2, 2]]) {
            scale.intervals = intervals;
            const invalidScale = wrap(JSON.stringify(beforeScore));
            await assert.rejects(writeDraftCoreNoteSplits(invalidScale.copyBytes(), await invalidScale.identify(), limits.maxExpandedBytes,
              target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /Invalid explicitScale/u);
          }
          scale.intervals = [0, 2, 7];
          const songScale = beforeScore.song.scale;
          delete beforeScore.song.scale;
          const missingScale = wrap(JSON.stringify(beforeScore));
          await assert.rejects(writeDraftCoreNoteSplits(missingScale.copyBytes(), await missingScale.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /Unresolved songScale/u);
          beforeScore.song.scale = songScale;
          const key = beforeScore.timeline.keyChanges[0].key;
          key.mode = "custom";
          const missingKey = wrap(JSON.stringify(beforeScore));
          await assert.rejects(writeDraftCoreNoteSplits(missingKey.copyBytes(), await missingKey.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /Unresolved effectiveKeyScale/u);
          key.mode = "dorian";
          assert.deepEqual(JSON.parse(Buffer.from(reopened.score.original.copyBytes())).harmony, beforeScore.harmony);
          const harmonyTargets = beforeScore.harmony.scales[0].targets;
          beforeScore.harmony.scales[0].targets = [{ type: "chord", id: "missing-chord" }];
          const unresolved = wrap(JSON.stringify(beforeScore));
          await assert.rejects(writeDraftCoreNoteSplits(unresolved.copyBytes(), await unresolved.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /unresolved Harmony Scale target/u);
          beforeScore.harmony.scales[0].targets = harmonyTargets;
          beforeScore.harmony.scales[1].start = 299;
          const overlap = wrap(JSON.stringify(beforeScore));
          await assert.rejects(writeDraftCoreNoteSplits(overlap.copyBytes(), await overlap.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /Overlapping harmonyScales/u);
          beforeScore.harmony.scales[1].start = 300;
          beforeScore.harmony.scales[0].targets = [{ type: "note", id: "n2" }];
          const noteTarget = wrap(JSON.stringify(beforeScore));
          const targeted = await writeDraftCoreNoteSplits(noteTarget.copyBytes(), await noteTarget.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
          assert.deepEqual(JSON.parse(Buffer.from(targeted.output.copyBytes())).harmony.scales[0].targets,
            [{ type: "note", id: "n2" }, { type: "note", id: "n2.split" }]);
          const unchanged = await writeDraftCoreNoteSplits(noteTarget.copyBytes(), await noteTarget.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], Buffer.from("[]"), []);
          assert.deepEqual(unchanged.output.copyBytes(), noteTarget.copyBytes());
          beforeScore.harmony.scales[0].targets = [{ type: "clip", id: target.clipId }];
          beforeScore.performancePlans[0].visits[1].ordinal = 0;
          const invalid = wrap(JSON.stringify(beforeScore));
          await assert.rejects(writeDraftCoreNoteSplits(invalid.copyBytes(), await invalid.identify(), limits.maxExpandedBytes,
            target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /Visit ordinals/u);
        }
        if (outputGain === 12 || outputGain === 15) {
          const live = after.inspectLiveAudioComp("group", { unitDraw: 0.25 });
          assert.equal(live.source, "weighted");
          assert.deepEqual(live, before.inspectLiveAudioComp("group", { unitDraw: 0.25 }));
          const beforeJson = Buffer.from(before.readMember("production.json").copyBytes()).toString();
          const afterJson = Buffer.from(after.readMember("production.json").copyBytes()).toString();
          assert.equal(afterJson, beforeJson.replace(document.score.sha256, (await after.score.original.identify()).sha256));
        }
      }
      continue;
    }
    if (outputGain >= 8) {
      const report = await validateOstfpAudioTakeGroups(audio.copyBytes(), limits);
      assert.deepEqual(report.diagnostics.map(row => row.code), outputGain === 8 ? ["rendered-output-reuses-source-asset"] : []);
      const saved = writeOstfpNoteSplits(audio.copyBytes(), await audio.identify(), limits,
        target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
      if (outputGain === 8) {
        await assert.rejects(saved, /rendered-output-reuses-source-asset/u);
      } else {
        const before = await inspectOstfp(audio.copyBytes(), limits);
        const after = await inspectOstfp((await saved).copyBytes(), limits);
        assert.deepEqual(after.inspectPlaybackAt(920), before.inspectPlaybackAt(920));
        assert.deepEqual(after.resolveResource("production.json", "productionAsset", "memo").copyBytes(), wave.copyBytes());
        assert.deepEqual(after.resolveResource("production.json", "productionAsset", "render").copyBytes(), rendered.copyBytes());
        assert.deepEqual(after.score.original.copyBytes(), directSplit.output.copyBytes());
      }
      continue;
    }
    if (outputGain >= 3) {
      const report = await validateOstfpAudioTakeGroups(audio.copyBytes(), limits);
      assert.equal(report.diagnostics.some(row => row.code === "transition-output-coverage"), outputGain === 4);
      assert.equal(report.diagnostics.some(row => row.code === "crop-gain-differs"), outputGain === 6 || outputGain === 7);
      assert.equal(report.diagnostics.some(row => row.code === "crop-phase-differs" || row.code === "crop-fade-differs"), false);
      const save = writeOstfpNoteSplits(audio.copyBytes(), await audio.identify(), limits,
        target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
      if (outputGain === 3 || outputGain === 5) {
        const before = await inspectOstfp(audio.copyBytes(), limits);
        const reopened = await inspectOstfp((await save).copyBytes(), limits);
        assert.deepEqual(reopened.inspectPlaybackAt(920), before.inspectPlaybackAt(920));
        assert.deepEqual(reopened.readMember("source.wav").copyBytes(), wave.copyBytes());
      } else {
        await assert.rejects(save, /transition-output-coverage|must match its source frames, gain and fades/u);
      }
      continue;
    }
    const splitAudio = writeOstfpNoteSplits(audio.copyBytes(), await audio.identify(), limits,
      target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
    if (sampleRateHz === 0) {
      await assert.rejects(splitAudio, /Invalid Production audio source sampling metadata/u);
    } else if (takeStart === 801) {
      await assert.rejects(splitAudio, /candidate-outside-group/u);
    } else if (outputGain === 2) {
      await assert.rejects(splitAudio, /outputs must exactly cover its source intervals/u);
    } else if (outputGain === -3) {
      await assert.rejects(splitAudio, /Production Comp output must match its source frames, gain and fades/u);
    } else if (frameCount === 2) {
      await assert.rejects(splitAudio, /Invalid Production audio region channel, source frames or fades/u);
    } else {
      const reopened = await inspectOstfp((await splitAudio).copyBytes(), limits);
      assert.deepEqual(reopened.resolveResource("production.json", "productionAsset", "memo").copyBytes(), wave.copyBytes());
      assert.deepEqual(reopened.score.original.copyBytes(), directSplit.output.copyBytes());
      if (frameCount === 1) {
        const before = await inspectOstfp(audio.copyBytes(), limits);
        for (const tick of [799, 800, 920, 1040]) {
          assert.deepEqual(reopened.inspectPlaybackAt(tick), before.inspectPlaybackAt(tick));
        }
        assert.equal(reopened.inspectPlaybackAt(900).regions[0].id, "region");
        if (outputGain === 1) assert.deepEqual(reopened.inspectPlaybackAt(920).regions, []);
        if (takeStart === 800) assert.equal(reopened.playback.regions[0].selection, "candidate");
        if (outputGain === 0 || outputGain === 1) assert.equal(reopened.playback.regions[1].selection, "selected-comp");
      }
    }
  }
  const unboundManifest = JSON.parse(Buffer.from(originalRouting.readMember("manifest.json").copyBytes()));
  unboundManifest.bindings = [];
  const unbound = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(unboundManifest)),
    score, [["production.json", production], ["asset.bin", asset]], limits);
  assert.deepEqual((await inspectOstfpVelocityEditScope(unbound.copyBytes(), limits)).reviews[0].reasons, ["production-asset-unbound"]);
  await assert.rejects(writeOstfpNoteSplits(unbound.copyBytes(), await unbound.identify(), limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /companion review/u);
  const automation = reopenedSplit.inspectProductionAutomation(480);
  assert.deepEqual(automation, originalRouting.inspectProductionAutomation(480));
  assert.deepEqual(automation.map(lane => lane.value), [-6, false]);
  const splitProduction = reopenedSplit.readMember("production.json");
  assert.equal(Buffer.from(splitProduction.copyBytes()).toString(),
    productionText.replace(manifest.score.sha256, (await reopenedSplit.score.original.identify()).sha256));
  assert.equal(JSON.parse(Buffer.from(reopenedSplit.readMember("manifest.json").copyBytes())).documents[0].sha256,
    (await splitProduction.identify()).sha256);
  for (const busOutput of ["bus", "missing", null]) {
    const invalidRouting = JSON.parse(productionText);
    if (busOutput === null) invalidRouting.automation[1].target.sendId = "missing";
    else invalidRouting.channels[1].outputChannelId = busOutput;
    const invalidProduction = wrap(JSON.stringify(invalidRouting));
    const invalidArchive = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify({
      ...manifest, bindings: [productionBinding], documents: [{ id: "production", path: "production.json", role: "productionSession",
        family: "OSTF-Production-Session", version: "0.7.0", sha256: (await invalidProduction.identify()).sha256 }],
    })), score, [["production.json", invalidProduction], ["asset.bin", asset]], limits);
    if (busOutput === null) {
      await assert.rejects(writeOstfpNoteSplits(invalidArchive.copyBytes(), await invalidArchive.identify(), limits,
        target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), /ambiguous Production automation owner/u);
      continue;
    }
    await assert.rejects(writeOstfpNoteSplits(invalidArchive.copyBytes(), await invalidArchive.identify(), limits,
      target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]),
      error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && /companion review/u.test(error.message));
    assert.deepEqual((await inspectOstfpVelocityEditScope(invalidArchive.copyBytes(), limits)).reviews[0].reasons,
      ["production-routing-invalid"]);
  }
  const savedScaleRouting = await writeOstfpScaleAdditions(withRouting.copyBytes(), await withRouting.identify(), limits, 480, 960, proposal);
  const reopenedScaleRouting = await inspectOstfp(savedScaleRouting.copyBytes(), limits);
  const toolDocument = JSON.parse(productionText);
  toolDocument.channels[0].deviceIds = ["scale-slot", "velocity-slot"];
  toolDocument.devices = toolDocument.channels[0].deviceIds.map(id => ({
    id, role: "utility", enabled: true, bypass: true,
    plugin: { format: "vst3", pluginId: id, name: "Test utility" },
  }));
  const state = ByteSequence.capture(Uint8Array.of(0, 255, 42), 100000);
  const stateHash = (await state.identify()).sha256;
  toolDocument.devices[0].stateAssetId = "scale-state";
  toolDocument.devices[0].bypass = false;
  toolDocument.devices[0].onUnavailable = "preserveAndBypass";
  toolDocument.channels[0].deviceIds.push("synth-slot");
  toolDocument.devices.push({ id: "synth-slot", role: "instrument", enabled: true, bypass: false,
    plugin: { format: "vst3", pluginId: "synth", name: "Test instrument" },
    onUnavailable: "preserveAndSilence" });
  toolDocument.devices.reverse();
  toolDocument.assets.push({ id: "scale-state", purpose: "pluginState", uri: "state.bin", sha256: stateHash, byteLength: 3 });
  const toolProduction = wrap(JSON.stringify(toolDocument));
  const toolManifest = JSON.parse(Buffer.from(originalRouting.readMember("manifest.json").copyBytes()));
  toolManifest.documents[0].sha256 = (await toolProduction.identify()).sha256;
  toolManifest.assets.push({ id: "local-state", path: "state.bin", purpose: "pluginState",
    mediaType: "application/octet-stream", sha256: stateHash, sizeBytes: 3 });
  toolManifest.bindings.push({ documentPath: "production.json", resourceKind: "productionAsset",
    resourceId: "scale-state", assetId: "local-state" });
  const toolBundle = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(toolManifest)),
    score, [["production.json", toolProduction], ["asset.bin", asset], ["state.bin", state]], limits);
  const routedDraft = await sdk.migrateOstfpToNativeDraft(toolBundle.copyBytes(), limits);
  const { output: routedCandidate } = await sdk.migrateDraftOstfpToCandidate(routedDraft.output.copyBytes(), limits);
  const routedBefore = await sdk.inspectNativeOstfpCandidate(routedCandidate.copyBytes(), limits);
  const candidateBase = routedBefore.score.original;
  const referencedScore = JSON.parse(Buffer.from(candidateBase.copyBytes()));
  referencedScore.harmony.scales.push({ id: "split-target", start: 800, duration: 240, tonic: authoredChord.root,
    intervals: [0, 2, 7], targets: [{ type: "note", id: "n2" }] });
  const referencedBytes = wrap(JSON.stringify(referencedScore));
  const referencedSplit = await writeDraftCoreNoteSplits(referencedBytes.copyBytes(), await referencedBytes.identify(),
    limits.maxExpandedBytes, target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  assert.deepEqual(JSON.parse(Buffer.from(referencedSplit.output.copyBytes())).harmony.scales[0].targets,
    [{ type: "note", id: "n2" }, { type: "note", id: "n2.split" }]);
  const candidateSplit = await writeDraftCoreNoteSplits(candidateBase.copyBytes(), await candidateBase.identify(),
    limits.maxExpandedBytes, target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]);
  const candidateZipIdentity = await routedCandidate.identify();
  const savedCandidateSplit = await writeOstfpNoteSplits(routedCandidate.copyBytes(), candidateZipIdentity, limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"], { candidate: true });
  const reopenedCandidateSplit = await sdk.inspectNativeOstfpCandidate(savedCandidateSplit.copyBytes(), limits);
  assert.deepEqual(reopenedCandidateSplit.score.original.copyBytes(), candidateSplit.output.copyBytes());
  assert.deepEqual(reopenedCandidateSplit.resolveResource("production.json", "productionAsset", "scale-state").copyBytes(), state.copyBytes());
  assert.deepEqual(readDraftScaleContext(reopenedCandidateSplit.score.original.copyBytes(), limits.maxExpandedBytes, 480, 960).chords,
    [authoredChord]);
  await assert.rejects(writeOstfpNoteSplits(savedCandidateSplit.copyBytes(), candidateZipIdentity, limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"], { candidate: true }),
  error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const candidateScore = routedBefore.score.original;
  const candidateScale = await writeDraftCoreScaleAdditions(candidateScore.copyBytes(), await candidateScore.identify(),
    limits.maxExpandedBytes, 480, 960, proposal);
  assert.deepEqual(readDraftScaleContext(candidateScore.copyBytes(), limits.maxExpandedBytes, 480, 960).chords, [authoredChord]);
  const routedScale = await writeOstfpScaleAdditions(routedCandidate.copyBytes(), await routedCandidate.identify(),
    limits, 480, 960, proposal, { candidate: true });
  const candidateHost = new sdk.DraftOstfpScaleHost(routedCandidate.copyBytes(), limits, { candidate: true });
  const candidateSelection = await candidateHost.select(480, 960);
  const candidateEdit = await candidateHost.stage(candidateSelection, proposal);
  const competingEdit = await candidateHost.stage(candidateSelection, proposal);
  assert.deepEqual(candidateHost.commit(candidateEdit).archive.copyBytes(), routedScale.copyBytes());
  assert.throws(() => candidateHost.commit(competingEdit), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  assert.deepEqual(candidateHost.undo().archive.copyBytes(), routedCandidate.copyBytes());
  const reopenedScale = await sdk.inspectNativeOstfpCandidate(routedScale.copyBytes(), limits);
  assert.deepEqual(reopenedScale.score.original.copyBytes(), candidateScale.output.copyBytes());
  assert.deepEqual(readDraftScaleContext(reopenedScale.score.original.copyBytes(), limits.maxExpandedBytes, 480, 960).scales, [scale]);
  assert.deepEqual(reopenedScale.resolveResource("production.json", "productionAsset", "scale-state").copyBytes(), state.copyBytes());
  await assert.rejects(writeOstfpScaleAdditions(routedScale.copyBytes(), await routedCandidate.identify(),
    limits, 480, 960, proposal, { candidate: true }), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const routedScope = await inspectOstfpVelocityEditScope(routedCandidate.copyBytes(), limits, { candidate: true });
  assert.deepEqual(routedScope, {
    archiveIdentity: await routedCandidate.identify(), packageReviewRequired: false, reviews: [],
  });
  const candidateMetadata = JSON.parse(Buffer.from(routedBefore.readMember("manifest.json").copyBytes()));
  candidateMetadata.metadata = { description: "Requires package review" };
  const withMetadata = writeStoredOstfp(routedBefore.scorePath, routedBefore.readMember("mimetype"),
    wrap(JSON.stringify(candidateMetadata)), routedBefore.score.original,
    routedBefore.memberPaths.filter(path => !["manifest.json", "mimetype", routedBefore.scorePath].includes(path))
      .map(path => [path, routedBefore.readMember(path)]), limits);
  const flagged = await inspectOstfpVelocityEditScope(withMetadata.copyBytes(), limits, { candidate: true });
  assert.equal(flagged.packageReviewRequired, true);
  await assert.rejects(writeOstfpNoteVelocities(withMetadata.copyBytes(), flagged.archiveIdentity, limits,
    target, selection, changes, { candidate: true }), error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
  const routedOutput = await writeOstfpNoteVelocities(routedCandidate.copyBytes(), await routedCandidate.identify(),
    limits, target, selection, changes, { candidate: true });
  const routedAfter = await sdk.inspectNativeOstfpCandidate(routedOutput.copyBytes(), limits);
  const beforeProductionBytes = routedBefore.readMember("production.json");
  const afterProductionBytes = routedAfter.readMember("production.json");
  const originalScoreDigest = (await routedBefore.score.original.identify()).sha256;
  const newScoreDigest = (await routedAfter.score.original.identify()).sha256;
  assert.notEqual(newScoreDigest, originalScoreDigest);
  assert.equal(Buffer.from(afterProductionBytes.copyBytes()).toString(),
    Buffer.from(beforeProductionBytes.copyBytes()).toString().replace(originalScoreDigest, newScoreDigest));
  assert.equal(JSON.parse(Buffer.from(routedAfter.readMember("manifest.json").copyBytes())).documents[0].sha256,
    (await afterProductionBytes.identify()).sha256);
  assert.deepEqual(routedAfter.resolveResource("production.json", "productionAsset", "memo").copyBytes(), asset.copyBytes());
  assert.deepEqual(routedAfter.resolveResource("production.json", "productionAsset", "scale-state").copyBytes(), state.copyBytes());
  assert.deepEqual(routedAfter.inspectProductionDeviceChain("channel").map(slot => [slot.deviceId, slot.enabled, slot.bypass, slot.onUnavailable]),
    [["scale-slot", true, false, "preserveAndBypass"], ["velocity-slot", true, true, null], ["synth-slot", true, false, "preserveAndSilence"]]);
  const discovered = mockComponent({ revisions: [1], operations: [
    { operation: "edit-scale", target: "harmony-range", requiredHostFeatures: ["edit-transaction"] },
  ] }).queryInterface(draftVst3ToolDiscoveryId);
  assert.deepEqual(negotiateDraftTool(host, discovered, "harmony-range", new Set(["edit-transaction"])),
    { revision: 1, operations: ["edit-scale"] });
  const savedTools = await writeOstfpScaleAdditions(toolBundle.copyBytes(), await toolBundle.identify(), limits, 480, 960, proposal);
  const reopenedTools = await inspectOstfp(savedTools.copyBytes(), limits);
  const chain = reopenedTools.inspectProductionDeviceChain("channel");
  assert.deepEqual(chain.map(slot => [slot.deviceId, slot.enabled, slot.bypass]), [
    ["scale-slot", true, false], ["velocity-slot", true, true], ["synth-slot", true, false],
  ]);
  assert.equal(chain[0].plugin.pluginId, "scale-slot");
  assert.equal(chain[0].state.status, "bound");
  assert.deepEqual(chain[0].stateBytes.copyBytes(), state.copyBytes());
  assert.equal(chain[1].stateBytes, null);
  assert.equal(chain[2].role, "instrument");
  assert.equal(chain[2].plugin.pluginId, "synth");
  assert.deepEqual(chain.map(slot => slot.onUnavailable), ["preserveAndBypass", null, "preserveAndSilence"]);
  assert.deepEqual(reopenedTools.resolveResource("production.json", "productionAsset", "scale-state").copyBytes(), state.copyBytes());
  toolManifest.bindings.pop();
  const unboundState = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(toolManifest)),
    score, [["production.json", toolProduction], ["asset.bin", asset], ["state.bin", state]], limits);
  const unresolvedSlot = (await inspectOstfp(unboundState.copyBytes(), limits)).inspectProductionDeviceChain("channel")[0];
  assert.equal(unresolvedSlot.state.status, "unbound");
  assert.equal(unresolvedSlot.stateBytes, null);
  assert.ok((await inspectOstfpVelocityEditScope(unboundState.copyBytes(), limits)).reviews[0].reasons.includes("production-plugin-state-unresolved"));
  assert.deepEqual(reopenedTools.score.original.copyBytes(), scalePackage.score.original.copyBytes());
  assert.equal(Buffer.from(reopenedTools.readMember("production.json").copyBytes()).toString(),
    JSON.stringify(toolDocument).replace(manifest.score.sha256, (await reopenedTools.score.original.identify()).sha256));
  assert.deepEqual(reopenedScaleRouting.score.original.copyBytes(), scalePackage.score.original.copyBytes());
  assert.deepEqual(reopenedScaleRouting.readMember("asset.bin").copyBytes(), asset.copyBytes());
  const scaleProduction = reopenedScaleRouting.readMember("production.json");
  assert.equal(Buffer.from(scaleProduction.copyBytes()).toString(),
    productionText.replace(manifest.score.sha256, (await reopenedScaleRouting.score.original.identify()).sha256));
  assert.equal(JSON.parse(Buffer.from(reopenedScaleRouting.readMember("manifest.json").copyBytes())).documents[0].sha256,
    (await scaleProduction.identify()).sha256);
  assert.deepEqual(await inspectOstfpVelocityEditScope(withRouting.copyBytes(), limits), {
    archiveIdentity: await withRouting.identify(), packageReviewRequired: false, reviews: [],
  });
  const savedRouting = await writeOstfpNoteVelocities(withRouting.copyBytes(), await withRouting.identify(), limits,
    target, selection, changes);
  const routing = await inspectOstfp(savedRouting.copyBytes(), limits);
  const updatedProduction = routing.readMember("production.json");
  assert.equal(Buffer.from(updatedProduction.copyBytes()).toString(), productionText.replace(manifest.score.sha256, pinned.score.sha256));
  assert.equal(JSON.parse(Buffer.from(routing.readMember("manifest.json").copyBytes())).documents[0].sha256,
    (await updatedProduction.identify()).sha256);
  assert.deepEqual(routing.readMember("asset.bin").copyBytes(), asset.copyBytes());
  const opaqueSettings = [{ class: "fixture-tool", name: "Fixture", state: "opaque", enabled: false }];
  const hostProduction = wrap(JSON.stringify({ ...JSON.parse(productionText),
    hostExtensions: [{ namespace: "org.example.host", version: "1.0", data: { opaqueSettings } }] }, null, 2));
  const hostManifest = JSON.parse(Buffer.from((await inspectOstfp(withRouting.copyBytes(), limits)).readMember("manifest.json").copyBytes()));
  hostManifest.documents[0].sha256 = (await hostProduction.identify()).sha256;
  const hostArchive = writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"), wrap(JSON.stringify(hostManifest)),
    score, [["production.json", hostProduction], ["asset.bin", asset]], limits);
  const extension = await inspectOstfpProductionHostExtension(hostArchive.copyBytes(), limits, "org.example.host", "1.0");
  assert.deepEqual(extension.data, { opaqueSettings });
  assert.deepEqual(extension.production.copyBytes(), hostProduction.copyBytes());
  assert.deepEqual(extension.original.copyBytes(), hostArchive.copyBytes());
  assert.equal(extension.inspectionScope, "package");
  const migrationReview = await sdk.extractOstfpMigrationReviewCompanions(hostArchive.copyBytes(), limits, hostProduction.byteLength);
  assert.deepEqual(migrationReview.original.copyBytes(), hostArchive.copyBytes());
  assert.deepEqual(migrationReview.originalIdentity, await hostArchive.identify());
  assert.equal(migrationReview.entries.length, 1);
  assert.deepEqual(migrationReview.entries[0].blocker, { code: "draft-production-review-required", path: "production.json" });
  assert.deepEqual(migrationReview.entries[0].bytes.copyBytes(), hostProduction.copyBytes());
  await assert.rejects(sdk.extractOstfpMigrationReviewCompanions(hostArchive.copyBytes(), limits, hostProduction.byteLength - 1),
    error => error.diagnostic.code === "SDK.RESOURCE_LIMIT");
  await assert.rejects(sdk.migrateOstfpToNativeDraft(hostArchive.copyBytes(), limits),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
  const candidateManifest = JSON.parse(Buffer.from(routedBefore.readMember("manifest.json").copyBytes()));
  const candidateProduction = wrap(JSON.stringify({ ...JSON.parse(Buffer.from(routedBefore.readMember("production.json").copyBytes())),
    hostExtensions: [{ namespace: "org.example.host", version: "1.0", data: { opaqueSettings } }] }));
  candidateManifest.documents[0].sha256 = (await candidateProduction.identify()).sha256;
  const hostCandidate = writeStoredOstfp(routedBefore.scorePath, routedBefore.readMember("mimetype"),
    wrap(JSON.stringify(candidateManifest)), routedBefore.score.original,
    routedBefore.memberPaths.filter(path => !["manifest.json", "mimetype", routedBefore.scorePath].includes(path))
      .map(path => [path, path === "production.json" ? candidateProduction : routedBefore.readMember(path)]), limits);
  const candidateExtension = await inspectOstfpProductionHostExtension(hostCandidate.copyBytes(), limits,
    "org.example.host", "1.0", { candidate: true });
  assert.deepEqual(candidateExtension.data, { opaqueSettings });
  assert.deepEqual(candidateExtension.production.copyBytes(), candidateProduction.copyBytes());
  assert.deepEqual(candidateExtension.original.copyBytes(), hostCandidate.copyBytes());
  assert.equal(await inspectOstfpProductionHostExtension(hostCandidate.copyBytes(), limits,
    "org.example.host", "2.0", { candidate: true }), null);
  await assert.rejects(writeOstfpNoteVelocities(hostCandidate.copyBytes(), await hostCandidate.identify(),
    limits, target, selection, changes, { candidate: true }), error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
  await assert.rejects(sdk.projectCandidateOstfpToBaseline(hostCandidate.copyBytes(), limits),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && /host extensions require separate projection review/u.test(error.message));
  const replacementData = { opaqueSettings: [], future: { marker: "retained" } };
  const reviewedPayload = Buffer.from(JSON.stringify(replacementData));
  const sourcePin = await hostArchive.identify();
  const targetPin = await routedCandidate.identify();
  const transferred = await sdk.transferReviewedProductionHostExtension(hostArchive.copyBytes(), sourcePin,
    routedCandidate.copyBytes(), targetPin, limits, "org.example.host", "1.0", reviewedPayload);
  const transferredExtension = await inspectOstfpProductionHostExtension(transferred.copyBytes(), limits,
    "org.example.host", "1.0", { candidate: true });
  assert.deepEqual(transferredExtension.data, replacementData);
  assert.deepEqual((await sdk.inspectNativeOstfpCandidate(transferred.copyBytes(), limits)).score.original.copyBytes(),
    routedBefore.score.original.copyBytes());
  for (const [oldSource, oldTarget] of [[targetPin, targetPin], [sourcePin, sourcePin]]) {
    await assert.rejects(sdk.transferReviewedProductionHostExtension(hostArchive.copyBytes(), oldSource,
      routedCandidate.copyBytes(), oldTarget, limits, "org.example.host", "1.0", reviewedPayload),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  }
  const added = await sdk.addCandidateProductionHostExtension(routedCandidate.copyBytes(), await routedCandidate.identify(),
    limits, "org.example.new-tool", "1", Buffer.from(JSON.stringify(replacementData)));
  const addedIdentity = await added.identify();
  assert.deepEqual((await inspectOstfpProductionHostExtension(added.copyBytes(), limits, "org.example.new-tool", "1",
    { candidate: true })).data, replacementData);
  await assert.rejects(sdk.addCandidateProductionHostExtension(added.copyBytes(), addedIdentity, limits,
    "org.example.new-tool", "1", Buffer.from("{}")), error => error.diagnostic.code === "SDK.INVALID_ARGUMENT");
  const removed = await sdk.removeCandidateProductionHostExtension(added.copyBytes(), addedIdentity, limits, "org.example.new-tool", "1");
  assert.equal(await inspectOstfpProductionHostExtension(removed.copyBytes(), limits, "org.example.new-tool", "1", { candidate: true }), null);
  assert.deepEqual((await sdk.inspectNativeOstfpCandidate(removed.copyBytes(), limits)).score.original.copyBytes(),
    routedBefore.score.original.copyBytes());
  const hostIdentity = await hostCandidate.identify();
  const updatedHostCandidate = await sdk.replaceCandidateProductionHostExtension(hostCandidate.copyBytes(),
    hostIdentity, limits, "org.example.host", "1.0", Buffer.from(JSON.stringify(replacementData)));
  const updatedHost = await sdk.inspectNativeOstfpCandidate(updatedHostCandidate.copyBytes(), limits);
  assert.deepEqual(updatedHost.score.original.copyBytes(), routedBefore.score.original.copyBytes());
  assert.deepEqual(updatedHost.readMember("state.bin").copyBytes(), state.copyBytes());
  const updatedExtension = await inspectOstfpProductionHostExtension(updatedHostCandidate.copyBytes(),
    limits, "org.example.host", "1.0", { candidate: true });
  assert.deepEqual(updatedExtension.data, replacementData);
  await assert.rejects(sdk.replaceCandidateProductionHostExtension(updatedHostCandidate.copyBytes(), hostIdentity,
    limits, "org.example.host", "1.0", Buffer.from("{}")), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const legacyScore = wrap(Buffer.from(score.copyBytes()).toString().replace('"5.4.0"', '"5.1.0"'));
  const legacyPin = { formatVersion: "5.1.0", sha256: (await legacyScore.identify()).sha256 };
  const legacyProduction = wrap(JSON.stringify({ ...JSON.parse(Buffer.from(hostProduction.copyBytes())),
    profileVersion: "0.4.0", score: legacyPin }));
  const legacyManifest = { ...hostManifest, packageVersion: "1.1.0",
    score: { ...hostManifest.score, version: "5.1.0", sha256: legacyPin.sha256 },
    documents: [{ ...hostManifest.documents[0], version: "0.4.0", sha256: (await legacyProduction.identify()).sha256 }] };
  const legacyPackage = document => writeStoredOstfp("score.ostf", wrap("application/vnd.ostf-project+zip"),
    wrap(JSON.stringify(legacyManifest)), legacyScore, [["production.json", document], ["asset.bin", asset]], limits);
  const legacy = await inspectOstfpProductionHostExtension(legacyPackage(legacyProduction).copyBytes(), limits, "org.example.host", "1.0");
  assert.equal(legacy.inspectionScope, "legacy-production");
  assert.deepEqual(legacy.data, { opaqueSettings });
  const alteredProduction = wrap(Buffer.concat([Buffer.from(legacyProduction.copyBytes()), Buffer.from(" ")]));
  await assert.rejects(inspectOstfpProductionHostExtension(legacyPackage(alteredProduction).copyBytes(), limits, "org.example.host", "1.0"),
    error => error.diagnostic.code === "SDK.INVALID_MANIFEST");
  assert.equal(await inspectOstfpProductionHostExtension(hostArchive.copyBytes(), limits, "org.example.host", "2.0"), null);
  await assert.rejects(writeOstfpNoteSplits(hostArchive.copyBytes(), await hostArchive.identify(), limits,
    target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]), error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
  await assert.rejects(writeOstfpScaleAdditions(hostArchive.copyBytes(), await hostArchive.identify(), limits, 480, 960, proposal),
    error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
  await assert.rejects(writeOstfpNoteVelocities(edited.copyBytes(), identity, limits, target, selection, changes),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
  const reviewCases = JSON.parse(readFileSync(new URL("../../fixtures/tool-velocity-review-cases.json", import.meta.url)));
  for (const [name, reviews] of Object.entries(reviewCases)) {
    const fixture = new URL(`../../../reference/ostf-5.4.0/examples/${name}.ostfp`, import.meta.url);
    if (existsSync(fixture)) {
      const companion = readFileSync(fixture);
      await assert.rejects(writeOstfpNoteSplits(companion, await wrap(companion).identify(), limits,
        target.trackId, target.clipId, ["n2"], splitProposal, ["n2.split"]),
        error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT" && /companion review/u.test(error.message));
      assert.deepEqual((await inspectOstfpVelocityEditScope(companion, limits)).reviews, reviews);
      await assert.rejects(writeOstfpScaleAdditions(companion, await wrap(companion).identify(), limits, 480, 960, proposal),
        error => error.diagnostic.code === "SDK.UNSUPPORTED_FORMAT");
      await assert.rejects(writeOstfpNoteVelocities(companion, await wrap(companion).identify(), limits, target, selection, changes),
        error => {
          assert.ok(error instanceof OstfpVelocityEditReviewError);
          assert.equal(error.diagnostic.code, "SDK.UNSUPPORTED_FORMAT");
          assert.deepEqual(error.reviews, reviews);
          return true;
        });
    }
  }
});
