import assert from "node:assert/strict";
import { spawn, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { once } from "node:events";
import { mkdtemp, readFile, rm, rmdir } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { createInterface } from "node:readline";
import { pathToFileURL } from "node:url";

const [npmDirectory, python, pythonSite] = process.argv.slice(2);
if (process.argv.length !== 5 || !npmDirectory || !python || !pythonSite) {
  throw new Error("Usage: node tools/check_installed_session_checkpoint.mjs NPM_DIRECTORY PYTHON PYTHON_SITE");
}
const { ByteSequence, initializeBaselineSessionHistory, commitBaselineSessionStateEvent, readBaselineSessionHistory } =
  await import(pathToFileURL(resolve(npmDirectory, "dist/index.js")).href);
const fixture = JSON.parse(await readFile(new URL("../sdk/fixtures/baseline-session-checkpoint.json", import.meta.url), "utf8"));
const [score, snapshot, event] = ["scoreUtf8", "snapshotUtf8", "eventUtf8"].map(key => Buffer.from(fixture[key]));
const changedAssignment = JSON.parse(fixture.eventUtf8);
changedAssignment.payload.assignedTrackIds = [];
const changedEvent = Buffer.from(JSON.stringify(changedAssignment));
const lifecycleScoreTree = JSON.parse(fixture.scoreUtf8);
lifecycleScoreTree.performancePlans[0].visits[0].ordinal = 0;
const lifecycleScore = Buffer.from(JSON.stringify(lifecycleScoreTree));
const lifecycleDigest = createHash("sha256").update(lifecycleScore).digest("hex");
const lifecycleSnapshot = Buffer.from(JSON.stringify({ ...JSON.parse(fixture.snapshotUtf8), scoreSha256: lifecycleDigest }));
const eventBase = { ...JSON.parse(fixture.eventUtf8), scoreSha256: lifecycleDigest };
const startEvent = Buffer.from(JSON.stringify({ ...eventBase, eventId: "start", payload: {
  changeKind: "sessionStarted", position: { visitId: "visit", clockDomainId: "recovery-clock",
    performancePlanId: "plan", sourceTick: 0, performanceTick: 0, uncertaintyMs: 5, epochUtc: "2026-01-01T00:00:00Z" },
} }));
const stopEvent = Buffer.from(JSON.stringify({ ...eventBase, eventId: "stop", baseStateRevision: 1,
  resultStateRevision: 2, effectivePerformanceTick: 480, payload: { changeKind: "sessionStopped" } }));
const cap = 16384;
const args = [{ maxArchiveBytes: cap, maxExpandedBytes: cap, maxMembers: 10 }, 4096, "host"];
const storageArgs = ["session", cap];

let row;
let writes = 0;
const storage = {
  async read() { return row; },
  async replace(_, revision, bytes) {
    if (revision !== row?.revision) return { state: "conflict" };
    row = { revision: String(++writes), bytes };
    return { state: "saved", revision: row.revision };
  },
};
assert.equal((await initializeBaselineSessionHistory(storage, ...storageArgs, score, snapshot, ...args)).state, "saved");
const result = spawnSync(resolve(python), ["-I", "-c", `
import base64, json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import ostf_sdk
assert Path(ostf_sdk.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve()), "Expected the supplied installed SDK"
from ostf_sdk import (ByteSequence, EfficientCheckpointRecord, EfficientCheckpointWrite, OstfpLimits,
    commit_baseline_session_state_event, initialize_baseline_session_history, read_baseline_session_history)

class Storage:
    row = None
    writes = 0

    def read(self, namespace):
        assert namespace == "session"
        return self.row

    def replace(self, namespace, revision, data):
        assert namespace == "session"
        if revision != (self.row.revision if self.row else None):
            return EfficientCheckpointWrite("conflict")
        self.writes += 1
        self.row = EfficientCheckpointRecord("python-" + str(self.writes), data)
        return EfficientCheckpointWrite("saved", self.row.revision)

request = json.load(sys.stdin)
decode = lambda key: base64.b64decode(request[key], validate=True)
cap = 16384
args = OstfpLimits(max_archive_bytes=cap, max_expanded_bytes=cap, max_members=10), 4096, "host"
storage = Storage()
score, snapshot, event = decode("score"), decode("snapshot"), decode("event")
assert initialize_baseline_session_history(storage, "session", cap, score, snapshot, *args).state == "saved"
prepared = storage.row.bytes.copy_bytes()
typescript = decode("prepared")
assert prepared == typescript
storage.row = EfficientCheckpointRecord("typescript-import", ByteSequence.capture(typescript, cap))
history = read_baseline_session_history(storage, "session", cap, *args)["history"]
assert history["originalSnapshot"].copy_bytes() == snapshot and not history["events"]
assert commit_baseline_session_state_event(storage, "session", cap, event, *args)["state"] == "saved"
print(json.dumps({"prepared": base64.b64encode(prepared).decode(),
    "accepted": base64.b64encode(storage.row.bytes.copy_bytes()).decode()}))
`, resolve(pythonSite)], {
  input: JSON.stringify({ score: score.toString("base64"), snapshot: snapshot.toString("base64"),
    event: event.toString("base64"), prepared: Buffer.from(row.bytes.copyBytes()).toString("base64") }),
  encoding: "utf8", timeout: 30000,
});
if (result.error) throw result.error;
assert.equal(result.status, 0, result.stderr);
const pythonBytes = JSON.parse(result.stdout);
row = { revision: "python-prepared", bytes: ByteSequence.capture(Buffer.from(pythonBytes.prepared, "base64"), cap) };
assert.deepEqual(await row.bytes.identify(), fixture.prepared);
assert.equal((await commitBaselineSessionStateEvent(storage, ...storageArgs, event, ...args)).state, "saved");
const accepted = Buffer.from(pythonBytes.accepted, "base64");
assert.deepEqual(Buffer.from(row.bytes.copyBytes()), accepted);
row = { revision: "python-accepted", bytes: ByteSequence.capture(accepted, cap) };
assert.deepEqual(await row.bytes.identify(), fixture.accepted);
const { history } = await readBaselineSessionHistory(storage, ...storageArgs, ...args);
assert.deepEqual(history.events.map(entry => Buffer.from(entry.copyBytes())), [event]);
const beforeReplay = writes;
assert.equal((await commitBaselineSessionStateEvent(storage, ...storageArgs, event, ...args)).state, "replayed");
assert.equal(writes, beforeReplay);
await checkPersistentHandoff();
console.log(JSON.stringify({ prepared: fixture.prepared, accepted: fixture.accepted,
  exactReplay: "passed", sqliteHandoff: "passed", sqliteCompetingWrites: "passed", sqliteLostAcknowledgement: "passed",
  reorderedLifecycleDelivery: "passed",
  sqliteInterruptedWriters: { typescriptToPython: "passed", pythonToTypeScript: "passed" } }));

function checkInterruptedWriters(path) {
  const input = event.toString("base64");
  const node = spawnSync(process.execPath, ["--input-type=module", "-e", `
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const [entry, storage, path] = process.argv.slice(1);
const { commitBaselineSessionStateEvent } = await import(entry);
const { SqliteEfficientCheckpointStorage } = await import(storage);
const db = new SqliteEfficientCheckpointStorage(path, 16384);
const result = await commitBaselineSessionStateEvent(db, "typescript-process-exit", 16384,
  Buffer.from(readFileSync(0, "utf8"), "base64"), { maxArchiveBytes: 16384, maxExpandedBytes: 16384, maxMembers: 10 },
  4096, "host");
assert.equal(result.state, "saved");
assert.equal(result.revision, "2");
process.exit(73);
`, pathToFileURL(resolve(npmDirectory, "dist/index.js")).href,
  pathToFileURL(resolve(npmDirectory, "storage/sqlite.mjs")).href, path], { input, encoding: "utf8", timeout: 30000 });
  const py = spawnSync(resolve(python), ["-I", "-c", `
import base64, os, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import ostf_sdk
assert Path(ostf_sdk.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve()), "Expected the supplied installed SDK"
from ostf_sdk import OstfpLimits, SqliteEfficientCheckpointStorage, commit_baseline_session_state_event
db = SqliteEfficientCheckpointStorage(sys.argv[2], 16384)
result = commit_baseline_session_state_event(db, "python-process-exit", 16384,
    base64.b64decode(sys.stdin.read(), validate=True),
    OstfpLimits(max_archive_bytes=16384, max_expanded_bytes=16384, max_members=10), 4096, "host")
assert (result["state"], result["revision"]) == ("saved", "2")
os._exit(73)
`, resolve(pythonSite), path], { input, encoding: "utf8", timeout: 30000 });
  for (const [name, child] of [["JavaScript", node], ["Python", py]]) {
    if (child.error) throw child.error;
    assert.equal(child.status, 73, `${name} emitter did not exit after commit: ${child.stderr}`);
    assert.equal(child.stdout, "", `${name} emitter replied before interruption`);
  }
}

async function checkPersistentHandoff() {
  const { SqliteEfficientCheckpointStorage } =
    await import(pathToFileURL(resolve(npmDirectory, "storage/sqlite.mjs")).href);
  const directory = await mkdtemp(join(tmpdir(), "ostf-session-sqlite-"));
  const path = join(directory, "session.sqlite");
  const withStorage = async operation => {
    const db = new SqliteEfficientCheckpointStorage(path, cap);
    try {
      return await operation(db);
    } finally {
      db.close();
    }
  };
  try {
    const initial = await withStorage(db => initializeBaselineSessionHistory(db, ...storageArgs, score, snapshot, ...args));
    assert.equal(initial.state, "saved");
    assert.equal(initial.revision, "1");
    await withStorage(async db => {
      for (const namespace of ["typescript-ack-lost", "python-ack-lost", "typescript-process-exit", "python-process-exit"]) {
        const result = await initializeBaselineSessionHistory(db, namespace, cap, score, snapshot, ...args);
        assert.equal(result.state, "saved");
      }
      const lifecycle = await initializeBaselineSessionHistory(db, "reordered-lifecycle", cap,
        lifecycleScore, lifecycleSnapshot, ...args);
      assert.equal(lifecycle.state, "saved");
      let committed = false;
      const interrupted = {
        async read(namespace) {
          if (committed) throw Error("Storage read interrupted");
          return db.read(namespace);
        },
        async replace(...params) {
          assert.equal((await db.replace(...params)).state, "saved");
          committed = true;
          throw Error("Commit acknowledgement lost");
        },
      };
      assert.equal((await commitBaselineSessionStateEvent(interrupted, "typescript-ack-lost", cap, event, ...args)).state, "unknown");
    });
    checkInterruptedWriters(path);
    const pythonResult = spawnSync(resolve(python), ["-I", "-c", `
import base64, json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import ostf_sdk
assert Path(ostf_sdk.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve()), "Expected the supplied installed SDK"
from ostf_sdk import (OstfpLimits, SdkError, SqliteEfficientCheckpointStorage, commit_baseline_session_state_event,
    read_baseline_session_history)

request = json.load(sys.stdin)
event = base64.b64decode(request["event"], validate=True)
changed_event = base64.b64decode(request["changedEvent"], validate=True)
cap = 16384
args = OstfpLimits(max_archive_bytes=cap, max_expanded_bytes=cap, max_members=10), 4096, "host"
storage = SqliteEfficientCheckpointStorage(sys.argv[2], cap)
try:
    checkpoint = storage.read("session")
    assert checkpoint.revision == "1" and checkpoint.bytes.identify().as_dict() == request["prepared"]
    before = read_baseline_session_history(storage, "session", cap, *args)
    assert before["history"]["sessionStatus"] == "prepared" and not before["history"]["events"]
    result = commit_baseline_session_state_event(storage, "session", cap, event, *args)
    assert result["state"] == "saved" and result["revision"] == "2"
    reopened = read_baseline_session_history(storage, "typescript-ack-lost", cap, *args)
    assert reopened["revision"] == "2" and reopened["history"]["events"][0].copy_bytes() == event
    before_retry = storage.read("typescript-ack-lost")
    try:
        commit_baseline_session_state_event(storage, "typescript-ack-lost", cap, changed_event, *args)
    except SdkError as error:
        assert error.diagnostic.code == "SDK.IDEMPOTENCY_CONFLICT"
    else:
        raise AssertionError("Changed assignment replayed after losing the save acknowledgement")
    after_retry = storage.read("typescript-ack-lost")
    assert after_retry.revision == before_retry.revision
    assert after_retry.bytes.copy_bytes() == before_retry.bytes.copy_bytes()
    result = commit_baseline_session_state_event(storage, "typescript-ack-lost", cap, event, *args)
    assert result["state"] == "replayed" and result["revision"] == "2"
    formatted = commit_baseline_session_state_event(storage, "typescript-ack-lost", cap, event + b" ", *args)
    assert formatted["state"] == "replayed" and formatted["revision"] == "2"

    reopened = read_baseline_session_history(storage, "typescript-process-exit", cap, *args)
    assert reopened["revision"] == "2" and [e.copy_bytes() for e in reopened["history"]["events"]] == [event]
    before_retry = storage.read("typescript-process-exit")
    assert before_retry.bytes.identify().as_dict() == request["accepted"]
    retried = commit_baseline_session_state_event(storage, "typescript-process-exit", cap, event, *args)
    assert (retried["state"], retried["revision"]) == ("replayed", "2")
    after_retry = storage.read("typescript-process-exit")
    assert after_retry.revision == "2" and after_retry.bytes.copy_bytes() == before_retry.bytes.copy_bytes()

    class Interrupted:
        committed = False

        def read(self, namespace):
            if self.committed:
                raise OSError("Storage read interrupted")
            return storage.read(namespace)

        def replace(self, namespace, revision, data):
            assert storage.replace(namespace, revision, data).state == "saved"
            self.committed = True
            raise OSError("Commit acknowledgement lost")

    result = commit_baseline_session_state_event(Interrupted(), "python-ack-lost", cap, event, *args)
    assert result["state"] == "unknown"

    namespace = "reordered-lifecycle"
    start, stop = (base64.b64decode(request[name], validate=True) for name in ("start", "stop"))
    try:
        commit_baseline_session_state_event(storage, namespace, cap, stop, *args)
    except SdkError as error:
        assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
    else:
        raise AssertionError("Stop arrived before start but was accepted")
    assert storage.read(namespace).revision == "1"
    assert commit_baseline_session_state_event(storage, namespace, cap, start, *args)["revision"] == "2"
    assert commit_baseline_session_state_event(storage, namespace, cap, stop, *args)["revision"] == "3"
finally:
    storage.close()
`, resolve(pythonSite), path], {
      input: JSON.stringify({ prepared: fixture.prepared, accepted: fixture.accepted, event: event.toString("base64"),
        changedEvent: changedEvent.toString("base64"),
        start: startEvent.toString("base64"), stop: stopEvent.toString("base64") }),
      encoding: "utf8", timeout: 30000,
    });
    if (pythonResult.error) throw pythonResult.error;
    assert.equal(pythonResult.status, 0, pythonResult.stderr);
    await withStorage(async db => {
      for (const namespace of ["typescript-ack-lost", "python-ack-lost"]) {
        const recovered = await db.read(namespace);
        assert.equal(recovered.revision, "2");
        assert.deepEqual(await recovered.bytes.identify(), fixture.accepted);
      }
      const beforeRetry = await db.read("python-ack-lost");
      await assert.rejects(
        commitBaselineSessionStateEvent(db, "python-ack-lost", cap, changedEvent, ...args),
        error => error.diagnostic?.code === "SDK.IDEMPOTENCY_CONFLICT",
      );
      const afterRetry = await db.read("python-ack-lost");
      assert.equal(afterRetry.revision, beforeRetry.revision);
      assert.deepEqual(afterRetry.bytes.copyBytes(), beforeRetry.bytes.copyBytes());
      const resumed = await commitBaselineSessionStateEvent(db, "python-ack-lost", cap, event, ...args);
      assert.equal(resumed.state, "replayed");
      assert.equal(resumed.revision, "2");
      const formatted = await commitBaselineSessionStateEvent(db, "python-ack-lost", cap,
        Buffer.concat([event, Buffer.from(" ")]), ...args);
      assert.equal(formatted.state, "replayed");
      assert.equal(formatted.revision, "2");
      const lifecycleArgs = ["reordered-lifecycle", cap];
      const lifecycle = await readBaselineSessionHistory(db, ...lifecycleArgs, ...args);
      assert.equal(lifecycle.history.sessionStatus, "stopped");
      assert.equal(lifecycle.history.position.clockDomainId, "recovery-clock");
      assert.deepEqual(lifecycle.history.events.map(entry => Buffer.from(entry.copyBytes())), [startEvent, stopEvent]);
      const delayed = await commitBaselineSessionStateEvent(db, ...lifecycleArgs, startEvent, ...args);
      assert.equal(delayed.state, "replayed");
      assert.equal(delayed.revision, "3");
      const committed = await db.read("session");
      assert.equal(committed.revision, "2");
      assert.deepEqual(await committed.bytes.identify(), fixture.accepted);
      assert.equal((await db.replace("session", "1", committed.bytes)).state, "conflict");
      const restored = await readBaselineSessionHistory(db, ...storageArgs, ...args);
      assert.deepEqual(restored.history.events.map(entry => Buffer.from(entry.copyBytes())), [event]);
      const retry = await commitBaselineSessionStateEvent(db, ...storageArgs, event, ...args);
      assert.equal(retry.state, "replayed");
      assert.equal(retry.revision, "2");
      const unchanged = await db.read("session");
      assert.equal(unchanged.revision, "2");
      assert.deepEqual(unchanged.bytes.copyBytes(), committed.bytes.copyBytes());
      const exitedNamespace = "python-process-exit";
      const exited = await readBaselineSessionHistory(db, exitedNamespace, cap, ...args);
      assert.equal(exited.revision, "2");
      assert.deepEqual(exited.history.events.map(entry => Buffer.from(entry.copyBytes())), [event]);
      const beforeExitRetry = await db.read(exitedNamespace);
      assert.deepEqual(await beforeExitRetry.bytes.identify(), fixture.accepted);
      const exitRetry = await commitBaselineSessionStateEvent(db, exitedNamespace, cap, event, ...args);
      assert.equal(exitRetry.state, "replayed");
      assert.equal(exitRetry.revision, "2");
      const afterExitRetry = await db.read(exitedNamespace);
      assert.equal(afterExitRetry.revision, "2");
      assert.deepEqual(afterExitRetry.bytes.copyBytes(), beforeExitRetry.bytes.copyBytes());
    });
    await withStorage(db => checkCompetingWrites(db, path));
  } finally {
    for (const suffix of ["", "-journal", "-shm", "-wal"]) await rm(path + suffix, { force: true });
    await rmdir(directory);
  }
}

async function checkCompetingWrites(db, path) {
  const prepared = ByteSequence.capture(Buffer.from(pythonBytes.prepared, "base64"), cap);
  const candidate = ByteSequence.capture(accepted, cap);
  const competingEvent = Buffer.from(JSON.stringify({ ...changedAssignment, eventId: "competing-assign" }));
  assert.equal((await initializeBaselineSessionHistory(db, "competing-candidate", cap, score, snapshot, ...args)).state, "saved");
  assert.equal((await commitBaselineSessionStateEvent(db, "competing-candidate", cap, competingEvent, ...args)).state, "saved");
  const competing = (await db.read("competing-candidate")).bytes;
  assert.notDeepEqual(competing.copyBytes(), candidate.copyBytes());
  assert.equal((await db.replace("race", undefined, prepared)).revision, "1");
  const original = await db.read("race");
  const child = spawn(resolve(python), ["-I", "-c", `
import base64, sys
sys.path.insert(0, sys.argv[1])
from ostf_sdk import ByteSequence, SqliteEfficientCheckpointStorage
db = SqliteEfficientCheckpointStorage(sys.argv[2], 16384)
try:
    checkpoint = db.read("race")
    assert checkpoint.revision == "1"
    print("ready", flush=True)
    payload = base64.b64decode(sys.stdin.readline().strip(), validate=True)
    result = db.replace("race", checkpoint.revision, ByteSequence.capture(payload, 16384))
    print(result.state, flush=True)
finally:
    db.close()
`, resolve(pythonSite), path], { signal: AbortSignal.timeout(30000) });
  let errors = "";
  child.stderr.setEncoding("utf8").on("data", chunk => { errors += chunk; });
  const closed = once(child, "close").catch(error => [null, error]);
  const lines = createInterface({ input: child.stdout });
  try {
    const outputs = [];
    let local;
    for await (const line of lines) {
      outputs.push(line);
      if (line === "ready") {
        child.stdin.end(Buffer.from(competing.copyBytes()).toString("base64") + "\n");
        local = await db.replace("race", original.revision, candidate);
      }
    }
    const [exit, signal] = await closed;
    assert.equal(exit, 0, `${signal ?? ""} ${errors}`);
    assert.equal(outputs[0], "ready");
    assert.equal(outputs.length, 2);
    assert.deepEqual([local?.state, outputs[1]].sort(), ["conflict", "saved"]);
    const persisted = await db.read("race");
    assert.equal(persisted.revision, "2");
    const winner = local.state === "saved" ? candidate : competing;
    assert.deepEqual(persisted.bytes.copyBytes(), winner.copyBytes());
  } finally {
    lines.close();
    if (child.exitCode === null) child.kill();
    await closed;
  }
}
