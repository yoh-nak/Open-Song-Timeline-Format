import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import { once } from "node:events";
import { readFile, writeFile } from "node:fs/promises";
import { createInterface } from "node:readline";
import { sdkModule } from "./reference-sdk.mjs";

const { inspectEditionOstfp, readCoreSourceFramePositions } = await import(sdkModule("index.js"));

const args = process.argv.slice(2);
const savedAutomation = args.at(-1) === "--saved-automation";
if (savedAutomation) args.pop();
const [archive, probe, modulePath, channelId, deviceId, observationPath, nativeFrameCount, nativeSampleRate] = args;
const sampleRate = nativeSampleRate === undefined ? 48_000 : Number(nativeSampleRate);
assert.ok([44_100, 48_000].includes(sampleRate) && (sampleRate === 48_000 || nativeFrameCount !== undefined));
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
assert.equal(connection.targetChannelId, channelId);

const identity = bytes => ({ byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") });
const pcmLayout = channels => ({ sampleRate, channelLayout: channels === 1 ? "mono" : "stereo-lr" });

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
  assert.equal(wave.readUInt32LE(24), sampleRate);
  assert.equal(wave.readUInt16LE(32), channels * 2);
  assert.equal(wave.readUInt16LE(34), 16);
  assert.equal(wave.toString("ascii", 36, 40), "data");
  assert.equal(wave.readUInt32LE(40) + 44, wave.length);
  assert.ok(start >= 0 && frames > 0 && 44 + (start + frames) * channels * 2 <= wave.length);
  const data = wave.subarray(44 + start * channels * 2, 44 + (start + frames) * channels * 2);
  const { sha256 } = identity(data);
  return { data, receipt: { assetId, start, frames, channels, sha256 } };
}

function fixturePosition({ numerator, denominator }) {
  const num = BigInt(numerator);
  const den = BigInt(denominator);
  const first = (num + den - 1n) / den;
  const phase = first * den - num;
  assert.ok(first <= BigInt(Number.MAX_SAFE_INTEGER));
  assert.ok(phase === 0n || den <= BigInt(Number.MAX_SAFE_INTEGER), "Detector fixture requires a safe interpolation phase denominator");
  return { frame: Number(first), weight: phase === 0n ? 0 : Number(phase) / Number(den),
    exact: denominator === "1" ? numerator : numerator + "/" + denominator };
}

function readNativeInput(channel, frames, channels) {
  assert.ok(!production.audioTakeGroups?.length && !production.audioModel);
  assert.ok((production.automation ?? []).every(({ target }) =>
    savedAutomation && target.kind === "device" && target.deviceId === deviceId &&
    ["0", "1"].includes(target.parameterId)), "Native inputs require unautomated channel controls");
  const owner = production.channels.find(row => row.id === channel);
  assert.equal(owner?.audioChannels, channels);
  const active = production.audioRegions.filter(region => region.channelId === channel && !region.mute);
  for (const region of active) {
    assert.ok(Number.isFinite(region.gainDb) && region.gainDb >= -120 && region.gainDb <= 24);
    assert.ok(!region.fadeInTicks && !region.fadeOutTicks);
  }
  const placements = project.inspectNativeAudioRegionPlacements(active.map(region => region.id), 1024);
  const samples = new Float64Array(frames * channels);
  const crops = [];
  for (const [index, placement] of placements.entries()) {
    assert.equal(placement.sampleRateHz, sampleRate);
    const start = fixturePosition(placement.start);
    const end = fixturePosition(placement.end);
    const timelineStartFrame = start.frame;
    const timelineEndFrame = end.frame;
    const length = Math.min(frames, timelineEndFrame) - timelineStartFrame;
    const renderCount = Math.min(length, placement.sourceFrameCount);
    if (renderCount <= 0) continue;
    const readCount = Math.min(renderCount + Number(start.weight !== 0), placement.sourceFrameCount);
    const { receipt, data } = readCrop(placement.sourceAssetId, placement.sourceStartFrame, readCount, channels);
    const crop = { regionId: placement.regionId, timelineStartFrame, timelineEndFrame, ...receipt };
    if (start.weight !== 0 || end.exact.includes("/")) {
      Object.assign(crop, { exactStartFrame: start.exact, exactEndFrame: end.exact, renderedFrames: renderCount });
    }
    const { gainDb } = active[index];
    if (gainDb !== 0) crop.gainDb = gainDb;
    crops.push(crop);
    const gain = 10 ** (gainDb / 20);
    for (let frame = 0; frame < renderCount; ++frame) {
      const nextFrame = Math.min(frame + 1, readCount - 1);
      for (let channel = 0; channel < channels; ++channel) {
        const sample = data.readInt16LE((frame * channels + channel) * 2);
        const following = data.readInt16LE((nextFrame * channels + channel) * 2);
        samples[(timelineStartFrame + frame) * channels + channel] += (sample + (following - sample) * start.weight) * gain / 32768;
      }
    }
  }
  const mixed = Buffer.alloc(samples.length * 4);
  samples.forEach((sample, index) => mixed.writeFloatLE(sample, index * 4));
  return { samples, receipt: { frames, channels, ...pcmLayout(channels), encoding: "float32le", mixed: identity(mixed), crops } };
}

function readSavedCurve(parameters) {
  const lanes = parameters.map(({ id }) => {
    const matches = production.automation.filter(({ target }) => target.kind === "device" &&
      target.deviceId === deviceId && target.parameterId === id);
    assert.equal(matches.length, 1);
    assert.equal(matches[0].interpolation, "step");
    return matches[0];
  });
  const ticks = [...new Set(lanes.flatMap(lane => lane.points.map(point => point.atTick)))].sort((a, b) => a - b);
  const score = project.readMember(project.scorePath).copyBytes();
  const positions = readCoreSourceFramePositions(score, ticks, sampleRate, limits.maxExpandedBytes, 100);
  const curve = positions.map(({ sourceTick, sampleFrame }, index) => {
    assert.ok(index === 0 || sampleFrame > positions[index - 1].sampleFrame,
      "Sidechain automation ticks overlap after sample-frame rounding");
    const evaluated = new Map(project.inspectProductionAutomation(sourceTick).map(row => [row.laneId, row.value]));
    const values = parameters.map(({ minimum, maximum, steps }, parameter) => {
      const normalized = evaluated.get(lanes[parameter].id);
      assert.equal(typeof normalized, "number");
      const value = minimum + normalized * (maximum - minimum);
      const exact = Math.round(value * steps) / steps;
      assert.ok(Math.abs(value - exact) <= 1e-9, "Curve value is not representable by the reference CLAP parameter");
      return exact;
    });
    return [sampleFrame, ...values];
  });
  assert.equal(curve[0]?.[0], 0, "Saved sidechain automation requires an initial curve at frame zero");
  return curve;
}

const rateArgs = sampleRate === 48_000 ? [] : [String(sampleRate)];
const host = spawn(probe, [modulePath, "--sidechain-parameter-session", ...rateArgs], { stdio: ["pipe", "pipe", "inherit"] });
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
  const parameters = [];
  for (const [index, steps] of [256, 64].entries()) {
    const [tag, id, minimum, maximum] = (await nextLine()).split(" ");
    assert.equal(tag, "info");
    assert.equal(id, String(index));
    parameters.push({ id, minimum: Number(minimum), maximum: Number(maximum), steps });
  }
  const [, portId, channels] = (await nextLine()).match(/^detector (\d+) (\d+)$/);
  assert.equal(channels, "1");
  const status = project.inspectNativeSidechainBinding(connection.id, {
    deviceId, format: "clap", pluginId: ready.slice("ready ".length), portId: `clap-port.${portId}`, channels: Number(channels),
  });
  assert.notEqual(status, "width-mismatch", "Saved detector channel count differs from live CLAP port");
  assert.equal(status, connection.enabled ? "matched" : "disabled");
  let program;
  if (nativeFrameCount !== undefined) {
    const frames = Number(nativeFrameCount);
    assert.ok(Number.isSafeInteger(frames) && frames > 0 && frames <= sampleRate);
    program = readNativeInput(channelId, frames, 2);
  } else {
    program = readInput(channelId, 2);
  }
  const frames = program.receipt.frames;
  const regions = production.audioRegions.filter(region => region.channelId === connection.sourceChannelId);
  const native = regions.some(region => region.playbackMode === "native");
  if (!native) assert.ok(connection.enabled && connection.tapPoint === "preFader" && connection.gainDb === 0 && !connection.followMute);
  const { enabled, tapPoint, gainDb, followMute, sourceGainDb, sourceMuted } = connection;
  const activeAssets = new Set(regions.filter(region => !region.mute).map(region => region.sourceAssetId));
  const unboundSourceAssetIds = project.unboundResources.filter(resource => resource.documentPath === productionPath &&
    resource.resourceKind === "productionAsset" && activeAssets.has(resource.resourceId)).map(resource => resource.resourceId).sort();
  assert.ok(!enabled || unboundSourceAssetIds.length === 0, "Enabled detector has an unbound source asset");
  const detector = unboundSourceAssetIds.length ? { receipt: { frames, channels: 1, ...pcmLayout(1), encoding: "float32le", unboundSourceAssetIds } }
    : native ? readNativeInput(connection.sourceChannelId, frames, connection.sourceChannels)
      : readInput(connection.sourceChannelId, connection.sourceChannels);
  assert.equal(frames, detector.receipt.frames);
  const routedDb = gainDb + (tapPoint === "postFader" ? sourceGainDb : 0);
  const scale = native ? 10 ** (routedDb / 20) : 1;
  const muted = native && (!enabled || (followMute && sourceMuted));
  if (native && (!enabled || tapPoint !== "preFader" || gainDb !== 0 || followMute || sourceGainDb !== 0 || sourceMuted)) {
    const routed = Buffer.alloc(frames * 4);
    if (!muted) detector.samples.forEach((sample, frame) => routed.writeFloatLE(sample * scale, frame * 4));
    detector.receipt.routeProcessing = { tapPoint, gainDb, followMute, sourceGainDb, sourceMuted, routed: identity(routed) };
    if (!enabled) detector.receipt.routeProcessing.enabled = false;
  }
  const input = [];
  const sampleAt = (block, index) => block.samples?.[index] ?? block.data.readInt16LE(index * 2) / 32768;
  for (let frame = 0; frame < frames; ++frame) {
    input.push(sampleAt(program, frame * 2), sampleAt(program, frame * 2 + 1), muted ? 0 : sampleAt(detector, frame) * scale);
  }
  const state = Buffer.from(device.stateBytes.copyBytes());
  const curve = savedAutomation ? readSavedCurve(parameters) : null;
  const renderCommand = curve
    ? `render-curve ${frames} ${input.join(" ")} ${curve.length} ${curve.flat().join(" ")}`
    : `render-block ${frames} ${input.join(" ")}`;
  host.stdin.write(`restore ${state.toString("hex")}\n`);
  assert.equal(await nextLine(), "restored", "CLAP probe rejected the saved native state");
  host.stdin.write("reset\n");
  assert.equal(await nextLine(), "reset");
  host.stdin.end(`${renderCommand}\nquit\n`);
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
      if (receipt.encoding === "float32le") return receipt;
      const { assetId, start, frames, channels } = receipt;
      const layout = native ? { ...pcmLayout(channels), encoding: "pcm16le" } : {};
      return { assetId, start, frames, channels, ...layout, crop: identity(data) };
    };
    const capture = native ? { ...identity(pcm), ...pcmLayout(2), frames, channels: 2, encoding: "float32le-interleaved" }
      : identity(pcm);
    const observation = {
      format: native ? "OSTF-CLAP-Native-Detector-Observation-2" : "OSTF-CLAP-Sidechain-Route-Observation-1",
      openedArchive: identity(archiveBytes), capture,
      device: { format: device.plugin.format, pluginId: device.plugin.pluginId, channelId, deviceId, state: identity(state) },
      program: inputObservation(program), detector: { ...(native ? detector.receipt : inputObservation(detector)), sourceChannelId: connection.sourceChannelId,
        routeId: connection.id, livePortId: `clap-port.${portId}` },
    };
    if (curve) observation.curve = curve;
    await writeFile(observationPath, JSON.stringify(observation, null, 2) + "\n", { flag: "wx" });
  }
  console.log(JSON.stringify({ channelId, deviceId, link, program: program.receipt, detector: detector.receipt,
    ...(curve ? { curve } : {}), pcm: pcm.toString("base64") }));
} finally {
  if (host.exitCode === null && host.signalCode === null) host.kill();
  await lines.return();
}
