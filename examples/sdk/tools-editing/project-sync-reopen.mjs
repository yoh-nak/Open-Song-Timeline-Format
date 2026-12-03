import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import { readFileSync } from "node:fs";
import {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, inspectNativeOstfpCandidate, replaceCandidateScoreTitle,
} from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const [database, key] = process.argv.slice(2);
const witness = JSON.parse(readFileSync(0, "utf8"));
assert.notEqual(process.pid, witness.previousPid);
const limit = 1_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 32 };
const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limit);
const store = new SqliteEfficientCheckpointStorage(database, limit);
let session;
try {
  const checkpoint = await store.read(key);
  assert.equal(checkpoint.revision, witness.storageRevision);
  const archive = await inspectNativeOstfpCandidate(checkpoint.bytes.copyBytes(), limits);
  const audio = archive.resolveResource("production.json", "productionAsset", "source-audio");
  const project = opened => {
    const score = JSON.parse(Buffer.from(opened.score.original.copyBytes()));
    const track = score.tracks.find(item => item.id === witness.trackId);
    const clip = track.clips.find(item => item.id === witness.clipId);
    const note = clip.notes.find(item => item.id === witness.noteId);
    assert.ok(note);
    return new Map([
      ["title", encode({ title: score.song.title })],
      ["notes", encode({ notes: [note] })],
    ]);
  };
  let views = project(archive);
  session = new ExternalOstfSession(randomUUID(), checkpoint.bytes, () => views);
  const clients = new Map();
  const titleEdits = new Map([["edit-title", async (artifact, payload) => {
    const { output } = await replaceCandidateScoreTitle(
      artifact.copyBytes(), limits, JSON.parse(Buffer.from(payload.copyBytes())),
    );
    const edited = await inspectNativeOstfpCandidate(output.copyBytes(), limits);
    assert.deepEqual(edited.resolveResource("production.json", "productionAsset", "source-audio").copyBytes(), audio.copyBytes());
    views = project(edited);
    return output;
  }]]);
  const subscriptions = {};
  for (const [scope, former] of Object.entries(witness.notices)) {
    const snapshot = session.join(scope, scope === "title" ? titleEdits : undefined);
    assert.equal(snapshot.projectRevision, 1);
    assert.notEqual(snapshot.subscriptionId, former.subscriptionId);
    const client = new ProjectSyncClient(snapshot);
    clients.set(scope, client);
    assert.equal(client.notify(former), false);
    assert.equal(client.readRequest(), undefined);
    assert.throws(() => session.read(former.subscriptionId, 1),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    subscriptions[scope] = {
      id: snapshot.subscriptionId, revision: snapshot.projectRevision,
      value: JSON.parse(Buffer.from(client.snapshot.view.copyBytes())),
    };
  }
  assert.throws(() => session.undo(), /No edit to undo/);
  assert.throws(() => session.redo(), /No edit to redo/);
  assert.equal(await session.apply(subscriptions.title.id, 1, "reopened-title", "edit-title", encode(witness.titleAfterReopen)), 2);
  const updated = {};
  for (const [scope, client] of clients) {
    const notice = session.notice(subscriptions[scope].id, 1);
    assert.equal(client.notify(notice), true);
    assert.equal(client.notify(witness.notices[scope]), false);
    const request = client.readRequest();
    assert.equal(request.projectRevision, 2);
    assert.equal(client.accept(session.read(request.subscriptionId, request.projectRevision)), true);
    updated[scope] = { revision: client.snapshot.projectRevision, value: JSON.parse(Buffer.from(client.snapshot.view.copyBytes())) };
  }
  assert.equal(updated.title.value.title, witness.titleAfterReopen);
  assert.deepEqual(updated.notes.value, subscriptions.notes.value);
  assert.equal(session.savedRevision, 1);
  const after = await store.read(key);
  assert.equal(after.revision, checkpoint.revision);
  assert.deepEqual(after.bytes.copyBytes(), checkpoint.bytes.copyBytes());
  process.stdout.write(JSON.stringify({
    storageRevision: checkpoint.revision,
    packageIdentity: await checkpoint.bytes.identify(),
    audioIdentity: await audio.identify(),
    subscriptions,
    updated,
  }));
} finally {
  session?.close();
  store.close();
}
