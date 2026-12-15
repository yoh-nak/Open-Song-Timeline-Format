// Reopen the Python candidates and independently check the scoped edit and report.
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [sdkPath, reportPath] = process.argv.slice(2);
const sdkUrl = pathToFileURL(resolve(sdkPath));
const { inspectNativeCoreCandidate, readCoreNoteWindow } = await import(sdkUrl.href);
const { inspectMusicXmlInitialTempoBytes } = await import(new URL("musicxml-xml.js", sdkUrl).href);
const { previewMusicXmlInitialTempo, stageMusicXmlInitialTempo, MusicXmlTempoError } =
  await import(new URL("conversion-entry.js", sdkUrl).href);
const root = await import(sdkUrl.href);
assert.equal(root.previewMusicXmlInitialTempo, previewMusicXmlInitialTempo);
assert.equal(root.stageMusicXmlInitialTempo, stageMusicXmlInitialTempo);
assert.equal(root.MusicXmlTempoError, MusicXmlTempoError);
const cases = JSON.parse(await readFile(reportPath, "utf8"));
const xmlFixture = await readFile(new URL("two-endings.musicxml", import.meta.url), "utf8");
const xml = xmlFixture.replace('tempo="135"', 'tempo="108.125"');
const annotated = xml.replace("</metronome>", "</metronome><words>Allegro</words>");
const dynamics = xml.replace('<sound tempo="108.125"/>', '<sound tempo="108.125" dynamics="70"/>');
const pedal = xml.replace('<sound tempo="108.125"/>', '<sound tempo="108.125" damper-pedal="yes"/>');
const parentheses = xml.replace("<metronome>", '<metronome parentheses="yes">');
const font = xml.replace("<per-minute>", '<per-minute font-style="italic">');
const defaults = xml.replace("<metronome>", '<metronome parentheses="no" print-object="yes">');
const precise = xml.replace('tempo="108.125"', 'tempo="108.12500000000000001"')
  .replace(">90</per-minute>", ">90.12500000000000001</per-minute>");
const baseScore = JSON.parse(await readFile(new URL("tempo-placement.ostf", import.meta.url), "utf8"));
baseScore.notation.marks = [];
const validBase = Buffer.from(JSON.stringify(baseScore));
baseScore.timeline.tempoChanges = [];
const base = Buffer.from(JSON.stringify(baseScore));

const identity = (bytes, format, version) => ({
  format, version, sha256: createHash("sha256").update(bytes).digest("hex"), byteLength: bytes.length,
});
const loss = {
  code: "direction-element-not-imported",
  severity: "info",
  sourceLocation: { partId: "P1", measure: "1", measureChild: 3, directionChild: 1, typeChild: 2, element: "words" },
};
const soundLoss = {
  code: "sound-content-not-imported",
  severity: "info",
  sourceLocation: { partId: "P1", measure: "1", measureChild: 3, directionChild: 2, typeChild: 0, element: "sound" },
};
const metronomeLoss = {
  code: "metronome-content-not-imported",
  severity: "info",
  sourceLocation: { partId: "P1", measure: "1", measureChild: 3, directionChild: 1, typeChild: 1, element: "metronome" },
};
const playback = '{"at":0,"bpm":108.125}';
const notation = '{"kind":"tempo","code":"ostf:metronome","anchor":{"measureId":"opening-measure",' +
  '"offsetQuarter":{"numerator":0,"denominator":1}},"id":"imported-tempo",' +
  '"tempo":{"beatType":"quarter","dots":1,"perMinute":90}}';
const expectedCandidate = Buffer.from(base.toString("utf8")
  .replace('"tempoChanges":[]', `"tempoChanges":[${playback}]`)
  .replace('"marks":[]', `"marks":[${notation}]`));
const location = { measureId: "opening-measure", markId: "imported-tempo" };

const expected = [
  ["opening-tempo", "complete", "strict", xml, []],
  ["same-direction-word", "rejected", "strict", annotated, [loss]],
  ["allowed-direction-word", "partial", "allow-loss", annotated, [loss]],
  ["exact-decimal-tempo", "complete", "strict", precise, []],
  ["reuse-saved-playback-tempo", "complete", "strict", xml, [], validBase],
  ["same-sound-dynamics", "rejected", "strict", dynamics, [soundLoss]],
  ["allowed-sound-pedal", "partial", "allow-loss", pedal, [soundLoss]],
  ["metronome-parentheses", "rejected", "strict", parentheses, [metronomeLoss]],
  ["allowed-metronome-font", "partial", "allow-loss", font, [metronomeLoss]],
  ["explicit-metronome-defaults", "complete", "strict", defaults, []],
];
assert.equal(cases.length, expected.length);
for (const [index, [label, status, policy, source, losses, score = base]] of expected.entries()) {
  const item = cases[index];
  assert.equal(item.case, label);
  assert.equal(item.status, status);
  const sourceBytes = Buffer.from(item.sourceBytes, "base64");
  assert.deepEqual(sourceBytes, Buffer.from(source));
  assert.deepEqual(Buffer.from(item.baseBytes, "base64"), score);
  assert.deepEqual(inspectMusicXmlInitialTempoBytes(sourceBytes), item.inspection);
  const preview = await previewMusicXmlInitialTempo(sourceBytes, score, location);
  assert.deepEqual(preview, item.preview);
  assert.equal(preview.playback.action, score === validBase ? "reuse" : "insert");
  const result = await stageMusicXmlInitialTempo(sourceBytes, score, {
    ...location, expectedSourceSha256: preview.sourceSha256, expectedBaseSha256: preview.baseSha256,
    allowOmissions: policy === "allow-loss",
  });
  assert.equal(result.status, status);
  assert.deepEqual(result.report, item.report);
  const report = {
    scope: "opening-tempo", policy,
    source: identity(sourceBytes, "MusicXML", "4.0"), base: identity(score, "OSTF", "6.0.0"), losses,
  };
  if (status === "rejected") {
    assert.equal(item.candidateBytes, null);
    assert.equal(result.candidate, undefined);
    assert.deepEqual(item.report, report);
    continue;
  }
  const candidate = Buffer.from(item.candidateBytes, "base64");
  const exactBytes = source === precise
    ? Buffer.from(expectedCandidate.toString("utf8").replace('"bpm":108.125', '"bpm":108.12500000000000001')
      .replace('"perMinute":90', '"perMinute":90.12500000000000001'))
    : expectedCandidate;
  assert.deepEqual(candidate, exactBytes);
  assert.deepEqual(Buffer.from(result.candidate.copyBytes()), exactBytes);
  assert.deepEqual(item.report, { ...report, output: identity(candidate, "OSTF", "6.0.0") });
  const inspected = inspectNativeCoreCandidate(candidate, 65536);
  assert.deepEqual(Buffer.from(inspected.original.copyBytes()), exactBytes);
  assert.deepEqual(readCoreNoteWindow(candidate, 0, 960, 65536, 2000).map(note => note.id), ["first-note"]);
}
for (const [code, input] of [
  ["unsupported-document", Buffer.from([0xff])],
  ["unsupported-document", xml.replace("UTF-8", "ISO-8859-1")],
  ["unsupported-document", xml.replace("<score-partwise", '<!DOCTYPE score-partwise SYSTEM "example.dtd"><score-partwise')],
  ["unsupported-document", xml.replace('version="4.0"', 'version="3.1"')],
  ["unsupported-document", xml.replace("<score-partwise", '<score-partwise xmlns="urn:example"')],
  ["invalid-xml", xml.replace("</score-partwise>", "")],
  ["invalid-xml", xml + "<another-root/>"],
  ["invalid-xml", xml.replace("</metronome>", "&unknown;</metronome>")],
  ["input-limit", Buffer.alloc(1024 * 1024 + 1, 32)],
  ["tempo-multiple", xml.replace('<sound tempo="108.125"/>', '<sound tempo="108.125"/><sound tempo="100"/>')],
  ["tempo-outside-scope", xml.replace('tempo="108.125"', 'tempo="108.125" time-only="2"')],
  ["unsupported-sound-tempo", xml.replace('tempo="108.125"', 'tempo="0"')],
  ["unsupported-metronome", xml.replace(">90</per-minute>", ">90-96</per-minute>")],
]) {
  assert.throws(() => inspectMusicXmlInitialTempoBytes(Buffer.from(input)),
    error => error instanceof MusicXmlTempoError && error.code === code);
}
const dottedEighth = xml.replace('<sound tempo="108.125"/>', "")
  .replace(">quarter</beat-unit>", ">eighth</beat-unit>")
  .replace(">90</per-minute>", ">91.125</per-minute>");
const fallback = inspectMusicXmlInitialTempoBytes(Buffer.from(dottedEighth)).timing;
assert.equal(fallback.selectedFrom, "metronome");
assert.equal(fallback.selectedQuarterBpm, "2187/32");

const xmlBytes = Buffer.from(xml);
const preview = await previewMusicXmlInitialTempo(xmlBytes, base, location);
const checked = { ...location, expectedSourceSha256: preview.sourceSha256, expectedBaseSha256: preview.baseSha256 };
const exported = await readFile(new URL("notation-app-export.musicxml", import.meta.url));
const exportedTempo = await previewMusicXmlInitialTempo(exported, base, location);
assert.equal(exportedTempo.source.selectedQuarterBpm, "108");
assert.equal(exportedTempo.source.selectedFrom, "sound");
assert.deepEqual(exportedTempo.diagnostics, [{ ...metronomeLoss,
  sourceLocation: { ...metronomeLoss.sourceLocation, measure: "0" } }]);
const exportOptions = { ...checked, expectedSourceSha256: exportedTempo.sourceSha256 };
const strictExport = await stageMusicXmlInitialTempo(exported, base, exportOptions);
assert.equal(strictExport.status, "rejected");
assert.equal(strictExport.candidate, undefined);
const partialExport = await stageMusicXmlInitialTempo(exported, base, { ...exportOptions, allowOmissions: true });
assert.equal(partialExport.status, "partial");
assert.deepEqual(partialExport.report.source, identity(exported, "MusicXML", "4.0"));
assert.deepEqual(Buffer.from(partialExport.candidate.copyBytes()), Buffer.from(expectedCandidate.toString("utf8")
  .replace('"bpm":108.125', '"bpm":108').replace('"dots":1,"perMinute":90', '"dots":0,"perMinute":108')));
const declaration = `<!DOCTYPE score-partwise PUBLIC
 '-//Recordare//DTD MusicXML 4.0 Partwise//EN'
 "http://www.musicxml.org/dtds/partwise.dtd">`;
const withDoctype = doctype => Buffer.from(xml.replace("<score-partwise", `${doctype}\n<score-partwise`));
const standard = withDoctype(declaration);
const standardIdentity = identity(standard, "MusicXML", "4.0");
assert.deepEqual(await previewMusicXmlInitialTempo(standard, base, location),
  { ...preview, sourceSha256: standardIdentity.sha256 });
const standardOptions = { ...checked, expectedSourceSha256: standardIdentity.sha256 };
const standardResult = await stageMusicXmlInitialTempo(standard, base, standardOptions);
assert.deepEqual(Buffer.from(standardResult.candidate.copyBytes()), expectedCandidate);
assert.deepEqual(standardResult.report.source, standardIdentity);
await assert.rejects(stageMusicXmlInitialTempo(xmlBytes, base, standardOptions), { code: "source-changed" });
for (const invalid of [declaration.slice(0, -1) + ' [<!ENTITY name "x">]>', declaration.repeat(2),
  declaration.replace("www.musicxml.org", "example.invalid")]) {
  await assert.rejects(previewMusicXmlInitialTempo(withDoctype(invalid), base, location), { code: "unsupported-document" });
}
const mutableSource = Buffer.from(xmlBytes);
const mutableBase = Buffer.from(base);
const pendingResult = stageMusicXmlInitialTempo(mutableSource, mutableBase, checked);
mutableSource.fill(0);
mutableBase.fill(0);
assert.deepEqual(Buffer.from((await pendingResult).candidate.copyBytes()), expectedCandidate);
await assert.rejects(stageMusicXmlInitialTempo(Buffer.from(xml + " "), base, checked), { code: "source-changed" });
await assert.rejects(stageMusicXmlInitialTempo(xmlBytes, Buffer.concat([base, Buffer.from(" ")]), checked), { code: "base-changed" });
await assert.rejects(stageMusicXmlInitialTempo(xmlBytes, base, { ...checked, expectedSourceSha256: preview.sourceSha256 + "\n" }),
  { code: "invalid-input" });
await assert.rejects(previewMusicXmlInitialTempo(xmlBytes, base, { ...location, markId: "imported-tempo\n" }),
  { code: "mark-id" });
for (const [code, source, changed] of [
  ["playback-conflict", xml, expectedCandidate.toString().replace('"bpm":108.125', '"bpm":108.12500000000000001')],
  ["notation-conflict", precise, expectedCandidate.toString()
    .replace('"bpm":108.125', '"bpm":108.12500000000000001')
    .replace('"perMinute":90', '"perMinute":90.12500000000000002')],
]) {
  await assert.rejects(previewMusicXmlInitialTempo(Buffer.from(source), Buffer.from(changed), location), { code });
}
const escapedBase = Buffer.from(" \r\n" + base.toString().replace('"tempoChanges":[]', '"tempo\\u0043hanges":[ \r\n]')
  .replace(',"marks":[]', "") + "\r\n");
const escapedPreview = await previewMusicXmlInitialTempo(xmlBytes, escapedBase, location);
const escapedResult = await stageMusicXmlInitialTempo(xmlBytes, escapedBase, {
  ...checked, expectedBaseSha256: escapedPreview.baseSha256,
});
assert.equal(Buffer.from(escapedResult.candidate.copyBytes()).toString(),
  escapedBase.toString().replace('"tempo\\u0043hanges":[', '"tempo\\u0043hanges":[' + playback)
    .replace('"notation":{', '"notation":{"marks":[' + notation + '],'));
const reopened = await previewMusicXmlInitialTempo(xmlBytes, escapedResult.candidate.copyBytes(), location);
const reused = await stageMusicXmlInitialTempo(xmlBytes, escapedResult.candidate.copyBytes(), {
  ...checked, expectedBaseSha256: reopened.baseSha256,
});
assert.equal(reopened.playback.action, "reuse");
assert.equal(reopened.notation.action, "reuse");
assert.deepEqual(reused.candidate.copyBytes(), escapedResult.candidate.copyBytes());
console.log("PASS matching TypeScript and Python opening tempo previews, reports and exact candidate bytes");
