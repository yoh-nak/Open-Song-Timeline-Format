// Adapt the SDK reference host to the external Project Sync checker.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, encodeDraftToolProposalRequest,
  inspectNativeOstfpCandidate, parseDraftToolDescription, parseDraftVelocityChanges, writeOstfpNoteVelocities,
} from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const [workingFile, caseFile, directory] = process.argv.slice(2);
assert.ok(workingFile && caseFile && directory);
const selection = JSON.parse(await readFile(caseFile));
assert.equal(selection.mode, "project-sync");
assert.equal(selection.traceVersion, 1);
assert.equal(selection.operation, "edit-note-velocity");
assert.equal(selection.native.length, 2);
const { noteIds, operation, target } = selection;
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

const database = join(directory, "reference.sqlite");
const namespace = "score";
const stages = [];
const tools = new Map();
const project = artifact => views.get(artifact);
const snapshot = (reply, minimumRevision) => ({
  subscriptionId: reply.subscriptionId, minimumRevision, projectRevision: reply.projectRevision, view: decode(reply.view),
});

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
  const callTool = (...args) => execFileSync(process.execPath,
    [transport, ...selection.native, ...args], { timeout: 20_000, maxBuffer: 65536 });
  const descriptor = parseDraftToolDescription(callTool());
  const targetKind = "note-selection";
  const hostOffer = { revisions: [1], operations: [{ operation, target: targetKind, requiredHostFeatures: [] }] };
  const path = join(directory, "reference-proposal.json");
  const payload = Buffer.from(JSON.stringify(notes.map(note => ({ noteId: note.id, before: note.velocity ?? null }))));
  await writeFile(path, encodeDraftToolProposalRequest(hostOffer, descriptor, targetKind,
    new Set(["edit-transaction"]), operation, payload), { flag: "wx" });
  const proposal = ByteSequence.capture(callTool(path), limit);
  const changes = parseDraftVelocityChanges(proposal.copyBytes());
  const edit = new Map([[operation, async (artifact, input) => {
    const candidate = await writeOstfpNoteVelocities(artifact.copyBytes(), await artifact.identify(), limits,
      target, noteIds, parseDraftVelocityChanges(input.copyBytes()), { candidate: true });
    await prepare(candidate);
    return candidate;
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
    await session.save();
    await writeFile(join(directory, "saved.ostfp"), (await storage.read(namespace)).bytes.copyBytes(), { flag: "wx" });
    record(session, "save");

    session.undo();
    record(session, "undo");
    await assert.rejects(revise(pitch, "pitch-refused"),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    record(session, "denied", [], { attempt: {
      subscriptionId: pitch.subscriptionId, proposalId: "pitch-refused", outcome: "not-authorized", proposal: changes,
    } });
    session.redo();
    record(session, "redo");
  } finally {
    session?.close();
    storage.close();
  }
}

async function reopen() {
  const reader = new SqliteEfficientCheckpointStorage(database, limit);
  let reopened;
  try {
    const checkpoint = await reader.read(namespace);
    assert.ok(checkpoint, "Missing saved SQLite checkpoint");
    const stored = checkpoint.bytes;
    await prepare(stored);
    reopened = new ExternalOstfSession("reopened-reference-project", stored, project);
    record(reopened, "reopen", [attach("editor", reopened.join("note")), attach("observer", reopened.join("pitch"))]);
    await writeFile(join(directory, "reopened.ostfp"), reopened.exportSnapshot().artifact.copyBytes(), { flag: "wx" });
  } finally {
    reopened?.close();
    reader.close();
  }
}

const phase = process.argv[5];
if (phase === "edit") {
  await editAndSave();
  process.stdout.write(JSON.stringify(stages));
} else if (phase === "reopen") {
  await reopen();
  process.stdout.write(JSON.stringify(stages));
} else {
  assert.equal(phase, undefined);
  const script = fileURLToPath(import.meta.url);
  const run = worker => JSON.parse(execFileSync(process.execPath,
    [script, workingFile, caseFile, directory, worker],
    { timeout: 45_000, maxBuffer: limit, stdio: ["ignore", "pipe", "inherit"] }));

  // Wait for the editing process to exit before starting the SQLite reader.
  const editStages = run("edit");
  const reopenStages = run("reopen");
  assert.deepEqual(await readFile(join(directory, "reopened.ostfp")), await readFile(join(directory, "saved.ostfp")));
  await writeFile(join(directory, "project-sync.json"),
    JSON.stringify({ traceVersion: 1, stages: [...editStages, ...reopenStages] }), { flag: "wx" });
}
