import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [sdkEntry] = process.argv.slice(2);
const {
  authorDraftGenerationCandidate, authorMigratedGenerationContext, authorMigratedGenerationRequest,
  migrateOstfpToNativeDraft, planOstfpGenerationReissue, restoreDraftMigrationSource,
  verifyDraftGenerationRequest,
} = await import(sdkEntry ? pathToFileURL(resolve(sdkEntry)).href : "../../sdk/typescript/dist/index.js");

const limits = { maxArchiveBytes: 2_000_000, maxExpandedBytes: 2_000_000, maxMembers: 100 };
const maxDocumentBytes = 4096;
const fixture = new URL("../../reference/ostf-5.4.0/examples/12-generation-candidate.ostfp", import.meta.url);
const original = await readFile(fixture);
const archived = await migrateOstfpToNativeDraft(original, limits, { archiveGenerationPath: "generation.json" });
const restored = await restoreDraftMigrationSource(archived.output.copyBytes(), limits, limits);
const source = restored.output.copyBytes();
assert.deepEqual(Buffer.from(source), original);

const plan = await planOstfpGenerationReissue(source, limits, limits);
const historical = plan.candidates.find(candidate => candidate.candidateId === "candidate-structured-transform");
assert.ok(historical?.output);
assert.equal(historical.diagnostic, null);
const fresh = await authorMigratedGenerationContext(source, limits, limits, {
  sourceContextId: historical.output.contextId, contextId: "example-output", maxDocumentBytes,
});
const base = { project: fresh.migration.output.copyBytes(), context: fresh.context.copyBytes() };
const score = JSON.parse(new TextDecoder().decode(fresh.migration.inspection.score.original.copyBytes()));
const track = score.tracks[0];
const clip = track.clips[0];
const note = clip.notes[0];
const issued = await authorMigratedGenerationRequest(
  source, limits, base.project, limits, base.context, maxDocumentBytes,
  { candidateId: historical.candidateId, contextRole: "output", snapshotLimits: limits },
  {
    id: "example-request", trackId: track.id, startTick: clip.start + note.start,
    durationTicks: note.duration, instruction: "Raise the first note by one semitone.",
  },
);
const request = issued.request.copyBytes();
const verified = await verifyDraftGenerationRequest(base.project, limits, base.context, request, maxDocumentBytes);
assert.deepEqual(verified.binding.baseContext.artifact, fresh.contextIdentity);

// Supply a deterministic score edit as the candidate for this example.
note.pitch += 1;
const result = await authorDraftGenerationCandidate(
  base, limits, request, new TextEncoder().encode(JSON.stringify(score)),
  {
    contextId: "example-candidate", outcomeId: "example-outcome", maxDocumentBytes,
    archiveExpressionReports: ["expression.json"],
  },
);
assert.equal(result.verification.changes.length, 1);
console.log(JSON.stringify({
  historicalCandidateId: issued.lineage.historical.candidateId,
  requestIdentity: issued.requestIdentity,
  candidateIdentity: await result.candidate.identify(),
  changedNoteCount: result.verification.changes.length,
  archivedExpressionReportPaths: result.verification.archivedExpressionReportPaths,
}, null, 2));
