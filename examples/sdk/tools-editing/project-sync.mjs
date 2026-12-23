import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const { ByteSequence, ExternalOstfSession, SdkError, writeDraftCoreScaleAdditions } = await import(sdkModule("index.js"));
const { ProjectSyncClient, ProjectSyncHost } = await import(sdkModule("tools-entry.js"));

const limit = 1_000_000;
const encode = data => ByteSequence.capture(Buffer.from(JSON.stringify(data)), limit);
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));
function* permutations(items) {
  if (!items.length) yield [];
  for (const item of items) {
    for (const rest of permutations(items.filter(value => value !== item))) yield [item, ...rest];
  }
}

function checkPublication() {
  const views = n => new Map([["score", encode(n)]]);
  const host = new ProjectSyncHost("test", views(1));
  const initial = host.subscribe("score");
  const id = initial.subscriptionId;
  const racing = views(99);
  racing[Symbol.iterator] = function* () {
    host.publishCommitted(1, views(2));
    yield* this.entries();
  };
  assert.throws(() => host.publishCommitted(1, racing), /revision changed/i);
  assert.equal(host.projectRevision, 2);
  assert.equal(decode(host.read(id, 2).view), 2);
  assert.throws(() => host.publishCommitted(2, new Map([["other", encode(9)]])), /read scopes/i);
  assert.equal(host.notice(id, 2), undefined);
  const replies = [host.read(id, 2)];
  for (let revision = 3; revision <= 5; revision++) {
    host.publishCommitted(revision - 1, views(revision));
    replies.push(host.read(id, revision));
  }
  for (const order of permutations(replies)) {
    const client = new ProjectSyncClient(initial);
    let latest = 1;
    for (const reply of order) {
      assert.equal(client.notify(reply), reply.projectRevision > latest);
      latest = Math.max(latest, reply.projectRevision);
    }
    assert.equal(client.snapshot, undefined);
    for (const reply of order.reverse()) assert.equal(client.accept(reply), reply.projectRevision === 5);
    assert.equal(decode(client.snapshot.view), 5);
  }
  const client = new ProjectSyncClient(initial);
  client.notify(replies[0]);
  assert.equal(client.accept({ ...replies[0], get view() {
    client.notify(host.notice(id, 1));
    return replies[0].view;
  } }), false);
  assert.equal(client.snapshot, undefined);
  assert.equal(client.accept(host.read(id, 5)), true);
}
checkPublication();

const score = JSON.parse(await readFile(new URL("../../6.0/a-path-into-the-chorus.ostf", import.meta.url)));
delete score.song.primaryLyricDocumentId;
for (const key of Object.keys(score.lyrics)) score.lyrics[key] = [];
const original = encode(score);
const narrow = encode(score.tracks[0].clips[1].notes);
const views = full => new Map([["score", full], ["notes", narrow]]);
const host = new ProjectSyncHost("open-a", views(original));
const other = new ProjectSyncHost("open-b", views(original));
const harmonyTool = host.subscribe("score");
const noteTool = host.subscribe("score");
const client = new ProjectSyncClient(noteTool);
const limitedTool = host.subscribe("notes");
const otherTool = other.subscribe("score");

const selectedNote = score.tracks[0].clips[1].notes[0].id;
const proposal = encode([{ id: "sync.scale", start: 480, duration: 480, tonic: { step: "A", alter: 0 },
  intervals: [0, 2, 3, 5, 7, 8, 10] }]);
const { output } = await writeDraftCoreScaleAdditions(original.copyBytes(), await original.identify(),
  limit, 480, 960, proposal.copyBytes());
const session = new ExternalOstfSession("open-external", original, views);
const grant = session.join("score", new Map([["edit-scale", () => output]]));
const invalidArgument = error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT";
for (const invalidScope of ["unknown-scope", {}, []]) {
  assert.throws(() => host.replaceSubscription(noteTool.subscriptionId, invalidScope), invalidArgument);
  assert.throws(() => session.replaceSubscription(grant.subscriptionId, invalidScope), invalidArgument);
}
assert.deepEqual(host.read(noteTool.subscriptionId, 1).view.copyBytes(), original.copyBytes());
assert.equal(session.revision, 1);
assert.equal(session.savedRevision, 1);
assert.equal(session.notice(grant.subscriptionId, 1), undefined);
assert.equal(await session.apply(grant.subscriptionId, 1, "scope-recovery", "edit-scale", proposal), 2);
assert.equal(await session.undo(), 3);
const oldReply = session.read(grant.subscriptionId, 3);
assert.deepEqual(oldReply.view.copyBytes(), original.copyBytes());
const oldClient = new ProjectSyncClient(oldReply);
const readGrant = session.replaceSubscription(grant.subscriptionId, "notes");
oldClient.disconnect();
assert.equal(oldClient.snapshot, undefined);
assert.equal(oldClient.accept(oldReply), false);
assert.notEqual(readGrant.subscriptionId, grant.subscriptionId);
assert.equal(readGrant.projectRevision, 3);
assert.deepEqual(readGrant.view.copyBytes(), narrow.copyBytes());
const staleArtifact = error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT";
assert.throws(() => session.read(grant.subscriptionId, 3), staleArtifact);
await assert.rejects(session.apply(grant.subscriptionId, 3, "queued-edit", "edit-scale", proposal), staleArtifact);
await assert.rejects(session.apply(readGrant.subscriptionId, 3, "queued-edit", "edit-scale", proposal), invalidArgument);
assert.equal(session.revision, 3);
assert.equal(session.savedRevision, 1);
assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), original.copyBytes());
assert.equal(session.notice(readGrant.subscriptionId, 3), undefined);
assert.equal(session.redo(), 4);
assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), output.copyBytes());
assert.deepEqual(session.read(readGrant.subscriptionId, 4).view.copyBytes(), narrow.copyBytes());
session.close();
assert.equal(host.publishCommitted(harmonyTool.projectRevision, views(output)), 2);
assert.throws(() => host.publishCommitted(noteTool.projectRevision, views(original)), /revision changed/i);
assert.throws(() => other.read(noteTool.subscriptionId, 1), /subscription is not active/i);
assert.equal(other.notice(otherTool.subscriptionId, 1), undefined);
assert.equal(host.notice(harmonyTool.subscriptionId, 1).projectRevision, 2);
const update = host.notice(noteTool.subscriptionId, 1);
assert.equal(client.notify(update), true);
assert.equal(client.notify(update), false);
assert.equal(client.snapshot, undefined);
const request = client.readRequest();
assert.deepEqual(request, update);
for (const notice of [null, [], {}, { subscriptionId: "", projectRevision: 2 },
  { subscriptionId: noteTool.subscriptionId, projectRevision: "2" }]) {
  assert.throws(() => client.notify(notice), invalidArgument);
}
assert.equal(client.notify({ subscriptionId: limitedTool.subscriptionId, projectRevision: "2" }), false);
assert.deepEqual(client.readRequest(), request);
assert.equal(client.snapshot, undefined);
const refreshed = host.read(request.subscriptionId, request.projectRevision);
for (const reply of [null, [], {}, { ...refreshed, subscriptionId: "" },
  { ...refreshed, projectRevision: "2" }, { ...refreshed, view: new Uint8Array() }]) {
  assert.throws(() => client.accept(reply), invalidArgument);
  assert.deepEqual(client.readRequest(), request);
  assert.equal(client.snapshot, undefined);
}
assert.equal(client.accept(host.read(limitedTool.subscriptionId, 2)), false);
assert.equal(client.accept({ subscriptionId: limitedTool.subscriptionId, projectRevision: "bad", view: null }), false);
assert.equal(client.accept(refreshed), true);
assert.equal(client.accept(refreshed), false);
assert.equal(client.accept(null), false);
assert.equal(client.readRequest(), undefined);
const background = decode(client.snapshot.view);
assert.equal(background.harmony.scales[0].id, "sync.scale");
assert.equal(background.tracks[0].clips[1].notes[0].id, selectedNote);
assert.deepEqual(host.read(limitedTool.subscriptionId, 2).view.copyBytes(), narrow.copyBytes());
assert.equal(host.notice(limitedTool.subscriptionId, 1).projectRevision, 2);
assert.equal(decode(noteTool.view).harmony.scales.length, 0);
assert.throws(() => host.publishCommitted(2, new Map([["notes", narrow]])), /existing read scopes/);
assert.equal(host.projectRevision, 2);
assert.equal(host.publishCommitted(2, views(original)), 3);
const undoNotice = host.notice(noteTool.subscriptionId, 1);
assert.equal(undoNotice.projectRevision, 3);
assert.equal(client.notify(undoNotice), true);
assert.equal(client.notify(update), false);
assert.equal(client.accept(refreshed), false);
assert.equal(client.snapshot, undefined);
const afterUndo = host.read(noteTool.subscriptionId, 3);
assert.equal(client.accept(afterUndo), true);
assert.deepEqual(client.snapshot.view.copyBytes(), original.copyBytes());
client.disconnect();
assert.equal(client.accept(afterUndo), false);
assert.equal(client.accept(null), false);
assert.equal(client.notify(undoNotice), false);
assert.equal(client.notify(null), false);
assert.equal(client.readRequest(), undefined);
assert.equal(client.snapshot, undefined);
assert.deepEqual(host.read(noteTool.subscriptionId, 2).view.copyBytes(), original.copyBytes());
assert.equal(host.notice(noteTool.subscriptionId, 3), undefined);
const reopened = host.replaceSubscription(noteTool.subscriptionId, "notes");
assert.throws(() => host.read(noteTool.subscriptionId, 3), /subscription is not active/i);
assert.notEqual(reopened.subscriptionId, noteTool.subscriptionId);
assert.equal(reopened.projectRevision, 3);
assert.deepEqual(reopened.view.copyBytes(), narrow.copyBytes());
assert.equal(new ProjectSyncClient(reopened).notify(undoNotice), false);
host.close();
assert.throws(() => host.read(reopened.subscriptionId, 3), /closed/i);
console.log(JSON.stringify({ editRevision: 2, undoRevision: 3, visibleNote: selectedNote, backgroundScale: "sync.scale",
  grantReplacement: { revision: 3, retiredWrite: "SDK.STALE_ARTIFACT",
    readOnlyWrite: "SDK.INVALID_ARGUMENT", redoRevision: 4 } }));
