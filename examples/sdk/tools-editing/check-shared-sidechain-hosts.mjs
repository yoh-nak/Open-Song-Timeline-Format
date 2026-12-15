// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { sdkModule } from "./reference-sdk.mjs";

const { SDK_VERSION, inspectEditionOstfp, replaceOstfpSidechainGain } = await import(sdkModule("index.js"));
const directory = process.argv[2];
assert.ok(directory, "Pass the directory produced by check_shared_sidechain_hosts.py.");
const read = name => readFile(join(directory, name));
const identify = bytes => ({ byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") });
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const report = JSON.parse(await read("report.json"));
assert.equal(report.format, "OSTF-Shared-Sidechain-Hosts-1");
assert.equal(report.frames, 512);
assert.equal(report.sampleRateHz, 48000);
if (process.argv[3]) assert.equal(SDK_VERSION, process.argv[3]);

const original = await read("original.ostfp");
const edited = await read("edited.ostfp");
assert.deepEqual(await read("restored.ostfp"), original);
const originalProject = await inspectEditionOstfp(original, limits);
const expected = await originalProject.original.identify();
const gain = 20 * Math.log10(0.5);
const edit = await replaceOstfpSidechainGain(original, expected, limits, "vst3-key", "vst3-effect", gain);
const editedProject = await inspectEditionOstfp(edited, limits);
const stagedProject = await inspectEditionOstfp(edit.copyBytes(), limits);
const production = project => JSON.parse(Buffer.from(project.readMember("production.json").copyBytes()));
assert.deepEqual(production(stagedProject), production(editedProject));
await assert.rejects(
  replaceOstfpSidechainGain(original, expected, limits, "vst3-key", "clap-effect", 0),
  error => error.diagnostic?.code === report.rejectedWrongTarget,
);
for (const member of originalProject.memberPaths) {
  if (member === "manifest.json" || member === "production.json") continue;
  assert.deepEqual(editedProject.readMember(member).copyBytes(), originalProject.readMember(member).copyBytes());
}

const keyWave = Buffer.from(originalProject.resolveResource("production.json", "productionAsset", "reference-audio").copyBytes());
assert.equal(keyWave.toString("ascii", 36, 40), "data");
assert.equal(keyWave.readUInt32LE(40), report.frames * 2);
const programs = new Map();
for (const [tag, bytes, project] of [["original", original, originalProject], ["edited", edited, editedProject],
  ["restored", original, originalProject]]) {
  const witness = report.cases[tag];
  assert.deepEqual(identify(bytes), witness.archive);
  for (const kind of ["vst3", "clap"]) {
    const row = witness.devices[kind];
    const [slot] = project.inspectProductionDeviceChain(kind);
    const [route] = project.inspectProductionSidechains(slot.deviceId);
    const port = { deviceId: slot.deviceId, format: slot.plugin.format, pluginId: slot.plugin.pluginId,
      portId: kind === "clap" ? "clap-port.2" : "vst3-input.1", channels: 1 };
    assert.deepEqual(row.port, { device_id: port.deviceId, format: port.format, plugin_id: port.pluginId,
      port_id: port.portId, channels: port.channels });
    assert.equal(row.connectionId, route.id);
    assert.equal(row.targetChannelId, route.targetChannelId);
    const mainPortId = kind === "clap" ? "clap-port.0" : "vst3-input.0";
    const candidates = [port, { ...port, portId: mainPortId }, { ...port, channels: 2 },
      { ...port, format: kind === "clap" ? "vst3" : "clap" }];
    const outcomes = candidates.map(candidate => project.inspectNativeSidechainBinding(route.id, candidate));
    assert.deepEqual(outcomes, ["matched", "port-mismatch", "width-mismatch", "device-mismatch"]);
    assert.deepEqual(outcomes, row.bindResults);
    assert.equal(route.sourceChannelId, "shared-key");
    assert.equal(route.sourceChannelId, row.sourceChannelId);
    assert.equal(route.gainDb, tag === "edited" && kind === "vst3" ? gain : 0);
    assert.equal(route.gainDb, row.detectorGainDb);
    const state = Buffer.from(slot.stateBytes.copyBytes());
    assert.deepEqual(row.state, { format: port.format, pluginId: port.pluginId,
      size: state.length, sha256: identify(state).sha256 });
    const out = await read(`${tag}-${kind}.f32le`);
    assert.deepEqual(identify(out), row.pcm);
    assert.equal(out.length, report.frames * (kind === "vst3" ? 4 : 8));
    const detector = Buffer.alloc(report.frames * 4);
    const scale = 10 ** (route.gainDb / 20) / 32768;
    const release = Math.exp(-1 / 2400);
    let envelope = 0;
    for (let frame = 0; frame < report.frames; frame++) {
      const key = keyWave.readInt16LE(44 + frame * 2) * scale;
      detector.writeFloatLE(key, frame * 4);
      if (kind === "vst3") {
        const expectedSample = 0.5 * state.readDoubleLE(8) * (1 - Math.min(1, Math.abs(key)));
        assert.ok(Math.abs(out.readFloatLE(frame * 4) - expectedSample) <= 3e-8, `${tag} VST3 frame ${frame}`);
      } else {
        const peak = Math.abs(key);
        envelope = peak > envelope ? peak : release * envelope + (1 - release) * peak;
        const decibels = 20 * Math.log10(Math.max(envelope, 1e-20));
        const gain = 10 ** (-0.75 * Math.max(0, decibels + 18) / 20);
        assert.ok(Math.abs(out.readFloatLE(frame * 8) - 0.5 * gain) <= 1e-7, `${tag} CLAP left frame ${frame}`);
        assert.ok(Math.abs(out.readFloatLE(frame * 8 + 4) + 0.25 * gain) <= 1e-7, `${tag} CLAP right frame ${frame}`);
      }
    }
    assert.deepEqual(identify(detector), row.detectorFloat32);
    programs.set(`${tag}-${kind}`, out);
  }
}
assert.notDeepEqual(programs.get("original-vst3"), programs.get("edited-vst3"));
assert.deepEqual(programs.get("original-clap"), programs.get("edited-clap"));
for (const kind of ["vst3", "clap"]) assert.deepEqual(programs.get(`original-${kind}`), programs.get(`restored-${kind}`));
console.log("Verified shared detector routing, the scoped gain edit and both native PCM captures.");
