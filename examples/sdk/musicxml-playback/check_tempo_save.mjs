// Verify the Python-staged candidates through the JavaScript host and SQLite writer.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import {
  ByteSequence, ExternalOstfSession, SdkError, inspectNativeCoreCandidate,
  openProject, readCoreNoteWindow, replaceCandidateCoreTitle, replaceCandidatePackageTitleAndReissueEvidence,
} from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const limit = 8 * 1024 * 1024;
const key = "tempo-import";
const operation = "import-opening-tempo";
const title = "Title saved by the other editor";
const directory = process.argv[2];
const packaged = process.argv[3] === "--ostfp";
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

async function packageViewer(seed) {
  const original = await openProject(seed.copyBytes(), limits);
  const originalManifest = decode(original.readMember("manifest.json"));
  const wave = original.readMember("audio/source.wav").copyBytes();
  return async artifact => {
    const reopened = await openProject(artifact.copyBytes(), limits);
    const manifest = decode(reopened.readMember("manifest.json"));
    const production = reopened.readMember("mix/routing.json");
    const audio = await reopened.resolveResource(reopened.scorePath, "coreResource", "raw-audio");
    const [scoreSha, productionSha, wavSha] = await Promise.all([
      reopened.score.original.identify(), production.identify(), audio.identify(),
    ]);
    assert.deepEqual(audio.copyBytes(), wave);
    assert.deepEqual(manifest.assets, originalManifest.assets);
    assert.deepEqual(manifest.bindings, originalManifest.bindings);
    assert.equal(manifest.score.sha256, scoreSha.sha256);
    assert.equal(decode(production).score.sha256, scoreSha.sha256);
    assert.equal(manifest.documents[0].sha256, productionSha.sha256);
    const routing = reopened.productionRouting;
    assert.equal(routing.cycleStatus, "not-detected");
    assert.deepEqual(routing.issues, []);
    const routes = routing.edges.map(edge => [edge.kind, edge.sourceChannelId, edge.targetChannelId, edge.enabled]);
    assert.deepEqual(routes, [["output", "flute-channel", "master", true]]);
    return { ...tempoView(checkedCore(reopened.score.original), manifest.title),
      scoreSha256: scoreSha.sha256, productionSha256: productionSha.sha256, wavSha256: wavSha.sha256, routes };
  };
}

async function readScore(name) {
  return ByteSequence.capture(await readFile(join(directory, name + (packaged ? ".ostfp" : ".ostf"))), limit);
}

async function checkSave() {
  const [seed, expectedWinner, staleCandidate, freshCandidate] = await Promise.all(
    ["seed", "winner", "stale", "fresh"].map(readScore),
  );
  const winner = packaged
    ? (await replaceCandidatePackageTitleAndReissueEvidence(seed.copyBytes(), limits, title, {}, limit)).output
    : await replaceCandidateCoreTitle(seed.copyBytes(), await seed.identify(), title, limit);
  assert.deepEqual(winner.copyBytes(), expectedWinner.copyBytes());
  if (packaged) {
    const original = await openProject(seed.copyBytes(), limits);
    const updated = await openProject(winner.copyBytes(), limits);
    assert.deepEqual(original.score.original.copyBytes(), updated.score.original.copyBytes());
  }
  const inspectView = packaged ? await packageViewer(seed) : artifact => tempoView(checkedCore(artifact));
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
