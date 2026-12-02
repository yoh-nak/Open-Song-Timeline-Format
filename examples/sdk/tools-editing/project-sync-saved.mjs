import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtemp, readFile, readdir, rm, rmdir, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import {
  ByteSequence, ExternalOstfSession, SdkError, encodeDraftScaleContext, encodeDraftToolProposalRequest,
  inspectNativeOstfpCandidate, negotiateDraftTool, parseDraftToolDescription, readDraftScaleContext,
  replaceCandidateScoreTitle, writeDraftCoreScaleAdditions, writeOstfpScaleAdditions,
} from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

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

async function verifyReloadBaseline(storage) {
  let baseline = await reopen();
  const initial = baseline.bytes;
  await prepare(baseline.bytes);
  const attempts = [];
  let recoveredReceipt;
  let intervening;
  const competing = new SqliteEfficientCheckpointStorage(database, limit);
  const session = new ExternalOstfSession("reload-native-reference", baseline.bytes, artifact => {
    const views = preparedViews.get(artifact);
    if (!views) throw new Error("View projection unavailable");
    return views;
  }, async (before, after) => {
    assert.deepEqual(before.copyBytes(), baseline.bytes.copyBytes());
    attempts.push(baseline.revision);
    const expectedStorageRevision = baseline.revision;
    const operationId = "save-after-reload-" + attempts.length;
    let result = await storage.replace(namespace, expectedStorageRevision, after, operationId);
    if (attempts.length === 1) {
      // Discard the direct response to emulate losing the acknowledgement after the write.
      const committed = await competing.read(namespace);
      assert.deepEqual(committed.bytes.copyBytes(), after.copyBytes());
      intervening = await saveExternally(await titleEdit(after, "Intervening external title"), committed.revision);
      result = await competing.readSaveReceipt(namespace, expectedStorageRevision, after, operationId);
      assert.deepEqual(result, { state: "saved", revision: committed.revision });
      recoveredReceipt = result;
    }
    if (result?.state !== "saved") return false;
    baseline = { revision: result.revision, bytes: after };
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

    const winner = await saveExternally(await titleEdit(sameBytes.bytes, "Later external title"));
    const local = session.exportSnapshot();
    assert.throws(() => reload(5, winner), /unsaved session/);
    await assert.rejects(session.save(),
      error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.deepEqual(attempts, [external.revision, sameBytes.revision]);
    assert.equal(session.savedRevision, 4);
    assert.equal(session.revision, 5);
    assert.equal(session.notice(observer.subscriptionId, 5), undefined);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), local.artifact.copyBytes());
    const stored = await reopen();
    assert.equal(stored.revision, winner.revision);
    assert.deepEqual(stored.bytes.copyBytes(), winner.bytes.copyBytes());
    await verifyPackageEdit(original, stored.bytes);
    console.log("PASS: historic Save receipt recovered after a newer OSTFP commit; explicit reload and stale Save preserved the right versions");
    if (python) await verifyPythonReload(initial, saved, intervening.bytes, local.artifact, stored.bytes);
  } finally {
    session.close();
    competing.close();
  }

  function reload(expectedRevision, checkpoint) {
    const revision = session.reloadSaved(expectedRevision, checkpoint.bytes);
    baseline = checkpoint;
    return revision;
  }

  async function saveExternally(artifact, expectedStorageRevision = baseline.revision) {
    const result = await competing.replace(namespace, expectedStorageRevision, artifact);
    assert.equal(result.state, "saved");
    const checkpoint = await reopen();
    assert.equal(checkpoint.revision, result.revision);
    await prepare(checkpoint.bytes);
    return checkpoint;
  }
}

async function verifyPythonReload(initial, saved, intervening, local, winner) {
  const path = join(workspace, "initial-reload.ostfp");
  await writeFile(path, initial.copyBytes(), { flag: "wx" });
  const runner = fileURLToPath(new URL("./project_sync_reload.py", import.meta.url));
  execFileSync(python, [runner, path, workspace], { stdio: "inherit", timeout: 35_000 });
  for (const [name, expected] of [["saved", saved], ["intervening", intervening], ["local", local], ["winner", winner]]) {
    const actual = ByteSequence.capture(await readFile(join(workspace, "python-reload-" + name + ".ostfp")), limit);
    const jsArchive = await inspectPackage(expected);
    const pyArchive = await inspectPackage(actual);
    assert.deepEqual([...pyArchive.memberPaths].sort(), [...jsArchive.memberPaths].sort());
    for (const member of jsArchive.memberPaths) {
      const actualBytes = Buffer.from(pyArchive.readMember(member).copyBytes());
      const expectedBytes = Buffer.from(jsArchive.readMember(member).copyBytes());
      assert.ok(actualBytes.equals(expectedBytes), `${name}: ${member} differs between the bindings`);
    }
  }
  console.log("PASS: Python and JavaScript agree on all four OSTFP snapshots after receipt recovery and reload");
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
  const hostOffer = { revisions: [1], operations: [{ operation, target, requiredHostFeatures: [] }] };
  const features = new Set(["edit-transaction"]);
  assert.ok(negotiateDraftTool(hostOffer, descriptor, target, features)?.operations.includes(operation));
  const context = readDraftScaleContext((await scoreOf(head.bytes)).copyBytes(), limit, startTick, endTick);
  const request = encodeDraftToolProposalRequest(hostOffer, descriptor, target, features,
    operation, encodeDraftScaleContext(context));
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
    await verifyReloadBaseline(storage);
  }
} finally {
  session?.close();
  storage?.close();
  for (const file of await readdir(workspace)) await rm(join(workspace, file), { force: true });
  await rmdir(workspace);
}
