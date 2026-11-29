import { readFile, writeFile } from "node:fs/promises";
import {
  ByteSequence, attachDraftPackageEvidence, attachDraftSessionSnapshot,
  authorDraftSessionSnapshot, inspectNativeOstfpCandidate, migrateDraftOstfpToCandidate,
} from "../../typescript/dist/index.js";
import { writeStoredOstfp } from "../../typescript/dist/zip.js";

const output = process.argv[2];
if (!output) throw new Error("Pass an output OSTFP path");
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const bytes = (value) => ByteSequence.capture(Buffer.from(value), limits.maxExpandedBytes);
const json = (value) => bytes(JSON.stringify(value));
const { core } = JSON.parse(await readFile(new URL("../../fixtures/lite-collapse-cases.json", import.meta.url)));
const version = "6.0.0-draft.1";
const score = json({
  ...core, version, document: { id: "session-score", revisionId: "r1" },
  performancePlans: [{ id: "plan", mode: "orderedFinite", defaultRealization: "fixed",
    visits: [
      { id: "intro", ordinal: 0, parts: [], sourceRange: { start: 480, duration: 480 } },
      { id: "visit", ordinal: 1, parts: [], sourceRange: { start: 0, duration: 480 } },
    ] }],
});
const base = writeStoredOstfp("score.ostf", bytes("application/vnd.ostf-project+zip"), json({
  packageFormat: "OSTFP", packageVersion: "2.0.0-draft.1", projectId: "session", title: "Session",
  score: { path: "score.ostf", format: "OSTF", version, sha256: (await score.identify()).sha256 },
  documents: [], assets: [], bindings: [],
}), score, [], limits);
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
await inspectNativeOstfpCandidate(candidate.output.copyBytes(), limits);
await writeFile(output, candidate.output.copyBytes());
