import assert from "node:assert/strict";
import { execFile, execFileSync, spawnSync } from "node:child_process";
import { once } from "node:events";
import { mkdir, mkdtemp, readFile, readdir, rm, rmdir, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { createInterface } from "node:readline";
import { DatabaseSync } from "node:sqlite";
import { setTimeout as delay } from "node:timers/promises";
import { fileURLToPath } from "node:url";
import { sdkModule } from "./reference-sdk.mjs";

const {
  ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, encodeDraftScaleContext, encodeDraftToolProposalRequest,
  inspectNativeOstfpCandidate, negotiateDraftTool, parseDraftToolDescription, parseDraftVelocityChanges, readDraftScaleContext,
  replaceCandidateScoreTitle, writeDraftCoreScaleAdditions, writeOstfpNoteVelocities, writeOstfpScaleAdditions,
} = await import(sdkModule("index.js"));
const { SqliteEfficientCheckpointStorage } = await import(sdkModule("../storage/sqlite.mjs"));

const [probe, loader, fixture, mode, python] = process.argv.slice(2);
assert.ok(probe && loader && fixture && [undefined, "--ostfp"].includes(mode) && process.argv.length <= 7,
  "Supply the Windows Project Sync test executable, proposal loader, VST3 module and optional --ostfp [PYTHON].");
const packaged = mode === "--ostfp";
const limit = 1_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 32 };
const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limit);
const decode = value => JSON.parse(Buffer.from(value.copyBytes()));
const inspectPackage = artifact => inspectNativeOstfpCandidate(artifact.copyBytes(), limits);
const scoreOf = async artifact => packaged ? (await inspectPackage(artifact)).score.original : artifact;
let original;
if (packaged) {
  original = ByteSequence.capture(await readFile(new URL("../mixer-sends/two-sends.ostfp", import.meta.url)), limit);
} else {
  const score = JSON.parse(await readFile(new URL("../../6.0/a-path-into-the-chorus.ostf", import.meta.url)));
  delete score.song.primaryLyricDocumentId;
  for (const key of Object.keys(score.lyrics)) score.lyrics[key] = [];
  original = encode(score);
}
const selected = decode(await scoreOf(original)).tracks[0].clips[1].notes[0].id;
const startTick = 480;
const endTick = 960;
const operation = "edit-scale";
const target = "harmony-range";
const hostOffer = { revisions: [1], operations: [{ operation, target, requiredHostFeatures: [] }] };
const features = new Set(["edit-transaction"]);
const readViews = async artifact => {
  const current = decode(await scoreOf(artifact));
  const note = current.tracks[0].clips[1].notes.find(item => item.id === selected);
  assert.ok(note);
  return new Map([
    ["harmony", encode({ scales: current.harmony.scales })],
    ["notes", encode({ notes: [note] })],
    ["sections", encode({ sections: current.timeline.sections })],
    ["title", encode({ title: current.song.title })],
  ]);
};
// Inspect the complete artifact on the control path before the synchronous projector publishes it.
const preparedViews = new WeakMap();
const edits = new Map([[operation, async (artifact, payload) => {
  const identity = await artifact.identify();
  const edited = packaged
    ? await writeOstfpScaleAdditions(artifact.copyBytes(), identity, limits, startTick, endTick,
      payload.copyBytes(), { candidate: true })
    : (await writeDraftCoreScaleAdditions(artifact.copyBytes(), identity, limit,
      startTick, endTick, payload.copyBytes())).output;
  preparedViews.set(edited, await readViews(edited));
  return edited;
}]]);
const namespace = "score";
const workspace = await mkdtemp(join(tmpdir(), "ostf-native-saved-sync-"));
const database = join(workspace, "score.sqlite");
const transport = fileURLToPath(new URL("./vst3-transport.mjs", import.meta.url));
const callTool = (...args) => execFileSync(process.execPath,
  [transport, resolve(loader), resolve(fixture), ...args], { maxBuffer: 65536, timeout: 20_000 });
const reopen = async () => {
  const reader = new SqliteEfficientCheckpointStorage(database, limit);
  try {
    return await reader.read(namespace);
  } finally {
    reader.close();
  }
};

async function verifyPackageEdit(before, after) {
  const originalPackage = await inspectPackage(before);
  const changedPackage = await inspectPackage(after);
  assert.deepEqual([...changedPackage.memberPaths].sort(), [...originalPackage.memberPaths].sort());
  const scorePath = originalPackage.scorePath;
  assert.equal(changedPackage.scorePath, scorePath);
  const productionPath = "production.json";
  for (const path of originalPackage.memberPaths) {
    if (["manifest.json", scorePath, productionPath].includes(path)) continue;
    assert.deepEqual(changedPackage.readMember(path).copyBytes(), originalPackage.readMember(path).copyBytes());
  }
  const originalAudio = originalPackage.resolveResource(productionPath, "productionAsset", "source-audio");
  assert.deepEqual(changedPackage.resolveResource(productionPath, "productionAsset", "source-audio").copyBytes(),
    originalAudio.copyBytes());

  const expectedManifest = decode(originalPackage.readMember("manifest.json"));
  const expectedProduction = decode(originalPackage.readMember(productionPath));
  const scoreDigest = (await changedPackage.score.original.identify()).sha256;
  assert.notEqual(scoreDigest, expectedManifest.score.sha256);
  expectedManifest.score.sha256 = scoreDigest;
  expectedProduction.score.sha256 = scoreDigest;
  const production = changedPackage.readMember(productionPath);
  assert.deepEqual(decode(production), expectedProduction);
  expectedManifest.documents.find(document => document.path === productionPath).sha256 = (await production.identify()).sha256;
  assert.deepEqual(decode(changedPackage.readMember("manifest.json")), expectedManifest);
}

async function verifyPythonHost(expected, request, proposal) {
  const working = join(workspace, "python-work.ostfp");
  const configuration = join(workspace, "python-request.json");
  await writeFile(working, original.copyBytes(), { flag: "wx" });
  await writeFile(configuration, JSON.stringify({
    operation, mode: "commit", startTick, endTick, native: [resolve(loader), resolve(fixture)],
  }), { flag: "wx" });
  const host = fileURLToPath(new URL("./host.py", import.meta.url));
  const result = JSON.parse(execFileSync(python, [host, working, configuration, workspace], {
    encoding: "utf8", maxBuffer: 65536, timeout: 35_000,
  }));
  assert.equal(result.status, "committed-and-undone");
  assert.deepEqual(JSON.parse(await readFile(join(workspace, "request.json"))),
    decode(ByteSequence.capture(request, limit)));
  assert.deepEqual(await readFile(join(workspace, "proposal.json")), Buffer.from(proposal.copyBytes()));
  const saved = ByteSequence.capture(await readFile(join(workspace, "saved.ostfp")), limit);
  await verifyPackageEdit(original, saved);
  const jsArchive = await inspectPackage(expected);
  const pyArchive = await inspectPackage(saved);
  assert.deepEqual(await readFile(join(workspace, "reopened.ostf")), Buffer.from(pyArchive.score.original.copyBytes()));
  assert.deepEqual([...pyArchive.memberPaths].sort(), [...jsArchive.memberPaths].sort());
  for (const path of jsArchive.memberPaths) {
    assert.deepEqual(pyArchive.readMember(path).copyBytes(), jsArchive.readMember(path).copyBytes(), path);
  }
  const restored = new SqliteEfficientCheckpointStorage(join(workspace, "host.sqlite"), limit);
  try {
    assert.deepEqual((await restored.read("project")).bytes.copyBytes(), original.copyBytes());
    assert.equal(Buffer.from((await restored.read("unrelated")).bytes.copyBytes()).toString(), "unrelated project");
  } finally {
    restored.close();
  }
  console.log("PASS: Python and JavaScript shared the native proposal, saved identical members and restored the original ZIP");
}

async function verifySaveConflict(session, editor, observer, savedEdit, savedUndo) {
  const { output: competitor } = await replaceCandidateScoreTitle(
    savedUndo.bytes.copyBytes(), limits, "Saved by another host");
  const competing = new SqliteEfficientCheckpointStorage(database, limit);
  try {
    assert.equal((await competing.replace(namespace, savedUndo.revision, competitor)).state, "saved");
  } finally {
    competing.close();
  }
  const external = await reopen();
  assert.deepEqual(external.bytes.copyBytes(), competitor.copyBytes());
  const packageView = await inspectPackage(external.bytes);
  assert.equal(decode(packageView.score.original).song.title, "Saved by another host");

  assert.equal(session.redo(), 4);
  const ids = [editor.subscriptionId, observer.subscriptionId];
  for (const id of ids) assert.equal(session.notice(id, 3).projectRevision, 4);
  const workingViews = ids.map(id => session.read(id, 4).view);
  const checkFailedSave = async (revision, workingArtifact) => {
    await assert.rejects(session.save(),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.equal(session.revision, revision);
    assert.equal(session.savedRevision, 3);
    for (const id of ids) assert.equal(session.notice(id, revision), undefined);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), workingArtifact.copyBytes());
    const stored = await reopen();
    assert.equal(stored.revision, external.revision);
    assert.deepEqual(stored.bytes.copyBytes(), external.bytes.copyBytes());
  };
  await checkFailedSave(4, savedEdit.bytes);
  await checkFailedSave(4, savedEdit.bytes);
  for (const [index, id] of ids.entries()) {
    assert.deepEqual(session.read(id, 4).view.copyBytes(), workingViews[index].copyBytes());
  }

  assert.equal(session.undo(), 5);
  for (const id of ids) assert.equal(session.notice(id, 4).projectRevision, 5);
  await checkFailedSave(5, savedUndo.bytes);
  console.log("PASS: a competing OSTFP save survived a failed save, retry and Undo save without extra sync notices");
}

async function verifyReloadBaseline(storage, descriptor) {
  let baseline = await reopen();
  const initial = baseline.bytes;
  await prepare(baseline.bytes);
  const attempts = [];
  const unconfirmedOperation = "unconfirmed-after-reload";
  const competingOperation = "competing-after-reload";
  let recoveredReceipt;
  let intervening;
  let resumed = false;
  const competing = new SqliteEfficientCheckpointStorage(database, limit);
  const session = new ExternalOstfSession("reload-native-reference", baseline.bytes, artifact => {
    const views = preparedViews.get(artifact);
    if (!views) throw new Error("View projection unavailable");
    return views;
  }, async (before, after) => {
    assert.deepEqual(before.copyBytes(), baseline.bytes.copyBytes());
    attempts.push(baseline.revision);
    const expectedStorageRevision = baseline.revision;
    if (resumed) {
      const result = await storage.replace(namespace, expectedStorageRevision, after, "save-after-discard");
      if (result.state !== "saved") return false;
      baseline = { revision: result.revision, bytes: after };
      return true;
    }
    if (attempts.length > 1) {
      // The second request never reaches SQLite. A replay uses the same operation ID.
      if (attempts.length > 2) {
        const retry = await storage.replace(namespace, expectedStorageRevision, after, unconfirmedOperation);
        assert.equal(retry.state, "conflict");
      }
      const receipt = await storage.readSaveReceipt(namespace, expectedStorageRevision, after, unconfirmedOperation);
      assert.equal(receipt, undefined);
      return false;
    }
    const operationId = "first-save-after-reload";
    // Discard the direct response to emulate losing the acknowledgement after the write.
    await storage.replace(namespace, expectedStorageRevision, after, operationId);
    const committed = await competing.read(namespace);
    assert.deepEqual(committed.bytes.copyBytes(), after.copyBytes());
    intervening = await saveExternally(await titleEdit(after, "Intervening external title"), committed.revision);
    recoveredReceipt = await competing.readSaveReceipt(namespace, expectedStorageRevision, after, operationId);
    assert.deepEqual(recoveredReceipt, { state: "saved", revision: committed.revision });
    baseline = { revision: recoveredReceipt.revision, bytes: after };
    return true;
  });
  try {
    const editor = session.join("title", new Map([["title", (artifact, payload) => titleEdit(artifact, decode(payload))]]));
    const observer = session.join("notes");
    const external = await saveExternally(await titleEdit(baseline.bytes, "Reloaded external title"));
    const beforeReload = baseline;
    preparedViews.delete(external.bytes);
    assert.throws(() => reload(1, external), /View projection unavailable/);
    assert.equal(baseline, beforeReload);
    assert.equal(session.revision, 1);
    assert.equal(session.savedRevision, 1);
    assert.equal(session.notice(editor.subscriptionId, 1), undefined);
    assert.deepEqual(session.read(editor.subscriptionId, 1).view.copyBytes(), editor.view.copyBytes());
    const stillExternal = await reopen();
    assert.equal(stillExternal.revision, external.revision);
    assert.deepEqual(stillExternal.bytes.copyBytes(), external.bytes.copyBytes());
    await prepare(external.bytes);
    assert.equal(reload(1, external), 2);
    assert.equal(session.savedRevision, 2);
    assert.equal(session.notice(editor.subscriptionId, 1).projectRevision, 2);
    assert.equal(session.notice(observer.subscriptionId, 1).projectRevision, 2);
    assert.deepEqual(decode(session.read(editor.subscriptionId, 2).view), { title: "Reloaded external title" });
    assert.deepEqual(session.read(observer.subscriptionId, 2).view.copyBytes(), observer.view.copyBytes());

    assert.equal(await session.apply(editor.subscriptionId, 2, "first-after-reload", "title",
      encode("First local save after reload")), 3);
    assert.equal(await session.save(), 3);
    assert.equal(attempts.at(-1), external.revision);
    const saved = session.exportSnapshot().artifact;
    assert.equal(baseline.revision, recoveredReceipt.revision);
    assert.notEqual(baseline.revision, intervening.revision);
    const current = await reopen();
    assert.equal(current.revision, intervening.revision);
    assert.deepEqual(current.bytes.copyBytes(), intervening.bytes.copyBytes());
    assert.equal(session.notice(observer.subscriptionId, 3), undefined);
    assert.equal(reload(3, intervening), 4);
    assert.deepEqual(decode(session.read(editor.subscriptionId, 4).view), { title: "Intervening external title" });

    const sameBytes = await saveExternally(baseline.bytes);
    assert.notEqual(sameBytes.revision, baseline.revision);
    assert.equal(reload(4, sameBytes), 4);
    assert.equal(session.notice(observer.subscriptionId, 4), undefined);
    assert.equal(await session.apply(editor.subscriptionId, 4, "second-after-reload", "title",
      encode("Unsaved title after reload")), 5);

    const local = session.exportSnapshot();
    const winner = await saveExternally(local.artifact, sameBytes.revision, competingOperation);
    assert.deepEqual(await storage.readSaveReceipt(namespace, sameBytes.revision, local.artifact, competingOperation),
      { state: "saved", revision: winner.revision });
    assert.throws(() => reload(5, winner), /unsaved session/);
    for (const attempt of ["unconfirmed write", "replay"]) {
      await assert.rejects(session.save(),
        error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT", attempt);
      assert.equal(session.savedRevision, 4);
    }
    assert.deepEqual(attempts, [external.revision, sameBytes.revision, sameBytes.revision]);
    assert.equal(session.savedRevision, 4);
    assert.equal(session.revision, 5);
    assert.equal(session.notice(observer.subscriptionId, 5), undefined);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), local.artifact.copyBytes());
    const stored = await reopen();
    assert.equal(stored.revision, winner.revision);
    assert.deepEqual(stored.bytes.copyBytes(), winner.bytes.copyBytes());
    assert.deepEqual(stored.bytes.copyBytes(), local.artifact.copyBytes());
    await verifyPackageEdit(original, stored.bytes);
    // Undo publishes a new revision. This alone does not acknowledge a save.
    assert.equal(session.undo(), 6);
    assert.equal(session.notice(editor.subscriptionId, 5).projectRevision, 6);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), sameBytes.bytes.copyBytes());
    assert.throws(() => reload(6, stored), /unsaved session/);
    assert.equal(session.savedRevision, 4);
    assert.throws(() => session.discardAndReloadSaved(5, stored.bytes), /changed revision/);
    preparedViews.delete(stored.bytes);
    assert.throws(() => session.discardAndReloadSaved(6, stored.bytes), /View projection unavailable/);
    assert.equal(session.revision, 6);
    assert.equal(session.savedRevision, 4);
    assert.equal(session.notice(editor.subscriptionId, 6), undefined);
    assert.equal(baseline.revision, sameBytes.revision);
    const beforeDiscard = [
      session.read(editor.subscriptionId, 6), session.read(observer.subscriptionId, 6),
    ];
    assert.equal(session.redo(), 7);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), stored.bytes.copyBytes());
    await prepare(stored.bytes);
    assert.equal(session.discardAndReloadSaved(7, stored.bytes), 8);
    baseline = stored;
    assert.equal(session.savedRevision, 8);
    assert.equal(session.notice(editor.subscriptionId, 7).projectRevision, 8);
    assert.equal(session.notice(observer.subscriptionId, 7).projectRevision, 8);
    const afterDiscard = [
      session.read(editor.subscriptionId, 8), session.read(observer.subscriptionId, 8),
    ];
    assert.throws(() => session.undo(), /No edit to undo/);
    assert.throws(() => session.redo(), /No edit to redo/);
    assert.equal(session.reloadSaved(8, stored.bytes), 8);
    assert.equal(session.notice(editor.subscriptionId, 8), undefined);
    assert.equal((await reopen()).revision, winner.revision);
    assert.deepEqual(attempts, [external.revision, sameBytes.revision, sameBytes.revision]);
    const sections = session.replaceSubscription(observer.subscriptionId, "sections");
    assert.equal(sections.projectRevision, afterDiscard[1].projectRevision);
    assert.notEqual(sections.subscriptionId, observer.subscriptionId);
    assert.throws(() => session.read(observer.subscriptionId, 8),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    await assert.rejects(session.apply(sections.subscriptionId, 8, "read-only-title", "title", encode("Denied")),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    assert.equal(session.revision, 8);
    const sectionsClient = new ProjectSyncClient(sections);
    resumed = true;
    assert.equal(await session.apply(editor.subscriptionId, 8, "edit-after-discard", "title",
      encode("Saved after explicit reload")), 9);
    assert.equal(session.notice(editor.subscriptionId, 8).projectRevision, 9);
    const sectionNotice = session.notice(sections.subscriptionId, 8);
    assert.equal(sectionsClient.notify(sectionNotice), true);
    assert.equal(sectionsClient.accept(afterDiscard[1]), false);
    const sectionsRequest = sectionsClient.readRequest();
    const editedSections = session.read(sectionsRequest.subscriptionId, sectionsRequest.projectRevision);
    assert.equal(sectionsClient.accept(editedSections), true);
    const afterEdit = [
      session.read(editor.subscriptionId, 9), editedSections,
    ];
    assert.equal(await session.save(), 9);
    assert.equal(session.notice(editor.subscriptionId, 9), undefined);
    assert.equal(session.notice(sections.subscriptionId, 9), undefined);
    assert.equal(attempts.at(-1), winner.revision);
    const resumedSave = await reopen();
    assert.deepEqual(resumedSave.bytes.copyBytes(), session.exportSnapshot().artifact.copyBytes());
    await verifyPackageEdit(original, resumedSave.bytes);
    const persisted = await readViews(resumedSave.bytes);
    assert.deepEqual(afterEdit[0].view.copyBytes(), persisted.get("title").copyBytes());
    assert.deepEqual(afterEdit[1].view.copyBytes(), persisted.get("sections").copyBytes());
    const reopenedSections = await readReopenedSections(resumedSave.bytes, persisted, sectionNotice, sectionsClient);
    const unrelated = await readUnrelatedProject(sectionNotice, reopenedSections.latest);
    await verifyReconnectedProposal(storage, resumedSave.bytes, descriptor, () =>
      verifyNativeDiscard(beforeDiscard, afterDiscard, sections, afterEdit, reopenedSections, unrelated));
    console.log("PASS: identical OSTFP write did not confirm the missing operation; explicit discard and reload adopted the externally saved state");
    if (python) await verifyPythonReload(initial, {
      saved, intervening: intervening.bytes, local: local.artifact, winner: stored.bytes, resumed: resumedSave.bytes,
    });
  } finally {
    session.close();
    competing.close();
  }

  function reload(expectedRevision, checkpoint) {
    const revision = session.reloadSaved(expectedRevision, checkpoint.bytes);
    baseline = checkpoint;
    return revision;
  }

  async function saveExternally(artifact, expectedStorageRevision = baseline.revision, operationId) {
    const result = await competing.replace(namespace, expectedStorageRevision, artifact, operationId);
    assert.equal(result.state, "saved");
    const checkpoint = await reopen();
    assert.equal(checkpoint.revision, result.revision);
    await prepare(checkpoint.bytes);
    return checkpoint;
  }
}

async function scaleRequest(artifact, descriptor) {
  const context = readDraftScaleContext((await scoreOf(artifact)).copyBytes(), limit, startTick, endTick);
  return encodeDraftToolProposalRequest(hostOffer, descriptor, target, features, operation, encodeDraftScaleContext(context));
}

async function verifySaveAtCommitBoundary(database, storage, baseline, proposed, witness, writerRuntime, allowCommit) {
  const { name, command, args } = writerRuntime;
  const key = `${name}-reader-during-${allowCommit ? "commit" : "rollback"}`;
  const operationId = "save-title-under-reader-lock";
  const { state, revision } = await storage.replace(key, undefined, baseline);
  assert.equal(state, "saved");
  const proposedIdentity = await proposed.identify();
  const reader = new DatabaseSync(database, { readOnly: true });
  const probe = new DatabaseSync(database, { readOnly: true });
  let writer;
  try {
    assert.equal(reader.prepare("PRAGMA journal_mode").get().journal_mode, "delete");
    const checkpointSql = "SELECT CAST(revision AS TEXT) AS revision, data FROM ostf_checkpoints WHERE namespace = ?";
    const checkpoint = reader.prepare(checkpointSql);
    const receipt = reader.prepare("SELECT revision FROM ostf_checkpoint_receipts WHERE namespace = ? AND operation_id = ?");
    const assertOriginalSnapshot = () => {
      const row = checkpoint.get(key);
      assert.equal(row.revision, revision);
      assert.deepEqual(row.data, baseline.copyBytes());
      assert.equal(receipt.get(key, operationId), undefined);
    };
    reader.exec("BEGIN");
    assertOriginalSnapshot();
    const probeCheckpoint = probe.prepare(checkpointSql);

    writer = new Promise(resolveWriter => {
      const child = execFile(command, [...args, database, key], { encoding: "utf8", timeout: 20_000 },
        (error, stdout, stderr) => resolveWriter({ error, stdout, stderr }));
      child.stdin.on("error", () => { /* The process result carries the failure. */ });
      child.stdin.end(JSON.stringify({ ...witness, mode: "save", storageRevision: revision, operationId,
        expectedPackageIdentity: proposedIdentity }));
    });
    // With a rollback journal, SQLite blocks new readers when the writer tries to commit.
    const deadline = performance.now() + 4000;
    for (;;) {
      try {
        probeCheckpoint.get(key);
      } catch (error) {
        if (error.errcode !== 5) throw error;
        break;
      }
      assert.ok(performance.now() < deadline, "Writer did not reach the SQLite commit lock");
      await delay(10);
    }
    assertOriginalSnapshot();
    if (allowCommit) reader.exec("COMMIT");
    const result = await writer;
    if (!allowCommit) reader.exec("COMMIT");

    const stored = await storage.read(key);
    const savedReceipt = await storage.readSaveReceipt(key, revision, proposedIdentity, operationId);
    if (allowCommit) {
      assert.ifError(result.error);
      assert.equal(JSON.parse(result.stdout).saved.revision, stored.revision);
      assert.notEqual(stored.revision, revision);
      assert.deepEqual(stored.bytes.copyBytes(), proposed.copyBytes());
      assert.deepEqual(savedReceipt, { state: "saved", revision: stored.revision });
    } else {
      assert.equal(result.error?.code, 1, result.stderr);
      assert.match(result.stderr, /database is locked/u);
      assert.equal(stored.revision, revision);
      assert.deepEqual(stored.bytes.copyBytes(), baseline.copyBytes());
      assert.equal(savedReceipt, undefined);
    }
  } finally {
    reader.close();
    probe.close();
    await writer;
  }
}

async function verifyWalSaveSnapshot(workspace, baseline, proposed, witness, runtimes, descriptor) {
  const database = join(workspace, "wal-save-snapshot.sqlite");
  const config = new DatabaseSync(database);
  try {
    assert.equal(config.prepare("PRAGMA journal_mode = WAL").get().journal_mode, "wal");
  } finally {
    config.close();
  }
  const proposedIdentity = await proposed.identify();
  const latestTitle = "Second title saved while WAL reader stays open";
  const latest = await titleEdit(proposed, latestTitle);
  const latestIdentity = await latest.identify();
  await verifyPackageEdit(proposed, latest);
  const storage = new SqliteEfficientCheckpointStorage(database, limit);
  const operationId = "save-while-reader-holds-snapshot";
  const latestOperationId = "second-save-while-reader-holds-snapshot";
  const undoOperationId = "save-undo-to-first-ostfp";
  const redoOperationId = "save-redo-to-second-ostfp";
  const afterNarrow = { operationId: "save-title-after-pitch-narrowed", title: "Title after pitch-only attachment" };
  const narrowedEdit = await titleEdit(latest, afterNarrow.title);
  const narrowedIdentity = await narrowedEdit.identify();
  await verifyPackageEdit(latest, narrowedEdit);
  const afterReplay = { operationId: "save-fresh-title-after-replay-refusal", title: "New title after replay refusal" };
  const freshEdit = await titleEdit(narrowedEdit, afterReplay.title);
  const freshIdentity = await freshEdit.identify();
  await verifyPackageEdit(narrowedEdit, freshEdit);
  const reopenedTitle = "Title saved after reopening with fresh grants";
  const reopenedOperationId = "save-title-in-reopened-wal-host";
  const reopenedEdit = await titleEdit(freshEdit, reopenedTitle);
  const reopenedIdentity = await reopenedEdit.identify();
  await verifyPackageEdit(freshEdit, reopenedEdit);
  const localTitle = "Local title before the competing WAL save";
  const localEdit = await titleEdit(reopenedEdit, localTitle);
  const localIdentity = await localEdit.identify();
  const winningEdit = await titleEdit(reopenedEdit, "Title saved by an independent WAL writer");
  const winningIdentity = await winningEdit.identify();
  await verifyPackageEdit(reopenedEdit, winningEdit);
  const winnerPath = join(workspace, "wal-reopened-winning.ostfp");
  await writeFile(winnerPath, winningEdit.copyBytes(), { flag: "wx" });
  const competingSave = {
    title: localTitle, winnerPath, localIdentity, node: process.execPath,
    writer: fileURLToPath(new URL("./project-sync-writer.mjs", import.meta.url)),
    winnerOperationId: "wal-reopened-external-save", operationId: "wal-reopened-conflicting-save",
  };
  const recoveredTitle = "Title saved after explicitly reloading the winning OSTFP";
  const resumedEdit = await titleEdit(winningEdit, recoveredTitle);
  const resumedIdentity = await resumedEdit.identify();
  await verifyPackageEdit(winningEdit, resumedEdit);
  const afterReload = { title: recoveredTitle, expectedIdentity: resumedIdentity,
    operationId: "wal-save-after-conflict-reload", failReceiptFirst: true };
  const interveningEdit = await titleEdit(winningEdit, "Independent title saved before retry");
  const interveningIdentity = await interveningEdit.identify();
  await verifyPackageEdit(winningEdit, interveningEdit);
  const finalTitle = "Title saved after reloading the intervening WAL checkpoint";
  const finalEdit = await titleEdit(interveningEdit, finalTitle);
  const finalIdentity = await finalEdit.identify();
  await verifyPackageEdit(interveningEdit, finalEdit);
  const { trackId, clipId, noteId } = witness;
  const score = decode((await inspectPackage(finalEdit)).score.original);
  const note = score.tracks.find(track => track.id === trackId).clips.find(clip => clip.id === clipId)
    .notes.find(note => note.id === noteId);
  const velocityEdit = { operationId: "wal-save-velocity-after-retry-conflict",
    change: { noteId, before: note.velocity ?? null, after: note.velocity === 75 ? 76 : 75 } };
  const velocityBytes = await writeOstfpNoteVelocities(finalEdit.copyBytes(), finalIdentity, limits,
    { trackId, clipId }, [noteId], [velocityEdit.change], { candidate: true });
  const velocityIdentity = await velocityBytes.identify();
  await verifyPackageEdit(finalEdit, velocityBytes);
  const reopenedVelocityTitle = "Title edited after reopening the saved velocity";
  const reopenedVelocityOperation = "wal-save-title-after-velocity-reopen";
  const reopenedVelocityUndoOperation = "wal-save-undo-title-after-velocity-reopen";
  const reopenedVelocityRedoOperation = "wal-save-redo-title-after-velocity-reopen";
  const reopenedVelocityBytes = await titleEdit(velocityBytes, reopenedVelocityTitle);
  const reopenedVelocityIdentity = await reopenedVelocityBytes.identify();
  await verifyPackageEdit(velocityBytes, reopenedVelocityBytes);
  const nativeOperation = "edit-note-velocity";
  const nativeTarget = "note-selection";
  const nativeOffer = { revisions: [1],
    operations: [{ operation: nativeOperation, target: nativeTarget, requiredHostFeatures: [] }] };
  const nativeRequest = encodeDraftToolProposalRequest(nativeOffer, descriptor, nativeTarget, features, nativeOperation,
    encode([{ noteId, before: velocityEdit.change.after }]).copyBytes());
  const nativeRequestPath = join(workspace, "velocity-after-reopen-redo-request.json");
  await writeFile(nativeRequestPath, nativeRequest, { flag: "wx" });
  const nativeProposal = callTool(nativeRequestPath);
  const nativeChanges = parseDraftVelocityChanges(nativeProposal);
  assert.deepEqual(nativeChanges, [{ noteId, before: velocityEdit.change.after, after: 65 }]);
  const nativeBytes = await writeOstfpNoteVelocities(reopenedVelocityBytes.copyBytes(), reopenedVelocityIdentity, limits,
    { trackId, clipId }, [noteId], nativeChanges, { candidate: true });
  const nativeIdentity = await nativeBytes.identify();
  await verifyPackageEdit(reopenedVelocityBytes, nativeBytes);
  const nativeSaveId = "wal-save-native-velocity-after-reopen-redo";
  const intervening = { path: join(workspace, "wal-retry-intervening.ostfp"), operationId: "wal-save-between-retries",
    followup: { title: finalTitle, operationId: "wal-save-after-retry-conflict", expectedIdentity: finalIdentity,
      undoOperationId: "wal-save-undo-after-retry-conflict", redoOperationId: "wal-save-redo-after-retry-conflict",
      velocityEdit: { ...velocityEdit, expectedIdentity: velocityIdentity } } };
  await writeFile(intervening.path, interveningEdit.copyBytes(), { flag: "wx" });
  let earlierTrace;
  try {
    for (const { name, command, args } of runtimes) {
      const key = `${name}-wal-save`;
      const seeded = await storage.replace(key, undefined, baseline);
      assert.equal(seeded.state, "saved");
      const reader = new DatabaseSync(database, { readOnly: true });
      const fault = new DatabaseSync(database);
      try {
        assert.equal(reader.prepare("PRAGMA journal_mode").get().journal_mode, "wal");
        const checkpoint = reader.prepare("SELECT CAST(revision AS TEXT) AS revision, data FROM ostf_checkpoints WHERE namespace = ?");
        const receipt = reader.prepare("SELECT revision FROM ostf_checkpoint_receipts WHERE namespace = ? AND operation_id = ?");
        const assertSnapshot = (revision, bytes, receiptRevision, latestReceiptRevision) => {
          const snapshot = checkpoint.get(key);
          assert.equal(snapshot.revision, revision);
          assert.deepEqual(snapshot.data, bytes.copyBytes());
          assert.equal(receipt.get(key, operationId)?.revision, receiptRevision);
          assert.equal(receipt.get(key, latestOperationId)?.revision, latestReceiptRevision);
        };
        const assertFreshRead = async (revision, bytes, savedReceipt) => {
          const fresh = new SqliteEfficientCheckpointStorage(database, limit);
          try {
            const current = await fresh.read(key);
            assert.equal(current.revision, revision);
            assert.deepEqual(current.bytes.copyBytes(), bytes.copyBytes());
            assert.deepEqual(await fresh.readSaveReceipt(key, seeded.revision, proposedIdentity, operationId), savedReceipt);
          } finally {
            fresh.close();
          }
        };
        const save = (request = {}) => spawnSync(command, [...args, database, key], {
          encoding: "utf8", timeout: 20_000,
          input: JSON.stringify({ ...witness, mode: "save", storageRevision: seeded.revision, operationId,
            expectedPackageIdentity: proposedIdentity, ...request }),
        });

        fault.exec(`CREATE TRIGGER fail_wal_receipt AFTER INSERT ON ostf_checkpoint_receipts
          BEGIN SELECT RAISE(ABORT, 'injected WAL receipt failure'); END`);
        reader.exec("BEGIN");
        assertSnapshot(seeded.revision, baseline, undefined);
        const failed = save();
        if (failed.error) throw failed.error;
        assert.equal(failed.status, 1, failed.stderr);
        assert.equal(failed.stdout, "");
        assert.match(failed.stderr, /injected WAL receipt failure/u);
        assertSnapshot(seeded.revision, baseline, undefined);
        await assertFreshRead(seeded.revision, baseline, undefined);

        fault.exec("DROP TRIGGER fail_wal_receipt");
        const retried = save();
        if (retried.error) throw retried.error;
        assert.equal(retried.status, 0, retried.stderr);
        const report = JSON.parse(retried.stdout);
        const committedRevision = String(BigInt(seeded.revision) + 1n);
        assert.deepEqual(report.saved, { revision: committedRevision, packageIdentity: proposedIdentity });
        assertSnapshot(seeded.revision, baseline, undefined);

        await assertFreshRead(committedRevision, proposed, { state: "saved", revision: committedRevision });

        const second = save({ storageRevision: committedRevision, operationId: latestOperationId,
          expectedPackageIdentity: latestIdentity, titleAfterReopen: latestTitle });
        if (second.error) throw second.error;
        assert.equal(second.status, 0, second.stderr);
        const latestRevision = String(BigInt(committedRevision) + 1n);
        assert.deepEqual(JSON.parse(second.stdout).saved, { revision: latestRevision, packageIdentity: latestIdentity });
        assertSnapshot(seeded.revision, baseline, undefined);

        const fresh = new SqliteEfficientCheckpointStorage(database, limit);
        try {
          const current = await fresh.read(key);
          assert.equal(current.revision, latestRevision);
          assert.deepEqual(current.bytes.copyBytes(), latest.copyBytes());
          const earlierReceipt = await fresh.readSaveReceipt(key, seeded.revision, proposedIdentity, operationId);
          const latestReceipt = await fresh.readSaveReceipt(key, committedRevision, latestIdentity, latestOperationId);
          assert.deepEqual(earlierReceipt, { state: "saved", revision: committedRevision });
          assert.deepEqual(latestReceipt, { state: "saved", revision: current.revision });
          const identityConflict = error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT";
          await assert.rejects(fresh.readSaveReceipt(key, seeded.revision, current.bytes, operationId), identityConflict);
          await assert.rejects(fresh.readSaveReceipt(key, committedRevision, proposedIdentity, latestOperationId),
            identityConflict);
        } finally {
          fresh.close();
        }
        reader.exec("COMMIT");
        assertSnapshot(latestRevision, latest, committedRevision, latestRevision);
      } finally {
        reader.close();
        fault.close();
      }

      const undoKey = `${name}-wal-saved-undo`;
      const original = await storage.replace(undoKey, undefined, baseline);
      assert.equal(original.state, "saved");
      const first = await storage.replace(undoKey, original.revision, proposed, operationId);
      assert.equal(first.state, "saved");
      const undoReport = JSON.parse(execFileSync(command, [...args, database, undoKey], {
        encoding: "utf8", timeout: 20_000,
        input: JSON.stringify({ ...witness, mode: "save", storageRevision: first.revision,
          operationId: latestOperationId, expectedPackageIdentity: latestIdentity, titleAfterReopen: latestTitle,
          undoOperationId, redoOperationId, afterNarrow: { ...afterNarrow, expectedIdentity: narrowedIdentity },
          afterReplay: { ...afterReplay, expectedIdentity: freshIdentity } }),
      }));
      assert.equal(undoReport.walTrace.length, 7);
      const { revision, retiredNotice, value, followup } = undoReport.walNarrowed;
      const { notices, ...followupTrace } = followup;
      const recorded = { stages: undoReport.walTrace, narrowed: { revision, retiredNotice, value, followupTrace } };
      if (earlierTrace) assert.deepEqual(recorded, earlierTrace);
      earlierTrace = recorded;
      const walTrace = join(workspace, `wal-sync-${name}`);
      await mkdir(walTrace);
      assert.equal(followup.stages.length, 7);
      for (const stage of [...undoReport.walTrace, ...followup.stages]) {
        await writeFile(join(walTrace, stage.name + "-revision.txt"), String(stage.revision), { flag: "wx" });
        for (const [scope, { notice, value }] of Object.entries(stage.scopes)) {
          await writeFile(join(walTrace, `${stage.name}-${scope}-notice.txt`), String(notice), { flag: "wx" });
          await writeFile(join(walTrace, `${stage.name}-${scope}.json`), JSON.stringify(value), { flag: "wx" });
        }
      }
      await writeFile(join(walTrace, "narrowed-revision.txt"), String(revision), { flag: "wx" });
      await writeFile(join(walTrace, "narrowed-retired-notice.txt"), String(retiredNotice), { flag: "wx" });
      await writeFile(join(walTrace, "narrowed-pitch.json"), JSON.stringify(value), { flag: "wx" });
      const secondRevision = String(BigInt(first.revision) + 1n);
      const undoRevision = String(BigInt(secondRevision) + 1n);
      const redoRevision = String(BigInt(undoRevision) + 1n);
      const narrowedRevision = String(BigInt(redoRevision) + 1n);
      const freshRevision = String(BigInt(narrowedRevision) + 1n);
      assert.deepEqual(undoReport.saved, { revision: secondRevision, packageIdentity: latestIdentity });
      assert.deepEqual(undoReport.restored, { revision: undoRevision, packageIdentity: proposedIdentity });
      assert.deepEqual(undoReport.redone, { revision: redoRevision, packageIdentity: latestIdentity });
      assert.deepEqual(followup.saved, { revision: narrowedRevision, packageIdentity: narrowedIdentity });
      assert.deepEqual(followup.nextSaved, { revision: freshRevision, packageIdentity: freshIdentity });
      assert.deepEqual(await storage.readSaveReceipt(undoKey, original.revision, proposedIdentity, operationId), first);
      assert.deepEqual(await storage.readSaveReceipt(undoKey, first.revision, latestIdentity, latestOperationId),
        { state: "saved", revision: secondRevision });
      assert.deepEqual(await storage.readSaveReceipt(undoKey, secondRevision, proposedIdentity, undoOperationId),
        { state: "saved", revision: undoRevision });
      assert.deepEqual(await storage.readSaveReceipt(undoKey, undoRevision, latestIdentity, redoOperationId),
        { state: "saved", revision: redoRevision });
      assert.deepEqual(await storage.readSaveReceipt(undoKey, redoRevision, narrowedIdentity, afterNarrow.operationId),
        { state: "saved", revision: narrowedRevision });
      assert.deepEqual(await storage.readSaveReceipt(undoKey, narrowedRevision, freshIdentity, afterReplay.operationId),
        { state: "saved", revision: freshRevision });

      const staleOperationId = "stale-save-after-wal-redo";
      assert.deepEqual(await storage.replace(undoKey, secondRevision, proposed, staleOperationId), { state: "conflict" });
      assert.equal(await storage.readSaveReceipt(undoKey, secondRevision, proposedIdentity, staleOperationId), undefined);
      const freshCheckpoint = await storage.read(undoKey);
      assert.equal(freshCheckpoint.revision, freshRevision);
      assert.deepEqual(freshCheckpoint.bytes.copyBytes(), freshEdit.copyBytes());

      const readerRuntime = runtimes.find(runtime => runtime.name !== name) ?? runtimes[0];
      const reopened = JSON.parse(execFileSync(readerRuntime.command, [...readerRuntime.args, database, undoKey], {
        encoding: "utf8", timeout: 20_000,
        input: JSON.stringify({ ...witness, mode: "save", storageRevision: freshRevision, notices,
          testRetiredEdit: true, titleAfterReopen: reopenedTitle, operationId: reopenedOperationId,
          expectedPackageIdentity: reopenedIdentity, competingSave, afterReload,
          receiptQuery: { expectedRevision: redoRevision, packageIdentity: narrowedIdentity, operationId: afterNarrow.operationId },
          currentReceiptQuery: { expectedRevision: narrowedRevision, operationId: afterReplay.operationId } }),
      }));
      assert.equal(reopened.storageRevision, freshRevision);
      assert.deepEqual(reopened.packageIdentity, freshIdentity);
      assert.deepEqual(reopened.audioIdentity, undoReport.audioIdentity);
      assert.deepEqual(reopened.earlierSave, { state: "saved", revision: narrowedRevision });
      assert.deepEqual(reopened.currentSave, { state: "saved", revision: freshRevision });
      const reopenedRevision = String(BigInt(freshRevision) + 1n);
      assert.deepEqual(reopened.saved, { revision: reopenedRevision, packageIdentity: reopenedIdentity });
      assert.deepEqual(reopened.updated.title.value, { title: reopenedTitle });
      assert.deepEqual(reopened.updated["note-pitch"].value, value);
      assert.equal(reopened.walTrace.length, 10);
      for (const [scope, notice] of Object.entries(notices)) {
        const opened = reopened.subscriptions[scope];
        assert.equal(notice.projectRevision, 6);
        assert.equal(opened.revision, 1);
        assert.notEqual(opened.id, notice.subscriptionId);
        assert.deepEqual(opened.value, followup.stages.at(-1).scopes[scope].value);
        const prefix = join(walTrace, "reopened-" + scope);
        await writeFile(prefix + "-revision.txt", String(opened.revision), { flag: "wx" });
        await writeFile(prefix + "-retired-notice.txt", String(notice.projectRevision), { flag: "wx" });
        await writeFile(prefix + ".json", JSON.stringify(opened.value), { flag: "wx" });
      }
      for (const stage of reopened.walTrace.slice(1)) {
        const prefix = join(walTrace, "reopened-" + stage.name);
        await writeFile(prefix + "-revision.txt", String(stage.revision), { flag: "wx" });
        for (const [scope, { notice, value }] of Object.entries(stage.scopes)) {
          await writeFile(`${prefix}-${scope}-notice.txt`, String(notice), { flag: "wx" });
          await writeFile(`${prefix}-${scope}.json`, JSON.stringify(value), { flag: "wx" });
        }
      }
      const afterReopen = await storage.read(undoKey);
      const winningRevision = String(BigInt(reopenedRevision) + 1n);
      const resumedRevision = String(BigInt(winningRevision) + 1n);
      assert.deepEqual(reopened.conflictReload, { revision: winningRevision, packageIdentity: winningIdentity });
      assert.deepEqual(reopened.resumedSave, { revision: resumedRevision, packageIdentity: resumedIdentity });
      assert.equal(afterReopen.revision, resumedRevision);
      assert.deepEqual(afterReopen.bytes.copyBytes(), resumedEdit.copyBytes());
      assert.deepEqual(await storage.readSaveReceipt(undoKey, freshRevision, reopenedIdentity, reopenedOperationId),
        { state: "saved", revision: reopenedRevision });
      assert.deepEqual(await storage.readSaveReceipt(undoKey, reopenedRevision, winningIdentity, competingSave.winnerOperationId),
        { state: "saved", revision: winningRevision });
      assert.equal(await storage.readSaveReceipt(undoKey, reopenedRevision, localIdentity, competingSave.operationId), undefined);
      assert.deepEqual(await storage.readSaveReceipt(undoKey, winningRevision, resumedIdentity, afterReload.operationId),
        { state: "saved", revision: resumedRevision });
      execFileSync(resolve(probe), [resolve(fixture), walTrace, "--wal-sync"], { stdio: "inherit", timeout: 20_000 });

      const retryKey = `${name}-wal-retry-conflict`;
      const opening = await storage.replace(retryKey, undefined, freshEdit);
      assert.equal(opening.state, "saved");
      const retryReport = JSON.parse(execFileSync(readerRuntime.command, [...readerRuntime.args, database, retryKey], {
        encoding: "utf8", timeout: 20_000,
        input: JSON.stringify({ ...witness, mode: "save", storageRevision: opening.revision, notices,
          testRetiredEdit: true, titleAfterReopen: reopenedTitle, operationId: reopenedOperationId,
          expectedPackageIdentity: reopenedIdentity, competingSave, afterReload: { ...afterReload, intervening } }),
      }));
      assert.equal(retryReport.resumedSave, undefined);
      const retryBase = String(BigInt(opening.revision) + 2n);
      const interveningRevision = String(BigInt(retryBase) + 1n);
      const finalRevision = String(BigInt(interveningRevision) + 1n);
      const restoredRevision = String(BigInt(finalRevision) + 1n);
      const redoneRevision = String(BigInt(restoredRevision) + 1n);
      const velocityRevision = String(BigInt(redoneRevision) + 1n);
      assert.deepEqual(retryReport.resumedConflict, { revision: interveningRevision, packageIdentity: interveningIdentity });
      assert.deepEqual(retryReport.saveAfterRetryConflict, { revision: finalRevision, packageIdentity: finalIdentity });
      assert.deepEqual(retryReport.undoAfterRetryConflict,
        { revision: restoredRevision, packageIdentity: interveningIdentity });
      assert.deepEqual(retryReport.redoAfterRetryConflict, { revision: redoneRevision, packageIdentity: finalIdentity });
      const { pid: velocityWriter, notices: velocityNotices, noteView, ...savedVelocity } = retryReport.velocityAfterRetryConflict;
      assert.deepEqual(savedVelocity, { revision: velocityRevision, packageIdentity: velocityIdentity });
      assert.deepEqual(Object.keys(velocityNotices).sort(), ["note-pitch", "notes", "title"]);
      for (const notice of Object.values(velocityNotices)) assert.equal(notice.projectRevision, 10);
      const finalCheckpoint = await storage.read(retryKey);
      assert.equal(finalCheckpoint.revision, velocityRevision);
      assert.deepEqual(finalCheckpoint.bytes.copyBytes(), velocityBytes.copyBytes());
      assert.deepEqual(await storage.readSaveReceipt(retryKey, retryBase, interveningIdentity, intervening.operationId),
        { state: "saved", revision: interveningRevision });
      assert.equal(await storage.readSaveReceipt(retryKey, retryBase, resumedIdentity, afterReload.operationId), undefined);
      assert.deepEqual(await storage.readSaveReceipt(retryKey, interveningRevision, finalIdentity,
        intervening.followup.operationId), { state: "saved", revision: finalRevision });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, finalRevision, interveningIdentity,
        intervening.followup.undoOperationId), { state: "saved", revision: restoredRevision });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, restoredRevision, finalIdentity,
        intervening.followup.redoOperationId), { state: "saved", revision: redoneRevision });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, redoneRevision, velocityIdentity, velocityEdit.operationId),
        { state: "saved", revision: velocityRevision });
      const reopenedVelocity = JSON.parse(execFileSync(command, [...args, database, retryKey], {
        encoding: "utf8", timeout: 20_000,
        input: JSON.stringify({ ...witness, previousPid: velocityWriter, mode: "save",
          storageRevision: velocityRevision, notices: velocityNotices,
          titleAfterReopen: reopenedVelocityTitle, operationId: reopenedVelocityOperation,
          undoOperationId: reopenedVelocityUndoOperation,
          redoOperationId: reopenedVelocityRedoOperation,
          afterRedoVelocity: { operationId: nativeSaveId, proposal: nativeProposal.toString("utf8"), expectedIdentity: nativeIdentity },
          expectedPackageIdentity: reopenedVelocityIdentity,
          receiptQuery: { expectedRevision: restoredRevision, packageIdentity: finalIdentity,
            operationId: intervening.followup.redoOperationId },
          currentReceiptQuery: { expectedRevision: redoneRevision, operationId: velocityEdit.operationId } }),
      }));
      assert.deepEqual(reopenedVelocity.packageIdentity, velocityIdentity);
      assert.deepEqual(reopenedVelocity.audioIdentity, retryReport.audioIdentity);
      assert.deepEqual(reopenedVelocity.earlierSave, { state: "saved", revision: redoneRevision });
      assert.deepEqual(reopenedVelocity.currentSave, { state: "saved", revision: velocityRevision });
      const reopenedValues = Object.fromEntries(Object.entries(reopenedVelocity.subscriptions).map(([scope, subscription]) => {
        assert.equal(subscription.revision, 1);
        assert.notEqual(subscription.id, velocityNotices[scope].subscriptionId);
        return [scope, subscription.value];
      }));
      assert.deepEqual(reopenedValues, { title: { title: finalTitle }, "note-pitch": { pitch: note.pitch },
        notes: { notes: [{ ...note, velocity: velocityEdit.change.after }] } });
      assert.deepEqual(reopenedVelocity.updated, {
        title: { revision: 2, value: { title: reopenedVelocityTitle } },
        notes: { revision: 2, value: reopenedValues.notes },
        "note-pitch": { revision: 2, value: reopenedValues["note-pitch"] },
      });
      assert.deepEqual(noteView, reopenedValues.notes);
      assert.deepEqual(reopenedVelocity.walTrace.map(stage => stage.name),
        ["open", "edit", "edit-save", "undo", "undo-save", "redo", "redo-save",
          "native-velocity-denied", "native-velocity", "native-velocity-save"]);
      const stages = reopenedVelocity.walTrace.slice(3);
      const expectedStages = [[3, 3], [3, 0], [4, 4], [4, 0], [4, 0], [5, 5], [5, 0]];
      for (const [index, stage] of stages.entries()) {
        const [revision, notice] = expectedStages[index];
        assert.equal(stage.revision, revision);
        for (const [scope, value] of Object.entries(reopenedValues)) {
          let expected = revision === 3 ? value : reopenedVelocity.updated[scope].value;
          if (revision === 5 && scope === "notes") {
            expected = { notes: [{ ...value.notes[0], velocity: nativeChanges[0].after }] };
          }
          assert.deepEqual(stage.scopes[scope], { notice, value: expected });
        }
      }
      await writeFile(join(walTrace, "velocity-session-notes.json"), JSON.stringify(noteView), { flag: "wx" });
      for (const scope of ["notes", "note-pitch"]) {
        const prefix = join(walTrace, "velocity-reopen-" + scope);
        const subscription = reopenedVelocity.subscriptions[scope];
        await writeFile(prefix + "-revision.txt", String(subscription.revision), { flag: "wx" });
        await writeFile(prefix + "-retired-notice.txt", String(velocityNotices[scope].projectRevision), { flag: "wx" });
        await writeFile(prefix + ".json", JSON.stringify(subscription.value), { flag: "wx" });
        const updated = reopenedVelocity.updated[scope];
        await writeFile(prefix + "-edit-revision.txt", String(updated.revision), { flag: "wx" });
        await writeFile(prefix + "-edit.json", JSON.stringify(updated.value), { flag: "wx" });
        for (const stage of stages) {
          const view = stage.scopes[scope];
          await writeFile(prefix + "-" + stage.name + "-notice.txt", String(view.notice), { flag: "wx" });
          await writeFile(prefix + "-" + stage.name + ".json", JSON.stringify(view.value), { flag: "wx" });
        }
      }
      const nextCheckpoint = await storage.read(retryKey);
      const renamedRevision = String(BigInt(velocityRevision) + 1n);
      const reopenUndoRevision = String(BigInt(renamedRevision) + 1n);
      const reopenRedoRevision = String(BigInt(reopenUndoRevision) + 1n);
      assert.equal(nextCheckpoint.revision, String(BigInt(reopenRedoRevision) + 1n));
      assert.deepEqual(nextCheckpoint.bytes.copyBytes(), nativeBytes.copyBytes());
      assert.deepEqual(reopenedVelocity.saved, { revision: renamedRevision, packageIdentity: reopenedVelocityIdentity });
      assert.deepEqual(reopenedVelocity.restored, { revision: reopenUndoRevision, packageIdentity: velocityIdentity });
      assert.deepEqual(reopenedVelocity.redone, { revision: reopenRedoRevision, packageIdentity: reopenedVelocityIdentity });
      assert.deepEqual(reopenedVelocity.savedNativeVelocity, { revision: nextCheckpoint.revision, packageIdentity: nativeIdentity });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, velocityRevision, reopenedVelocityIdentity, reopenedVelocityOperation),
        { state: "saved", revision: renamedRevision });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, renamedRevision, velocityIdentity, reopenedVelocityUndoOperation),
        { state: "saved", revision: reopenUndoRevision });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, reopenUndoRevision, reopenedVelocityIdentity, reopenedVelocityRedoOperation),
        { state: "saved", revision: reopenRedoRevision });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, reopenRedoRevision, nativeIdentity, nativeSaveId),
        { state: "saved", revision: nextCheckpoint.revision });
      assert.deepEqual(await storage.readSaveReceipt(retryKey, redoneRevision, velocityIdentity, velocityEdit.operationId),
        { state: "saved", revision: velocityRevision });
      const staleRedoOperation = "stale-title-write-after-velocity-reopen-redo";
      assert.equal(await storage.readSaveReceipt(retryKey, renamedRevision, velocityIdentity, staleRedoOperation), undefined);
      const commonStageCount = reopened.walTrace.length - 1;
      assert.deepEqual(retryReport.walTrace.slice(0, commonStageCount), reopened.walTrace.slice(0, -1));
      const [rejected, ...recovery] = retryReport.walTrace.slice(commonStageCount);
      assert.deepEqual(rejected, { ...reopened.walTrace.at(-1), name: "conflict-resumed-retry-denied" });
      assert.equal(recovery.length, 10);
      for (const stage of [rejected, ...recovery]) {
        const prefix = join(walTrace, "reopened-" + stage.name);
        await writeFile(prefix + "-revision.txt", String(stage.revision), { flag: "wx" });
        for (const [scope, { notice, value }] of Object.entries(stage.scopes)) {
          await writeFile(`${prefix}-${scope}-notice.txt`, String(notice), { flag: "wx" });
          await writeFile(`${prefix}-${scope}.json`, JSON.stringify(value), { flag: "wx" });
        }
      }
      await writeFile(join(walTrace, "velocity-after-reopen-redo-request.json"), nativeRequest, { flag: "wx" });
      execFileSync(resolve(probe), [resolve(fixture), walTrace, "--wal-sync-retry-conflict"],
        { stdio: "inherit", timeout: 20_000 });
      assert.deepEqual(await readFile(join(walTrace, "velocity-after-reopen-redo-proposal.json")), nativeProposal);
    }
  } finally {
    storage.close();
  }
}

async function verifyConcurrentSaveReplay(database, storage, baseline, proposed, workspace) {
  const key = "concurrent-duplicate-save";
  const operationId = "same-title-save";
  const { state, revision } = await storage.replace(key, undefined, baseline);
  assert.equal(state, "saved");
  const proposedPath = join(workspace, "duplicate-save-proposed.ostfp");
  const changedPath = join(workspace, "duplicate-save-changed.ostfp");
  const changed = await titleEdit(baseline, "Different title under the same save ID");
  await writeFile(proposedPath, proposed.copyBytes(), { flag: "wx" });
  await writeFile(changedPath, changed.copyBytes(), { flag: "wx" });
  const nodeWriter = [process.execPath, fileURLToPath(new URL("./project-sync-writer.mjs", import.meta.url))];
  const pythonWriter = python
    ? [python, fileURLToPath(new URL("./project_sync_reload.py", import.meta.url)), "--write-checkpoint"]
    : nodeWriter;

  async function runWriters(target, requests, checkBeforeWrite) {
    const children = requests.map(([[command, ...args], source]) => {
      let child;
      const result = new Promise(resolveWriter => {
        child = execFile(command, [...args, database, target.key, target.revision, source, target.operationId],
          { encoding: "utf8", timeout: 20_000 }, (error, stdout) => resolveWriter({ error, stdout }));
      });
      child.stdin.on("error", () => { /* The process result carries the failure. */ });
      const output = createInterface({ input: child.stdout });
      return { child, output, result };
    });
    try {
      await Promise.all(children.map(({ output, result }) => Promise.race([
        once(output, "line").then(([line]) => assert.equal(line, "ready")),
        result.then(({ error }) => assert.fail(error ?? "Writer exited before the save gate")),
      ])));
      await checkBeforeWrite?.();
    } finally {
      for (const { child } of children) child.stdin.end();
      await Promise.all(children.map(({ result }) => result));
    }
    return Promise.all(children.map(async ({ result }) => {
      const { error, stdout } = await result;
      assert.ifError(error);
      const [ready, reply] = stdout.trim().split(/\r?\n/u);
      assert.equal(ready, "ready");
      return JSON.parse(reply);
    }));
  }

  const target = { key, revision, operationId };
  const fetchReceipt = () => storage.readSaveReceipt(key, revision, proposed, operationId);
  const identical = await runWriters(target, [[nodeWriter, proposedPath], [pythonWriter, proposedPath]], async () => {
    assert.equal((await storage.read(key)).revision, revision);
    assert.equal(await fetchReceipt(), undefined);
  });
  const saved = { state: "saved", revision: String(BigInt(revision) + 1n) };
  assert.deepEqual(identical, [saved, saved]);
  assert.deepEqual(await fetchReceipt(), saved);
  const conflicting = await runWriters(target, [[nodeWriter, changedPath], [pythonWriter, changedPath]]);
  const conflict = { code: "SDK.IDEMPOTENCY_CONFLICT" };
  assert.deepEqual(conflicting, [conflict, conflict]);
  const checkpoint = await storage.read(key);
  assert.equal(checkpoint.revision, saved.revision);
  assert.deepEqual(checkpoint.bytes.copyBytes(), proposed.copyBytes());
  assert.deepEqual(await fetchReceipt(), saved);

  const raceKey = "concurrent-different-save";
  const raceOperationId = "contended-title-save";
  const seeded = await storage.replace(raceKey, undefined, baseline);
  assert.equal(seeded.state, "saved");
  const raceTarget = { key: raceKey, revision: seeded.revision, operationId: raceOperationId };
  const candidates = [proposed, changed];
  const replies = await runWriters(raceTarget, [[nodeWriter, proposedPath], [pythonWriter, changedPath]], async () => {
    assert.equal(await storage.readSaveReceipt(raceKey, seeded.revision, proposed, raceOperationId), undefined);
  });
  const winner = replies.findIndex(reply => reply.state === "saved");
  assert.notEqual(winner, -1);
  const loser = 1 - winner;
  const winningReceipt = { state: "saved", revision: String(BigInt(seeded.revision) + 1n) };
  assert.deepEqual(replies[winner], winningReceipt);
  assert.deepEqual(replies[loser], conflict);
  assert.deepEqual(await storage.readSaveReceipt(raceKey, seeded.revision, candidates[winner], raceOperationId),
    winningReceipt);
  await assert.rejects(storage.readSaveReceipt(raceKey, seeded.revision, candidates[loser], raceOperationId),
    error => error instanceof SdkError && error.diagnostic.code === conflict.code);
  const winningCheckpoint = await storage.read(raceKey);
  assert.equal(winningCheckpoint.revision, winningReceipt.revision);
  assert.deepEqual(winningCheckpoint.bytes.copyBytes(), candidates[winner].copyBytes());
}

async function verifyReconnectedProposal(storage, artifact, descriptor, invokeProbe) {
  const storageKey = "native-proposal-after-reconnect";
  const stored = await storage.replace(storageKey, undefined, artifact);
  assert.equal(stored.state, "saved");
  let checkpoint = { revision: stored.revision, bytes: artifact };
  let omitSectionsFromProjection = false;
  const project = item => {
    const views = preparedViews.get(item);
    if (!omitSectionsFromProjection) return views;
    const incomplete = new Map(views);
    incomplete.delete("sections");
    return incomplete;
  };
  await prepare(artifact);
  const retired = new ExternalOstfSession("native-proposal-retired", artifact, project);
  const replacement = new ExternalOstfSession("native-proposal-replacement", artifact, project, async (before, after) => {
    assert.deepEqual(before.copyBytes(), checkpoint.bytes.copyBytes());
    const result = await storage.replace(storageKey, checkpoint.revision, after);
    if (result.state !== "saved") return false;
    checkpoint = { revision: result.revision, bytes: after };
    return true;
  });
  try {
    const oldGrant = retired.join("harmony", edits);
    const previewGrant = replacement.join("harmony");
    assert.equal(oldGrant.projectRevision, previewGrant.projectRevision);
    assert.notEqual(oldGrant.subscriptionId, previewGrant.subscriptionId);
    await Promise.all([
      writeFile(join(workspace, "reconnected-scale-request.json"), await scaleRequest(artifact, descriptor), { flag: "wx" }),
      writeFile(join(workspace, "reconnected-scale-harmony.json"), previewGrant.view.copyBytes(), { flag: "wx" }),
    ]);
    await invokeProbe();
    retired.leave(oldGrant.subscriptionId);
    const oldProposal = ByteSequence.capture(await readFile(join(workspace, "retired-scale-proposal.json")), limit);
    const previewProposal = ByteSequence.capture(await readFile(join(workspace, "preview-scale-proposal.json")), limit);
    const newProposal = ByteSequence.capture(await readFile(join(workspace, "replacement-scale-proposal.json")), limit);
    assert.deepEqual(oldProposal.copyBytes(), newProposal.copyBytes());
    assert.deepEqual(previewProposal.copyBytes(), newProposal.copyBytes());
    // The request context and proposal can be identical. The host keeps the grant from dispatch.
    await assert.rejects(replacement.apply(oldGrant.subscriptionId, oldGrant.projectRevision, "scale-after-reconnect", operation, oldProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    await assert.rejects(replacement.apply(previewGrant.subscriptionId, 1, "scale-after-reconnect", operation, previewProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), artifact.copyBytes());
    assert.equal(replacement.notice(previewGrant.subscriptionId, 1), undefined);
    assert.equal((await storage.read(storageKey)).revision, stored.revision);
    const newGrant = replacement.replaceSubscription(previewGrant.subscriptionId, "harmony", edits);
    assert.equal(newGrant.projectRevision, 1);
    assert.notEqual(newGrant.subscriptionId, previewGrant.subscriptionId);
    await assert.rejects(replacement.apply(previewGrant.subscriptionId, 1, "scale-after-reconnect", operation, previewProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    const title = replacement.join("title", new Map([["title", (item, payload) => titleEdit(item, decode(payload))]]));
    assert.equal(await replacement.apply(title.subscriptionId, 1, "host-title", "title", encode("Host title before approval")), 2);
    assert.equal(replacement.notice(newGrant.subscriptionId, 1).projectRevision, 2);
    assert.equal(await replacement.save(), 2);
    const hostSave = await storage.read(storageKey);
    const freshGrant = replacement.read(newGrant.subscriptionId, 2);
    assert.equal(freshGrant.subscriptionId, newGrant.subscriptionId);
    assert.deepEqual(freshGrant.view.copyBytes(), newGrant.view.copyBytes());
    await assert.rejects(replacement.apply(newGrant.subscriptionId, 1, "pending-before-title", operation, newProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), hostSave.bytes.copyBytes());
    assert.equal(replacement.notice(newGrant.subscriptionId, 2), undefined);
    assert.equal((await storage.read(storageKey)).revision, hostSave.revision);
    const freshRequest = join(workspace, "fresh-scale-request.json");
    await writeFile(freshRequest, await scaleRequest(hostSave.bytes, descriptor), { flag: "wx" });
    const freshProposal = ByteSequence.capture(callTool(freshRequest), limit);
    assert.deepEqual(freshProposal.copyBytes(), newProposal.copyBytes());
    assert.equal(await replacement.apply(freshGrant.subscriptionId, freshGrant.projectRevision, "scale-after-reconnect", operation, freshProposal), 3);
    assert.equal(replacement.notice(newGrant.subscriptionId, 2).projectRevision, 3);
    assert.equal(await replacement.save(), 3);
    const saved = await storage.read(storageKey);
    assert.notEqual(saved.revision, hostSave.revision);
    assert.deepEqual(saved.bytes.copyBytes(), replacement.exportSnapshot().artifact.copyBytes());
    const savedViews = await readViews(saved.bytes);
    assert.equal(decode(savedViews.get("title")).title, "Host title before approval");
    const oldScales = decode(newGrant.view).scales;
    assert.deepEqual(decode(savedViews.get("harmony")).scales, [...oldScales, {
      id: "profile.scale", start: startTick, duration: endTick - startTick, tonic: { step: "A", alter: 0 },
      intervals: [0, 2, 3, 5, 7, 8, 10],
    }]);
    await verifyPackageEdit(hostSave.bytes, saved.bytes);
    assert.deepEqual((await reopen()).bytes.copyBytes(), artifact.copyBytes());
    console.log("PASS: identical native proposals from retired and read-only grants were rejected; the edit grant saved the scale and retained the WAV");
    await assert.rejects(replacement.apply(newGrant.subscriptionId, 3, "scale-after-reconnect", operation, freshProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT");
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), saved.bytes.copyBytes());
    assert.equal(replacement.notice(newGrant.subscriptionId, 3), undefined);
    assert.equal((await storage.read(storageKey)).revision, saved.revision);

    assert.equal(replacement.undo(), 4);
    assert.equal(replacement.notice(newGrant.subscriptionId, 3).projectRevision, 4);
    assert.deepEqual(replacement.read(newGrant.subscriptionId, 4).view.copyBytes(), newGrant.view.copyBytes());
    assert.equal(replacement.savedRevision, 3);
    assert.equal(await replacement.save(), 4);
    assert.deepEqual((await storage.read(storageKey)).bytes.copyBytes(), hostSave.bytes.copyBytes());
    assert.equal(replacement.undo(), 5);
    assert.equal(await replacement.save(), 5);
    const restored = await storage.read(storageKey);
    assert.notEqual(restored.revision, saved.revision);
    assert.deepEqual(restored.bytes.copyBytes(), artifact.copyBytes());
    assert.equal(replacement.notice(newGrant.subscriptionId, 5), undefined);
    await assert.rejects(replacement.apply(newGrant.subscriptionId, 5, "scale-after-reconnect", operation, freshProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT");
    assert.equal(replacement.notice(newGrant.subscriptionId, 5), undefined);
    assert.equal((await storage.read(storageKey)).revision, restored.revision);
    await assert.rejects(replacement.apply(newGrant.subscriptionId, 1, "pending-before-title", operation, newProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.equal(replacement.notice(newGrant.subscriptionId, 5), undefined);
    assert.equal((await storage.read(storageKey)).revision, restored.revision);

    const verifyRedo = async (expectedRevision, expected) => {
      assert.equal(replacement.redo(), expectedRevision);
      assert.equal(replacement.notice(newGrant.subscriptionId, expectedRevision - 1).projectRevision, expectedRevision);
      const expectedViews = await readViews(expected.bytes);
      for (const [grant, scope] of [[title, "title"], [newGrant, "harmony"]]) {
        assert.deepEqual(replacement.read(grant.subscriptionId, expectedRevision).view.copyBytes(),
          expectedViews.get(scope).copyBytes());
      }
      assert.equal(await replacement.save(), expectedRevision);
      assert.deepEqual((await storage.read(storageKey)).bytes.copyBytes(), expected.bytes.copyBytes());
      assert.equal(replacement.notice(newGrant.subscriptionId, expectedRevision), undefined);
    };
    await verifyRedo(6, hostSave);
    await verifyRedo(7, saved);

    assert.equal(replacement.undo(), 8);
    assert.equal(await replacement.save(), 8);
    const scopes = [title, newGrant];
    const nativeTrace = join(workspace, "redo-sync-js");
    await mkdir(nativeTrace);
    const captureStage = async (name, previousRevision, advances) => {
      const revision = replacement.revision;
      const notices = scopes.map(grant => replacement.notice(grant.subscriptionId, previousRevision));
      for (const [index, notice] of notices.entries()) {
        assert.deepEqual(notice, advances ? { subscriptionId: scopes[index].subscriptionId, projectRevision: revision } : undefined);
      }
      const [titleView, harmonyView] = scopes.map(grant => replacement.read(grant.subscriptionId, revision));
      await Promise.all([
        writeFile(join(nativeTrace, name + "-revision.txt"), String(revision), { flag: "wx" }),
        writeFile(join(nativeTrace, name + "-notice.txt"), String(notices[0]?.projectRevision ?? 0), { flag: "wx" }),
        writeFile(join(nativeTrace, name + "-title.json"), titleView.view.copyBytes(), { flag: "wx" }),
        writeFile(join(nativeTrace, name + "-harmony.json"), harmonyView.view.copyBytes(), { flag: "wx" }),
      ]);
    };
    await captureStage("initial", 8, false);
    assert.equal(replacement.redo(), 9);
    await captureStage("redo", 8, true);
    const pending = scopes.map(grant => replacement.read(grant.subscriptionId, 9));
    for (const grant of scopes) assert.equal(replacement.notice(grant.subscriptionId, 8).projectRevision, 9);
    const external = await titleEdit(hostSave.bytes, "External title after Redo");
    const externalPath = join(workspace, "redo-external.ostfp");
    await writeFile(externalPath, external.copyBytes(), { flag: "wx" });
    const writer = fileURLToPath(new URL("./project-sync-writer.mjs", import.meta.url));
    const externalRevision = execFileSync(process.execPath, [writer, database, storageKey, checkpoint.revision, externalPath],
      { encoding: "utf8", timeout: 20_000 });
    for (let attempt = 0; attempt < 2; attempt++) {
      await assert.rejects(replacement.save(), error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
      assert.equal(replacement.savedRevision, 8);
      assert.equal(replacement.revision, 9);
      assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), saved.bytes.copyBytes());
      for (const [index, grant] of scopes.entries()) {
        assert.equal(replacement.notice(grant.subscriptionId, 9), undefined);
        assert.deepEqual(replacement.read(grant.subscriptionId, 9).view.copyBytes(), pending[index].view.copyBytes());
      }
      const winner = await storage.read(storageKey);
      assert.equal(winner.revision, externalRevision);
      assert.deepEqual(winner.bytes.copyBytes(), external.copyBytes());
      await captureStage(attempt === 0 ? "conflict" : "retry", 9, false);
    }
    await verifyPackageEdit(hostSave.bytes, external);
    const winner = await storage.read(storageKey);
    assert.throws(() => replacement.reloadSaved(9, winner.bytes),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.throws(() => replacement.discardAndReloadSaved(8, winner.bytes),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.equal(replacement.revision, 9);
    assert.equal(replacement.savedRevision, 8);
    await captureStage("rejected-reload", 9, false);
    await prepare(winner.bytes);
    assert.equal(replacement.discardAndReloadSaved(9, winner.bytes), 10);
    checkpoint = winner;
    assert.equal(replacement.savedRevision, 10);
    await captureStage("reload", 9, true);
    assert.throws(() => replacement.undo(), /No edit to undo/);
    assert.throws(() => replacement.redo(), /No edit to redo/);
    const reloadedViews = await readViews(winner.bytes);
    for (const [grant, scope] of [[title, "title"], [newGrant, "harmony"]]) {
      assert.equal(replacement.notice(grant.subscriptionId, 9).projectRevision, 10);
      assert.deepEqual(replacement.read(grant.subscriptionId, 10).view.copyBytes(), reloadedViews.get(scope).copyBytes());
    }
    const reloadedGrant = replacement.read(newGrant.subscriptionId, 10);
    await assert.rejects(replacement.apply(newGrant.subscriptionId, 10, "scale-after-reconnect", operation, freshProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT");
    assert.equal(replacement.notice(newGrant.subscriptionId, 10), undefined);
    const recoveryRequest = join(workspace, "redo-recovery-request.json");
    await writeFile(recoveryRequest, await scaleRequest(winner.bytes, descriptor), { flag: "wx" });
    let trackedEditCalls = 0;
    let inspectPendingEdit;
    const trackedEdits = new Map([[operation, async (item, payload) => {
      trackedEditCalls++;
      const candidate = await edits.get(operation)(item, payload);
      await inspectPendingEdit?.(candidate);
      return candidate;
    }]]);
    const editable = replacement.join("harmony", trackedEdits);
    const pendingProposal = ByteSequence.capture(callTool(recoveryRequest), limit);
    const sectionsOnly = replacement.replaceSubscription(editable.subscriptionId, "sections");
    assert.equal(sectionsOnly.projectRevision, editable.projectRevision);
    assert.notEqual(sectionsOnly.subscriptionId, editable.subscriptionId);
    for (const [grant, code] of [[editable, "SDK.STALE_ARTIFACT"], [sectionsOnly, "SDK.INVALID_ARGUMENT"]]) {
      await assert.rejects(replacement.apply(grant.subscriptionId, grant.projectRevision, "pending-after-reload", operation, pendingProposal),
        error => error instanceof SdkError && error.diagnostic.code === code);
      assert.equal(trackedEditCalls, 0);
      assert.equal(replacement.revision, 10);
      assert.equal(replacement.savedRevision, 10);
      assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), winner.bytes.copyBytes());
      assert.equal(replacement.notice(sectionsOnly.subscriptionId, 10), undefined);
      const storedWinner = await storage.read(storageKey);
      assert.equal(storedWinner.revision, winner.revision);
      assert.deepEqual(storedWinner.bytes.copyBytes(), winner.bytes.copyBytes());
    }
    replacement.leave(sectionsOnly.subscriptionId);
    const recoveryProposal = ByteSequence.capture(callTool(recoveryRequest), limit);
    assert.deepEqual(recoveryProposal.copyBytes(), pendingProposal.copyBytes());
    const delayedGrant = replacement.join("harmony");
    const delayedClient = new ProjectSyncClient(delayedGrant);
    assert.equal(await replacement.apply(reloadedGrant.subscriptionId, reloadedGrant.projectRevision,
      "scale-after-conflict-reload", operation, recoveryProposal), 11);
    await captureStage("edit", 10, true);
    const retiredNotice = replacement.notice(delayedGrant.subscriptionId, 10);
    assert.equal(delayedClient.notify(retiredNotice), true);
    const retiredReply = replacement.read(delayedGrant.subscriptionId, 11);
    const sections = replacement.replaceSubscription(delayedGrant.subscriptionId, "sections");
    assert.equal(sections.projectRevision, retiredReply.projectRevision);
    assert.notEqual(sections.subscriptionId, delayedGrant.subscriptionId);
    for (const action of [() => replacement.read(delayedGrant.subscriptionId, 11),
      () => replacement.notice(delayedGrant.subscriptionId, 10)]) {
      assert.throws(action, error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    }
    delayedClient.disconnect();
    assert.equal(delayedClient.accept(retiredReply), false);
    const sectionClient = new ProjectSyncClient(sections);
    assert.equal(sectionClient.notify(retiredNotice), false);
    assert.equal(sectionClient.accept(retiredReply), false);
    await writeFile(join(nativeTrace, "rebound-edit-sections.json"), sections.view.copyBytes(), { flag: "wx" });
    assert.equal(await replacement.save(), 11);
    await captureStage("save", 11, false);
    const recovered = await storage.read(storageKey);
    assert.notEqual(recovered.revision, externalRevision);
    const recoveredViews = await readViews(recovered.bytes);
    assert.equal(decode(recoveredViews.get("title")).title, "External title after Redo");
    assert.deepEqual(recoveredViews.get("harmony").copyBytes(), pending[1].view.copyBytes());
    assert.equal(replacement.notice(newGrant.subscriptionId, 11), undefined);
    await verifyPackageEdit(winner.bytes, recovered.bytes);
    assert.equal(replacement.undo(), 12);
    await captureStage("undo", 11, true);
    const sectionNotice = replacement.notice(sections.subscriptionId, 11);
    assert.equal(sectionClient.notify(sectionNotice), true);
    const sectionRead = sectionClient.readRequest();
    assert.deepEqual(sectionRead, { subscriptionId: sections.subscriptionId, projectRevision: 12 });
    const sectionReply = replacement.read(sectionRead.subscriptionId, sectionRead.projectRevision);
    assert.equal(sectionClient.accept(sectionReply), true);
    assert.equal(sectionClient.notify(retiredNotice), false);
    await writeFile(join(nativeTrace, "rebound-undo-sections.json"), sectionReply.view.copyBytes(), { flag: "wx" });
    assert.equal(await replacement.save(), 12);
    await captureStage("undo-save", 12, false);
    assert.deepEqual((await storage.read(storageKey)).bytes.copyBytes(), winner.bytes.copyBytes());
    const restoredAfterRecovery = await storage.read(storageKey);
    const captureAfterSwitch = async (name, previousRevision, advances) => {
      await captureStage(name, previousRevision, advances);
      const revision = replacement.revision;
      assert.deepEqual(replacement.notice(sections.subscriptionId, previousRevision),
        advances ? { subscriptionId: sections.subscriptionId, projectRevision: revision } : undefined);
      const view = replacement.read(sections.subscriptionId, revision);
      await writeFile(join(nativeTrace, name + "-sections.json"), view.view.copyBytes(), { flag: "wx" });
    };
    const retained = replacement.join("harmony", trackedEdits);
    const retainedProposal = ByteSequence.capture(callTool(recoveryRequest), limit);
    const preUndoProposal = ByteSequence.capture(callTool(recoveryRequest), limit);
    assert.throws(() => replacement.replaceSubscription(retained.subscriptionId, "unknown-scope"),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    assert.deepEqual(replacement.read(retained.subscriptionId, 12), retained);
    assert.equal(replacement.notice(retained.subscriptionId, 12), undefined);
    assert.equal(replacement.savedRevision, 12);
    assert.equal((await storage.read(storageKey)).revision, restoredAfterRecovery.revision);
    await captureAfterSwitch("rejected-switch", 12, false);
    const clientsAfterSwitch = [title, retained, sections].map(grant => {
      const initial = replacement.read(grant.subscriptionId, 12);
      return { initial, client: new ProjectSyncClient(initial) };
    });
    const applyRetained = revision => replacement.apply(
      retained.subscriptionId, revision, "proposal-after-failed-switch", operation, retainedProposal);
    assert.equal(await applyRetained(retained.projectRevision), 13);
    assert.equal(trackedEditCalls, 1);
    await captureAfterSwitch("retained-edit", 12, true);
    const outstanding = clientsAfterSwitch.map(({ initial, client }) => {
      const { subscriptionId } = initial;
      const notice = replacement.notice(subscriptionId, 12);
      assert.equal(client.notify(notice), true);
      assert.deepEqual(client.readRequest(), { subscriptionId, projectRevision: 13 });
      return { notice, reply: replacement.read(subscriptionId, 13) };
    });
    assert.equal(await replacement.save(), 13);
    const retainedSave = await storage.read(storageKey);
    assert.notEqual(retainedSave.revision, restoredAfterRecovery.revision);
    assert.deepEqual(retainedSave.bytes.copyBytes(), recovered.bytes.copyBytes());
    await assert.rejects(applyRetained(13),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT");
    assert.equal(trackedEditCalls, 1);
    assert.equal(replacement.notice(retained.subscriptionId, 13), undefined);
    await captureAfterSwitch("retained-save", 13, false);
    assert.equal(replacement.undo(), 14);
    await captureAfterSwitch("retained-undo", 13, true);
    assert.notDeepEqual(outstanding[1].reply.view.copyBytes(), clientsAfterSwitch[1].initial.view.copyBytes());
    for (const [index, { initial, client }] of clientsAfterSwitch.entries()) {
      const { subscriptionId } = initial;
      assert.equal(client.notify(replacement.notice(subscriptionId, 13)), true);
      const request = { subscriptionId, projectRevision: 14 };
      const restoredReply = replacement.read(subscriptionId, 14);
      assert.deepEqual(restoredReply.view.copyBytes(), initial.view.copyBytes());
      const otherGrant = clientsAfterSwitch[(index + 1) % clientsAfterSwitch.length].initial;
      for (const reply of [
        outstanding[index].reply,
        { ...restoredReply, projectRevision: 13 },
        replacement.read(otherGrant.subscriptionId, 14),
      ]) {
        assert.equal(client.accept(reply), false);
        assert.equal(client.snapshot, undefined);
        assert.deepEqual(client.readRequest(), request);
      }
      assert.equal(client.notify(outstanding[index].notice), false);
      assert.equal(client.accept(restoredReply), true);
      assert.equal(client.snapshot.projectRevision, 14);
      assert.deepEqual(client.snapshot.view.copyBytes(), initial.view.copyBytes());
      assert.equal(client.readRequest(), undefined);
    }
    assert.equal(await replacement.save(), 14);
    await captureAfterSwitch("retained-undo-save", 14, false);
    const afterUndo = await storage.read(storageKey);
    assert.deepEqual(afterUndo.bytes.copyBytes(), restoredAfterRecovery.bytes.copyBytes());
    await assert.rejects(replacement.apply(retained.subscriptionId, retained.projectRevision, "held-across-undo", operation, preUndoProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.equal(trackedEditCalls, 1);
    assert.equal(replacement.savedRevision, 14);
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), afterUndo.bytes.copyBytes());
    assert.equal((await storage.read(storageKey)).revision, afterUndo.revision);
    assert.equal(replacement.notice(retained.subscriptionId, 14), undefined);
    const currentGrant = replacement.read(retained.subscriptionId, 14);
    assert.equal(currentGrant.subscriptionId, retained.subscriptionId);
    const postUndoRequest = join(workspace, "redo-after-undo-request.json");
    await writeFile(postUndoRequest, await scaleRequest(afterUndo.bytes, descriptor), { flag: "wx" });
    const postUndoProposal = ByteSequence.capture(callTool(postUndoRequest), limit);
    assert.deepEqual(postUndoProposal.copyBytes(), preUndoProposal.copyBytes());
    const applyPostUndo = () => replacement.apply(currentGrant.subscriptionId, currentGrant.projectRevision,
      "requested-after-undo", operation, postUndoProposal);
    omitSectionsFromProjection = true;
    try {
      await assert.rejects(applyPostUndo(),
        error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    } finally {
      omitSectionsFromProjection = false;
    }
    assert.equal(trackedEditCalls, 2);
    assert.equal(replacement.revision, 14);
    assert.equal(replacement.savedRevision, 14);
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), afterUndo.bytes.copyBytes());
    const afterFailedProjection = await storage.read(storageKey);
    assert.equal(afterFailedProjection.revision, afterUndo.revision);
    assert.deepEqual(afterFailedProjection.bytes.copyBytes(), afterUndo.bytes.copyBytes());
    for (const { client } of clientsAfterSwitch) {
      const snapshot = client.snapshot;
      assert.equal(replacement.notice(snapshot.subscriptionId, 14), undefined);
      assert.deepEqual(replacement.read(snapshot.subscriptionId, 14).view.copyBytes(), snapshot.view.copyBytes());
    }
    await captureAfterSwitch("incomplete-projection", 14, false);
    let inspectedPending = false;
    inspectPendingEdit = async candidate => {
      inspectedPending = true;
      assert.deepEqual(candidate.copyBytes(), retainedSave.bytes.copyBytes());
      assert.notDeepEqual(candidate.copyBytes(), afterUndo.bytes.copyBytes());
      const stale = error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT";
      await assert.rejects(replacement.apply(currentGrant.subscriptionId, currentGrant.projectRevision,
        "concurrent-post-undo", operation, postUndoProposal), stale);
      await assert.rejects(replacement.save(), stale);
      assert.throws(() => replacement.replaceSubscription(retained.subscriptionId, "sections"), stale);
      assert.throws(() => replacement.undo(), stale);
      assert.equal(replacement.revision, 14);
      assert.equal(replacement.savedRevision, 14);
      const storedWhilePending = await storage.read(storageKey);
      assert.equal(storedWhilePending.revision, afterUndo.revision);
      assert.deepEqual(storedWhilePending.bytes.copyBytes(), afterUndo.bytes.copyBytes());
      for (const { client } of clientsAfterSwitch) {
        const snapshot = client.snapshot;
        assert.equal(replacement.notice(snapshot.subscriptionId, 14), undefined);
        assert.deepEqual(replacement.read(snapshot.subscriptionId, 14).view.copyBytes(), snapshot.view.copyBytes());
      }
    };
    try {
      assert.equal(await applyPostUndo(), 15);
    } finally {
      inspectPendingEdit = undefined;
    }
    assert.equal(inspectedPending, true);
    assert.equal(trackedEditCalls, 3);
    await captureAfterSwitch("projection-retry", 14, true);
    for (const { client } of clientsAfterSwitch) {
      const { subscriptionId } = client.snapshot;
      assert.equal(client.notify(replacement.notice(subscriptionId, 14)), true);
      assert.equal(client.accept(replacement.read(subscriptionId, 15)), true);
      assert.equal(client.snapshot.projectRevision, 15);
    }
    assert.equal(await replacement.save(), 15);
    const postUndoSave = await storage.read(storageKey);
    assert.notEqual(postUndoSave.revision, afterUndo.revision);
    assert.deepEqual(postUndoSave.bytes.copyBytes(), retainedSave.bytes.copyBytes());
    await assert.rejects(replacement.apply(currentGrant.subscriptionId, 15, "requested-after-undo", operation, postUndoProposal),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.IDEMPOTENCY_CONFLICT");
    assert.equal(trackedEditCalls, 3);
    assert.equal(replacement.notice(currentGrant.subscriptionId, 15), undefined);
    await captureAfterSwitch("projection-save", 15, false);
    const restoreWithProjectionRetry = async (restore, revision, failedStage) => {
      const snapshot = replacement.exportSnapshot();
      const storedBefore = await storage.read(storageKey);
      const scopes = [title, retained, sections];
      const before = scopes.map(grant => replacement.read(grant.subscriptionId, revision));
      omitSectionsFromProjection = true;
      try {
        assert.throws(restore,
          error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
      } finally {
        omitSectionsFromProjection = false;
      }
      assert.equal(replacement.revision, revision);
      assert.equal(replacement.savedRevision, revision);
      assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), snapshot.artifact.copyBytes());
      const storedAfter = await storage.read(storageKey);
      assert.equal(storedAfter.revision, storedBefore.revision);
      assert.deepEqual(storedAfter.bytes.copyBytes(), storedBefore.bytes.copyBytes());
      for (const [index, grant] of scopes.entries()) {
        assert.equal(replacement.notice(grant.subscriptionId, revision), undefined);
        assert.deepEqual(replacement.read(grant.subscriptionId, revision).view.copyBytes(), before[index].view.copyBytes());
      }
      await captureAfterSwitch(failedStage, revision, false);
      assert.equal(restore(), revision + 1);
      for (const grant of scopes) {
        assert.equal(replacement.notice(grant.subscriptionId, revision).projectRevision, revision + 1);
      }
    };
    await restoreWithProjectionRetry(() => replacement.undo(), 15, "undo-projection-failed");
    await captureAfterSwitch("projection-undo", 15, true);
    assert.equal(await replacement.save(), 16);
    await captureAfterSwitch("projection-undo-save", 16, false);
    assert.deepEqual((await storage.read(storageKey)).bytes.copyBytes(), afterUndo.bytes.copyBytes());
    await restoreWithProjectionRetry(() => replacement.redo(), 16, "redo-projection-failed");
    await captureAfterSwitch("projection-redo", 16, true);
    assert.equal(await replacement.save(), 17);
    await captureAfterSwitch("projection-redo-save", 17, false);
    assert.deepEqual((await storage.read(storageKey)).bytes.copyBytes(), postUndoSave.bytes.copyBytes());
    assert.equal(replacement.undo(), 18);
    await captureAfterSwitch("restoration-undo", 17, true);
    assert.equal(await replacement.save(), 18);
    await captureAfterSwitch("restoration-undo-save", 18, false);
    const branchPoint = await storage.read(storageKey);
    assert.deepEqual(branchPoint.bytes.copyBytes(), afterUndo.bytes.copyBytes());
    const velocityOperation = "edit-note-velocity";
    const velocityTarget = "note-selection";
    const notesOffer = { revisions: [1], operations: [{ operation: velocityOperation, target: velocityTarget, requiredHostFeatures: [] }] };
    const score = decode(await scoreOf(branchPoint.bytes));
    const track = score.tracks[0];
    const clip = track.clips[1];
    const noteIds = clip.notes.slice(0, 2).map(note => note.id);
    const velocitySelection = clip.notes.slice(0, 2).map(note => ({ noteId: note.id, before: note.velocity ?? null }));
    const velocityRequest = join(workspace, "branch-velocity-request.json");
    await writeFile(velocityRequest, encodeDraftToolProposalRequest(notesOffer, descriptor, velocityTarget, features,
      velocityOperation, encode(velocitySelection).copyBytes()), { flag: "wx" });
    const notesGrant = replacement.join("notes", new Map([[velocityOperation, async (item, payload) => {
      const changes = parseDraftVelocityChanges(payload.copyBytes());
      const candidate = await writeOstfpNoteVelocities(item.copyBytes(), await item.identify(), limits,
        { trackId: track.id, clipId: clip.id }, noteIds, changes, { candidate: true });
      return prepare(candidate);
    }]]));
    const captureBranch = async (name, previousRevision, advances) => {
      await captureStage(name, previousRevision, advances);
      const revision = replacement.revision;
      assert.deepEqual(replacement.notice(notesGrant.subscriptionId, previousRevision),
        advances ? { subscriptionId: notesGrant.subscriptionId, projectRevision: revision } : undefined);
      const view = replacement.read(notesGrant.subscriptionId, revision);
      await writeFile(join(nativeTrace, name + "-notes.json"), view.view.copyBytes(), { flag: "wx" });
    };
    await captureBranch("branch-initial", 18, false);
    const failedBranch = ByteSequence.capture(callTool(velocityRequest), limit);
    omitSectionsFromProjection = true;
    try {
      await assert.rejects(replacement.apply(notesGrant.subscriptionId, 18, "failed-velocity-branch", velocityOperation, failedBranch),
        error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    } finally {
      omitSectionsFromProjection = false;
    }
    assert.equal(replacement.notice(notesGrant.subscriptionId, 18), undefined);
    assert.equal(replacement.revision, 18);
    assert.equal((await storage.read(storageKey)).revision, branchPoint.revision);
    await captureBranch("branch-edit-failed", 18, false);
    assert.equal(replacement.redo(), 19);
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), postUndoSave.bytes.copyBytes());
    await captureBranch("branch-scale-redo", 18, true);
    assert.equal(replacement.undo(), 20);
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), branchPoint.bytes.copyBytes());
    await captureBranch("branch-scale-undo", 19, true);
    const newBranch = ByteSequence.capture(callTool(velocityRequest), limit);
    assert.deepEqual(newBranch.copyBytes(), failedBranch.copyBytes());
    assert.equal(await replacement.apply(notesGrant.subscriptionId, 20, "committed-velocity-branch", velocityOperation, newBranch), 21);
    await captureBranch("branch-velocity-edit", 20, true);
    assert.throws(() => replacement.redo(),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT");
    assert.equal(replacement.notice(notesGrant.subscriptionId, 21), undefined);
    await captureBranch("branch-redo-rejected", 21, false);
    assert.equal(await replacement.save(), 21);
    await captureBranch("branch-velocity-save", 21, false);
    const branchSaved = await storage.read(storageKey);
    const branchScore = decode(await scoreOf(branchSaved.bytes));
    assert.equal(branchScore.tracks[0].clips[1].notes[0].velocity, 90);
    assert.deepEqual(branchScore.harmony.scales, score.harmony.scales);
    await verifyPackageEdit(branchPoint.bytes, branchSaved.bytes);
    const branchAudio = (await inspectPackage(branchSaved.bytes)).resolveResource("production.json", "productionAsset", "source-audio");
    const branchWitness = {
      previousPid: process.pid, storageRevision: branchSaved.revision,
      trackId: track.id, clipId: clip.id, noteId: noteIds[0],
      titleAfterReopen: "Title edited in the reopened host",
      notices: { title: replacement.notice(title.subscriptionId, 20), notes: replacement.notice(notesGrant.subscriptionId, 20) },
    };
    const reopener = fileURLToPath(new URL("./project-sync-reopen.mjs", import.meta.url));
    const readBranch = (command, args, witness = branchWitness) => JSON.parse(execFileSync(command, [...args, database, storageKey], {
      input: JSON.stringify(witness), encoding: "utf8", timeout: 20_000,
    }));
    const pythonReader = fileURLToPath(new URL("./project_sync_reload.py", import.meta.url));
    const branchReports = [readBranch(process.execPath, [reopener])];
    if (python) {
      branchReports.push(readBranch(python, [pythonReader, "--reopen-velocity"]));
    }
    const [branchIdentity, branchAudioIdentity] = await Promise.all([branchSaved.bytes.identify(), branchAudio.identify()]);
    for (const report of branchReports) {
      assert.equal(report.storageRevision, branchSaved.revision);
      assert.deepEqual(report.packageIdentity, branchIdentity);
      assert.deepEqual(report.audioIdentity, branchAudioIdentity);
      for (const [scope, notice] of Object.entries(branchWitness.notices)) {
        assert.notEqual(report.subscriptions[scope].id, notice.subscriptionId);
        assert.equal(report.subscriptions[scope].revision, 1);
        assert.deepEqual(report.subscriptions[scope].value, decode(replacement.read(notice.subscriptionId, 21).view));
        assert.equal(report.updated[scope].revision, 2);
        const editedView = scope === "title" ? { title: branchWitness.titleAfterReopen } : report.subscriptions[scope].value;
        assert.deepEqual(report.updated[scope].value, editedView);
      }
    }
    const reopenedBranch = branchReports.at(-1);
    for (const [scope, formerNotice] of Object.entries(branchWitness.notices)) {
      const subscription = reopenedBranch.subscriptions[scope];
      await Promise.all([
        writeFile(join(nativeTrace, `branch-reopen-${scope}.json`), JSON.stringify(subscription.value), { flag: "wx" }),
        writeFile(join(nativeTrace, `branch-reopen-${scope}-revision.txt`), String(subscription.revision), { flag: "wx" }),
        writeFile(join(nativeTrace, `branch-reopen-${scope}-old-notice.txt`), String(formerNotice.projectRevision), { flag: "wx" }),
        writeFile(join(nativeTrace, `branch-reopen-${scope}-updated.json`), JSON.stringify(reopenedBranch.updated[scope].value), { flag: "wx" }),
        writeFile(join(nativeTrace, `branch-reopen-${scope}-updated-revision.txt`), String(reopenedBranch.updated[scope].revision), { flag: "wx" }),
      ]);
    }
    assert.equal((await storage.read(storageKey)).revision, branchSaved.revision);
    assert.equal(replacement.undo(), 22);
    await captureBranch("branch-velocity-undo", 21, true);
    assert.equal(await replacement.save(), 22);
    await captureBranch("branch-undo-save", 22, false);
    assert.deepEqual((await storage.read(storageKey)).bytes.copyBytes(), branchPoint.bytes.copyBytes());
    assert.equal(replacement.redo(), 23);
    await captureBranch("handoff-redo", 22, true);
    assert.equal(await replacement.save(), 23);
    await captureBranch("handoff-redo-save", 23, false);
    const reopenBaseline = await storage.read(storageKey);
    assert.deepEqual(reopenBaseline.bytes.copyBytes(), branchSaved.bytes.copyBytes());
    const saveWitness = {
      ...branchWitness, mode: "save", storageRevision: reopenBaseline.revision, operationId: "reopened-title-save",
      notices: { title: replacement.notice(title.subscriptionId, 22), notes: replacement.notice(notesGrant.subscriptionId, 22) },
    };
    const writerCommand = python ?? process.execPath;
    const writerArgs = python ? [pythonReader, "--reopen-velocity"] : [reopener];
    const { proposedIdentity } = readBranch(writerCommand, writerArgs, { ...saveWitness, mode: "prepare" });
    const interruptBranchSave = (interruptSave, key = storageKey, request = saveWitness) => {
      const result = spawnSync(writerCommand, [...writerArgs, database, key], {
        input: JSON.stringify({ ...request, expectedPackageIdentity: proposedIdentity, interruptSave }),
        encoding: "utf8", timeout: 20_000,
      });
      if (result.error) throw result.error;
      assert.equal(result.status, 73, result.stderr);
      assert.equal(result.stdout, "");
    };
    const lookupHandoff = () => storage.readSaveReceipt(storageKey, reopenBaseline.revision,
      proposedIdentity, saveWitness.operationId);
    interruptBranchSave("before-write");
    assert.equal(await lookupHandoff(), undefined);
    const unconfirmed = await storage.read(storageKey);
    assert.equal(unconfirmed.revision, reopenBaseline.revision);
    assert.deepEqual(unconfirmed.bytes.copyBytes(), reopenBaseline.bytes.copyBytes());
    for (const grant of [title, notesGrant]) assert.equal(replacement.notice(grant.subscriptionId, 23), undefined);
    interruptBranchSave("after-commit");
    const recoveredReceipt = await lookupHandoff();
    assert.equal(recoveredReceipt?.state, "saved");
    const winnerAfterHandoff = await storage.read(storageKey);
    assert.equal(winnerAfterHandoff.revision, recoveredReceipt.revision);
    assert.deepEqual(await winnerAfterHandoff.bytes.identify(), proposedIdentity);
    await verifyPackageEdit(reopenBaseline.bytes, winnerAfterHandoff.bytes);

    const competingKey = "identical-package-competing-save";
    const seeded = await storage.replace(competingKey, undefined, reopenBaseline.bytes);
    assert.equal(seeded.state, "saved");
    const interrupted = { ...saveWitness, storageRevision: seeded.revision };
    const competingSave = { ...interrupted, operationId: "competing-identical-save" };
    const readCompetingReceipt = operationId => storage.readSaveReceipt(competingKey, seeded.revision,
      proposedIdentity, operationId);
    interruptBranchSave("before-write", competingKey, interrupted);
    assert.equal(await readCompetingReceipt(interrupted.operationId), undefined);
    interruptBranchSave("after-commit", competingKey, competingSave);
    const competingCheckpoint = await storage.read(competingKey);
    assert.deepEqual(competingCheckpoint.bytes.copyBytes(), winnerAfterHandoff.bytes.copyBytes());
    assert.deepEqual(await readCompetingReceipt(competingSave.operationId),
      { state: "saved", revision: competingCheckpoint.revision });
    assert.equal(await readCompetingReceipt(interrupted.operationId), undefined);
    const staleRetry = await storage.replace(competingKey, seeded.revision, winnerAfterHandoff.bytes,
      interrupted.operationId);
    assert.equal(staleRetry.state, "conflict");
    assert.equal(await readCompetingReceipt(interrupted.operationId), undefined);
    const afterStaleRetry = await storage.read(competingKey);
    assert.equal(afterStaleRetry.revision, competingCheckpoint.revision);
    assert.deepEqual(afterStaleRetry.bytes.copyBytes(), competingCheckpoint.bytes.copyBytes());

    const commitWriters = [{ name: "javascript", command: process.execPath, args: [reopener] }];
    if (python) commitWriters.push({ name: "python", command: writerCommand, args: writerArgs });
    for (const runtime of commitWriters) {
      for (const allowCommit of [true, false]) {
        await verifySaveAtCommitBoundary(database, storage, reopenBaseline.bytes, winnerAfterHandoff.bytes,
          saveWitness, runtime, allowCommit);
      }
    }
    await verifyWalSaveSnapshot(workspace, reopenBaseline.bytes, winnerAfterHandoff.bytes, saveWitness, commitWriters, descriptor);
    await verifyConcurrentSaveReplay(database, storage, reopenBaseline.bytes, winnerAfterHandoff.bytes, workspace);

    await captureBranch("handoff-external-save", 23, false);
    assert.equal(replacement.undo(), 24);
    await captureBranch("handoff-local-undo", 23, true);
    await assert.rejects(replacement.save(),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.equal(replacement.savedRevision, 23);
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), branchPoint.bytes.copyBytes());
    for (const grant of [title, notesGrant]) assert.equal(replacement.notice(grant.subscriptionId, 24), undefined);
    await captureBranch("handoff-save-conflict", 24, false);
    const written = readBranch(process.execPath, [reopener], {
      ...saveWitness, mode: "inspect", storageRevision: winnerAfterHandoff.revision,
    });
    assert.deepEqual(written.packageIdentity, proposedIdentity);
    assert.deepEqual(written.audioIdentity, branchAudioIdentity);
    assert.deepEqual(written.subscriptions.title.value, { title: branchWitness.titleAfterReopen });
    assert.deepEqual(written.subscriptions.notes.value, branchReports[0].subscriptions.notes.value);
    const staleReload = error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT";
    assert.throws(() => replacement.reloadSaved(24, winnerAfterHandoff.bytes), staleReload);
    assert.throws(() => replacement.discardAndReloadSaved(23, winnerAfterHandoff.bytes), staleReload);
    assert.deepEqual(replacement.exportSnapshot().artifact.copyBytes(), branchPoint.bytes.copyBytes());
    assert.equal((await storage.read(storageKey)).revision, winnerAfterHandoff.revision);
    await captureBranch("handoff-rejected-reload", 24, false);
    await prepare(winnerAfterHandoff.bytes);
    assert.equal(replacement.discardAndReloadSaved(24, winnerAfterHandoff.bytes), 25);
    checkpoint = winnerAfterHandoff;
    assert.equal(replacement.savedRevision, 25);
    await captureBranch("handoff-confirmed-reload", 24, true);
    for (const [scope, grant] of [["title", title], ["notes", notesGrant]]) {
      assert.equal(replacement.notice(grant.subscriptionId, 24).projectRevision, 25);
      assert.deepEqual(decode(replacement.read(grant.subscriptionId, 25).view), written.subscriptions[scope].value);
    }
    assert.throws(() => replacement.undo(), /No edit to undo/);
    assert.throws(() => replacement.redo(), /No edit to redo/);
    const resumedTitle = "Title saved after conflict reload";
    assert.equal(await replacement.apply(title.subscriptionId, 25, "title-after-handoff-reload", "title", encode(resumedTitle)), 26);
    await captureBranch("handoff-resumed-edit", 25, true);
    assert.equal(await replacement.save(), 26);
    await captureBranch("handoff-resumed-save", 26, false);
    const resumedBranch = await storage.read(storageKey);
    assert.notEqual(resumedBranch.revision, winnerAfterHandoff.revision);
    await verifyPackageEdit(winnerAfterHandoff.bytes, resumedBranch.bytes);
    for (const grant of [title, notesGrant]) assert.equal(replacement.notice(grant.subscriptionId, 26), undefined);
    const resumedRead = readBranch(process.execPath, [reopener], {
      ...saveWitness, mode: "inspect", storageRevision: resumedBranch.revision,
      receiptQuery: {
        expectedRevision: reopenBaseline.revision, operationId: saveWitness.operationId,
        packageIdentity: proposedIdentity,
      },
    });
    assert.deepEqual(resumedRead.earlierSave, { state: "saved", revision: winnerAfterHandoff.revision });
    assert.notEqual(resumedRead.storageRevision, resumedRead.earlierSave.revision);
    assert.deepEqual(resumedRead.packageIdentity, await resumedBranch.bytes.identify());
    assert.deepEqual(resumedRead.audioIdentity, branchAudioIdentity);
    assert.deepEqual(resumedRead.subscriptions.title.value, { title: resumedTitle });
    assert.deepEqual(resumedRead.subscriptions.notes.value, written.subscriptions.notes.value);
    execFileSync(resolve(probe), [resolve(fixture), nativeTrace, "--redo-sync"], { stdio: "inherit", timeout: 20_000 });
    assert.deepEqual((await reopen()).bytes.copyBytes(), artifact.copyBytes());
    console.log("PASS: the intervening host edit invalidated the pending proposal; two saved Undos restored each exact checkpoint");
    console.log("PASS: exact Undo did not revive the pending proposal; Redo restored both saved checkpoints and scoped views");
    console.log("PASS: an independent writer won after Redo; failed Save and retry preserved the external ZIP and local views");
    console.log("PASS: explicit reload followed by a fresh VST3 proposal saved against the winning token and Undo restored that ZIP");
    console.log("PASS: retired edit and read-only sections grants rejected the pending native proposal before any edit or write");
    console.log("PASS: failed scope replacement preserved the old edit grant and its proposal; one Save and Undo restored the exact checkpoint");
    console.log("PASS: the rejected switch required no VST3 capture; the subsequent edit and Undo each refreshed the open Tools once");
    console.log("PASS: a late edit notice after Undo caused no extra capture even though the restored view matched the earlier bytes");
    console.log("PASS: both Tools rejected revision-13 replies while waiting for Undo revision 14, even with the restored payload");
    console.log("PASS: the SDK clients rejected delayed and cross-subscription replies before accepting Undo at revision 14");
    console.log("PASS: byte-exact Undo did not revive a pending edit; a fresh VST3 proposal under the same grant saved once");
    console.log("PASS: incomplete projection left all scopes and storage intact; the same proposal then committed once on retry");
    console.log("PASS: while an edit awaited publication, reads stayed committed and competing control operations were rejected");
    console.log("PASS: rejected Undo and Redo projections preserved storage and history; both retries restored the exact checkpoints");
    console.log("PASS: Windows VST3 captured only after successful Undo and Redo, once per committed revision");
    console.log("PASS: a failed VST3 velocity edit preserved the old scale Redo; the committed edit replaced the Redo branch");
    console.log("PASS: the VST3 notes Tool read the velocity edit and its Undo; failed and rejected operations caused no reads");
    console.log("PASS: a separate host reopened the saved note and WAV with fresh grants and rejected old notices");
    console.log("PASS: the reopened VST3 Tools read the independent views once and discarded queued revision-21 notices");
    console.log("PASS: both reopened Tools read the first local edit at revision 2, while the saved OSTFP stayed unchanged");
    console.log("PASS: the reopened host saved conditionally; the original host could not overwrite its title and WAV");
    console.log("PASS: read-only receipt recovery confirmed the committed Save after the child exited without a response");
    console.log("PASS: interruption before the write returned no receipt or storage change; only explicit retry created a checkpoint");
    console.log("PASS: an identical OSTFP saved by another operation left the interrupted operation unconfirmed and its stale retry conflicted");
    console.log("PASS: a reader saw the previous OSTFP and no receipt during commit contention; both appeared after commit and neither after rollback");
    console.log("PASS: a WAL reader kept its old OSTFP and receipt view while a fresh connection read the committed package and receipt");
    console.log("PASS: a failed WAL receipt write left both readers on the previous checkpoint; the same Save committed once on retry");
    console.log("PASS: a WAL reader held the original snapshot through two Saves while fresh reads verified both exact receipts and the latest OSTFP");
    console.log("PASS: a saved WAL Undo restored the first ZIP under a new receipt and rejected a Save using the first revision");
    console.log("PASS: a saved WAL Redo restored the second ZIP and scoped views under a fourth receipt and rejected the older matching revision");
    console.log("PASS: the native VST3 title and note Tools captured each WAL edit, Undo and Redo once and did not capture on Save");
    console.log("PASS: a pending WAL note read was replaced by a pitch-only grant without another title capture or retired-source read");
    console.log("PASS: both active VST3 scopes read revision 5 once after narrowing, with no extra read on Save or retired notice");
    console.log("PASS: retired and pitch-only proposals caused no edits, notices or receipts before the same proposal saved under the title grant");
    console.log("PASS: resubmitting that proposal under the writable title grant at revision 5 preserved the saved OSTFP and VST3 views");
    console.log("PASS: a fresh title proposal after replay refusal saved revision 6 and refreshed title and pitch once");
    console.log("PASS: independent WAL readers reopened the latest title and pitch with fresh grants, verified two receipts and ignored retired notices");
    console.log("PASS: an earlier session's edit grant was refused at the reopened project's current revision; only the fresh grant changed the title and saved");
    console.log("PASS: a reopened host preserved its local edit after a competing WAL Save and reloaded the winning title only on explicit discard");
    console.log("PASS: an edit after WAL conflict reload saved against the winning storage revision and kept the exact WAV and pitch scope");
    console.log("PASS: a rolled-back receipt write after WAL recovery kept the working edit, and the same Save succeeded once on retry");
    console.log("PASS: an intervening writer after WAL rollback blocked the stale retry without a receipt or native view refresh");
    console.log("PASS: after retry conflict the host explicitly reloaded the intervening WAL Save, then saved a fresh edit against it");
    console.log("PASS: the pitch-only grant refused velocity without a write or capture, then the same proposal saved via the note editor and preserved the WAV");
    console.log("PASS: a separate process reopened the velocity checkpoint with fresh scopes and verified both receipts and the exact WAV");
    console.log("PASS: fresh VST3 note and pitch-only attachments read revision 1 and ignored notices from the saved velocity session");
    console.log("PASS: the new pitch-only attachment read while the note view was pending, and the note view caught up without another notice");
    console.log("PASS: the first edit after velocity reopen saved once and both fresh VST3 attachments advanced to revision 2");
    console.log("PASS: Undo after velocity reopen restored the exact saved ZIP and both VST3 attachments advanced once without another read on Save");
    console.log("PASS: Redo restored the exact title ZIP under a distinct receipt and refused a stale write against its earlier matching revision");
    console.log("PASS: both SDK hosts refused the native velocity proposal through pitch-only access and saved it once through the note grant");
    console.log("PASS: saved Undo restored the intervening OSTFP exactly under a distinct receipt and refused a write against its older revision");
    console.log("PASS: saved Redo restored the recovery edit under a distinct receipt and refused a write against its older matching revision");
    console.log("PASS: independent writers replayed the same Save once and rejected different OSTFP bytes under its operation ID");
    console.log("PASS: competing OSTFPs under a fresh shared operation ID produced one saved package and one conflict");
    console.log("PASS: explicit conflict reload restored the saved velocity and let the original host save a later title");
    console.log("PASS: a separate reader recovered the reopened host's earlier receipt without changing the latest package");
    console.log("PASS: native title and note Tools captured the handoff reload and later edit once each; failed operations and Saves caused no capture");
    console.log("PASS: the projection failure and Saves caused no VST3 reads; retry and Undo refreshed both connected Tools once");
    console.log("PASS: both VST3 Tools captured once per committed Redo, reload, edit and Undo, and never during Save or conflict");
    console.log("PASS: delayed and duplicate reload/edit notices caused one capture at the latest revision in both VST3 Tools");
    console.log("PASS: a lagging harmony view stayed pending while the title refreshed, then caught up without another notice");
    console.log("PASS: revoking the pending harmony read isolated the replacement sections grant from retired notices and source");
    if (python) {
      const source = join(workspace, "reconnected-proposal-source.ostfp");
      await writeFile(source, artifact.copyBytes(), { flag: "wx" });
      await writeFile(join(workspace, "fresh-scale-proposal.json"), freshProposal.copyBytes(), { flag: "wx" });
      await writeFile(join(workspace, "redo-recovery-proposal.json"), recoveryProposal.copyBytes(), { flag: "wx" });
      await writeFile(join(workspace, "redo-retired-proposal.json"), pendingProposal.copyBytes(), { flag: "wx" });
      await writeFile(join(workspace, "redo-retained-proposal.json"), retainedProposal.copyBytes(), { flag: "wx" });
      await writeFile(join(workspace, "redo-held-across-undo.json"), preUndoProposal.copyBytes(), { flag: "wx" });
      await writeFile(join(workspace, "redo-requested-after-undo.json"), postUndoProposal.copyBytes(), { flag: "wx" });
      await writeFile(join(workspace, "branch-velocity-proposal.json"), newBranch.copyBytes(), { flag: "wx" });
      const runner = fileURLToPath(new URL("./project_sync_reload.py", import.meta.url));
      execFileSync(python, [runner, "--native-proposal", source, workspace, process.execPath], { stdio: "inherit", timeout: 35_000 });
      const pythonSaved = ByteSequence.capture(await readFile(join(workspace, "python-reconnected-saved.ostfp")), limit);
      const pythonRestored = await readFile(join(workspace, "python-reconnected-undo.ostfp"));
      await compareOstfpMembers(pythonSaved, saved.bytes, "reconnected proposal");
      assert.ok(pythonRestored.equals(Buffer.from(restored.bytes.copyBytes())));
      const pythonWinner = ByteSequence.capture(await readFile(join(workspace, "python-redo-winner.ostfp")), limit);
      await compareOstfpMembers(pythonWinner, external, "external winner after Redo");
      const pythonRecovered = ByteSequence.capture(await readFile(join(workspace, "python-redo-recovered.ostfp")), limit);
      await compareOstfpMembers(pythonRecovered, recovered.bytes, "fresh proposal after conflict reload");
      const pythonRetained = ByteSequence.capture(await readFile(join(workspace, "python-redo-retained.ostfp")), limit);
      await compareOstfpMembers(pythonRetained, retainedSave.bytes, "successful edit after a failed scope switch");
      const pythonPostUndo = ByteSequence.capture(await readFile(join(workspace, "python-redo-post-undo.ostfp")), limit);
      await compareOstfpMembers(pythonPostUndo, postUndoSave.bytes, "fresh proposal after byte-exact Undo");
      const pythonBranch = ByteSequence.capture(await readFile(join(workspace, "python-redo-velocity-branch.ostfp")), limit);
      await compareOstfpMembers(pythonBranch, branchSaved.bytes, "new velocity edit after Undo");
      const pythonResumedBranch = ByteSequence.capture(await readFile(join(workspace, "python-redo-resumed-branch.ostfp")), limit);
      await compareOstfpMembers(pythonResumedBranch, resumedBranch.bytes, "original host Save after handoff conflict reload");
      console.log("PASS: independent JavaScript and Python readers each reopened the other SDK's saved velocity branch");
      const pythonTrace = join(workspace, "redo-sync-python");
      const files = (await readdir(nativeTrace)).sort();
      assert.deepEqual((await readdir(pythonTrace)).sort(), files);
      for (const file of files) {
        const [javascriptData, pythonData] = await Promise.all([
          readFile(join(nativeTrace, file), "utf8"), readFile(join(pythonTrace, file), "utf8"),
        ]);
        if (file.endsWith(".json")) assert.deepEqual(JSON.parse(pythonData), JSON.parse(javascriptData), file);
        else assert.equal(pythonData, javascriptData, file);
      }
      execFileSync(resolve(probe), [resolve(fixture), pythonTrace, "--redo-sync"], { stdio: "inherit", timeout: 20_000 });
      console.log("PASS: Python and JavaScript matched the saved OSTFP members and exact Undo for the reconnected native proposals");
      console.log("PASS: independent Python and JavaScript notices and views matched at each stage and passed the same VST3 capture checks");
    }
  } finally {
    retired.close();
    replacement.close();
  }
}

async function readReopenedSections(artifact, views, oldNotice, oldClient) {
  preparedViews.set(artifact, views);
  const reopened = new ExternalOstfSession("reopened-native-reference", artifact, item => preparedViews.get(item));
  try {
    const fresh = reopened.join("sections");
    assert.equal(fresh.projectRevision, 1);
    assert.notEqual(fresh.subscriptionId, oldNotice.subscriptionId);
    assert.throws(() => reopened.read(oldNotice.subscriptionId, fresh.projectRevision),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    const client = new ProjectSyncClient(fresh);
    assert.equal(client.notify(oldNotice), false);
    assert.deepEqual(client.snapshot.view.copyBytes(), views.get("sections").copyBytes());
    oldClient.disconnect();
    assert.equal(oldClient.notify(oldNotice), false);
    const editor = reopened.join("title", new Map([["title", (item, payload) => titleEdit(item, decode(payload))]]));
    const latest = await readEditBurst(reopened, fresh, editor, client, "Reopened project");
    const pending = await reopened.apply(editor.subscriptionId, latest.projectRevision,
      "pending-before-revoke", "title", encode("Edit after latest displayed sections"));
    const pendingNotice = reopened.notice(fresh.subscriptionId, latest.projectRevision);
    assert.equal(client.notify(pendingNotice), true);
    const pendingRequest = client.readRequest();
    assert.equal(pendingRequest.projectRevision, pending);
    const lateReply = reopened.read(pendingRequest.subscriptionId, pendingRequest.projectRevision);
    reopened.leave(fresh.subscriptionId);
    client.disconnect();
    assert.equal(client.accept(lateReply), false);
    assert.throws(() => reopened.read(fresh.subscriptionId, pending),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");

    const reconnected = new ExternalOstfSession("reconnect-while-pending", artifact, item => preparedViews.get(item));
    try {
      const title = reconnected.join("title", new Map([["title", (item, payload) => titleEdit(item, decode(payload))]]));
      assert.equal(title.projectRevision, 1);
      const titleClient = new ProjectSyncClient(title);
      assert.equal(titleClient.notify(pendingNotice), false);
      assert.deepEqual(titleClient.snapshot.view.copyBytes(), views.get("title").copyBytes());
      const changed = await reconnected.apply(title.subscriptionId, 1, "reconnected-title", "title", encode("New attachment edit"));
      assert.equal(titleClient.notify(reconnected.notice(title.subscriptionId, 1)), true);
      assert.equal(titleClient.accept(lateReply), false);
      assert.equal(titleClient.readRequest().projectRevision, changed);
      const editedTitle = reconnected.read(title.subscriptionId, changed);
      assert.equal(titleClient.accept(editedTitle), true);
      assert.deepEqual(decode(editedTitle.view), { title: "New attachment edit" });
      return { fresh, latest, pending, title, editedTitle };
    } finally {
      reconnected.close();
    }
  } finally {
    reopened.close();
  }
}

async function readUnrelatedProject(otherNotice, otherView) {
  const artifact = await titleEdit(original, "Unrelated project");
  const unrelated = new ExternalOstfSession("unrelated-native-reference", artifact, item => preparedViews.get(item));
  try {
    const title = unrelated.join("title", new Map([["title", (item, payload) => titleEdit(item, decode(payload))]]));
    const client = new ProjectSyncClient(title);
    assert.equal(client.notify(otherNotice), false);
    const edited = await readEditBurst(unrelated, title, title, client, "Unrelated project", otherView);
    return { title, edited };
  } finally {
    unrelated.close();
  }
}

async function readEditBurst(session, initial, editor, client, title, foreignView) {
  const first = await session.apply(editor.subscriptionId, initial.projectRevision,
    "burst-first", "title", encode(`${title}, first edit`));
  const firstNotice = session.notice(initial.subscriptionId, initial.projectRevision);
  const firstView = session.read(initial.subscriptionId, first);
  const latest = await session.apply(editor.subscriptionId, first, "burst-latest", "title", encode(`${title}, latest edit`));
  const latestNotice = session.notice(initial.subscriptionId, first);
  assert.equal(latestNotice.projectRevision, latest);
  assert.equal(client.notify(latestNotice), true);
  assert.equal(client.notify(firstNotice), false);
  assert.equal(client.notify(latestNotice), false);
  assert.equal(client.accept(firstView), false);
  if (foreignView) {
    assert.equal(foreignView.projectRevision, latest);
    assert.equal(client.accept(foreignView), false);
  }
  const request = client.readRequest();
  assert.equal(request.projectRevision, latest);
  const view = session.read(request.subscriptionId, request.projectRevision);
  assert.equal(client.accept(view), true);
  return view;
}

async function verifyNativeDiscard(before, replacement, sections, edited, reopenedSections, unrelated) {
  for (const [label, [title, second], scope, subscription] of [
    ["before", before, "notes", before[1]], ["saved", replacement, "notes", before[1]],
    ["edited", edited, "sections", sections],
  ]) {
    assert.equal(title.projectRevision, second.projectRevision);
    assert.equal(before[0].subscriptionId, title.subscriptionId);
    assert.equal(subscription.subscriptionId, second.subscriptionId);
    await Promise.all([
      writeFile(join(workspace, `discard-${label}-revision.txt`), String(title.projectRevision), { flag: "wx" }),
      writeFile(join(workspace, `discard-${label}-title.json`), title.view.copyBytes(), { flag: "wx" }),
      writeFile(join(workspace, `discard-${label}-${scope}.json`), second.view.copyBytes(), { flag: "wx" }),
    ]);
  }
  await Promise.all([
    writeFile(join(workspace, "discard-rebound-sections.json"), sections.view.copyBytes(), { flag: "wx" }),
    writeFile(join(workspace, "discard-reopened-revision.txt"), String(reopenedSections.fresh.projectRevision), { flag: "wx" }),
    writeFile(join(workspace, "discard-reopened-sections.json"), reopenedSections.fresh.view.copyBytes(), { flag: "wx" }),
    writeFile(join(workspace, "discard-reopened-latest-revision.txt"), String(reopenedSections.latest.projectRevision), { flag: "wx" }),
    writeFile(join(workspace, "discard-reopened-latest-sections.json"), reopenedSections.latest.view.copyBytes(), { flag: "wx" }),
    writeFile(join(workspace, "discard-reopened-pending-revision.txt"), String(reopenedSections.pending), { flag: "wx" }),
    writeFile(join(workspace, "discard-reconnected-revision.txt"), String(reopenedSections.title.projectRevision), { flag: "wx" }),
    writeFile(join(workspace, "discard-reconnected-title.json"), reopenedSections.title.view.copyBytes(), { flag: "wx" }),
    writeFile(join(workspace, "discard-reconnected-edited-revision.txt"), String(reopenedSections.editedTitle.projectRevision), { flag: "wx" }),
    writeFile(join(workspace, "discard-reconnected-edited-title.json"), reopenedSections.editedTitle.view.copyBytes(), { flag: "wx" }),
    writeFile(join(workspace, "unrelated-before-revision.txt"), String(unrelated.title.projectRevision), { flag: "wx" }),
    writeFile(join(workspace, "unrelated-before-title.json"), unrelated.title.view.copyBytes(), { flag: "wx" }),
    writeFile(join(workspace, "unrelated-edited-revision.txt"), String(unrelated.edited.projectRevision), { flag: "wx" }),
    writeFile(join(workspace, "unrelated-edited-title.json"), unrelated.edited.view.copyBytes(), { flag: "wx" }),
  ]);
  execFileSync(resolve(probe), [resolve(fixture), workspace, "--discard-reload"], {
    stdio: "inherit", timeout: 20_000,
  });
  console.log("PASS: Windows VST3 Tools kept distinct views across reload, reconnect and updates in an unrelated project");
  console.log("PASS: mixed older, duplicate and foreign notices did not prevent one capture at the latest revision in each OSTFP session");
  console.log("PASS: a lagging VST3 source kept its pending minimum while the unrelated Tool refreshed");
  console.log("PASS: reconnect while a VST3 read was pending started at revision 1 and ignored the retired attachment");
  console.log("PASS: the new VST3 connection fetched its own revision 2 once despite a late revision 4 from the retired attachment");
}

async function verifyPythonReload(initial, snapshots) {
  const path = join(workspace, "initial-reload.ostfp");
  await writeFile(path, initial.copyBytes(), { flag: "wx" });
  const runner = fileURLToPath(new URL("./project_sync_reload.py", import.meta.url));
  execFileSync(python, [runner, path, workspace], { stdio: "inherit", timeout: 35_000 });
  for (const [name, expected] of Object.entries(snapshots)) {
    const actual = ByteSequence.capture(await readFile(join(workspace, "python-reload-" + name + ".ostfp")), limit);
    await compareOstfpMembers(actual, expected, name);
  }
  console.log("PASS: Python and JavaScript agree on all five OSTFP snapshots after receipt recovery, reload and resumed Save");
}

async function compareOstfpMembers(actual, expected, label) {
  const jsArchive = await inspectPackage(expected);
  const pyArchive = await inspectPackage(actual);
  assert.deepEqual([...pyArchive.memberPaths].sort(), [...jsArchive.memberPaths].sort(), label);
  for (const member of jsArchive.memberPaths) {
    const actualBytes = Buffer.from(pyArchive.readMember(member).copyBytes());
    const expectedBytes = Buffer.from(jsArchive.readMember(member).copyBytes());
    assert.ok(actualBytes.equals(expectedBytes), `${label}: ${member} differs between the bindings`);
  }
}

async function prepare(artifact) {
  preparedViews.set(artifact, await readViews(artifact));
  return artifact;
}

async function titleEdit(artifact, title) {
  const { output } = await replaceCandidateScoreTitle(artifact.copyBytes(), limits, title);
  return prepare(output);
}

let storage;
let session;
try {
  storage = new SqliteEfficientCheckpointStorage(database, limit);
  assert.equal((await storage.replace(namespace, undefined, original)).state, "saved");
  let head = await reopen();
  const descriptor = parseDraftToolDescription(callTool());
  assert.ok(negotiateDraftTool(hostOffer, descriptor, target, features)?.operations.includes(operation));
  const request = await scaleRequest(head.bytes, descriptor);
  const requestPath = join(workspace, "request.json");
  await writeFile(requestPath, request, { flag: "wx" });
  const rawProposal = callTool(requestPath);
  assert.ok(rawProposal.length, "The Windows fixture must propose the scale addition.");
  const proposal = ByteSequence.capture(rawProposal, limit);

  preparedViews.set(head.bytes, await readViews(head.bytes));
  session = new ExternalOstfSession("saved-native-reference", head.bytes, artifact => {
    const views = preparedViews.get(artifact);
    assert.ok(views);
    return views;
  }, async (before, after) => {
    assert.deepEqual(before.copyBytes(), head.bytes.copyBytes());
    const write = await storage.replace(namespace, head.revision, after);
    if (write.state !== "saved") return false;
    head = { revision: write.revision, bytes: after };
    return true;
  });
  const editor = session.join("harmony", edits);
  const observer = session.join("harmony");
  assert.equal(await session.apply(editor.subscriptionId, 1, "scale-edit", operation, proposal), 2);
  await assert.rejects(session.apply(editor.subscriptionId, 1, "old-scale-edit", operation, proposal),
    error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
  assert.equal(await session.save(), 2);
  const committed = await reopen();
  assert.deepEqual(committed.bytes.copyBytes(), session.exportSnapshot().artifact.copyBytes());
  if (packaged) await verifyPackageEdit(original, committed.bytes);
  if (python) await verifyPythonHost(committed.bytes, request, proposal);
  const committedViews = await readViews(committed.bytes);
  assert.deepEqual(decode(committedViews.get("harmony")).scales.at(-1), {
    id: "profile.scale", start: startTick, duration: endTick - startTick, tonic: { step: "A", alter: 0 },
    intervals: [0, 2, 3, 5, 7, 8, 10],
  });
  const narrowed = session.replaceSubscription(observer.subscriptionId, "notes");
  assert.deepEqual(narrowed.view.copyBytes(), committedViews.get("notes").copyBytes());
  assert.throws(() => session.read(observer.subscriptionId, 2),
    error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");

  assert.equal(session.undo(), 3);
  assert.equal(await session.save(), 3);
  const undone = await reopen();
  assert.deepEqual(undone.bytes.copyBytes(), original.copyBytes());
  assert.notEqual(undone.revision, committed.revision);
  const undoneViews = await readViews(undone.bytes);
  assert.deepEqual(undoneViews.get("notes").copyBytes(), narrowed.view.copyBytes());

  for (const [name, value] of [
    ["initial-harmony.json", editor.view], ["saved-harmony.json", committedViews.get("harmony")],
    ["undone-harmony.json", undoneViews.get("harmony")], ["selected-note.json", narrowed.view],
    ["sections.json", undoneViews.get("sections")],
  ]) {
    await writeFile(join(workspace, name), value.copyBytes(), { flag: "wx" });
  }
  execFileSync(resolve(probe), [resolve(fixture), workspace], { stdio: "inherit", timeout: 20_000 });
  console.log(packaged
    ? "PASS: Windows VST3 scale proposal, OSTFP audio and binding preserved, scoped sync and byte-exact ZIP Undo"
    : "PASS: Windows VST3 scale proposal, saved Core, scoped Project Sync and byte-exact saved Undo");
  if (packaged) {
    await verifySaveConflict(session, editor, narrowed, committed, undone);
    await verifyReloadBaseline(storage, descriptor);
  }
} finally {
  session?.close();
  storage?.close();
  for (const entry of await readdir(workspace, { withFileTypes: true })) {
    const path = join(workspace, entry.name);
    if (entry.isDirectory() && ["redo-sync-js", "redo-sync-python", "wal-sync-javascript", "wal-sync-python"].includes(entry.name)) {
      for (const file of await readdir(path)) await rm(join(path, file), { force: true });
      await rmdir(path);
    } else {
      await rm(path, { force: true });
    }
  }
  await rmdir(workspace);
}
