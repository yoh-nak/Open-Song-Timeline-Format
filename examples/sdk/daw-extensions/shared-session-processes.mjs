import assert from "node:assert/strict";
import { fork } from "node:child_process";
import { randomUUID } from "node:crypto";
import { once } from "node:events";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, replaceCandidateCoreTitle,
} from "../../../sdk/typescript/dist/index.js";

const limit = 65536;
const capture = bytes => ByteSequence.capture(bytes, limit);
const encode = value => capture(Buffer.from(JSON.stringify(value)));
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));
const toWire = snapshot => ({ ...snapshot, view: snapshot.view.copyBytes() });
const fromWire = snapshot => ({ ...snapshot, view: capture(snapshot.view) });

if (process.argv[2] === "participant") {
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
} else {
  const score = capture(await readFile(new URL("../lyric-window/chorus.ostf", import.meta.url)));
  const project = artifact => {
    const { song, timeline } = decode(artifact);
    return new Map([["song", encode({ title: song.title })], ["timing", encode({ sections: timeline.sections })]]);
  };
  const edits = new Map([["title", async (artifact, proposal) =>
    replaceCandidateCoreTitle(artifact.copyBytes(), await artifact.identify(), decode(proposal), limit)]]);
  const open = artifact => new ExternalOstfSession(randomUUID(), artifact, project);
  let session = open(score);

  function participant(scope, operations) {
    // Node gives each launched participant its own IPC channel. The manager assigns
    // the scope and handlers here, independently of any fields sent by that child.
    const child = fork(fileURLToPath(import.meta.url), ["participant"], { serialization: "advanced" });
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

  const editor = participant("song", edits);
  const effect = participant("timing");
  let reopenedEffect;
  try {
    const editorView = await editor.command("join");
    const effectView = await effect.command("join");
    assert.deepEqual(Object.keys(decode(fromWire(editorView).view)), ["title"]);
    assert.deepEqual(Object.keys(decode(fromWire(effectView).view)), ["sections"]);
    const proposal = {
      projectRevision: 1, proposalId: "change-title", operation: "title",
      payload: encode("Written by the editor").copyBytes(),
    };
    assert.deepEqual(await effect.command("read", {
      fields: { subscriptionId: editorView.subscriptionId, projectRevision: editorView.projectRevision },
    }),
      { kind: "reply", error: "SDK.STALE_ARTIFACT" });
    assert.equal((await effect.command("apply", { fields: { ...proposal, subscriptionId: effectView.subscriptionId } })).error,
      "SDK.INVALID_ARGUMENT");
    assert.equal((await editor.command("apply", { fields: { ...proposal, subscriptionId: editorView.subscriptionId } })).value, 2);
    assert.deepEqual(await editor.command("refresh", { oldView: editorView }), { title: "Written by the editor" });
    assert.deepEqual(await effect.command("refresh", { oldView: effectView }), decode(fromWire(effectView).view));

    const retained = session.exportSnapshot().artifact;
    effect.revoke();
    await effect.command("disconnect", { oldView: effectView });
    const oldRead = { fields: { subscriptionId: effectView.subscriptionId, projectRevision: 1 } };
    assert.equal((await effect.command("read", oldRead)).error, "SDK.STALE_ARTIFACT");
    editor.revoke();
    session.close();
    session = open(retained);
    assert.equal(decode(session.exportSnapshot().artifact).song.title, "Written by the editor");
    assert.equal((await effect.command("join")).error, "SDK.STALE_ARTIFACT");
    reopenedEffect = participant("timing");
    const reopened = await reopenedEffect.command("join");
    assert.equal(reopened.projectRevision, 1);
    assert.notEqual(reopened.subscriptionId, effectView.subscriptionId);
    assert.equal((await reopenedEffect.command("read", oldRead)).error, "SDK.STALE_ARTIFACT");
    assert.deepEqual(Object.keys(decode(fromWire(reopened).view)), ["sections"]);
    console.log("PASS: independent plugin participants, scoped edit and sync, revoked grant and explicit reopen");
  } finally {
    session.close();
    await Promise.all([editor.close(), effect.close(), reopenedEffect?.close()]);
  }
}
