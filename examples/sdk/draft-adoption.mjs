import assert from "node:assert/strict";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import {
  ByteSequence, adoptDraftGenerationCandidate, authorDraftEvidence, authorDraftGenerationOutcome,
  authorDraftGenerationRequest, initializeDraftAdoption, readDraftAdoption,
} from "../../sdk/typescript/dist/index.js";
import { writeStoredOstfp } from "../../sdk/typescript/dist/zip.js";
import { SqliteEfficientCheckpointStorage } from "../../sdk/typescript/storage/sqlite.mjs";

const [directory] = process.argv.slice(2);
if (!directory) throw new Error("Usage: node examples/sdk/draft-adoption.mjs NEW_DIRECTORY");
await mkdir(directory);
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 16 };
const maxDocumentBytes = 4096;
const maxCheckpointBytes = 131072;
const encode = value => Buffer.from(JSON.stringify(value));
const capture = bytes => ByteSequence.capture(bytes, limits.maxExpandedBytes);
const fixture = new URL("../../sdk/fixtures/lite-collapse-cases.json", import.meta.url);
const { core } = JSON.parse(await readFile(fixture, "utf8"));

// Build a controlled pair of trial packages from an authored Score fixture.
async function makePair(score, id) {
  const member = capture(encode(score));
  const manifest = capture(encode({ packageFormat: "OSTFP", packageVersion: "2.0.0-draft.1",
    projectId: "draft-adoption-example", title: "Draft adoption example",
    score: { path: "score.json", format: "OSTF", version: "6.0.0-draft.1", sha256: (await member.identify()).sha256 },
    documents: [], assets: [], bindings: [] }));
  const project = writeStoredOstfp("score.json", capture(Buffer.from("application/vnd.ostf-project+zip")),
    manifest, member, [], limits).copyBytes();
  const context = encode(await authorDraftEvidence(project, limits, { id, kind: "generation-context" }));
  return { project, context };
}

const initialScore = { ...core, version: "6.0.0-draft.1" };
const changedScore = structuredClone(initialScore);
changedScore.tracks[0].clips[0].notes[0].pitch = 62;
const base = await makePair(initialScore, "base");
const output = await makePair(changedScore, "candidate");
const request = encode(await authorDraftGenerationRequest(base.project, limits, base.context, maxDocumentBytes,
  { id: "request", trackId: "lite.melody", startTick: 0, durationTicks: 560, instruction: "Propose pitch 62." }));
const outcome = encode(await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, "outcome"));
for (const [name, bytes] of Object.entries({ "base.ostfp": base.project, "base-context.json": base.context,
  "candidate.ostfp": output.project, "candidate-context.json": output.context, "request.json": request, "outcome.json": outcome })) {
  await writeFile(join(directory, name), bytes, { flag: "wx" });
}

const store = new SqliteEfficientCheckpointStorage(join(directory, "adoption.sqlite"), maxCheckpointBytes);
try {
  const initialized = await initializeDraftAdoption(store, "example", base.project, limits, maxCheckpointBytes);
  assert.equal(initialized.state, "saved");
  const adopt = () => adoptDraftGenerationCandidate(store, "example", maxCheckpointBytes, "choose-candidate",
    base, output, limits, request, outcome, maxDocumentBytes);
  const first = await adopt();
  const replay = await adopt();
  assert.equal(first.state, "adopted");
  assert.equal(first.replayed, false);
  assert.equal(replay.replayed, true);
  const current = await readDraftAdoption(store, "example", maxCheckpointBytes);
  assert.deepEqual(current.project.copyBytes(), output.project);
  console.log(JSON.stringify(replay, null, 2));
} finally {
  store.close();
}
