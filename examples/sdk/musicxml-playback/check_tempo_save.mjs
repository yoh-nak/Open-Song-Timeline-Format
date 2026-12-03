// Verify the Python-staged candidates through the JavaScript host and SQLite writer.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import {
  ByteSequence, ExternalOstfSession, SdkError, inspectNativeCoreCandidate,
  openProject, readCoreNoteWindow, replaceCandidateCoreTitle, replaceCandidatePackageTitleAndReissueEvidence,
} from "../../../sdk/typescript/dist/index.js";
import { inspectPcmWave } from "../../../sdk/typescript/dist/generation_exchange.js";
import { fraction, inspectRecordingTimings } from "./native_recording_timing.mjs";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const limit = 8 * 1024 * 1024;
const key = "tempo-import";
const operation = "import-opening-tempo";
const title = "Title saved by the other editor";
const directory = process.argv[2];
const replaceOverdub = process.argv[3] === "--reviewed-wav-replacement-ostfp";
const moveOverdub = process.argv[3] === "--reviewed-region-move-ostfp";
const multiple = replaceOverdub || moveOverdub || process.argv[3] === "--reviewed-recordings-ostfp";
const reviewed = multiple || process.argv[3] === "--reviewed-ostfp";
const packaged = reviewed || process.argv[3] === "--ostfp";
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 32 };
const encode = value => ByteSequence.capture(Buffer.from(JSON.stringify(value)), limit);
const decode = artifact => JSON.parse(Buffer.from(artifact.copyBytes()));
const stale = error => error instanceof SdkError && error.diagnostic.code === "SDK.STALE_ARTIFACT";

function tempoView(score, scoreTitle = score.song.title) {
  return {
    title: scoreTitle,
    tempoChanges: score.timeline.tempoChanges,
    markIds: (score.notation.marks ?? []).map(mark => mark.id),
  };
}

function checkedCore(artifact) {
  const raw = artifact.copyBytes();
  assert.deepEqual(inspectNativeCoreCandidate(raw, limit).original.copyBytes(), raw);
  assert.deepEqual(readCoreNoteWindow(raw, 0, 960, limit, 2000).map(note => note.id), ["first-note"]);
  return decode(artifact);
}

const overdubPath = "audio/overdub.wav";

async function verifyPeerOverdub(original, peer) {
  const beforeAudio = original.readMember(overdubPath);
  const afterAudio = peer.readMember(overdubPath);
  const wave = inspectPcmWave(beforeAudio);
  assert.equal(wave.alignment, 2);
  const expectedAudio = Buffer.from(beforeAudio.copyBytes());
  expectedAudio.writeInt16LE(2, wave.dataOffset + 1200 * wave.alignment);
  assert.deepEqual(afterAudio.copyBytes(), Uint8Array.from(expectedAudio));
  const [beforeIdentity, afterIdentity] = await Promise.all([beforeAudio.identify(), afterAudio.identify()]);
  assert.notEqual(beforeIdentity.sha256, afterIdentity.sha256);
  const expectedManifest = decode(original.readMember("manifest.json"));
  expectedManifest.assets.find(({ path }) => path === overdubPath).sha256 = afterIdentity.sha256;
  await verifyPeerProduction(original, peer, expectedManifest,
    original => original.replace(beforeIdentity.sha256, afterIdentity.sha256));
}

async function verifyPeerProduction(original, peer, expectedManifest, replaceProductionToken) {
  const productionPath = "mix/routing.json";
  const beforeProduction = original.readMember(productionPath);
  const afterProduction = peer.readMember(productionPath);
  assert.equal(Buffer.from(afterProduction.copyBytes()).toString(),
    replaceProductionToken(Buffer.from(beforeProduction.copyBytes()).toString()));
  expectedManifest.documents.find(({ path }) => path === productionPath).sha256 = (await afterProduction.identify()).sha256;
  assert.deepEqual(decode(peer.readMember("manifest.json")), expectedManifest);
}

async function packageViewer(seed, winner) {
  const original = await openProject(seed.copyBytes(), limits);
  const originalManifest = decode(original.readMember("manifest.json"));
  const waves = new Map(originalManifest.assets.map(({ path }) => [path, original.readMember(path).copyBytes()]));
  const peer = replaceOverdub ? await openProject(winner.copyBytes(), limits) : original;
  const peerAssets = decode(peer.readMember("manifest.json")).assets;
  const peerOverdubDigest = peerAssets.find(({ path }) => path === overdubPath)?.sha256;
  const peerOverdub = replaceOverdub ? peer.readMember(overdubPath).copyBytes() : null;
  return async artifact => {
    const reopened = await openProject(artifact.copyBytes(), limits);
    const manifest = decode(reopened.readMember("manifest.json"));
    const production = reopened.readMember("mix/routing.json");
    const [scoreSha, productionSha] = await Promise.all([
      reopened.score.original.identify(), production.identify(),
    ]);
    const matchesPeer = replaceOverdub && manifest.assets.find(({ path }) => path === overdubPath)?.sha256 === peerOverdubDigest;
    const selectedAssets = matchesPeer ? peerAssets : originalManifest.assets;
    assert.deepEqual(manifest.assets, selectedAssets);
    for (const [path, bytes] of waves) {
      const expected = path === overdubPath && matchesPeer ? peerOverdub : bytes;
      assert.deepEqual(reopened.readMember(path).copyBytes(), expected);
    }
    assert.deepEqual(manifest.bindings, originalManifest.bindings);
    assert.equal(manifest.score.sha256, scoreSha.sha256);
    assert.equal(decode(production).score.sha256, scoreSha.sha256);
    assert.equal(manifest.documents[0].sha256, productionSha.sha256);
    const routing = reopened.productionRouting;
    assert.equal(routing.cycleStatus, "not-detected");
    assert.deepEqual(routing.issues, []);
    const routes = routing.edges.map(edge => [edge.kind, edge.sourceChannelId, edge.targetChannelId, edge.enabled]);
    const expectedRoutes = [["output", "flute-channel", "master", true]];
    if (reviewed) expectedRoutes.push(["output", "recording", "master", true]);
    if (multiple) expectedRoutes.push(["output", "overdub", "master", true]);
    assert.deepEqual(routes, expectedRoutes);
    const score = checkedCore(reopened.score.original);
    const view = tempoView(score, manifest.title);
    if (reviewed) {
      const recordings = await inspectRecordingTimings(reopened, "mix/routing.json");
      assert.equal(recordings.length, multiple ? 2 : 1);
      if (multiple) return { ...view, recordings };
      const [{ region, timing }] = recordings;
      return { ...view, recording: timing, wavSha256: region.wavSha256 };
    }
    const audio = await reopened.resolveResource(reopened.scorePath, "coreResource", "raw-audio");
    assert.deepEqual(audio.copyBytes(), waves.get("audio/source.wav"));
    const wavSha = await audio.identify();
    return { ...view,
      scoreSha256: scoreSha.sha256, productionSha256: productionSha.sha256, wavSha256: wavSha.sha256, routes };
  };
}

function sortedRecord(value) {
  if (Array.isArray(value)) return value.map(sortedRecord);
  if (value !== null && typeof value === "object") {
    return Object.fromEntries(Object.keys(value).sort().map(key => [key, sortedRecord(value[key])]));
  }
  return value;
}

async function verifyReviewedInputs(proposals, seed, winner, inspectView) {
  const [sourceXml, decisions] = await Promise.all([
    readFile(join(directory, "tempo-source.musicxml")),
    readFile(join(directory, "reviewed-decisions.json"), "utf8").then(JSON.parse),
  ]);
  const sourceIdentity = await ByteSequence.capture(sourceXml, limit).identify();
  for (const [name, base] of [["before-conflict", seed], ["after-conflict", winner]]) {
    const { review, acceptance } = decisions[name];
    const { reviewSha256, ...payload } = review;
    const candidate = proposals.get(name).output;
    const [baseView, outputView, project, calculated] = await Promise.all([
      inspectView(base), inspectView(candidate), openProject(base.copyBytes(), limits),
      encode(sortedRecord(payload)).identify(),
    ]);
    assert.equal(calculated.sha256, reviewSha256);
    assert.equal(review.packageSha256, proposals.get(name).base.sha256);
    assert.equal(review.baseSha256, (await project.score.original.identify()).sha256);
    assert.equal(review.sourceSha256, sourceIdentity.sha256);
    assert.equal(review.tempo.beforeQuarterBpm, fraction(BigInt(baseView.tempoChanges[0].bpm * 1000), 1000n));
    assert.equal(review.tempo.afterQuarterBpm, fraction(BigInt(outputView.tempoChanges[0].bpm * 1000), 1000n));
    if (multiple) {
      assert.deepEqual(baseView.recordings, review.recordings.map(({ region, before }) => ({ region, timing: before })));
      assert.deepEqual(outputView.recordings, review.recordings.map(({ region, after }) => ({ region, timing: after })));
    } else {
      const edited = await openProject(candidate.copyBytes(), limits);
      for (const archive of [project, edited]) {
        const [{ region }] = await inspectRecordingTimings(archive, "mix/routing.json");
        const { channelId, ...singleRegion } = region;
        assert.deepEqual(review.region, singleRegion);
      }
      assert.deepEqual(review.before, baseView.recording);
      assert.deepEqual(review.after, outputView.recording);
    }
    const audio = multiple
      ? { recordingWavSha256: review.recordings.map(({ region }) => region.wavSha256) }
      : { wavSha256: review.region.wavSha256 };
    assert.deepEqual(acceptance, {
      kind: multiple ? "OSTF-Native-Recordings-Tempo-Review-Acceptance" : "OSTF-Native-Region-Tempo-Review-Acceptance",
      version: "1", decision: "accept-reviewed-timing",
      packageSha256: review.packageSha256, baseSha256: review.baseSha256, sourceSha256: review.sourceSha256,
      ...audio, reviewSha256,
    });
  }
  assert.notEqual(decisions["before-conflict"].acceptance.reviewSha256, decisions["after-conflict"].acceptance.reviewSha256);
}

async function verifyPythonReceipts(winner, staleCandidate, freshCandidate) {
  const database = new SqliteEfficientCheckpointStorage(join(directory, "reviewed.sqlite"), limit);
  try {
    for (const [label, previous, revision, artifact] of [
      ["peer-title", "1", "2", winner], ["import", "2", "3", freshCandidate],
      ["undo", "3", "4", winner], ["redo", "4", "5", freshCandidate],
    ]) {
      assert.deepEqual(await database.readSaveReceipt(key, previous, artifact, label), { state: "saved", revision });
    }
    assert.equal(await database.readSaveReceipt(key, "1", staleCandidate, "losing-import"), undefined);
    assert.deepEqual((await database.read(key)).bytes.copyBytes(), freshCandidate.copyBytes());
  } finally {
    database.close();
  }
}

async function readScore(name) {
  return ByteSequence.capture(await readFile(join(directory, name + (packaged ? ".ostfp" : ".ostf"))), limit);
}

async function checkSave() {
  const [seed, expectedWinner, staleCandidate, freshCandidate] = await Promise.all(
    ["seed", "winner", "stale", "fresh"].map(readScore),
  );
  const winner = replaceOverdub || moveOverdub ? expectedWinner : packaged
    ? (await replaceCandidatePackageTitleAndReissueEvidence(seed.copyBytes(), limits, title, {}, limit)).output
    : await replaceCandidateCoreTitle(seed.copyBytes(), await seed.identify(), title, limit);
  assert.deepEqual(winner.copyBytes(), expectedWinner.copyBytes());
  if (packaged) {
    const original = await openProject(seed.copyBytes(), limits);
    const updated = await openProject(winner.copyBytes(), limits);
    assert.deepEqual(original.score.original.copyBytes(), updated.score.original.copyBytes());
    if (replaceOverdub) await verifyPeerOverdub(original, updated);
    if (moveOverdub) {
      await verifyPeerProduction(original, updated, decode(original.readMember("manifest.json")),
        production => production.replace('"startTick": 1440', '"startTick": 720'));
    }
  }
  const inspectView = packaged ? await packageViewer(seed, winner) : artifact => tempoView(checkedCore(artifact));
  const views = new WeakMap();
  async function prepare(artifact) {
    views.set(artifact, new Map([["tempo", encode(await inspectView(artifact))]]));
    return artifact;
  }
  await Promise.all([seed, winner, staleCandidate, freshCandidate].map(prepare));
  const proposals = new Map([
    ["before-conflict", { base: await seed.identify(), output: staleCandidate }],
    ["after-conflict", { base: await winner.identify(), output: freshCandidate }],
  ]);
  if (reviewed) {
    await verifyReviewedInputs(proposals, seed, winner, inspectView);
    await verifyPythonReceipts(winner, staleCandidate, freshCandidate);
  }

  const database = join(directory, "javascript.sqlite");
  const writer = new SqliteEfficientCheckpointStorage(database, limit);
  const peer = new SqliteEfficientCheckpointStorage(database, limit);
  const trace = [];
  let session;
  try {
    let storageRevision = (await writer.replace(key, undefined, seed, "seed")).revision;
    let saveId;
    let competing = true;
    session = new ExternalOstfSession(key, seed, artifact => views.get(artifact), async (previous, output) => {
      const current = await writer.read(key);
      if (current?.revision !== storageRevision || !Buffer.from(current.bytes.copyBytes()).equals(previous.copyBytes())) {
        return false;
      }
      if (competing) {
        assert.equal((await peer.replace(key, storageRevision, winner, "peer-title")).state, "saved");
        competing = false;
      }
      return (await writer.replace(key, storageRevision, output, saveId)).state === "saved";
    });
    const editor = session.join("tempo", new Map([[operation, async (artifact, payload) => {
      const proposal = proposals.get(decode(payload));
      if (proposal === undefined) throw new SdkError("SDK.INVALID_ARGUMENT", "Unknown staged candidate.");
      const actual = await artifact.identify();
      if (actual.byteLength !== proposal.base.byteLength || actual.sha256 !== proposal.base.sha256) {
        throw new SdkError("SDK.STALE_ARTIFACT", "Candidate belongs to another artifact revision.");
      }
      return proposal.output;
    }]]));
    const reader = session.join("tempo");
    const apply = (revision, id, payload) => session.apply(editor.subscriptionId, revision, id, operation, encode(payload));

    async function save(label, expected, previousProjectRevision) {
      const revision = session.revision;
      saveId = label;
      assert.equal(await session.save(), revision);
      assert.equal(session.revision, revision);
      assert.equal(session.notice(reader.subscriptionId, revision), undefined);
      const stored = await peer.read(key);
      assert.deepEqual(stored.bytes.copyBytes(), expected.copyBytes());
      assert.equal(Number(stored.revision), Number(storageRevision) + 1);
      const receipt = await peer.readSaveReceipt(key, storageRevision, expected, label);
      assert.deepEqual(receipt, { state: "saved", revision: stored.revision });
      storageRevision = stored.revision;
      const view = session.read(reader.subscriptionId, revision).view;
      assert.equal(session.notice(reader.subscriptionId, previousProjectRevision).projectRevision, revision);
      assert.deepEqual(decode(view), await inspectView(stored.bytes));
      trace.push({ step: label, projectRevision: revision, storageRevision,
        sha256: (await stored.bytes.identify()).sha256, ...decode(view) });
    }

    const startingRevision = session.revision;
    await apply(startingRevision, "first-import", "before-conflict");
    saveId = "losing-import";
    const working = session.exportSnapshot();
    await assert.rejects(() => session.save(), stale);
    assert.equal(await peer.readSaveReceipt(key, storageRevision, staleCandidate, saveId), undefined);
    const storedWinner = await peer.read(key);
    assert.deepEqual(storedWinner.bytes.copyBytes(), winner.copyBytes());
    assert.deepEqual(session.exportSnapshot(), working);
    assert.equal(session.savedRevision, startingRevision);
    assert.equal(session.notice(reader.subscriptionId, working.revision), undefined);
    trace.push({ step: "competing-save", result: "rejected", storageRevision: storedWinner.revision });

    const reloaded = session.discardAndReloadSaved(session.revision, await prepare(storedWinner.bytes));
    storageRevision = storedWinner.revision;
    await assert.rejects(() => apply(startingRevision, "old-revision", "before-conflict"), stale);
    await assert.rejects(() => apply(reloaded, "old-digest", "before-conflict"), stale);
    assert.deepEqual(session.exportSnapshot().artifact.copyBytes(), winner.copyBytes());
    assert.equal(session.notice(reader.subscriptionId, reloaded), undefined);
    await apply(reloaded, "fresh-import", "after-conflict");
    await save("import", freshCandidate, reloaded);
    const importedRevision = session.revision;
    session.undo();
    await save("undo", winner, importedRevision);
    await assert.rejects(() => apply(reloaded, "old-after-undo", "after-conflict"), stale);
    const undoneRevision = session.revision;
    session.redo();
    await save("redo", freshCandidate, undoneRevision);
  } finally {
    session?.close();
    peer.close();
    writer.close();
  }
  return trace;
}

console.log(JSON.stringify(await checkSave()));
