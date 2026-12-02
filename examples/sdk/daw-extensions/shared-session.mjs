import assert from "node:assert/strict";
import { mkdtemp, readFile, writeFile, rm, rmdir } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { DatabaseSync } from "node:sqlite";
import {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, replaceCandidateCoreTitle,
} from "../../../sdk/typescript/dist/index.js";

const limit = 65536;
const capture = bytes => ByteSequence.capture(bytes, limit);
const encode = value => capture(Buffer.from(JSON.stringify(value)));
const decode = artifact => JSON.parse(Buffer.from(artifact.copyBytes()));
const source = new URL("../lyric-window/chorus.ostf", import.meta.url);
const original = capture(await readFile(source));
const editTitle = async (artifact, payload) =>
  replaceCandidateCoreTitle(artifact.copyBytes(), await artifact.identify(), decode(payload), limit);
const project = artifact => {
  const { song, timeline } = decode(artifact);
  return new Map([
    ["song", encode({ title: song.title })],
    ["timing", encode({ sections: timeline.sections })],
  ]);
};
const edits = new Map([["title", editTitle]]);
const workspace = await mkdtemp(join(tmpdir(), "ostf-external-session-"));
const db = new DatabaseSync(join(workspace, "external.sqlite"));
const external = new DatabaseSync(join(workspace, "external.sqlite"));

try {
  // One SQL statement compares the entire expected artifact and replaces one row atomically.
  db.exec("CREATE TABLE score(id INTEGER PRIMARY KEY, bytes BLOB NOT NULL)");
  db.prepare("INSERT INTO score VALUES (1, ?)").run(original.copyBytes());
  const replace = db.prepare("UPDATE score SET bytes = ? WHERE id = 1 AND bytes = ?");
  const session = new ExternalOstfSession("shared", original, project,
    (before, after) => replace.run(after.copyBytes(), before.copyBytes()).changes === 1);
  const separate = new ExternalOstfSession("separate", original, project);
  const editor = session.join("song", edits);
  const secondEditor = session.join("song", edits);
  const effect = session.join("timing");
  const independent = separate.join("song");
  const client = new ProjectSyncClient(secondEditor);

  const title = encode("A shared revision");
  const pending = session.apply(editor.subscriptionId, 1, "edit-1", "title", title);
  assert.equal(decode(session.read(editor.subscriptionId, 1).view).title, decode(original).song.title);
  await assert.rejects(session.save(), /already processing/);
  assert.equal(await pending, 2);
  assert.equal(session.savedRevision, 1);
  assert.equal(client.notify(session.notice(secondEditor.subscriptionId, 1)), true);
  const reply = session.read(secondEditor.subscriptionId, 2);
  assert.equal(client.accept(reply), true);
  assert.equal(decode(client.snapshot.view).title, "A shared revision");
  assert.deepEqual(Object.keys(decode(session.read(effect.subscriptionId, 2).view)), ["sections"]);
  assert.equal(separate.notice(independent.subscriptionId, 1), undefined);
  await assert.rejects(session.apply(secondEditor.subscriptionId, 1, "edit-2", "title", title), /revision changed/i);
  await assert.rejects(session.apply(effect.subscriptionId, 2, "edit-2", "title", title), /authorized/);
  await assert.rejects(session.apply(editor.subscriptionId, 2, "edit-1", "title", title), /already applied/);
  assert.equal(await session.save(), 2);

  const editorId = editor.subscriptionId;
  const saved = capture(external.prepare("SELECT bytes FROM score WHERE id = 1").get().bytes);
  const reopened = new ExternalOstfSession("reopened", saved, project);
  assert.equal(decode(reopened.join("song").view).title, "A shared revision");
  reopened.close();

  assert.throws(() => session.replaceSubscription(editorId, "unknown"), /unrecognized read scope/i);
  assert.equal(decode(session.read(editorId, 2).view).title, "A shared revision");
  const queuedReply = session.read(editorId, 2);
  const narrowed = session.replaceSubscription(editorId, "timing");
  assert.notEqual(narrowed.subscriptionId, editorId);
  assert.equal(narrowed.projectRevision, 2);
  assert.equal(session.savedRevision, 2);
  assert.deepEqual(Object.keys(decode(narrowed.view)), ["sections"]);
  assert.throws(() => session.notice(editorId, 2), /not active/);
  assert.throws(() => session.read(editorId, 2), /not active/);
  assert.throws(() => session.replaceSubscription(editorId, "song"), /not active/);
  await assert.rejects(session.apply(editorId, 2, "old-edit", "title", title), /not active/);
  await assert.rejects(session.apply(narrowed.subscriptionId, 2, "new-edit", "title", title), /authorized/);
  const narrowClient = new ProjectSyncClient(narrowed);

  assert.equal(session.undo(), 3);
  assert.equal(narrowClient.notify(session.notice(narrowed.subscriptionId, 2)), true);
  assert.equal(narrowClient.accept(queuedReply), false);
  assert.equal(narrowClient.snapshot, undefined);
  assert.equal(narrowClient.accept(session.read(narrowed.subscriptionId, 3)), true);
  assert.deepEqual(Object.keys(decode(narrowClient.snapshot.view)), ["sections"]);
  assert.equal(client.notify(session.notice(secondEditor.subscriptionId, 2)), true);
  assert.equal(client.accept(reply), false);
  assert.equal(client.accept(session.read(secondEditor.subscriptionId, 3)), true);
  assert.equal(decode(client.snapshot.view).title, decode(original).song.title);
  const outsideEdit = await editTitle(original, encode("External writer"));
  external.prepare("UPDATE score SET bytes = ? WHERE id = 1").run(outsideEdit.copyBytes());
  assert.throws(() => session.reloadSaved(3, outsideEdit), /unsaved session/);
  await assert.rejects(session.save(), /Storage changed/);
  assert.equal(session.savedRevision, 2);
  assert.deepEqual(db.prepare("SELECT bytes FROM score WHERE id = 1").get().bytes, outsideEdit.copyBytes());
  const exported = session.exportSnapshot();
  const target = join(workspace, "restored.ostf");
  await writeFile(target, exported.artifact.copyBytes(), { flag: "wx" });
  assert.deepEqual(capture(await readFile(target)).copyBytes(), original.copyBytes());
  assert.deepEqual(capture(await readFile(source)).copyBytes(), original.copyBytes());
  assert.equal(session.redo(), 4);
  assert.equal(decode(session.read(secondEditor.subscriptionId, 4).view).title, "A shared revision");
  await assert.rejects(separate.save(), /No conditional writer/);
  session.leave(narrowed.subscriptionId);
  assert.throws(() => session.read(narrowed.subscriptionId, 4), /not active/);
  session.close();
  assert.throws(() => session.read(secondEditor.subscriptionId, 4), /closed/);
  client.disconnect();
  assert.equal(client.accept(reply), false);

  const readStored = () => capture(db.prepare("SELECT bytes FROM score WHERE id = 1").get().bytes);
  let rejectProjection = false;
  const reloading = new ExternalOstfSession("reload", readStored(), artifact => {
    if (rejectProjection) throw new Error("Projection unavailable");
    return project(artifact);
  },
    (before, after) => replace.run(after.copyBytes(), before.copyBytes()).changes === 1);
  const grant = reloading.join("song", edits);
  assert.equal(await reloading.apply(grant.subscriptionId, 1, "reload-title", "title", title), 2);
  assert.equal(await reloading.save(), 2);
  assert.equal(reloading.reloadSaved(2, readStored()), 2);
  assert.equal(reloading.notice(grant.subscriptionId, 2), undefined);
  external.prepare("UPDATE score SET bytes = ? WHERE id = 1").run(outsideEdit.copyBytes());
  assert.throws(() => reloading.reloadSaved(1, readStored()), /changed revision/);
  rejectProjection = true;
  assert.throws(() => reloading.reloadSaved(2, readStored()), /Projection unavailable/);
  assert.equal(reloading.savedRevision, 2);
  assert.equal(reloading.notice(grant.subscriptionId, 2), undefined);
  assert.equal(decode(reloading.read(grant.subscriptionId, 2).view).title, "A shared revision");
  rejectProjection = false;
  assert.equal(reloading.reloadSaved(2, readStored()), 3);
  assert.equal(reloading.savedRevision, 3);
  assert.equal(reloading.notice(grant.subscriptionId, 2).projectRevision, 3);
  assert.deepEqual(decode(reloading.read(grant.subscriptionId, 3).view), { title: "External writer" });
  assert.throws(() => reloading.undo(), /No edit/);
  await assert.rejects(reloading.apply(grant.subscriptionId, 3, "reload-title", "title", title), /already applied/);
  assert.deepEqual(readStored().copyBytes(), outsideEdit.copyBytes());
  assert.equal(await reloading.apply(grant.subscriptionId, 3, "after-reload", "title", title), 4);
  assert.equal(await reloading.save(), 4);
  assert.equal(decode(readStored()).song.title, "A shared revision");
  reloading.close();
  console.log("PASS: scoped sync, guarded reload, new save baseline and SQLite conflicts");
} finally {
  external.close();
  db.close();
  await rm(join(workspace, "external.sqlite"), { force: true });
  await rm(join(workspace, "restored.ostf"), { force: true });
  await rmdir(workspace);
}
