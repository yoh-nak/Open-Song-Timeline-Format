// Adapt the SDK reference host to the external Project Sync checker.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { sdkModule } from "./reference-sdk.mjs";

const {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, encodeDraftToolProposalRequest,
  inspectNativeOstfpCandidate, parseDraftToolDescription, parseDraftVelocityChanges, writeOstfpNoteVelocities,
} = await import(sdkModule("index.js"));
const { SqliteEfficientCheckpointStorage } = await import(sdkModule("../storage/sqlite.mjs"));

const [workingFile, caseFile, directory] = process.argv.slice(2);
assert.ok(workingFile && caseFile && directory);
const selection = JSON.parse(await readFile(caseFile));
assert.equal(selection.mode, "project-sync");
assert.ok([1, 2, 3, 4, 5].includes(selection.traceVersion));
assert.equal(selection.operation, "edit-note-velocity");
assert.equal(selection.native.length, 2);
const { noteIds, operation, target } = selection;
const journal = selection.hostTransactions;
if (journal) assert.equal(selection.traceVersion, 5);
const limit = 1_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 32 };
const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limit);
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));
const views = new WeakMap();

async function prepare(artifact) {
  const { score } = await inspectNativeOstfpCandidate(artifact.copyBytes(), limits);
  const track = decode(score.original).tracks.find(row => row.id === target.trackId);
  const clip = track.clips.find(row => row.id === target.clipId);
  const notes = noteIds.map(id => clip.notes.find(note => note.id === id));
  assert.ok(notes.every(Boolean));
  views.set(artifact, new Map([
    ["note", encode({ notes: [notes[0]] })],
    ["pitch", encode({ pitch: notes[0].pitch })],
  ]));
  return notes;
}

async function editVelocity(artifact, input) {
  const candidate = await writeOstfpNoteVelocities(artifact.copyBytes(), await artifact.identify(), limits,
    target, noteIds, parseDraftVelocityChanges(input.copyBytes()), { candidate: true });
  await prepare(candidate);
  return candidate;
}

const database = join(directory, "reference.sqlite");
const namespace = "score";
const stages = [];
const checkpoints = {};
const transactions = [];
const tools = new Map();
const project = artifact => views.get(artifact);
const snapshot = (reply, minimumRevision) => ({
  subscriptionId: reply.subscriptionId, minimumRevision, projectRevision: reply.projectRevision, view: decode(reply.view),
});

function observeTransaction(host, stage, details) {
  if (journal) transactions.push({ stage, projectRevision: host.revision, ...details });
}

async function exportCheckpoint(host, stage, name, checkpoint, attempt) {
  const bytes = checkpoint.bytes.copyBytes();
  await writeFile(join(directory, name), bytes, { flag: "wx" });
  if (selection.traceVersion === 5) {
    checkpoints[name] = { revision: checkpoint.revision, sha256: createHash("sha256").update(bytes).digest("hex") };
    const { revision: storageRevision, sha256 } = checkpoints[name];
    observeTransaction(host, stage, { export: name, storageRevision, sha256, ...attempt });
  }
}

function attach(slot, initial) {
  tools.set(slot, new ProjectSyncClient(initial));
  return snapshot(initial, initial.projectRevision);
}

function record(host, stage, reads = [], extra = {}) {
  const subscriptions = {};
  const notices = [];
  for (const [slot, client] of tools) {
    const current = client.snapshot;
    subscriptions[slot] = current.subscriptionId;
    const notice = host.notice(current.subscriptionId, current.projectRevision);
    if (!notice) continue;
    notices.push(notice);
    assert.equal(client.notify(notice), true);
    const request = client.readRequest();
    const reply = host.read(request.subscriptionId, request.projectRevision);
    assert.equal(client.accept(reply), true);
    reads.push(snapshot(reply, request.projectRevision));
  }
  stages.push({ stage, revision: host.revision, subscriptions, notices, reads, ...extra });
}

async function editAndSave() {
  const original = ByteSequence.capture(await readFile(workingFile), limit);
  const notes = await prepare(original);
  const transport = fileURLToPath(new URL("./vst3-transport.mjs", import.meta.url));
  const nativeState = selection.vst3State ? [selection.vst3State.classId, selection.vst3State.path] : [];
  const callTool = (request = "") => execFileSync(process.execPath,
    [transport, ...selection.native, request, ...nativeState], { timeout: 20_000, maxBuffer: 65536 });
  const descriptorBytes = callTool();
  const descriptor = parseDraftToolDescription(descriptorBytes);
  const targetKind = "note-selection";
  const hostOffer = { revisions: [1], operations: [{ operation, target: targetKind, requiredHostFeatures: [] }] };
  const path = join(directory, selection.captureVst3Wire ? "vst3-request.json" : "reference-proposal.json");
  const payload = Buffer.from(JSON.stringify(notes.map(note => ({ noteId: note.id, before: note.velocity ?? null }))));
  await writeFile(path, encodeDraftToolProposalRequest(hostOffer, descriptor, targetKind,
    new Set(["edit-transaction"]), operation, payload), { flag: "wx" });
  const proposal = ByteSequence.capture(callTool(path), limit);
  const changes = parseDraftVelocityChanges(proposal.copyBytes());
  if (selection.captureVst3Wire) {
    await writeFile(join(directory, "vst3-descriptor.json"), descriptorBytes, { flag: "wx" });
    await writeFile(join(directory, "vst3-proposal.json"), proposal.copyBytes(), { flag: "wx" });
  }
  let editCalls = 0;
  const edit = new Map([[operation, async (artifact, input) => {
    editCalls++;
    return editVelocity(artifact, input);
  }]]);

  const storage = new SqliteEfficientCheckpointStorage(database, limit);
  let session;
  try {
    assert.equal((await storage.replace(namespace, undefined, original)).state, "saved");
    let head = await storage.read(namespace);
    session = new ExternalOstfSession("reference-project", original, project, async (expected, next) => {
      assert.deepEqual(expected.copyBytes(), head.bytes.copyBytes());
      const result = await storage.replace(namespace, head.revision, next);
      if (result.state !== "saved") return false;
      head = { revision: result.revision, bytes: next };
      return true;
    });
    const editor = session.join("note", edit);
    const observer = session.join("note");
    record(session, "open", [attach("editor", editor), attach("observer", observer)]);

    const revise = (grant, proposalId) => session.apply(grant.subscriptionId, session.revision, proposalId, operation, proposal);
    await revise(editor, "velocity-edit");
    observeTransaction(session, "edit", { proposalId: "velocity-edit", outcome: "committed" });
    record(session, "edit", [], { attempt: {
      subscriptionId: editor.subscriptionId, proposalId: "velocity-edit", outcome: "committed", proposal: changes,
    } });
    const retiredNotice = session.notice(observer.subscriptionId, observer.projectRevision);
    const retiredReply = session.read(observer.subscriptionId, retiredNotice.projectRevision);
    tools.get("observer").disconnect();
    const pitch = session.replaceSubscription(observer.subscriptionId, "pitch");
    record(session, "narrow", [attach("observer", pitch)]);

    assert.equal(tools.get("observer").notify(retiredNotice), false);
    assert.equal(tools.get("observer").accept(retiredReply), false);
    assert.throws(() => session.read(observer.subscriptionId, retiredNotice.projectRevision),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    record(session, "late", [], { replayed: {
      notice: retiredNotice, reply: {
        subscriptionId: retiredReply.subscriptionId, projectRevision: retiredReply.projectRevision,
        view: decode(retiredReply.view),
      },
    } });
    async function saveExport(stage, name) {
      const revision = session.revision;
      const prior = await storage.read(namespace);
      await session.save();
      const checkpoint = await storage.read(namespace);
      assert.equal(checkpoint.revision, (BigInt(prior.revision) + 1n).toString());
      assert.equal(session.revision, revision);
      await exportCheckpoint(session, stage, name, checkpoint);
      return checkpoint;
    }

    await saveExport("save", "saved.ostfp");
    record(session, "save");

    session.undo();
    record(session, "undo");
    const undone = selection.traceVersion >= 2 ? await saveExport("undo", "undone.ostfp") : null;
    async function exportUnchanged(stage, name, attempt) {
      const current = await storage.read(namespace);
      assert.equal(current.revision, undone.revision);
      await exportCheckpoint(session, stage, name, current, attempt);
    }
    if (selection.traceVersion >= 3) {
      const before = session.exportSnapshot().artifact.copyBytes();
      await assert.rejects(session.apply(editor.subscriptionId, 1, "stale-velocity-edit", operation, proposal),
        error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
      assert.equal(editCalls, 1);
      assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), before);
      record(session, "stale", [], { attempt: {
        subscriptionId: editor.subscriptionId, proposalId: "stale-velocity-edit", baseRevision: 1,
        outcome: "stale-revision", proposal: changes,
      } });
      await exportUnchanged("stale", "stale.ostfp", { proposalId: "stale-velocity-edit", outcome: "stale-revision" });
    }
    await assert.rejects(revise(pitch, "pitch-refused"),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    record(session, "denied", [], { attempt: {
      subscriptionId: pitch.subscriptionId, proposalId: "pitch-refused", outcome: "not-authorized", proposal: changes,
    } });
    if (undone) await exportUnchanged("denied", "denied.ostfp", { proposalId: "pitch-refused", outcome: "not-authorized" });
    session.redo();
    record(session, "redo");
    if (undone) await saveExport("redo", "redone.ostfp");
  } finally {
    session?.close();
    storage.close();
  }
}

async function reopen(previousEditor) {
  const reader = new SqliteEfficientCheckpointStorage(database, limit);
  let reopened;
  try {
    const checkpoint = await reader.read(namespace);
    assert.ok(checkpoint, "Missing saved SQLite checkpoint");
    const stored = checkpoint.bytes;
    const notes = await prepare(stored);
    reopened = new ExternalOstfSession("reopened-reference-project", stored, project);
    let editCalls = 0;
    const edits = new Map([[operation, async (artifact, input) => {
      editCalls++;
      return editVelocity(artifact, input);
    }]]);
    const currentEditor = reopened.join("note", edits);
    record(reopened, "reopen", [attach("editor", currentEditor), attach("observer", reopened.join("pitch"))]);
    assert.deepEqual(reopened.exportSnapshot().artifact.copyBytes(), stored.copyBytes());
    await exportCheckpoint(reopened, "reopen", "reopened.ostfp", checkpoint);
    if (selection.traceVersion >= 4) {
      assert.ok(previousEditor && previousEditor !== currentEditor.subscriptionId);
      const proposal = [{ noteId: notes[0].id, before: notes[0].velocity, after: 80 }];
      const baseRevision = reopened.revision;
      await assert.rejects(reopened.apply(previousEditor, baseRevision, "retired-velocity-edit", operation, encode(proposal)),
        error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
      assert.equal(editCalls, 0);
      assert.deepEqual(reopened.exportSnapshot().artifact.copyBytes(), stored.copyBytes());
      const after = await reader.read(namespace);
      assert.equal(after.revision, checkpoint.revision);
      assert.deepEqual(after.bytes.copyBytes(), stored.copyBytes());
      record(reopened, "retired", [], { attempt: {
        subscriptionId: previousEditor, proposalId: "retired-velocity-edit", baseRevision,
        outcome: "stale-subscription", proposal,
      } });
      await exportCheckpoint(reopened, "retired", "retired.ostfp", after,
        { proposalId: "retired-velocity-edit", outcome: "stale-subscription" });
    }
  } finally {
    reopened?.close();
    reader.close();
  }
}

const phase = process.argv[5];
if (phase === "edit") {
  await editAndSave();
  process.stdout.write(JSON.stringify({ stages, checkpoints, transactions }));
} else if (phase === "reopen") {
  await reopen(process.argv[6]);
  process.stdout.write(JSON.stringify({ stages, checkpoints, transactions }));
} else {
  assert.equal(phase, undefined);
  const script = fileURLToPath(import.meta.url);
  const run = (worker, ...args) => JSON.parse(execFileSync(process.execPath,
    [script, workingFile, caseFile, directory, worker, ...args],
    { timeout: 45_000, maxBuffer: limit, stdio: ["ignore", "pipe", "inherit"] }));

  // Wait for the editing process to exit before starting the SQLite reader.
  const editing = run("edit");
  const reopening = run("reopen", editing.stages[0].subscriptions.editor);
  const latest = selection.traceVersion >= 2 ? "redone.ostfp" : "saved.ostfp";
  assert.deepEqual(await readFile(join(directory, "reopened.ostfp")), await readFile(join(directory, latest)));
  const trace = { traceVersion: selection.traceVersion, stages: [...editing.stages, ...reopening.stages] };
  if (selection.traceVersion === 5) trace.checkpoints = { ...editing.checkpoints, ...reopening.checkpoints };
  await writeFile(join(directory, "project-sync.json"), JSON.stringify(trace), { flag: "wx" });
  if (journal) {
    const log = { format: "OSTF-Tools-Project-Sync-Host-Transactions", version: 1,
      hostBuild: journal.hostBuild, events: [...editing.transactions, ...reopening.transactions] };
    await writeFile(journal.path, JSON.stringify(log), { flag: "wx" });
  }
}
