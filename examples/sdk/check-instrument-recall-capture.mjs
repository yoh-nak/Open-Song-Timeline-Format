// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { open } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const limits = { maxArchiveBytes: 16384, maxExpandedBytes: 16384, maxMembers: 5 };
const assetId = "required-preset";
const eventScope = "same-channel-midi1-overlap";
const sampleRateHz = 48000;
const channels = 2;
const bytesPerFrame = channels * 4;
const sha256Pattern = /^[0-9a-f]{64}$/;
const digest = bytes => createHash("sha256").update(bytes).digest("hex");

async function readArtifact(directory, name, limit) {
  const file = await open(join(directory, name));
  try {
    const stat = await file.stat();
    if (!stat.isFile() || stat.size > limit) throw new Error(`Invalid capture file size: ${name}`);
    const bytes = Buffer.alloc(stat.size + 1);
    let offset = 0;
    while (offset < bytes.length) {
      const { bytesRead } = await file.read(bytes, offset, bytes.length - offset);
      if (bytesRead === 0) break;
      offset += bytesRead;
    }
    if (offset !== stat.size) throw new Error(`Capture file length changed: ${name}`);
    return bytes.subarray(0, offset);
  } finally {
    await file.close();
  }
}

function floatStereoPcm(wave) {
  assert.ok(wave.length >= 12, "Expected a RIFF header");
  assert.equal(wave.toString("ascii", 0, 4), "RIFF");
  assert.equal(wave.readUInt32LE(4) + 8, wave.length);
  assert.equal(wave.toString("ascii", 8, 12), "WAVE");
  let fmt;
  let pcm;
  let offset = 12;
  while (offset + 8 <= wave.length) {
    const chunk = wave.toString("ascii", offset, offset + 4);
    const size = wave.readUInt32LE(offset + 4);
    const start = offset + 8;
    const end = start + size;
    assert.ok(end + (size & 1) <= wave.length, "Truncated WAV chunk");
    if (chunk === "fmt ") {
      assert.equal(fmt, undefined, "Duplicate WAV format");
      fmt = wave.subarray(start, end);
    } else if (chunk === "data") {
      assert.equal(pcm, undefined, "Duplicate WAV data");
      pcm = wave.subarray(start, end);
    }
    offset = end + (size & 1);
  }
  assert.equal(offset, wave.length);
  assert.ok(fmt && fmt.length >= 16 && pcm?.length && pcm.length % bytesPerFrame === 0);
  const format = fmt.readUInt16LE(0);
  if (format === 0xfffe) {
    assert.equal(fmt.length, 40);
    assert.equal(fmt.subarray(24).toString("hex"), "0300000000001000800000aa00389b71");
  } else {
    assert.equal(format, 3, "Expected Float32 PCM");
  }
  assert.equal(fmt.readUInt16LE(2), channels);
  assert.equal(fmt.readUInt32LE(4), sampleRateHz);
  assert.equal(fmt.readUInt32LE(8), sampleRateHz * bytesPerFrame);
  assert.equal(fmt.readUInt16LE(12), bytesPerFrame);
  assert.equal(fmt.readUInt16LE(14), 32);
  return pcm;
}

async function checkHost(directory, role, host, preset) {
  assert.ok(typeof host.name === "string" && host.name.trim(), `Invalid name for ${role}`);
  for (const field of ["hostExecutableSha256", "instrumentExecutableSha256", "savedProjectSha256",
    "reopenedProjectSha256", "controlStateSha256"]) {
    assert.ok(typeof host[field] === "string" && sha256Pattern.test(host[field]), `Invalid ${role}.${field}`);
  }
  for (const phase of ["saved", "reopened"]) {
    const project = await readArtifact(directory, `${role}/${phase}-project`, 8_000_000);
    const state = await readArtifact(directory, `${role}/${phase}-state.bin`, 4096);
    assert.equal(digest(project), host[`${phase}ProjectSha256`], `Unreviewed ${role} ${phase} project`);
    assert.deepEqual(state, preset, `${role} ${phase} state differs from the approved preset`);
  }
  const controlState = await readArtifact(directory, `${role}/control-state.bin`, 4096);
  assert.ok(controlState.length && !controlState.equals(preset), "Expected a different control preset");
  assert.equal(digest(controlState), host.controlStateSha256);
  const recalled = floatStereoPcm(await readArtifact(directory, `${role}/recalled.wav`, 2_000_000));
  const reopened = floatStereoPcm(await readArtifact(directory, `${role}/reopened.wav`, 2_000_000));
  const control = floatStereoPcm(await readArtifact(directory, `${role}/control.wav`, 2_000_000));
  assert.deepEqual(recalled, reopened, `${role} changed its PCM after reopening`);
  assert.equal(control.length, recalled.length);
  assert.notDeepEqual(control, recalled, `${role} control preset produced the same PCM`);
  for (const pcm of [recalled, control]) {
    for (let offset = 0; offset < pcm.length; offset += 4) {
      assert.ok(Number.isFinite(pcm.readFloatLE(offset)), "Expected finite Float32 samples");
    }
  }
  return {
    receivedPcm: recalled,
    result: {
      name: host.name,
      hostExecutableSha256: host.hostExecutableSha256,
      savedProjectSha256: host.savedProjectSha256,
      reopenedProjectSha256: host.reopenedProjectSha256,
      frameCount: recalled.length / bytesPerFrame,
      recalledPcmSha256: digest(recalled),
      reopenedPcmSha256: digest(reopened),
      controlPcmSha256: digest(control),
    },
  };
}

function comparePcm(first, second) {
  assert.equal(first.length, second.length, "Hosts exported different frame counts");
  let firstDifferentFrame = null;
  let maxAbsoluteError = 0;
  for (let offset = 0; offset < first.length; offset += 4) {
    if (firstDifferentFrame === null && first.readUInt32LE(offset) !== second.readUInt32LE(offset)) {
      firstDifferentFrame = Math.floor(offset / bytesPerFrame);
    }
    maxAbsoluteError = Math.max(maxAbsoluteError, Math.abs(first.readFloatLE(offset) - second.readFloatLE(offset)));
  }
  return { pcmEqual: firstDifferentFrame === null, firstDifferentFrame, maxAbsoluteError };
}

async function verifyCapture(directory, reviewedSha256, sdk) {
  const archive = await readArtifact(directory, "source.ostfp", limits.maxArchiveBytes);
  const archiveIdentity = await sdk.identifyBytes(archive, limits.maxArchiveBytes);
  const header = { sdkVersion: sdk.SDK_VERSION, scope: "independent-native-state-offline-reopen", archiveIdentity };
  if (archiveIdentity.sha256 !== reviewedSha256) {
    return {
      ...header, status: "refused",
      diagnostic: {
        code: "SDK.STALE_ARTIFACT", pointer: "/originalIdentity/sha256",
        cause: "The OSTFP differs from the reviewed archive.",
      },
    };
  }
  let preset;
  try {
    preset = await readArtifact(directory, "preset.bin", 4096);
  } catch (error) {
    if (error.code !== "ENOENT") throw error;
  }
  const assets = preset === undefined ? undefined : new Map([[assetId, preset]]);
  const opening = await sdk.preflightEditionOstfp(archive, limits, assets);
  if (opening.operations.read.status !== "ready") {
    return { ...header, status: "refused", diagnostic: opening.findings[0] };
  }
  const capture = JSON.parse(await readArtifact(directory, "capture.json", 65536));
  assert.equal(capture.eventScope, eventScope);
  assert.ok(typeof capture.instrumentId === "string" && capture.instrumentId.trim());
  const project = await sdk.inspectEditionOstfp(archive, limits, assets);
  assert.deepEqual(Buffer.from(project.original.copyBytes()), archive);
  assert.deepEqual(project.unresolvedExternalAssetIds, []);
  const inventory = await sdk.inspectOstfpHostInventory(project);
  const declared = inventory.externalAssets.find(row => row.id === assetId);
  assert.equal(declared?.purpose, "pluginPreset");
  assert.equal(declared.onMissing, "fail");
  const slots = project.inspectProductionDeviceChain("lead-channel");
  assert.equal(slots.length, 1);
  const [slot] = slots;
  assert.deepEqual([slot.role, slot.plugin.format, slot.plugin.pluginId, slot.state.status],
    ["instrument", "clap", capture.instrumentId, "bound"]);
  const authorized = await sdk.inspectSuppliedOstfpExternalAsset(project, assetId, preset, 4096);
  if (!Buffer.from(slot.stateBytes.copyBytes()).equals(preset)) {
    return {
      ...header, status: "refused",
      diagnostic: {
        code: "REFERENCE.EXTERNAL_PRESET_STATE_DIFFERS", targetId: assetId,
        cause: "The authorized preset differs from the instrument's saved state.",
      },
    };
  }
  const primary = await checkHost(directory, "primary", capture.primary, preset);
  const peer = await checkHost(directory, "peer", capture.peer, preset);
  assert.notEqual(primary.result.name, peer.result.name);
  assert.notEqual(primary.result.hostExecutableSha256, peer.result.hostExecutableSha256);
  assert.equal(capture.primary.instrumentExecutableSha256, capture.peer.instrumentExecutableSha256);
  return {
    ...header,
    status: "verified-save-reopen",
    eventScope,
    instrumentId: capture.instrumentId,
    suppliedPreset: authorized.identity,
    hosts: { primary: primary.result, peer: peer.result },
    betweenHosts: comparePcm(primary.receivedPcm, peer.receivedPcm),
  };
}

const [directory, flag, reviewedSha256, ...extra] = process.argv.slice(2);
if (!directory || flag !== "--archive-sha256" || !sha256Pattern.test(reviewedSha256 ?? "") || extra.length) {
  throw new Error("Usage: node check-instrument-recall-capture.mjs EVIDENCE --archive-sha256 REVIEWED_SHA256");
}
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdk = await import(installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url));
const result = await verifyCapture(resolve(directory), reviewedSha256, sdk);
console.log(JSON.stringify(result, null, 2));
if (result.status === "refused") process.exitCode = 1;
