import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtemp, readFile, readdir, rm, rmdir, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import {
  ByteSequence, ExternalOstfSession, SdkError, encodeDraftScaleContext, encodeDraftToolProposalRequest,
  negotiateDraftTool, parseDraftToolDescription, readDraftScaleContext, writeDraftCoreScaleAdditions,
} from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const [probe, loader, fixture] = process.argv.slice(2);
assert.ok(probe && loader && fixture, "Supply the Windows Project Sync test executable, proposal loader and VST3 module.");
const limit = 1_000_000;
const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limit);
const decode = value => JSON.parse(Buffer.from(value.copyBytes()));
const score = JSON.parse(await readFile(new URL("../../6.0/a-path-into-the-chorus.ostf", import.meta.url)));
delete score.song.primaryLyricDocumentId;
for (const key of Object.keys(score.lyrics)) score.lyrics[key] = [];
const original = encode(score);
const selected = score.tracks[0].clips[1].notes[0].id;
const startTick = 480;
const endTick = 960;
const operation = "edit-scale";
const target = "harmony-range";
const project = artifact => {
  const current = decode(artifact);
  const note = current.tracks[0].clips[1].notes.find(item => item.id === selected);
  assert.ok(note);
  return new Map([
    ["harmony", encode({ scales: current.harmony.scales })],
    ["notes", encode({ notes: [note] })],
    ["sections", encode({ sections: current.timeline.sections })],
  ]);
};
const edits = new Map([[operation, async (artifact, payload) =>
  (await writeDraftCoreScaleAdditions(artifact.copyBytes(), await artifact.identify(),
    limit, startTick, endTick, payload.copyBytes())).output]]);
const namespace = "core";
const workspace = await mkdtemp(join(tmpdir(), "ostf-native-saved-sync-"));
const database = join(workspace, "core.sqlite");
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
  const context = readDraftScaleContext(head.bytes.copyBytes(), limit, startTick, endTick);
  const request = encodeDraftToolProposalRequest(hostOffer, descriptor, target, features,
    operation, encodeDraftScaleContext(context));
  const requestPath = join(workspace, "request.json");
  await writeFile(requestPath, request, { flag: "wx" });
  const rawProposal = callTool(requestPath);
  assert.ok(rawProposal.length, "The Windows fixture must propose the scale addition.");
  const proposal = ByteSequence.capture(rawProposal, limit);

  session = new ExternalOstfSession("saved-native-reference", head.bytes, project, async (before, after) => {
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
  const committedViews = project(committed.bytes);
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
  const undoneViews = project(undone.bytes);
  assert.deepEqual(undoneViews.get("notes").copyBytes(), narrowed.view.copyBytes());

  for (const [name, value] of [
    ["initial-harmony.json", editor.view], ["saved-harmony.json", committedViews.get("harmony")],
    ["undone-harmony.json", undoneViews.get("harmony")], ["selected-note.json", narrowed.view],
    ["sections.json", undoneViews.get("sections")],
  ]) {
    await writeFile(join(workspace, name), value.copyBytes(), { flag: "wx" });
  }
  execFileSync(resolve(probe), [resolve(fixture), workspace], { stdio: "inherit", timeout: 20_000 });
  console.log("PASS: Windows VST3 scale proposal, saved Core, scoped Project Sync and byte-exact saved Undo");
} finally {
  session?.close();
  storage?.close();
  for (const file of await readdir(workspace)) await rm(join(workspace, file), { force: true });
  await rmdir(workspace);
}
