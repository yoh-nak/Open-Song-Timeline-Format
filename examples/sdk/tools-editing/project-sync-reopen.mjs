import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { randomUUID } from "node:crypto";
import { readFileSync } from "node:fs";
import { DatabaseSync } from "node:sqlite";
import { sdkModule } from "./reference-sdk.mjs";

const {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, inspectNativeOstfpCandidate, replaceCandidateScoreTitle,
  parseDraftVelocityChanges, writeOstfpNoteVelocities,
} = await import(sdkModule("index.js"));
const { SqliteEfficientCheckpointStorage } = await import(sdkModule("../storage/sqlite.mjs"));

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
      ["note-pitch", encode({ pitch: note.pitch })],
    ]);
  };
  const originalViews = project(archive);
  let views = originalViews;
  let persisted = checkpoint;
  let activeOperationId = witness.operationId;
  const compareAndReplace = witness.mode === "save" ? async (before, after) => {
    assert.deepEqual(before.copyBytes(), persisted.bytes.copyBytes());
    const result = await store.replace(key, persisted.revision, after, activeOperationId);
    if (result.state !== "saved") return false;
    persisted = { revision: result.revision, bytes: after };
    return true;
  } : undefined;
  session = new ExternalOstfSession(randomUUID(), checkpoint.bytes, () => views, compareAndReplace);
  const clients = new Map();
  let titleEditCalls = 0;
  let reopenedVelocityCalls = 0;
  const velocityOperation = "edit-note-velocity";
  const reopenedVelocityEdits = new Map([[velocityOperation, async (item, payload) => {
    reopenedVelocityCalls++;
    const edited = await writeOstfpNoteVelocities(item.copyBytes(), await item.identify(), limits,
      { trackId: witness.trackId, clipId: witness.clipId }, [witness.noteId],
      parseDraftVelocityChanges(payload.copyBytes()), { candidate: true });
    views = project(await inspectNativeOstfpCandidate(edited.copyBytes(), limits));
    return edited;
  }]]);
  const titleEdits = new Map([["edit-title", async (artifact, payload) => {
    ++titleEditCalls;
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
    const operations = scope === "title" ? titleEdits : scope === "notes" && witness.afterRedoVelocity ? reopenedVelocityEdits : undefined;
    const snapshot = session.join(scope, operations);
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
  const walTrace = [];
  function readWalStage(name, previousRevision, grants) {
    const revision = session.revision;
    const scopes = Object.fromEntries(Object.entries(grants).map(([scope, { id }]) => {
      const notice = session.notice(id, previousRevision);
      const view = session.read(id, revision);
      assert.equal(view.projectRevision, revision);
      return [scope, { notice: notice?.projectRevision ?? 0,
        value: JSON.parse(Buffer.from(view.view.copyBytes())) }];
    }));
    return { name, revision, scopes };
  }
  function captureWalStage(name, previousRevision) {
    if (witness.undoOperationId || witness.testRetiredEdit) {
      walTrace.push(readWalStage(name, previousRevision, subscriptions));
    }
  }
  captureWalStage("open", 1);
  const updated = {};
  let proposedIdentity;
  if (witness.mode !== "inspect") {
    const payload = encode(witness.titleAfterReopen);
    const applyTitle = id => session.apply(id, 1, "reopened-title", "edit-title", payload);
    if (witness.testRetiredEdit) {
      assert.equal(witness.mode, "save");
      await assert.rejects(applyTitle(witness.notices.title.subscriptionId),
        error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
      assert.equal(titleEditCalls, 0);
      assert.equal(session.savedRevision, 1);
      assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), checkpoint.bytes.copyBytes());
      const unchanged = await store.read(key);
      assert.equal(unchanged.revision, checkpoint.revision);
      assert.deepEqual(unchanged.bytes.copyBytes(), checkpoint.bytes.copyBytes());
      assert.equal(await store.readSaveReceipt(key, checkpoint.revision, witness.expectedPackageIdentity, witness.operationId),
        undefined);
      captureWalStage("retired-edit-denied", 1);
      assert.deepEqual(walTrace[1], { ...walTrace[0], name: "retired-edit-denied" });
    }
    assert.equal(await applyTitle(subscriptions.title.id), 2);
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
    for (const [scope, view] of Object.entries(updated)) {
      if (scope !== "title") assert.deepEqual(view.value, subscriptions[scope].value);
    }
    proposedIdentity = await session.exportSnapshot().artifact.identify();
    captureWalStage("edit", 1);
  }
  const saving = witness.mode === "save";
  const interruptedBeforeWrite = saving && witness.interruptSave === "before-write";
  if (saving && witness.expectedPackageIdentity) assert.deepEqual(proposedIdentity, witness.expectedPackageIdentity);
  if (saving && !interruptedBeforeWrite) {
    assert.equal(await session.save(), 2);
    captureWalStage("edit-save", 2);
    for (const { id } of Object.values(subscriptions)) assert.equal(session.notice(id, 2), undefined);
  }
  let earlierSave;
  if (witness.receiptQuery) {
    const { expectedRevision, packageIdentity, operationId } = witness.receiptQuery;
    earlierSave = await store.readSaveReceipt(key, expectedRevision, packageIdentity, operationId);
    assert.equal(earlierSave?.state, "saved");
    assert.notEqual(earlierSave.revision, checkpoint.revision);
    await assert.rejects(store.readSaveReceipt(key, expectedRevision, checkpoint.bytes, operationId),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT");
  }
  let currentSave;
  if (witness.currentReceiptQuery) {
    const { expectedRevision, operationId } = witness.currentReceiptQuery;
    currentSave = await store.readSaveReceipt(key, expectedRevision, checkpoint.bytes, operationId);
    assert.deepEqual(currentSave, { state: "saved", revision: checkpoint.revision });
  }
  const after = await store.read(key);
  if (saving && !interruptedBeforeWrite) {
    assert.notEqual(after.revision, checkpoint.revision);
    assert.deepEqual(after.bytes.copyBytes(), session.exportSnapshot().artifact.copyBytes());
  } else {
    assert.equal(session.savedRevision, 1);
    assert.equal(after.revision, checkpoint.revision);
    assert.deepEqual(after.bytes.copyBytes(), checkpoint.bytes.copyBytes());
  }
  async function saveRestoredSnapshot(action, expected) {
    const { revision, artifact } = session.exportSnapshot();
    assert.deepEqual(artifact.copyBytes(), expected.bytes.copyBytes());
    for (const [scope, { id }] of Object.entries(subscriptions)) {
      assert.equal(session.notice(id, revision - 1).projectRevision, revision);
      assert.deepEqual(session.read(id, revision).view.copyBytes(), views.get(scope).copyBytes());
    }
    captureWalStage(action, revision - 1);
    assert.equal(await session.save(), revision);
    captureWalStage(action + "-save", revision);
    const saved = await store.read(key);
    assert.deepEqual(saved.bytes.copyBytes(), expected.bytes.copyBytes());
    return { revision: saved.revision, packageIdentity: await saved.bytes.identify() };
  }
  let restored;
  let redone;
  let walNarrowed;
  let conflictReload;
  let resumedSave;
  let resumedConflict;
  let saveAfterRetryConflict;
  let undoAfterRetryConflict;
  let redoAfterRetryConflict;
  let velocityAfterRetryConflict;
  let savedNativeVelocity;
  if (witness.undoOperationId) {
    assert.ok(saving && !witness.interruptSave);
    const editedViews = views;
    activeOperationId = witness.undoOperationId;
    views = originalViews;
    assert.equal(session.undo(), 3);
    restored = await saveRestoredSnapshot("undo", checkpoint);
    if (witness.redoOperationId) {
      const staleId = "stale-save-after-wal-undo";
      assert.deepEqual(await store.replace(key, checkpoint.revision, after.bytes, staleId), { state: "conflict" });
      assert.equal(await store.readSaveReceipt(key, checkpoint.revision, after.bytes, staleId), undefined);
      activeOperationId = witness.redoOperationId;
      views = editedViews;
      assert.equal(session.redo(), 4);
      redone = await saveRestoredSnapshot("redo", after);
      if (witness.afterRedoVelocity) {
        const staleRedoId = "stale-title-write-after-velocity-reopen-redo";
        assert.deepEqual(await store.replace(key, after.revision, checkpoint.bytes, staleRedoId), { state: "conflict" });
        assert.equal(await store.readSaveReceipt(key, after.revision, checkpoint.bytes, staleRedoId), undefined);
        const { operationId, proposal, expectedIdentity } = witness.afterRedoVelocity;
        const payload = ByteSequence.capture(Buffer.from(proposal, "utf8"), limit);
        const apply = scope => session.apply(subscriptions[scope].id, 4, operationId, velocityOperation, payload);
        await assert.rejects(apply("note-pitch"),
          error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
        assert.equal(reopenedVelocityCalls, 0);
        assert.equal(session.revision, 4);
        assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), after.bytes.copyBytes());
        const retained = await store.read(key);
        assert.equal(retained.revision, redone.revision);
        assert.deepEqual(retained.bytes.copyBytes(), after.bytes.copyBytes());
        assert.equal(await store.readSaveReceipt(key, redone.revision, expectedIdentity, operationId), undefined);
        captureWalStage("native-velocity-denied", 4);
        assert.equal(await apply("notes"), 5);
        assert.equal(reopenedVelocityCalls, 1);
        captureWalStage("native-velocity", 4);
        activeOperationId = operationId;
        assert.equal(await session.save(), 5);
        captureWalStage("native-velocity-save", 5);
        const written = await store.read(key);
        assert.deepEqual(await written.bytes.identify(), expectedIdentity);
        savedNativeVelocity = { revision: written.revision, packageIdentity: expectedIdentity };
      }
    }
    if (witness.redoOperationId && !subscriptions["note-pitch"]) {
      const retired = subscriptions.notes.id;
      const queuedNotice = session.notice(retired, 3);
      const titleBefore = session.read(subscriptions.title.id, 4);
      const replacement = session.replaceSubscription(retired, "note-pitch");
      assert.notEqual(replacement.subscriptionId, retired);
      assert.equal(replacement.projectRevision, 4);
      const client = new ProjectSyncClient(replacement);
      assert.equal(client.notify(queuedNotice), false);
      assert.equal(client.readRequest(), undefined);
      assert.throws(() => session.read(retired, 4),
        error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
      assert.deepEqual(session.read(subscriptions.title.id, 4), titleBefore);
      walNarrowed = { revision: replacement.projectRevision, retiredNotice: queuedNotice.projectRevision,
        value: JSON.parse(Buffer.from(replacement.view.copyBytes())) };
      const { pitch } = subscriptions.notes.value.notes[0];
      assert.ok(Number.isInteger(pitch));
      assert.deepEqual(walNarrowed.value, { pitch });
      if (witness.afterNarrow) {
        const staleId = "stale-save-after-wal-redo";
        assert.deepEqual(await store.replace(key, after.revision, checkpoint.bytes, staleId), { state: "conflict" });
        assert.equal(await store.readSaveReceipt(key, after.revision, checkpoint.bytes, staleId), undefined);
        const { operationId, title, expectedIdentity } = witness.afterNarrow;
        const grants = { title: subscriptions.title, "note-pitch": { id: replacement.subscriptionId } };
        const payload = encode(title);
        const applyTitle = (id, revision) => session.apply(id, revision, "edit-after-note-narrowed", "edit-title", payload);
        const previous = await store.read(key);
        const previousViews = readWalStage("before-denials", 4, grants).scopes;
        const previousCalls = titleEditCalls;
        const redoReceipt = { state: "saved", revision: previous.revision };
        const denials = [
          { name: "narrowed-retired-edit-denied", id: retired, code: "SDK.STALE_ARTIFACT" },
          { name: "narrowed-pitch-edit-denied", id: replacement.subscriptionId, code: "SDK.INVALID_ARGUMENT" },
        ];
        const stages = [];
        for (const { name, id, code } of denials) {
          await assert.rejects(applyTitle(id, 4), error => error instanceof SdkError && error.diagnostic.code === code);
          assert.equal(titleEditCalls, previousCalls);
          assert.equal(session.revision, 4);
          assert.equal(session.savedRevision, 4);
          assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), previous.bytes.copyBytes());
          const current = await store.read(key);
          assert.equal(current.revision, previous.revision);
          assert.deepEqual(current.bytes.copyBytes(), previous.bytes.copyBytes());
          assert.deepEqual(await store.readSaveReceipt(key, restored.revision, previous.bytes, witness.redoOperationId),
            redoReceipt);
          assert.equal(await store.readSaveReceipt(key, previous.revision, expectedIdentity, operationId), undefined);
          const stage = readWalStage(name, 4, grants);
          assert.deepEqual(stage.scopes, previousViews);
          stages.push(stage);
        }
        assert.equal(await applyTitle(grants.title.id, 4), 5);
        assert.equal(titleEditCalls, previousCalls + 1);
        const edited = readWalStage("narrowed-edit", 4, grants);
        assert.deepEqual(edited.scopes.title.value, { title });
        assert.deepEqual(edited.scopes["note-pitch"].value, { pitch });
        activeOperationId = operationId;
        assert.equal(await session.save(), 5);
        const saved = await store.read(key);
        const savedStage = readWalStage("narrowed-edit-save", 5, grants);
        await assert.rejects(applyTitle(grants.title.id, 5),
          error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT");
        assert.equal(titleEditCalls, previousCalls + 1);
        assert.equal(session.savedRevision, 5);
        const replay = readWalStage("narrowed-edit-replay-denied", 5, grants);
        assert.equal(replay.revision, 5);
        assert.deepEqual(replay.scopes, savedStage.scopes);
        assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), saved.bytes.copyBytes());
        const retained = await store.read(key);
        assert.equal(retained.revision, saved.revision);
        assert.deepEqual(retained.bytes.copyBytes(), saved.bytes.copyBytes());
        assert.deepEqual(await store.readSaveReceipt(key, previous.revision, expectedIdentity, operationId),
          { state: "saved", revision: saved.revision });
        walNarrowed.followup = { stages: [...stages, edited, savedStage, replay],
          saved: { revision: saved.revision, packageIdentity: await saved.bytes.identify() } };
        if (witness.afterReplay) {
          const { operationId: nextOperation, title: nextTitle, expectedIdentity: nextIdentity } = witness.afterReplay;
          assert.equal(await session.apply(grants.title.id, 5, "fresh-edit-after-replay", "edit-title", encode(nextTitle)), 6);
          assert.equal(titleEditCalls, previousCalls + 2);
          const next = readWalStage("narrowed-fresh-edit", 5, grants);
          assert.deepEqual(next.scopes.title.value, { title: nextTitle });
          assert.deepEqual(next.scopes["note-pitch"].value, { pitch });
          activeOperationId = nextOperation;
          assert.equal(await session.save(), 6);
          const nextSaved = await store.read(key);
          assert.deepEqual(await nextSaved.bytes.identify(), nextIdentity);
          assert.deepEqual(await store.readSaveReceipt(key, previous.revision, expectedIdentity, operationId),
            { state: "saved", revision: saved.revision });
          walNarrowed.followup.stages.push(next, readWalStage("narrowed-fresh-edit-save", 6, grants));
          walNarrowed.followup.nextSaved = { revision: nextSaved.revision, packageIdentity: nextIdentity };
          walNarrowed.followup.notices = Object.fromEntries(Object.entries(grants).map(([scope, { id }]) =>
            [scope, session.notice(id, 5)]));
        }
        assert.throws(() => session.read(retired, session.revision),
          error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
      }
    }
  }
  if (witness.competingSave) {
    assert.ok(saving && witness.testRetiredEdit);
    const { title, winnerPath, writer, winnerOperationId, operationId, localIdentity } = witness.competingSave;
    assert.equal(await session.apply(subscriptions.title.id, 2, "edit-before-wal-conflict", "edit-title", encode(title)), 3);
    captureWalStage("conflict-local-edit", 2);
    const local = session.exportSnapshot().artifact;
    assert.deepEqual(await local.identify(), localIdentity);
    async function saveFromIndependentWriter(previousRevision, source, opId) {
      const [, receiptJson] = execFileSync(process.execPath,
        [writer, database, key, previousRevision, source, opId],
        { encoding: "utf8", input: "", timeout: 20_000 }).trim().split(/\r?\n/u);
      const current = await store.read(key);
      const receipt = { state: "saved", revision: current.revision };
      assert.deepEqual(JSON.parse(receiptJson), receipt);
      assert.deepEqual(await store.readSaveReceipt(key, previousRevision, current.bytes, opId), receipt);
      return current;
    }
    const winner = await saveFromIndependentWriter(after.revision, winnerPath, winnerOperationId);
    const winnerReceipt = { state: "saved", revision: winner.revision };
    activeOperationId = operationId;
    const stale = error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT";
    await assert.rejects(session.save(), stale);
    assert.equal(session.savedRevision, 2);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), local.copyBytes());
    const retained = await store.read(key);
    assert.equal(retained.revision, winner.revision);
    assert.deepEqual(retained.bytes.copyBytes(), winner.bytes.copyBytes());
    assert.equal(await store.readSaveReceipt(key, after.revision, localIdentity, operationId), undefined);
    assert.throws(() => session.reloadSaved(3, winner.bytes), stale);
    captureWalStage("conflict-save-denied", 3);

    views = project(await inspectNativeOstfpCandidate(winner.bytes.copyBytes(), limits));
    assert.equal(session.discardAndReloadSaved(3, winner.bytes), 4);
    persisted = winner;
    assert.equal(session.savedRevision, 4);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), winner.bytes.copyBytes());
    assert.throws(() => session.undo(), /No edit to undo/);
    captureWalStage("conflict-reloaded", 3);
    conflictReload = { revision: winner.revision, packageIdentity: await winner.bytes.identify() };
    if (witness.afterReload) {
      const { title: newTitle, operationId: newOperation, expectedIdentity } = witness.afterReload;
      assert.equal(await session.apply(subscriptions.title.id, 4, "edit-after-wal-reload", "edit-title", encode(newTitle)), 5);
      const stage = readWalStage("conflict-resumed-edit", 4, subscriptions);
      assert.deepEqual(stage.scopes.title.value, { title: newTitle });
      assert.deepEqual(stage.scopes["note-pitch"].value, subscriptions["note-pitch"].value);
      walTrace.push(stage);
      activeOperationId = newOperation;
      if (witness.afterReload.failReceiptFirst) {
        const draftBytes = session.exportSnapshot().artifact;
        const fault = new DatabaseSync(database);
        try {
          fault.exec(`CREATE TRIGGER fail_resumed_receipt AFTER INSERT ON ostf_checkpoint_receipts
            BEGIN SELECT RAISE(ABORT, 'injected resumed receipt failure'); END`);
          try {
            await assert.rejects(session.save(), /injected resumed receipt failure/u);
          } finally {
            fault.exec("DROP TRIGGER fail_resumed_receipt");
          }
        } finally {
          fault.close();
        }
        assert.equal(session.revision, 5);
        assert.equal(session.savedRevision, 4);
        assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), draftBytes.copyBytes());
        const unchanged = await store.read(key);
        assert.equal(unchanged.revision, winner.revision);
        assert.deepEqual(unchanged.bytes.copyBytes(), winner.bytes.copyBytes());
        assert.deepEqual(await store.readSaveReceipt(key, after.revision, winner.bytes, winnerOperationId), winnerReceipt);
        assert.equal(await store.readSaveReceipt(key, winner.revision, draftBytes, newOperation), undefined);
        captureWalStage("conflict-resumed-save-failed", 5);
      }
      if (witness.afterReload.intervening) {
        const { path, operationId, followup } = witness.afterReload.intervening;
        const intervening = await saveFromIndependentWriter(winner.revision, path, operationId);
        const working = session.exportSnapshot().artifact;
        await assert.rejects(session.save(), stale);
        assert.equal(session.revision, 5);
        assert.equal(session.savedRevision, 4);
        assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), working.copyBytes());
        const stored = await store.read(key);
        assert.equal(stored.revision, intervening.revision);
        assert.deepEqual(stored.bytes.copyBytes(), intervening.bytes.copyBytes());
        assert.equal(await store.readSaveReceipt(key, winner.revision, working, newOperation), undefined);
        const rejected = readWalStage("conflict-resumed-retry-denied", 5, subscriptions);
        assert.deepEqual(rejected.scopes, walTrace.at(-1).scopes);
        walTrace.push(rejected);
        resumedConflict = { revision: intervening.revision, packageIdentity: await intervening.bytes.identify() };
        if (followup) {
          assert.throws(() => session.reloadSaved(5, intervening.bytes), stale);
          const interveningViews = project(await inspectNativeOstfpCandidate(intervening.bytes.copyBytes(), limits));
          views = interveningViews;
          assert.equal(session.discardAndReloadSaved(5, intervening.bytes), 6);
          persisted = intervening;
          assert.equal(session.savedRevision, 6);
          assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), intervening.bytes.copyBytes());
          assert.throws(() => session.undo(), /No edit to undo/);
          captureWalStage("retry-conflict-reloaded", 5);
          assert.equal(await session.apply(subscriptions.title.id, 6, "edit-after-retry-conflict", "edit-title",
            encode(followup.title)), 7);
          const edited = readWalStage("retry-conflict-edited", 6, subscriptions);
          assert.deepEqual(edited.scopes.title.value, { title: followup.title });
          assert.deepEqual(edited.scopes["note-pitch"].value, subscriptions["note-pitch"].value);
          walTrace.push(edited);
          activeOperationId = followup.operationId;
          assert.equal(await session.save(), 7);
          const saved = await store.read(key);
          assert.deepEqual(await saved.bytes.identify(), followup.expectedIdentity);
          assert.equal(await store.readSaveReceipt(key, winner.revision, working, newOperation), undefined);
          assert.deepEqual(await store.readSaveReceipt(key, intervening.revision, saved.bytes, followup.operationId),
            { state: "saved", revision: saved.revision });
          captureWalStage("retry-conflict-saved", 7);
          saveAfterRetryConflict = { revision: saved.revision, packageIdentity: followup.expectedIdentity };
          if (followup.undoOperationId) {
            const editedViews = views;
            activeOperationId = followup.undoOperationId;
            views = interveningViews;
            assert.equal(session.undo(), 8);
            assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), intervening.bytes.copyBytes());
            captureWalStage("retry-conflict-undo", 7);
            assert.equal(await session.save(), 8);
            const restored = await store.read(key);
            assert.deepEqual(restored.bytes.copyBytes(), intervening.bytes.copyBytes());
            const restoredIdentity = await restored.bytes.identify();
            assert.deepEqual(await store.readSaveReceipt(key, saved.revision, restoredIdentity, followup.undoOperationId),
              { state: "saved", revision: restored.revision });
            assert.deepEqual(await store.readSaveReceipt(key, winner.revision, restoredIdentity, operationId),
              { state: "saved", revision: intervening.revision });
            captureWalStage("retry-conflict-undo-save", 8);
            undoAfterRetryConflict = { revision: restored.revision, packageIdentity: restoredIdentity };
            if (followup.redoOperationId) {
              const staleId = "stale-retry-conflict-undo-overwrite";
              assert.deepEqual(await store.replace(key, intervening.revision, saved.bytes, staleId), { state: "conflict" });
              assert.equal(await store.readSaveReceipt(key, intervening.revision, saved.bytes, staleId), undefined);
              activeOperationId = followup.redoOperationId;
              views = editedViews;
              assert.equal(session.redo(), 9);
              assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), saved.bytes.copyBytes());
              captureWalStage("retry-conflict-redo", 8);
              assert.equal(await session.save(), 9);
              const redone = await store.read(key);
              assert.deepEqual(redone.bytes.copyBytes(), saved.bytes.copyBytes());
              const identity = await redone.bytes.identify();
              assert.deepEqual(await store.readSaveReceipt(key, restored.revision, identity, followup.redoOperationId),
                { state: "saved", revision: redone.revision });
              assert.deepEqual(await store.readSaveReceipt(key, intervening.revision, identity, followup.operationId),
                { state: "saved", revision: saved.revision });
              captureWalStage("retry-conflict-redo-save", 9);
              redoAfterRetryConflict = { revision: redone.revision, packageIdentity: identity };
              const staleRedoId = "stale-retry-conflict-redo-overwrite";
              assert.deepEqual(await store.replace(key, saved.revision, intervening.bytes, staleRedoId), { state: "conflict" });
              assert.equal(await store.readSaveReceipt(key, saved.revision, intervening.bytes, staleRedoId), undefined);
              const { operationId, change, expectedIdentity } = followup.velocityEdit;
              const velocityOperation = "edit-note-velocity";
              let velocityEditCalls = 0;
              const editor = session.join("notes", new Map([[velocityOperation, async (item, payload) => {
                velocityEditCalls++;
                const edited = await writeOstfpNoteVelocities(item.copyBytes(), await item.identify(), limits,
                  { trackId: witness.trackId, clipId: witness.clipId }, [witness.noteId],
                  parseDraftVelocityChanges(payload.copyBytes()), { candidate: true });
                views = project(await inspectNativeOstfpCandidate(edited.copyBytes(), limits));
                return edited;
              }]]));
              const readNote = revision =>
                JSON.parse(Buffer.from(session.read(editor.subscriptionId, revision).view.copyBytes())).notes[0];
              const before = readNote(9);
              const payload = encode([change]);
              const applyVelocity = id => session.apply(id, 9, operationId, velocityOperation, payload);
              await assert.rejects(applyVelocity(subscriptions["note-pitch"].id),
                error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
              assert.equal(velocityEditCalls, 0);
              assert.equal(session.savedRevision, 9);
              assert.equal(session.revision, 9);
              assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), redone.bytes.copyBytes());
              assert.deepEqual(readNote(9), before);
              const current = await store.read(key);
              assert.equal(current.revision, redone.revision);
              assert.deepEqual(current.bytes.copyBytes(), redone.bytes.copyBytes());
              assert.equal(await store.readSaveReceipt(key, redone.revision, expectedIdentity, operationId), undefined);
              captureWalStage("retry-conflict-velocity-denied", 9);
              assert.equal(await applyVelocity(editor.subscriptionId), 10);
              assert.equal(velocityEditCalls, 1);
              assert.deepEqual(readNote(10), { ...before, velocity: change.after });
              captureWalStage("retry-conflict-velocity", 9);
              activeOperationId = operationId;
              assert.equal(await session.save(), 10);
              const stored = await store.read(key);
              const storedArchive = await inspectNativeOstfpCandidate(stored.bytes.copyBytes(), limits);
              assert.deepEqual(storedArchive.resolveResource("production.json", "productionAsset", "source-audio").copyBytes(),
                audio.copyBytes());
              const packageIdentity = await stored.bytes.identify();
              assert.deepEqual(await store.readSaveReceipt(key, redone.revision, packageIdentity, operationId),
                { state: "saved", revision: stored.revision });
              captureWalStage("retry-conflict-velocity-save", 10);
              const editorNotice = session.notice(editor.subscriptionId, 9);
              assert.ok(editorNotice);
              velocityAfterRetryConflict = { revision: stored.revision, packageIdentity, pid: process.pid,
                noteView: { notes: [readNote(10)] },
                notices: { ...Object.fromEntries(Object.entries(subscriptions).map(([scope, { id }]) =>
                  [scope, session.notice(id, 9)])), notes: editorNotice } };
            }
          }
        }
      } else {
        assert.equal(await session.save(), 5);
        const resumed = await store.read(key);
        const resumedArchive = await inspectNativeOstfpCandidate(resumed.bytes.copyBytes(), limits);
        const resumedAudio = resumedArchive.resolveResource("production.json", "productionAsset", "source-audio");
        assert.deepEqual(resumedAudio.copyBytes(), audio.copyBytes());
        assert.deepEqual(await resumed.bytes.identify(), expectedIdentity);
        assert.deepEqual(await store.readSaveReceipt(key, winner.revision, expectedIdentity, newOperation),
          { state: "saved", revision: resumed.revision });
        assert.deepEqual(await store.readSaveReceipt(key, after.revision, winner.bytes, winnerOperationId), winnerReceipt);
        assert.equal(await store.readSaveReceipt(key, after.revision, localIdentity, operationId), undefined);
        captureWalStage("conflict-resumed-save", 5);
        resumedSave = { revision: resumed.revision, packageIdentity: expectedIdentity };
      }
    }
  }
  if (saving && witness.interruptSave) {
    process.exitCode = 73;
  } else {
    process.stdout.write(JSON.stringify({
      storageRevision: checkpoint.revision,
      packageIdentity: await checkpoint.bytes.identify(),
      audioIdentity: await audio.identify(),
      subscriptions,
      updated,
      proposedIdentity,
      earlierSave,
      currentSave,
      conflictReload,
      resumedSave,
      resumedConflict,
      saveAfterRetryConflict,
      undoAfterRetryConflict,
      redoAfterRetryConflict,
      velocityAfterRetryConflict,
      savedNativeVelocity,
      saved: witness.mode === "save" ? { revision: after.revision, packageIdentity: await after.bytes.identify() } : undefined,
      restored,
      redone,
      walTrace: walTrace.length ? walTrace : undefined,
      walNarrowed,
    }));
  }
} finally {
  session?.close();
  store.close();
}
