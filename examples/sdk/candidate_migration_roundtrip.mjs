import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [input, sdkEntry] = process.argv.slice(2);
if (!input || process.argv.length > 4) {
  console.error("Usage: node examples/sdk/candidate_migration_roundtrip.mjs BASELINE.ostfp [SDK_ENTRY]");
  process.exit(2);
}
const {
  migrateOstfpToNativeDraft, migrateDraftOstfpToCandidate, replaceCandidateScoreTitle,
  projectCandidateOstfpToBaseline, restoreCandidateMigrationSource,
} = await import(sdkEntry ? pathToFileURL(resolve(sdkEntry)).href : "../../sdk/typescript/dist/index.js");
const limits = { maxArchiveBytes: 16 * 1024 * 1024, maxExpandedBytes: 32 * 1024 * 1024, maxMembers: 512 };
const source = await readFile(input);
const draft = await migrateOstfpToNativeDraft(source, limits);
const candidate = await migrateDraftOstfpToCandidate(draft.output.copyBytes(), limits);
const title = "Candidate round-trip example";
const edited = await replaceCandidateScoreTitle(candidate.output.copyBytes(), limits, title);
const projected = await projectCandidateOstfpToBaseline(edited.output.copyBytes(), limits);
const restored = await restoreCandidateMigrationSource(edited.output.copyBytes(), limits, limits);

assert.equal(projected.inspection.score.version, "5.4.0");
assert.equal(projected.inspection.score.title, title);
assert.deepEqual(Buffer.from(restored.output.copyBytes()), source);
console.log(JSON.stringify({
  candidate: candidate.outputIdentity,
  projection: { identity: projected.outputIdentity, title: projected.inspection.score.title,
    omittedHistoryIds: projected.omittedHistoryIds },
  restoration: { identity: restored.outputIdentity, historyId: restored.historyId },
}, null, 2));
