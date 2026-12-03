// Verify the Python-staged candidates through the JavaScript host and SQLite writer.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import {
  ByteSequence, ExternalOstfSession, SdkError, inspectNativeCoreCandidate,
  openProject, readCoreNoteWindow, replaceCandidateCoreTitle, replaceCandidatePackageTitleAndReissueEvidence,
} from "../../../sdk/typescript/dist/index.js";
import { scopedDecimalReader } from "../../../sdk/typescript/dist/json.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const limit = 8 * 1024 * 1024;
const key = "tempo-import";
const operation = "import-opening-tempo";
const title = "Title saved by the other editor";
const directory = process.argv[2];
const reviewed = process.argv[3] === "--reviewed-ostfp";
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

function fraction(numerator, denominator) {
  let a = numerator, b = denominator;
  while (b !== 0n) [a, b] = [b, a % b];
  const n = numerator / a, d = denominator / a;
  return d === 1n ? String(n) : n + "/" + d;
}

function secondsAt(tick, score, readRatio) {
  const changes = score.timeline.tempoChanges;
  let numerator = 0n, denominator = 1n;
  assert.equal(changes[0].at, 0);
  for (const [index, change] of changes.entries()) {
    if (change.at >= tick) break;
    const end = Math.min(changes[index + 1]?.at ?? tick, tick);
    const [bpmNumerator, bpmDenominator] = readRatio(["timeline", "tempoChanges", index, "bpm"]);
    const spanNumerator = 60n * BigInt(end - change.at) * bpmDenominator;
    const spanDenominator = BigInt(score.ppq) * bpmNumerator;
    numerator = numerator * spanDenominator + spanNumerator * denominator;
    denominator *= spanDenominator;
  }
  return [numerator, denominator];
}

function recordingTiming(project, production) {
  const [region] = production.audioRegions;
  const [asset] = production.assets;
  const endTick = region.startTick + region.durationTicks;
  const [slice] = project.inspectAudioVisit("soundcheck", "first-visit", 1000).slices;
  const { phase } = slice;
  assert.equal(phase.mode, "native");
  assert.equal(phase.status, "integrated");
  assert.equal(slice.startTick, region.startTick);
  assert.equal(slice.endTick, endTick);
  assert.equal(phase.sourceStartFrame, region.sourceStartFrame);
  assert.equal(phase.sourceFrameCount, region.sourceFrameCount);
  assert.deepEqual(phase.start, { numerator: String(region.sourceStartFrame), denominator: "1" });
  const { value: score, ratio } = scopedDecimalReader(project.score.original.copyBytes());
  const [startN, startD] = secondsAt(region.startTick, score, ratio);
  const [endN, endD] = secondsAt(endTick, score, ratio);
  const frameDen = BigInt(phase.end.denominator);
  const firstFrame = BigInt(phase.start.numerator) * frameDen;
  const idealFrames = BigInt(phase.end.numerator) - firstFrame;
  const window = BigInt(region.sourceFrameCount) * frameDen;
  const available = idealFrames < window ? idealFrames : window;
  const secondsDen = frameDen * BigInt(asset.sampleRateHz);
  assert.equal(fraction(idealFrames, secondsDen), fraction(endN * startD - startN * endD, endD * startD));
  return {
    startSeconds: fraction(startN, startD),
    endSeconds: fraction(endN, endD),
    sourceEndFrame: fraction(firstFrame + available, frameDen),
    sourceDurationSeconds: fraction(available, secondsDen),
    silentTailSeconds: fraction(idealFrames - available, secondsDen),
  };
}

async function packageViewer(seed) {
  const original = await openProject(seed.copyBytes(), limits);
  const originalManifest = decode(original.readMember("manifest.json"));
  const wave = original.readMember("audio/source.wav").copyBytes();
  return async artifact => {
    const reopened = await openProject(artifact.copyBytes(), limits);
    const manifest = decode(reopened.readMember("manifest.json"));
    const production = reopened.readMember("mix/routing.json");
    const audio = reviewed
      ? await reopened.resolveResource("mix/routing.json", "productionAsset", "recorded-audio")
      : await reopened.resolveResource(reopened.scorePath, "coreResource", "raw-audio");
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
    const expectedRoutes = [["output", "flute-channel", "master", true]];
    if (reviewed) expectedRoutes.push(["output", "recording", "master", true]);
    assert.deepEqual(routes, expectedRoutes);
    const score = checkedCore(reopened.score.original);
    const view = tempoView(score, manifest.title);
    if (reviewed) return { ...view, recording: recordingTiming(reopened, decode(production)), wavSha256: wavSha.sha256 };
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
    const [baseView, outputView, project, edited, calculated] = await Promise.all([
      inspectView(base), inspectView(candidate), openProject(base.copyBytes(), limits), openProject(candidate.copyBytes(), limits),
      encode(sortedRecord(payload)).identify(),
    ]);
    assert.equal(calculated.sha256, reviewSha256);
    assert.equal(review.packageSha256, proposals.get(name).base.sha256);
    assert.equal(review.baseSha256, (await project.score.original.identify()).sha256);
    assert.equal(review.sourceSha256, sourceIdentity.sha256);
    for (const archive of [project, edited]) {
      const production = decode(archive.readMember("mix/routing.json"));
      const [region] = production.audioRegions;
      assert.deepEqual(review.region, {
        id: region.id, sourceTicks: [region.startTick, region.startTick + region.durationTicks],
        sourceWindow: [region.sourceStartFrame, region.sourceStartFrame + region.sourceFrameCount],
        sampleRateHz: production.assets[0].sampleRateHz, wavSha256: baseView.wavSha256,
      });
    }
    assert.equal(review.tempo.beforeQuarterBpm, fraction(BigInt(baseView.tempoChanges[0].bpm * 1000), 1000n));
    assert.equal(review.tempo.afterQuarterBpm, fraction(BigInt(outputView.tempoChanges[0].bpm * 1000), 1000n));
    assert.deepEqual(review.before, baseView.recording);
    assert.deepEqual(review.after, outputView.recording);
    assert.deepEqual(acceptance, {
      kind: "OSTF-Native-Region-Tempo-Review-Acceptance", version: "1", decision: "accept-reviewed-timing",
      packageSha256: review.packageSha256, baseSha256: review.baseSha256, sourceSha256: review.sourceSha256,
      wavSha256: review.region.wavSha256, reviewSha256,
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
