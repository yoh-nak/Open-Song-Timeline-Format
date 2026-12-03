// Reference control and pre-mixer path for the single audio region in two-sends.ostfp.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import {
  ByteSequence, ExternalOstfSession, SdkError, inspectDraftOstfpTrackFreezes, openProject, stageDraftTrackFreeze,
  stageDraftTrackRerender, stageDraftTrackUnfreeze, stageDraftTrackUnfreezeAll,
} from "../../../sdk/typescript/dist/index.js";
import { openDraftTrackFreezeArchive } from "../../../sdk/typescript/dist/package.js";
import { inspectPcmWave } from "../../../sdk/typescript/dist/generation_exchange.js";
import { writeStoredOstfp } from "../../../sdk/typescript/dist/zip.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const limit = 2_000_000;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 16 };
const channel = "source";
const key = "project";
const deviceId = "fixture-polarity";
const sourceAsset = "source-audio";
const freezeAsset = "source-freeze";
const rerenderAsset = "source-rerender";
const melody = "melody";
const melodyAsset = "melody-freeze";
const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limit);
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));

async function editProduction(artifact, edit) {
  const project = await openDraftTrackFreezeArchive(artifact.copyBytes(), limits);
  const manifest = decode(project.readMember("manifest.json"));
  const document = manifest.documents.find(item => item.role === "productionSession");
  const production = decode(project.readMember(document.path));
  edit(production);
  const updated = encode(production);
  document.sha256 = (await updated.identify()).sha256;
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  return writeStoredOstfp(project.scorePath, project.readMember("mimetype"), encode(manifest), project.score.original,
    project.memberPaths.filter(path => !reserved.has(path)).map(path =>
      [path, path === document.path ? updated : project.readMember(path)]), limits);
}

function editMixer(artifact, gainDb) {
  return editProduction(artifact, production => {
    production.channels.find(row => row.id === channel).gainDb = gainDb;
  });
}

function setupDevice(production) {
  production.channels.find(row => row.id === channel).deviceIds = [deviceId];
  production.devices = [{
    id: deviceId, role: "effect", enabled: false, bypass: false,
    plugin: { format: "builtin", pluginId: deviceId, name: "Fixture polarity" },
  }];
  production.automation = [{
    id: "effect-enabled", target: { kind: "deviceControl", deviceId, parameter: "enabled" },
    valueType: "boolean", interpolation: "step", points: [{ atTick: 0, value: false }],
  }];
}

function editDeviceControl(artifact, enabled) {
  if (typeof enabled !== "boolean") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean device flag.");
  return editProduction(artifact, production => {
    if (production.trackFreezes?.some(row => row.channelId === channel)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Unfreeze the source before changing its device automation.");
    }
    const [lane] = production.automation;
    lane.points[0].value = enabled;
  });
}

async function unfreeze(artifact) {
  return (await stageDraftTrackUnfreeze(artifact.copyBytes(), limits, channel,
    (await artifact.identify()).sha256)).output;
}

async function main(database) {
  const fixture = ByteSequence.capture(await readFile(new URL("../mixer-sends/two-sends.ostfp", import.meta.url)), limit);
  const original = await editProduction(fixture, setupDevice);
  const project = await openDraftTrackFreezeArchive(original.copyBytes(), limits);
  const live = project.resolveResource("production.json", "productionAsset", sourceAsset);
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
  const replacement = Buffer.from(raw);
  const replacementSample = -renderSample;
  replacement.writeInt16LE(replacementSample, offset);
  const samples = new Map([[sourceAsset, liveSample], [freezeAsset, renderSample], [rerenderAsset, replacementSample]]);
  // The fixture Score lasts 61,440 ticks at 128 BPM and 960 PPQ. The MIDI render tests storage only.
  assert.equal(pcm.dataOffset, 44);
  assert.equal(pcm.sampleRate, 12000);
  const melodyWav = Buffer.alloc(pcm.dataOffset + 360_000 * 2);
  raw.copy(melodyWav, 0, 0, pcm.dataOffset);
  melodyWav.writeUInt32LE(melodyWav.length - 8, 4);
  melodyWav.writeUInt32LE(melodyWav.length - pcm.dataOffset, 40);
  const frame = (offset - pcm.dataOffset) / pcm.alignment;
  const observations = [];
  const views = new WeakMap();
  async function prepare(artifact) {
    const snapshot = await openDraftTrackFreezeArchive(artifact.copyBytes(), limits);
    const inspection = await inspectDraftOstfpTrackFreezes(artifact.copyBytes(), limits);
    const production = decode(snapshot.readMember(inspection.productionPath));
    const frozen = inspection.records.find(row => row.declaration.channelId === channel);
    for (const record of inspection.records) {
      assert.deepEqual(record.declaration.issues, []);
      assert.deepEqual(record.issues, []);
    }
    // The fixture has one original audio region. The selection switches its input, before the fader.
    const region = production.audioRegions.find(row => row.channelId === channel);
    const asset = frozen ? frozen.declaration.renderAssetId : region.sourceAssetId;
    const selected = snapshot.resolveResource(inspection.productionPath, "productionAsset", asset);
    const audio = inspectPcmWave(selected);
    const sample = Buffer.from(selected.copyRange(audio.dataOffset + frame * audio.alignment, 2, 2)).readInt16LE();
    const [device] = snapshot.inspectPlaybackAt(0).deviceStates;
    assert.equal(device.deviceId, deviceId);
    assert.equal(device.bypass, false);
    views.set(artifact, new Map([["track", encode({
      asset, sample: !frozen && device.enabled ? -sample : sample, deviceEnabled: device.enabled,
      gainDb: production.channels.find(row => row.id === channel).gainDb,
      frozenChannels: inspection.records.map(row => row.declaration.channelId),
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
        channelId: channel, renderAssetId: freezeAsset, endTick: 3840,
        inputProjectSha256: (await artifact.identify()).sha256,
      }, render.copyBytes())).output)],
      ["freeze-melody", async artifact => prepare((await stageDraftTrackFreeze(artifact.copyBytes(), limits, {
        channelId: melody, renderAssetId: melodyAsset, endTick: 61440,
        inputProjectSha256: (await artifact.identify()).sha256,
      }, melodyWav)).output)],
      ["rerender", async (artifact, payload) => prepare((await stageDraftTrackRerender(artifact.copyBytes(), limits, {
        channelId: channel, renderAssetId: rerenderAsset, endTick: 3840,
        inputProjectSha256: decode(payload),
      }, replacement)).output)],
      ["unfreeze", async artifact => prepare(await unfreeze(artifact))],
      ["unfreeze-all", async (artifact, payload) => {
        const staged = await stageDraftTrackUnfreezeAll(artifact.copyBytes(), limits, decode(payload));
        assert.deepEqual(staged.removed.map(row => row.channelId), [channel, melody]);
        return prepare(staged.output);
      }],
      ["mixer", async (artifact, payload) => prepare(await editMixer(artifact, decode(payload)))],
      ["edit-device-control", async (artifact, payload) => prepare(await editDeviceControl(artifact, decode(payload)))],
      ["unfreeze-and-edit-device", async (artifact, payload) =>
        prepare(await editDeviceControl(await unfreeze(artifact), decode(payload)))],
    ]));
    const apply = (name, proposal = name, payload = null) =>
      session.apply(editor.subscriptionId, session.revision, proposal, name, encode(payload));
    async function save(name, asset, gainDb, deviceEnabled = false, melodyFrozen = false) {
      operation = name;
      const previous = storageRevision;
      assert.equal(await session.save(), session.revision);
      const stored = await other.read(key);
      const working = session.exportSnapshot().artifact;
      assert.equal(stored.revision, storageRevision);
      assert.equal(BigInt(storageRevision), BigInt(previous) + 1n);
      assert.deepEqual(stored.bytes.copyBytes(), working.copyBytes());
      assert.deepEqual(await other.readSaveReceipt(key, previous, working, name),
        { state: "saved", revision: storageRevision });
      await prepare(stored.bytes);
      const observed = decode(views.get(stored.bytes).get("track"));
      const sample = asset === sourceAsset && deviceEnabled ? -liveSample : samples.get(asset);
      const frozenChannels = asset === sourceAsset ? [] : [channel];
      if (melodyFrozen) frozenChannels.push(melody);
      assert.deepEqual(observed, { asset, sample, gainDb, deviceEnabled, frozenChannels });
      assert.deepEqual(decode(session.read(editor.subscriptionId, session.revision).view), observed);
      observations.push({ name, projectRevision: session.revision, storageRevision, ...observed,
        sha256: (await working.identify()).sha256 });
      return working;
    }
    async function rejectApply(name, proposal, payload, code, message) {
      const previous = session.exportSnapshot();
      await assert.rejects(apply(name, proposal, payload), error =>
        error instanceof SdkError && error.diagnostic.code === code && error.message === message);
      assert.deepEqual(session.exportSnapshot(), previous);
      const saved = await other.read(key);
      assert.equal(saved.revision, storageRevision);
      assert.deepEqual(saved.bytes.copyBytes(), previous.artifact.copyBytes());
      assert.equal(session.notice(editor.subscriptionId, previous.revision), undefined);
    }
    async function loseSave(name, base, competingGain) {
      const working = session.exportSnapshot();
      const winner = await editMixer(base, competingGain);
      const agreed = await other.replace(key, storageRevision, winner, "other-" + name);
      assert.equal(agreed.state, "saved");
      operation = name;
      await assert.rejects(session.save(), error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT");
      assert.equal(await other.readSaveReceipt(key, storageRevision, working.artifact, operation), undefined);
      assert.deepEqual((await other.read(key)).bytes.copyBytes(), winner.copyBytes());
      assert.deepEqual(session.exportSnapshot(), working);
      assert.equal(session.notice(editor.subscriptionId, working.revision), undefined);
      session.discardAndReloadSaved(session.revision, await prepare(winner));
      storageRevision = agreed.revision;
      return winner;
    }
    await apply("freeze");
    const frozen = await save("freeze", freezeAsset, 0);
    await rejectApply("edit-device-control", "device-automation", true, "SDK.INVALID_ARGUMENT",
      "Unfreeze the source before changing its device automation.");
    session.undo();
    assert.deepEqual((await save("undo-freeze", sourceAsset, 0)).copyBytes(), original.copyBytes());
    session.redo();
    assert.deepEqual((await save("redo-freeze", freezeAsset, 0)).copyBytes(), frozen.copyBytes());
    await apply("mixer", "gain-down", -5);
    const mixed = await save("mixer", freezeAsset, -5);

    const staleDigest = (await mixed.identify()).sha256;
    await apply("rerender", "rerender-before-conflict", staleDigest);
    const reloaded = await loseSave("conflicting-rerender", mixed, -6);
    await rejectApply("rerender", "rerender-after-conflict", staleDigest, "SDK.STALE_ARTIFACT",
      "The input ZIP differs from the render source.");
    const inputDigest = (await reloaded.identify()).sha256;
    const priorRerender = session.revision;
    await apply("rerender", "rerender-after-conflict", inputDigest);
    assert.equal(session.revision, priorRerender + 1);
    assert.deepEqual((await other.read(key)).bytes.copyBytes(), reloaded.copyBytes());
    const replaced = await save("rerender", rerenderAsset, -6);
    const reopened = await openDraftTrackFreezeArchive((await other.read(key)).bytes.copyBytes(), limits);
    assert.deepEqual(reopened.resolveResource("production.json", "productionAsset", freezeAsset).copyBytes(), render.copyBytes());
    assert.deepEqual(Buffer.from(reopened.resolveResource("production.json", "productionAsset", rerenderAsset).copyBytes()),
      replacement);
    const { records: [row] } = await inspectDraftOstfpTrackFreezes(replaced.copyBytes(), limits);
    assert.equal(row.declaration.inputProjectSha256, inputDigest);
    session.undo();
    assert.deepEqual((await save("undo-rerender", freezeAsset, -6)).copyBytes(), reloaded.copyBytes());
    session.redo();
    assert.deepEqual((await save("redo-rerender", rerenderAsset, -6)).copyBytes(), replaced.copyBytes());

    await apply("unfreeze", "before-conflict");
    const winner = await loseSave("conflicting-unfreeze", replaced, -8);
    await apply("unfreeze", "after-conflict");
    await save("unfreeze", sourceAsset, -8);
    session.undo();
    assert.deepEqual((await save("undo-unfreeze", rerenderAsset, -8)).copyBytes(), winner.copyBytes());
    await rejectApply("unfreeze-and-edit-device", "device-automation", "true", "SDK.INVALID_ARGUMENT",
      "Expected a boolean device flag.");
    const previous = session.revision;
    await apply("unfreeze-and-edit-device", "device-automation", true);
    assert.equal(session.revision, previous + 1);
    assert.deepEqual((await other.read(key)).bytes.copyBytes(), winner.copyBytes());
    const edited = await save("unfreeze-and-enable", sourceAsset, -8, true);
    session.undo();
    assert.deepEqual((await save("undo-unfreeze-and-enable", rerenderAsset, -8)).copyBytes(), winner.copyBytes());
    session.redo();
    assert.deepEqual((await save("redo-unfreeze-and-enable", sourceAsset, -8, true)).copyBytes(), edited.copyBytes());

    session.undo();
    await apply("freeze-melody");
    const both = await save("both-frozen", rerenderAsset, -8, false, true);
    const oldBatchDigest = (await both.identify()).sha256;
    const priorBatch = session.revision;
    await apply("unfreeze-all", "all-before-conflict", oldBatchDigest);
    assert.equal(session.revision, priorBatch + 1);
    assert.deepEqual(decode(session.read(editor.subscriptionId, session.revision).view).frozenChannels, []);
    assert.deepEqual((await other.read(key)).bytes.copyBytes(), both.copyBytes());
    const batchWinner = await loseSave("conflicting-unfreeze-all", both, -10);
    await rejectApply("unfreeze-all", "all-after-conflict", oldBatchDigest, "SDK.STALE_ARTIFACT",
      "The current ZIP differs from the reviewed unfreeze input.");
    const priorRetry = session.revision;
    await apply("unfreeze-all", "all-after-conflict", (await batchWinner.identify()).sha256);
    assert.equal(session.revision, priorRetry + 1);
    assert.deepEqual((await other.read(key)).bytes.copyBytes(), batchWinner.copyBytes());
    const allLive = await save("unfreeze-all", sourceAsset, -10);
    const saved = await openProject((await other.read(key)).bytes.copyBytes(), limits);
    assert.deepEqual(Buffer.from(saved.resolveResource("production.json", "productionAsset", rerenderAsset).copyBytes()),
      replacement);
    assert.deepEqual(Buffer.from(saved.resolveResource("production.json", "productionAsset", melodyAsset).copyBytes()),
      melodyWav);
    session.undo();
    assert.deepEqual((await save("undo-unfreeze-all", rerenderAsset, -10, false, true)).copyBytes(), batchWinner.copyBytes());
    session.redo();
    assert.deepEqual((await save("redo-unfreeze-all", sourceAsset, -10)).copyBytes(), allLive.copyBytes());
    return observations;
  } finally {
    session?.close();
    other.close();
    writer.close();
  }
}

console.log(JSON.stringify(await main(process.argv[2])));
