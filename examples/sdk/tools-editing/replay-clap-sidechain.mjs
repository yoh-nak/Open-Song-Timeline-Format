import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import { once } from "node:events";
import { readFile, writeFile } from "node:fs/promises";
import { createInterface } from "node:readline";
import { inspectEditionOstfp, readCoreSourceFramePositions } from "../../../sdk/typescript/dist/index.js";

const [archive, probe, modulePath, channelId, deviceId, observationPath] = process.argv.slice(2);
const productionPath = "production.json";
const limits = { maxArchiveBytes: 1_000_000, maxMembers: 16, maxExpandedBytes: 1_000_000 };
const archiveBytes = await readFile(archive);
const project = await inspectEditionOstfp(archiveBytes, limits);
const production = JSON.parse(Buffer.from(project.readMember(productionPath).copyBytes()).toString("utf8"));
const device = project.inspectProductionDeviceChain(channelId).find(slot => slot.deviceId === deviceId);
assert.ok(device?.enabled && !device.bypass && device.plugin?.format === "clap" && device.stateBytes);
const connections = project.inspectProductionSidechains(deviceId);
assert.equal(connections.length, 1);
const [connection] = connections;
const link = production.sidechainConnections.find(row => row.id === connection.id);
assert.ok(connection.enabled && connection.tapPoint === "preFader" && connection.gainDb === 0 && !connection.followMute);
assert.equal(connection.targetChannelId, channelId);

const identity = bytes => ({ byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") });

function readInput(inputChannel, channels) {
  const regions = production.audioRegions.filter(region => region.channelId === inputChannel);
  assert.equal(regions.length, 1);
  const [region] = regions;
  assert.ok(region.startTick === 0 && region.gainDb === 0 && !region.mute);
  return readCrop(region.sourceAssetId, region.sourceStartFrame, region.sourceFrameCount, channels);
}

function readCrop(assetId, start, frames, channels) {
  const wave = Buffer.from(project.resolveResource(productionPath, "productionAsset", assetId).copyBytes());
  // The exercise authors these PCM16 files with a canonical WAV header.
  assert.equal(wave.toString("ascii", 0, 4), "RIFF");
  assert.equal(wave.readUInt32LE(4) + 8, wave.length);
  assert.equal(wave.toString("ascii", 8, 16), "WAVEfmt ");
  assert.equal(wave.readUInt32LE(16), 16);
  assert.equal(wave.readUInt16LE(20), 1);
  assert.equal(wave.readUInt16LE(22), channels);
  assert.equal(wave.readUInt32LE(24), 48_000);
  assert.equal(wave.readUInt16LE(32), channels * 2);
  assert.equal(wave.readUInt16LE(34), 16);
  assert.equal(wave.toString("ascii", 36, 40), "data");
  assert.equal(wave.readUInt32LE(40) + 44, wave.length);
  assert.ok(start >= 0 && frames > 0 && 44 + (start + frames) * channels * 2 <= wave.length);
  const data = wave.subarray(44 + start * channels * 2, 44 + (start + frames) * channels * 2);
  const { sha256 } = identity(data);
  return { data, receipt: { assetId, start, frames, channels, sha256 } };
}

function readNativeDetector(regions, frames) {
  assert.ok(!production.audioTakeGroups?.length && !production.audioModel && !production.automation?.length);
  assert.equal(connection.sourceChannels, 1);
  const active = regions.filter(region => !region.mute);
  const ticks = new Set();
  for (const region of active) {
    assert.ok(region.playbackMode === "native" && !Object.hasOwn(region, "pitchPolicy") &&
      region.gainDb === 0 && !region.fadeInTicks && !region.fadeOutTicks);
    ticks.add(region.startTick);
    ticks.add(region.startTick + region.durationTicks);
  }
  const positions = readCoreSourceFramePositions(project.score.original.copyBytes(), [...ticks].sort((a, b) => a - b),
    48_000, limits.maxExpandedBytes, 1024);
  const byTick = new Map(positions.map(position => {
    assert.equal(position.denominator, "1", "Detector fixture requires exact sample boundaries");
    return [position.sourceTick, position.sampleFrame];
  }));
  const samples = new Float64Array(frames);
  const crops = [];
  for (const region of active) {
    const timelineStartFrame = byTick.get(region.startTick);
    const timelineEndFrame = byTick.get(region.startTick + region.durationTicks);
    const length = Math.min(frames, timelineEndFrame, timelineStartFrame + region.sourceFrameCount) - timelineStartFrame;
    if (length <= 0) continue;
    const { receipt, data } = readCrop(region.sourceAssetId, region.sourceStartFrame, length, 1);
    crops.push({ regionId: region.id, timelineStartFrame, timelineEndFrame, ...receipt });
    for (let frame = 0; frame < length; ++frame) {
      samples[timelineStartFrame + frame] += data.readInt16LE(frame * 2) / 32768;
    }
  }
  const mixed = Buffer.alloc(frames * 4);
  samples.forEach((sample, frame) => mixed.writeFloatLE(sample, frame * 4));
  return { samples, receipt: { frames, channels: 1, encoding: "float32le", mixed: identity(mixed), crops } };
}

const host = spawn(probe, [modulePath, "--sidechain-parameter-session"], { stdio: ["pipe", "pipe", "inherit"] });
const exited = once(host, "exit");
const lines = createInterface({ input: host.stdout })[Symbol.asyncIterator]();
async function nextLine() {
  const result = await lines.next();
  assert.ok(!result.done, "CLAP probe closed before replying");
  return result.value;
}
try {
  const ready = await nextLine();
  assert.equal(ready, `ready ${device.plugin.pluginId}`);
  assert.match(await nextLine(), /^info 0 /);
  assert.match(await nextLine(), /^info 1 /);
  const [, portId, channels] = (await nextLine()).match(/^detector (\d+) (\d+)$/);
  assert.equal(channels, "1");
  const status = project.inspectNativeSidechainBinding(connection.id, {
    deviceId, format: "clap", pluginId: ready.slice("ready ".length), portId: `clap-port.${portId}`, channels: Number(channels),
  });
  assert.notEqual(status, "width-mismatch", "Saved detector channel count differs from live CLAP port");
  assert.equal(status, "matched");
  const program = readInput(channelId, 2);
  const frames = program.receipt.frames;
  const regions = production.audioRegions.filter(region => region.channelId === connection.sourceChannelId);
  const native = regions.some(region => region.playbackMode === "native");
  const detector = native ? readNativeDetector(regions, frames) : readInput(connection.sourceChannelId, connection.sourceChannels);
  assert.equal(frames, detector.receipt.frames);
  const input = [];
  for (let frame = 0; frame < frames; ++frame) {
    input.push(program.data.readInt16LE(frame * 4) / 32768, program.data.readInt16LE(frame * 4 + 2) / 32768,
      native ? detector.samples[frame] : detector.data.readInt16LE(frame * 2) / 32768);
  }
  const state = Buffer.from(device.stateBytes.copyBytes());
  host.stdin.end(`restore ${state.toString("hex")}\nreset\nrender-block ${frames} ${input.join(" ")}\nquit\n`);
  assert.equal(await nextLine(), "restored");
  assert.equal(await nextLine(), "reset");
  const [kind, ...output] = (await nextLine()).split(" ");
  assert.equal(kind, "pcm");
  assert.equal(output.length, frames * 2);
  const pcm = Buffer.alloc(output.length * 4);
  output.forEach((sample, index) => {
    const value = Number(sample);
    assert.ok(Number.isFinite(value));
    pcm.writeFloatLE(value, index * 4);
  });
  assert.deepEqual(await exited, [0, null]);
  if (observationPath !== undefined) {
    const inputObservation = ({ receipt, data }) => {
      const { assetId, start, frames, channels } = receipt;
      return { assetId, start, frames, channels, crop: identity(data) };
    };
    const observation = {
      format: native ? "OSTF-CLAP-Native-Detector-Observation-1" : "OSTF-CLAP-Sidechain-Route-Observation-1",
      openedArchive: identity(archiveBytes), capture: identity(pcm),
      device: { format: device.plugin.format, pluginId: device.plugin.pluginId, channelId, deviceId, state: identity(state) },
      program: inputObservation(program), detector: { ...(native ? detector.receipt : inputObservation(detector)), sourceChannelId: connection.sourceChannelId,
        routeId: connection.id, livePortId: `clap-port.${portId}` },
    };
    await writeFile(observationPath, JSON.stringify(observation, null, 2) + "\n", { flag: "wx" });
  }
  console.log(JSON.stringify({ channelId, deviceId, link, program: program.receipt, detector: detector.receipt,
    pcm: pcm.toString("base64") }));
} finally {
  if (host.exitCode === null && host.signalCode === null) host.kill();
  await lines.return();
}
