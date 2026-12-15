// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { sdkModule } from "./reference-sdk.mjs";

const { SDK_VERSION, inspectEditionOstfp, replaceOstfpSidechainGain } = await import(sdkModule("index.js"));
const directory = process.argv[2];
assert.ok(directory, "Pass the directory produced by check_three_format_sidechain.py.");
const read = (...parts) => readFile(join(directory, ...parts));
const identify = bytes => ({ byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") });
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const gain = 20 * Math.log10(0.5);
const ports = { clap: ["clap-port.2", "clap-port.0"], vst3: ["vst3-input.1", "vst3-input.0"],
  au: ["au-input.1", "au-input.0"] };
const cases = { original: null, "vst3-edited": "vst3", "au-edited": "au", restored: null };
const report = JSON.parse(await read("report.json"));
assert.equal(report.format, "OSTF-Three-Format-Sidechain-1");
assert.equal(report.sdkVersion, SDK_VERSION);
assert.equal(report.sampleRateHz, 48_000);
const frames = 4;
assert.equal(report.frames, frames);
assert.deepEqual(Object.keys(report.cases).sort(), Object.keys(cases).sort());

const readProduction = project => JSON.parse(Buffer.from(project.readMember("production.json").copyBytes()));
const readManifest = project => JSON.parse(Buffer.from(project.readMember("manifest.json").copyBytes()));
const original = await read("original", "project.ostfp");
const baseline = await inspectEditionOstfp(original, limits);
const baseIdentity = await baseline.original.identify();
await assert.rejects(replaceOstfpSidechainGain(original, baseIdentity, limits, "vst3-key", "au-effect", gain),
  error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");

function readSamples(project, production, channelId, assetId, channels, scale = 1) {
  const regions = production.audioRegions.filter(region => region.channelId === channelId);
  assert.equal(regions.length, 1);
  const [region] = regions;
  assert.equal(region.sourceAssetId, assetId);
  assert.equal(region.sourceStartFrame, 0);
  assert.equal(region.sourceFrameCount, frames);
  const wave = Buffer.from(project.resolveResource("production.json", "productionAsset", assetId).copyBytes());
  assert.equal(wave.toString("ascii", 0, 4), "RIFF");
  assert.equal(wave.toString("ascii", 8, 16), "WAVEfmt ");
  assert.equal(wave.readUInt32LE(16), 16);
  assert.equal(wave.readUInt16LE(20), 1);
  assert.equal(wave.readUInt16LE(22), channels);
  assert.equal(wave.readUInt32LE(24), 48_000);
  assert.equal(wave.readUInt16LE(34), 16);
  assert.equal(wave.toString("ascii", 36, 40), "data");
  assert.equal(wave.readUInt32LE(40), frames * channels * 2);
  assert.equal(wave.length, 44 + frames * channels * 2);
  const pcm = Buffer.alloc(frames * channels * 4);
  for (let index = 0; index < frames * channels; index++) {
    pcm.writeFloatLE(wave.readInt16LE(44 + index * 2) / 32768 * scale, index * 4);
  }
  return pcm;
}

function verifyOutput(kind, out, dry, detector, state) {
  assert.equal(out.length, dry.length);
  const release = Math.exp(-1 / 2400);
  let envelope = 0;
  for (let frame = 0; frame < frames; frame++) {
    const peak = Math.abs(detector.readFloatLE(frame * 4));
    if (kind === "clap") {
      envelope = peak > envelope ? peak : release * envelope + (1 - release) * peak;
      const decibels = 20 * Math.log10(Math.max(envelope, 1e-20));
      const scale = 10 ** (-0.75 * Math.max(0, decibels + 18) / 20);
      for (let channel = 0; channel < 2; channel++) {
        const offset = (frame * 2 + channel) * 4;
        assert.ok(Math.abs(out.readFloatLE(offset) - dry.readFloatLE(offset) * scale) <= 1e-7);
      }
    } else {
      const offset = frame * 4;
      const attenuation = 1 - Math.min(1, peak);
      const sample = out.readFloatLE(offset);
      const drySample = dry.readFloatLE(offset);
      if (kind === "au") {
        assert.ok(sample === Math.fround(drySample * 0.5 * Math.fround(attenuation)));
      } else {
        assert.ok(Math.abs(sample - drySample * state.readDoubleLE(8) * attenuation) <= 3e-8);
      }
    }
  }
}

const captures = new Map();
for (const [phase, edited] of Object.entries(cases)) {
  const bytes = await read(phase, "project.ostfp");
  const project = await inspectEditionOstfp(bytes, limits);
  const witness = report.cases[phase];
  assert.deepEqual(identify(bytes), witness.archive);
  const production = readProduction(project);
  if (edited) {
    const expected = readProduction(baseline);
    expected.sidechainConnections.find(connection => connection.id === `${edited}-key`).gainDb = gain;
    assert.deepEqual(production, expected);
    const staged = await replaceOstfpSidechainGain(original, baseIdentity, limits, `${edited}-key`, `${edited}-effect`, gain);
    const stagedProject = await inspectEditionOstfp(staged.copyBytes(), limits);
    assert.deepEqual(production, readProduction(stagedProject));
    assert.deepEqual(readManifest(project), readManifest(stagedProject));
  } else {
    assert.deepEqual(bytes, original);
  }
  assert.deepEqual([...project.memberPaths].sort(), [...baseline.memberPaths].sort());
  for (const member of baseline.memberPaths) {
    if (member === "manifest.json" || member === "production.json") continue;
    assert.deepEqual(project.readMember(member).copyBytes(), baseline.readMember(member).copyBytes());
  }

  assert.deepEqual(Object.keys(witness.devices).sort(), Object.keys(ports).sort());
  for (const [kind, [portId, mainPort]] of Object.entries(ports)) {
    const row = witness.devices[kind];
    const [slot] = project.inspectProductionDeviceChain(kind);
    const [route] = project.inspectProductionSidechains(slot.deviceId);
    const port = { deviceId: slot.deviceId, format: kind, pluginId: slot.plugin.pluginId, portId, channels: 1 };
    assert.equal(slot.plugin.format, kind);
    assert.deepEqual(row.port, { device_id: port.deviceId, format: kind, plugin_id: port.pluginId,
      port_id: portId, channels: 1 });
    assert.equal(route.id, `${kind}-key`);
    assert.equal(route.id, row.routeId);
    assert.equal(route.sourceChannelId, "shared-key");
    assert.equal(route.targetChannelId, kind);
    assert.equal(route.tapPoint, "preFader");
    assert.equal(route.followMute, false);
    assert.equal(route.gainDb, edited === kind ? gain : 0);
    assert.equal(route.gainDb, row.gainDb);
    const candidates = [port, { ...port, portId: mainPort }, { ...port, channels: 2 },
      { ...port, format: kind === "clap" ? "vst3" : "clap" }];
    const outcomes = candidates.map(candidate => project.inspectNativeSidechainBinding(route.id, candidate));
    assert.deepEqual(outcomes, ["matched", "port-mismatch", "width-mismatch", "device-mismatch"]);
    assert.deepEqual(row.bindResults, outcomes);
    const state = Buffer.from(slot.stateBytes.copyBytes());
    assert.deepEqual(row.state, { format: kind, pluginId: port.pluginId, size: state.length,
      sha256: identify(state).sha256 });
    const dry = readSamples(project, production, kind, `${kind}-program`, kind === "clap" ? 2 : 1);
    const detector = readSamples(project, production, "shared-key", "reference-audio", 1, 10 ** (route.gainDb / 20));
    assert.deepEqual(row.programFloat32, identify(dry));
    assert.deepEqual(row.detectorFloat32, identify(detector));
    if (kind === "au") assert.ok(row.outputs.reference);
    for (const [type, digest] of Object.entries(row.outputs)) {
      assert.ok(type === "native" || (kind === "au" && type === "reference"));
      const out = await read(phase, `${kind}-${type}.f32le`);
      assert.deepEqual(identify(out), digest);
      verifyOutput(kind, out, dry, detector, state);
      captures.set(`${phase}/${kind}/${type}`, out);
    }
  }
}

const previousAu = await read("au-prior-capture.f32le");
assert.deepEqual(report.priorAuCapture, identify(previousAu));
const originalAu = captures.get("original/au/reference");
assert.equal(previousAu.length, originalAu.length);
for (let offset = 0; offset < originalAu.length; offset += 4) {
  assert.ok(previousAu.readFloatLE(offset) === originalAu.readFloatLE(offset));
}
for (const [kind, type] of [["clap", "native"], ["vst3", "native"], ["au", "reference"], ["au", "native"]]) {
  const expected = captures.get(`original/${kind}/${type}`);
  for (const [phase, edited] of Object.entries(cases)) {
    const actual = captures.get(`${phase}/${kind}/${type}`);
    if (expected && kind === edited) assert.notDeepEqual(actual, expected);
    else assert.deepEqual(actual, expected);
  }
}
console.log("Verified one detector, both scoped edits, exact restoration, and all available PCM captures.");
