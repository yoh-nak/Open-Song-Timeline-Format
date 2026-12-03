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
  inspectNativeOstfpCandidate, replaceCandidateScoreTitle,
} from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const limit = 65536;
const packageLimits = { maxArchiveBytes: limit, maxExpandedBytes: 1_000_000, maxMembers: 32 };
const capture = bytes => ByteSequence.capture(bytes, limit);
const encode = value => capture(Buffer.from(JSON.stringify(value)));
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));
const toWire = snapshot => ({ ...snapshot, view: snapshot.view.copyBytes() });
const fromWire = snapshot => ({ ...snapshot, view: capture(snapshot.view) });
const script = fileURLToPath(import.meta.url);
const savedTitle = "Written by the editor";
const competingTitle = "Saved by a different manager";
const unsavedTitle = "Only in the former manager memory";
const resumedTitle = "Written after confirmed reload";
const namespace = "shared-score";
const journalNamespace = "pending-score-save";
const proposalNamespace = "retained-ostfp-proposal";
const interruptedExit = 73;
const [role, phase, database] = process.argv.slice(2);
const readScore = async () => capture(await readFile(new URL("../lyric-window/chorus.ostf", import.meta.url)));
const readPackagedScore = async () => capture(await readFile(new URL("../mixer-sends/two-sends.ostfp", import.meta.url)));
const inspect = artifact => inspectNativeOstfpCandidate(artifact.copyBytes(), packageLimits);
const audioOf = archive => archive.resolveResource("production.json", "productionAsset", "source-audio");
const editTitle = async (artifact, proposal) =>
  replaceCandidateCoreTitle(artifact.copyBytes(), await artifact.identify(), decode(proposal), limit);
const editPackagedTitle = async (artifact, proposal) =>
  (await replaceCandidateScoreTitle(artifact.copyBytes(), packageLimits, decode(proposal))).output;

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
      case "replace": {
        client.disconnect();
        client = new ProjectSyncClient(fromWire(command.snapshot));
        result = decode(client.snapshot.view);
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
} else if (role === "interrupted-save") {
  await runInterruptedSave(phase, database);
} else {
  assert.ok(role === undefined || (role === "--python" && phase && database === undefined),
    "Pass --python followed by a Python executable to verify the OSTFP handoff in Python.");
  const workspace = await mkdtemp(join(tmpdir(), "ostf-shared-session-"));
  const databases = ["shared.sqlite", "project.sqlite"];
  const path = join(workspace, "shared.sqlite");
  try {
    const prior = startManager("save", path);
    assert.ok(prior, "The first manager should provide the restart witness");
    console.log(startManager("reopen", path, prior));
    const writers = [
      { prefix: "", origin: "node" },
      { prefix: "ostfp-", origin: "node" },
    ];
    if (role === "--python") writers.push({ prefix: "ostfp-", origin: "python" });
    for (const { prefix, origin } of writers) {
      for (const stop of ["before", "after"]) {
        const name = `${prefix}${origin}-${stop}-save.sqlite`;
        databases.push(name);
        const interruptedPath = join(workspace, name);
        const stopped = origin === "python"
          ? pythonChild(phase, ["--interrupted-save", interruptedPath, stop])
          : runChild("interrupted-save", prefix + stop, interruptedPath);
        assert.equal(stopped.status, interruptedExit, stopped.stderr);
        assert.equal(stopped.stdout, "");
        const recover = () => {
          const result = runChild("interrupted-save", prefix + "recover", interruptedPath);
          assert.equal(result.status, 0, result.stderr);
          const report = JSON.parse(result.stdout);
          if (prefix && role === "--python") {
            const python = runPython(phase, ["--recover-journal", interruptedPath]);
            assert.deepEqual(JSON.parse(python), report);
          }
          return report;
        };
        const recovered = recover();
        assert.equal(recovered.state, stop === "before" ? "unconfirmed" : "saved");
        assert.equal(recovered.proposalMatchesCurrent, stop === "after");
        // A later manager may save the exact proposal independently or replace the committed edit.
        if (origin === "python" && stop === "before") {
          runPython(phase, ["--interrupted-save", interruptedPath, "matching-save"]);
        } else {
          startManager(prefix + (stop === "before" ? "restore-saved-title" : "competing-save"), interruptedPath);
        }
        const later = recover();
        assert.equal(later.state, recovered.state);
        assert.equal(later.committedRevision, recovered.committedRevision);
        assert.equal(later.proposalMatchesCurrent, stop === "before");
        assert.equal(later.title, stop === "before" ? savedTitle : competingTitle);
      }
    }
    console.log("PASS: Core and audio-bearing OSTFP recovered exact receipts before and after later writes; the WAV was retained");
    if (role === "--python") {
      console.log("PASS: JavaScript and Python agreed on all eight OSTFP restart outcomes for both writers, including original receipts and current ZIP/WAV identities");
    }
    for (const scenario of ["unchanged", "committed", "advanced", "mismatch", "missing"]) {
      const replayIn = origin => {
        const name = `ostfp-replay-${origin}-${scenario}.sqlite`;
        databases.push(name);
        const replayPath = join(workspace, name);
        const step = scenario === "committed" ? "after" : "before";
        const fixture = scenario === "missing" ? "ostfp-before" :
          `ostfp-${step}-${scenario === "mismatch" ? "mismatch" : "retained"}`;
        const stopped = runChild("interrupted-save", fixture, replayPath);
        assert.equal(stopped.status, interruptedExit, stopped.stderr);
        if (scenario === "committed" || scenario === "advanced") startManager("ostfp-competing-save", replayPath);
        if (origin === "python") return JSON.parse(runPython(phase, ["--replay-retained", replayPath]));
        const child = runChild("interrupted-save", "ostfp-replay", replayPath);
        assert.equal(child.status, 0, child.stderr);
        return JSON.parse(child.stdout);
      };
      const replay = replayIn("node");
      if (role === "--python") assert.deepEqual(replayIn("python"), replay);
      if (scenario === "unchanged") {
        assert.equal(replay.state, "saved");
        assert.equal(replay.receiptBefore, null);
        assert.notEqual(replay.currentAfter, replay.currentBefore);
        assert.equal(replay.receiptAfter, replay.currentAfter);
      } else {
        assert.equal(replay.currentAfter, replay.currentBefore);
        assert.equal(replay.receiptAfter, replay.receiptBefore);
        if (scenario === "committed") {
          assert.equal(replay.state, "saved");
          assert.notEqual(replay.receiptBefore, null);
          assert.notEqual(replay.receiptAfter, replay.currentAfter);
        } else {
          const expected = { advanced: "conflict", mismatch: "identity-mismatch", missing: "proposal-missing" };
          assert.equal(replay.state, expected[scenario]);
          assert.equal(replay.receiptAfter, null);
        }
      }
    }
    console.log("PASS: OSTFP replay committed once, reused a receipt, or made no write on conflict, mismatched ZIP or missing ZIP");
    if (role === "--python") console.log("PASS: independent Python and JavaScript replay matched on all five OSTFP outcomes");
    for (const first of ["a", "b"]) {
      const second = first === "a" ? "b" : "a";
      const name = `ostfp-pending-${first}.sqlite`;
      databases.push(name);
      const pendingPath = join(workspace, name);
      const staged = runChild("interrupted-save", "ostfp-stage-pair", pendingPath);
      assert.equal(staged.status, 0, staged.stderr);
      const replayPending = key => {
        if (role === "--python" && key === "a") {
          return JSON.parse(runPython(phase, ["--replay-retained", pendingPath, key]));
        }
        const child = runChild("interrupted-save", `ostfp-replay-${key}`, pendingPath);
        assert.equal(child.status, 0, child.stderr);
        return JSON.parse(child.stdout);
      };
      const winner = replayPending(first);
      assert.equal(winner.state, "saved");
      assert.equal(winner.receiptBefore, null);
      assert.notEqual(winner.currentBefore, winner.currentAfter);
      assert.equal(winner.currentAfter, winner.receiptAfter);
      const loser = replayPending(second);
      assert.equal(loser.state, "conflict");
      assert.equal(loser.receiptBefore, null);
      assert.equal(loser.receiptAfter, null);
      assert.equal(loser.currentBefore, winner.currentAfter);
      assert.equal(loser.currentAfter, winner.currentAfter);
      assert.deepEqual(loser.packageIdentity, winner.packageIdentity);
      assert.deepEqual(loser.audioIdentity, winner.audioIdentity);
      const repeated = replayPending(first);
      assert.deepEqual(repeated, { ...winner, receiptBefore: winner.receiptAfter, currentBefore: winner.currentAfter });
    }
    console.log("PASS: two pending OSTFP operations with identical bytes kept separate receipts in both replay orders");
    const projectPath = join(workspace, "project.sqlite");
    const resumed = startManager("ostfp-discard", projectPath);
    console.log(startManager("ostfp-reopen", projectPath, resumed));
    if (role === "--python") {
      const verified = runPython(phase, [projectPath, process.execPath, script], resumed);
      console.log(startManager("ostfp-reopen", projectPath, verified));
    }
  } finally {
    for (const name of databases) {
      for (const suffix of ["", "-journal", "-wal", "-shm"]) {
        await rm(join(workspace, name + suffix), { force: true });
      }
    }
    await rmdir(workspace);
  }
}

function pythonChild(executable, args, input) {
  const verifier = fileURLToPath(new URL("./reopen_shared_ostfp.py", import.meta.url));
  const child = spawnSync(executable, [verifier, ...args], { encoding: "utf8", input, timeout: 30_000 });
  if (child.error) throw child.error;
  return child;
}

function runPython(executable, args, input) {
  const child = pythonChild(executable, args, input);
  assert.equal(child.status, 0, child.stderr);
  return child.stdout;
}

function startManager(phase, path, input) {
  const child = runChild("manager", phase, path, input);
  assert.equal(child.status, 0, child.stderr);
  return child.stdout.trim();
}

function runChild(role, phase, path, input) {
  const child = spawnSync(process.execPath, [script, role, phase, path], {
    encoding: "utf8", input, timeout: 30_000,
  });
  if (child.error) throw child.error;
  return child;
}

async function runInterruptedSave(phase, database) {
  const packaged = phase.startsWith("ostfp-");
  const mismatch = phase.endsWith("-mismatch");
  const retainProposal = phase.endsWith("-retained") || mismatch;
  const replayKey = /^ostfp-replay-([ab])$/.exec(phase)?.[1];
  const step = replayKey ? "replay" : (packaged ? phase.slice("ostfp-".length) : phase).replace(/-(retained|mismatch)$/, "");
  assert.ok(["before", "after", "recover", "replay", "stage-pair"].includes(step));
  const source = await (packaged ? readPackagedScore() : readScore());
  const project = artifactReader(packaged);
  const store = new SqliteEfficientCheckpointStorage(database, limit);
  try {
    if (step === "replay") {
      await replayRetainedPackage(store, source, replayKey);
      return;
    }
    if (step === "stage-pair") {
      const initial = await store.replace(namespace, undefined, source);
      assert.equal(initial.state, "saved");
      const title = encode(savedTitle);
      const first = await editPackagedTitle(source, title);
      const second = await editPackagedTitle(source, title);
      assert.deepEqual(first.copyBytes(), second.copyBytes());
      await retainSave(store, initial.revision, first, "a");
      await retainSave(store, initial.revision, second, "b");
      return;
    }
    if (step === "recover") {
      const journal = await store.read(journalNamespace);
      const { operationId, expectedRevision, identity } = decode(journal.bytes);
      const before = await store.read(namespace);
      // The new process has an operation journal, not the proposed score buffer.
      const receipt = await store.readSaveReceipt(namespace, expectedRevision, identity, operationId);
      const after = await store.read(namespace);
      assert.equal(after.revision, before.revision);
      assert.deepEqual(after.bytes.copyBytes(), before.bytes.copyBytes());
      assert.equal((await store.read(journalNamespace)).revision, journal.revision);
      const current = await after.bytes.identify();
      if (receipt) {
        assert.notEqual(receipt.revision, expectedRevision);
        if (after.revision === receipt.revision) assert.deepEqual(current, identity);
      }
      if (after.revision === expectedRevision) assert.deepEqual(current, await source.identify());
      let audioIdentity;
      if (packaged) {
        const audio = audioOf(await inspect(after.bytes));
        assert.deepEqual(audio.copyBytes(), audioOf(await inspect(source)).copyBytes());
        audioIdentity = await audio.identify();
      }
      await project.prepare(after.bytes);
      const reopened = new ExternalOstfSession(randomUUID(), after.bytes, project.views);
      try {
        const subscription = reopened.join("song");
        assert.equal(subscription.projectRevision, 1);
        console.log(JSON.stringify({
          state: receipt ? "saved" : "unconfirmed",
          committedRevision: receipt?.revision,
          proposalMatchesCurrent: current.sha256 === identity.sha256 && current.byteLength === identity.byteLength,
          title: decode(subscription.view).title,
          storageRevision: after.revision,
          packageIdentity: current,
          audioIdentity,
        }));
      } finally {
        reopened.close();
      }
      return;
    }

    const score = await project.prepare(source);
    const initial = await store.replace(namespace, undefined, score);
    assert.equal(initial.state, "saved");
    const session = new ExternalOstfSession(randomUUID(), score, project.views,
      async (_before, after) => {
        const operationId = randomUUID();
        const identity = await after.identify();
        const journal = encode({ operationId, expectedRevision: initial.revision, identity });
        assert.equal((await store.replace(journalNamespace, undefined, journal)).state, "saved");
        if (retainProposal) {
          assert.equal((await store.replace(proposalNamespace, undefined, mismatch ? source : after)).state, "saved");
        }
        if (step === "after") {
          assert.equal((await store.replace(namespace, initial.revision, after, operationId)).state, "saved");
        }
        // Exit inside the save callback to prevent the session from consuming a result.
        process.exit(interruptedExit);
      });
    const editor = session.join("song", new Map([["title", project.edit]]));
    await session.apply(editor.subscriptionId, editor.projectRevision, "edit-before-interruption", "title", encode(savedTitle));
    await session.save();
    assert.fail("The manager should stop before save returns.");
  } finally {
    store.close();
  }
}

function pendingKeys(key) {
  return key ? [`${journalNamespace}-${key}`, `${proposalNamespace}-${key}`] : [journalNamespace, proposalNamespace];
}

async function retainSave(store, revision, proposal, key) {
  const [journalKey, proposalKey] = pendingKeys(key);
  const record = encode({ operationId: randomUUID(), expectedRevision: revision, identity: await proposal.identify() });
  assert.equal((await store.replace(journalKey, undefined, record)).state, "saved");
  assert.equal((await store.replace(proposalKey, undefined, proposal)).state, "saved");
}

async function replayRetainedPackage(store, source, key) {
  const [journalKey, proposalKey] = pendingKeys(key);
  const journal = await store.read(journalKey);
  const retained = await store.read(proposalKey);
  const { operationId, expectedRevision, identity } = decode(journal.bytes);
  const proposal = retained?.bytes;
  const actual = await proposal?.identify();
  const readReceipt = () => store.readSaveReceipt(namespace, expectedRevision, identity, operationId);
  const receiptBefore = await readReceipt();
  const before = await store.read(namespace);
  let state = proposal ? "identity-mismatch" : "proposal-missing";
  let after = before;
  let replay;
  if (actual && actual.sha256 === identity.sha256 && actual.byteLength === identity.byteLength) {
    // Explicit replay with the verified bytes uses the original operation ID and storage token.
    replay = await store.replace(namespace, expectedRevision, proposal, operationId);
    state = replay.state;
    after = await store.read(namespace);
    assert.deepEqual(await store.replace(namespace, expectedRevision, proposal, operationId), replay);
  }
  const receiptAfter = await readReceipt();
  if (state === "saved") {
    assert.deepEqual(replay, receiptAfter);
  } else if (state === "identity-mismatch" || state === "proposal-missing") {
    assert.deepEqual(receiptAfter, receiptBefore);
  } else {
    assert.equal(state, "conflict");
    assert.equal(receiptAfter, undefined);
  }
  const expectedBytes = after.revision === before.revision ? before.bytes : proposal;
  assert.deepEqual(after.bytes.copyBytes(), expectedBytes.copyBytes());
  const repeated = await store.read(namespace);
  assert.equal(repeated.revision, after.revision);
  assert.deepEqual(repeated.bytes.copyBytes(), after.bytes.copyBytes());
  assert.deepEqual(await store.read(journalKey), journal);
  assert.deepEqual(await store.read(proposalKey), retained);
  const audio = audioOf(await inspect(after.bytes));
  assert.deepEqual(audio.copyBytes(), audioOf(await inspect(source)).copyBytes());
  console.log(JSON.stringify({
    state,
    receiptBefore: receiptBefore?.revision ?? null,
    receiptAfter: receiptAfter?.revision ?? null,
    currentBefore: before.revision,
    currentAfter: after.revision,
    packageIdentity: await after.bytes.identify(),
    audioIdentity: await audio.identify(),
  }));
}

function artifactReader(packaged) {
  const prepared = new WeakMap();
  async function prepare(artifact) {
    if (packaged) prepared.set(artifact, decode((await inspect(artifact)).score.original));
    return artifact;
  }
  const views = artifact => {
    const { song, timeline } = packaged ? prepared.get(artifact) : decode(artifact);
    return new Map([["song", encode({ title: song.title })], ["timing", encode({ sections: timeline.sections })]]);
  };
  const edit = packaged ? async (artifact, proposal) => prepare(await editPackagedTitle(artifact, proposal)) : editTitle;
  return { prepare, views, edit };
}

async function runManager(phase, database) {
  assert.ok(["save", "reopen", "competing-save", "restore-saved-title",
    "ostfp-discard", "ostfp-competing-save", "ostfp-restore-saved-title", "ostfp-reopen"].includes(phase));
  const packaged = phase.startsWith("ostfp-");
  const score = await (packaged ? readPackagedScore() : readScore());
  const { prepare, views: project, edit } = artifactReader(packaged);
  const edits = new Map([["title", edit]]);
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
      async replaceGrant(newScope) {
        const snapshot = session.replaceSubscription(subscription, newScope);
        subscription = snapshot.subscriptionId;
        const observed = await this.command("replace", { snapshot: toWire(snapshot) });
        return { snapshot, observed };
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
    if (phase === "save" || phase === "ostfp-discard") {
      assert.equal((await store.replace(namespace, undefined, score)).state, "saved");
    }
    let checkpoint = await store.read(namespace);
    assert.ok(checkpoint);
    await prepare(checkpoint.bytes);
    const firstRevision = checkpoint.revision;
    const firstOperation = phase === "save" ? randomUUID() : undefined;
    let receiptLookups = 0;
    let saveAttempts = 0;
    let lastSaveOperation;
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
      lastSaveOperation = operationId;
      return true;
    });
    editor = participant("song", edits);
    if (phase.endsWith("competing-save") || phase.endsWith("restore-saved-title")) {
      const view = await editor.command("join");
      const title = phase.endsWith("restore-saved-title") ? savedTitle : competingTitle;
      assert.equal((await editor.command("apply", { fields: {
        subscriptionId: view.subscriptionId, projectRevision: view.projectRevision,
        proposalId: phase, operation: "title", payload: encode(title).copyBytes(),
      } })).value, 2);
      assert.equal(await session.save(), 2);
      if (phase === "ostfp-competing-save") {
        console.log(JSON.stringify({
          storageRevision: checkpoint.revision, packageIdentity: await checkpoint.bytes.identify(),
          expectedStorageRevision: firstRevision, receiptOperation: lastSaveOperation, title,
        }));
      }
      return;
    }
    effect = participant("timing");
    if (phase === "ostfp-reopen") {
      const prior = JSON.parse(readFileSync(0, "utf8"));
      assert.notEqual(process.pid, prior.managerPid);
      assert.equal(checkpoint.revision, prior.storageRevision);
      assert.deepEqual(await checkpoint.bytes.identify(), prior.packageIdentity);
      const archive = await inspect(checkpoint.bytes);
      const audio = archive.resolveResource("production.json", "productionAsset", "source-audio");
      assert.deepEqual(await audio.identify(), prior.audioIdentity);
      assert.deepEqual(await store.readSaveReceipt(
        namespace, prior.expectedStorageRevision, checkpoint.bytes, prior.receiptOperation,
      ), { state: "saved", revision: prior.storageRevision });
      const editorView = await editor.command("join");
      const effectView = await effect.command("join");
      assert.equal(editorView.projectRevision, 1);
      assert.equal(effectView.projectRevision, 1);
      assert.notEqual(editorView.subscriptionId, prior.editorSubscription);
      assert.notEqual(effectView.subscriptionId, prior.effectSubscription);
      assert.equal((await editor.command("read", { fields: {
        subscriptionId: prior.editorSubscription, projectRevision: 1,
      } })).error, "SDK.STALE_ARTIFACT");
      assert.deepEqual(decode(fromWire(editorView).view), { title: prior.title });
      assert.deepEqual(decode(fromWire(effectView).view), prior.timing);
      if (prior.priorSave) {
        assert.equal(prior.competingSave.expectedStorageRevision, prior.priorSave.storageRevision);
        assert.equal(prior.expectedStorageRevision, prior.competingSave.storageRevision);
        for (const previous of [prior.priorSave, prior.competingSave]) {
          assert.deepEqual(await store.readSaveReceipt(
            namespace, previous.expectedStorageRevision, previous.packageIdentity, previous.receiptOperation,
          ), { state: "saved", revision: previous.storageRevision });
        }
        assert.equal(await store.readSaveReceipt(
          namespace, prior.priorSave.storageRevision, prior.rejectedSave.packageIdentity, prior.rejectedSave.operation,
        ), undefined);
        console.log("PASS: Python recovered from a competing JavaScript save; fresh JavaScript verified three receipts, the missing receipt, title, timing, ZIP and WAV");
      } else {
        console.log("PASS: separate OSTFP clients rejected old views after discard, saved the next edit and reopened the exact archive with fresh grants");
      }
      assert.equal((await store.read(namespace)).revision, prior.storageRevision);
      return;
    }
    if (phase === "ostfp-discard") {
      const editorView = await editor.command("join");
      const effectView = await effect.command("join");
      const timing = decode(fromWire(effectView).view);
      assert.ok(timing.sections.length > 0);
      const apply = (projectRevision, proposalId, title) => editor.command("apply", { fields: {
        subscriptionId: editorView.subscriptionId, projectRevision, proposalId,
        operation: "title", payload: encode(title).copyBytes(),
      } });
      assert.equal((await apply(1, "pending-title", unsavedTitle)).value, 2);
      assert.deepEqual(await editor.command("refresh", { oldView: editorView }), { title: unsavedTitle });
      assert.deepEqual(await effect.command("refresh", { oldView: effectView }), timing);
      const pending = session.exportSnapshot();
      const pendingViews = await Promise.all([
        editor.command("read", { fields: { subscriptionId: editorView.subscriptionId, projectRevision: 2 } }),
        effect.command("read", { fields: { subscriptionId: effectView.subscriptionId, projectRevision: 2 } }),
      ]);

      startManager("ostfp-competing-save", database);
      const competing = await store.read(namespace);
      await prepare(competing.bytes);
      assert.deepEqual(decode(project(competing.bytes).get("song")), { title: competingTitle });
      await assert.rejects(session.save(), error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
      assert.throws(() => session.reloadSaved(2, competing.bytes), /unsaved session/);
      assert.equal((await editor.command("discardAndReloadSaved", { fields: {
        subscriptionId: editorView.subscriptionId, projectRevision: 2,
      } })).error, "SDK.INVALID_ARGUMENT");
      assert.deepEqual(session.exportSnapshot(), pending);
      assert.equal(session.savedRevision, 1);
      assert.equal(session.notice(effectView.subscriptionId, 2), undefined);

      // The manager confirms replacement of the reviewed revision, outside participant IPC.
      assert.equal(session.discardAndReloadSaved(pending.revision, competing.bytes), 3);
      checkpoint = competing;
      assert.equal(session.savedRevision, 3);
      assert.deepEqual(await editor.command("refresh", { oldView: pendingViews[0].value }), { title: competingTitle });
      assert.deepEqual(await effect.command("refresh", { oldView: pendingViews[1].value }), timing);
      assert.throws(() => session.undo(), /No edit to undo/);
      assert.equal((await store.read(namespace)).revision, competing.revision);
      assert.equal((await apply(3, "resumed-title", resumedTitle)).value, 4);
      assert.equal(await session.save(), 4);
      const saved = await store.read(namespace);
      assert.notEqual(saved.revision, competing.revision);
      assert.deepEqual(saved.bytes.copyBytes(), session.exportSnapshot().artifact.copyBytes());
      const productionPath = "production.json";
      const asset = archive => archive.resolveResource(productionPath, "productionAsset", "source-audio");
      const result = await inspect(saved.bytes);
      assert.equal(decode(result.score.original).song.title, resumedTitle);
      assert.deepEqual(asset(result).copyBytes(), asset(await inspect(score)).copyBytes());
      console.log(JSON.stringify({
        managerPid: process.pid, storageRevision: saved.revision, packageIdentity: await saved.bytes.identify(),
        receiptOperation: lastSaveOperation, expectedStorageRevision: competing.revision,
        editorSubscription: editorView.subscriptionId, effectSubscription: effectView.subscriptionId,
        title: resumedTitle, timing, audioIdentity: await asset(result).identify(),
      }));
      return;
    }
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
      console.log("PASS: live grant replacement, Undo, lost-save recovery and exact restart with fresh subscriptions");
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

    const oldEditorRead = { subscriptionId: editorView.subscriptionId, projectRevision: 3 };
    const queuedEditorReply = (await editor.command("read", { fields: oldEditorRead })).value;
    assert.deepEqual(decode(fromWire(queuedEditorReply).view), { title: unsavedTitle });
    const { snapshot: replacement, observed } = await editor.replaceGrant("timing");
    assert.notEqual(replacement.subscriptionId, editorView.subscriptionId);
    assert.equal(replacement.projectRevision, 3);
    assert.deepEqual(observed, decode(fromWire(effectView).view));
    assert.equal((await editor.command("notice", { fields: oldEditorRead })).error, "SDK.STALE_ARTIFACT");
    assert.equal((await editor.command("read", { fields: oldEditorRead })).error, "SDK.STALE_ARTIFACT");
    assert.equal((await editor.command("apply", {
      fields: { ...unsaved, ...oldEditorRead, proposalId: "old-grant" },
    })).error, "SDK.STALE_ARTIFACT");
    const narrowedRead = { subscriptionId: replacement.subscriptionId, projectRevision: 3 };
    assert.equal((await effect.command("read", { fields: narrowedRead })).error, "SDK.STALE_ARTIFACT");
    assert.equal((await editor.command("apply", {
      fields: { ...unsaved, ...narrowedRead, proposalId: "read-only-grant" },
    })).error, "SDK.INVALID_ARGUMENT");

    assert.equal(session.undo(), 4);
    assert.deepEqual(await editor.command("refresh", { oldView: queuedEditorReply }), observed);
    assert.equal(decode(session.exportSnapshot().artifact).song.title, savedTitle);
    assert.equal(session.savedRevision, 2);
    assert.equal((await store.read(namespace)).revision, restored.revision);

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
