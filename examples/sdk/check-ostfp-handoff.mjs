// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { writeSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { link, lstat, mkdtemp, open, rmdir, unlink, writeFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { isDeepStrictEqual, parseArgs } from "node:util";

const { positionals: [directory, exportedWave, portableMeasurement, suppliedReplayArchive], values: options } = parseArgs({
  allowPositionals: true,
  options: {
    "python-reader": { type: "string" },
    "cpp-reader": { type: "string" },
    "rust-reader": { type: "string" },
    "c-reader": { type: "string" },
    "opening-report": { type: "string" },
    "reviewed-companion-archive": { type: "string" },
    "expected-archive-sha256": { type: "string" },
    "receipt-sha256": { type: "string" },
    "export-reviewed-companion-preview": { type: "string" },
    "export-required-preview": { type: "string" },
    "preview-report": { type: "string" }, "supplied-preset": { type: "string" },
    "supplied-asset": { type: "string", multiple: true },
    "asset-refusal": { type: "string" }, "wrong-asset": { type: "string" },
    "coverage-refusal": { type: "string" }, "refused-wave": { type: "string" },
    "edited-automation": { type: "string" },
    "missing-preset-report": { type: "string" }, "wrong-preset-report": { type: "string" },
    "withdrawn-preset-report": { type: "string" },
  },
});
if (!directory) throw new Error("Pass the fixture directory created by check-ostfp-handoff.py --export.");
if (options["reviewed-companion-archive"] === undefined &&
    ["expected-archive-sha256", "receipt-sha256", "export-reviewed-companion-preview"].some(key => options[key] !== undefined)) {
  throw new Error("Pass --reviewed-companion-archive when reviewing or exporting a required receipt.");
}
if (options["supplied-asset"] && !(portableMeasurement && exportedWave)) {
  throw new Error("Supply a measured Portable DSP export when checking explicit asset IDs.");
}
if (Boolean(options["asset-refusal"]) !== Boolean(options["wrong-asset"]) ||
    (options["asset-refusal"] && !options["supplied-asset"]?.length)) {
  throw new Error("Pass an asset refusal report and its wrong ID=FILE bytes with the successful asset export.");
}
if ((options["preview-report"] && (!exportedWave || portableMeasurement)) ||
    (options["supplied-preset"] && !(options["preview-report"] || (exportedWave && portableMeasurement)))) {
  throw new Error("Supply a base preview report or a measured Portable DSP export when checking preset bytes.");
}
const replayArchive = suppliedReplayArchive ?? join(directory, "portable-replay.ostfp");
const coverageRefusal = options["coverage-refusal"];
const refusedWave = options["refused-wave"];
const presetReports = [options["missing-preset-report"], options["wrong-preset-report"]];
if (presetReports.some(Boolean) &&
    !(presetReports.every(Boolean) && portableMeasurement && exportedWave && options["supplied-preset"])) {
  throw new Error("Pass both preset refusal reports with a measured Portable DSP export and supplied preset.");
}
const withdrawnPresetReport = options["withdrawn-preset-report"];
if (withdrawnPresetReport && !(presetReports.every(Boolean) && portableMeasurement && exportedWave && options["supplied-preset"])) {
  throw new Error("A withdrawal report needs the measured render, supplied preset and both initial refusal reports.");
}
if (Boolean(coverageRefusal) !== Boolean(refusedWave) || (coverageRefusal && !(portableMeasurement && exportedWave))) {
  throw new Error("Pass --coverage-refusal and --refused-wave together with a measured Portable DSP export.");
}
if (options["edited-automation"] && !(portableMeasurement && exportedWave)) {
  throw new Error("An edited automation control requires the measured Portable DSP export.");
}
const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const sdkEntry = installed
  ? pathToFileURL(resolve(installed, "dist/index.js"))
  : new URL("../../sdk/typescript/dist/index.js", import.meta.url);
const sdk = await import(sdkEntry);
const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 32 };
const reportBytes = await readBounded(join(directory, "report.json"), 65536);
const report = JSON.parse(reportBytes);
const requiredPreviewOutput = options["export-required-preview"];
if (requiredPreviewOutput !== undefined && (!report.requiredPresetPreflight || !report.requiredPresetPreview)) {
  throw new Error("The fixture must contain a reviewed preview that requires the supplied preset.");
}
let verifiedRequiredPreview;
assert.equal(sdk.SDK_VERSION, report.sdkVersion, "Use the SDK version recorded by the handoff.");
if (options["cpp-reader"] || options["rust-reader"] || options["c-reader"]) {
  assert(report.requiredAssetsPreflight?.missingBoth && report.requiredAssetsPreflight?.wrongBatch,
    "Generate the current external-asset fixtures before running the native reader.");
}
const parseMember = (project, path) => JSON.parse(Buffer.from(project.readMember(path).copyBytes()));
if (options["reviewed-companion-archive"] !== undefined) {
  const result = await reviewCompanionPreview();
  writeSync(1, JSON.stringify(result) + "\n");
  process.exit(result.status === "retained-audio" ? 0 : 2);
}

function sourceClock(project, coverage) {
  const scoreBytes = project.score.original.copyBytes();
  const { timeline } = JSON.parse(Buffer.from(scoreBytes));
  const start = coverage.startTick;
  const end = start + coverage.durationTicks;
  const ticks = [start, ...timeline.tempoChanges.map(row => row.at).filter(at => start < at && at < end), end];
  const boundaries = sdk.readCoreSourceFramePositions(scoreBytes, ticks, 48000, limits.maxArchiveBytes, 4096)
    .map(({ sourceTick: tick, numerator, denominator, sampleFrame }) => ({ tick, numerator, denominator, sampleFrame }));
  assert.equal(boundaries[0].denominator, "1");
  assert.equal(boundaries.at(-1).denominator, "1");
  const frames = boundaries.at(-1).sampleFrame - boundaries[0].sampleFrame;
  assert(frames >= 1 && frames <= 96000);
  return { frames, boundaries };
}

async function renderRetainedEffect(project, declaration, dry, boundaries, externalAssets) {
  const dsp = parseMember(project, "dsp.json");
  const graph = dsp.graphs.find(row => row.id === declaration.graphId);
  const production = parseMember(project, "production.json");
  const lanes = production.automation ?? [];
  const original = project;
  const frames = dry.length / 2;
  const rawFrames = frames + graph.tailFrames;
  const offset = graph.compensationFrames;
  assert(offset >= 0 && offset <= graph.tailFrames && graph.tailFrames <= 4096);
  let automation;
  if (lanes.length) {
    assert.equal(lanes.length, 1);
    const [lane] = lanes;
    const [parameter] = graph.parameters;
    const gainNode = graph.nodes.find(node => node.id === parameter?.nodeId);
    const incoming = graph.connections.filter(edge => edge.from.kind === "input");
    assert.equal(graph.parameters.length, 1);
    assert.deepEqual(lane.target, { kind: "device", deviceId: declaration.deviceId, parameterId: parameter.id });
    assert(["step", "linear"].includes(lane.interpolation) && lane.valueType === "number");
    assert.deepEqual([gainNode.kind, gainNode.gain, parameter.field, parameter.scale, parameter.quantization],
      ["gain", 1, "gain", "linear", "continuous"]);
    assert(parameter.minimum >= 0 && parameter.minimum < parameter.maximum && parameter.maximum === 1);
    assert.equal(graph.inputs.length, 1);
    assert.equal(graph.inputs[0].binding, "main");
    assert.equal(incoming.length, 1);
    assert.deepEqual(incoming[0].to, { kind: "node", id: gainNode.id, port: "in" });
    const normalized = value => parameter.minimum + (parameter.maximum - parameter.minimum) * value;
    const { startTick, durationTicks } = declaration.coverage;
    const [start] = project.inspectProductionAutomation(startTick);
    assert.equal(start.laneId, lane.id);
    const points = lane.points.filter(row => startTick < row.atTick && row.atTick < startTick + durationTicks);
    const positions = points.length ? sdk.readCoreSourceFramePositions(project.score.original.copyBytes(),
      points.map(row => row.atTick), 48000, limits.maxArchiveBytes, 4096) : [];
    const pointFrames = positions.map(position => {
      assert.equal(position.denominator, "1");
      const frame = position.sampleFrame - boundaries[0].sampleFrame;
      assert(frame > 0 && frame < frames);
      return frame;
    });
    if (lane.interpolation === "step") {
      const steps = pointFrames.map((frame, index) => ({ frame, linearGain: normalized(points[index].value) }));
      automation = { laneId: lane.id, initialGain: typeof start.value === "number" ? normalized(start.value) : 1, steps };
    } else {
      const clock = [...boundaries.map(row => [row.tick, row.sampleFrame - boundaries[0].sampleFrame]),
        ...pointFrames.map((frame, index) => [points[index].atTick, frame])];
      const boundariesByTick = [...new Map(clock)].sort(([first], [second]) => first - second);
      let prior = -1;
      const segments = boundariesByTick.slice(0, -1).map(([left, startFrame], index) => {
        const [right, endFrame] = boundariesByTick[index + 1];
        while (lane.points[prior + 1]?.atTick <= left) prior++;
        const first = lane.points[prior];
        const last = lane.points[prior + 1];
        const level = tick => {
          if (!first) return 1;
          if (!last) return normalized(first.value);
          return normalized(first.value + (last.value - first.value) *
            ((tick - first.atTick) / (last.atTick - first.atTick)));
        };
        return { startFrame, endFrame, startGain: level(left), endGain: level(right) };
      });
      automation = { laneId: lane.id, segments };
    }
    // The input already applies the validated parameter. Pass a static graph
    // to the serial renderer using a freshly checked in-memory package.
    graph.parameters = [];
    const encode = value => sdk.ByteSequence.capture(Buffer.from(JSON.stringify(value)), limits.maxExpandedBytes);
    const dspBytes = encode(dsp);
    const manifest = parseMember(project, "manifest.json");
    manifest.documents.find(row => row.path === "dsp.json").sha256 = (await dspBytes.identify()).sha256;
    const { writeStoredOstfp } = await import(new URL("./zip.js", sdkEntry));
    const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
    const members = project.memberPaths.filter(name => !reserved.has(name))
      .map(name => [name, name === "dsp.json" ? dspBytes : project.readMember(name)]);
    const prepared = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), encode(manifest),
      project.score.original, members, limits);
    project = await sdk.inspectEditionOstfp(prepared.copyBytes(), limits, externalAssets);
  }
  const options = {
    sampleRateHz: 48000, channels: 1, includeTail: true,
    maxFrames: rawFrames, maxNodeSamples: rawFrames * 8, maxDelaySamples: 4096,
  };
  let preflight;
  if (typeof sdk.preflightPortableDspSerial === "function") {
    const { archiveIdentity, dspSha256, ...invocation } = await sdk.preflightPortableDspSerial(
      project, declaration.graphId, { ...options, inputFrames: frames },
    );
    assert.deepEqual(archiveIdentity, await project.original.identify());
    assert.equal(dspSha256, (await project.readMember(invocation.dspPath).identify()).sha256);
    assert.deepEqual([invocation.requestedFrames, invocation.compensationFrames, invocation.tailFrames],
      [rawFrames, offset, graph.tailFrames]);
    const source = production.audioRegions.find(row => row.id === "source-region");
    const verifiedExternalAssets = Object.fromEntries(Array.from(externalAssets ?? [], ([id, bytes]) => [id, {
      sha256: createHash("sha256").update(bytes).digest("hex"), byteLength: bytes.byteLength,
    }]));
    preflight = {
      archiveIdentity: await original.original.identify(),
      productionIdentity: await original.readMember("production.json").identify(),
      dspIdentity: await original.readMember("dsp.json").identify(),
      inputIdentity: await original.resolveResource("production.json", "productionAsset", source.sourceAssetId).identify(),
      preparedStaticGraph: Boolean(automation), verifiedExternalAssets, invocation,
    };
  }
  const input = Buffer.alloc(frames * 8);
  const steps = automation?.steps ?? [];
  const segments = automation?.segments;
  let gain = automation?.initialGain ?? 1;
  let nextStep = 0;
  let segmentIndex = 0;
  for (let frame = 0; frame < frames; frame++) {
    if (segments) {
      if (frame === segments[segmentIndex].endFrame) segmentIndex++;
      const { startFrame, endFrame, startGain, endGain } = segments[segmentIndex];
      const slope = (endGain - startGain) / (endFrame - startFrame);
      gain = startGain + (frame - startFrame) * slope;
    } else if (steps[nextStep]?.frame === frame) {
      gain = steps[nextStep++].linearGain;
    }
    input.writeDoubleLE(dry.readInt16LE(frame * 2) / 32768 * gain, frame * 8);
  }
  const render = await sdk.renderPortableDspSerial(project, declaration.graphId, input, options);
  assert.equal(render.status, "complete");
  assert.equal(render.completedFrames, rawFrames);
  assert.equal(render.compensationFrames, offset);
  const raw = Buffer.from(render.output.copyBytes());
  const pcm = Buffer.alloc(frames * 2);
  for (let frame = 0; frame < frames; frame++) {
    const scaled = raw.readDoubleLE((frame + offset) * 8) * 32768;
    const lower = Math.floor(scaled);
    const fraction = scaled - lower;
    const rounded = lower + Number(fraction > 0.5 || (fraction === 0.5 && lower % 2 !== 0));
    pcm.writeInt16LE(rounded, frame * 2);
  }
  return { pcm, identity: await render.output.identify(), automation, preflight };
}

async function readBounded(path, limit) {
  const handle = await open(path);
  try {
    const buffer = Buffer.alloc(limit + 1);
    let offset = 0;
    while (offset < buffer.length) {
      const { bytesRead } = await handle.read(buffer, offset, buffer.length - offset, offset);
      if (bytesRead === 0) return buffer.subarray(0, offset);
      offset += bytesRead;
    }
    throw new Error("An acceptance input exceeds its byte limit.");
  } finally {
    await handle.close();
  }
}

async function inspectPreviewSubjects(project, retained) {
  const [slot] = project.inspectProductionDeviceChain("source");
  const [alternative] = project.storedRenderers.alternatives;
  const [declaration] = parseMember(project, "dsp.json").renderAlternatives;
  const production = parseMember(project, "production.json");
  const dryRegion = production.audioRegions.find(region => region.id === "source-region");
  const inventory = await sdk.inspectOstfpHostInventory(project);
  const presets = inventory.externalAssets.filter(asset => asset.purpose === "pluginPreset");
  assert.equal(presets.length, 1, "The reference preview needs one preset declaration");
  assert.equal(slot.deviceId, alternative.deviceId);
  assert.equal(slot.state.status, "bound");
  assert.equal(alternative.assetStatus, "bound");
  assert.deepEqual(alternative.issues, []);
  return {
    score: await project.score.original.identify(),
    production: await project.readMember("production.json").identify(),
    dsp: await project.readMember("dsp.json").identify(),
    input: await project.resolveResource("production.json", "productionAsset", dryRegion.sourceAssetId).identify(),
    settings: await slot.stateBytes.identify(),
    retainedWav: await retained.identify(),
    externalPreset: presets[0],
    coverage: declaration.coverage,
  };
}

async function writeNewPreview(destination, bytes) {
  const stage = await mkdtemp(join(dirname(resolve(destination)), ".ostf-preview-"));
  const staged = join(stage, "preview.wav");
  try {
    await writeFile(staged, bytes, { flag: "wx" });
    const pythonReader = options["python-reader"];
    if (process.platform === "win32" && pythonReader) {
      // The explicitly selected Python reader can publish without hard links on Windows.
      const rename = [
        "import os, sys",
        "try:",
        "    os.rename(sys.argv[1], sys.argv[2])",
        "except FileExistsError:",
        "    sys.exit(3)",
      ].join("\n");
      const written = spawnSync(pythonReader, ["-I", "-B", "-c", rename, staged, resolve(destination)],
        { encoding: "utf8", timeout: 30_000, windowsHide: true });
      if (written.error) throw written.error;
      if (written.status === 3) {
        throw Object.assign(new Error("The preview destination already exists."), { code: "EEXIST" });
      }
      if (written.status !== 0) throw new Error(written.stderr.trim() || "Could not publish the WAV preview.");
    } else {
      await link(staged, destination);
    }
  } finally {
    try {
      await unlink(staged);
    } catch (error) {
      if (error.code !== "ENOENT") throw error;
    } finally {
      await rmdir(stage);
    }
  }
}

async function reviewCompanionPreview() {
  const archivePin = options["expected-archive-sha256"];
  const receiptPin = options["receipt-sha256"];
  const refused = (code, fields = {}) => ({ status: "refused", code, ...fields });
  if (![archivePin, receiptPin].every(pin => typeof pin === "string" && pin.length === 64 && /^[a-f0-9]{64}$/u.test(pin))) {
    return refused("HANDOFF_PREVIEW_BLOCKED", { cause: "Both the archive and receipt SHA-256 pins are required." });
  }
  const receiptIdentity = await sdk.identifyBytes(reportBytes, 65536);
  if (receiptIdentity.sha256 !== receiptPin) return refused("HANDOFF_RECEIPT_MISMATCH");

  const source = await readBounded(options["reviewed-companion-archive"], limits.maxArchiveBytes);
  const opening = await sdk.preflightEditionOstfp(source, limits, undefined, { expectedArchiveSha256: archivePin });
  const { operations, originalIdentity: archiveIdentity, findings } = opening;
  if (operations.preview.reason === "archive-review-required") {
    return refused("SDK.STALE_ARTIFACT", { archiveIdentity, findings });
  }
  if (operations.preview.reason !== "required-companion-semantics-required") {
    return refused("HANDOFF_PREVIEW_BLOCKED", { archiveIdentity, findings });
  }
  const project = await sdk.inspectEditionOstfp(source, limits);
  assert.deepEqual(await project.original.identify(), archiveIdentity);
  const required = new Set(project.requiredOpaqueDocumentPaths);
  const inventory = await sdk.inspectOstfpHostInventory(project);
  const reviewedRequiredCompanions = [];
  for (const document of inventory.documents) {
    if (!required.has(document.path)) continue;
    if (document.role !== "supplement" || document.family !== "org.example.ostf.handoff-receipt" ||
        document.version !== "1.0.0" ||
        !isDeepStrictEqual(await project.readMember(document.path).identify(), receiptIdentity)) {
      return refused("HANDOFF_PREVIEW_BLOCKED", { archiveIdentity, findings });
    }
    reviewedRequiredCompanions.push({ id: document.id, memberPath: document.path, identity: receiptIdentity });
  }
  assert.equal(reviewedRequiredCompanions.length, required.size);
  assert.ok(reviewedRequiredCompanions.length);
  const [alternative] = project.storedRenderers.alternatives;
  const retained = project.resolveResource("production.json", "productionAsset", alternative.assetId);
  if (!isDeepStrictEqual(await inspectPreviewSubjects(project, retained), report.subjects)) {
    return refused("HANDOFF_SUBJECT_MISMATCH", { archiveIdentity });
  }
  const { inspectPcmWave } = await import(new URL("./generation_exchange.js", sdkEntry));
  const wave = inspectPcmWave(retained);
  const clock = sourceClock(project, report.subjects.coverage);
  assert.ok(wave);
  assert.deepEqual([wave.sampleRate, wave.channels, wave.bits, wave.frameCount], [48000, 1, 16, clock.frames]);
  const output = Buffer.from(retained.copyBytes());
  const pcm = output.subarray(wave.dataOffset, wave.dataOffset + wave.frameCount * wave.alignment);
  const pcmIdentity = await sdk.identifyBytes(pcm, limits.maxExpandedBytes);
  const destination = options["export-reviewed-companion-preview"];
  if (destination !== undefined) {
    try {
      await writeNewPreview(destination, output);
    } catch (error) {
      if (error.code === "EEXIST") return refused("HANDOFF_OUTPUT_EXISTS", { archiveIdentity });
      throw error;
    }
  }
  return { status: "retained-audio", archiveIdentity, receiptSha256: receiptPin, reviewedRequiredCompanions,
    coverage: report.subjects.coverage, sourceClockBoundaries: clock.boundaries, frames: wave.frameCount,
    wavSha256: report.subjects.retainedWav.sha256, pcmSha256: pcmIdentity.sha256 };
}

async function checkPreviewReport(project, alternative, retained, observed, receiptBytes, checkPreset) {
  const { subjects } = JSON.parse(receiptBytes);
  assert.deepEqual(await inspectPreviewSubjects(project, retained), subjects,
    "Reviewed Score, input, settings, retained audio, preset or coverage differs");
  const { inspectPcmWave } = await import(new URL("./generation_exchange.js", sdkEntry));
  const wave = inspectPcmWave(retained);
  assert.ok(wave, "Expected a readable retained PCM WAV");
  assert.deepEqual([wave.sampleRate, wave.channels, wave.bits], [48000, 1, 16]);
  const sampleEnd = wave.dataOffset + wave.frameCount * wave.alignment;
  assert.equal(observed.status, "retained-audio");
  assert.deepEqual(observed.archiveIdentity, await project.original.identify(), "Preview archive identity differs");
  assert.equal(observed.receiptSha256, (await sdk.identifyBytes(receiptBytes, 65536)).sha256, "Handoff report digest differs");
  assert.equal(observed.wavSha256, (await retained.identify()).sha256, "Preview WAV digest differs");
  assert.equal(observed.pcmSha256, (await sdk.identifyBytes(
    retained.copyBytes().subarray(wave.dataOffset, sampleEnd), limits.maxExpandedBytes,
  )).sha256, "Preview PCM digest differs");
  assert.equal(observed.frames, wave.frameCount, "Preview frame count differs");
  assert.equal(observed.targetId, alternative.id, "Preview alternative differs");
  assert.deepEqual(observed.coverage, subjects.coverage, "Preview coverage differs");
  const { frames, boundaries } = sourceClock(project, subjects.coverage);
  assert.equal(frames, wave.frameCount, "The Score interval and retained WAV frame counts differ");
  if (observed.sourceClockBoundaries !== undefined) {
    assert.deepEqual(observed.sourceClockBoundaries, boundaries, "Preview Source Tick positions differ");
  }
  assert.equal(observed.suppliedPreset !== undefined, checkPreset !== undefined,
    "Pass the supplied preset file when the preview report claims verification");
  if (checkPreset) {
    const declared = subjects.externalPreset;
    assert.ok(declared.sha256, "Preset verification requires a declared SHA-256");
    const actual = await sdk.inspectSuppliedOstfpExternalAsset(project, declared.id, await readBounded(checkPreset, 4096), 4096);
    assert.deepEqual(observed.suppliedPreset, { id: actual.assetId, status: "verified-host-bytes", identity: actual.identity },
      "Verified preset identity differs");
  }
  console.log("Verified archive, handoff report, retained WAV and PCM identities against the preview report.");
}

async function checkArchive(filename) {
  const source = await readBounded(join(directory, filename), limits.maxArchiveBytes);
  const project = await sdk.inspectEditionOstfp(source, limits);
  assert.deepEqual(Buffer.from(project.original.copyBytes()), source);
  const [slot] = project.inspectProductionDeviceChain("source");
  const [alternative] = project.storedRenderers.alternatives;
  const [declaration] = parseMember(project, "dsp.json").renderAlternatives;
  const inventory = await sdk.inspectOstfpHostInventory(project);
  assert.equal(slot.plugin.pluginId, report.preview.nativePlugin.pluginId);
  assert.equal(slot.state.status, "bound");
  assert.equal(alternative.assetStatus, "bound");
  assert.equal(alternative.relationship, report.preview.relationship);
  assert.deepEqual(alternative.savedRegionIds, ["retained-region"]);
  assert.deepEqual(alternative.issues, []);
  assert.deepEqual(inventory.unresolvedExternalAssetIds, ["optional-preset"]);
  const playback = project.inspectPlaybackAt(declaration.coverage.startTick);
  assert.deepEqual(playback.regions.map(row => [row.id, row.channelMuted, row.status]), [
    ["source-region", true, "bound"], ["retained-region", false, "bound"],
  ]);
  const retained = project.resolveResource("production.json", "productionAsset", alternative.assetId);
  const actual = await inspectPreviewSubjects(project, retained);
  const changed = Object.entries(actual).flatMap(([name, identity]) =>
    isDeepStrictEqual(identity, report.subjects[name]) ? [] : [name]);
  return { project, changed };
}

function compareOpening(actual, expected) {
  if (Object.hasOwn(expected, "declaredVersions") || !Object.hasOwn(actual, "declaredVersions")) {
    assert.deepEqual(actual, expected);
    return;
  }
  // Version 1 receipts written before declaredVersions still bind the exact archive and decisions.
  const { declaredVersions, ...originalFields } = actual;
  assert.deepEqual(declaredVersions, { package: "2.0.0", score: "6.0.0" });
  assert.deepEqual(originalFields, expected);
}

const { project, changed } = await checkArchive("handoff.ostfp");
assert.deepEqual(changed, []);
const authorizedPath = join(directory, "external-preset.bin");
const authorized = report.requiredPresetPreflight || report.requiredPresetReader
  ? await readBounded(authorizedPath, 4096)
  : Buffer.from("OSTF synthetic preset transfer example\n");
const preset = await sdk.inspectSuppliedOstfpExternalAsset(
  project, "optional-preset", authorized, 4096);
assert.deepEqual(preset.identity, report.suppliedPreset);
if (options["opening-report"]) {
  const evidence = JSON.parse(await readBounded(options["opening-report"], 65536));
  const compared = evidence.cases.retainedPreview;
  const handoff = await readBounded(join(directory, "handoff.ostfp"), limits.maxArchiveBytes);
  const cases = { missing: undefined, mismatched: Buffer.from("wrong preset"), verified: authorized };
  assert.equal(compared.handoffReportSha256, (await sdk.identifyBytes(reportBytes, 65536)).sha256);
  for (const [label, bytes] of Object.entries(cases)) {
    const supplied = bytes === undefined ? undefined : new Map([["optional-preset", bytes]]);
    const opening = await sdk.preflightEditionOstfp(handoff, limits, supplied);
    const native = compared.optionalPresetOpening[label];
    assert.deepEqual(opening.originalIdentity, native.originalIdentity);
    assert.deepEqual(opening.findings, native.findings);
    assert.equal(opening.operations.read.status === "blocked", native.operations.read.status === "blocked");
  }
  console.log("Matched the C and Python optional preset diagnostics with JavaScript.");
}
await assert.rejects(
  sdk.inspectSuppliedOstfpExternalAsset(project, "optional-preset", Buffer.from("different"), 4096),
  error => error.diagnostic?.code === report.wrongPreset,
);
if (report.requiredPresetReader) {
  assert.equal(report.requiredPresetPreflight, undefined);
  const required = await readBounded(join(directory, "required-preset.ostfp"), limits.maxArchiveBytes);
  await assert.rejects(sdk.inspectEditionOstfp(required, limits),
    error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
  assert.deepEqual(report.requiredPresetReader, {
    missingCode: "SDK.UNRESOLVED_RESOURCE",
    archiveIdentity: await sdk.identifyBytes(required, limits.maxArchiveBytes),
  });
}
if (report.requiredPresetPreflight) {
  const requiredPath = join(directory, "required-preset.ostfp");
  const required = await readBounded(requiredPath, limits.maxArchiveBytes);
  for (const [label, supplied] of [
    ["missing", undefined], ["wrong", new Map([["required-preset", Buffer.from("different")]])],
    ["authorized", new Map([["required-preset", authorized]])],
  ]) {
    compareOpening(await sdk.preflightEditionOstfp(required, limits, supplied), report.requiredPresetPreflight[label]);
  }
  const assetExample = fileURLToPath(new URL("./check_host_external_asset.mjs", import.meta.url));
  const selectedSha256 = report.requiredPresetPreflight.authorized.originalIdentity.sha256;
  const run = (archivePath, file) => spawnSync(process.execPath,
    [assetExample, "edition", archivePath, selectedSha256, "required-preset", file, fileURLToPath(sdkEntry)],
    { encoding: "utf8", timeout: 30_000 });
  const opened = run(requiredPath, authorizedPath);
  assert.equal(opened.status, 0, opened.stderr || String(opened.error));
  compareOpening(JSON.parse(opened.stdout), report.requiredPresetPreflight.authorized);
  const wrongFile = run(requiredPath, join(directory, "handoff.ostfp"));
  assert.equal(wrongFile.status, 1, wrongFile.stderr || String(wrongFile.error));
  compareOpening(JSON.parse(wrongFile.stdout), report.requiredPresetPreflight.wrong);
  const stale = run(join(directory, "handoff.ostfp"), join(directory, "never-read.bin"));
  assert.equal(stale.status, 1, String(stale.error));
  assert.equal(JSON.parse(stale.stderr).code, "SDK.STALE_ARTIFACT");
  if (report.requiredPresetPreview) {
    const supplied = new Map([["required-preset", authorized]]);
    const reopened = await sdk.inspectEditionOstfp(required, limits, supplied);
    const [alternative] = reopened.storedRenderers.alternatives;
    const retained = reopened.resolveResource("production.json", "productionAsset", alternative.assetId);
    assert.deepEqual(Buffer.from(reopened.original.copyBytes()), required);
    assert.deepEqual(reopened.unresolvedExternalAssetIds, []);
    assert.deepEqual(report.requiredPresetPreview.unresolvedExternalAssetIds, []);
    assert.deepEqual(await readBounded(join(directory, "required-preset.wav"), limits.maxExpandedBytes),
      Buffer.from(retained.copyBytes()));
    await checkPreviewReport(reopened, alternative, retained, report.requiredPresetPreview,
      await readBounded(join(directory, "required-preset-report.json"), 65536), authorizedPath);
    if (requiredPreviewOutput !== undefined) verifiedRequiredPreview = retained.copyBytes();
  }
}
if (report.requiredAssetsPreflight) {
  const archivePath = join(directory, "required-assets.ostfp");
  const input = await readBounded(archivePath, limits.maxArchiveBytes);
  const sha256 = (await sdk.ByteSequence.capture(input, limits.maxArchiveBytes).identify()).sha256;
  const audioPath = join(directory, "external-audio.wav");
  const audio = await readBounded(audioPath, limits.maxExpandedBytes);
  const run = (extras, selected = sha256) => spawnSync(process.execPath, [
    fileURLToPath(new URL("./check_host_external_asset.mjs", import.meta.url)), "edition", archivePath, selected,
    "required-preset", authorizedPath, fileURLToPath(sdkEntry), ...extras,
  ], { encoding: "utf8", timeout: 30_000 });
  for (const [name, status, extras] of [
    ["authorized", 0, ["--asset", "required-audio", audioPath]],
    ["missingAudio", 1, []],
    ["wrongAudio", 1, ["--asset", "required-audio", authorizedPath]],
  ]) {
    const result = run(extras);
    assert.equal(result.status, status, result.stderr || String(result.error));
    compareOpening(JSON.parse(result.stdout), report.requiredAssetsPreflight[name]);
  }
  for (const [name, supplied] of [
    ["missingBoth", new Map()],
    ["wrongBatch", new Map([["required-audio", authorized], ["undeclared", audio], ["required-preset", audio]])],
  ]) {
    const expected = report.requiredAssetsPreflight[name];
    if (!expected) continue;
    compareOpening(await sdk.preflightEditionOstfp(input, limits, supplied), expected);
    const [{ code, pointer }] = expected.findings;
    const validation = await sdk.validateEditionOstfp(input, limits, supplied);
    assert.equal(validation.project, null);
    assert.equal(validation.error.code, code);
    assert.equal(validation.errorPointer, pointer);
    await assert.rejects(sdk.inspectEditionOstfp(input, limits, supplied),
      error => error.diagnostic?.code === code && error.pointer === pointer);
  }
  if (options["python-reader"]) {
    const hostCommands = [
      [process.execPath, [fileURLToPath(new URL("./read-ostfp-preflight.mjs", import.meta.url))]],
      [options["python-reader"], ["-B", fileURLToPath(new URL("./read-ostfp-preflight.py", import.meta.url))]],
    ];
    const preset = ["--asset", `required-preset=${authorizedPath}`];
    const audioInput = ["--asset", `required-audio=${audioPath}`];
    const wrong = ["--asset", `required-audio=${authorizedPath}`];
    const absent = ["--asset", `required-audio=${join(directory, "never-read.bin")}`];
    for (const [executable, script] of hostCommands) {
      const check = (args, status) => {
        const result = spawnSync(executable, [...script, archivePath, ...args], { encoding: "utf8", timeout: 30_000 });
        assert.equal(result.status, status, result.stderr || String(result.error));
        return JSON.parse(result.stdout);
      };
      const initial = check([], 0);
      compareOpening(initial, report.requiredAssetsPreflight.missingBoth);
      const selection = ["--expected-archive-sha256", initial.originalIdentity.sha256];
      for (const [name, files] of [["missingAudio", preset], ["wrongAudio", [...preset, ...wrong]],
        ["authorized", [...preset, ...audioInput]], ["missingBoth", []]]) {
        compareOpening(check([...selection, ...files], 0), report.requiredAssetsPreflight[name]);
      }
      assert.deepEqual(check([...selection, ...absent], 1), {
        status: "host-input-refused", findings: [{
          code: "SDK.UNRESOLVED_RESOURCE", targetId: "required-audio", pointer: "/suppliedAssets/0",
          cause: "The host-supplied file could not be read.",
        }],
      });
      assert.deepEqual(check(["--expected-archive-sha256", "0".repeat(64), ...absent], 1), {
        status: "host-input-refused", findings: [{
          code: "SDK.STALE_ARTIFACT", targetId: "archive", pointer: "/originalIdentity/sha256",
          cause: "The archive changed since the previous assessment.",
        }],
      });
    }
    console.log("Both reference hosts reassessed the same archive after recovery, replacement and removal.");
  }
  for (const [language, program] of [
    ["C++", options["cpp-reader"]], ["Rust", options["rust-reader"]], ["C ABI", options["c-reader"]],
  ]) {
    if (!program) continue;
    const runNative = (project, pairs) => spawnSync(resolve(program), [
      project, "--external-assets", ...pairs,
    ], { encoding: "utf8", timeout: 30_000 });
    for (const [name, pairs] of [
      ["authorized", ["required-preset", authorizedPath, "required-audio", audioPath]],
      ["missingAudio", ["required-preset", authorizedPath]],
      ["wrongAudio", ["required-preset", authorizedPath, "required-audio", authorizedPath]],
      ["missingBoth", []],
      ["wrongBatch", ["required-audio", authorizedPath, "undeclared", audioPath, "required-preset", audioPath]],
    ]) {
      const expected = report.requiredAssetsPreflight[name];
      const findings = expected.findings.filter(item => item.code.startsWith("SDK."))
        .map(({ code, targetId, pointer, cause }) => ({ code, targetId, pointer, cause }));
      const result = runNative(archivePath, pairs);
      assert.equal(result.status, findings.length && language !== "C ABI" ? 1 : 0,
        result.stderr || String(result.error));
      assert.deepEqual(JSON.parse(result.stdout), {
        originalIdentity: expected.originalIdentity, findings, unresolvedOptionalAssetIds: [],
      });
    }
    const optional = runNative(join(directory, "handoff.ostfp"), []);
    assert.equal(optional.status, 0, optional.stderr || String(optional.error));
    assert.deepEqual(JSON.parse(optional.stdout).unresolvedOptionalAssetIds, ["optional-preset"]);
    const duplicateNative = runNative(archivePath, ["required-preset", authorizedPath, "required-preset", authorizedPath]);
    assert.equal(duplicateNative.status, 1);
    assert.equal(duplicateNative.stderr.trim(), "SDK.INVALID_ARGUMENT");
    console.log(`Verified the external asset findings and source identity in the ${language} reader.`);
  }
  const unopened = join(directory, "never-read.bin");
  const unavailable = run(["--asset", "required-audio", unopened]);
  assert.equal(unavailable.status, 1, unavailable.stderr || String(unavailable.error));
  assert.equal(JSON.parse(unavailable.stderr).code, "host-asset-read-failed");
  assert.equal(JSON.parse(unavailable.stderr).targetId, "required-audio");
  const duplicate = run(["--asset", "required-preset", unopened]);
  assert.equal(duplicate.status, 2, duplicate.stderr || String(duplicate.error));
  const stale = run(["--asset", "required-audio", unopened], "0".repeat(64));
  assert.equal(stale.status, 1, stale.stderr || String(stale.error));
  assert.equal(JSON.parse(stale.stderr).code, "SDK.STALE_ARTIFACT");
  assert.deepEqual(await readBounded(archivePath, limits.maxArchiveBytes), input);
  assert.deepEqual(await readBounded(authorizedPath, 4096), authorized);
  assert.deepEqual(await readBounded(audioPath, limits.maxExpandedBytes), audio);
  if (report.requiredAssetsEditScope) {
    const externalAssets = new Map([["required-preset", authorized], ["required-audio", audio]]);
    const options = { candidate: true, externalAssets };
    const scope = await sdk.inspectOstfpToolsEditScope(input, limits, options);
    assert.deepEqual(scope, report.requiredAssetsEditScope);
    assert.equal(scope.packageReviewRequired, true);
    assert.deepEqual(await sdk.inspectOstfpVelocityEditScope(input, limits, options), scope);
    await assert.rejects(sdk.inspectOstfpToolsEditScope(input, limits, { externalAssets }),
      error => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
    for (const [assets, code, pointer] of [
      [new Map(), "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"],
      [new Map([["required-preset", audio], ["required-audio", audio]]), "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"],
    ]) {
      await assert.rejects(sdk.inspectOstfpToolsEditScope(input, limits, { candidate: true, externalAssets: assets }),
        error => error.diagnostic?.code === code && error.pointer === pointer);
    }
  }
  if (report.requiredAssetsRecovery) {
    const supplied = new Map([["required-audio", audio], ["required-preset", authorized]]);
    const reopened = await sdk.inspectEditionOstfp(input, limits, supplied);
    const [alternative] = reopened.storedRenderers.alternatives;
    const retained = reopened.resolveResource("production.json", "productionAsset", alternative.assetId);
    const [{ coverage }] = parseMember(reopened, "dsp.json").renderAlternatives;
    const verifiedExternalAssets = [];
    for (const [id, bytes] of supplied) {
      const checked = await sdk.inspectSuppliedOstfpExternalAsset(reopened, id, bytes, limits.maxExpandedBytes);
      verifiedExternalAssets.push({ id, identity: checked.identity });
    }
    const { audioRegions } = parseMember(reopened, "production.json");
    const overlap = audioRegions.findIndex(region => region.id === "external-region"
      && region.startTick < coverage.startTick + coverage.durationTicks
      && coverage.startTick < region.startTick + region.durationTicks);
    assert.ok(overlap >= 0, "Expected the verified external region to overlap the retained interval.");
    assert.equal(alternative.assetStatus, "bound");
    assert.deepEqual(reopened.unresolvedExternalAssetIds, []);
    assert.deepEqual(Buffer.from(reopened.original.copyBytes()), input);
    assert.deepEqual({
      archiveIdentity: await reopened.original.identify(),
      retainedWaveIdentity: await retained.identify(),
      coverage,
      verifiedExternalAssets,
      previewRefusal: { code: "HANDOFF_OVERLAPPING_REGION", targetId: audioRegions[overlap].id,
        memberPath: "production.json", pointer: `/audioRegions/${overlap}` },
    }, report.requiredAssetsRecovery);
  }
  if (report.externalAudioPlacement) {
    const plan = report.externalAudioPlacement;
    const supplied = new Map([["required-preset", authorized], ["required-audio", audio]]);
    const inspected = await sdk.inspectEditionOstfp(input, limits, supplied);
    const inventory = await sdk.inspectOstfpHostInventory(inspected);
    const { audioRegions, assets } = parseMember(inspected, plan.documentPath);
    const region = audioRegions.find(row => row.id === plan.regionId);
    const asset = assets.find(row => row.id === region.sourceAssetId);
    const declared = inventory.externalAssets.find(row => row.id === "required-audio");
    assert.equal(declared.uri, asset.uri);
    assert.equal(declared.purpose, "audioSource");
    assert.equal(asset.byteLength, audio.length);
    const hash = (await sdk.ByteSequence.capture(audio, limits.maxExpandedBytes).identify()).sha256;
    assert.equal(hash, declared.sha256);
    assert.equal(hash, asset.sha256);
    assert.equal(hash, plan.waveSha256);
    assert.deepEqual(plan.archiveIdentity, inventory.identity);
    assert.equal(asset.id, plan.resourceId);
    assert.equal(asset.sampleRateHz, plan.sampleRateHz);
    const { boundaries, frames } = sourceClock(inspected, region);
    assert.deepEqual(plan.targetFrameRange, [boundaries[0].sampleFrame, boundaries.at(-1).sampleFrame]);
    assert.equal(frames, region.sourceFrameCount);
    assert.deepEqual(plan.sourceFrameRange, [region.sourceStartFrame, region.sourceStartFrame + region.sourceFrameCount]);
    assert.equal(plan.presetSha256, preset.identity.sha256);
  }
  console.log("Verified the matching, missing, replaced and duplicate asset selections.");
}
if (report.externalEffectPlayback) {
  const audio = await readBounded(join(directory, "effect-audio.wav"), limits.maxExpandedBytes);
  const wave = await sdk.identifyBytes(audio, limits.maxExpandedBytes);
  for (const [name, expected] of Object.entries(report.externalEffectPlayback)) {
    const vst3 = name.startsWith("vst3-");
    const extension = vst3 ? "vstpreset" : "bin";
    const input = await readBounded(join(directory, `effect-${name}.ostfp`), limits.maxArchiveBytes);
    const suppliedPreset = await readBounded(join(directory, `effect-${name}.${extension}`), 4096);
    const opened = await sdk.inspectEditionOstfp(input, limits, new Map([
      ["required-audio", audio], ["required-preset", suppliedPreset],
    ]));
    const [slot] = opened.inspectProductionDeviceChain("external-track");
    const external = await sdk.inspectSuppliedOstfpExternalAsset(opened, "required-preset", suppliedPreset, 4096);
    const saved = Buffer.from(slot.stateBytes.copyBytes());
    const component = vst3 ? suppliedPreset.subarray(48, 64) : suppliedPreset;
    assert.equal(slot.role, "effect");
    assert.equal(slot.enabled && !slot.bypass, true);
    assert.equal(slot.state.status, "bound");
    if (vst3) {
      assert.equal(suppliedPreset.length, 128);
      assert.equal(suppliedPreset.toString("ascii", 0, 4), "VST3");
      assert.equal(suppliedPreset.readUInt32LE(4), 1);
      assert.equal(suppliedPreset.readBigUInt64LE(40), 80n);
      assert.deepEqual(component, suppliedPreset.subarray(64, 80));
      assert.equal(suppliedPreset.toString("ascii", 80, 84), "List");
      assert.equal(suppliedPreset.readUInt32LE(84), 2);
      for (const [label, row, offset] of [["Comp", 88, 48n], ["Cont", 108, 64n]]) {
        assert.equal(suppliedPreset.toString("ascii", row, row + 4), label);
        assert.equal(suppliedPreset.readBigUInt64LE(row + 4), offset);
        assert.equal(suppliedPreset.readBigUInt64LE(row + 12), 16n);
      }
      const classId = suppliedPreset.toString("ascii", 8, 40);
      if (name === "vst3-wrong-class") {
        assert.equal(expected.code, "SDK.UNSUPPORTED_FORMAT");
        assert.notEqual(classId, slot.plugin.pluginId);
        assert.deepEqual(component, saved);
        assert.deepEqual(Buffer.from(opened.original.copyBytes()), input);
        continue;
      }
      assert.equal(classId, slot.plugin.pluginId);
    }
    if (name.endsWith("conflict")) {
      assert.equal(expected.code, "SDK.STALE_ARTIFACT");
      assert.notDeepEqual(saved, component);
    } else {
      const region = parseMember(opened, expected.documentPath).audioRegions.find(row => row.id === expected.regionId);
      const { boundaries } = sourceClock(opened, region);
      assert.deepEqual(expected.targetFrameRange, [boundaries[0].sampleFrame, boundaries.at(-1).sampleFrame]);
      assert.deepEqual(expected.sourceFrameRange, [region.sourceStartFrame, region.sourceStartFrame + region.sourceFrameCount]);
      assert.deepEqual(expected.archiveIdentity, await opened.original.identify());
      assert.equal(expected.waveSha256, wave.sha256);
      assert.equal(expected.presetSha256, external.identity.sha256);
      assert.deepEqual(expected.effect.savedState, await slot.stateBytes.identify());
      assert.deepEqual(saved, component);
      assert.equal(slot.deviceId, expected.effect.deviceId);
      assert.equal(slot.plugin.pluginId, expected.effect.pluginId);
      assert.equal(slot.plugin.format, expected.effect.format);
      assert.equal(vst3 ? saved.readDoubleLE(8) : saved.readFloatLE(8), expected.effect.expectedLinearGain);
    }
    assert.deepEqual(Buffer.from(opened.original.copyBytes()), input);
  }
  console.log("Verified effect preset identities, native state conflict and external audio coordinates.");
}
for (const subject of ["settings", "dsp", "input"]) {
  const other = await checkArchive(`changed-${subject}.ostfp`);
  assert.deepEqual(other.changed, report.refusals[subject].changedSubjects);
}
if (report.missingMemberPreflight !== undefined) {
  const cases = { input: "assets/source.wav", retained: "assets/retained.wav", state: "assets/example-native-state.bin" };
  assert.deepEqual(Object.keys(report.missingMemberPreflight).sort(), Object.keys(cases).sort());
  const { assets } = parseMember(project, "manifest.json");
  const supplied = new Map([["required-preset", authorized]]);
  for (const [name, path] of Object.entries(cases)) {
    const index = assets.findIndex(asset => asset.path === path);
    assert(index >= 0, path);
    const archive = await readBounded(join(directory, `missing-${name}.ostfp`), limits.maxArchiveBytes);
    const assessment = await sdk.preflightEditionOstfp(archive, limits, supplied);
    assert.deepEqual(assessment.originalIdentity, await sdk.ByteSequence.capture(archive, limits.maxArchiveBytes).identify());
    assert.equal(assessment.operations.preserve.status, "ready");
    assert.equal(assessment.operations.preview.status, "blocked");
    assert.deepEqual(assessment.findings, [{ code: "SDK.INVALID_MANIFEST",
      cause: `Declared member "${path}" is absent from the ZIP.`, memberPath: "manifest.json",
      pointer: `/assets/${index}/path`, targetId: assets[index].id }]);
    assert.deepEqual(assessment, report.missingMemberPreflight[name]);
  }
  console.log("Verified the same three missing-member reports and archive identities in both SDKs.");
}
if (exportedWave) {
  const replayPreset = portableMeasurement && options["supplied-preset"]
    ? await readBounded(options["supplied-preset"], 4096)
    : null;
  const replayBytes = portableMeasurement ? await readBounded(replayArchive, limits.maxArchiveBytes) : null;
  const replayAssets = new Map();
  const explicitAssets = new Map();
  if (replayPreset) {
    const receiptBytes = await readBounded(replayArchive.replace(/\.ostfp$/u, "-report.json"), 65536);
    const { subjects } = JSON.parse(receiptBytes);
    assert.equal(subjects.externalPreset.onMissing, "fail");
    const presetId = subjects.externalPreset.id;
    replayAssets.set(presetId, replayPreset);
    const missing = await sdk.preflightEditionOstfp(replayBytes, limits);
    const wrong = await sdk.preflightEditionOstfp(replayBytes, limits,
      new Map([[presetId, Buffer.concat([replayPreset, Buffer.from([0])])]]));
    const cases = [[missing, "SDK.UNRESOLVED_RESOURCE", "missing-preset"],
      [wrong, "SDK.STALE_ARTIFACT", "wrong-preset"]];
    for (const [index, [assessment, code, suffix]] of cases.entries()) {
      assert.equal(assessment.operations.preview.status, "blocked");
      assert(assessment.findings.some(row => row.code === code && row.targetId === presetId));
      if (presetReports[index]) {
        const saved = JSON.parse(await readBounded(presetReports[index], 65536));
        assert.deepEqual(saved, {
          status: "refused",
          code: "HANDOFF_PREVIEW_BLOCKED",
          archiveIdentity: assessment.originalIdentity,
          previewAssessment: assessment.operations.preview,
          findings: assessment.findings,
          receiptSha256: (await sdk.identifyBytes(receiptBytes, 65536)).sha256,
          requestedCoverage: subjects.coverage,
        });
        const refusedPath = exportedWave.replace(/\.wav$/u, `-${suffix}.wav`);
        assert.notEqual(refusedPath, exportedWave);
        await assert.rejects(lstat(refusedPath), { code: "ENOENT" });
      }
    }
  }
  let remaining = limits.maxExpandedBytes - (replayPreset?.length ?? 0);
  for (const selection of options["supplied-asset"] ?? []) {
    const separator = selection.indexOf("=");
    const id = selection.slice(0, separator);
    if (separator < 1 || separator === selection.length - 1 || replayAssets.has(id) ||
        replayAssets.size >= limits.maxMembers) {
      throw new Error("Pass one ID=FILE value per external asset within the caller limit.");
    }
    const bytes = await readBounded(selection.slice(separator + 1), remaining);
    replayAssets.set(id, bytes);
    explicitAssets.set(id, bytes);
    remaining -= bytes.length;
  }
  const outputProject = portableMeasurement
    ? await sdk.inspectEditionOstfp(replayBytes, limits, replayAssets.size ? replayAssets : undefined)
    : project;
  const [alternative] = outputProject.storedRenderers.alternatives;
  const retained = outputProject.resolveResource("production.json", "productionAsset", alternative.assetId);
  const waveExport = await readBounded(exportedWave, limits.maxExpandedBytes);
  if (!portableMeasurement) assert.deepEqual(waveExport, Buffer.from(retained.copyBytes()));
  if (options["preview-report"]) {
    await checkPreviewReport(outputProject, alternative, retained,
      JSON.parse(await readBounded(options["preview-report"], 65536)), reportBytes, options["supplied-preset"]);
  }
  if (portableMeasurement) {
    const observed = JSON.parse(await readBounded(portableMeasurement, 65536));
    assert.equal(observed.status, "retained-audio");
    assert.equal(observed.portableRender.matches, true);
    assert.deepEqual(await outputProject.original.identify(), observed.archiveIdentity);
    if (replayPreset) {
      const [[id]] = replayAssets;
      const supplied = await sdk.inspectSuppliedOstfpExternalAsset(outputProject, id, replayPreset, 4096);
      assert.deepEqual(observed.suppliedPreset, { id, status: "verified-host-bytes", identity: supplied.identity });
      console.log("Verified the required preset identity and both blocked preflight controls.");
    }
    const dsp = parseMember(outputProject, "dsp.json");
    const [declaration] = dsp.renderAlternatives;
    const { frames, boundaries } = sourceClock(outputProject, declaration.coverage);
    if (coverageRefusal || observed.portableRender.sourceClockBoundaries) {
      assert.deepEqual(observed.portableRender.sourceClockBoundaries, boundaries);
    }
    if (coverageRefusal || observed.sourceClockBoundaries !== undefined) {
      assert.deepEqual(observed.sourceClockBoundaries, boundaries);
    }
    const [dryPlacement, retainedPlacement] = outputProject.inspectNativeAudioRegionPlacements(
      ["source-region", "retained-region"], 4096);
    const dryAsset = outputProject.resolveResource("production.json", "productionAsset", dryPlacement.sourceAssetId);
    if (observed.retainedRenderSubjects !== undefined) {
      const receiptBytes = await readBounded(replayArchive.replace(/\.ostfp$/u, "-report.json"), 65536);
      const { subjects } = JSON.parse(receiptBytes);
      const [slot] = outputProject.inspectProductionDeviceChain(declaration.coverage.sourceChannelId);
      const actualSubjects = {
        score: await outputProject.score.original.identify(),
        production: await outputProject.readMember("production.json").identify(),
        dsp: await outputProject.readMember("dsp.json").identify(),
        input: await dryAsset.identify(),
        settings: await slot.stateBytes.identify(),
        retainedWav: await retained.identify(),
      };
      assert.equal(observed.receiptSha256, (await sdk.identifyBytes(receiptBytes, 65536)).sha256);
      assert.deepEqual(observed.retainedRenderSubjects, actualSubjects);
      for (const [name, identity] of Object.entries(actualSubjects)) assert.deepEqual(identity, subjects[name]);
      assert.deepEqual(observed.targetFrameRange, [boundaries[0].sampleFrame, boundaries.at(-1).sampleFrame]);
      const start = declaration.coverage.startTick;
      const end = start + declaration.coverage.durationTicks;
      const covered = parseMember(outputProject, "production.json").audioRegions.filter(
        region => region.startTick < end && start < region.startTick + region.durationTicks,
      );
      assert.deepEqual(covered.map(region => region.id).sort(), ["retained-region", "source-region"]);
    }
    if (observed.externalAssetFindings !== undefined || observed.verifiedExternalAssets || explicitAssets.size) {
      const assessment = await sdk.preflightEditionOstfp(replayBytes, limits, replayAssets.size ? replayAssets : undefined);
      assert.deepEqual(observed.externalAssetFindings, assessment.findings.filter(
        row => row.code === "unresolved-external-asset" && row.targetId !== observed.suppliedPreset?.id,
      ));
      if (observed.verifiedExternalAssets || explicitAssets.size) {
        const verified = [];
        for (const id of [...explicitAssets.keys()].sort((a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b)))) {
          const asset = await sdk.inspectSuppliedOstfpExternalAsset(outputProject, id, explicitAssets.get(id),
            limits.maxExpandedBytes);
          verified.push({ id, status: "verified-host-bytes", identity: asset.identity });
        }
        assert.deepEqual(observed.verifiedExternalAssets, verified);
        assert.deepEqual(observed.resourceBindingFindings, assessment.findings.filter(row => row.code === "unbound-resource"));
      }
    }
    if (options["asset-refusal"]) {
      const selection = options["wrong-asset"];
      const separator = selection.indexOf("=");
      const id = selection.slice(0, separator);
      assert(separator > 0 && explicitAssets.has(id) && separator < selection.length - 1);
      const wrong = new Map(replayAssets);
      wrong.set(id, await readBounded(selection.slice(separator + 1), remaining + explicitAssets.get(id).length));
      const rejected = await sdk.preflightEditionOstfp(replayBytes, limits, wrong);
      assert.equal(rejected.operations.preview.status, "blocked");
      assert(rejected.findings.some(finding => finding.targetId === id && finding.code === "SDK.STALE_ARTIFACT"));
      const receiptPath = replayArchive.replace(/\.ostfp$/u, "-report.json");
      assert.notEqual(receiptPath, replayArchive);
      const receiptBytes = await readBounded(receiptPath, 65536);
      const receiptIdentity = await sdk.identifyBytes(receiptBytes, 65536);
      assert.equal(observed.receiptSha256, receiptIdentity.sha256);
      assert.deepEqual(JSON.parse(await readBounded(options["asset-refusal"], 65536)), {
        status: "refused", code: "HANDOFF_PREVIEW_BLOCKED", archiveIdentity: rejected.originalIdentity,
        previewAssessment: rejected.operations.preview, findings: rejected.findings,
        receiptSha256: receiptIdentity.sha256, requestedCoverage: declaration.coverage,
      });
    }
    const { inspectPcmWave } = await import(new URL("./generation_exchange.js", sdkEntry));
    const pcm = (waveBytes, firstFrame, count) => {
      const shape = inspectPcmWave(waveBytes);
      assert.ok(shape);
      assert.deepEqual([shape.sampleRate, shape.channels, shape.bits], [48000, 1, 16]);
      assert.ok(firstFrame >= 0 && firstFrame + count <= shape.frameCount);
      const offset = shape.dataOffset + firstFrame * 2;
      return Buffer.from(waveBytes.copyBytes().subarray(offset, offset + count * 2));
    };
    assert.equal(dryPlacement.sourceFrameCount, frames);
    assert.equal(retainedPlacement.sourceFrameCount, frames);
    const dryStart = dryPlacement.sourceStartFrame;
    const retainedStart = retainedPlacement.sourceStartFrame;
    const retainedShape = inspectPcmWave(retained);
    const dry = pcm(dryAsset, dryStart, frames);
    const wav = pcm(retained, retainedStart, frames);
    if (retainedStart === 0 && retainedShape.frameCount === frames) {
      assert.deepEqual(waveExport, Buffer.from(retained.copyBytes()));
    } else {
      const received = sdk.ByteSequence.capture(waveExport, limits.maxExpandedBytes);
      assert.equal(inspectPcmWave(received)?.frameCount, frames);
      assert.deepEqual(pcm(received, 0, frames), wav);
    }
    if (coverageRefusal || observed.portableRender.inputAssetFrameRange !== undefined) {
      assert.deepEqual(observed.portableRender.inputAssetFrameRange, [dryStart, dryStart + frames]);
      assert.deepEqual(observed.retainedAssetFrameRange, [retainedStart, retainedStart + frames]);
      assert.equal(observed.frames, frames);
      assert.equal(observed.portableRender.frameCount, frames);
    }
    assert.equal((await sdk.identifyBytes(waveExport, limits.maxExpandedBytes)).sha256, observed.wavSha256);
    assert.equal((await sdk.identifyBytes(wav, limits.maxExpandedBytes)).sha256, observed.pcmSha256);
    if (coverageRefusal) {
      const refusal = JSON.parse(await readBounded(coverageRefusal, 65536));
      const receiptPath = replayArchive.replace(/\.ostfp$/u, "-report.json");
      assert.notEqual(receiptPath, replayArchive, "Expected the fixture OSTFP filename");
      const receiptBytes = await readBounded(receiptPath, 65536);
      const receipt = JSON.parse(receiptBytes);
      const receiptIdentity = await sdk.identifyBytes(receiptBytes, 65536);
      assert.equal(observed.receiptSha256, receiptIdentity.sha256);
      assert.deepEqual(receipt.subjects.coverage, declaration.coverage);
      assert.deepEqual(observed.requestedCoverage, declaration.coverage);
      assert.deepEqual(observed.coverage, declaration.coverage);
      assert.equal(observed.targetId, alternative.id);
      assert.equal(observed.portableRender.graphId, declaration.graphId);
      assert.equal(observed.portableRender.retainedPcmSha256, observed.pcmSha256);
      assert.equal(observed.portableRender.renderedPcmSha256, observed.pcmSha256);
      assert.equal(refusal.receiptSha256, receiptIdentity.sha256);
      assert.deepEqual(refusal.archiveIdentity, observed.archiveIdentity);
      assert.equal(refusal.targetId, alternative.id);
      assert.equal(refusal.status, "refused");
      assert.equal(refusal.code, "HANDOFF_SUBJECT_MISMATCH");
      assert.deepEqual(refusal.changedSubjects, ["requestedCoverage"]);
      assert.deepEqual(refusal.requestedCoverage, {
        ...declaration.coverage, durationTicks: declaration.coverage.durationTicks + 1,
      });
      assert.equal(Object.hasOwn(refusal, "portableRender"), false);
      assert.equal(Object.hasOwn(refusal, "wavSha256"), false);
      await assert.rejects(lstat(refusedWave), { code: "ENOENT" });
      console.log("Verified the one-tick coverage refusal and the absence of a WAV export.");
    }
    const graph = dsp.graphs.find(row => row.id === declaration.graphId);
    const rawFrames = frames + graph.tailFrames;
    const offset = graph.compensationFrames;
    assert(offset >= 0 && offset <= graph.tailFrames && graph.tailFrames <= 4096);
    if (coverageRefusal || observed.portableRender.rawFrames !== undefined) {
      assert.equal(observed.portableRender.rawFrames, rawFrames);
      assert.equal(observed.portableRender.compensationFrames, offset);
      assert.equal(observed.portableRender.tailFrames, graph.tailFrames);
      assert.deepEqual(observed.portableRender.comparedRawFrameRange, [offset, offset + frames]);
    }
    const render = await renderRetainedEffect(outputProject, declaration, dry, boundaries, replayAssets);
    assert.equal(render.identity.sha256, observed.portableRender.renderedFloat64Sha256);
    assert.deepEqual(render.automation, observed.portableRender.automation);
    if (Object.hasOwn(observed.portableRender, "preflight")) {
      assert.deepEqual(render.preflight, observed.portableRender.preflight);
    }
    assert.deepEqual(render.pcm, wav);
    if (withdrawnPresetReport) {
      assert.equal(observed.portableRender.preflight?.invocation.status, "ready");
      const reassessed = await sdk.preflightEditionOstfp(replayBytes, limits);
      const { operations } = reassessed;
      assert.deepEqual(reassessed.originalIdentity, observed.archiveIdentity);
      assert.equal(operations.preserve.status, "ready");
      for (const operation of ["read", "edit", "preview", "offlineRender", "realTime"]) {
        assert.equal(operations[operation].status, "blocked");
      }
      const [requiredAsset] = replayAssets.keys();
      assert(reassessed.findings.some(finding => finding.code === "SDK.UNRESOLVED_RESOURCE" &&
        finding.targetId === requiredAsset && finding.pointer === "/externalAssets/0"));
      const withdrawn = JSON.parse(await readBounded(withdrawnPresetReport, 65536));
      assert.deepEqual(withdrawn, {
        status: "refused", code: "HANDOFF_PREVIEW_BLOCKED",
        archiveIdentity: observed.archiveIdentity, previewAssessment: operations.preview,
        findings: reassessed.findings, receiptSha256: observed.receiptSha256, requestedCoverage: declaration.coverage,
      });
      assert.deepEqual(await readBounded(replayArchive, limits.maxArchiveBytes), replayBytes);
      assert.deepEqual(await readBounded(exportedWave, limits.maxExpandedBytes), waveExport);
      console.log("Accepted offline invocation became blocked after the required preset was withdrawn.");
    }
    if (options["edited-automation"]) {
      const edited = await sdk.inspectEditionOstfp(
        await readBounded(options["edited-automation"], limits.maxArchiveBytes), limits, replayAssets,
      );
      const editedDsp = parseMember(edited, "dsp.json");
      const [editedDeclaration] = editedDsp.renderAlternatives;
      assert.deepEqual(editedDeclaration, declaration);
      assert.deepEqual(editedDsp.graphs, dsp.graphs);
      const originalState = outputProject.inspectProductionDeviceChain(declaration.coverage.sourceChannelId)[0].stateBytes;
      const editedState = edited.inspectProductionDeviceChain(declaration.coverage.sourceChannelId)[0].stateBytes;
      assert.deepEqual(await editedState.identify(), await originalState.identify());
      const [editedDry, editedRetained] = edited.inspectNativeAudioRegionPlacements(
        ["source-region", "retained-region"], 4096,
      );
      assert.deepEqual([editedDry, editedRetained], [dryPlacement, retainedPlacement]);
      assert.deepEqual(sourceClock(edited, editedDeclaration.coverage).boundaries, boundaries);
      const source = edited.resolveResource("production.json", "productionAsset", editedDry.sourceAssetId);
      const kept = edited.resolveResource("production.json", "productionAsset", editedDeclaration.audioAssetId);
      assert.deepEqual(pcm(source, dryStart, frames), dry);
      assert.deepEqual(pcm(kept, retainedStart, frames), wav);
      const updated = await renderRetainedEffect(edited, editedDeclaration, dry, boundaries, replayAssets);
      const firstDifferentByte = updated.pcm.findIndex((byte, index) => byte !== wav[index]);
      const firstDifference = Math.floor(firstDifferentByte / 2);
      if (render.automation.segments) {
        const segments = render.automation.segments;
        assert.deepEqual(updated.automation, {
          ...render.automation,
          segments: [...segments.slice(0, -1), { ...segments.at(-1), endGain: 0.5 }],
        });
        assert.equal(firstDifference, 18010, "The edited ramp must change its saved PCM.");
      } else {
        assert.deepEqual(updated.automation, {
          ...render.automation,
          steps: [render.automation.steps[0], { ...render.automation.steps[1], linearGain: 0.5 }],
        });
        assert.equal(firstDifference, 18005, "The edited automation must differ from the saved PCM.");
      }
      console.log(`Rejected the stale PCM after the changed gain at aligned frame ${firstDifference}.`);
    }
    console.log("Verified the Portable DSP Float64 render in the JavaScript SDK.");
  }
  console.log("Verified the independently exported WAV against the original package member.");
}
if (requiredPreviewOutput !== undefined) {
  assert.ok(verifiedRequiredPreview, "The required-preset preview must pass before export");
  await writeNewPreview(requiredPreviewOutput, verifiedRequiredPreview);
  console.log("Exported the independently reopened required-preset preview.");
}
console.log("Verified the retained WAV, settings, optional preset and three changed dependency cases.");
