// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { open } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
import { parseArgs } from "node:util";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdkEntry = installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url);
const sdk = await import(sdkEntry);
const limit = 262144;
const limits = { maxArchiveBytes: limit, maxExpandedBytes: limit, maxMembers: 8 };
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const frameCount = 10240;
const renderPath = "assets/track-freeze/mpe-measured.wav";

async function readBounded(path) {
  const file = await open(path, "r");
  try {
    const buffer = Buffer.alloc(limit + 1);
    let offset = 0;
    while (offset < buffer.length) {
      const { bytesRead } = await file.read(buffer, offset, buffer.length - offset);
      if (bytesRead === 0) return buffer.subarray(0, offset);
      offset += bytesRead;
    }
    throw new Error("Acceptance artifact exceeds its byte limit.");
  } finally {
    await file.close();
  }
}

async function verifyFreeze(linear, frozen, expectedHash) {
  if (digest(frozen) !== expectedHash) {
    throw new sdk.SdkError("SDK.STALE_ARTIFACT", "Frozen OSTFP differs from the authorized artifact.");
  }
  const inspection = await sdk.inspectDraftOstfpTrackFreezes(frozen, limits);
  assert.equal(inspection.records.length, 1);
  const [freeze] = inspection.records;
  const request = { channelId: "lead-channel", renderAssetId: "mpe-measured", endTick: frameCount,
    inputProjectSha256: digest(linear) };
  if (freeze.declaration.inputProjectSha256 !== request.inputProjectSha256) {
    throw new sdk.SdkError("SDK.STALE_ARTIFACT", "The live Score or Production inputs differ from the render source.");
  }
  for (const [key, value] of Object.entries(request)) assert.equal(freeze.declaration[key], value, key);
  assert.deepEqual(freeze.declaration.issues, []);
  assert.deepEqual(freeze.issues, []);
  assert.equal(freeze.observedFrameCount, frameCount);
  assert.equal(freeze.expectedFrameCount, frameCount);
  return request;
}

async function verifyStaging(linear, frozen, request, wav) {
  const staged = await sdk.stageDraftTrackFreeze(linear, limits, request, wav);
  if (!Buffer.from(staged.output.copyBytes()).equals(frozen)) {
    throw new sdk.SdkError("SDK.STALE_ARTIFACT", "Frozen contents differ from the staged snapshot.");
  }
}

function cropVerifiedPcm(wav, pcm, start, end) {
  assert.ok(pcm && pcm.channels === 2 && pcm.sampleRate === 48000 && pcm.frameCount === frameCount,
    "Expected the bound stereo audition clock and frame count.");
  const { dataOffset, alignment, channels, sampleRate, bits: bitsPerSample } = pcm;
  const samples = wav.subarray(dataOffset + start * alignment, dataOffset + end * alignment);
  const header = Buffer.alloc(44);
  header.write("RIFF");
  header.writeUInt32LE(header.length - 8 + samples.length, 4);
  header.write("WAVEfmt ", 8);
  header.writeUInt32LE(16, 16);
  header.writeUInt16LE(1, 20);
  header.writeUInt16LE(channels, 22);
  header.writeUInt32LE(sampleRate, 24);
  header.writeUInt32LE(sampleRate * alignment, 28);
  header.writeUInt16LE(alignment, 32);
  header.writeUInt16LE(bitsPerSample, 34);
  header.write("data", 36);
  header.writeUInt32LE(samples.length, 40);
  return { cropped: Buffer.concat([header, samples]), samples, channels, sampleRate, bitsPerSample };
}

async function receiveWindow(args) {
  const { positionals, values } = parseArgs({ args, allowPositionals: true, options: {
    "start-frame": { type: "string" }, "end-frame": { type: "string" },
  } });
  const [linearPath, frozenPath, expectedHash, outputPath] = positionals;
  assert.ok(positionals.length === 4 && /^[0-9a-f]{64}$/u.test(expectedHash),
    "Pass the linear OSTFP, frozen OSTFP, authorized frozen SHA-256 and output WAV.");
  const validFrame = value => /^-?\d+$/u.test(value) && Number.isSafeInteger(Number(value));
  const first = values["start-frame"], last = values["end-frame"];
  const start = Number(first), end = Number(last);
  assert.ok(validFrame(first) && validFrame(last) && 0 <= start && start < end && end <= frameCount,
    "Expected a nonempty half-open frame range inside the retained render.");
  const [linear, frozen] = await Promise.all([linearPath, frozenPath].map(readBounded));
  const request = await verifyFreeze(linear, frozen, expectedHash);
  const [{ openDraftTrackFreezeArchive }, { inspectPcmWave }] = await Promise.all([
    import(new URL("./package.js", sdkEntry)),
    import(new URL("./generation_exchange.js", sdkEntry)),
  ]);
  const project = await openDraftTrackFreezeArchive(frozen, limits);
  const asset = project.readMember(renderPath);
  const wav = Buffer.from(asset.copyBytes());
  await verifyStaging(linear, frozen, request, wav);
  const { cropped, samples, channels, sampleRate, bitsPerSample } = cropVerifiedPcm(wav, inspectPcmWave(asset), start, end);
  const file = await open(outputPath, "wx");
  try {
    await file.writeFile(cropped);
  } finally {
    await file.close();
  }
  return { status: "retained-audio-window", sdkVersion: sdk.SDK_VERSION,
    linearSha256: digest(linear), frozenSha256: expectedHash, sourceWaveSha256: digest(wav),
    waveSha256: digest(cropped), pcmSha256: digest(samples), sourceStartFrame: start, sourceEndFrameExclusive: end,
    frames: end - start, sampleRateHz: sampleRate, channels, bitsPerSample };
}

const args = process.argv.slice(2);
if (args[0] === "receive-window") {
  try {
    console.log(JSON.stringify(await receiveWindow(args.slice(1)), null, 2));
  } catch (error) {
    console.log(JSON.stringify({ status: "refused", code: error.diagnostic?.code ?? "REFERENCE.MPE_FREEZE_REFUSED",
      reason: error.message }));
    process.exitCode = 1;
  }
} else {
  const [linearPath, frozenPath, wavPath, expectedHash, unfrozenPath] = args;
  assert.ok(linearPath && frozenPath && wavPath && /^[0-9a-f]{64}$/u.test(expectedHash),
    "Pass the linear OSTFP, frozen OSTFP, recovered WAV and authorized frozen SHA-256.");
  const [linear, frozen, wav] = await Promise.all([linearPath, frozenPath, wavPath].map(readBounded));
  const request = await verifyFreeze(linear, frozen, expectedHash);
  await verifyStaging(linear, frozen, request, wav);
  let unfreezeSha256;
  if (unfrozenPath) {
    const [unfrozen, candidate] = await Promise.all([
      readBounded(unfrozenPath), sdk.stageDraftTrackUnfreeze(frozen, limits, request.channelId, expectedHash),
    ]);
    assert.deepEqual(Buffer.from(candidate.output.copyBytes()), unfrozen);
    const restored = await sdk.inspectDraftOstfpTrackFreezes(unfrozen, limits);
    assert.deepEqual(restored.records, []);
    unfreezeSha256 = digest(unfrozen);
  }
  console.log(JSON.stringify({ status: "matched", sdkVersion: sdk.SDK_VERSION, frozenSha256: digest(frozen),
    recoveredWaveSha256: digest(wav), frames: frameCount, unfreezeSha256 }, null, 2));
}
