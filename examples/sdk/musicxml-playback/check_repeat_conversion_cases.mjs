// Reopen repeat candidates with the installed JavaScript SDK.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [sdkPath, reportPath] = process.argv.slice(2);
const { inspectNativeCoreCandidate, openProject, readCoreVisitNoteWindow } =
  await import(pathToFileURL(resolve(sdkPath)).href);
const cases = JSON.parse(await readFile(reportPath, "utf8"));
const xml = await readFile(new URL("repeat-order.musicxml", import.meta.url));
const mapping = await readFile(new URL("repeat-measure-map.json", import.meta.url));
const fixture = await readFile(new URL("repeat-target.ostf", import.meta.url));
const scorePath = "song/main.ostf";
const routingPath = "mix/routing.json";
const assetPath = "audio/source.wav";
const bounds = { maxArchiveBytes: 16 * 1024 * 1024, maxExpandedBytes: 16 * 1024 * 1024, maxMembers: 256 };
const planId = "from-musicxml";
const order = [0, 1, 2, 3, 1, 4, 5, 6];
const plan = { id: planId, mode: "orderedFinite", defaultRealization: "fixed",
  visits: order.map((measure, ordinal) => ({
    id: "visit-" + ordinal, ordinal, sourceRange: { start: (measure + 1) * 480, duration: 480 }, parts: [],
  })),
};

function identity(bytes) {
  return { byteLength: bytes.length, sha256: createHash("sha256").update(bytes).digest("hex") };
}

function checkScore(before, after, preview) {
  assert.equal(preview.baseSha256, identity(before).sha256);
  const inspected = inspectNativeCoreCandidate(after, 65536);
  assert.deepEqual(Buffer.from(inspected.original.copyBytes()), after);
  const source = before.toString("utf8");
  const close = source.lastIndexOf("]");
  assert.match(source.slice(close), /^\]\s*\}\s*$/u);
  const expected = source.slice(0, close) + "," + JSON.stringify(plan) + source.slice(close);
  assert.deepEqual(after, Buffer.from(expected));
  const gates = readCoreVisitNoteWindow(after, planId, 0, 3840, 65536, 3000);
  assert.deepEqual(gates.map(gate => [gate.note.id, gate.note.startTick, gate.performanceStartTick]),
    order.map((measure, index) => ["note-" + measure, (measure + 1) * 480, index * 480]));
}

async function checkRecording(project, preview, asset) {
  const regionId = "recorded-phrase";
  const originalTicks = [720, 1680];
  const sourceWindow = [2000, 9000];
  const rate = 8000;
  const score = JSON.parse(Buffer.from(project.score.original.copyBytes()));
  assert.equal(score.ppq, 480);
  assert.deepEqual(score.timeline.tempoChanges, [{ at: 0, bpm: 120 }]);
  const ticksPerSecond = score.ppq * score.timeline.tempoChanges[0].bpm / 60;
  assert.deepEqual(Buffer.from((await project.resolveResource(routingPath, "productionAsset", "recorded-audio"))
    .copyBytes()), asset);
  const visits = plan.visits.map(({ id, ordinal, sourceRange }) => {
    const start = Math.max(originalTicks[0], sourceRange.start);
    const end = Math.min(originalTicks[1], sourceRange.start + sourceRange.duration);
    const framesAt = tick => sourceWindow[0] + (tick - originalTicks[0]) * rate / ticksPerSecond;
    const slices = project.inspectAudioVisit(planId, id, 1000).slices;
    if (start >= end) {
      assert.deepEqual(slices, []);
      return { visitId: id, slices: [] };
    }
    assert.equal(slices.length, 1);
    const [slice] = slices;
    const visitStart = start - sourceRange.start;
    const visitEnd = end - sourceRange.start;
    const frameStart = String(framesAt(start));
    const frameEnd = String(framesAt(end));
    const exhaustion = framesAt(end) >= sourceWindow[1] ? "reaches-window-end" : "within-window";
    assert.equal(slice.regionId, regionId);
    assert.deepEqual([slice.startTick, slice.endTick, slice.visitStartTick, slice.visitEndTick],
      [start, end, visitStart, visitEnd]);
    assert.deepEqual(slice.phase, {
      mode: "native", status: "integrated", sourceStartFrame: sourceWindow[0],
      sourceFrameCount: sourceWindow[1] - sourceWindow[0], exhaustion,
      start: { numerator: frameStart, denominator: "1" }, end: { numerator: frameEnd, denominator: "1" },
    });
    return { visitId: id, slices: [{
      regionId, sourceTicks: [start, end], performanceTicks: [ordinal * 480 + visitStart, ordinal * 480 + visitEnd],
      idealSourceFrames: [frameStart, frameEnd], exhaustion,
    }] };
  });
  assert.deepEqual(preview.recordingReview, {
    recordings: [{ regionId, sourceTicks: originalTicks, sourceWindow, sampleRateHz: rate, wavSha256: identity(asset).sha256 }],
    visits,
  });
}

assert.deepEqual(cases.map(row => row.case), ["core", "ostfp", "ostfp-native-recording"]);
for (const { case: kind, status, baseBytes, candidateBytes, preview, report, staleMapping } of cases) {
  assert.equal(status, "complete");
  const base = Buffer.from(baseBytes, "base64");
  const candidate = Buffer.from(candidateBytes, "base64");
  assert.deepEqual(report, {
    scope: "repeat-plan", source: identity(xml), mapping: identity(mapping),
    base: identity(base), output: identity(candidate), losses: [],
  });
  assert.deepEqual(staleMapping, { status: "rejected", code: "mapping-changed", candidateBytes: null });
  assert.equal(preview.action, "insert");
  assert.equal(preview.sourceSha256, report.source.sha256);
  assert.equal(preview.mappingSha256, report.mapping.sha256);
  assert.equal(preview.performanceDurationTicks, 3840);
  assert.equal(preview.ppq, 480);
  assert.deepEqual(preview.plan, plan);
  const map = JSON.parse(mapping);
  assert.equal(preview.notationPartId, map.notationPartId);
  assert.deepEqual(preview.measureRanges, map.measures.map((row, index) => ({
    ...row, sourceRange: { start: (index + 1) * 480, duration: 480 },
  })));
  if (kind === "core") {
    assert.deepEqual(base, fixture);
    checkScore(base, candidate, preview);
    continue;
  }
  const original = await openProject(base, bounds);
  const reopened = await openProject(candidate, bounds);
  assert.equal(preview.packageSha256, report.base.sha256);
  assert.equal(original.scorePath, scorePath);
  assert.equal(reopened.scorePath, original.scorePath);
  assert.deepEqual(preview.changedMembers, ["manifest.json", scorePath, routingPath]);
  assert.deepEqual([...reopened.memberPaths].sort(), [...original.memberPaths].sort());
  const sourceScore = Buffer.from(original.score.original.copyBytes());
  const outputScore = Buffer.from(reopened.score.original.copyBytes());
  checkScore(sourceScore, outputScore, preview);
  const asset = Buffer.from(original.readMember(assetPath).copyBytes());
  assert.deepEqual(Buffer.from(reopened.readMember(assetPath).copyBytes()), asset);
  assert.deepEqual(Buffer.from(reopened.readMember("mimetype").copyBytes()),
    Buffer.from(original.readMember("mimetype").copyBytes()));
  const routing = Buffer.from(original.readMember(routingPath).copyBytes());
  const rebound = Buffer.from(reopened.readMember(routingPath).copyBytes());
  assert.deepEqual(rebound, Buffer.from(routing.toString("utf8")
    .replace(identity(sourceScore).sha256, identity(outputScore).sha256)));
  const manifest = Buffer.from(original.readMember("manifest.json").copyBytes()).toString("utf8");
  assert.deepEqual(Buffer.from(reopened.readMember("manifest.json").copyBytes()), Buffer.from(manifest
    .replace(identity(sourceScore).sha256, identity(outputScore).sha256)
    .replace(identity(routing).sha256, identity(rebound).sha256)));
  if (kind === "ostfp-native-recording") {
    await checkRecording(reopened, preview, asset);
  }
}
console.log("PASS independently reopened Core and OSTFP repeat candidates from the installed Python SDK");
