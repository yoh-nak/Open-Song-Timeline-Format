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
const deviceId = "fixture-polarity";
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
    const [device] = snapshot.inspectPlaybackAt(0).deviceStates;
    assert.equal(device.deviceId, deviceId);
    assert.equal(device.bypass, false);
    views.set(artifact, new Map([["track", encode({
      asset, sample: !frozen && device.enabled ? -sample : sample, deviceEnabled: device.enabled,
      gainDb: production.channels.find(row => row.id === channel).gainDb,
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
      ["unfreeze", async artifact => prepare(await unfreeze(artifact))],
      ["mixer", async (artifact, payload) => prepare(await editMixer(artifact, decode(payload)))],
      ["edit-device-control", async (artifact, payload) => prepare(await editDeviceControl(artifact, decode(payload)))],
      ["unfreeze-and-edit-device", async (artifact, payload) =>
        prepare(await editDeviceControl(await unfreeze(artifact), decode(payload)))],
    ]));
    const apply = (name, proposal = name, payload = null) =>
      session.apply(editor.subscriptionId, session.revision, proposal, name, encode(payload));
    async function save(name, frozen, gainDb, deviceEnabled = false) {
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
      const sample = frozen ? renderSample : (deviceEnabled ? -liveSample : liveSample);
      assert.deepEqual(observed, { asset: frozen ? "source-freeze" : "source-audio",
        sample, gainDb, deviceEnabled });
      assert.deepEqual(decode(session.read(editor.subscriptionId, session.revision).view), observed);
      observations.push({ name, projectRevision: session.revision, storageRevision, ...observed,
        sha256: (await working.identify()).sha256 });
      return working;
    }
    async function rejectDeviceEdit(name, payload, message) {
      const previous = session.exportSnapshot();
      await assert.rejects(apply(name, "device-automation", payload), error =>
        error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_ARGUMENT" && error.message === message);
      assert.deepEqual(session.exportSnapshot(), previous);
      const saved = await other.read(key);
      assert.equal(saved.revision, storageRevision);
      assert.deepEqual(saved.bytes.copyBytes(), previous.artifact.copyBytes());
      assert.equal(session.notice(editor.subscriptionId, previous.revision), undefined);
    }
    await apply("freeze");
    const frozen = await save("freeze", true, 0);
    await rejectDeviceEdit("edit-device-control", true, "Unfreeze the source before changing its device automation.");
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
    await rejectDeviceEdit("unfreeze-and-edit-device", "true", "Expected a boolean device flag.");
    const previous = session.revision;
    await apply("unfreeze-and-edit-device", "device-automation", true);
    assert.equal(session.revision, previous + 1);
    assert.deepEqual((await other.read(key)).bytes.copyBytes(), winner.copyBytes());
    const edited = await save("unfreeze-and-enable", false, -8, true);
    session.undo();
    assert.deepEqual((await save("undo-unfreeze-and-enable", true, -8)).copyBytes(), winner.copyBytes());
    session.redo();
    assert.deepEqual((await save("redo-unfreeze-and-enable", false, -8, true)).copyBytes(), edited.copyBytes());
    return observations;
  } finally {
    session?.close();
    other.close();
    writer.close();
  }
}

console.log(JSON.stringify(await main(process.argv[2])));
