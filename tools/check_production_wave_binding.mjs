import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [sdk, directory] = process.argv.slice(2);
const sdkUrl = pathToFileURL(resolve(sdk));
const { ByteSequence, bindOstfpProductionWave, clearOstfpAudioVisitCompSelection, inspectEditionOstfp, readCoreSourceFramePositions,
  renderPortableDspSerial, restoreCandidateHistorySnapshot, sampleExpressionSourceLane, stageOstfpAudioVisitCompSelection,
  stageOstfpNativeAudioRegionCrop, stageOstfpNativeAudioRegionMove } = await import(sdkUrl);
const { inspectPcmWave } = await import(new URL("./generation_exchange.js", sdkUrl));
const { SqliteEfficientCheckpointStorage } = await import(new URL("../storage/sqlite.mjs", sdkUrl));

const preciseLimits = { maxArchiveBytes: 100_000, maxExpandedBytes: 100_000, maxMembers: 16 };
const region = ByteSequence.capture(await readFile(join(directory, "precise-region-input.ostfp")), preciseLimits.maxArchiveBytes);
const cropped = await stageOstfpNativeAudioRegionCrop(region.copyBytes(), await region.identify(), preciseLimits, "take-region", 1, 6, 64);
const moved = await stageOstfpNativeAudioRegionMove(cropped.copyBytes(), await cropped.identify(), preciseLimits, "take-region", 240, 64);
assert.deepEqual(Buffer.from(moved.copyBytes()), await readFile(join(directory, "precise-region-result.ostfp")));
const layoutCases = JSON.parse(await readFile(join(directory, "native-region-layout.json"), "utf8"));
for (const test of layoutCases) {
  const saved = await readFile(join(directory, test.path));
  const snapshot = await inspectEditionOstfp(saved, preciseLimits);
  const identity = await snapshot.original.identify();
  const placement = snapshot.inspectNativeAudioRegionPlacement("take-region", 64);
  const input = Buffer.from(saved);
  const refusals = [
    () => stageOstfpNativeAudioRegionCrop(input, identity, preciseLimits, "take-region", 2, 4, 64),
    () => stageOstfpNativeAudioRegionCrop(input, identity, preciseLimits, "take-region",
      placement.sourceStartFrame, placement.sourceFrameCount, 64),
    () => stageOstfpNativeAudioRegionMove(input, identity, preciseLimits, "take-region", 240, 64),
  ];
  for (const refusal of refusals) {
    await assert.rejects(refusal, error => error.diagnostic?.code === "SDK.INVALID_STRUCTURE" && error.pointer === test.pointer);
    assert.deepEqual(input, saved);
  }
}
const visit = ByteSequence.capture(await readFile(join(directory, "precise-visit-input.ostfp")), preciseLimits.maxArchiveBytes);
const selected = await stageOstfpAudioVisitCompSelection(visit.copyBytes(), await visit.identify(), preciseLimits,
  "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512);
const cleared = await clearOstfpAudioVisitCompSelection(selected.copyBytes(), await selected.identify(), preciseLimits,
  "room-group", "fade-plan", "fade-repeat", 512);
assert.deepEqual(Buffer.from(cleared.copyBytes()), await readFile(join(directory, "precise-visit-result.ostfp")));

const missingCompCases = JSON.parse(await readFile(join(directory, "comp-missing-cases.json"), "utf8"));
for (const test of missingCompCases) {
  const saved = await readFile(join(directory, test.sourceFile));
  const original = await inspectEditionOstfp(saved, preciseLimits);
  const identity = await original.original.identify();
  const edit = (source, expected) => test.mode === "clear"
    ? clearOstfpAudioVisitCompSelection(source, expected, preciseLimits, "room-group", "fade-plan", "fade-repeat", 512)
    : stageOstfpAudioVisitCompSelection(source, expected, preciseLimits, "room-group", "fade-plan", "fade-repeat", test.compId, 512);
  const input = Buffer.from(saved);
  await assert.rejects(() => edit(input, identity), error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE"
    && error.pointer === test.pointer && error.message.includes(test.resourceId));
  assert.deepEqual(input, saved);
  if (test.mode === "select") {
    const silent = await stageOstfpAudioVisitCompSelection(saved, identity, preciseLimits,
      "room-group", "fade-plan", "fade-repeat", null, 512);
    const after = await inspectEditionOstfp(silent.copyBytes(), preciseLimits);
    assert.deepEqual(after.inspectAudioVisit("fade-plan", "fade-repeat", 512).groups,
      [{ groupId: "room-group", source: "visit", compId: null }]);
  }
  const wav = await readFile(join(directory, test.wavFile));
  const recovered = await bindOstfpProductionWave(input, identity, preciseLimits, test.resourceId, test.assetId, test.memberPath, wav);
  const candidate = await edit(recovered.copyBytes(), await recovered.identify());
  assert.deepEqual(Buffer.from(candidate.copyBytes()), await readFile(join(directory, test.outputFile)));
}

function renderReferencePcm(project, placed, limits) {
  const outputRate = 48_000;
  const ticks = [...new Set(placed.map(row => row.start.sourceTick))].sort((a, b) => a - b);
  const positions = readCoreSourceFramePositions(project.score.original.copyBytes(), ticks, outputRate, limits.maxExpandedBytes, 64);
  const starts = new Map(positions.map(row => [row.sourceTick, row.sampleFrame]));
  const rendered = Buffer.alloc(11_254 * 4);
  for (const row of placed) {
    const resource = project.resolveResource(row.documentPath, "productionAsset", row.sourceAssetId);
    const wave = inspectPcmWave(resource);
    assert.ok(wave?.bits === 16 && wave.sampleRate === row.sampleRateHz && [1, 2].includes(wave.channels));
    const data = Buffer.from(resource.copyBytes());
    assert.ok(row.sourceStartFrame + row.sourceFrameCount <= wave.frameCount);
    const frames = Math.ceil(row.sourceFrameCount * outputRate / row.sampleRateHz);
    for (let frame = 0; frame < frames; frame++) {
      // Fixture policy: hold the preceding source sample, and duplicate mono to L/R.
      const sourceFrame = row.sourceStartFrame + Math.floor(frame * row.sampleRateHz / outputRate);
      const offset = wave.dataOffset + sourceFrame * wave.channels * 2;
      const left = data.readInt16LE(offset);
      const right = wave.channels === 2 ? data.readInt16LE(offset + 2) : left;
      const output = (starts.get(row.start.sourceTick) + frame) * 4;
      rendered.writeInt16LE(left, output);
      rendered.writeInt16LE(right, output + 2);
    }
  }
  return rendered;
}

function mixFadedOverlap(project, limits, expectedBoundaries, sourceSegments, channelId, sourceTicks) {
  const document = JSON.parse(Buffer.from(project.readMember("mix/production.json").copyBytes()));
  const regionIds = document.audioRegions.filter(row =>
    ["take-region", "room-region", "alternate-room-output", "third-region", "fit-layer-region"].includes(row.id) &&
    (channelId === undefined || row.channelId === channelId)).map(row => row.id);
  const byId = new Map(document.audioRegions.map(row => [row.id, row]));
  const nativeIds = regionIds.filter(id => byId.get(id).playbackMode === "native");
  const placed = new Map(project.inspectNativeAudioRegionPlacements(nativeIds, 64).map(position => [position.regionId, position]));
  const duration = expectedBoundaries.length - 1;
  const positions = readCoreSourceFramePositions(project.score.original.copyBytes(),
    expectedBoundaries.map((_, tick) => tick), 48_000, limits.maxExpandedBytes, 64);
  const stride = 16; // Exact subframe grid for both fixture tempo maps.
  assert.ok(positions.every(row => stride % Number(row.denominator) === 0));
  const boundaries = positions.map(row => Number(row.numerator) * (stride / Number(row.denominator)));
  assert.deepEqual(boundaries, expectedBoundaries);
  const widths = boundaries.slice(1).map((end, index) => end - boundaries[index]);
  const fades = new Set(document.audioRegions.flatMap(row => [row.fadeInTicks, row.fadeOutTicks]).filter(Boolean));
  const unit = [...new Set(widths), ...fades].reduce((product, value) => product * value, 1);
  const sourcePositions = [];
  let visitStart = 0;
  for (const [start, end, audible] of sourceSegments ?? [[0, duration]]) {
    const first = boundaries[start], last = boundaries[end];
    const visitEnd = visitStart + last - first;
    for (let frame = Math.ceil(visitStart / stride); frame < Math.ceil(visitEnd / stride); frame++) {
      sourcePositions.push([first + frame * stride - visitStart, audible]);
    }
    visitStart = visitEnd;
  }
  const phases = sourcePositions.map(([at]) => {
    const tick = boundaries.findIndex(boundary => boundary > at) - 1;
    const width = widths[tick];
    return [tick * width + at - boundaries[tick], width];
  });
  if (sourceTicks) sourceTicks.push(...phases.map(([numerator, denominator]) => numerator / denominator));
  const mixed = sourcePositions.map(() => [0, 0]);
  for (const regionId of regionIds) {
    const row = byId.get(regionId);
    const position = placed.get(regionId);
    assert.deepEqual([row.startTick, row.durationTicks, row.gainDb], [0, duration, 0]);
    if (position) {
      assert.deepEqual([position.start.sourceTick, position.end.sourceTick], [0, duration]);
    } else {
      assert.deepEqual([row.playbackMode, row.pitchPolicy, row.sourceStartFrame, row.sourceFrameCount],
        ["fit", "followRate", 5, 63]);
    }
    assert.ok(!row.mute || sourceSegments);
    const wav = project.resolveResource("mix/production.json", "productionAsset", row.sourceAssetId);
    const wave = inspectPcmWave(wav);
    assert.ok(wave?.bits === 16 && [1, 2].includes(wave.channels));
    if (position) assert.equal(wave.sampleRate, position.sampleRateHz);
    const pcm = Buffer.from(wav.copyBytes());
    let fitFrames = null;
    if (!position) {
      const plan = project.inspectPlanSourceTicks("fade-plan", phases.map((_, frame) => frame), 48_000, phases.length + 128);
      const ticks = plan.map(({ sourceTick }) => [Number(sourceTick.numerator), Number(sourceTick.denominator)]);
      assert.equal(ticks.length, phases.length);
      ticks.forEach(([n, d], frame) => {
        const [expectedN, expectedD] = phases[frame];
        assert.equal(n * expectedD, expectedN * d);
      });
      fitFrames = project.inspectFitAudioRegionFrames(regionId, plan.map(point => point.sourceTick), ticks.length + 64);
    }
    const expectedFitFrames = new Map([[0, 5], [23, 25], [24, 47], [54, 67], [55, 5], [79, 47], [109, 67]]);
    for (const [frame, [at, audible]] of sourcePositions.entries()) {
      if (audible && !audible.has(regionId)) continue;
      const tick = boundaries.findIndex(boundary => boundary > at) - 1;
      const width = widths[tick];
      const tickNumerator = tick * width + at - boundaries[tick];
      // The reference fit renderer floors the selected frame phase.
      const phase = position ? at * wave.sampleRate / (stride * 48_000) : row.sourceFrameCount * tickNumerator / (duration * width);
      let sourceFrame = row.sourceStartFrame + Math.floor(phase);
      assert.ok(sourceFrame < row.sourceStartFrame + row.sourceFrameCount);
      if (fitFrames) {
        const exact = fitFrames[frame];
        const sourceIndex = Number(BigInt(exact.numerator) / BigInt(exact.denominator));
        assert.equal(sourceIndex, sourceFrame);
        if (expectedFitFrames.has(frame)) assert.equal(sourceIndex, expectedFitFrames.get(frame));
        sourceFrame = sourceIndex;
      }
      const offset = wave.dataOffset + sourceFrame * wave.channels * 2;
      const fadeIn = row.fadeInTicks ? unit / row.fadeInTicks / width * tickNumerator : unit;
      const fadeOut = row.fadeOutTicks ? unit / row.fadeOutTicks / width * (duration * width - tickNumerator) : unit;
      const weight = Math.min(unit, fadeIn, fadeOut);
      mixed[frame][0] += pcm.readInt16LE(offset) * weight;
      mixed[frame][1] += pcm.readInt16LE(offset + (wave.channels - 1) * 2) * weight;
    }
  }
  return { mixed, scale: unit };
}

function renderFadedOverlap(project, limits, expectedBoundaries, sourceSegments) {
  const { mixed, scale } = mixFadedOverlap(project, limits, expectedBoundaries, sourceSegments);
  const output = Buffer.alloc(mixed.length * 4);
  for (const [frame, pair] of mixed.entries()) {
    for (const [channel, value] of pair.entries()) {
      output.writeInt16LE(Math.floor((2 * value + scale) / (2 * scale)), frame * 4 + channel * 2);
    }
  }
  return output;
}

async function renderRoutedVisitFixture(project, limits) {
  const segments = [];
  for (const visitId of ["fade-cut", "fade-repeat"]) {
    const visit = project.inspectAudioVisit("fade-plan", visitId, 512);
    assert.deepEqual(visit.segments.map(row => row.entry), ["visit-entry", "hard-cut"]);
    for (const [index, segment] of visit.segments.entries()) {
      const audible = new Set(visit.slices.filter(row => row.segmentIndex === index).map(row => row.regionId));
      segments.push([segment.sourceStartTick, segment.sourceEndTick, audible]);
    }
  }
  const boundaries = [0, 375, 875, 1375];
  const room = mixFadedOverlap(project, limits, boundaries, segments, "room-track");
  const dry = mixFadedOverlap(project, limits, boundaries, segments, "take-track");
  const count = room.mixed.length;
  assert.equal(count, 110);
  assert.equal(dry.mixed.length, count);
  let wet = room.mixed.map(([left, right]) => {
    assert.equal(left, right);
    return left / (room.scale * 32768);
  });
  const graphIds = new Map(project.portableDeviceDependencies.filter(device => device.status === "mapped")
    .map(device => [device.deviceId, device.graphId]));
  for (const slot of project.inspectProductionDeviceChain("room-track")) {
    if (!slot.enabled || slot.bypass) continue;
    const graphId = graphIds.get(slot.deviceId);
    const signal = Buffer.alloc(count * 8);
    wet.forEach((sample, index) => signal.writeDoubleLE(sample, index * 8));
    const result = await renderPortableDspSerial(project, graphId, signal, {
      sampleRateHz: 48_000, channels: 1, includeTail: false, maxFrames: count, maxNodeSamples: count * 2, maxDelaySamples: 2,
    });
    assert.equal(result.status, "complete");
    assert.equal(result.completedFrames, count);
    const frames = Buffer.from(result.output.copyBytes());
    const actual = wet.map((_, index) => frames.readDoubleLE(index * 8));
    let expected;
    if (graphId === "fixed-kernel") {
      const previous = [0, ...wet.slice(0, -1)];
      expected = wet.map((sample, index) => -sample / 64 - previous[index] * 5 / 256);
      if (wet.some(sample => sample !== 0)) {
        for (const index of [24, 55]) assert.ok(previous[index] !== 0 && actual[index] !== -wet[index] / 64);
      }
    } else if (graphId === "clip") {
      expected = wet.map(sample => Math.max(-1 / 16, Math.min(1 / 16, sample)));
    } else {
      const gain = { boost: 4, skip: 0 }[graphId];
      expected = wet.map(sample => sample * gain);
    }
    assert.ok(actual.every((sample, index) => sample === expected[index]), graphId);
    wet = actual;
  }
  const output = Buffer.alloc(count * 4);
  for (const [index, pair] of dry.mixed.entries()) {
    for (const [channel, value] of pair.entries()) {
      output.writeInt16LE(Math.floor(value / dry.scale + wet[index] * 32768 + 0.5), index * 4 + channel * 2);
    }
  }
  return output;
}

async function checkRevisionGuardedEdit({ database, limits, original, expectedBytes, competitor, historyId, stage, verify }) {
  const storage = async action => {
    const connection = new SqliteEfficientCheckpointStorage(database, limits.maxArchiveBytes);
    try {
      return await action(connection);
    } finally {
      connection.close();
    }
  };
  const write = (project, revision, bytes, operationId) => storage(db => db.replace(project, revision, bytes, operationId));
  const read = project => storage(db => db.read(project));
  const receipt = (project, revision, bytes) => storage(db => db.readSaveReceipt(project, revision, bytes, "edit"));
  for (const scenario of ["undo", "stale-save", "stale-undo"]) {
    const seeded = await write(scenario, undefined, original);
    assert.equal(seeded.state, "saved");
    const reviewed = await read(scenario);
    assert.equal(reviewed.revision, seeded.revision);
    assert.deepEqual(reviewed.bytes.copyBytes(), original.copyBytes());
    const candidate = await stage(reviewed.bytes);
    assert.deepEqual(candidate.copyBytes(), expectedBytes);
    const afterPreview = await read(scenario);
    assert.equal(afterPreview.revision, reviewed.revision);
    assert.deepEqual(afterPreview.bytes.copyBytes(), original.copyBytes());
    assert.equal(await receipt(scenario, reviewed.revision, candidate), undefined);
    let current;
    if (scenario === "stale-save") {
      current = await write(scenario, seeded.revision, competitor);
      assert.equal((await write(scenario, reviewed.revision, candidate, "edit")).state, "conflict");
      assert.equal(await receipt(scenario, reviewed.revision, candidate), undefined);
    } else {
      const committed = await write(scenario, reviewed.revision, candidate, "edit");
      assert.equal(committed.state, "saved");
      assert.deepEqual(await receipt(scenario, reviewed.revision, candidate), committed);
      const saved = await read(scenario);
      assert.equal(saved.revision, committed.revision);
      assert.deepEqual(saved.bytes.copyBytes(), expectedBytes);
      await verify?.(saved.bytes, "edited");
      const undo = historyId === null ? reviewed.bytes
        : (await restoreCandidateHistorySnapshot(saved.bytes.copyBytes(), limits, historyId, limits)).output;
      assert.deepEqual(undo.copyBytes(), original.copyBytes());
      if (scenario === "undo") {
        current = await write(scenario, committed.revision, undo);
      } else {
        current = await write(scenario, committed.revision, competitor);
        assert.equal((await write(scenario, committed.revision, undo)).state, "conflict");
      }
      assert.deepEqual(await write(scenario, reviewed.revision, candidate, "edit"), committed);
    }
    const latest = await read(scenario);
    assert.equal(current.state, "saved");
    assert.equal(latest.revision, current.revision);
    assert.deepEqual(latest.bytes.copyBytes(), (scenario === "undo" ? original : competitor).copyBytes());
    await verify?.(latest.bytes, scenario === "undo" ? "original" : "rival");
  }
}

async function checkVisitCompEvidence(limits) {
  const input = await readFile(join(directory, "visit-comp-evidence-input.ostfp"));
  const project = await inspectEditionOstfp(input, limits);
  const kernel = project.readMember("recordings/alternate-room.wav").copyBytes();
  const originalIdentity = await project.original.identify();
  const reviewFor = mode => ({
    historyId: `before-visit-${mode}`, historyPath: `history/before-visit-${mode}.ostfp`,
    newIds: { generation: `visit-${mode}-generation`, reproducibility: `visit-${mode}-reproducibility` },
    maxDocumentBytes: 16_000,
  });
  const set = (archive, expected, compId, review) => stageOstfpAudioVisitCompSelection(archive, expected, limits,
    "room-group", "fade-plan", "fade-repeat", compId, 512, review);
  const setReview = reviewFor("set");
  await assert.rejects(set(input, originalIdentity, "alternate-comp"), failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
  await assert.rejects(set(input, originalIdentity, "alternate-comp", { ...setReview, newIds: { generation: "incomplete" } }),
    failure => failure.diagnostic?.code === "SDK.INVALID_ARGUMENT");
  const selected = await set(input, originalIdentity, "alternate-comp", setReview);
  const stalePin = await readFile(join(directory, "visit-comp-evidence-stale-pin.ostfp"));
  await assert.rejects(inspectEditionOstfp(stalePin, limits),
    failure => failure.diagnostic?.code === "SDK.INVALID_MANIFEST" && failure.message.includes("Production pin disagrees"));
  const selectedIdentity = await selected.identify();
  const clearReview = reviewFor("clear");
  const clear = (snapshot, review = clearReview) => clearOstfpAudioVisitCompSelection(snapshot.copyBytes(), selectedIdentity,
    limits, "room-group", "fade-plan", "fade-repeat", 512, review);
  await assert.rejects(clear(selected, setReview), failure => failure.diagnostic?.code === "SDK.INVALID_ARGUMENT");
  const cleared = await clear(selected);
  for (const [mode, candidate, before, compId, source] of [
    ["set", selected, project.original, "alternate-comp", "visit"], ["clear", cleared, selected, "room-comp", "saved"],
  ]) {
    const bytes = candidate.copyBytes();
    const view = await inspectEditionOstfp(bytes, limits);
    const peer = await inspectEditionOstfp(await readFile(join(directory, `visit-comp-evidence-${mode}.ostfp`)), limits);
    assert.deepEqual(view.memberPaths, peer.memberPaths);
    for (const path of view.memberPaths) {
      if (path !== "manifest.json" && !path.startsWith("evidence/") && !path.startsWith("history/")) {
        assert.deepEqual(view.readMember(path).copyBytes(), peer.readMember(path).copyBytes(), path);
      }
    }
    const stripHistoryIdentity = records => records?.map(({ sha256, byteLength, ...entry }) => entry);
    const readJson = (archive, path) => JSON.parse(Buffer.from(archive.readMember(path).copyBytes()));
    const comparableManifest = archive => {
      const manifest = readJson(archive, "manifest.json");
      // Each inspection verifies its own evidence and history digests before comparison.
      manifest.history = stripHistoryIdentity(manifest.history);
      for (const document of manifest.documents) if (document.path.startsWith("evidence/")) delete document.sha256;
      return manifest;
    };
    assert.deepEqual(comparableManifest(view), comparableManifest(peer));
    for (const role of ["generation", "reproducibility"]) {
      const path = `evidence/${role}.json`;
      const actual = readJson(view, path);
      const expected = readJson(peer, path);
      actual.subject.history = stripHistoryIdentity(actual.subject.history);
      expected.subject.history = stripHistoryIdentity(expected.subject.history);
      assert.deepEqual(actual, expected);
      const dsp = actual.subject.documents.find(document => document.path === "companions/dsp.json");
      assert.equal(dsp.sha256, (await view.readMember(dsp.path).identify()).sha256);
    }
    await checkFixedKernelDsp(view, kernel);
    assert.deepEqual(view.inspectAudioVisit("fade-plan", "fade-repeat", 512).groups, [{ groupId: "room-group", compId, source }]);
    const restored = await restoreCandidateHistorySnapshot(bytes, limits, `before-visit-${mode}`, limits);
    assert.deepEqual(restored.output.copyBytes(), before.copyBytes());
  }
  const original = await restoreCandidateHistorySnapshot(cleared.copyBytes(), limits, setReview.historyId, limits);
  assert.deepEqual(original.output.copyBytes(), project.original.copyBytes());
  const competitor = await set(selected.copyBytes(), selectedIdentity, null, reviewFor("silence"));
  await checkRevisionGuardedEdit({ database: join(directory, "visit-comp-evidence-js.sqlite"), limits, original: selected,
    expectedBytes: cleared.copyBytes(), competitor, historyId: clearReview.historyId, stage: clear,
    verify: async (archive, state) => {
      const view = await inspectEditionOstfp(archive.copyBytes(), limits);
      const [compId, source] = { edited: ["room-comp", "saved"], original: ["alternate-comp", "visit"], rival: [null, "visit"] }[state];
      assert.deepEqual(view.inspectAudioVisit("fade-plan", "fade-repeat", 512).groups,
        [{ groupId: "room-group", compId, source }]);
      await checkFixedKernelDsp(view, kernel);
    },
  });
}

async function checkFixedKernelDsp(view, originalKernel) {
  const dsp = JSON.parse(Buffer.from(view.readMember("companions/dsp.json").copyBytes()));
  assert.equal(dsp.productionSha256, (await view.readMember("mix/production.json").identify()).sha256);
  assert.deepEqual(view.resolveResource("mix/production.json", "productionAsset", "alternate-room").copyBytes(), originalKernel);
  const signal = Buffer.alloc(16);
  signal.writeDoubleLE(1, 0);
  signal.writeDoubleLE(-0.5, 8);
  const result = await renderPortableDspSerial(view, "fixed-kernel", signal, {
    sampleRateHz: 48_000, channels: 1, includeTail: false, maxFrames: 2, maxNodeSamples: 2, maxDelaySamples: 1,
  });
  assert.equal(result.status, "complete");
  const samples = Buffer.from(result.output.copyBytes());
  assert.deepEqual([samples.readDoubleLE(0), samples.readDoubleLE(8)], [-1 / 64, 1 / 128]);
}

async function checkVisitCompDetachedDsp(limits) {
  const input = await readFile(join(directory, "visit-dsp-input.ostfp"));
  const project = await inspectEditionOstfp(input, limits);
  const set = async (bytes, before) => stageOstfpAudioVisitCompSelection(bytes, await before.original.identify(), limits,
    "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512);
  const selected = await set(input, project);
  const cleared = await clearOstfpAudioVisitCompSelection(selected.copyBytes(), await selected.identify(), limits,
    "room-group", "fade-plan", "fade-repeat", 512);
  const kernel = project.readMember("recordings/alternate-room.wav").copyBytes();
  for (const [label, archive, compId] of [["input", project.original, "room-comp"], ["set", selected, "alternate-comp"],
    ["clear", cleared, "room-comp"]]) {
    assert.deepEqual(Buffer.from(archive.copyBytes()), await readFile(join(directory, `visit-dsp-${label}.ostfp`)));
    const view = await inspectEditionOstfp(archive.copyBytes(), limits);
    assert.equal(view.inspectAudioVisit("fade-plan", "fade-repeat", 512).groups[0].compId, compId);
    await checkFixedKernelDsp(view, kernel);
  }
  for (const [label, code] of [["sidechain", "SDK.UNSUPPORTED_FORMAT"], ["missing-pin", "SDK.UNRESOLVED_RESOURCE"]]) {
    const bytes = await readFile(join(directory, `visit-dsp-${label}.ostfp`));
    const before = await inspectEditionOstfp(bytes, limits);
    await assert.rejects(set(bytes, before), failure => failure.diagnostic?.code === code);
  }
}

async function checkVisitCompRoutedDsp(limits) {
  const original = (await inspectEditionOstfp(await readFile(join(directory, "visit-routed-dsp-input.ostfp")), limits)).original;
  const select = async (archive, comp) => stageOstfpAudioVisitCompSelection(archive.copyBytes(), await archive.identify(), limits,
    "room-group", "fade-plan", "fade-repeat", comp, 512);
  const selected = await select(original, "alternate-comp");
  const silent = await select(selected, null);
  const cleared = await clearOstfpAudioVisitCompSelection(silent.copyBytes(), await silent.identify(), limits,
    "room-group", "fade-plan", "fade-repeat", 512);
  for (const [label, archive, asset, expected] of [["input", original, "room", -1 / 4096], ["set", selected, "alternate-room", 1 / 4096],
    ["silence", silent, null, 0], ["clear", cleared, "room", -1 / 4096]]) {
    assert.deepEqual(Buffer.from(archive.copyBytes()), await readFile(join(directory, `visit-routed-dsp-${label}.ostfp`)));
    const view = await inspectEditionOstfp(archive.copyBytes(), limits);
    const [device] = view.portableDeviceDependencies;
    const [slot] = view.inspectProductionDeviceChain("room-track");
    assert.deepEqual([device.deviceId, device.graphId, device.status, slot.deviceId], ["room-filter", "fixed-kernel", "mapped", "room-filter"]);
    assert.deepEqual([device.routing.channelId, device.routing.slotStatus], ["room-track", "mapped"]);
    assert.ok(view.productionRouting.edges.some(edge => edge.kind === "output" && edge.sourceChannelId === "room-track" && edge.targetChannelId === "master"));
    const point = view.inspectVisitPlayback("fade-plan", "fade-repeat", 0, 512);
    const playing = new Set(point.playback.regions.filter(region => region.channelId === "room-track" && !region.regionMuted && region.status === "bound")
      .map(region => region.id));
    const inputs = view.inspectAudioVisit("fade-plan", "fade-repeat", 512).slices.filter(row => row.segmentIndex === 0 && playing.has(row.regionId));
    let sample = 0;
    if (asset === null) {
      assert.equal(inputs.length, 0);
    } else {
      assert.equal(inputs.length, 1);
      const [slice] = inputs;
      assert.equal(slice.assetId, asset);
      assert.equal(slice.phase.status, "integrated");
      assert.equal(BigInt(slice.phase.start.numerator), 2n * BigInt(slice.phase.start.denominator));
      const wav = view.resolveResource("mix/production.json", "productionAsset", slice.assetId);
      const shape = inspectPcmWave(wav);
      assert.deepEqual([shape.sampleRate, shape.channels, shape.bits], [48_000, 1, 16]);
      sample = Buffer.from(wav.copyBytes()).readInt16LE(shape.dataOffset + 4) / 32768;
    }
    const signal = Buffer.alloc(8);
    signal.writeDoubleLE(sample);
    const rendered = await renderPortableDspSerial(view, device.graphId, signal, {
      sampleRateHz: 48_000, channels: 1, includeTail: false, maxFrames: 1, maxNodeSamples: 2, maxDelaySamples: 2,
    });
    assert.equal(rendered.status, "complete");
    assert.ok(Buffer.from(rendered.output.copyBytes()).readDoubleLE(0) === expected);
    const pcm = await renderRoutedVisitFixture(view, limits);
    assert.deepEqual(pcm, await readFile(join(directory, `visit-routed-dsp-${label}.pcm`)));
  }
  const chainOutputs = new Set();
  for (const [label, expectedOrder, bypass] of [["ordered", ["boost", "skip", "clip", "room-filter"], true],
    ["reversed", ["clip", "skip", "boost", "room-filter"], true], ["unbypassed", ["boost", "skip", "clip", "room-filter"], false]]) {
    const input = await inspectEditionOstfp(await readFile(join(directory, `visit-chain-${label}-input.ostfp`)), limits);
    const candidate = await select(input.original, "alternate-comp");
    assert.deepEqual(Buffer.from(candidate.copyBytes()), await readFile(join(directory, `visit-chain-${label}-set.ostfp`)));
    const view = await inspectEditionOstfp(candidate.copyBytes(), limits);
    const chain = view.inspectProductionDeviceChain("room-track");
    assert.deepEqual(chain.map(slot => slot.deviceId), expectedOrder);
    assert.deepEqual(chain.filter(slot => slot.bypass).map(slot => slot.deviceId), bypass ? ["skip"] : []);
    const pcm = await renderRoutedVisitFixture(view, limits);
    assert.deepEqual(pcm, await readFile(join(directory, `visit-chain-${label}.pcm`)));
    chainOutputs.add(pcm.toString("hex"));
    if (label === "ordered") {
      const before = await renderRoutedVisitFixture(input, limits);
      assert.deepEqual(pcm.subarray(0, 55 * 4), before.subarray(0, 55 * 4));
      assert.notDeepEqual(pcm.subarray(55 * 4), before.subarray(55 * 4));
    }
  }
  assert.equal(chainOutputs.size, 3);
  const bad = await inspectEditionOstfp(await readFile(join(directory, "visit-routed-dsp-width.ostfp")), limits);
  await assert.rejects(select(bad.original, "alternate-comp"), failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
}

async function checkReviewedVisitChain(limits) {
  const original = (await inspectEditionOstfp(await readFile(join(directory, "visit-chain-reviewed-input.ostfp")), limits)).original;
  const review = operation => ({ historyId: `chain-before-${operation}`, historyPath: `history/chain-before-${operation}.ostfp`,
    newIds: { generation: `chain-${operation}-generation`, reproducibility: `chain-${operation}-reproducibility` },
    maxDocumentBytes: 16_000 });
  const select = async (archive, comp, operation) => stageOstfpAudioVisitCompSelection(archive.copyBytes(), await archive.identify(),
    limits, "room-group", "fade-plan", "fade-repeat", comp, 512, review(operation));
  const selected = await select(original, "alternate-comp", "set");
  const selectedIdentity = await selected.identify();
  const clearReview = review("clear");
  const clear = snapshot => clearOstfpAudioVisitCompSelection(snapshot.copyBytes(), selectedIdentity, limits,
    "room-group", "fade-plan", "fade-repeat", 512, clearReview);
  const cleared = await clear(selected);
  const rival = await select(selected, null, "silence");
  const restored = await restoreCandidateHistorySnapshot(cleared.copyBytes(), limits, review("set").historyId, limits);
  assert.deepEqual(restored.output.copyBytes(), original.copyBytes());
  const originalView = await inspectEditionOstfp(original.copyBytes(), limits);
  const kernel = originalView.readMember("recordings/alternate-room.wav").copyBytes();

  const verify = async (snapshot, state) => {
    const view = await inspectEditionOstfp(snapshot.copyBytes(), limits);
    const [compId, source, pcm] = {
      edited: ["room-comp", "saved", "default"], original: ["alternate-comp", "visit", "alternate"], rival: [null, "visit", "silence"],
    }[state];
    assert.deepEqual(view.inspectAudioVisit("fade-plan", "fade-repeat", 512).groups, [{ groupId: "room-group", compId, source }]);
    const chain = view.inspectProductionDeviceChain("room-track");
    assert.deepEqual(chain.map(slot => slot.deviceId), ["boost", "skip", "clip", "room-filter"]);
    assert.deepEqual(chain.filter(slot => slot.bypass).map(slot => slot.deviceId), ["skip"]);
    const path = "companions/dsp.json";
    const dsp = view.readMember(path);
    assert.equal(JSON.parse(Buffer.from(dsp.copyBytes())).productionSha256, (await view.readMember("mix/production.json").identify()).sha256);
    const dspHash = (await dsp.identify()).sha256;
    for (const role of ["generation", "reproducibility"]) {
      const evidence = JSON.parse(Buffer.from(view.readMember(`evidence/${role}.json`).copyBytes()));
      assert.equal(evidence.subject.documents.find(document => document.path === path).sha256, dspHash);
    }
    assert.deepEqual(view.readMember("recordings/alternate-room.wav").copyBytes(), kernel);
    assert.deepEqual(await renderRoutedVisitFixture(view, limits), await readFile(join(directory, `visit-chain-reviewed-${pcm}.pcm`)));
  };
  await verify(cleared, "edited");
  await checkRevisionGuardedEdit({ database: join(directory, "visit-chain-reviewed-js.sqlite"), limits, original: selected,
    expectedBytes: cleared.copyBytes(), competitor: rival, historyId: clearReview.historyId, stage: clear, verify });
}

async function checkVisitSidechainDetector(limits) {
  const results = new Map();
  const outputs = new Map();
  const readArchive = async label => ByteSequence.capture(await readFile(join(directory, `visit-sidechain-${label}.ostfp`)), limits.maxArchiveBytes);
  const clear = async snapshot => clearOstfpAudioVisitCompSelection(snapshot.copyBytes(), await snapshot.identify(), limits,
    "room-group", "fade-plan", "fade-repeat", 512);
  for (const [label, tap, muted, follow, enabled, comp, gate] of [
    ["pre-ignore-mute", "preFader", true, false, true, "alternate-comp", "passes"],
    ["post-gain", "postFader", false, true, true, "alternate-comp", "passes"],
    ["follow-mute", "preFader", true, true, true, "alternate-comp", "muted"],
    ["disabled", "preFader", false, false, false, "alternate-comp", "disabled"],
    ["silent-repeat", "preFader", true, false, true, null, "passes"],
    ["cleared", "preFader", true, false, true, "room-comp", "passes"],
    ["stereo-original", "preFader", true, false, true, "alternate-comp", "passes"],
    ["stereo-silent-repeat", "preFader", true, false, true, null, "passes"],
    ["stereo-cleared", "preFader", true, false, true, "room-comp", "passes"],
    ["stereo-mono-key-open", "preFader", true, false, true, "alternate-comp", "passes"],
    ["stereo-mono-key-silent-repeat", "preFader", true, false, true, null, "passes"],
    ["stereo-mono-key-cleared", "preFader", true, false, true, "room-comp", "passes"],
    ["stereo-mono-key-release-open", "preFader", true, false, true, "alternate-comp", "passes"],
    ["stereo-mono-key-release-silent-repeat", "preFader", true, false, true, null, "passes"],
    ["stereo-mono-key-release-cleared", "preFader", true, false, true, "room-comp", "passes"],
    ["insert-pre", "preFader", true, false, true, "alternate-comp", "passes"],
    ["insert-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["insert-bypassed", "preFader", true, false, true, "alternate-comp", "passes"],
    ["insert-silent-repeat", "preFader", true, false, true, null, "passes"],
    ["insert-cleared", "preFader", true, false, true, "room-comp", "passes"],
    ["clip-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["clip-reversed", "postFader", false, true, true, "alternate-comp", "passes"],
    ["clip-bypassed", "postFader", false, true, true, "alternate-comp", "passes"],
    ["clip-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["clip-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-resource-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-resource-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-resource-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-wav-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-wav-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-wav-stereo-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-shared", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-wav-stereo-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-wav-stereo-pan-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-wav-stereo-pan-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-wav-stereo-pan-automation-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-wav-stereo-pan-automation-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-wav-stereo-pan-automation-gain-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-boundaries-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-boundaries-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-boundaries-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["fir-wav-stereo-pan-automation-gain-linear-boundaries-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-alternate", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-default", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-silent-repeat", "postFader", false, true, true, null, "passes"],
    ["stereo-track-mute-ignore", "preFader", false, false, true, "alternate-comp", "passes"],
    ["stereo-track-mute-follow", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-track-mute-cleared", "preFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-track-mute", "postFader", false, false, true, "alternate-comp", "passes"],
    ["stereo-bus-send-track-mute", "postFader", false, false, true, "alternate-comp", "passes"],
    ["stereo-track-mute-contiguous-ignore", "preFader", false, false, true, "alternate-comp", "passes"],
    ["stereo-track-mute-contiguous-follow", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-track-mute-contiguous-cleared", "preFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-send-contiguous-open", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-contiguous-disabled", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-contiguous-joint", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-contiguous-joint-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-contiguous-open", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-contiguous-muted", "postFader", true, true, true, "alternate-comp", "passes"],
    ["stereo-bus-contiguous-track-mute", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-muted-room", "postFader", true, true, true, "room-comp", "passes"],
    ["stereo-bus-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-pan-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-muted-ignore", "preFader", false, false, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-muted-follow", "preFader", false, true, true, "alternate-comp", "muted"],
    ["stereo-bus-mute-auto-ignore", "preFader", false, false, true, "alternate-comp", "passes"],
    ["stereo-bus-mute-auto-follow", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-mute-auto-cleared", "preFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-pan-muted-cleared", "preFader", false, false, true, "room-comp", "passes"],
    ["stereo-bus-pan-step-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-linear-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-linear-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-linear-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-input-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-input-linear-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-linear-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-clip-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-clip-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-clip-bypassed", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-clip-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-input-fir-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-fir-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-fir-silent", "postFader", false, true, true, null, "passes"],
    ["stereo-bus-input-fir-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-input-chain-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-chain-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-chain-reversed", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-chain-bypass-gain", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-input-chain-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-pan-clip-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-clip-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-clip-bypassed", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-pan-clip-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-three-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-three-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-three-muted", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-three-silent", "postFader", false, true, true, null, "passes"],
    ["stereo-region-fir-control", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-region-fir-layer-open", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-region-fir-layer-muted", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-region-fir-layer-muted-cleared", "preFader", false, true, true, "room-comp", "passes"],
    ["stereo-region-fir-fit", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-region-fir-fit-cleared", "preFader", false, true, true, "room-comp", "passes"],
    ["stereo-region-fir-linear", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-region-fir-linear-cleared", "preFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-three-region-automation", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-three-region-automation-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-three-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-nested-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-nested-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-nested-muted", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-nested-silent", "postFader", false, true, true, null, "passes"],
    ["stereo-bus-nested-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-nested-mute-auto", "postFader", false, false, true, "alternate-comp", "passes"],
    ["stereo-bus-nested-mute-auto-cleared", "postFader", false, false, true, "room-comp", "passes"],
    ["stereo-bus-nested-automation", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-pre", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-disabled", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-muted", "postFader", true, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-pre-muted", "postFader", true, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-silent", "postFader", false, true, true, null, "passes"],
    ["stereo-bus-send-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-send-auto-step", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-auto-linear", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-send-auto-silent", "postFader", false, true, true, null, "passes"],
    ["stereo-bus-send-auto-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["mono-bus-clip-pre", "preFader", false, true, true, "alternate-comp", "passes"],
    ["mono-bus-clip-post", "postFader", false, true, true, "alternate-comp", "passes"],
    ["mono-bus-clip-bypassed", "postFader", false, true, true, "alternate-comp", "passes"],
    ["mono-bus-mute-room", "postFader", true, true, true, "alternate-comp", "passes"],
    ["mono-bus-mute-take", "postFader", false, true, true, "alternate-comp", "passes"],
    ["mono-bus-clip-silent", "postFader", false, true, true, null, "passes"],
    ["mono-bus-clip-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["stereo-bus-mixed-unity", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-mixed-power", "postFader", false, true, true, "alternate-comp", "passes"],
    ["stereo-bus-mixed-silent", "postFader", false, true, true, null, "passes"],
    ["stereo-bus-mixed-cleared", "postFader", false, true, true, "room-comp", "passes"],
    ["mono-bus-downmix-average", "postFader", false, true, true, "alternate-comp", "passes"],
    ["mono-bus-downmix-power", "postFader", false, true, true, "alternate-comp", "passes"],
    ["mono-bus-downmix-silent", "postFader", false, true, true, null, "passes"],
    ["mono-bus-downmix-cleared", "postFader", false, true, true, "room-comp", "passes"],
  ]) {
    const monoBus = label.startsWith("mono-bus-");
    const downmix = label.startsWith("mono-bus-downmix-");
    const powerDownmix = label === "mono-bus-downmix-power";
    const mixedBus = label.startsWith("stereo-bus-mixed-");
    const powerPan = label === "stereo-bus-mixed-power";
    const bus = monoBus || label.startsWith("stereo-bus-");
    const takeMuted = label === "mono-bus-mute-take";
    const nested = label.startsWith("stereo-bus-nested-");
    const innerMuted = label === "stereo-bus-nested-muted";
    const innerAutomated = label === "stereo-bus-nested-automation";
    const innerMuteAutomated = label.startsWith("stereo-bus-nested-mute-auto");
    const sendInput = label.startsWith("stereo-bus-send-");
    const sendAutomated = label.startsWith("stereo-bus-send-auto-");
    const sendLinear = sendAutomated && label !== "stereo-bus-send-auto-step";
    const contiguousSend = label.startsWith("stereo-bus-send-contiguous-");
    const simultaneousSend = label.startsWith("stereo-bus-send-contiguous-joint");
    const sendPre = contiguousSend ||
      ["stereo-bus-send-pre", "stereo-bus-send-pre-muted", "stereo-bus-send-track-mute"].includes(label);
    const sendEnabled = !sendAutomated && !simultaneousSend &&
      !["stereo-bus-send-disabled", "stereo-bus-send-contiguous-disabled"].includes(label);
    const threeInputs = nested || sendInput || label.startsWith("stereo-bus-three-");
    const thirdMuted = label === "stereo-bus-three-muted";
    const thirdAutomated = label.startsWith("stereo-bus-three-region-automation");
    const busClip = label.startsWith("stereo-bus-pan-clip-") || label.startsWith("mono-bus-clip-");
    const inputAutomated = label.startsWith("stereo-bus-input-");
    const inputChain = label.startsWith("stereo-bus-input-chain-");
    const inputClip = inputChain || label.startsWith("stereo-bus-input-clip-");
    const inputFir = label.startsWith("stereo-bus-input-fir-");
    const inputEffect = inputFir ? "bus-input-fir" : inputClip ? "bus-input-clip" : null;
    const inputOrder = inputEffect ? [inputEffect] : [];
    if (inputChain) inputOrder.unshift("bus-input-gain");
    if (label === "stereo-bus-input-chain-reversed") inputOrder.reverse();
    const inputBypass = {
      "stereo-bus-input-clip-bypassed": "bus-input-clip",
      "stereo-bus-input-chain-bypass-gain": "bus-input-gain",
    }[label];
    const busLinear = label.startsWith("stereo-bus-pan-linear-") || label.startsWith("stereo-bus-input-linear-");
    const busAutomated = busLinear || label === "stereo-bus-pan-step-post" || inputAutomated || innerAutomated;
    const busPan = label.startsWith("stereo-bus-pan-") ? 0.5 : 0;
    const busMuted = label.startsWith("stereo-bus-pan-muted-") || innerMuteAutomated;
    const busMuteAutomated = label.startsWith("stereo-bus-mute-auto-");
    const trackMuteAutomated = simultaneousSend || label.startsWith("stereo-track-mute-") ||
      ["stereo-bus-track-mute", "stereo-bus-send-track-mute", "stereo-bus-contiguous-track-mute"].includes(label);
    const contiguous = label.includes("-contiguous-");
    const detectorMuteAutomated = busMuteAutomated || (trackMuteAutomated && !bus);
    const regionFir = label.startsWith("stereo-region-fir-");
    const layeredRegions = label.startsWith("stereo-region-fir-layer-");
    const muteFitLayer = label.startsWith("stereo-region-fir-layer-muted");
    const regionFit = label.startsWith("stereo-region-fir-fit");
    const regionFirLinear = regionFit || label.startsWith("stereo-region-fir-linear");
    const detectorSource = regionFir ? "take-track" : bus ? "key-bus" : "room-track";
    const controlChannel = inputAutomated ? "room-track" : innerAutomated ? "inner-bus" : detectorSource;
    const stereoWav = label.startsWith("fir-wav-stereo-");
    const channels = stereoWav || label.startsWith("stereo-") ? 2 : 1;
    const detectorWidth = label.startsWith("stereo-mono-key-") ? 1 : channels;
    const sourcePan = label.startsWith("fir-wav-stereo-pan-") ? 0.5 : 0;
    const automatedPan = busAutomated || label.startsWith("fir-wav-stereo-pan-automation-");
    const automatedGain = busAutomated || label.startsWith("fir-wav-stereo-pan-automation-gain-");
    const linear = busLinear || label.startsWith("fir-wav-stereo-pan-automation-gain-linear-");
    const linearBoundaries = busLinear || label.startsWith("fir-wav-stereo-pan-automation-gain-linear-boundaries-");
    const parallel = inputFir || (stereoWav && label !== "fir-wav-stereo-shared");
    const firTaps = [[1, 0.75], parallel ? [0.5, -0.25] : [1, 0.75]];
    const clip = label.startsWith("clip-");
    const fir = regionFir || label.startsWith("fir-");
    const boundFir = label.startsWith("fir-resource-");
    const wavFir = inputFir || label.startsWith("fir-wav-");
    const thresholdDb = fir ? -96 : -24;
    const releaseFrames = label.startsWith("stereo-mono-key-release-") ? 8 : 0;
    const insert = clip || label.startsWith("insert-");
    const sourceOrder = fir ? ["source-fir"] : insert ? ["source-gain"] : [];
    if (clip) sourceOrder.push("source-clip");
    if (label === "clip-reversed") sourceOrder.reverse();
    const bypassed = { "insert-bypassed": "source-gain", "clip-bypassed": "source-clip",
      "stereo-bus-pan-clip-bypassed": "bus-mix-clip", "mono-bus-clip-bypassed": "bus-mix-clip" }[label];
    const clearedOverride = label.endsWith("cleared");
    const mainFrame = [0.25, 0.125].slice(0, channels);
    const main = Buffer.alloc(110 * channels * 8);
    for (let index = 0; index < 110 * channels; index++) main.writeDoubleLE(mainFrame[index % channels], index * 8);
    const renderOptions = { sampleRateHz: 48_000, channels, includeTail: false, maxFrames: 110,
      maxNodeSamples: (detectorWidth !== channels ? 330 : 220) * channels, maxDelaySamples: 0 };
    const expectedArchive = await readArchive(label);
    let archive = expectedArchive;
    if (clearedOverride) {
      const [originalLabel, rivalLabel] = {
        cleared: ["pre-ignore-mute", "silent-repeat"],
        "stereo-cleared": ["stereo-original", "stereo-silent-repeat"],
        "stereo-mono-key-cleared": ["stereo-mono-key-open", "stereo-mono-key-silent-repeat"],
        "stereo-mono-key-release-cleared": ["stereo-mono-key-release-open", "stereo-mono-key-release-silent-repeat"],
        "stereo-track-mute-contiguous-cleared": ["stereo-track-mute-contiguous-follow", "stereo-track-mute-contiguous-ignore"],
        "stereo-track-mute-cleared": ["stereo-track-mute-follow", "stereo-track-mute-ignore"],
        "stereo-bus-cleared": ["stereo-bus-alternate", "stereo-bus-silent-repeat"],
        "stereo-bus-mute-auto-cleared": ["stereo-bus-mute-auto-follow", "stereo-bus-mute-auto-ignore"],
        "stereo-bus-pan-muted-cleared": ["stereo-bus-pan-muted-ignore", "stereo-bus-pan-muted-follow"],
        "stereo-bus-pan-linear-cleared": ["stereo-bus-pan-linear-post", "stereo-bus-pan-step-post"],
        "stereo-bus-input-cleared": ["stereo-bus-input-post", "stereo-bus-input-pre"],
        "stereo-bus-input-clip-cleared": ["stereo-bus-input-clip-post", "stereo-bus-input-clip-bypassed"],
        "stereo-bus-input-fir-cleared": ["stereo-bus-input-fir-post", "stereo-bus-input-fir-silent"],
        "stereo-bus-input-chain-cleared": ["stereo-bus-input-chain-post", "stereo-bus-input-chain-reversed"],
        "stereo-bus-pan-clip-cleared": ["stereo-bus-pan-clip-post", "stereo-bus-pan-clip-bypassed"],
        "stereo-region-fir-layer-muted-cleared": ["stereo-region-fir-layer-muted", "stereo-region-fir-layer-open"],
        "stereo-region-fir-fit-cleared": ["stereo-region-fir-fit", "stereo-region-fir-control"],
        "stereo-region-fir-linear-cleared": ["stereo-region-fir-linear", "stereo-region-fir-control"],
        "stereo-bus-three-region-automation-cleared": ["stereo-bus-three-region-automation", "stereo-bus-three-muted"],
        "stereo-bus-three-cleared": ["stereo-bus-three-post", "stereo-bus-three-silent"],
        "stereo-bus-nested-mute-auto-cleared": ["stereo-bus-nested-mute-auto", "stereo-bus-nested-muted"],
        "stereo-bus-nested-cleared": ["stereo-bus-nested-post", "stereo-bus-nested-silent"],
        "stereo-bus-send-contiguous-joint-cleared": ["stereo-bus-send-contiguous-joint", "stereo-bus-send-contiguous-disabled"],
        "stereo-bus-send-cleared": ["stereo-bus-send-post", "stereo-bus-send-silent"],
        "stereo-bus-send-auto-cleared": ["stereo-bus-send-auto-linear", "stereo-bus-send-auto-silent"],
        "mono-bus-clip-cleared": ["mono-bus-clip-post", "mono-bus-clip-silent"],
        "stereo-bus-mixed-cleared": ["stereo-bus-mixed-unity", "stereo-bus-mixed-silent"],
        "mono-bus-downmix-cleared": ["mono-bus-downmix-average", "mono-bus-downmix-silent"],
        "insert-cleared": ["insert-pre", "insert-silent-repeat"],
        "clip-cleared": ["clip-post", "clip-silent-repeat"],
        "fir-cleared": ["fir-post", "fir-silent-repeat"],
        "fir-resource-cleared": ["fir-resource-post", "fir-resource-silent-repeat"],
        "fir-wav-cleared": ["fir-wav-post", "fir-wav-silent-repeat"],
        "fir-wav-stereo-cleared": ["fir-wav-stereo-post", "fir-wav-stereo-silent-repeat"],
        "fir-wav-stereo-pan-cleared": ["fir-wav-stereo-pan-post", "fir-wav-stereo-pan-silent-repeat"],
        "fir-wav-stereo-pan-automation-cleared": ["fir-wav-stereo-pan-automation-post", "fir-wav-stereo-pan-automation-silent-repeat"],
        "fir-wav-stereo-pan-automation-gain-cleared": ["fir-wav-stereo-pan-automation-gain-post", "fir-wav-stereo-pan-automation-gain-silent-repeat"],
        "fir-wav-stereo-pan-automation-gain-linear-cleared": [
          "fir-wav-stereo-pan-automation-gain-linear-post", "fir-wav-stereo-pan-automation-gain-linear-silent-repeat",
        ],
        "fir-wav-stereo-pan-automation-gain-linear-boundaries-cleared": [
          "fir-wav-stereo-pan-automation-gain-linear-boundaries-post", "fir-wav-stereo-pan-automation-gain-linear-boundaries-silent-repeat",
        ],
      }[label];
      const original = await readArchive(originalLabel);
      archive = await clear(original);
      assert.deepEqual(archive.copyBytes(), expectedArchive.copyBytes());
      await checkRevisionGuardedEdit({ database: join(directory, `visit-sidechain-${label}-js.sqlite`), limits, original,
        expectedBytes: archive.copyBytes(), competitor: await readArchive(rivalLabel), historyId: null, stage: clear });
      if (label === "stereo-bus-cleared") {
        const silent = await stageOstfpAudioVisitCompSelection(archive.copyBytes(), await archive.identify(), limits,
          "room-group", "fade-plan", "fade-repeat", null, 512);
        assert.deepEqual(silent.copyBytes(), (await readArchive("stereo-bus-staged-silence")).copyBytes());
        const silentView = await inspectEditionOstfp(silent.copyBytes(), limits);
        assert.deepEqual(silentView.inspectAudioVisit("fade-plan", "fade-repeat", 512).groups,
          [{ groupId: "room-group", compId: null, source: "visit" }]);
        await assert.rejects(clear(await readArchive("stereo-bus-nested")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /two audio routes/.test(failure.message));
      } else if (label === "stereo-mono-key-cleared") {
        const mismatch = await readArchive("stereo-source-mono-port");
        const invalid = await inspectEditionOstfp(mismatch.copyBytes(), limits);
        const device = invalid.portableDeviceDependencies.find(row => row.deviceId === "key-comp");
        assert.equal(device.routing.sidechains[0].status, "width-mismatch");
        await assert.rejects(clear(mismatch),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /width-matched sidechain/.test(failure.message));
      } else if (mixedBus) {
        const mismatch = await readArchive("stereo-bus-mixed-port-mismatch");
        const invalid = await inspectEditionOstfp(mismatch.copyBytes(), limits);
        const device = invalid.portableDeviceDependencies.find(row => row.deviceId === "key-comp");
        assert.equal(device.routing.sidechains[0].status, "width-mismatch");
        await assert.rejects(clear(mismatch),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /width-matched sidechain/.test(failure.message));
      } else if (downmix) {
        const mismatch = await readArchive("mono-bus-downmix-port-mismatch");
        const invalid = await inspectEditionOstfp(mismatch.copyBytes(), limits);
        const device = invalid.portableDeviceDependencies.find(row => row.deviceId === "key-comp");
        assert.equal(device.routing.sidechains[0].status, "width-mismatch");
        await assert.rejects(clear(mismatch),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /width-matched sidechain/.test(failure.message));
      } else if (sendAutomated) {
        await assert.rejects(clear(await readArchive("stereo-bus-send-auto-unrelated")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /their Sends/.test(failure.message));
      } else if (nested) {
        await assert.rejects(clear(await readArchive("stereo-bus-nested-cycle")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /unambiguous Production routing/.test(failure.message));
      } else if (regionFit) {
        for (const [suffix, code] of [["preserve", "SDK.UNSUPPORTED_FORMAT"], ["invalid-crop", "SDK.INVALID_STRUCTURE"]]) {
          await assert.rejects(clear(await readArchive(`stereo-region-fir-fit-${suffix}`)),
            failure => failure.diagnostic?.code === code);
        }
      } else if (thirdAutomated) {
        for (const [suffix, code] of [["managed", "SDK.INVALID_MANIFEST"], ["unrelated", "SDK.UNSUPPORTED_FORMAT"]]) {
          await assert.rejects(clear(await readArchive(`stereo-bus-three-region-${suffix}`)),
            failure => failure.diagnostic?.code === code);
        }
      } else if (threeInputs && !sendInput) {
        const shared = await clear(await readArchive("stereo-bus-three-shared"));
        assert.deepEqual(shared.copyBytes(), (await readArchive("stereo-bus-three-shared-cleared")).copyBytes());
        const sharedView = await inspectEditionOstfp(shared.copyBytes(), limits);
        assert.equal(sharedView.inspectProductionSidechain("room-key").tapPoint, "postFader");
        const secondKey = sharedView.inspectProductionSidechain("second-key");
        assert.equal(secondKey.tapPoint, "preFader");
        assert.equal(secondKey.sourceChannelId, "key-bus");
        await assert.rejects(clear(await readArchive("stereo-bus-three-budget")),
          failure => failure.diagnostic?.code === "SDK.RESOURCE_LIMIT" && /routing check limit/.test(failure.message));
      } else if (busClip) {
        await assert.rejects(clear(await readArchive("stereo-bus-pan-clip-tanh")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /detector source effects/.test(failure.message));
        await assert.rejects(clear(await readArchive("stereo-bus-pan-clip-unrelated")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /Audio Tracks or detector Buses/.test(failure.message));
      } else if (inputFir) {
        const unbound = await readArchive("stereo-bus-input-fir-unbound");
        await assert.rejects(clear(unbound), failure => failure.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
        const overBudget = await readArchive("stereo-bus-input-fir-budget");
        await assert.rejects(clear(overBudget),
          failure => failure.diagnostic?.code === "SDK.RESOURCE_LIMIT" && /DSP dependency/.test(failure.message));
      } else if (inputClip) {
        await assert.rejects(clear(await readArchive("stereo-bus-input-tanh")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /detector source effects/.test(failure.message));
      } else if (busLinear || inputAutomated) {
        await assert.rejects(clear(await readArchive("stereo-bus-automated-target")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /gain, pan, and mute/.test(failure.message));
      } else if (label === "insert-cleared") {
        await assert.rejects(clear(await readArchive("insert-unsupported")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /detector source effects/.test(failure.message));
      } else if (automatedGain) {
        await assert.rejects(clear(await readArchive("fir-wav-stereo-pan-automation-gain-unrelated")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
      } else if (automatedPan) {
        await assert.rejects(clear(await readArchive("fir-wav-stereo-pan-automation-unrelated-mute")),
          failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /gain, pan, and mute/.test(failure.message));
        const missingPoints = await readArchive("fir-wav-stereo-pan-automation-missing-points");
        await assert.rejects(clear(missingPoints), failure => failure.diagnostic?.code === "SDK.INVALID_STRUCTURE");
      } else if (stereoWav) {
        await assert.rejects(clear(await readArchive("fir-wav-stereo-width")),
          failure => failure.diagnostic?.code === "SDK.INVALID_STRUCTURE" && /Audio-asset FIR/.test(failure.message));
      } else if (wavFir) {
        for (const mismatch of ["range", "sample-rate", "width"]) {
          await assert.rejects(clear(await readArchive(`fir-wav-${mismatch}`)),
            failure => failure.diagnostic?.code === "SDK.INVALID_STRUCTURE" && /Audio-asset FIR/.test(failure.message));
        }
      } else if (boundFir) {
        for (const [label, code] of [["unbound", "SDK.UNRESOLVED_RESOURCE"], ["count-mismatch", "SDK.INVALID_STRUCTURE"],
          ["nonfinite", "SDK.INVALID_STRUCTURE"]]) {
          const broken = await readArchive(`fir-resource-${label}`);
          const brokenView = await inspectEditionOstfp(broken.copyBytes(), limits);
          assert.equal(brokenView.readMember("resources/detector.f64le").byteLength, 16);
          await assert.rejects(clear(broken), failure => failure.diagnostic?.code === code);
        }
      } else if (fir) {
        await assert.rejects(clear(await readArchive("fir-budget")),
          failure => failure.diagnostic?.code === "SDK.RESOURCE_LIMIT" && /DSP dependency/.test(failure.message));
      } else if (label === "cleared") {
        await assert.rejects(clear(await readArchive("disconnected")), failure => failure.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
      } else if (channels === 2 && !bus) {
        const mismatch = await readArchive("stereo-mismatch");
        const mismatchView = await inspectEditionOstfp(mismatch.copyBytes(), limits);
        assert.equal(mismatchView.portableDeviceDependencies[0].routing.sidechains[0].status, "width-mismatch");
        await assert.rejects(clear(mismatch), failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
      }
    }
    const view = await inspectEditionOstfp(archive.copyBytes(), limits);
    if (innerAutomated) {
      const updated = await clear(view.original);
      assert.deepEqual(updated.copyBytes(), (await readArchive("stereo-bus-nested-automation-cleared")).copyBytes());
    }
    if (label === "stereo-track-mute-contiguous-ignore") {
      const [tempo] = view.inspectPlanSourceTicks("fade-plan", [24], 48_000, 64);
      assert.deepEqual(tempo, { outputFrame: 24, visitId: "fade-cut", segmentIndex: 0,
        sourceTick: { numerator: "509", denominator: "500" } });
    }
    if (label === "stereo-region-fir-fit") {
      const decimal = [
        ["48697700000000000257", "24000000000000000000"], ["32288300000000000003", "16000000000000000000"],
        ["106100000000000101", "7207500000000000075"], ["106100000000000101", "7207500000000000075"],
        ["71761700000000000497", "24000000000000000000"], ["368", "375"],
      ];
      const rounded = [
        ["486977", "240000"], ["322883", "160000"], ["1061", "72075"], ["1061", "72075"],
        ["717617", "240000"], ["368", "375"],
      ];
      for (const variant of ["decimal", "reordered", "rounded", "duplicate-ordinal"]) {
        const clockArchive = await readArchive(`plan-${variant}`);
        const clockView = await inspectEditionOstfp(clockArchive.copyBytes(), limits);
        assert.equal(clockView.playback, null);
        const query = () => clockView.inspectPlanSourceTicks("fade-plan", [79, 24, 55, 55, 109, 23], 48_000, 128);
        if (variant === "duplicate-ordinal") {
          assert.throws(query, failure => failure.diagnostic?.code === "SDK.INVALID_STRUCTURE");
          continue;
        }
        const mapped = query();
        assert.deepEqual(mapped.map(point => [point.outputFrame, point.visitId, point.segmentIndex]), [
          [79, "fade-repeat", 1], [24, "fade-cut", 1], [55, "fade-repeat", 0],
          [55, "fade-repeat", 0], [109, "fade-repeat", 1], [23, "fade-cut", 0],
        ]);
        assert.deepEqual(mapped.map(point => [point.sourceTick.numerator, point.sourceTick.denominator]),
          variant === "rounded" ? rounded : decimal);
        assert.deepEqual(clockView.original.copyBytes(), clockArchive.copyBytes());
      }
      const frameOrder = [79, 0, 55, 24, 55, 109];
      const points = view.inspectPlanSourceTicks("fade-plan", frameOrder, 48_000, 128);
      assert.deepEqual(points.map(point => point.outputFrame), frameOrder);
      const fields = point => [point.visitId, point.segmentIndex, point.sourceTick.numerator, point.sourceTick.denominator];
      assert.deepEqual(points.map(fields), [
        ["fade-repeat", 1, "507", "250"], ["fade-cut", 0, "0", "1"],
        ["fade-repeat", 0, "1", "75"], ["fade-cut", 1, "1009", "500"],
        ["fade-repeat", 0, "1", "75"], ["fade-repeat", 1, "747", "250"],
      ]);
      assert.ok(Object.isFrozen(points) && points.every(point => Object.isFrozen(point) && Object.isFrozen(point.sourceTick)));
      const exact = view.inspectPlanSourceTicks("fade-plan", [375, 875, 1250], 768_000, 128);
      assert.deepEqual(exact.map(fields), [["fade-cut", 1, "2", "1"], ["fade-repeat", 0, "0", "1"], ["fade-repeat", 1, "2", "1"]]);
      assert.deepEqual(view.inspectPlanSourceTicks("fade-plan", [], 48_000, 0), []);
      for (const [frames, rate, limit, code] of [
        [[110], 48_000, 128, "SDK.INVALID_ARGUMENT"], [[1750], 768_000, 128, "SDK.INVALID_ARGUMENT"],
        [[0, -1], 48_000, 128, "SDK.INVALID_ARGUMENT"], [[0], 0, 128, "SDK.INVALID_ARGUMENT"],
        [[0], 48_000, 1, "SDK.RESOURCE_LIMIT"],
      ]) {
        assert.throws(() => view.inspectPlanSourceTicks("fade-plan", frames, rate, limit),
          failure => failure.diagnostic?.code === code);
      }
      const phaseArchive = await readArchive("fit-frame-query");
      const phaseView = await inspectEditionOstfp(phaseArchive.copyBytes(), limits);
      const nativeArchive = await readArchive("native-frame-query");
      const nativeView = await inspectEditionOstfp(nativeArchive.copyBytes(), limits);
      assert.equal(nativeView.inspectNativeAudioRegionPlacement("take-region", 64).sampleRateHz, 44_100);
      const frames = [79, 31, 55, 23, 24, 0, 30, 54, 109, 78, 55];
      const nativePlan = nativeView.inspectPlanSourceTicks("fade-plan", frames, 48_000, 128);
      const nativeFrames = nativeView.inspectNativeAudioRegionFrames("take-region", nativePlan.map(point => point.sourceTick), 128);
      assert.deepEqual(nativeFrames.map(point => point && [point.numerator, point.denominator]), [
        ["143483", "2560"], null, ["2707", "512"], ["4181", "160"], ["35687", "640"], ["5", "1"],
        ["7843", "128"], null, null, ["67631", "2560"], ["2707", "512"],
      ]);
      assert.ok(Object.isFrozen(nativeFrames) && nativeFrames.filter(Boolean).every(Object.isFrozen));
      const asset = nativeView.resolveResource("mix/production.json", "productionAsset", "take");
      const wave = inspectPcmWave(asset);
      assert.ok(wave?.bits === 16 && wave.channels === 2 && wave.sampleRate === 44_100);
      const data = Buffer.from(asset.copyBytes());
      function renderNativeBlock(start, end) {
        const frames = Array.from({ length: end - start }, (_, index) => start + index);
        const plan = nativeView.inspectPlanSourceTicks("fade-plan", frames, 48_000, 256);
        const points = nativeView.inspectNativeAudioRegionFrames("take-region", plan.map(point => point.sourceTick), 256);
        const output = Buffer.alloc(4 * points.length);
        for (const [frame, point] of points.entries()) {
          if (point === null) continue;
          const index = Number(BigInt(point.numerator) / BigInt(point.denominator));
          assert.ok(index >= 5 && index < 62);
          const offset = wave.dataOffset + 4 * index;
          data.copy(output, 4 * frame, offset, offset + 4);
        }
        return output;
      }
      const expectedPcm = Buffer.alloc(4 * 110);
      for (let frame = 0; frame < 110; frame++) {
        const shift = frame < 24 ? 0 : frame < 55 ? 500 : frame < 79 ? -875 : -375;
        const index = 5 + Math.floor((16 * frame + shift) * 147 / 2560);
        if (index >= 62) continue;
        expectedPcm.writeInt16LE(256 + 128 * index, 4 * frame);
        expectedPcm.writeInt16LE(-128 - 64 * index, 4 * frame + 2);
      }
      const full = renderNativeBlock(0, 110);
      assert.deepEqual(full, expectedPcm);
      assert.deepEqual(full, await readFile(join(directory, "native-frame-query-python.pcm")));
      for (const [start, end] of [[49, 88], [0, 19], [88, 110], [19, 49], [54, 56]]) {
        assert.deepEqual(renderNativeBlock(start, end), full.subarray(start * 4, end * 4));
      }
      assert.deepEqual(nativeView.inspectNativeAudioRegionFrames("take-region", [1, [10953, 4900], 3], 64),
        [{ numerator: "13585", denominator: "512" }, null, null]);
      assert.deepEqual(nativeView.inspectNativeAudioRegionFrames("take-region", [], 0), []);
      assert.deepEqual(nativeView.original.copyBytes(), nativeArchive.copyBytes());
      for (const [project, name, ticks, budget, code] of [
        [nativeView, "absent", [0], 64, "SDK.UNRESOLVED_RESOURCE"],
        [phaseView, "take-region", [1], 64, "SDK.UNSUPPORTED_FORMAT"],
        [nativeView, "take-region", [[1, 0]], 64, "SDK.INVALID_ARGUMENT"],
        [nativeView, "take-region", [0, 1], 2, "SDK.RESOURCE_LIMIT"],
      ]) {
        assert.throws(() => project.inspectNativeAudioRegionFrames(name, ticks, budget),
          failure => failure.diagnostic?.code === code);
      }
      const decimalArchive = await readArchive("plan-decimal");
      const decimalPlan = await inspectEditionOstfp(decimalArchive.copyBytes(), limits);
      const [{ sourceTick: preciseTick }] = decimalPlan.inspectPlanSourceTicks("fade-plan", [24], 48_000, 128);
      assert.deepEqual(phaseView.inspectFitAudioRegionFrames("take-region", [preciseTick], 64),
        [{ numerator: "624937300000000000093", denominator: "24000000000000000000" }]);
      for (const [sourceTick, numerator, denominator] of [[1, "5", "1"], [2, "77", "3"], [3, "139", "3"]]) {
        const phase = phaseView.inspectFitAudioRegionFrame("take-region", sourceTick, 64);
        assert.deepEqual(phase, { regionId: "take-region", channelId: "take-track", documentPath: "mix/production.json",
          sourceAssetId: "take", sourceTick, pitchPolicy: "preserve", sourceFrame: { numerator, denominator } });
        assert.ok(Object.isFrozen(phase) && Object.isFrozen(phase.sourceFrame));
      }
      const ticks = [[7, 2], 2, [3, 2], [2, 2], [6, 4], [9, 4]];
      const positions = phaseView.inspectFitAudioRegionFrames("take-region", ticks, ticks.length + 1);
      assert.deepEqual(positions.map(({ numerator, denominator }) => [numerator, denominator]),
        [["170", "3"], ["77", "3"], ["46", "3"], ["5", "1"], ["46", "3"], ["185", "6"]]);
      assert.ok(Object.isFrozen(positions) && positions.every(Object.isFrozen));
      assert.deepEqual(phaseView.inspectFitAudioRegionFrames("take-region", [], 0), []);
      const precisionDenominator = 1n << 4094n;
      for (const [batch, limit, code] of [
        [ticks, ticks.length, "SDK.RESOURCE_LIMIT"],
        [[[1, 2]], 64, "SDK.INVALID_ARGUMENT"],
        [[2, [8, 2]], 64, "SDK.INVALID_ARGUMENT"],
        [[[2, 0]], 64, "SDK.INVALID_ARGUMENT"],
        [[[true, 2]], 64, "SDK.INVALID_ARGUMENT"],
        [[[2, Number.MAX_SAFE_INTEGER + 1]], 64, "SDK.INVALID_ARGUMENT"],
        [[{ numerator: "2", denominator: "0" }], 64, "SDK.INVALID_ARGUMENT"],
        [[{ numerator: "2\n", denominator: "1" }], 64, "SDK.INVALID_ARGUMENT"],
        [[{ numerator: "2", denominator: (1n << 4096n).toString() }], 64, "SDK.INVALID_ARGUMENT"],
        [[{ numerator: (2n * precisionDenominator + 1n).toString(),
          denominator: precisionDenominator.toString() }], 64, "SDK.RESOURCE_LIMIT"],
        [Array(1), 64, "SDK.INVALID_ARGUMENT"],
      ]) {
        assert.throws(() => phaseView.inspectFitAudioRegionFrames("take-region", batch, limit),
          failure => failure.diagnostic?.code === code);
      }
      const followRate = view.inspectFitAudioRegionFrame("take-region", 1, 64);
      assert.equal(followRate.pitchPolicy, "followRate");
      assert.deepEqual(followRate.sourceFrame, { numerator: "26", denominator: "1" });
      for (const [regionId, tick, limit, code] of [
        ["take-region", 0, 64, "SDK.INVALID_ARGUMENT"],
        ["take-region", 4, 64, "SDK.INVALID_ARGUMENT"],
        ["take-region", 2, 0, "SDK.RESOURCE_LIMIT"],
        ["room-region", 2, 64, "SDK.UNSUPPORTED_FORMAT"],
        ["absent-region", 2, 64, "SDK.UNRESOLVED_RESOURCE"],
      ]) {
        assert.throws(() => phaseView.inspectFitAudioRegionFrame(regionId, tick, limit),
          failure => failure.diagnostic?.code === code);
      }
      assert.deepEqual(phaseView.original.copyBytes(), phaseArchive.copyBytes());
    }
    if (powerPan) assert.deepEqual(archive.copyBytes(), (await readArchive("stereo-bus-mixed-unity")).copyBytes());
    if (powerDownmix) assert.deepEqual(archive.copyBytes(), (await readArchive("mono-bus-downmix-average")).copyBytes());
    if (boundFir) {
      const coefficients = Buffer.alloc(16);
      coefficients.writeDoubleLE(1, 0);
      coefficients.writeDoubleLE(0.75, 8);
      assert.deepEqual(Buffer.from(view.resolveResource("companions/dsp.json", "dspResource", "detector-coefficients").copyBytes()), coefficients);
    }
    if (wavFir) {
      const wav = Buffer.from(view.resolveResource("mix/production.json", "productionAsset", "detector-kernel").copyBytes());
      const expectedFrames = parallel ? [-0.25, 0.125, 1, 0.5, 0.75, -0.25, 0.125, -0.5] : [-0.25, 1, 0.75, 0.125];
      assert.deepEqual(expectedFrames.map((_, index) => wav.readFloatLE(44 + index * 4)), expectedFrames);
    }
    const route = view.inspectProductionSidechain("room-key");
    assert.equal(route.sourcePan, bus ? busPan : sourcePan);
    assert.deepEqual(view.inspectProductionSidechains("key-comp"), [route]);
    assert.deepEqual([route.sourceChannelId, route.targetChannelId, route.targetDeviceId, route.targetPortId],
      [detectorSource, "key-target", "key-comp", "detector"]);
    assert.deepEqual([route.tapPoint, route.followMute, route.sourceMuted, route.enabled, route.sourceChannels],
      [tap, follow, bus ? busMuted : muted, enabled, detectorWidth]);
    if (sendInput) {
      const saved = JSON.parse(Buffer.from(view.readMember("mix/production.json").copyBytes()));
      const [roomSend] = saved.channels.find(row => row.id === "room-track").sends;
      assert.deepEqual([roomSend.gainDb, roomSend.preFader, roomSend.enabled], [route.sourceGainDb, sendPre, sendEnabled]);
    }
    const device = view.portableDeviceDependencies.find(device => device.deviceId === "key-comp");
    const [port] = device.routing.sidechains;
    assert.deepEqual([device.graphId, device.status, device.routing.slotStatus, port.id, port.status],
      ["key-comp", "mapped", "mapped", "room-key", enabled ? "mapped" : "disabled"]);
    const segments = [];
    const takeSegments = [];
    const thirdSegments = [];
    const framePan = [];
    const frameGain = [];
    const detectorGates = [];
    const innerMutes = [];
    const thirdRegionGains = [];
    let elapsed = 0;
    const boundaries = contiguousSend ? [0, 375, 625, 875] : [0, 375, 875, 1375];
    for (const visitId of ["fade-cut", "fade-repeat"]) {
      const visit = view.inspectAudioVisit("fade-plan", visitId, 512);
      if (clearedOverride) assert.deepEqual(visit.groups, [{ groupId: "room-group", compId: "room-comp", source: "saved" }]);
      let spans = visit.segments.map((segment, index) =>
        [segment.sourceStartTick, segment.sourceEndTick, segment.visitStartTick, index]);
      if (contiguous) {
        const duration = contiguousSend ? 3 : 2;
        assert.deepEqual(spans, [[0, duration, 0, 0]]);
        // Query automation points inside a single saved Visit segment.
        spans = Array.from({ length: duration }, (_, tick) => [tick, tick + 1, tick, 0]);
      }
      for (const [index, [startTick, endTick, visitTick, segmentIndex]] of spans.entries()) {
        const point = view.inspectVisitPlayback("fade-plan", visitId, visitTick, 512);
        if (contiguous) assert.equal(point.playback.sourceTick, startTick);
        if (automatedPan && !linear) {
          const values = new Map(view.inspectProductionAutomation(point.playback.sourceTick).map(row => [row.parameter, row]));
          const value = values.get("pan");
          assert.deepEqual([point.playback.sourceTick, value.value, value.source], index === 0 ? [0, 0.5, "static"] : [2, -0.5, "held"]);
          assert.equal(value.targetId, controlChannel);
          assert.equal(value.parameter, "pan");
          const end = elapsed + boundaries[endTick] - boundaries[startTick];
          const count = Math.ceil(end / 16) - Math.ceil(elapsed / 16);
          framePan.push(...Array(count).fill(value.value));
          if (automatedGain) {
            const fader = values.get("gainDb");
            assert.equal(fader.targetId, controlChannel);
            assert.deepEqual([fader.value, fader.source], index === 0 ? [route.sourceGainDb, "static"] : [0, "held"]);
            frameGain.push(...Array(count).fill(fader.value));
          }
          elapsed = end;
        }
        const edge = point.playback.routing.edges.find(edge => edge.id === "room-key");
        const effectiveBusMute = busMuteAutomated ? index > 0 : busMuted;
        const effectiveRoomMute = trackMuteAutomated ? (simultaneousSend ? index === 1 : index > 0) : muted;
        if (trackMuteAutomated) {
          const lane = view.inspectProductionAutomation(point.playback.sourceTick)
            .find(row => row.targetKind === "channel" && row.targetId === "room-track" && row.parameter === "mute");
          assert.deepEqual([lane.targetId, lane.parameter, lane.value, lane.source],
            ["room-track", "mute", effectiveRoomMute, index ? (contiguous ? "point" : "held") : "static"]);
        }
        const effectiveInnerMute = innerMuteAutomated ? index > 0 : innerMuted;
        if (innerMuteAutomated) {
          const [lane] = view.inspectProductionAutomation(point.playback.sourceTick);
          assert.deepEqual([lane.targetId, lane.parameter, lane.value, lane.source],
            ["inner-bus", "mute", effectiveInnerMute, index ? "held" : "static"]);
          const end = elapsed + boundaries[endTick] - boundaries[startTick];
          innerMutes.push(...Array(Math.ceil(end / 16) - Math.ceil(elapsed / 16)).fill(effectiveInnerMute));
          elapsed = end;
        }
        const detectorMuted = bus ? effectiveBusMute : effectiveRoomMute;
        const expectedGate = detectorMuteAutomated && detectorMuted && follow ? "muted" : gate;
        if (busMuteAutomated) {
          const [lane] = view.inspectProductionAutomation(point.playback.sourceTick);
          assert.deepEqual([lane.targetId, lane.parameter, lane.value, lane.source],
            [detectorSource, "mute", effectiveBusMute, index ? "held" : "static"]);
        }
        if (detectorMuteAutomated) {
          const end = elapsed + boundaries[endTick] - boundaries[startTick];
          detectorGates.push(...Array(Math.ceil(end / 16) - Math.ceil(elapsed / 16)).fill(expectedGate === "passes"));
          elapsed = end;
        }
        assert.deepEqual([edge.gate, edge.tapPoint], [expectedGate, tap]);
        const masterPath = point.playback.routing.masterPathChannelIds;
        assert.equal(masterPath.includes("room-track"), !effectiveRoomMute && !effectiveBusMute && !effectiveInnerMute);
        const selected = new Set(visit.slices.filter(row => row.segmentIndex === segmentIndex &&
          ["room-region", "alternate-room-output"].includes(row.regionId)).map(row => row.regionId));
        const expected = visitId === "fade-cut" || comp === "room-comp" ? ["room-region"] : comp !== null ? ["alternate-room-output"] : [];
        assert.deepEqual(selected, new Set(expected));
        let roomGate = detectorMuteAutomated ? "passes" : edge.gate;
        const interval = [startTick, endTick];
        if (bus) {
          const mixBus = nested ? "inner-bus" : detectorSource;
          const inputs = Object.fromEntries(point.playback.routing.edges
            .filter(row => row.kind === "output" && row.targetChannelId === mixBus)
            .map(row => [row.sourceChannelId, row.gate]));
          const expectedInputs = { "take-track": takeMuted ? "muted" : "passes", "room-track": effectiveRoomMute ? "muted" : "passes" };
          if (threeInputs) {
            if (nested) {
              const outerInputs = Object.fromEntries(point.playback.routing.edges
                .filter(row => row.kind === "output" && row.targetChannelId === detectorSource)
                .map(row => [row.sourceChannelId, row.gate]));
              assert.deepEqual(outerInputs, { "inner-bus": effectiveInnerMute ? "muted" : "passes", "third-track": "passes" });
            } else {
              expectedInputs["third-track"] = thirdMuted ? "muted" : "passes";
            }
            assert.equal(masterPath.includes("third-track"), !thirdMuted && !effectiveBusMute);
            assert.ok(visit.slices.some(row => row.segmentIndex === segmentIndex && row.regionId === "third-region"));
            let thirdRegionMuted = thirdMuted;
            if (thirdAutomated) {
              const [gain, mute] = view.inspectProductionAutomation(point.playback.sourceTick);
              assert.deepEqual([gain.targetKind, gain.targetId, gain.parameter, gain.value, gain.source],
                ["audioRegion", "third-region", "gainDb", route.sourceGainDb, index ? "held" : "point"]);
              assert.deepEqual([mute.targetId, mute.parameter, mute.value, mute.source],
                ["third-region", "mute", index > 0, index ? "held" : "static"]);
              const region = point.playback.regions.find(row => row.id === "third-region");
              assert.deepEqual([region.selection, region.regionMuted, region.channelMuted, region.status],
                ["ordinary", mute.value, false, mute.value ? "not-required" : "bound"]);
              thirdRegionMuted = mute.value;
              const end = elapsed + boundaries[endTick] - boundaries[startTick];
              thirdRegionGains.push(...Array(Math.ceil(end / 16) - Math.ceil(elapsed / 16)).fill(10 ** (gain.value / 20)));
              elapsed = end;
            }
            thirdSegments.push([...interval, new Set(thirdRegionMuted ? [] : ["third-region"])]);
          }
          if (sendInput) {
            delete expectedInputs["room-track"];
            const send = point.playback.routing.edges.find(row => row.id === "room-send");
            const sendActive = sendAutomated || simultaneousSend ? index > 0 : sendEnabled;
            roomGate = !sendActive ? "disabled" : effectiveRoomMute ? "muted" : "passes";
            if (sendAutomated || simultaneousSend) {
              const enable = view.inspectProductionAutomation(point.playback.sourceTick)
                .find(lane => lane.targetId === "room-send" && lane.parameter === "enabled");
              const enableSource = simultaneousSend && index === 1 ? "point" : sendActive ? "held" : "static";
              assert.deepEqual([enable.value, enable.source], [sendActive, enableSource]);
            }
            assert.deepEqual([send.kind, send.sourceChannelId, send.targetChannelId, send.gate, send.tapPoint],
              ["send", "room-track", detectorSource, roomGate, sendPre ? "preFader" : "postFader"]);
            const mainOutput = point.playback.routing.edges.find(row => row.kind === "output" && row.sourceChannelId === "room-track");
            assert.deepEqual([mainOutput.targetChannelId, mainOutput.gate], ["master", effectiveRoomMute ? "muted" : "passes"]);
          } else {
            roomGate = inputs["room-track"];
          }
          assert.deepEqual(inputs, expectedInputs);
          assert.equal(masterPath.includes("key-bus"), !effectiveBusMute);
          assert.equal(masterPath.includes("take-track"), !effectiveBusMute && !effectiveInnerMute && !takeMuted);
          assert.ok(visit.slices.some(row => row.segmentIndex === segmentIndex && row.regionId === "take-region"));
          takeSegments.push([...interval, new Set(takeMuted ? [] : ["take-region"])]);
        }
        const detectorRegions = regionFir ? new Set(["take-region"]) : selected;
        if (regionFir) {
          const region = point.playback.regions.find(row => row.id === "take-region");
          assert.deepEqual([region.channelId, region.selection, region.regionMuted, region.status],
            [detectorSource, "ordinary", false, "bound"]);
        }
        if (layeredRegions) {
          const layer = point.playback.regions.find(row => row.id === "fit-layer-region");
          const layerMuted = muteFitLayer && index > 0;
          assert.deepEqual([layer.channelId, layer.selection, layer.regionMuted, layer.channelMuted, layer.status],
            [detectorSource, "ordinary", layerMuted, false, layerMuted ? "not-required" : "bound"]);
          if (muteFitLayer) {
            const [lane] = view.inspectProductionAutomation(point.playback.sourceTick);
            assert.deepEqual([lane.targetId, lane.parameter, lane.value, lane.source],
              ["fit-layer-region", "mute", layerMuted, index ? "held" : "static"]);
          }
          if (!layerMuted) detectorRegions.add("fit-layer-region");
        }
        segments.push([...interval, roomGate === "passes" ? detectorRegions : new Set()]);
      }
    }
    if (thirdAutomated) {
      const outside = view.inspectProductionAutomation(3);
      assert.deepEqual(outside.map(lane => [lane.source, lane.value]), [["outside-region", null], ["outside-region", null]]);
      assert.equal(thirdRegionGains.length, 110);
    }
    const sourceTicks = linear || sendAutomated || contiguous || regionFirLinear ? [] : undefined;
    const mixSource = regionFir ? detectorSource : "room-track";
    const mixed = mixFadedOverlap(view, limits, boundaries, segments, mixSource, sourceTicks);
    if (contiguous) {
      for (const [before, after] of [[23, 24], [78, 79]]) {
        assert.ok(sourceTicks[before] < 1 && sourceTicks[after] >= 1);
      }
      assert.ok(sourceTicks[54] >= 1 && sourceTicks[55] < 1);
      if (contiguousSend) {
        for (const [before, after] of [[39, 40], [93, 94]]) {
          assert.ok(sourceTicks[before] < 2 && sourceTicks[after] >= 2);
        }
      }
    }
    if (linear) {
      const controls = [0, 1, 2, 3].map(tick => new Map(view.inspectProductionAutomation(tick).map(row => [row.parameter, row])));
      if (linearBoundaries) {
        assert.deepEqual([controls[0].get("pan").source, controls[1].get("pan").source], ["static", "point"]);
        assert.deepEqual([controls[2].get("gainDb").source, controls[3].get("gainDb").source], ["point", "held"]);
      }
      for (const sourceTick of sourceTicks) {
        const left = Math.floor(sourceTick);
        const fraction = sourceTick - left;
        const [pan, fader] = ["pan", "gainDb"].map(kind => {
          const entry = controls[left].get(kind);
          assert.equal(entry.targetId, controlChannel);
          if (entry.source !== "point" && entry.source !== "linear") return entry.value;
          return entry.value + (controls[left + 1].get(kind).value - entry.value) * fraction;
        });
        const expectedPan = linearBoundaries ? (sourceTick < 1 ? 0.5 : -0.75 + (sourceTick - 1) * 0.5) : 0.5 - sourceTick / 3;
        const expectedFader = route.sourceGainDb * (linearBoundaries ? 1 - Math.min(sourceTick, 2) / 2 : 1 - sourceTick / 3);
        assert.ok(Math.abs(pan - expectedPan) <= 1e-14);
        assert.ok(Math.abs(fader - expectedFader) <= 1e-14);
        framePan.push(pan);
        frameGain.push(fader);
      }
      assert.equal(sourceTicks[0], 0);
      assert.ok(sourceTicks[55] > 0 && sourceTicks[55] < 1);
      assert.ok(sourceTicks[24] > 2 && sourceTicks[24] < 3 && sourceTicks[79] > 2 && sourceTicks[79] < 3);
    }
    const routeGain = 10 ** (route.gainDb / 20);
    let gains = Array(110).fill(routeGain);
    if (tap === "postFader") {
      const gainValues = automatedGain && !inputAutomated && !innerAutomated ? frameGain : Array(110).fill(route.sourceGainDb);
      gains = gainValues.map(gainDb => routeGain * 10 ** (gainDb / 20));
    }
    let wet = mixed.mixed.flatMap(frame => frame.slice(0, detectorWidth)).map(sample => sample / (mixed.scale * 32768));
    if (bus) {
      const take = mixFadedOverlap(view, limits, boundaries, takeSegments, "take-track");
      assert.equal(take.scale, mixed.scale);
      assert.equal(take.mixed.length, mixed.mixed.length);
      let otherInputs = take.mixed;
      if (downmix) {
        const coefficient = powerDownmix ? 0.7071067811865476 : 0.5;
        otherInputs = otherInputs.map(([left, right]) => [(left + right) * coefficient]);
      }
      let thirdFrames;
      if (threeInputs) {
        const third = mixFadedOverlap(view, limits, boundaries, thirdSegments, "third-track");
        assert.equal(third.scale, mixed.scale);
        assert.equal(third.mixed.length, otherInputs.length);
        thirdFrames = thirdAutomated
          ? third.mixed.map(([left, right], index) => [left * thirdRegionGains[index], right * thirdRegionGains[index]])
          : third.mixed;
        if (!nested) otherInputs = otherInputs.map(([left, right], index) => [left, right + thirdFrames[index][1] / 2]);
      }
      let inputBalance = inputAutomated ? framePan.map((pan, index) => {
        const gain = 10 ** (frameGain[index] / 20);
        return [gain * (1 - Math.max(0, pan)), gain * (1 + Math.min(0, pan))];
      }) : Array(110).fill(sendInput && !sendPre ? [0.125, 0.25] : [0.5, 0.5]);
      if (powerPan) {
        const centeredGain = 0.5 * 0.7071067811865476;
        inputBalance = Array(110).fill([centeredGain, centeredGain]);
      }
      if (sendAutomated) {
        const controls = [0, 1, 2, 3].map(tick => view.inspectProductionAutomation(tick)
          .find(lane => lane.targetId === "room-send" && lane.parameter === "gainDb"));
        inputBalance = sourceTicks.map(tick => {
          const left = Math.floor(tick);
          const control = controls[left];
          let db = control.value;
          if (sendLinear && (control.source === "point" || control.source === "linear")) {
            db += (controls[left + 1].value - db) * (tick - left);
          }
          const expectedDb = sendLinear ? route.sourceGainDb * (1 - tick / 3) : tick < 1 ? route.sourceGainDb : 0;
          assert.ok(Math.abs(db - expectedDb) <= 1e-14);
          const sendGain = 10 ** (db / 20);
          return [0.25 * sendGain, 0.5 * sendGain];
        });
      }
      wet = gate === "passes" ? mixed.mixed.flatMap((frame, index) => frame.slice(0, channels).map((sample, channel) =>
        (sample * inputBalance[index][channel] + otherInputs[index][channel]) / (mixed.scale * 32768))) : Array(110 * channels).fill(0);
      if (nested) {
        const slots = view.inspectProductionDeviceChain("inner-bus");
        assert.deepEqual(slots.map(slot => [slot.deviceId, slot.enabled, slot.bypass]), [["inner-clip", true, false]]);
        const innerInput = Buffer.alloc(220 * 8);
        wet.forEach((sample, index) => innerInput.writeDoubleLE(sample, index * 8));
        const inner = await renderPortableDspSerial(view, "inner-clip", innerInput, renderOptions);
        assert.equal(inner.status, "complete");
        assert.equal(inner.completedFrames, 110);
        const filtered = Buffer.from(inner.output.copyBytes());
        const innerBalance = innerAutomated ? framePan.map((pan, index) => {
          const gain = 10 ** (frameGain[index] / 20);
          return [gain * (1 - Math.max(0, pan)), gain * (1 + Math.min(0, pan))];
        }) : Array(110).fill([0.5, 0.25]);
        if (!innerMuteAutomated) innerMutes.push(...Array(110).fill(innerMuted));
        assert.equal(innerMutes.length, 110);
        wet = wet.map((sample, index) => {
          const processed = filtered.readDoubleLE(index * 8);
          assert.equal(processed, Math.max(-1 / 64, Math.min(1 / 64, sample)));
          const right = index % 2 !== 0;
          return (innerMutes[Math.floor(index / 2)] ? 0 : processed * innerBalance[Math.floor(index / 2)][index % 2]) +
            (right ? thirdFrames[Math.floor(index / 2)][1] / (2 * mixed.scale * 32768) : 0);
        });
      }
      if (inputOrder.length) {
        const slots = view.inspectProductionDeviceChain("room-track");
        assert.deepEqual(slots.map(slot => [slot.deviceId, slot.enabled, slot.bypass]),
          inputOrder.map(id => [id, true, id === inputBypass]));
        const scale = mixed.scale * 32768;
        let processed = mixed.mixed.flat().map(sample => sample / scale);
        for (const slot of slots) {
          if (slot.bypass) continue;
          const input = Buffer.alloc(220 * 8);
          processed.forEach((sample, index) => input.writeDoubleLE(sample, index * 8));
          const inputOptions = inputFir ? { ...renderOptions, maxDelaySamples: 4 } : renderOptions;
          const dsp = await renderPortableDspSerial(view, slot.deviceId, input, inputOptions);
          assert.equal(dsp.status, "complete");
          assert.equal(dsp.completedFrames, 110);
          const output = Buffer.from(dsp.output.copyBytes());
          processed = processed.map((sample, index, prior) => {
            const actual = output.readDoubleLE(index * 8);
            const frame = Math.floor(index / 2);
            const channel = index % 2;
            const [now, lag] = firTaps[channel];
            const expected = inputFir ? sample * now + (prior[index - 2] ?? 0) * lag
              : slot.deviceId === "bus-input-gain" ? sample * 4
              : Math.max(-1 / 128, Math.min(1 / 128, sample));
            assert.equal(actual, expected);
            if (inputFir && (frame === 24 || frame === 55)) assert.notEqual(actual, sample * now);
            return actual;
          });
        }
        if (slots.some(slot => !slot.bypass)) {
          wet = processed.map((sample, index) => {
            const frame = Math.floor(index / 2);
            const channel = index % 2;
            return sample * inputBalance[frame][channel] + otherInputs[frame][channel] / scale;
          });
        }
      }
    }
    let regionGains;
    const unmodulated = wet;
    if (regionFirLinear) {
      const controls = [0, 1, 2, 3].map(tick => view.inspectProductionAutomation(tick)[0]);
      const baselineDb = 20 * Math.log10(0.5);
      assert.deepEqual(controls.map(lane => [lane.targetKind, lane.targetId, lane.source, lane.value]), [
        ["audioRegion", "take-region", "point", baselineDb],
        ["audioRegion", "take-region", "linear", baselineDb / 2],
        ["audioRegion", "take-region", "point", 0],
        ["audioRegion", "take-region", "outside-region", null],
      ]);
      assert.ok(view.inspectPlaybackAt(3).regions.every(row => row.id !== "take-region"));
      assert.ok(sourceTicks[55] > 0 && sourceTicks[55] < 1 && sourceTicks[24] > 2 && sourceTicks[24] < 3);
      regionGains = sourceTicks.map(position => {
        const left = Math.floor(position);
        let db = controls[left].value;
        if (left < 2) db += (controls[left + 1].value - db) * (position - left);
        assert.ok(Math.abs(db - baselineDb * (1 - Math.min(position, 2) / 2)) <= 1e-14);
        return 10 ** (db / 20);
      });
      wet = wet.map((sample, index) => sample * regionGains[Math.floor(index / channels)]);
    }
    const slots = view.inspectProductionDeviceChain(route.sourceChannelId);
    assert.deepEqual(slots.map(slot => [slot.deviceId, slot.enabled, slot.bypass]),
      (busClip ? ["bus-mix-clip"] : sourceOrder).map(id => [id, true, id === bypassed]));
    for (const slot of slots) {
      if (slot.bypass) continue;
      const sourceDevice = view.portableDeviceDependencies.find(device => device.deviceId === slot.deviceId);
      assert.equal(sourceDevice.status, "mapped");
      const input = Buffer.alloc(wet.length * 8);
      wet.forEach((sample, index) => input.writeDoubleLE(sample, index * 8));
      const sourceOptions = fir ? { ...renderOptions, maxDelaySamples: 2 * channels } : renderOptions;
      const source = await renderPortableDspSerial(view, sourceDevice.graphId, input, sourceOptions);
      assert.equal(source.status, "complete");
      assert.equal(source.completedFrames, 110);
      const rendered = Buffer.from(source.output.copyBytes());
      if (fir) {
        for (const frame of [24, 55]) {
          for (let channel = 0; channel < channels; channel++) {
            const index = frame * channels + channel;
            assert.notEqual(rendered.readDoubleLE(index * 8), wet[index] * firTaps[channel][0]);
          }
        }
      }
      if (regionFirLinear) {
        for (const frame of [2, 24, 55, 79]) {
          for (let channel = 0; channel < channels; channel++) {
            const index = frame * channels + channel;
            const [now, lag] = firTaps[channel];
            const postEffect = (unmodulated[index] * now + unmodulated[index - channels] * lag) * regionGains[frame];
            assert.ok(Math.abs(rendered.readDoubleLE(index * 8) - postEffect) > 1e-9);
          }
        }
      }
      wet = wet.map((sample, index) => {
        const actual = rendered.readDoubleLE(index * 8);
        const [now, lag] = firTaps[index % channels];
        const ceiling = busClip ? 1 / 64 : 0.25;
        const expected = fir ? sample * now + (wet[index - channels] ?? 0) * lag
          : slot.deviceId === "source-gain" ? sample * 4 : Math.max(-ceiling, Math.min(ceiling, sample));
        assert.equal(actual, expected);
        return actual;
      });
    }
    const output = Buffer.alloc(mixed.mixed.length * detectorWidth * 8);
    // The reference hosts use linear stereo balance. Production leaves the pan law to the host.
    let balances = Array.from({length: 110}, () => [1, 1]);
    if (detectorWidth === 2 && route.tapPoint === "postFader") {
      const panValues = automatedPan && !inputAutomated && !innerAutomated ? framePan : Array(110).fill(route.sourcePan);
      balances = panValues.map(pan => [1 - Math.max(0, pan), 1 + Math.min(0, pan)]);
    }
    if (detectorMuteAutomated) {
      assert.equal(detectorGates.length, 110);
      wet = wet.map((sample, index) => detectorGates[Math.floor(index / channels)] ? sample : 0);
    }
    const samples = wet.map((value, index) => {
      const frame = Math.floor(index / detectorWidth);
      const sample = value * gains[frame] * balances[frame][index % detectorWidth];
      output.writeDoubleLE(sample, index * 8);
      return sample;
    });
    assert.equal(mixed.mixed.length, 110);
    const peerDetector = await readFile(join(directory, `visit-sidechain-${label}.f64`));
    // Each host converts the interpolated region dB values to amplitude before the source FIR.
    // Python and V8 can round that exponentiation differently at the last bit.
    if (linear || sendLinear || powerPan || powerDownmix || regionFirLinear) {
      assert.equal(peerDetector.byteLength, output.byteLength);
      for (const [index, sample] of samples.entries()) {
        const expected = peerDetector.readDoubleLE(index * 8);
        assert.ok(Math.abs(sample - expected) <= 1e-14,
          `${label}: detector frame ${Math.floor(index / channels)}, channel ${index % channels}: ${sample} vs ${expected}`);
      }
    } else assert.deepEqual(output, peerDetector, `Detector bytes differ for ${label}`);
    results.set(label, samples);
    const result = await renderPortableDspSerial(view, "key-comp", main,
      { ...renderOptions, sidechain: { portId: "detector", inputF64le: output } });
    assert.equal(result.status, "complete");
    assert.equal(result.completedFrames, 110);
    assert.deepEqual(result.sidechainIdentity, { portId: "detector", sha256: createHash("sha256").update(output).digest("hex"), byteLength: output.length });
    const rendered = Buffer.from(result.output.copyBytes());
    const peer = await readFile(join(directory, `visit-sidechain-${label}-rendered.f64`));
    const release = releaseFrames === 0 ? 0 : Math.exp(-1 / releaseFrames);
    let envelope = 0;
    const compressionGains = Array.from({length: 110}, (_, frame) => {
      const start = frame * detectorWidth;
      const peak = Math.max(...samples.slice(start, start + detectorWidth).map(Math.abs));
      envelope = peak + release * Math.max(0, envelope - peak);
      return 10 ** (-0.75 * Math.max(0, 20 * Math.log10(Math.max(envelope, 1e-20)) - thresholdDb) / 20);
    });
    outputs.set(label, Array.from({length: 110 * channels}, (_, index) => {
      const actual = rendered.readDoubleLE(index * 8);
      const expected = mainFrame[index % channels] * compressionGains[Math.floor(index / channels)];
      assert.ok(Math.abs(actual - expected) <= 1e-14 && Math.abs(actual - peer.readDoubleLE(index * 8)) <= 1e-14);
      return actual;
    }));
    if (label === "stereo-mono-key-release-silent-repeat") {
      assert.ok(samples.slice(55).every(sample => sample === 0));
      assert.ok(rendered.readDoubleLE(110 * 8) < mainFrame[0]);
      const repeating = outputs.get(label).slice(110);
      assert.ok(repeating.every((sample, index) => index < 2 || sample >= repeating[index - 2]));
      assert.deepEqual(repeating.slice(-2), mainFrame);
      const restarted = await renderPortableDspSerial(view, "key-comp", main.subarray(110 * 8), {
        ...renderOptions, sidechain: { portId: "detector", inputF64le: output.subarray(55 * 8) },
      });
      assert.equal(restarted.status, "complete");
      assert.equal(restarted.completedFrames, 55);
      assert.deepEqual(Buffer.from(restarted.output.copyBytes()), main.subarray(110 * 8));
    }
    if (label === "pre-ignore-mute") {
      const absent = await renderPortableDspSerial(view, "key-comp", main, renderOptions);
      assert.deepEqual(Buffer.from(absent.output.copyBytes()), main);
      assert.equal(absent.sidechainIdentity, undefined);
      for (const [portId, inputF64le] of [["wrong", output], ["detector", output.subarray(8)]]) {
        await assert.rejects(renderPortableDspSerial(view, "key-comp", main, { ...renderOptions, sidechain: { portId, inputF64le } }),
          failure => failure.diagnostic?.code === "SDK.INVALID_ARGUMENT");
      }
      const nonfinite = Buffer.from(output);
      nonfinite.writeDoubleLE(Infinity, 55 * 8);
      const bad = await renderPortableDspSerial(view, "key-comp", main,
        { ...renderOptions, sidechain: { portId: "detector", inputF64le: nonfinite } });
      assert.equal(bad.status, "partial");
      assert.deepEqual(bad.failure, { frame: 55, channel: 0, nodeId: "filter" });
      assert.deepEqual(Buffer.from(bad.output.copyBytes()), rendered.subarray(0, 55 * 8));
      const required = await inspectEditionOstfp(await readFile(join(directory, "visit-sidechain-required.ostfp")), limits);
      await assert.rejects(renderPortableDspSerial(required, "key-comp", main, renderOptions),
        failure => failure.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
      const tailed = await renderPortableDspSerial(required, "key-comp", main, {
        ...renderOptions, includeTail: true, maxFrames: 111, maxNodeSamples: 222,
        sidechain: { portId: "detector", inputF64le: output },
      });
      assert.equal(tailed.status, "complete");
      assert.equal(tailed.completedFrames, 111);
      assert.deepEqual(Buffer.from(tailed.output.copyBytes()), Buffer.concat([rendered, Buffer.alloc(8)]));
      await assert.rejects(renderPortableDspSerial(view, "key-comp", main, {
        ...renderOptions, maxNodeSamples: 219, sidechain: { portId: "detector", inputF64le: output },
      }), failure => failure.diagnostic?.code === "SDK.RESOURCE_LIMIT");
    }
  }
  const alternate = results.get("stereo-bus-alternate");
  const defaultComp = results.get("stereo-bus-default");
  const silentRepeat = results.get("stereo-bus-silent-repeat");
  const mutedRoom = results.get("stereo-bus-muted-room");
  assert.deepEqual(alternate.slice(0, 110), defaultComp.slice(0, 110));
  assert.deepEqual(alternate.slice(0, 110), silentRepeat.slice(0, 110));
  assert.notDeepEqual(alternate.slice(0, 110), mutedRoom.slice(0, 110));
  assert.equal(new Set([alternate, defaultComp, silentRepeat].map(samples => JSON.stringify(samples.slice(110)))).size, 3);
  assert.deepEqual(silentRepeat.slice(110), mutedRoom.slice(110));
  assert.deepEqual(results.get("stereo-bus-cleared"), defaultComp);
  assert.deepEqual(outputs.get("stereo-bus-cleared"), outputs.get("stereo-bus-default"));
  const preBus = results.get("stereo-bus-pan-pre");
  assert.deepEqual(preBus, alternate.map(sample => sample * 2));
  assert.deepEqual(results.get("stereo-bus-pan-post"), preBus.map((sample, index) => sample / (index % 2 ? 2 : 4)));
  assert.deepEqual(results.get("stereo-bus-mute-auto-ignore"), preBus);
  const followed = results.get("stereo-bus-mute-auto-follow");
  assert.deepEqual(followed, preBus.map((sample, index) => index < 48 || (index >= 110 && index < 158) ? sample : 0));
  assert.deepEqual(results.get("stereo-bus-mute-auto-cleared"),
    defaultComp.map((sample, index) => index < 48 || (index >= 110 && index < 158) ? sample * 2 : 0));
  assert.deepEqual(results.get("stereo-bus-pan-muted-ignore"), preBus);
  assert.deepEqual(results.get("stereo-bus-pan-muted-follow"), Array(220).fill(0));
  assert.deepEqual(outputs.get("stereo-bus-pan-muted-follow"), Array.from({length: 110}, () => [0.25, 0.125]).flat());
  assert.deepEqual(results.get("stereo-bus-pan-muted-cleared"), defaultComp.map(sample => sample * 2));
  assert.deepEqual(results.get("stereo-bus-pan-linear-pre"), preBus);
  const stepBus = results.get("stereo-bus-pan-step-post");
  for (let frame = 0; frame < 110; frame++) {
    const firstSegment = frame < 24 || (frame >= 55 && frame < 79);
    const factors = firstSegment ? [0.25, 0.5] : [1, 0.5];
    assert.deepEqual(stepBus.slice(2 * frame, 2 * frame + 2), preBus.slice(2 * frame, 2 * frame + 2).map((value, ch) => value * factors[ch]));
  }
  const linearBus = results.get("stereo-bus-pan-linear-post");
  assert.notDeepEqual(linearBus, stepBus);
  const clearedBus = results.get("stereo-bus-pan-linear-cleared");
  assert.deepEqual(clearedBus.slice(0, 110), linearBus.slice(0, 110));
  assert.notDeepEqual(clearedBus.slice(110), linearBus.slice(110));
  const inputPre = results.get("stereo-bus-input-pre");
  const inputPost = results.get("stereo-bus-input-post");
  assert.deepEqual(inputPost, inputPre.map(sample => sample / 2));
  inputPre.forEach((actual, index) => {
    const frame = Math.floor(index / 2);
    const channel = index % 2;
    const takeOnly = 2 * mutedRoom[index];
    const firstSegment = frame < 24 || (frame >= 55 && frame < 79);
    const factor = (firstSegment ? [0.5, 1] : [2, 1])[channel];
    assert.ok(Math.abs(actual - (takeOnly + (preBus[index] - takeOnly) * factor)) <= 1e-14);
  });
  const clearedInput = results.get("stereo-bus-input-cleared");
  assert.deepEqual(clearedInput.slice(0, 110), inputPost.slice(0, 110));
  assert.notDeepEqual(clearedInput.slice(110), inputPost.slice(110));
  const linearInputPre = results.get("stereo-bus-input-linear-pre");
  assert.deepEqual(results.get("stereo-bus-input-linear-post"), linearInputPre.map(sample => sample / 2));
  assert.notDeepEqual(linearInputPre, inputPre);
  const clipPre = results.get("stereo-bus-input-clip-pre");
  const clipPost = results.get("stereo-bus-input-clip-post");
  assert.deepEqual(clipPost, clipPre.map(sample => sample / 2));
  assert.deepEqual(results.get("stereo-bus-input-clip-bypassed"), inputPost);
  assert.ok(inputPre.some((sample, index) => {
    const takeOnly = 2 * mutedRoom[index];
    const wrong = Math.max(-1 / 128, Math.min(1 / 128, sample - takeOnly)) + takeOnly;
    return Math.abs(clipPre[index] - wrong) > 1e-14;
  }));
  const clearedClip = results.get("stereo-bus-input-clip-cleared");
  assert.deepEqual(clearedClip.slice(0, 110), clipPost.slice(0, 110));
  assert.notDeepEqual(clearedClip.slice(110), clipPost.slice(110));
  const firInputPre = results.get("stereo-bus-input-fir-pre");
  const firInputPost = results.get("stereo-bus-input-fir-post");
  const firInputSilent = results.get("stereo-bus-input-fir-silent");
  assert.deepEqual(firInputPost, firInputPre.map(sample => sample / 2));
  assert.deepEqual(firInputSilent.slice(0, 110), firInputPost.slice(0, 110));
  assert.notDeepEqual(firInputSilent.slice(110, 112), mutedRoom.slice(110, 112));
  assert.deepEqual(firInputSilent.slice(112), mutedRoom.slice(112));
  const clearedFir = results.get("stereo-bus-input-fir-cleared");
  assert.deepEqual(clearedFir.slice(0, 110), firInputPost.slice(0, 110));
  assert.notDeepEqual(clearedFir.slice(110), firInputPost.slice(110));
  const chainPre = results.get("stereo-bus-input-chain-pre");
  const chainPost = results.get("stereo-bus-input-chain-post");
  assert.deepEqual(chainPost, chainPre.map(sample => sample / 2));
  assert.notDeepEqual(results.get("stereo-bus-input-chain-reversed"), chainPost);
  assert.deepEqual(results.get("stereo-bus-input-chain-bypass-gain"), clipPost);
  const clearedChain = results.get("stereo-bus-input-chain-cleared");
  assert.deepEqual(clearedChain.slice(0, 110), chainPost.slice(0, 110));
  assert.notDeepEqual(clearedChain.slice(110), chainPost.slice(110));
  const mixClip = sample => Math.max(-1 / 64, Math.min(1 / 64, sample));
  const busClipPre = results.get("stereo-bus-pan-clip-pre");
  const busClipPost = results.get("stereo-bus-pan-clip-post");
  assert.deepEqual(busClipPre, preBus.map(mixClip));
  assert.deepEqual(busClipPost, busClipPre.map((sample, index) => sample / (index % 2 ? 2 : 4)));
  assert.deepEqual(results.get("stereo-bus-pan-clip-bypassed"), results.get("stereo-bus-pan-post"));
  assert.ok(busClipPre.some((actual, index) => {
    const takeOnly = 2 * mutedRoom[index];
    return Math.abs(actual - (mixClip(preBus[index] - takeOnly) + mixClip(takeOnly))) > 1e-14;
  }));
  const clearedBusClip = results.get("stereo-bus-pan-clip-cleared");
  assert.deepEqual(clearedBusClip.slice(0, 110), busClipPost.slice(0, 110));
  assert.notDeepEqual(clearedBusClip.slice(110), busClipPost.slice(110));
  const threePre = results.get("stereo-bus-three-pre");
  const threePost = results.get("stereo-bus-three-post");
  const threeSilent = results.get("stereo-bus-three-silent");
  const threeCleared = results.get("stereo-bus-three-cleared");
  assert.deepEqual(threePost, threePre.map(sample => sample / 2));
  assert.deepEqual(results.get("stereo-bus-three-muted"), alternate);
  const beforeMute = results.get("stereo-region-fir-layer-open");
  const layerMuted = results.get("stereo-region-fir-layer-muted");
  const nativeOnly = results.get("stereo-region-fir-control");
  // At a mute edge the shared FIR still contains the previous fit sample.
  assert.deepEqual(layerMuted.slice(0, 48), beforeMute.slice(0, 48));
  assert.notDeepEqual(layerMuted.slice(48, 50), nativeOnly.slice(48, 50));
  assert.deepEqual(layerMuted.slice(50, 110), nativeOnly.slice(50, 110));
  assert.notDeepEqual(layerMuted.slice(110, 112), beforeMute.slice(110, 112));
  assert.deepEqual(layerMuted.slice(112, 158), beforeMute.slice(112, 158));
  assert.notDeepEqual(layerMuted.slice(158, 160), nativeOnly.slice(158, 160));
  assert.deepEqual(layerMuted.slice(160), nativeOnly.slice(160));
  assert.deepEqual(layerMuted, results.get("stereo-region-fir-layer-muted-cleared"));
  assert.deepEqual(results.get("stereo-region-fir-fit"), results.get("stereo-region-fir-fit-cleared"));
  assert.notDeepEqual(results.get("stereo-region-fir-fit"), results.get("stereo-region-fir-linear"));
  assert.deepEqual(results.get("stereo-region-fir-linear"), results.get("stereo-region-fir-linear-cleared"));
  assert.notDeepEqual(results.get("stereo-region-fir-linear"), results.get("stereo-region-fir-control"));
  for (const [label, baseline, fullMix] of [
    ["stereo-bus-three-region-automation", alternate, threePost],
    ["stereo-bus-three-region-automation-cleared", defaultComp, threeCleared],
  ]) {
    results.get(label).forEach((actual, index) => {
      const regionGain = index < 48 || (index >= 110 && index < 158) ? 0.5 : 0;
      assert.ok(Math.abs(actual - (baseline[index] + (fullMix[index] - baseline[index]) * regionGain)) <= 1e-14);
    });
  }
  threePost.forEach((sample, index) => {
    const expectedThird = index % 2 ? mutedRoom[index] / 2 : 0;
    assert.ok(Math.abs(sample - (alternate[index] + expectedThird)) <= 1e-14);
    if (index >= 110) {
      assert.ok(Math.abs(threeSilent[index] - (mutedRoom[index] + expectedThird)) <= 1e-14);
      assert.ok(Math.abs(threeCleared[index] - (defaultComp[index] + expectedThird)) <= 1e-14);
    }
  });
  assert.deepEqual(threeCleared.slice(0, 110), threePost.slice(0, 110));
  const nestedPost = results.get("stereo-bus-nested-post");
  const nestedMuted = results.get("stereo-bus-nested-muted");
  const nestedSilent = results.get("stereo-bus-nested-silent");
  const nestedCleared = results.get("stereo-bus-nested-cleared");
  const nestedAutomation = results.get("stereo-bus-nested-automation");
  assert.deepEqual(nestedPost, results.get("stereo-bus-nested-pre").map(sample => sample / 2));
  nestedPost.forEach((sample, index) => {
    const unaffected = index % 2 ? mutedRoom[index] / 2 : 0;
    const innerScale = index % 2 ? 8 : 4;
    assert.ok(Math.abs(sample - (mixClip(preBus[index]) / innerScale + unaffected)) <= 1e-14);
    assert.ok(Math.abs(nestedMuted[index] - unaffected) <= 1e-14);
    const frame = Math.floor(index / 2);
    const firstSegment = frame < 24 || (frame >= 55 && frame < 79);
    const factor = index % 2 ? 0.25 : firstSegment ? 0.125 : 0.5;
    assert.ok(Math.abs(nestedAutomation[index] - (mixClip(preBus[index]) * factor + unaffected)) <= 1e-14);
    if (index >= 110) assert.ok(Math.abs(nestedSilent[index] - (mixClip(2 * mutedRoom[index]) / innerScale + unaffected)) <= 1e-14);
  });
  for (const [label, baseline] of [["stereo-bus-nested-mute-auto", nestedPost],
    ["stereo-bus-nested-mute-auto-cleared", nestedCleared]]) {
    const automatedMute = results.get(label);
    assert.deepEqual(automatedMute, baseline.map((sample, index) =>
      index < 48 || (index >= 110 && index < 158) ? sample : nestedMuted[index]));
    assert.ok(automatedMute.slice(49, 110).some(sample => sample !== 0));
    assert.ok(automatedMute.slice(159).some(sample => sample !== 0));
  }
  assert.deepEqual(nestedCleared.slice(0, 110), nestedPost.slice(0, 110));
  assert.notDeepEqual(nestedCleared.slice(110), nestedPost.slice(110));
  assert.deepEqual(results.get("stereo-bus-send-pre"), threePost);
  const sendOpen = results.get("stereo-bus-send-contiguous-open");
  const sendOff = results.get("stereo-bus-send-contiguous-disabled");
  const sendJoint = results.get("stereo-bus-send-contiguous-joint");
  assert.deepEqual(sendJoint, sendOff.map((sample, index) =>
    (index >= 80 && index < 110) || index >= 188 ? sendOpen[index] : sample));
  for (const frame of [23, 24, 39, 40, 54, 55, 78, 79, 93, 94]) {
    const at = frame * 2;
    assert.ok(sendOff.slice(at, at + 2).some(sample => sample !== 0));
    assert.notDeepEqual(sendOpen.slice(at, at + 2), sendOff.slice(at, at + 2));
  }
  const sendJointCleared = results.get("stereo-bus-send-contiguous-joint-cleared");
  assert.deepEqual(sendJointCleared.slice(0, 188), sendJoint.slice(0, 188));
  assert.notDeepEqual(sendJointCleared.slice(188), sendJoint.slice(188));
  assert.deepEqual(results.get("stereo-track-mute-ignore"), results.get("stereo-original"));
  const directOpen = results.get("stereo-track-mute-contiguous-ignore");
  const directFollow = results.get("stereo-track-mute-contiguous-follow");
  const mixedOpen = results.get("stereo-bus-contiguous-open");
  const mixedMuted = results.get("stereo-bus-contiguous-muted");
  for (const [label, active, mutedResult] of [
    ["stereo-track-mute-contiguous-follow", directOpen, Array(220).fill(0)],
    ["stereo-bus-contiguous-track-mute", mixedOpen, mixedMuted],
  ]) {
    assert.deepEqual(results.get(label), active.map((sample, index) =>
      index < 48 || (index >= 110 && index < 158) ? sample : mutedResult[index]));
    for (const frame of [24, 55, 79]) {
      const at = frame * 2;
      assert.notDeepEqual(active.slice(at, at + 2), mutedResult.slice(at, at + 2));
      assert.notDeepEqual(active.slice(at - 2, at), mutedResult.slice(at - 2, at));
    }
  }
  const directCleared = results.get("stereo-track-mute-contiguous-cleared");
  assert.deepEqual(directCleared.slice(0, 110), directFollow.slice(0, 110));
  assert.notDeepEqual(directCleared.slice(110, 158), directFollow.slice(110, 158));
  assert.deepEqual(directCleared.slice(158), Array(62).fill(0));
  for (const [label, active, mutedResult] of [
    ["stereo-track-mute-follow", results.get("stereo-original"), Array(220).fill(0)],
    ["stereo-track-mute-cleared", results.get("stereo-cleared"), Array(220).fill(0)],
    ["stereo-bus-track-mute", alternate, mutedRoom],
    ["stereo-bus-send-track-mute", threePost, results.get("stereo-bus-send-pre-muted")],
  ]) {
    assert.deepEqual(results.get(label), active.map((sample, index) =>
      index < 48 || (index >= 110 && index < 158) ? sample : mutedResult[index]));
  }
  const sendPost = results.get("stereo-bus-send-post");
  const sendSilent = results.get("stereo-bus-send-silent");
  const sendMuted = results.get("stereo-bus-send-muted");
  const sendCleared = results.get("stereo-bus-send-cleared");
  assert.deepEqual(sendMuted, results.get("stereo-bus-send-disabled"));
  assert.deepEqual(sendMuted, results.get("stereo-bus-send-pre-muted"));
  sendPost.forEach((sample, index) => {
    const unaffected = mutedRoom[index] * (index % 2 ? 1.5 : 1);
    const factor = index % 2 ? 0.5 : 0.25;
    assert.ok(Math.abs(sample - (unaffected + (threePost[index] - unaffected) * factor)) <= 1e-14);
    assert.ok(Math.abs(sendMuted[index] - unaffected) <= 1e-14);
    if (index >= 110) {
      assert.ok(Math.abs(sendSilent[index] - unaffected) <= 1e-14);
      assert.ok(Math.abs(sendCleared[index] - (unaffected + (defaultComp[index] - mutedRoom[index]) * factor)) <= 1e-14);
    }
  });
  assert.deepEqual(sendCleared.slice(0, 110), sendPost.slice(0, 110));
  const sendStep = results.get("stereo-bus-send-auto-step");
  const sendLinearResult = results.get("stereo-bus-send-auto-linear");
  const autoSilent = results.get("stereo-bus-send-auto-silent");
  const autoCleared = results.get("stereo-bus-send-auto-cleared");
  assert.notDeepEqual(sendStep, sendLinearResult);
  sendStep.forEach((sample, index) => {
    const frame = Math.floor(index / 2);
    const active = (frame >= 24 && frame < 55) || frame >= 79;
    const unaffected = mutedRoom[index] * (index % 2 ? 1.5 : 1);
    assert.ok(Math.abs(sample - (unaffected + (active ? 2 * (sendPost[index] - unaffected) : 0))) <= 1e-14);
    if (!active) assert.ok(Math.abs(sendLinearResult[index] - unaffected) <= 1e-14);
    if (frame >= 55) assert.ok(Math.abs(autoSilent[index] - unaffected) <= 1e-14);
  });
  assert.deepEqual(autoCleared.slice(0, 110), sendLinearResult.slice(0, 110));
  assert.notDeepEqual(autoCleared.slice(110), sendLinearResult.slice(110));
  const monoBypass = results.get("mono-bus-clip-bypassed");
  const monoPre = results.get("mono-bus-clip-pre");
  const monoPost = results.get("mono-bus-clip-post");
  const monoSilent = results.get("mono-bus-clip-silent");
  const monoCleared = results.get("mono-bus-clip-cleared");
  const monoMuteRoom = results.get("mono-bus-mute-room");
  const monoMuteTake = results.get("mono-bus-mute-take");
  monoBypass.forEach((sample, index) => {
    assert.ok(Math.abs(sample - (monoMuteRoom[index] + monoMuteTake[index])) <= 1e-14);
    assert.equal(monoPre[index], mixClip(sample * 2));
    assert.equal(monoPost[index], monoPre[index] / 2);
    if (index >= 55) assert.equal(monoSilent[index], mixClip(2 * monoMuteRoom[index]) / 2);
  });
  assert.deepEqual(monoCleared.slice(0, 55), monoPost.slice(0, 55));
  assert.notDeepEqual(monoCleared.slice(55), monoPost.slice(55));
  const mixedUnity = results.get("stereo-bus-mixed-unity");
  const mixedPower = results.get("stereo-bus-mixed-power");
  const mixedCleared = results.get("stereo-bus-mixed-cleared");
  assert.notDeepEqual(mixedUnity, mixedPower);
  mixedPower.forEach((sample, index) => {
    const takeOnly = mutedRoom[index];
    assert.ok(Math.abs(sample - (takeOnly + (mixedUnity[index] - takeOnly) * 0.7071067811865476)) <= 1e-14);
  });
  assert.deepEqual(results.get("stereo-bus-mixed-silent").slice(110), mutedRoom.slice(110));
  assert.deepEqual(mixedCleared.slice(0, 110), mixedUnity.slice(0, 110));
  assert.notDeepEqual(mixedCleared.slice(110), mixedUnity.slice(110));
  const downmixAverage = results.get("mono-bus-downmix-average");
  const downmixPower = results.get("mono-bus-downmix-power");
  const downmixSilent = results.get("mono-bus-downmix-silent");
  const downmixCleared = results.get("mono-bus-downmix-cleared");
  assert.notDeepEqual(downmixAverage, downmixPower);
  downmixAverage.forEach((sample, frame) => {
    const sum = mutedRoom[frame * 2] + mutedRoom[frame * 2 + 1];
    const unaffected = monoMuteTake[frame];
    assert.ok(Math.abs(sample - (unaffected + sum / 2)) <= 1e-14);
    assert.ok(Math.abs(downmixPower[frame] - (unaffected + sum * 0.7071067811865476)) <= 1e-14);
    if (frame >= 55) assert.ok(Math.abs(downmixSilent[frame] - sum / 2) <= 1e-14);
  });
  assert.deepEqual(downmixCleared.slice(0, 55), downmixAverage.slice(0, 55));
  assert.notDeepEqual(downmixCleared.slice(55), downmixAverage.slice(55));
  for (const channel of [0, 1]) {
    assert.ok(mutedRoom.slice(110).some((sample, index) => index % 2 === channel && sample !== 0));
  }
  const pre = results.get("pre-ignore-mute");
  assert.ok(pre[0] === 1 / 64 && pre[55] < 0);
  assert.deepEqual(results.get("post-gain"), pre.map(sample => sample / 2));
  assert.deepEqual(results.get("follow-mute"), Array(110).fill(0));
  assert.deepEqual(results.get("disabled"), Array(110).fill(0));
  assert.deepEqual(results.get("silent-repeat"), [...pre.slice(0, 55), ...Array(55).fill(0)]);
  assert.deepEqual(outputs.get("follow-mute"), Array(110).fill(0.25));
  assert.deepEqual(outputs.get("disabled"), Array(110).fill(0.25));
  assert.deepEqual(outputs.get("silent-repeat"), [...outputs.get("pre-ignore-mute").slice(0, 55), ...Array(55).fill(0.25)]);
  assert.deepEqual(outputs.get("cleared").slice(0, 55), outputs.get("pre-ignore-mute").slice(0, 55));
  assert.notDeepEqual(outputs.get("cleared").slice(55), outputs.get("pre-ignore-mute").slice(55));
  const stereo = outputs.get("stereo-original");
  const stereoCleared = outputs.get("stereo-cleared");
  assert.deepEqual(stereoCleared.slice(0, 110), stereo.slice(0, 110));
  assert.deepEqual(outputs.get("stereo-silent-repeat"), [...stereo.slice(0, 110), ...Array.from({length: 55}, () => [0.25, 0.125]).flat()]);
  for (const channel of [0, 1]) {
    assert.ok(stereoCleared.slice(110).some((sample, index) => index % 2 === channel && sample !== stereo[110 + index]));
  }
  assert.ok(stereo.every((sample, index) => index % 2 === 1 || sample / 0.25 === stereo[index + 1] / 0.125));
  const detector = results.get("stereo-original");
  assert.ok(detector.every((sample, index) => index % 2 === 1 ||
    (index < 110 ? Math.abs(sample) > Math.abs(detector[index + 1]) : Math.abs(sample) < Math.abs(detector[index + 1]))));
  assert.deepEqual(results.get("insert-pre"), pre.map(sample => sample * 4));
  assert.deepEqual(results.get("insert-post"), pre.map(sample => sample * 2));
  assert.deepEqual(results.get("insert-bypassed"), pre);
  assert.deepEqual(results.get("insert-silent-repeat"), [...results.get("insert-pre").slice(0, 55), ...Array(55).fill(0)]);
  assert.ok(outputs.get("insert-pre").some((sample, index) => sample !== outputs.get("insert-bypassed")[index]));
  assert.deepEqual(outputs.get("insert-cleared").slice(0, 55), outputs.get("insert-pre").slice(0, 55));
  assert.notDeepEqual(outputs.get("insert-cleared").slice(55), outputs.get("insert-pre").slice(55));
  const clipped = results.get("clip-post");
  const clip = value => Math.max(-0.25, Math.min(0.25, value));
  assert.deepEqual(clipped, pre.map(sample => clip(sample * 4) / 2));
  assert.ok(clipped.some((sample, index) => sample !== clip(pre[index] * 2)));
  assert.deepEqual(results.get("clip-reversed"), pre.map(sample => clip(sample) * 2));
  assert.notDeepEqual(outputs.get("clip-reversed"), outputs.get("clip-post"));
  assert.deepEqual(results.get("clip-bypassed"), results.get("insert-post"));
  assert.deepEqual(results.get("clip-silent-repeat"), [...clipped.slice(0, 55), ...Array(55).fill(0)]);
  assert.deepEqual(outputs.get("clip-cleared").slice(0, 55), outputs.get("clip-post").slice(0, 55));
  assert.notDeepEqual(outputs.get("clip-cleared").slice(55), outputs.get("clip-post").slice(55));
  const filtered = results.get("fir-post");
  assert.deepEqual(filtered, pre.map((sample, index) => (sample + (pre[index - 1] ?? 0) * 0.75) / 2));
  const retained = pre[54] * 0.75 / 2;
  assert.notEqual(retained, 0);
  assert.deepEqual(results.get("fir-silent-repeat"), [...filtered.slice(0, 55), retained, ...Array(54).fill(0)]);
  assert.notEqual(outputs.get("fir-silent-repeat")[55], 0.25);
  assert.deepEqual(outputs.get("fir-silent-repeat").slice(56), Array(54).fill(0.25));
  assert.deepEqual(outputs.get("fir-cleared").slice(0, 55), outputs.get("fir-post").slice(0, 55));
  assert.notDeepEqual(outputs.get("fir-cleared").slice(55), outputs.get("fir-post").slice(55));
  for (const state of ["post", "silent-repeat", "cleared"]) {
    assert.deepEqual(results.get(`fir-resource-${state}`), results.get(`fir-${state}`));
    assert.deepEqual(outputs.get(`fir-resource-${state}`), outputs.get(`fir-${state}`));
    assert.deepEqual(results.get(`fir-wav-${state}`), results.get(`fir-${state}`));
    assert.deepEqual(outputs.get(`fir-wav-${state}`), outputs.get(`fir-${state}`));
  }
  const parallel = results.get("fir-wav-stereo-post"), shared = results.get("fir-wav-stereo-shared");
  assert.ok(parallel.every((sample, index) => index % 2 !== 0 || sample === shared[index]));
  assert.ok(parallel.some((sample, index) => index % 2 === 1 && sample !== shared[index]));
  const silentStereo = results.get("fir-wav-stereo-silent-repeat");
  assert.deepEqual(silentStereo.slice(0, 110), parallel.slice(0, 110));
  assert.ok(silentStereo.slice(110, 112).every(sample => sample !== 0));
  assert.deepEqual(silentStereo.slice(112), Array(108).fill(0));
  const output = outputs.get("fir-wav-stereo-post");
  assert.ok(output.every((sample, index) => index % 2 === 1 || sample / 0.25 === output[index + 1] / 0.125));
  const clearedStereo = outputs.get("fir-wav-stereo-cleared");
  assert.deepEqual(clearedStereo.slice(0, 110), output.slice(0, 110));
  assert.notDeepEqual(clearedStereo.slice(110), output.slice(110));
  assert.deepEqual(results.get("fir-wav-stereo-pan-pre"), parallel.map(sample => sample * 2));
  assert.deepEqual(results.get("fir-wav-stereo-pan-post"), parallel.map((sample, index) => sample * (index % 2 === 0 ? 0.5 : 1)));
  const panned = outputs.get("fir-wav-stereo-pan-post");
  assert.notDeepEqual(panned, output);
  assert.deepEqual(outputs.get("fir-wav-stereo-pan-cleared").slice(0, 110), panned.slice(0, 110));
  assert.notDeepEqual(outputs.get("fir-wav-stereo-pan-cleared").slice(110), panned.slice(110));
  assert.deepEqual(results.get("fir-wav-stereo-pan-automation-pre"), results.get("fir-wav-stereo-pan-pre"));
  const automated = results.get("fir-wav-stereo-pan-automation-post");
  assert.deepEqual(automated, parallel.map((sample, index) => {
    const frame = Math.floor(index / 2);
    const attenuatedChannel = frame % 55 < 24 ? 0 : 1;
    return index % 2 === attenuatedChannel ? sample * 0.5 : sample;
  }));
  const after = outputs.get("fir-wav-stereo-pan-automation-cleared");
  const before = outputs.get("fir-wav-stereo-pan-automation-post");
  assert.deepEqual(after.slice(0, 110), before.slice(0, 110));
  assert.notDeepEqual(after.slice(110), before.slice(110));
  const prefix = "fir-wav-stereo-pan-automation-gain-";
  assert.deepEqual(results.get(prefix + "pre"), results.get("fir-wav-stereo-pan-automation-pre"));
  assert.deepEqual(results.get(prefix + "post"), automated.map((sample, index) =>
    sample * (Math.floor(index / 2) % 55 < 24 ? 1 : 2)));
  assert.notDeepEqual(outputs.get(prefix + "post"), before);
  assert.deepEqual(outputs.get(prefix + "cleared").slice(0, 110), outputs.get(prefix + "post").slice(0, 110));
  assert.notDeepEqual(outputs.get(prefix + "cleared").slice(110), outputs.get(prefix + "post").slice(110));
  const linearPrefix = prefix + "linear-";
  assert.deepEqual(results.get(linearPrefix + "pre"), results.get(prefix + "pre"));
  assert.notDeepEqual(results.get(linearPrefix + "post"), results.get(prefix + "post"));
  assert.deepEqual(outputs.get(linearPrefix + "cleared").slice(0, 110), outputs.get(linearPrefix + "post").slice(0, 110));
  assert.notDeepEqual(outputs.get(linearPrefix + "cleared").slice(110), outputs.get(linearPrefix + "post").slice(110));
  const boundaryPrefix = linearPrefix + "boundaries-";
  assert.deepEqual(results.get(boundaryPrefix + "pre"), results.get(linearPrefix + "pre"));
  assert.notDeepEqual(results.get(boundaryPrefix + "post"), results.get(linearPrefix + "post"));
  assert.deepEqual(outputs.get(boundaryPrefix + "cleared").slice(0, 110), outputs.get(boundaryPrefix + "post").slice(0, 110));
  assert.notDeepEqual(outputs.get(boundaryPrefix + "cleared").slice(110), outputs.get(boundaryPrefix + "post").slice(110));
  assert.ok(outputs.get("pre-ignore-mute").some((sample, index) => sample < outputs.get("post-gain")[index] && outputs.get("post-gain")[index] < 0.25));
}

const cases = JSON.parse(await readFile(join(directory, "cases.json"), "utf8"));
for (const test of cases) {
  const archive = await readFile(join(directory, `${test.name}.ostfp`));
  const wav = await readFile(join(directory, `${test.name}.wav`));
  const bind = () => bindOstfpProductionWave(archive, test.expected, test.limits, test.resource, test.asset, test.path, wav, test.review ?? undefined);
  if (test.error) {
    await assert.rejects(bind, error => error.diagnostic?.code === test.error, test.name);
    continue;
  }
  const edited = await bind();
  const reopened = await inspectEditionOstfp(edited.copyBytes(), test.limits);
  assert.deepEqual(reopened.unboundResources.map(row => row.resourceId),
    test.name === "alternate-repeat-render" ? ["room", "alternate-room"] : ["room"]);
  assert.deepEqual(Buffer.from(reopened.resolveResource("mix/production.json", "productionAsset", "take").copyBytes()), wav);
  assert.equal(reopened.inspectNativeAudioRegionPlacement("take-region", 64).sampleRateHz, 44_100);
  if (test.name === "correct") {
    const croppedPlain = await stageOstfpNativeAudioRegionCrop(edited.copyBytes(), await edited.identify(),
      test.limits, "take-region", 1, 6, 64);
    const plainAfter = await inspectEditionOstfp(croppedPlain.copyBytes(), test.limits);
    assert.equal(Object.hasOwn(JSON.parse(Buffer.from(plainAfter.readMember("manifest.json").copyBytes())), "history"), false);
    assert.equal(plainAfter.inspectNativeAudioRegionPlacement("take-region", 64).sourceStartFrame, 1);
  }
  if (test.name === "companions") {
    const identity = await edited.identify();
    const cropped = await stageOstfpNativeAudioRegionCrop(edited.copyBytes(), identity, test.limits, "take-region", 1, 6, 64);
    const checked = await inspectEditionOstfp(cropped.copyBytes(), test.limits);
    const oldPin = (await reopened.readMember("mix/production.json").identify()).sha256;
    const newPin = (await checked.readMember("mix/production.json").identify()).sha256;
    assert.notEqual(newPin, oldPin);
    for (const role of ["expression", "dsp"]) {
      const path = `companions/${role}.json`;
      const before = Buffer.from(reopened.readMember(path).copyBytes()).toString("utf8");
      assert.equal(Buffer.from(checked.readMember(path).copyBytes()).toString("utf8"), before.replace(oldPin, newPin));
      assert.deepEqual(checked.resolveResource(path, `${role}Resource`, "shared").copyBytes(),
        reopened.readMember("shared/evidence.bin").copyBytes());
    }
    assert.deepEqual(Buffer.from(checked.resolveResource("mix/production.json", "productionAsset", "take").copyBytes()), wav);
  }
  if (test.name === "companion-lane") {
    const identity = await edited.identify();
    await assert.rejects(stageOstfpAudioVisitCompSelection(edited.copyBytes(), identity, test.limits,
      "room-group", "fade-plan", "fade-repeat", null, 512), error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
    await assert.rejects(stageOstfpNativeAudioRegionCrop(edited.copyBytes(), identity, test.limits, "take-region", 1, 6, 64),
      error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
  }
  if (test.name === "reviewed-companions") {
    const review = { historyId: "before-mixed-crop", historyPath: "history/before-mixed-crop.ostfp",
      newIds: { generation: "mixed-crop-generation", reproducibility: "mixed-crop-reproducibility" }, maxDocumentBytes: 16_000 };
    const identity = await edited.identify();
    const candidate = await stageOstfpNativeAudioRegionCrop(edited.copyBytes(), identity, test.limits, "take-region", 1, 6, 64, review);
    const checked = await inspectEditionOstfp(candidate.copyBytes(), test.limits);
    const production = checked.readMember("mix/production.json");
    const expression = JSON.parse(Buffer.from(checked.readMember("companions/expression.json").copyBytes()));
    assert.equal(expression.productionSha256, (await production.identify()).sha256);
    assert.deepEqual(checked.readMember("companions/dsp.json").copyBytes(), reopened.readMember("companions/dsp.json").copyBytes());
    const manifest = JSON.parse(Buffer.from(checked.readMember("manifest.json").copyBytes()));
    const declarations = manifest.documents.filter(doc => !["generation", "reproducibility"].includes(doc.role));
    assert.deepEqual(declarations.map(doc => doc.role), ["dsp", "expression", "productionSession"]);
    for (const role of ["generation", "reproducibility"]) {
      const evidence = JSON.parse(Buffer.from(checked.readMember(`evidence/${role}.json`).copyBytes()));
      assert.equal(evidence.id, review.newIds[role]);
      assert.deepEqual(evidence.subject.documents, declarations);
      assert.equal(evidence.subject.history.at(-1).sha256, identity.sha256);
      if (role === "reproducibility") assert.equal(evidence.assertion, "unknown");
    }
    for (const path of ["shared/evidence.bin", test.path]) {
      assert.deepEqual(checked.readMember(path).copyBytes(), reopened.readMember(path).copyBytes());
    }
    const restored = await restoreCandidateHistorySnapshot(candidate.copyBytes(), test.limits, review.historyId, test.limits);
    assert.deepEqual(restored.output.copyBytes(), edited.copyBytes());
    await writeFile(join(directory, "mixed-crop-js.ostfp"), candidate.copyBytes(), { flag: "wx" });
  }
  if (test.name === "tempo-move") {
    const review = { historyId: "before-tempo-move", historyPath: "history/before-tempo-move.ostfp",
      newIds: { generation: "tempo-move-generation", reproducibility: "tempo-move-reproducibility" }, maxDocumentBytes: 16_000 };
    const stage = async (snapshot, start = 241) => stageOstfpNativeAudioRegionMove(snapshot.copyBytes(), await snapshot.identify(),
      test.limits, "take-region", start, 64, review);
    const moved = await stage(edited);
    const after = await inspectEditionOstfp(moved.copyBytes(), test.limits);
    const placed = after.inspectNativeAudioRegionPlacement("take-region", 64);
    assert.deepEqual([placed.start.sourceTick, placed.end.sourceTick, placed.sourceStartFrame, placed.sourceFrameCount], [241, 721, 0, 8]);
    const positions = readCoreSourceFramePositions(after.score.original.copyBytes(), [241, 721], 48_000, test.limits.maxExpandedBytes, 64);
    assert.deepEqual(positions.map(row => [row.numerator, row.denominator, row.sampleFrame]), [
      ["90375", "16", 5648], ["75125", "4", 18781],
    ]);
    await writeFile(join(directory, "tempo-move-js.pcm"), renderReferencePcm(after, [placed], test.limits), { flag: "wx" });
    await checkRevisionGuardedEdit({
      database: join(directory, "tempo-move-js.sqlite"), limits: test.limits, original: edited,
      expectedBytes: moved.copyBytes(), competitor: await stage(edited, 720), historyId: review.historyId, stage,
    });
  }
  if (test.name === "history" || test.name === "reviewed-evidence") {
    const original = await readFile(join(directory, "active-evidence.ostfp"));
    const restored = await restoreCandidateHistorySnapshot(edited.copyBytes(), test.limits, test.review?.historyId ?? "reviewed", test.limits);
    assert.deepEqual(Buffer.from(restored.output.copyBytes()), original);
  }
  if (test.name === "selective-repeat-render" || test.name === "alternate-repeat-render") {
    const roomWave = await readFile(join(directory, `${test.name}-room.wav`));
    let full = await bindOstfpProductionWave(edited.copyBytes(), await edited.identify(), test.limits,
      "room", "pkg-room", "recordings/room.wav", roomWave);
    const alternate = test.name === "alternate-repeat-render" ? await readFile(join(directory, "alternate-room.wav")) : null;
    if (alternate) {
      full = await bindOstfpProductionWave(full.copyBytes(), await full.identify(), test.limits,
        "alternate-room", "pkg-alternate", "recordings/alternate-room.wav", alternate);
      const companionInput = await readFile(join(directory, "visit-comp-companions-input.ostfp"));
      const companionProject = await inspectEditionOstfp(companionInput, test.limits);
      const companionSet = await stageOstfpAudioVisitCompSelection(companionInput, await companionProject.original.identify(),
        test.limits, "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512);
      const companionCleared = await clearOstfpAudioVisitCompSelection(companionSet.copyBytes(), await companionSet.identify(),
        test.limits, "room-group", "fade-plan", "fade-repeat", 512);
      for (const [mode, candidate] of [["set", companionSet], ["clear", companionCleared]]) {
        assert.deepEqual(Buffer.from(candidate.copyBytes()), await readFile(join(directory, `visit-comp-companions-${mode}.ostfp`)));
        const view = await inspectEditionOstfp(candidate.copyBytes(), test.limits);
        for (const [lane, expected] of [["song-energy", 0.5], ["track-energy", 0.75]]) {
          const sample = await sampleExpressionSourceLane(view, lane, 1, 16);
          assert.equal(sample.value, expected);
          assert.deepEqual(sample.target, (await sampleExpressionSourceLane(companionProject, lane, 1, 16)).target);
        }
      }
      const productionTarget = await readFile(join(directory, "visit-comp-production-target.ostfp"));
      const targetProject = await inspectEditionOstfp(productionTarget, test.limits);
      await assert.rejects(stageOstfpAudioVisitCompSelection(productionTarget, await targetProject.original.identify(),
        test.limits, "room-group", "fade-plan", "fade-repeat", "alternate-comp", 512),
      failure => failure.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT");
      await checkVisitCompEvidence({ ...test.limits, maxArchiveBytes: 160_000, maxExpandedBytes: 160_000 });
      await checkVisitCompDetachedDsp(test.limits);
      await checkVisitCompRoutedDsp(test.limits);
      await checkReviewedVisitChain({ ...test.limits, maxArchiveBytes: 250_000, maxExpandedBytes: 250_000 });
      await checkVisitSidechainDetector(test.limits);
      const stage = async (archive, compId, visitId = "fade-repeat", maxChecks = 512, identity) =>
        stageOstfpAudioVisitCompSelection(archive.copyBytes(), identity ?? await archive.identify(), test.limits,
          "room-group", "fade-plan", visitId, compId, maxChecks);
      const alternateCandidate = await stage(full, "alternate-comp");
      assert.deepEqual((await stage(alternateCandidate, "alternate-comp")).copyBytes(), alternateCandidate.copyBytes());
      const pinned = await stage(alternateCandidate, "room-comp", "fade-cut");
      const silent = await stage(pinned, null);
      const reviewedIdentity = await silent.identify();
      const clear = snapshot => clearOstfpAudioVisitCompSelection(snapshot.copyBytes(), reviewedIdentity, test.limits,
        "room-group", "fade-plan", "fade-repeat", 512);
      const cleared = await clear(silent);
      for (const [choice, output] of [["alternate", alternateCandidate], ["silent", silent], ["cleared", cleared]]) {
        assert.deepEqual(Buffer.from(output.copyBytes()), await readFile(join(directory, `repeat-comp-sdk-${choice}.ostfp`)));
      }
      const states = {
        edited: ["room-comp", "saved", "default"],
        original: [null, "visit", "silence"],
        rival: ["alternate-comp", "visit", "alternate"],
      };
      await checkRevisionGuardedEdit({
        database: join(directory, "repeat-comp-public-js.sqlite"), limits: test.limits, original: silent,
        expectedBytes: cleared.copyBytes(), competitor: await stage(silent, "alternate-comp"), historyId: null, stage: clear,
        verify: async (snapshot, state) => {
          const project = await inspectEditionOstfp(snapshot.copyBytes(), test.limits);
          const [compId, source, pcm] = states[state];
          const segments = [];
          for (const visitId of ["fade-cut", "fade-repeat"]) {
            const visit = project.inspectAudioVisit("fade-plan", visitId, 512);
            const expected = visitId === "fade-repeat" ? { compId, source } : { compId: "room-comp", source: "visit" };
            assert.deepEqual(visit.groups, [{ groupId: "room-group", ...expected }]);
            for (const [index, segment] of visit.segments.entries()) {
              const active = new Set(visit.slices.filter(row => row.segmentIndex === index).map(row => row.regionId));
              segments.push([segment.sourceStartTick, segment.sourceEndTick, active]);
            }
          }
          assert.deepEqual(renderFadedOverlap(project, test.limits, [0, 375, 875, 1375], segments),
            await readFile(join(directory, `repeat-comp-${pcm}.pcm`)));
        },
      });
      await assert.rejects(stage(full, "missing-comp"), error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
      await assert.rejects(stage(full, null, "fade-repeat", 0), error => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
      await assert.rejects(stage(silent, "alternate-comp", "fade-repeat", 512, await full.identify()),
        error => error.diagnostic?.code === "SDK.STALE_ARTIFACT");
    }
    const savedBytes = alternate ? await readFile(join(directory, "repeat-comp-candidate.ostfp")) : full.copyBytes();
    const after = await inspectEditionOstfp(savedBytes, test.limits);
    const selectedSegments = [];
    const repeatedOutput = alternate ? "alternate-room-output" : null;
    for (const [visitId, compId, source, output] of [
      ["fade-cut", "room-comp", "saved", "room-region"], ["fade-repeat", alternate ? "alternate-comp" : null, "visit", repeatedOutput],
    ]) {
      const selected = after.inspectAudioVisit("fade-plan", visitId, 512);
      assert.deepEqual(selected.groups, [{ groupId: "room-group", compId, source }]);
      for (const [index, segment] of selected.segments.entries()) {
        const audible = new Set(selected.slices.filter(row => row.segmentIndex === index).map(row => row.regionId));
        assert.deepEqual(audible, new Set(output ? ["take-region", output] : ["take-region"]));
        selectedSegments.push([segment.sourceStartTick, segment.sourceEndTick, audible]);
      }
    }
    assert.deepEqual(Buffer.from(after.readMember("recordings/room.wav").copyBytes()), roomWave);
    if (alternate) {
      const recovered = await restoreCandidateHistorySnapshot(savedBytes, test.limits, "before-repeat-comp", test.limits);
      const before = await inspectEditionOstfp(recovered.output.copyBytes(), test.limits);
      const independentlyBound = await inspectEditionOstfp(full.copyBytes(), test.limits);
      assert.deepEqual(before.memberPaths, independentlyBound.memberPaths);
      for (const path of before.memberPaths) {
        assert.deepEqual(before.readMember(path).copyBytes(), independentlyBound.readMember(path).copyBytes());
      }
      assert.deepEqual(before.inspectAudioVisit("fade-plan", "fade-repeat", 512).groups,
        [{ groupId: "room-group", compId: "room-comp", source: "saved" }]);
      assert.deepEqual(after.inspectAudioVisit("fade-plan", "fade-cut", 512), before.inspectAudioVisit("fade-plan", "fade-cut", 512));
      assert.deepEqual(Buffer.from(after.readMember("recordings/alternate-room.wav").copyBytes()), alternate);
      const point = after.inspectVisitPlayback("fade-plan", "fade-repeat", 1, 512);
      const selected = point.playback.regions.find(region => region.id === repeatedOutput);
      assert.ok(selected && !selected.regionMuted && selected.status === "bound");
      const saved = new Map(after.inspectPlaybackAt(point.playback.sourceTick).regions.map(region => [region.id, region]));
      assert.equal(saved.get("room-region").regionMuted, false);
      assert.equal(saved.get(repeatedOutput).regionMuted, true);
    }
    await writeFile(join(directory, `${test.name}-js.pcm`),
      renderFadedOverlap(after, test.limits, [0, 375, 875, 1375], selectedSegments), { flag: "wx" });
  }
  if (test.name === "overlap-render" || test.name === "tempo-fade-render") {
    const roomWave = await readFile(join(directory, `${test.name}-room.wav`));
    const full = await bindOstfpProductionWave(edited.copyBytes(), await edited.identify(), test.limits,
      "room", "pkg-room", "recordings/room.wav", roomWave);
    const moved = await stageOstfpNativeAudioRegionMove(full.copyBytes(), await full.identify(), test.limits, "room-region", 0, 64);
    const after = await inspectEditionOstfp(moved.copyBytes(), test.limits);
    const boundaries = test.name === "tempo-fade-render" ? [0, 375, 875, 1375] : [0, 375, 750];
    await writeFile(join(directory, `${test.name}-js.pcm`), renderFadedOverlap(after, test.limits, boundaries), { flag: "wx" });
    if (test.name === "tempo-fade-render") {
      const visit = after.inspectAudioVisit("fade-plan", "fade-cut", 256);
      const sourceSegments = visit.segments.map(segment => [segment.sourceStartTick, segment.sourceEndTick]);
      assert.deepEqual(sourceSegments, [[0, 1], [2, 3]]);
      assert.deepEqual(visit.segments.map(segment => segment.entry), ["visit-entry", "hard-cut"]);
      const resumed = new Map(visit.slices.filter(row => row.segmentIndex === 1).map(row => [row.regionId, row]));
      for (const [region, numerator, denominator] of [["take-region", "25725", "512"], ["room-region", "907", "16"]]) {
        const slice = resumed.get(region);
        assert.equal(slice.regionStartOffsetTicks, 2);
        assert.equal(slice.phase.status, "integrated");
        assert.deepEqual(slice.phase.start, { numerator, denominator });
      }
      const cut = renderFadedOverlap(after, test.limits, boundaries, sourceSegments);
      await writeFile(join(directory, "tempo-cut-js.pcm"), cut, { flag: "wx" });
      const route = after.inspectPerformancePlanRoute("fade-plan");
      assert.deepEqual(route.visits.map(row => [row.visitId, row.sourceTick, row.performanceTick]), [
        ["fade-cut", 0, 0], ["fade-repeat", 0, 2],
      ]);
      assert.deepEqual(after.inspectAudioVisit("fade-plan", "fade-repeat", 256), visit);
      const planSegments = route.visitSegments.flatMap(row => row.segments);
      assert.deepEqual(planSegments.map(row => [row.sourceStartTick, row.performanceStartTick, row.durationTicks]), [
        [0, 0, 1], [2, 1, 1], [0, 2, 1], [2, 3, 1],
      ]);
      const repeated = renderFadedOverlap(after, test.limits, boundaries,
        planSegments.map(row => [row.sourceStartTick, row.sourceStartTick + row.durationTicks]));
      assert.equal(repeated.length, 110 * 4);
      assert.deepEqual(repeated.subarray(0, cut.length), cut);
      await writeFile(join(directory, "tempo-repeat-js.pcm"), repeated, { flag: "wx" });
    }
  }
  if (test.name === "faded-overlap") {
    const roomWave = await readFile(join(directory, "room-source.wav"));
    const source = await bindOstfpProductionWave(edited.copyBytes(), await edited.identify(), test.limits,
      "room", "pkg-room", "recordings/room.wav", roomWave);
    const moved = await stageOstfpNativeAudioRegionMove(source.copyBytes(), await source.identify(), test.limits, "room-region", 0, 64);
    const after = await inspectEditionOstfp(moved.copyBytes(), test.limits);
    const placements = after.inspectNativeAudioRegionPlacements(["room-region", "take-region"], 64);
    assert.deepEqual(placements.map(row => [row.start.sourceTick, row.end.sourceTick, row.sourceStartFrame, row.sourceFrameCount]),
      [[0, 480, 2, 4], [0, 480, 0, 8]]);
    const document = JSON.parse(Buffer.from(after.readMember("mix/production.json").copyBytes()));
    assert.deepEqual(document.audioRegions.map(row => [row.fadeInTicks, row.fadeOutTicks]), [[60, 120], [60, 120]]);
    await writeFile(join(directory, "faded-overlap-js.ostfp"), moved.copyBytes(), { flag: "wx" });
  }
  if (test.name === "invalid-fade" || test.name === "managed-take") {
    const identity = await edited.identify();
    const invalidFade = test.name === "invalid-fade";
    const code = invalidFade ? "SDK.INVALID_STRUCTURE" : "SDK.UNSUPPORTED_FORMAT";
    await assert.rejects(stageOstfpNativeAudioRegionMove(edited.copyBytes(), identity, test.limits, "take-region", 240, 64),
      error => error.diagnostic?.code === code && (!invalidFade || error.pointer === "/audioRegions/0/fadeOutTicks"));
  }
  if (test.name === "reviewed-evidence") {
    const evidence = JSON.parse(Buffer.from(reopened.readMember("evidence/reproducibility.json").copyBytes()).toString("utf8"));
    assert.equal(evidence.assertion, "unknown");
    assert.equal(evidence.id, "bound-reproducibility");
    assert.equal(evidence.subject.bindings.at(-1).resourceId, "take");
    const regions = ["room-region", "take-region"];
    assert.throws(() => reopened.inspectNativeAudioRegionPlacements(regions, 64),
      error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
    const roomWave = await readFile(join(directory, "room-source.wav"));
    const nextReview = {
      historyId: "before-room", historyPath: "history/before-room.ostfp",
      newIds: { generation: "room-generation", reproducibility: "room-reproducibility" },
      maxDocumentBytes: test.review.maxDocumentBytes,
    };
    const twice = await bindOstfpProductionWave(edited.copyBytes(), await edited.identify(), test.limits,
      "room", "pkg-room", "recordings/room.wav", roomWave, nextReview);
    const twiceReopened = await inspectEditionOstfp(twice.copyBytes(), test.limits);
    assert.deepEqual(twiceReopened.unboundResources, []);
    const placed = twiceReopened.inspectNativeAudioRegionPlacements(regions, 64);
    assert.deepEqual(placed.map(row => [row.regionId, row.channelId, row.sourceAssetId, row.sampleRateHz,
      row.sourceStartFrame, row.sourceFrameCount, row.start.sampleFrame, row.end.sampleFrame, row.end.numerator, row.end.denominator]), [
      ["room-region", "room-track", "room", 48_000, 2, 4, 11_250, 22_500, "22500", "1"],
      ["take-region", "take-track", "take", 44_100, 0, 8, 0, 10_336, "165375", "16"],
    ]);
    const moveReview = { historyId: "before-room-move", historyPath: "history/before-room-move.ostfp",
      newIds: { generation: "move-generation", reproducibility: "move-reproducibility" }, maxDocumentBytes: 16_000 };
    const moveIdentity = await twice.identify();
    const move = start => stageOstfpNativeAudioRegionMove(twice.copyBytes(), moveIdentity, test.limits, "room-region", start, 64, moveReview);
    assert.deepEqual((await move(480)).copyBytes(), twice.copyBytes());
    for (const badStart of [-1, Number.MAX_SAFE_INTEGER]) {
      await assert.rejects(move(badStart), error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
    }
    const moved = await move(240);
    const movedProject = await inspectEditionOstfp(moved.copyBytes(), test.limits);
    const movedPlacements = movedProject.inspectNativeAudioRegionPlacements(regions, 64);
    const [room, take] = movedPlacements;
    assert.deepEqual([room.start.sourceTick, room.end.sourceTick, room.sourceStartFrame, room.sourceFrameCount], [240, 720, 2, 4]);
    assert.deepEqual(take, placed[1]);
    const beforeMove = await restoreCandidateHistorySnapshot(moved.copyBytes(), test.limits, moveReview.historyId, test.limits);
    assert.deepEqual(beforeMove.output.copyBytes(), twice.copyBytes());
    await writeFile(join(directory, "room-move-js.pcm"), renderReferencePcm(movedProject, movedPlacements, test.limits), { flag: "wx" });
    for (const [resource, originalWave] of [["take", wav], ["room", roomWave]]) {
      assert.deepEqual(Buffer.from(twiceReopened.resolveResource("mix/production.json", "productionAsset", resource).copyBytes()), originalWave);
    }
    await writeFile(join(directory, "reopened-regions-js.pcm"), renderReferencePcm(twiceReopened, placed, test.limits), { flag: "wx" });
    const cropReview = { historyId: "before-room-crop", historyPath: "history/before-room-crop.ostfp",
      newIds: { generation: "crop-generation", reproducibility: "crop-reproducibility" }, maxDocumentBytes: 16_000 };
    const twiceIdentity = await twice.identify();
    const crop = (identity, start, count, review) => stageOstfpNativeAudioRegionCrop(twice.copyBytes(), identity, test.limits,
      "room-region", start, count, 64, review);
    const croppedBytes = (await crop(twiceIdentity, 3, 3, cropReview)).copyBytes();
    assert.deepEqual((await crop(twiceIdentity, 2, 4, cropReview)).copyBytes(), twice.copyBytes());
    for (const [identity, start, count, review, code] of [
      [test.expected, 3, 3, cropReview, "SDK.STALE_ARTIFACT"],
      [twiceIdentity, 3, 3, undefined, "SDK.UNSUPPORTED_FORMAT"],
      [twiceIdentity, 1, 0, cropReview, "SDK.INVALID_ARGUMENT"],
      [twiceIdentity, 7, 2, cropReview, "SDK.INVALID_ARGUMENT"],
    ]) {
      await assert.rejects(crop(identity, start, count, review), error => error.diagnostic?.code === code);
    }
    const cropped = await inspectEditionOstfp(croppedBytes, test.limits);
    const cropPlacements = cropped.inspectNativeAudioRegionPlacements(regions, 64);
    assert.deepEqual(cropPlacements[1], placed[1]);
    assert.deepEqual(cropPlacements[0], { ...placed[0], sourceStartFrame: 3, sourceFrameCount: 3 });
    const beforeCrop = await restoreCandidateHistorySnapshot(croppedBytes, test.limits, "before-room-crop", test.limits);
    assert.deepEqual(beforeCrop.output.copyBytes(), twice.copyBytes());
    const peerCrop = await inspectEditionOstfp(await readFile(join(directory, "room-crop.ostfp")), test.limits);
    assert.deepEqual(cropped.readMember("mix/production.json").copyBytes(), peerCrop.readMember("mix/production.json").copyBytes());
    await writeFile(join(directory, "room-crop-js.pcm"), renderReferencePcm(cropped, cropPlacements, test.limits), { flag: "wx" });
    const secondEvidence = JSON.parse(Buffer.from(twiceReopened.readMember("evidence/reproducibility.json").copyBytes()));
    assert.equal(secondEvidence.id, "room-reproducibility");
    assert.equal(secondEvidence.assertion, "unknown");
    assert.deepEqual(secondEvidence.subject.bindings.map(row => row.resourceId), ["take", "room"]);
    const first = await restoreCandidateHistorySnapshot(twice.copyBytes(), test.limits, nextReview.historyId, test.limits);
    assert.deepEqual(first.output.copyBytes(), edited.copyBytes());
    const beforeBoth = await restoreCandidateHistorySnapshot(twice.copyBytes(), test.limits, test.review.historyId, test.limits);
    assert.deepEqual(Buffer.from(beforeBoth.output.copyBytes()), archive);
    await checkRevisionGuardedEdit({
      database: join(directory, "crop-save-js.sqlite"), limits: test.limits, original: twice,
      expectedBytes: croppedBytes, competitor: await crop(twiceIdentity, 4, 2, cropReview), historyId: cropReview.historyId,
      stage: async snapshot => {
        const candidate = await stageOstfpNativeAudioRegionCrop(snapshot.copyBytes(), await snapshot.identify(),
          test.limits, "room-region", 3, 3, 64, cropReview);
        const preview = await inspectEditionOstfp(candidate.copyBytes(), test.limits);
        assert.deepEqual(preview.inspectNativeAudioRegionPlacement("room-region", 64), cropPlacements[0]);
        return candidate;
      },
    });
  }
  await writeFile(join(directory, `${test.name}-bound-js.ostfp`), edited.copyBytes(), { flag: "wx" });
}
