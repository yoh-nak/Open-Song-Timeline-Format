import assert from "node:assert/strict";
import { fork, spawnSync } from "node:child_process";
import { randomUUID } from "node:crypto";
import { once } from "node:events";
import { readFileSync } from "node:fs";
import { mkdtemp, readFile, rm, rmdir } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, replaceCandidateCoreTitle,
} from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const limit = 65536;
const capture = bytes => ByteSequence.capture(bytes, limit);
const encode = value => capture(Buffer.from(JSON.stringify(value)));
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));
const toWire = snapshot => ({ ...snapshot, view: snapshot.view.copyBytes() });
const fromWire = snapshot => ({ ...snapshot, view: capture(snapshot.view) });
const script = fileURLToPath(import.meta.url);
const savedTitle = "Written by the editor";
const competingTitle = "Saved by a different manager";
const unsavedTitle = "Only in the former manager memory";
const namespace = "shared-score";
const [role, phase, database] = process.argv.slice(2);

if (role === "participant") {
  let client;
  process.on("message", async (command) => {
    if (command.kind !== "command") return;
    const request = async (operation, fields) => {
      process.send({ request: operation, ...fields });
      const [reply] = await once(process, "message");
      assert.equal(reply.kind, "reply");
      return reply;
    };
    let result;
    switch (command.action) {
      case "join": {
        const reply = await request("join");
        if (reply.value) client = new ProjectSyncClient(fromWire(reply.value));
        result = reply.value ?? reply;
        break;
      }
      case "refresh": {
        const { subscriptionId, projectRevision } = client.snapshot;
        const notice = await request("notice", { subscriptionId, projectRevision });
        assert.ok(client.notify(notice.value));
        assert.equal(client.snapshot, undefined);
        if (command.oldView) assert.equal(client.accept(fromWire(command.oldView)), false);
        const reply = await request("read", client.readRequest());
        assert.ok(client.accept(fromWire(reply.value)));
        result = decode(client.snapshot.view);
        break;
      }
      case "disconnect":
        client.disconnect();
        assert.equal(client.snapshot, undefined);
        assert.equal(client.accept(fromWire(command.oldView)), false);
        break;
      default:
        result = await request(command.action, command.fields);
    }
    process.send({ kind: "result", result });
  });
} else if (role === "manager") {
  await runManager(phase, database);
} else {
  const workspace = await mkdtemp(join(tmpdir(), "ostf-shared-session-"));
  const path = join(workspace, "shared.sqlite");
  try {
    const prior = startManager("save", path);
    assert.ok(prior, "The first manager should provide the restart witness");
    console.log(startManager("reopen", path, prior));
  } finally {
    for (const name of ["shared.sqlite", "shared.sqlite-journal", "shared.sqlite-wal", "shared.sqlite-shm"]) {
      await rm(join(workspace, name), { force: true });
    }
    await rmdir(workspace);
  }
}

function startManager(phase, path, input) {
  const child = spawnSync(process.execPath, [script, "manager", phase, path], {
    encoding: "utf8", input, timeout: 15_000,
  });
  if (child.error) throw child.error;
  assert.equal(child.status, 0, child.stderr);
  return child.stdout.trim();
}

async function runManager(phase, database) {
  assert.ok(["save", "reopen", "competing-save", "restore-saved-title"].includes(phase));
  const score = capture(await readFile(new URL("../lyric-window/chorus.ostf", import.meta.url)));
  const project = artifact => {
    const { song, timeline } = decode(artifact);
    return new Map([["song", encode({ title: song.title })], ["timing", encode({ sections: timeline.sections })]]);
  };
  const editTitle = async (artifact, proposal) =>
    replaceCandidateCoreTitle(artifact.copyBytes(), await artifact.identify(), decode(proposal), limit);
  const edits = new Map([["title", editTitle]]);
  const store = new SqliteEfficientCheckpointStorage(database, limit);
  let session;
  let editor;
  let effect;

  function participant(scope, operations) {
    // Node gives each launched participant its own IPC channel. The manager assigns
    // the scope and handlers here, independently of any fields sent by that child.
    const child = fork(script, ["participant"], { serialization: "advanced" });
    let subscription;
    let active = true;
    async function handle(message) {
      if (!active) throw new SdkError("SDK.STALE_ARTIFACT", "Participant grant has ended.");
      if (message.request === "join" && !subscription) {
        const snapshot = session.join(scope, operations);
        subscription = snapshot.subscriptionId;
        return toWire(snapshot);
      }
      if (!subscription || message.subscriptionId !== subscription) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Subscription does not belong to this participant.");
      }
      if (message.request === "notice") return session.notice(subscription, message.projectRevision);
      if (message.request === "read") return toWire(session.read(subscription, message.projectRevision));
      if (message.request === "apply") {
        return session.apply(subscription, message.projectRevision, message.proposalId, message.operation, capture(message.payload));
      }
      throw new SdkError("SDK.INVALID_ARGUMENT", "Unknown participant request.");
    }
    return {
      async command(action, extra = {}) {
        child.send({ kind: "command", action, ...extra });
        for await (const [message] of receiveUntilResult(child)) {
          if (message.kind === "result") return message.result;
          try {
            child.send({ kind: "reply", value: await handle(message) });
          } catch (error) {
            if (!(error instanceof SdkError)) throw error;
            child.send({ kind: "reply", error: error.diagnostic.code });
          }
        }
      },
      revoke() {
        if (subscription) session.leave(subscription);
        subscription = undefined;
        active = false;
      },
      async close() {
        if (child.exitCode !== null || child.signalCode !== null) return;
        const exited = once(child, "exit");
        if (child.connected) child.disconnect();
        await exited;
      },
    };
  }

  async function* receiveUntilResult(child) {
    // A command is exercised at a time. The iterator also rejects if the child exits early.
    const abort = new AbortController();
    const signal = AbortSignal.any([abort.signal, AbortSignal.timeout(10_000)]);
    const onExit = () => abort.abort(new Error("Participant exited before replying."));
    child.once("exit", onExit);
    try {
      while (true) yield await once(child, "message", { signal });
    } finally {
      child.off("exit", onExit);
    }
  }

  try {
    if (phase === "save") {
      assert.equal((await store.replace(namespace, undefined, score)).state, "saved");
    }
    let checkpoint = await store.read(namespace);
    assert.ok(checkpoint);
    const firstRevision = checkpoint.revision;
    const firstOperation = phase === "save" ? randomUUID() : undefined;
    let receiptLookups = 0;
    let saveAttempts = 0;
    session = new ExternalOstfSession(randomUUID(), checkpoint.bytes, project, async (before, after) => {
      assert.deepEqual(before.copyBytes(), checkpoint.bytes.copyBytes());
      const expectedRevision = checkpoint.revision;
      const operationId = saveAttempts === 0 && firstOperation ? firstOperation : randomUUID();
      const loseReply = ++saveAttempts === 1 && phase === "save";
      let result;
      try {
        result = await store.replace(namespace, expectedRevision, after, operationId);
        if (loseReply && result.state === "saved") throw new Error("Lost save acknowledgement");
      } catch (error) {
        receiptLookups++;
        result = await store.readSaveReceipt(namespace, expectedRevision, after, operationId);
        if (!result) throw error;
      }
      if (result.state !== "saved") return false;
      checkpoint = { bytes: after, revision: result.revision };
      return true;
    });
    editor = participant("song", edits);
    if (phase === "competing-save" || phase === "restore-saved-title") {
      const view = await editor.command("join");
      const title = phase === "competing-save" ? competingTitle : savedTitle;
      assert.equal((await editor.command("apply", { fields: {
        subscriptionId: view.subscriptionId, projectRevision: view.projectRevision,
        proposalId: phase, operation: "title", payload: encode(title).copyBytes(),
      } })).value, 2);
      assert.equal(await session.save(), 2);
      return;
    }
    effect = participant("timing");
    if (phase === "reopen") {
      const prior = JSON.parse(readFileSync(0, "utf8"));
      assert.notEqual(process.pid, prior.managerPid);
      const expected = await editTitle(score, encode(savedTitle));
      assert.equal(checkpoint.revision, prior.storageRevision);
      assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), expected.copyBytes());
      assert.deepEqual(await store.readSaveReceipt(namespace, prior.firstRevision, expected, prior.firstOperation),
        { state: "saved", revision: prior.firstSaveRevision });
      assert.notEqual(checkpoint.revision, prior.firstSaveRevision);
      const oldRead = { fields: { subscriptionId: prior.editorSubscription, projectRevision: 1 } };
      assert.equal((await editor.command("read", oldRead)).error, "SDK.STALE_ARTIFACT");
      const editorView = await editor.command("join");
      const effectView = await effect.command("join");
      assert.equal(editorView.projectRevision, 1);
      assert.equal(effectView.projectRevision, 1);
      assert.notEqual(editorView.subscriptionId, prior.editorSubscription);
      assert.notEqual(effectView.subscriptionId, prior.effectSubscription);
      assert.equal((await editor.command("read", oldRead)).error, "SDK.STALE_ARTIFACT");
      assert.deepEqual(decode(fromWire(editorView).view), { title: savedTitle });
      assert.deepEqual(decode(fromWire(effectView).view), decode(project(expected).get("timing")));
      assert.equal((await store.read(namespace)).revision, prior.storageRevision);
      console.log("PASS: lost-save receipt recovered without retry, competing saves preserved, exact restart with fresh subscriptions");
      return;
    }

    const editorView = await editor.command("join");
    const effectView = await effect.command("join");
    assert.deepEqual(Object.keys(decode(fromWire(editorView).view)), ["title"]);
    assert.deepEqual(Object.keys(decode(fromWire(effectView).view)), ["sections"]);
    const proposal = {
      projectRevision: 1, proposalId: "change-title", operation: "title",
      payload: encode(savedTitle).copyBytes(),
    };
    assert.deepEqual(await effect.command("read", {
      fields: { subscriptionId: editorView.subscriptionId, projectRevision: editorView.projectRevision },
    }),
      { kind: "reply", error: "SDK.STALE_ARTIFACT" });
    assert.equal((await effect.command("apply", { fields: { ...proposal, subscriptionId: effectView.subscriptionId } })).error,
      "SDK.INVALID_ARGUMENT");
    assert.equal((await editor.command("apply", { fields: { ...proposal, subscriptionId: editorView.subscriptionId } })).value, 2);
    assert.deepEqual(await editor.command("refresh", { oldView: editorView }), { title: savedTitle });
    assert.deepEqual(await effect.command("refresh", { oldView: effectView }), decode(fromWire(effectView).view));

    assert.equal(await session.save(), 2);
    const firstSave = await store.read(namespace);
    assert.equal(saveAttempts, 1);
    assert.equal(receiptLookups, 1);
    assert.equal(firstSave.revision, "2");
    const unsaved = { ...proposal, subscriptionId: editorView.subscriptionId, projectRevision: 2,
      proposalId: "unsaved-title", payload: encode(unsavedTitle).copyBytes() };
    assert.equal((await editor.command("apply", { fields: unsaved })).value, 3);
    assert.equal(session.savedRevision, 2);
    assert.equal(decode(session.exportSnapshot().artifact).song.title, unsavedTitle);
    assert.equal(decode((await store.read(namespace)).bytes).song.title, savedTitle);

    const expectConflict = async (disk) => {
      await assert.rejects(session.save(), error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
      assert.equal(session.savedRevision, 2);
      assert.equal(session.revision, 3);
      assert.equal(decode(session.exportSnapshot().artifact).song.title, unsavedTitle);
      const retained = await store.read(namespace);
      assert.equal(retained.revision, disk.revision);
      assert.deepEqual(retained.bytes.copyBytes(), disk.bytes.copyBytes());
    };
    startManager("competing-save", database);
    const competing = await store.read(namespace);
    assert.notEqual(competing.revision, firstSave.revision);
    assert.equal(decode(competing.bytes).song.title, competingTitle);
    await expectConflict(competing);
    startManager("restore-saved-title", database);
    const restored = await store.read(namespace);
    assert.notEqual(restored.revision, firstSave.revision);
    assert.deepEqual(restored.bytes.copyBytes(), firstSave.bytes.copyBytes());
    await expectConflict(restored);

    effect.revoke();
    await effect.command("disconnect", { oldView: effectView });
    const oldRead = { fields: { subscriptionId: effectView.subscriptionId, projectRevision: 1 } };
    assert.equal((await effect.command("read", oldRead)).error, "SDK.STALE_ARTIFACT");
    editor.revoke();
    assert.equal((await effect.command("join")).error, "SDK.STALE_ARTIFACT");
    console.log(JSON.stringify({
      managerPid: process.pid, storageRevision: restored.revision,
      firstRevision, firstOperation, firstSaveRevision: firstSave.revision,
      editorSubscription: editorView.subscriptionId, effectSubscription: effectView.subscriptionId,
    }));
  } finally {
    session?.close();
    store.close();
    await Promise.all([editor?.close(), effect?.close()]);
  }
}
