import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { mkdtemp, readFile, rm, rmdir, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { DraftVelocityHost, draftVst3ToolDiscoveryId, inspectCore, negotiateDraftTool, writeDraftCoreNoteVelocities } from "../dist/index.js";

test("OSTF Tools negotiation matches cross-SDK vectors", () => {
  const fixture = JSON.parse(readFileSync(new URL("../../fixtures/tool-negotiation-cases.json", import.meta.url)));
  assert.equal(draftVst3ToolDiscoveryId, fixture.discoveryId);
  for (const row of fixture.cases) {
    assert.deepEqual(negotiateDraftTool(
      { ...fixture.host, revisions: row.hostRevisions ?? fixture.host.revisions },
      { ...fixture.tool, revisions: row.toolRevisions ?? fixture.tool.revisions },
      row.target, new Set(row.features),
    ), row.agreement);
  }
});

const velocity = { operation: "edit-note-velocity", target: "note-selection", requiredHostFeatures: ["edit-transaction"] };
const scale = { operation: "edit-scale", target: "harmony-range", requiredHostFeatures: ["edit-transaction"] };
const host = { revisions: [1, 2], operations: [velocity, scale] };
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
  const pending = host.stage(scope, changes);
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

test("standalone Core saves and reopens scoped Velocity Shaper changes without rewriting unrelated tokens", async () => {
  const { core } = JSON.parse(readFileSync(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url)));
  const track = core.tracks[0], clip = track.clips[0];
  clip.notes = [
    { ...clip.notes[0], id: "n1", velocity: 60, velocityDeviation: 5 },
    { ...clip.notes[0], id: "n2", start: 800 },
    { ...clip.notes[0], id: "untouched", start: 1200, velocity: 55 },
  ];
  const input = JSON.stringify(core, null, 2).replace('"velocity": 55', '"velocity": 5.5e1') + "\n";
  const selection = ["n1", "n2"];
  const target = { trackId: track.id, clipId: clip.id };
  const changes = [{ noteId: "n1", before: 60, after: 70 }, { noteId: "n2", before: null, after: 50 }];
  const result = writeDraftCoreNoteVelocities(Buffer.from(input), 100000, target, selection, changes);
  assert.equal(Buffer.from(result.original.copyBytes()).toString(), input);
  const expected = input.replace('"velocity": 60', '"velocity": 70').replace('"id": "n2"', '"id": "n2","velocity":50');
  assert.equal(Buffer.from(result.output.copyBytes()).toString(), expected);
  const draft = input.replace('"version": "5.4.0"', '"version": "6.0.0-draft.1"');
  const draftResult = writeDraftCoreNoteVelocities(Buffer.from(draft), 100000, target, selection, changes);
  assert.equal(draftResult.inspection.version, "6.0.0-draft.1");
  assert.equal(Buffer.from(draftResult.output.copyBytes()).toString(), expected.replace('"version": "5.4.0"', '"version": "6.0.0-draft.1"'));
  const directory = await mkdtemp(join(tmpdir(), "ostf-tool-core-"));
  try {
    const path = join(directory, "edited.ostf");
    await writeFile(path, result.output.copyBytes(), { flag: "wx" });
    const reopened = inspectCore(await readFile(path), 100000);
    const notes = JSON.parse(Buffer.from(reopened.original.copyBytes())).tracks[0].clips[0].notes;
    assert.deepEqual(notes, [{ ...clip.notes[0], velocity: 70 }, { ...clip.notes[1], velocity: 50 }, clip.notes[2]]);
  } finally {
    await rm(join(directory, "edited.ostf"), { force: true });
    await rmdir(directory);
  }
  assert.throws(() => writeDraftCoreNoteVelocities(result.output.copyBytes(), 100000, target, selection, changes),
    error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
});
