// Reopen repeat candidates with the installed JavaScript SDK.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [sdkPath, reportPath] = process.argv.slice(2);
const { inspectNativeCoreCandidate, openProject, readCoreVisitNoteWindow, previewMusicXmlRepeat, stageMusicXmlRepeat,
  previewMusicXmlOstfpRepeat, stageMusicXmlOstfpRepeat, packageScore } =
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

async function checkMultipartNotationExport() {
  const directory = new URL("notation-multipart/", import.meta.url);
  const [xml, base, midi, resultJson] = await Promise.all(["export.musicxml", "score.ostf", "playback.mid", "expected.json"]
    .map(name => readFile(new URL(name, directory))));
  const expected = JSON.parse(resultJson);
  assert.equal(identity(xml).sha256, expected.musicXmlSha256);
  assert.equal(identity(midi).sha256, expected.midiSha256);
  const preview = await previewMusicXmlRepeat(xml, base, mapping, { planId });
  assert.equal(preview.ppq, expected.ppq);
  assert.deepEqual(preview.diagnostics.map(({ sourceLocation }) => [sourceLocation.partId, sourceLocation.measure]),
    [["P1", "2"], ["P1", "4"], ["P2", "2"], ["P2", "4"]]);
  const strict = await stageMusicXmlRepeat(xml, base, mapping, { planId, accepted: preview });
  assert.equal(strict.status, "rejected");
  assert.equal(strict.candidate, undefined);
  const result = await stageMusicXmlRepeat(xml, base, mapping, { planId, accepted: preview, allowOmissions: true });
  assert.equal(result.status, "partial");
  assert.equal(result.report.source.sha256, expected.musicXmlSha256);
  const candidate = result.candidate.copyBytes();
  const [tempo] = JSON.parse(Buffer.from(candidate)).timeline.tempoChanges;
  assert.equal(tempo.at, 0);
  assert.equal(Math.round(60_000_000 / tempo.bpm), expected.tempoMicrosecondsPerQuarter);
  const gates = readCoreVisitNoteWindow(candidate, planId, 0, 3840, 65536, 5000);
  assert.equal(gates.length, 16);
  for (const [track, onsets] of Object.entries(expected.noteOnsetsByTrack)) {
    assert.deepEqual(gates.filter(gate => gate.note.trackId === track)
      .map(gate => [gate.performanceStartTick, gate.note.pitch]), onsets);
  }
  const separator = '<part id="P2">';
  const [first, second] = xml.toString("utf8").split(separator);
  const withoutMarkers = second.replace(/<(?:repeat|ending)\b[^>]*(?:\/>|>[^<]*<\/ending>)/gu, "");
  const marker = second.match(/<barline location="left">\s*<bar-style>heavy-light<\/bar-style>\s*<repeat direction="forward"\/>\s*<\/barline>/u)[0];
  const earlierStart = second.replace(marker, "").replace("<note ", `${marker}<note `);
  for (const changed of [withoutMarkers, earlierStart]) {
    await assert.rejects(previewMusicXmlRepeat(Buffer.from(first + separator + changed), base, mapping, { planId }),
      { code: "navigation-conflict", message: /P2/u });
  }
  console.log("PASS both notation tracks match the external MIDI onsets, and P2 navigation changes are refused");
}

await checkMultipartNotationExport();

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

async function checkTypeScriptCoreRepeat(base, candidate, pythonPreview) {
  const options = { planId };
  const accepted = await previewMusicXmlRepeat(xml, base, mapping, options);
  assert.deepEqual(accepted, pythonPreview);
  const staged = await stageMusicXmlRepeat(xml, base, mapping, { ...options, accepted });
  assert.equal(staged.status, "complete");
  assert.deepEqual(Buffer.from(staged.candidate.copyBytes()), candidate);
  assert.deepEqual(staged.report.output.sha256, identity(candidate).sha256);
  const exported = await readFile(new URL("notation-app-export.musicxml", import.meta.url));
  const exportedReview = await previewMusicXmlRepeat(exported, base, mapping, options);
  assert.deepEqual(exportedReview.plan, accepted.plan);
  assert.deepEqual(exportedReview.diagnostics.map(item => [item.code, item.sourceLocation.measure]),
    [["ending-formatting-not-imported", "2"], ["ending-formatting-not-imported", "4"]]);
  const exportedOptions = { ...options, accepted: exportedReview };
  const strictExport = await stageMusicXmlRepeat(exported, base, mapping, exportedOptions);
  assert.equal(strictExport.status, "rejected");
  assert.equal(strictExport.candidate, undefined);
  const partialExport = await stageMusicXmlRepeat(exported, base, mapping, { ...exportedOptions, allowOmissions: true });
  assert.equal(partialExport.status, "partial");
  assert.equal(partialExport.report.source.sha256, identity(exported).sha256);
  assert.deepEqual(Buffer.from(partialExport.candidate.copyBytes()), candidate);
  const declared = Buffer.from(xml.toString("utf8").replace("<score-partwise",
    '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN"\n' +
    ' "http://www.musicxml.org/dtds/partwise.dtd">\n<score-partwise'));
  const declaredReview = await previewMusicXmlRepeat(declared, base, mapping, options);
  assert.deepEqual(declaredReview, { ...accepted, sourceSha256: identity(declared).sha256 });
  const declaredResult = await stageMusicXmlRepeat(declared, base, mapping, { ...options, accepted: declaredReview });
  assert.deepEqual(Buffer.from(declaredResult.candidate.copyBytes()), candidate);
  await assert.rejects(stageMusicXmlRepeat(xml, base, mapping, { ...options, accepted: declaredReview }),
    { code: "source-changed" });
  const reopened = await previewMusicXmlRepeat(xml, candidate, mapping, options);
  assert.equal(reopened.action, "reuse");
  const reused = await stageMusicXmlRepeat(xml, candidate, mapping, { ...options, accepted: reopened });
  assert.deepEqual(Buffer.from(reused.candidate.copyBytes()), candidate);
  await assert.rejects(stageMusicXmlRepeat(xml, base, Buffer.concat([mapping, Buffer.from(" ")]), { ...options, accepted }),
    { code: "mapping-changed" });
  await assert.rejects(stageMusicXmlRepeat(xml, base, mapping, { ...options, accepted: { ...accepted, ppq: 960 } }),
    { code: "repeat-preview-mismatch" });

  const formatted = Buffer.from(xml.toString("utf8").replace('direction="forward"/>', 'direction="forward" winged="straight"/>'));
  const formattedPreview = await previewMusicXmlRepeat(formatted, base, mapping, options);
  assert.deepEqual(formattedPreview.diagnostics?.map(item => item.code), ["repeat-formatting-not-imported"]);
  const settings = { ...options, accepted: formattedPreview };
  assert.equal((await stageMusicXmlRepeat(formatted, base, mapping, settings)).status, "rejected");
  const permitted = await stageMusicXmlRepeat(formatted, base, mapping, { ...settings, allowOmissions: true });
  assert.equal(permitted.status, "partial");
  assert.deepEqual(Buffer.from(permitted.candidate.copyBytes()), candidate);

  const conflicting = xml.toString("utf8").replace('direction="backward"', 'direction="backward" times="20"');
  await assert.rejects(previewMusicXmlRepeat(Buffer.from(conflicting), base, mapping, options),
    { code: "navigation-outside-scope" });
  const excessive = Buffer.from(conflicting.replace(/<ending\b[^>]*\/>/gu, ""));
  await assert.rejects(previewMusicXmlRepeat(excessive, base, mapping, options), { code: "navigation-limit" });
  const wrongClock = Buffer.from(JSON.stringify({ ...JSON.parse(base), ppq: 481 }));
  await assert.rejects(previewMusicXmlRepeat(xml, wrongClock, mapping, options), { code: "repeat-target-clock" });
  const { performancePlans: _removed, ...withoutPlans } = JSON.parse(base);
  const noPlans = Buffer.from(" \n" + JSON.stringify(withoutPlans) + "\n");
  const reviewWithoutPlans = await previewMusicXmlRepeat(xml, noPlans, mapping, options);
  const stagedWithoutPlans = await stageMusicXmlRepeat(xml, noPlans, mapping, { ...options, accepted: reviewWithoutPlans });
  const edited = Buffer.from(stagedWithoutPlans.candidate.copyBytes()).toString("utf8");
  assert.equal(edited, ' \n{"performancePlans":[' + JSON.stringify(plan) + '],' + noPlans.toString("utf8").slice(3));
  console.log("PASS TypeScript MusicXML Core repeat preview and exact staged bytes match Python");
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
    if (previewMusicXmlRepeat || stageMusicXmlRepeat) {
      await checkTypeScriptCoreRepeat(base, candidate, preview);
    }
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
    if (previewMusicXmlOstfpRepeat) {
      const options = { planId, reviewRecordings: true };
      const accepted = await previewMusicXmlOstfpRepeat(xml, base, mapping, options);
      assert.deepEqual(accepted, preview);
      const result = await stageMusicXmlOstfpRepeat(xml, base, mapping, { ...options, accepted });
      assert.equal(result.status, "complete");
      assert.deepEqual(Buffer.from(result.candidate.copyBytes()), candidate);
      const reused = await previewMusicXmlOstfpRepeat(xml, candidate, mapping, options);
      assert.deepEqual(reused.recordingReview, accepted.recordingReview);
      const unchanged = await stageMusicXmlOstfpRepeat(xml, candidate, mapping, { ...options, accepted: reused });
      assert.deepEqual(Buffer.from(unchanged.candidate.copyBytes()), candidate);
      const altered = { ...accepted, recordingReview: { ...accepted.recordingReview, visits: [] } };
      await assert.rejects(stageMusicXmlOstfpRepeat(xml, base, mapping, { ...options, accepted: altered }),
        { code: "repeat-preview-mismatch" });
      await assert.rejects(previewMusicXmlOstfpRepeat(xml, base, mapping, { planId }), { code: "companion-review" });
      console.log("PASS TypeScript MusicXML OSTFP native recording windows, Visit phases and ZIP bytes match Python");
    }
  } else if (previewMusicXmlOstfpRepeat || stageMusicXmlOstfpRepeat) {
    assert.equal(typeof previewMusicXmlOstfpRepeat, "function");
    assert.equal(typeof stageMusicXmlOstfpRepeat, "function");
    const accepted = await previewMusicXmlOstfpRepeat(xml, base, mapping, { planId });
    assert.deepEqual(accepted, preview);
    const options = { planId, accepted };
    const result = await stageMusicXmlOstfpRepeat(xml, base, mapping, options);
    assert.equal(result.status, "complete");
    assert.deepEqual(Buffer.from(result.candidate.copyBytes()), candidate);
    assert.deepEqual(result.report, {
      scope: "repeat-plan", source: { ...identity(xml), format: "MusicXML", version: "4.0" },
      mapping: identity(mapping), base: { ...identity(base), format: "OSTFP", version: "2.0.0" },
      embeddedCore: { ...identity(sourceScore), format: "OSTF", version: "6.0.0", path: scorePath },
      changedMembers: accepted.changedMembers, losses: [],
      output: { ...identity(candidate), format: "OSTFP", version: "2.0.0" },
    });
    const reused = await previewMusicXmlOstfpRepeat(xml, candidate, mapping, { planId });
    assert.deepEqual(reused.changedMembers, []);
    assert.deepEqual(Buffer.from((await stageMusicXmlOstfpRepeat(xml, candidate, mapping,
      { planId, accepted: reused })).candidate.copyBytes()), candidate);
    await assert.rejects(stageMusicXmlOstfpRepeat(xml, candidate, mapping, options), { code: "package-changed" });
    await assert.rejects(stageMusicXmlOstfpRepeat(xml, base, Buffer.concat([mapping, Buffer.from(" ")]), options),
      { code: "mapping-changed" });
    await assert.rejects(stageMusicXmlOstfpRepeat(xml, base, mapping,
      { planId, accepted: { ...accepted, changedMembers: [] } }), { code: "repeat-preview-mismatch" });
    await assert.rejects(previewMusicXmlOstfpRepeat(xml, base, mapping, { planId, reviewRecordings: true }),
      { code: "companion-review" });
    const scoreOnly = (await packageScore(sourceScore, bounds, "repeat-import", "Repeat import")).original.copyBytes();
    const formattedXml = Buffer.from(xml.toString("utf8").replace('direction="forward"/>', 'direction="forward" winged="straight"/>'));
    const formatted = await previewMusicXmlOstfpRepeat(formattedXml, scoreOnly, mapping, { planId });
    assert.deepEqual(formatted.changedMembers, ["manifest.json", "score.ostf"]);
    const strict = await stageMusicXmlOstfpRepeat(formattedXml, scoreOnly, mapping, { planId, accepted: formatted });
    assert.equal(strict.status, "rejected");
    assert.equal(strict.candidate, undefined);
    const partial = await stageMusicXmlOstfpRepeat(formattedXml, scoreOnly, mapping,
      { planId, accepted: formatted, allowOmissions: true });
    assert.equal(partial.status, "partial");
    assert.deepEqual(partial.report.losses, formatted.diagnostics);
    console.log("PASS TypeScript MusicXML OSTFP repeat preview and exact staged ZIP bytes match Python");
  }
}
console.log("PASS independently reopened Core and OSTFP repeat candidates from the installed Python SDK");
