// SPDX-License-Identifier: MIT
import { DatabaseSync } from "node:sqlite";
import { TextDecoder, parseArgs, isDeepStrictEqual } from "node:util";
import { asciiJson, captureAssets, diagnostic, digest, identity } from "./retained-delivery-wire.mjs";
import { sdkModule } from "./tools-editing/reference-sdk.mjs";

const { ByteSequence, preflightEditionOstfp } = await import(sdkModule("index.js"));
const { inspectPcmWave } = await import(sdkModule("generation_exchange.js"));
const maxPcmFrames = 96_000;
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 32 };
const proofPointer = "/project/playback/verifiedOpeningAssets";

function readCheckpoint(path) {
  let database;
  let row;
  try {
    database = new DatabaseSync(path, { readOnly: true });
    // Give concurrent commits the same short grace period as the Python reader.
    database.exec("PRAGMA busy_timeout = 5000");
    row = database.prepare("SELECT CASE WHEN typeof(revision) = 'integer' AND revision > 0 THEN CAST(revision AS TEXT) END AS revision, "
      + "typeof(data) AS storageType, CASE WHEN typeof(data) = 'blob' AND length(data) <= ? THEN data END AS data "
      + "FROM ostf_checkpoints WHERE namespace = ?")
      .get(8_000_000, "retained-playback");
  } catch (error) {
    const code = error.errcode & 0xff;
    if (code === 14) { // SQLITE_CANTOPEN
      throw diagnostic("SDK.UNRESOLVED_RESOURCE", "project", "/project", "The checkpoint database could not be opened.");
    }
    if ([1, 11, 26].includes(code)) { // SQLITE_ERROR, SQLITE_CORRUPT, SQLITE_NOTADB
      throw diagnostic("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a retained playback database.");
    }
    throw diagnostic("HANDOFF_CHECKPOINT_UNAVAILABLE", "project", "/project", "The checkpoint database could not be read.");
  } finally {
    database?.close();
  }
  if (row === undefined) {
    throw diagnostic("SDK.UNRESOLVED_RESOURCE", "project", "/project", "The retained playback checkpoint is absent.");
  }
  if (row.revision === null || row.storageType !== "blob") {
    throw diagnostic("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a saved revision and binary checkpoint.");
  }
  if (row.data === null) {
    throw diagnostic("SDK.RESOURCE_LIMIT", "project", "/project", "The checkpoint exceeds the reader's byte limit.");
  }
  return { checkpointRevision: row.revision, bytes: row.data };
}

function decodeCheckpoint(bytes) {
  let state;
  try {
    state = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(bytes));
  } catch {
    throw diagnostic("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a UTF-8 checkpoint object.");
  }
  if (typeof state?.projectId !== "string" || !state.projectId.length) {
    throw diagnostic("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a retained playback project ID.");
  }
  return state;
}

function snapshot(encoded, pointer) {
  if (typeof encoded !== "string" || encoded.length > 4 * Math.ceil(limits.maxArchiveBytes / 3)) {
    throw diagnostic("SDK.INVALID_STRUCTURE", "project", pointer, "Expected a bounded Base64 byte snapshot.");
  }
  const bytes = Buffer.from(encoded, "base64");
  if (bytes.length > limits.maxArchiveBytes || bytes.toString("base64") !== encoded) {
    throw diagnostic("SDK.INVALID_STRUCTURE", "project", pointer, "Expected exact Base64 snapshot bytes.");
  }
  return bytes;
}

function checkPlayback(playback, archiveIdentity) {
  const route = playback?.route;
  const targetId = route?.targetId ?? "project";
  const assessment = route?.reviewedDelivery;
  if (playback?.format !== "OSTF-RetainedPlaybackSelection-1" || !assessment ||
      digest(asciiJson(route)) !== playback.routeSha256) {
    throw diagnostic("SDK.INVALID_STRUCTURE", targetId, "/project/playback/reviewedDelivery",
      "Expected an intact versioned playback selection.");
  }
  if (!isDeepStrictEqual(archiveIdentity, assessment.archive)) {
    throw diagnostic("SDK.STALE_ARTIFACT", targetId, "/originalIdentity/sha256",
      "The saved playback review belongs to a different archive.");
  }
  const wav = snapshot(playback.wav, "/project/playback/wav");
  if (route.wavSha256 !== assessment.payload?.sha256 || !isDeepStrictEqual(identity(wav), assessment.payload)) {
    throw diagnostic("SDK.INVALID_STRUCTURE", targetId, "/project/playback/reviewedDelivery",
      "The selected WAV differs from the saved delivery.");
  }
  if (!Array.isArray(route.verifiedOpeningAssets) || route.verifiedOpeningAssets.length === 0) {
    throw diagnostic("HANDOFF_SOURCE_REVIEW_REQUIRED", targetId, proofPointer,
      "Review the playback route with verified external assets first.");
  }
  const wave = inspectPcmWave(ByteSequence.capture(wav, limits.maxArchiveBytes));
  if (wave?.bits !== 16 || wave.channels !== 1 || wave.sampleRate > 384_000 ||
      wave.frameCount < 1 || wave.frameCount > maxPcmFrames) {
    throw diagnostic("SDK.INVALID_STRUCTURE", targetId, "/project/playback/wav",
      "The saved audio is not complete mono PCM16.");
  }
  const range = route.targetFrameRange;
  if (!Array.isArray(range) || range.length !== 2 ||
      !range.every(frame => Number.isSafeInteger(frame) && frame >= 0) ||
      range[1] - range[0] !== wave.frameCount) {
    throw diagnostic("SDK.INVALID_STRUCTURE", targetId, "/project/playback/targetFrameRange",
      "The saved range must match the complete PCM frame count.");
  }
  const pcm = wav.subarray(wave.dataOffset, wave.dataOffset + wave.frameCount * wave.alignment);
  return { route, pcm, playbackAudio: { sampleRateHz: wave.sampleRate, frameCount: wave.frameCount,
    pcmIdentity: identity(pcm) } };
}

function requestedPcmWindow(window, rate) {
  if (window === undefined && rate === undefined) return undefined;
  const match = typeof window === "string" && /^([0-9]+):([0-9]+)$/.exec(window);
  const sampleRateHz = typeof rate === "string" && /^[0-9]+$/.test(rate) ? Number(rate) : NaN;
  if (!match || !Number.isSafeInteger(sampleRateHz) || sampleRateHz < 1 || sampleRateHz > 384_000) {
    throw diagnostic("SDK.INVALID_ARGUMENT", "timeline", "/timeline/frameRange",
      "Pass --pcm-window FIRST:COUNT with --sample-rate-hz HZ.");
  }
  const firstFrame = Number(match[1]), frameCount = Number(match[2]);
  const endFrame = firstFrame + frameCount;
  if (!Number.isSafeInteger(firstFrame) || !Number.isSafeInteger(frameCount) || !Number.isSafeInteger(endFrame)) {
    throw diagnostic("SDK.INVALID_ARGUMENT", "timeline", "/timeline/frameRange",
      "The window must use nonnegative safe-integer frame coordinates.");
  }
  if (frameCount > maxPcmFrames) {
    throw diagnostic("SDK.RESOURCE_LIMIT", "timeline", "/timeline/frameRange",
      "The render window exceeds the host limit.");
  }
  return { sampleRateHz, firstFrame, frameCount, endFrame };
}

function renderPcmWindow(window, range, pcm) {
  const { firstFrame, endFrame, frameCount, sampleRateHz } = window;
  const result = Buffer.alloc(frameCount * 2);
  const begin = Math.max(firstFrame, range[0]);
  const end = Math.min(endFrame, range[1]);
  if (begin < end) {
    pcm.copy(result, (begin - firstFrame) * 2, (begin - range[0]) * 2, (end - range[0]) * 2);
  }
  return { sampleRateHz, frameRange: [firstFrame, endFrame], pcmIdentity: identity(result),
    pcm16leBase64: result.toString("base64") };
}

async function main() {
  const { values, positionals } = parseArgs({ allowPositionals: true, options: {
    "external-asset": { type: "string", multiple: true },
    "expected-checkpoint-revision": { type: "string" },
    "expected-checkpoint-sha256": { type: "string" },
    "pcm-window": { type: "string" },
    "sample-rate-hz": { type: "string" },
  } });
  if (positionals.length !== 1) {
    throw diagnostic("HANDOFF_INVALID_ARGUMENT", "project", "/project",
      "Pass a checkpoint and each authorized asset as --external-asset ID=FILE.");
  }
  const window = requestedPcmWindow(values["pcm-window"], values["sample-rate-hz"]);
  const expectedCheckpointSha256 = values["expected-checkpoint-sha256"];
  const checkpointPointer = "/project/checkpointIdentity/sha256";
  if (expectedCheckpointSha256 !== undefined && !/^[a-f0-9]{64}$/.test(expectedCheckpointSha256)) {
    throw diagnostic("SDK.INVALID_ARGUMENT", "project", checkpointPointer, "Expected a lowercase SHA-256 digest.");
  }
  const { checkpointRevision, bytes } = readCheckpoint(positionals[0]);
  if (values["expected-checkpoint-revision"] !== undefined &&
      values["expected-checkpoint-revision"] !== checkpointRevision) {
    throw diagnostic("SDK.STALE_ARTIFACT", "project", "/project/revision",
      "The checkpoint changed since the previous assessment.");
  }
  const checkpointIdentity = identity(bytes);
  if (expectedCheckpointSha256 !== undefined && expectedCheckpointSha256 !== checkpointIdentity.sha256) {
    throw diagnostic("SDK.STALE_ARTIFACT", "project", checkpointPointer,
      "The saved checkpoint bytes differ from the previous assessment.");
  }
  const state = decodeCheckpoint(bytes);
  const source = snapshot(state.archive, "/project/archive");
  const archiveIdentity = identity(source);
  const { route, pcm, playbackAudio } = checkPlayback(state.playback, archiveIdentity);
  if (window && window.sampleRateHz !== playbackAudio.sampleRateHz) {
    throw diagnostic("HANDOFF_PLAYBACK_RATE_MISMATCH", route.targetId, "/timeline/sampleRateHz",
      "The playback window must use the saved audio sample rate.");
  }
  const supplied = await captureAssets(values["external-asset"] ?? []);
  const opening = await preflightEditionOstfp(source, limits, supplied, {
    expectedArchiveSha256: archiveIdentity.sha256,
  });
  if (opening.operations.preview.status === "blocked") {
    return { status: "refused", code: "HANDOFF_PREVIEW_BLOCKED", findings: opening.findings,
      previewAssessment: opening.operations.preview };
  }
  if (!isDeepStrictEqual(opening.verifiedExternalAssets, route.verifiedOpeningAssets)) {
    throw diagnostic("SDK.STALE_ARTIFACT", route.targetId, proofPointer,
      "The supplied asset identities differ from the saved playback review.");
  }
  const reviewed = { ...route.reviewedDelivery.externalAssets };
  let preset = route.reviewedDelivery.preset;
  for (const asset of opening.verifiedExternalAssets) {
    if (Object.hasOwn(reviewed, asset.id) && isDeepStrictEqual(asset.identity, reviewed[asset.id])) {
      delete reviewed[asset.id];
    } else if (!Object.hasOwn(reviewed, asset.id) && isDeepStrictEqual(asset.identity, preset)) {
      preset = null;
    } else {
      throw diagnostic("SDK.INVALID_STRUCTURE", route.targetId, proofPointer,
        "The saved asset proof does not match the reviewed delivery.");
    }
  }
  if (Object.keys(reviewed).length) {
    throw diagnostic("SDK.INVALID_STRUCTURE", route.targetId, proofPointer,
      "The saved asset proof omits a reviewed external input.");
  }
  return { checkpointRevision, checkpointIdentity, archiveIdentity, targetId: route.targetId, wavSha256: route.wavSha256,
    targetFrameRange: route.targetFrameRange, playbackAudio, previewAssessment: opening.operations.preview,
    verifiedExternalAssets: opening.verifiedExternalAssets,
    ...(window ? { pcmWindow: renderPcmWindow(window, route.targetFrameRange, pcm) } : {}) };
}

try {
  const result = await main();
  if (result.status === "refused") process.exitCode = 1;
  console.log(JSON.stringify(result));
} catch (error) {
  console.log(JSON.stringify({ status: "refused",
    code: error.targetId === undefined ? "HANDOFF_RECEIVE_REFUSED" : error.code,
    targetId: error.targetId ?? "project", pointer: error.pointer ?? "/project",
    cause: error.message }));
  process.exitCode = 1;
}
