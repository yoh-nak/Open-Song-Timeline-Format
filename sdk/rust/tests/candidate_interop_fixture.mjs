import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import {
  ByteSequence, attachDraftPackageEvidence, attachDraftSessionSnapshot,
  authorDraftSessionSnapshot, inspectNativeOstfpCandidate, inspectScorePerformancePlanRoute,
  migrateDraftOstfpToCandidate, verifyDraftSessionSnapshot,
} from "../../typescript/dist/index.js";
import { writeStoredOstfp } from "../../typescript/dist/zip.js";
import { rebindPreparedCandidateSession } from "../../typescript/dist/native-session.js";

const output = process.argv[2];
if (!output) throw new Error("Pass an output OSTFP path");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const bytes = (value) => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
const json = (value) => bytes(JSON.stringify(value));
const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url)));
const version = "6.0.0-draft.1";
const [melody] = core.tracks;
const [clip] = melody.clips;
const [note] = clip.notes;
const score = json({
  ...core, version, document: { id: "session-score", revisionId: "r1" },
  song: { ...core.song, primaryLyricDocumentId: "lyric-doc",
    key: { state: "tonal", tonic: { step: "F", alter: 1 }, mode: "dorian" } },
  timeline: { ...core.timeline, sections: [
    ...core.timeline.sections,
    { id: "intro-early", name: "Early", start: 240, duration: 240 },
    { id: "intro-late", name: "Late", start: 480, duration: 240 },
  ], keyChanges: [{ id: "key-change", at: 480, key: { state: "atonal" } }] },
  specialTracks: { profileVersion: "1.0.0", id: "special-tracks", tracks: [
    { id: "chorus", name: "Chorus", kind: "chorus", memberTrackIds: ["vocal-track"] },
    { id: "vocal-track", name: "Vocal", kind: "vocal", voiceId: "voice" },
    { id: "lyrics-track", name: "Lyrics", kind: "lyrics", documentId: "lyric-doc", voiceIds: ["voice"] },
  ] },
  lyrics: {
    documents: [{ id: "lyric-doc" }],
    phrases: [{ id: "lyric-phrase", documentId: "lyric-doc", text: "春" }],
    units: [{ id: "lyric-unit", phraseId: "lyric-phrase", text: "春" }],
    alignments: [{ id: "lyric-alignment", unitIds: ["lyric-unit"], noteIds: [note.id], voiceId: "voice" }],
    voices: [{ id: "voice", trackId: melody.id, documentId: "lyric-doc" }],
  },
  tracks: [{ ...melody,
    directions: [{ id: "intro-role", type: "playingRole", start: 480, duration: 240, parameters: { role: "solo" } }],
    clips: [{ ...clip,
    vocalPerformances: [{ id: "vocal-performance", voiceId: "voice", noteIds: [note.id],
      pitchCurves: [{ id: "pitch-curve", targetNoteId: note.id, unit: "cents", interpolation: "linear",
        points: [{ at: note.start, value: 0 }] }],
      phonemeEvents: [{ id: "phoneme-event", unitId: "lyric-unit", noteId: note.id,
        alphabet: "ipa", symbol: "ha", start: note.start, duration: 60 }],
    }],
  }] }],
  performancePlans: [{ id: "plan", mode: "orderedFinite", defaultRealization: "fixed",
    visits: [
      { id: "visit", ordinal: 1, sourceRange: { start: 0, duration: 480 },
        parts: [{ trackId: melody.id, realization: "open", role: "support", replacesDirectionIds: [] }] },
      { id: "intro", ordinal: 0, sourceSectionIds: ["intro-late", "intro-early"],
        parts: [{ trackId: melody.id, realization: "fixed", role: "support", replacesDirectionIds: ["intro-role"] }] },
    ] }],
});
const scoreHash = (await score.identify()).sha256;
const scorePin = { formatVersion: version, sha256: scoreHash, documentId: "session-score", revisionId: "r1" };
const production = json({
  profile: "OSTF-Production-Session", profileVersion: "0.8.0-draft.1", score: scorePin,
  channels: [{ id: "master", kind: "master", audioChannels: 2, gainDb: 0, pan: 0,
    mute: false, solo: false, soloSafe: false, deviceIds: [], sends: [] }],
});
const productionHash = (await production.identify()).sha256;
const expression = json({
  profile: "OSTF-Musical-Expression", profileVersion: "1.1.0-draft.1", id: "expression",
  score: scorePin, productionSha256: productionHash, resources: [],
  vocabularies: [{ id: "basic", namespace: "urn:ostf:expression:basic:1", version: "1.0.0",
    dimensions: [{ id: "energy", label: "Energy", definition: "Desired musical intensity.",
      quantity: "relative-intent", unit: "normalized", minimum: 0, maximum: 1, neutral: 0.5 }] }],
  lanes: [{ id: "energy.main", dimension: { vocabularyId: "basic", dimensionId: "energy" },
    scope: { target: { kind: "entities", refs: [{ domain: "core", type: "track", id: melody.id }] },
      range: { kind: "source-ticks", startTick: 0, durationTicks: 480 } },
    adherence: "preferred", priority: 10, interpolation: "step", points: [{ atTick: 0, value: 0.5 }] }],
});
const coefficients = bytes(Buffer.from([0, 0, 128, 63, 0, 0, 0, 63]));
const alternate = bytes(Buffer.alloc(8));
const alternateHash = (await alternate.identify()).sha256;
const coefficientHash = (await coefficients.identify()).sha256;
const dsp = json({
  profile: "OSTF-Portable-DSP", profileVersion: "1.1.0-draft.1", id: "dsp",
  score: scorePin, productionSha256: productionHash, graphs: [],
  resources: [{ id: "coefficients", kind: "coefficients", uri: "assets/coefficients.bin",
    mediaType: "application/octet-stream", byteLength: 8, sha256: coefficientHash }],
});
const base = writeStoredOstfp("score.ostf", bytes("application/vnd.ostf-project+zip"), json({
  packageFormat: "OSTFP", packageVersion: "2.0.0-draft.1", projectId: "session", title: "Session",
  score: { path: "score.ostf", format: "OSTF", version, sha256: scoreHash },
  documents: [
    { id: "production", role: "productionSession", path: "production.json", family: "OSTF-Production-Session",
      version: "0.8.0-draft.1", sha256: productionHash },
    { id: "expression", role: "expression", path: "expression.json", family: "OSTF-Musical-Expression",
      version: "1.1.0-draft.1", sha256: (await expression.identify()).sha256 },
    { id: "dsp", role: "dsp", path: "dsp.json", family: "OSTF-Portable-DSP",
      version: "1.1.0-draft.1", sha256: (await dsp.identify()).sha256 },
  ],
  assets: [
    { id: "dsp-coefficients", path: "assets/coefficients.bin", purpose: "other",
      mediaType: "application/octet-stream", sizeBytes: 8, sha256: coefficientHash },
    { id: "alternate-coefficients", path: "assets/alternate.bin", purpose: "other",
      mediaType: "application/octet-stream", sizeBytes: 8, sha256: alternateHash },
  ],
  bindings: [{ documentPath: "dsp.json", resourceKind: "dspResource",
    resourceId: "coefficients", assetId: "dsp-coefficients" }],
}), score, [["production.json", production], ["expression.json", expression], ["dsp.json", dsp],
  ["assets/coefficients.bin", coefficients], ["assets/alternate.bin", alternate]], limits);
const snapshot = await authorDraftSessionSnapshot(base.copyBytes(), limits, {
  sessionId: "session", authorityParticipantId: "host", performancePlanId: "plan", visitId: "visit",
  participants: [{ participantId: "host", kind: "human", assignedTrackIds: [core.tracks[0].id] }],
}, 4096);
const prepared = await attachDraftSessionSnapshot(base.copyBytes(), limits, json(snapshot).copyBytes(),
  4096, "prepared", "session.json");
const evidence = await attachDraftPackageEvidence(prepared.copyBytes(), limits, "generation",
  "generation-evidence", "generation.json", limits.maxExpandedBytes);
const bothRoles = await attachDraftPackageEvidence(evidence.copyBytes(), limits, "reproducibility",
  "reproducibility-evidence", "reproducibility.json", limits.maxExpandedBytes);
const candidate = await migrateDraftOstfpToCandidate(bothRoles.copyBytes(), limits);
const opened = await inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
assert.deepEqual(opened.readMember("assets/coefficients.bin").copyBytes(), coefficients.copyBytes());
await writeFile(output, candidate.output.copyBytes());
const noSession = await migrateDraftOstfpToCandidate(base.copyBytes(), limits);
const noSessionBytes = noSession.output.copyBytes();
const noSessionProject = await inspectNativeOstfpCandidate(noSessionBytes, limits);
assert.deepEqual(noSessionProject.inspectPerformancePlanRoute("plan"), opened.inspectPerformancePlanRoute("plan"));
assert.equal(noSessionProject.inspectPreparedSessionRoute(), null);
const preparedRoute = opened.inspectPreparedSessionRoute();
assert.deepEqual(preparedRoute, { planId: "plan", visitId: "visit", anchorIndex: 1,
  route: opened.inspectPerformancePlanRoute("plan") });
await writeFile(output + ".prepared-route.json", JSON.stringify(preparedRoute));
await writeFile(output + ".without-session.ostfp", noSessionBytes);
const reserved = new Set(["mimetype", "manifest.json", opened.scorePath, "generation.json", "reproducibility.json"]);
for (const [suffix, path, change, check = "SDK.INVALID_MANIFEST"] of [
  [".session-without-roster.ostfp", "session.json", document => { delete document.participants; }, "accept"],
  [".empty-session-roster.ostfp", "session.json", document => { document.participants = []; }, "SDK.INVALID_ARGUMENT"],
  [".missing-session-authority.ostfp", "session.json", document => {
    document.authorityParticipantId = "missing-authority";
  }, "SDK.INVALID_ARGUMENT"],
  [".extra-session-field.ostfp", "session.json", document => { document.unrecognized = true; }, "SDK.STALE_ARTIFACT"],
  [".extra-session-pin-field.ostfp", "session.json", document => { document.score.unrecognized = true; }, "SDK.STALE_ARTIFACT"],
  [".invalid-session-assignment.ostfp", "session.json", document => {
    document.participants[0].assignedTrackIds = ["missing-track"];
  }, "SDK.INVALID_ARGUMENT"],
  [".missing-session-visit.ostfp", "session.json", document => { document.visitId = "missing-visit"; }, "SDK.INVALID_STRUCTURE"],
  [".stale-session-score-length.ostfp", "session.json", document => { document.score.byteLength += 1; }, "SDK.STALE_ARTIFACT"],
  [".stale-expression.ostfp", "expression.json", document => { document.score.revisionId = "stale-revision"; }],
  [".stale-production-dependency.ostfp", "expression.json", document => { document.productionSha256 = scoreHash; }],
  [".stale-dsp-resource-length.ostfp", "dsp.json", document => { document.resources[0].byteLength += 1; }],
  [".wrong-dsp-binding.ostfp", "dsp.json", (_document, manifest) => {
    manifest.bindings[0].assetId = "alternate-coefficients";
  }],
  [".missing-dsp-binding.ostfp", "dsp.json", (_document, manifest) => { manifest.bindings = []; },
    "lookup"],
  [".stale-dsp-version.ostfp", "dsp.json", document => { document.profileVersion = "1.0.0"; }],
]) {
  const manifest = JSON.parse(Buffer.from(opened.readMember("manifest.json").copyBytes()));
  // Evidence binds the whole active subject. Isolate the companion assertion.
  manifest.documents = manifest.documents.filter(document =>
    document.role !== "generation" && document.role !== "reproducibility");
  const companion = JSON.parse(Buffer.from(opened.readMember(path).copyBytes()));
  change(companion, manifest);
  const companionBytes = json(companion);
  manifest.documents.find(document => document.path === path).sha256 =
    (await companionBytes.identify()).sha256;
  const archive = writeStoredOstfp(opened.scorePath, opened.readMember("mimetype"), json(manifest),
    opened.score.original, opened.memberPaths.filter(path => !reserved.has(path))
      .map(member => [member, member === path ? companionBytes : opened.readMember(member)]), limits);
  const inspection = inspectNativeOstfpCandidate(archive.copyBytes(), limits);
  if (check === "accept") {
    await inspection;
  } else if (check === "lookup") {
    const project = await inspection;
    assert.deepEqual(project.readMember("assets/coefficients.bin").copyBytes(), coefficients.copyBytes());
    assert.throws(() => project.resolveResource("dsp.json", "dspResource", "coefficients"),
      error => error.diagnostic?.code === "SDK.UNRESOLVED_RESOURCE");
  } else {
    await assert.rejects(inspection, error => error.diagnostic?.code === check);
  }
  await writeFile(output + suffix, archive.copyBytes());
}
if (process.argv[3]) {
  const snapshotBytes = json(snapshot).copyBytes();
  const verified = await verifyDraftSessionSnapshot(base.copyBytes(), limits, snapshotBytes, 4096);
  const route = inspectScorePerformancePlanRoute(opened.score.original.copyBytes(), 65536, "plan");
  assert.deepEqual(opened.inspectPerformancePlanRoute("plan"), route);
  assert.deepEqual(route.visitSegments, verified.visitSegments);
  assert.equal(route.defaultRealization, "fixed");
  const wrongPart = JSON.parse(Buffer.from(opened.score.original.copyBytes()).toString("utf8"));
  wrongPart.performancePlans[0].visits[0].parts[0].replacesDirectionIds = ["intro-role"];
  assert.throws(() => inspectScorePerformancePlanRoute(json(wrongPart).copyBytes(), 65536, "plan"),
    error => error.diagnostic?.code === "SDK.INVALID_STRUCTURE" && /playingRole replacement/.test(error.message));
  const changed = JSON.parse(Buffer.from(score.copyBytes()).toString("utf8"));
  changed.timeline.sections.find(section => section.id === "intro-early").start -= 1;
  const changedScore = json(changed);
  await assert.rejects(rebindPreparedCandidateSession(score, changedScore, json(snapshot), 4096),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /prepared session plan/.test(error.message));
  const changedPart = JSON.parse(Buffer.from(score.copyBytes()).toString("utf8"));
  changedPart.performancePlans[0].visits[0].parts[0].realization = "silent";
  await assert.rejects(rebindPreparedCandidateSession(score, json(changedPart), json(snapshot), 4096),
    error => error.diagnostic?.code === "SDK.UNSUPPORTED_FORMAT" && /prepared session plan/.test(error.message));
  await writeFile(process.argv[3], prepared.copyBytes());
  await writeFile(process.argv[3] + ".visits.json", JSON.stringify({
    visits: verified.visits, visitSegments: verified.visitSegments, visitParts: route.visitParts,
  }));
}
