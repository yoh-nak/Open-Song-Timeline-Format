// Reference control and pre-mixer path for the single audio region in two-sends.ostfp.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import {
  ByteSequence, ExternalOstfSession, SdkError, inspectDraftOstfpTrackFreezes, stageDraftTrackFreeze,
  stageDraftTrackUnfreeze,
} from "../../../sdk/typescript/dist/index.js";
import { openDraftTrackFreezeArchive } from "../../../sdk/typescript/dist/package.js";
import { inspectPcmWave } from "../../../sdk/typescript/dist/generation_exchange.js";
import { writeStoredOstfp } from "../../../sdk/typescript/dist/zip.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const limit = 200_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 16 };
const channel = "source";
const key = "project";
const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limit);
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));

async function editMixer(artifact, gainDb) {
  const project = await openDraftTrackFreezeArchive(artifact.copyBytes(), limits);
  const manifest = decode(project.readMember("manifest.json"));
  const document = manifest.documents.find(item => item.role === "productionSession");
  const production = decode(project.readMember(document.path));
  production.channels.find(row => row.id === channel).gainDb = gainDb;
  const updated = encode(production);
  document.sha256 = (await updated.identify()).sha256;
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  return writeStoredOstfp(project.scorePath, project.readMember("mimetype"), encode(manifest), project.score.original,
    project.memberPaths.filter(path => !reserved.has(path)).map(path =>
      [path, path === document.path ? updated : project.readMember(path)]), limits);
}

async function main(database) {
  const original = ByteSequence.capture(await readFile(new URL("../mixer-sends/two-sends.ostfp", import.meta.url)), limit);
  const project = await openDraftTrackFreezeArchive(original.copyBytes(), limits);
  const live = project.resolveResource("production.json", "productionAsset", "source-audio");
  const raw = Buffer.from(live.copyBytes());
  const pcm = inspectPcmWave(live);
  assert.equal(pcm.channels, 1);
  assert.equal(pcm.bits, 16);
  let offset = pcm.dataOffset;
  while (offset < raw.length && raw.readInt16LE(offset) === 0) offset += 2;
  const liveSample = raw.readInt16LE(offset);
  const renderSample = liveSample === 12345 ? 12346 : 12345;
  raw.writeInt16LE(renderSample, offset); // A distinct marker for this test-only render.
  const render = ByteSequence.capture(raw, limit);
  const frame = (offset - pcm.dataOffset) / pcm.alignment;
  const observations = [];
  const views = new WeakMap();
  async function prepare(artifact) {
    const snapshot = await openDraftTrackFreezeArchive(artifact.copyBytes(), limits);
    const inspection = await inspectDraftOstfpTrackFreezes(artifact.copyBytes(), limits);
    const production = decode(snapshot.readMember(inspection.productionPath));
    const frozen = inspection.records.find(row => row.declaration.channelId === channel);
    if (frozen) {
      assert.deepEqual(frozen.declaration.issues, []);
      assert.deepEqual(frozen.issues, []);
    }
    // The fixture has one original audio region. The selection switches its input, before the fader.
    const region = production.audioRegions.find(row => row.channelId === channel);
    const asset = frozen ? frozen.declaration.renderAssetId : region.sourceAssetId;
    const selected = snapshot.resolveResource(inspection.productionPath, "productionAsset", asset);
    const audio = inspectPcmWave(selected);
    const sample = Buffer.from(selected.copyRange(audio.dataOffset + frame * audio.alignment, 2, 2)).readInt16LE();
    views.set(artifact, new Map([["track", encode({
      asset, sample, gainDb: production.channels.find(row => row.id === channel).gainDb,
    })]]));
    return artifact;
  }
  const writer = new SqliteEfficientCheckpointStorage(database, limit);
  const other = new SqliteEfficientCheckpointStorage(database, limit);
  let session;
  try {
    const seeded = await writer.replace(key, undefined, original);
    assert.equal(seeded.state, "saved");
    let storageRevision = seeded.revision;
    let operation;
    session = new ExternalOstfSession("freeze-reference", await prepare(original), artifact => views.get(artifact),
      async (_previous, next) => {
        const result = await writer.replace(key, storageRevision, next, operation);
        if (result.state !== "saved") return false;
        storageRevision = result.revision;
        return true;
      });
    const editor = session.join("track", new Map([
      ["freeze", async artifact => prepare((await stageDraftTrackFreeze(artifact.copyBytes(), limits, {
        channelId: channel, renderAssetId: "source-freeze", endTick: 3840,
        inputProjectSha256: (await artifact.identify()).sha256,
      }, render.copyBytes())).output)],
      ["unfreeze", async artifact => prepare((await stageDraftTrackUnfreeze(artifact.copyBytes(), limits,
        channel, (await artifact.identify()).sha256)).output)],
      ["mixer", async (artifact, payload) => prepare(await editMixer(artifact, decode(payload)))],
    ]));
    const apply = (name, proposal = name, payload = null) =>
      session.apply(editor.subscriptionId, session.revision, proposal, name, encode(payload));
    async function save(name, frozen, gainDb) {
      operation = name;
      const previous = storageRevision;
      assert.equal(await session.save(), session.revision);
      const stored = await other.read(key);
      const working = session.exportSnapshot().artifact;
      assert.equal(stored.revision, storageRevision);
      assert.deepEqual(stored.bytes.copyBytes(), working.copyBytes());
      assert.deepEqual(await other.readSaveReceipt(key, previous, working, name),
        { state: "saved", revision: storageRevision });
      await prepare(stored.bytes);
      const observed = decode(views.get(stored.bytes).get("track"));
      assert.deepEqual(observed, { asset: frozen ? "source-freeze" : "source-audio",
        sample: frozen ? renderSample : liveSample, gainDb });
      assert.deepEqual(decode(session.read(editor.subscriptionId, session.revision).view), observed);
      observations.push({ name, projectRevision: session.revision, storageRevision, ...observed,
        sha256: (await working.identify()).sha256 });
      return working;
    }
    await apply("freeze");
    const frozen = await save("freeze", true, 0);
    session.undo();
    assert.deepEqual((await save("undo-freeze", false, 0)).copyBytes(), original.copyBytes());
    session.redo();
    assert.deepEqual((await save("redo-freeze", true, 0)).copyBytes(), frozen.copyBytes());
    await apply("mixer", "gain-down", -5);
    const mixed = await save("mixer", true, -5);

    await apply("unfreeze", "before-conflict");
    const working = session.exportSnapshot();
    const winner = await editMixer(mixed, -8);
    const agreed = await other.replace(key, storageRevision, winner, "other-mixer");
    assert.equal(agreed.state, "saved");
    operation = "conflicting-unfreeze";
    await assert.rejects(session.save(), error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
    assert.equal(await other.readSaveReceipt(key, storageRevision, working.artifact, operation), undefined);
    assert.deepEqual((await other.read(key)).bytes.copyBytes(), winner.copyBytes());
    assert.deepEqual(session.exportSnapshot(), working);
    assert.equal(session.notice(editor.subscriptionId, working.revision), undefined);
    session.discardAndReloadSaved(session.revision, await prepare(winner));
    storageRevision = agreed.revision;
    await apply("unfreeze", "after-conflict");
    await save("unfreeze", false, -8);
    session.undo();
    assert.deepEqual((await save("undo-unfreeze", true, -8)).copyBytes(), winner.copyBytes());
    return observations;
  } finally {
    session?.close();
    other.close();
    writer.close();
  }
}

console.log(JSON.stringify(await main(process.argv[2])));
