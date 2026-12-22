import "../../../examples/sdk/generation-validation/check.mjs";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";
import * as sdk from "../dist/index.js";
import { writeStoredOstfp } from "../dist/zip.js";
import { SqliteEfficientCheckpointStorage } from "../storage/sqlite.mjs";

const root = new URL("../../../reference/ostf-5.4.0/examples/", import.meta.url);
const read = name => readFileSync(new URL(name, root));
const encode = message => Buffer.from(JSON.stringify(message));
const limit = 100_000;
const limits = { maxArchiveBytes: 1_000_000, maxExpandedBytes: 1_000_000, maxMembers: 100 };
const skip = !existsSync(new URL("13-generation-exchange.json", root))
  && "Extract the pinned baseline with tools/bootstrap_baseline.py";

async function fixture() {
  const submit = await sdk.inspectGenerationSubmitBinding(
    read("11-generation-submit.json"), limit, limit, read("10-generative-portable-project.ostfp"),
    limits, "resources/request.json",
  );
  const { scenarios } = JSON.parse(read("13-generation-exchange.json"));
  const messages = scenarios[0].messages;
  const initial = sdk.inspectGenerationSubmission(
    encode(messages.find(message => message.operation === "submission")), limit, submit,
  ).job;
  const states = messages.filter(message => message.operation === "jobState");
  return { submit, scenarios, messages, initial, states };
}

test("Generation Exchange pinned discovery, candidate and sparse history", { skip }, async () => {
  const { submit, scenarios, messages, initial, states } = await fixture();
  const discovery = sdk.inspectGenerationCapabilities(encode(messages[0]), encode(messages[1]), limit);
  const offer = sdk.correlateGenerationOffer(discovery, submit);
  assert.equal(offer.status, "unconfirmed");
  assert.deepEqual(offer.findings.map(finding => finding.pointer), ["/prompt/language"]);
  const publication = encode(messages.find(message => message.operation === "candidate"));
  const candidate = await sdk.inspectGenerationCandidateBinding(
    publication, limit, submit, initial.jobId, read("12-generation-candidate.ostfp"), limits,
  );
  assert.deepEqual(Buffer.from(candidate.original.copyBytes()), publication);
  assert.deepEqual(sdk.validateGenerationCandidate(candidate), []);
  assert.equal(sdk.correlateGenerationCandidate(candidate, initial).status, "awaiting-job-state");
  const terminal = sdk.inspectGenerationJobState(encode(states.at(-1)), limit, submit, initial).current;
  const notice = scenarios.flatMap(scenario => scenario.messages).find(message => message.operation === "diagnostic");
  const client = sdk.inspectGenerationClientJob(submit, [terminal, initial], [candidate], [encode(notice)], limit);
  assert.deepEqual(client.history.snapshots.map(snapshot => snapshot.sequence), [0, 3]);
  assert.equal(client.history.candidates[0].status, "listed");
  assert.equal(client.history.current.state, "succeeded");
  assert.equal(client.diagnostics[0].diagnostics[0].code, "LIMIT_EXCEEDED");
});

test("Generation Exchange refuses a closed snapshot with an unused unbound declaration", { skip }, async () => {
  const parent = await sdk.inspectOstfp(read("10-generative-portable-project.ostfp"), limits);
  const snapshotPath = "contexts/base.ostfp";
  const snapshot = await sdk.inspectOstfp(parent.readMember(snapshotPath).copyBytes(), limits);
  const json = (project, path) => JSON.parse(Buffer.from(project.readMember(path).copyBytes()));
  const wrap = value => sdk.ByteSequence.capture(encode(value), limits.maxExpandedBytes);
  async function repack(project, replacements) {
    const manifest = json(project, "manifest.json");
    const descriptors = [...manifest.documents, ...manifest.assets];
    for (const [path, member] of replacements) {
      const descriptor = descriptors.find(row => row.path === path);
      const identity = await member.identify();
      descriptor.sha256 = identity.sha256;
      if ("sizeBytes" in descriptor) descriptor.sizeBytes = identity.byteLength;
    }
    return writeStoredOstfp(project.scorePath, project.readMember("mimetype"), wrap(manifest), project.score.original,
      descriptors.map(row => [row.path, replacements.get(row.path) ?? project.readMember(row.path)]), limits);
  }
  const dsp = json(snapshot, "dsp.json");
  dsp.resources.push({ ...dsp.resources[0], id: "unused-coefficients" });
  const changedSnapshot = await repack(snapshot, new Map([["dsp.json", wrap(dsp)]]));
  const inspected = await sdk.inspectOstfp(changedSnapshot.copyBytes(), limits);
  assert.deepEqual(inspected.unboundResources.map(row => row.resourceId), ["unused-coefficients"]);
  assert.deepEqual((await sdk.inspectOstfpHostInventory(inspected)).unboundResources, [
    { documentPath: "dsp.json", resourceKind: "dspResource", resourceId: "unused-coefficients" },
  ]);
  assert.ok(inspected.resourceUses.every(row => row.status === "bound"));

  const snapshotIdentity = await changedSnapshot.identify();
  const generation = json(parent, "generation.json");
  const context = generation.contexts.find(row => row.id === generation.activeContextId);
  Object.assign(generation.resources.find(row => row.id === context.projectResourceId), snapshotIdentity);
  const changedParent = await repack(parent, new Map([[snapshotPath, changedSnapshot], ["generation.json", wrap(generation)]]));
  const submit = JSON.parse(read("11-generation-submit.json"));
  Object.assign(submit.payload.requestProject, await changedParent.identify());
  await assert.rejects(sdk.inspectGenerationSubmitBinding(encode(submit), limit, limit, changedParent.copyBytes(),
    limits, "resources/request.json"), error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  await assert.rejects(sdk.authorMigratedGenerationContext(changedParent.copyBytes(), limits, limits, {
    sourceContextId: context.id, contextId: "draft-context", maxDocumentBytes: limit,
  }), error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
});

test("Generation Exchange pinned pending cancellation and historical conflict", { skip }, async () => {
  const { submit, scenarios, messages, initial, states } = await fixture();
  const poll = messages.find(message => message.operation === "statusRequest");
  const running = sdk.inspectGenerationStatusReply(encode(poll), encode(states[0]), limit, submit, initial).current;
  const unlinked = structuredClone(states[0]);
  delete unlinked.inReplyTo;
  const weak = sdk.inspectGenerationStatusReply(encode(poll), encode(unlinked), limit, submit, initial);
  assert.equal(weak.replyBinding, "job-and-cursor");
  assert.equal(weak.current.sequence, running.sequence);
  assert.throws(() => sdk.inspectGenerationStatusReply(encode(poll), encode({...unlinked, inReplyTo: "wrong"}), limit, submit, initial),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const branch = scenarios.find(scenario => scenario.id === "alternative-early-cancellation").messages;
  const pending = sdk.inspectGenerationCancellationReply(encode(branch[0]), encode(branch[1]), limit, submit, running);
  assert.equal(pending.disposition, "requested");
  assert.equal(pending.current.state, "running");
  const terminal = sdk.inspectGenerationJobState(encode(branch[2]), limit, submit, pending.current).current;
  assert.equal(terminal.state, "cancelled");
  assert.equal(sdk.inspectGenerationCancellationReply(
    encode(branch[0]), encode(branch[1]), limit, submit, terminal,
  ).status, "stale");
  const conflict = structuredClone(states[0]);
  conflict.payload.progress = { phaseId: "test", completedUnits: 0, totalUnits: 1, unit: "work" };
  const revised = sdk.inspectGenerationJobState(encode(conflict), limit, submit, initial).current;
  assert.throws(() => sdk.inspectGenerationJobHistory(submit, [terminal, revised, running]),
    error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
});

test("Generation Exchange local ledger replays content and separates requester scope", { skip }, async () => {
  const { submit } = await fixture();
  const ledger = new sdk.GenerationSubmissionLedger("service");
  assert.deepEqual(ledger.register("alice", submit, "job-a"), { disposition: "accepted", jobId: "job-a" });
  const retry = JSON.parse(read("11-generation-submit.json"));
  retry.messageId = "retry";
  retry.payload.requestProject.uri = "alternate.ostfp";
  const binding = await sdk.inspectGenerationSubmitBinding(
    encode(retry), limit, limit, read("10-generative-portable-project.ostfp"), limits, "resources/request.json",
  );
  assert.deepEqual(ledger.register("alice", binding, "unused"), { disposition: "replayed", jobId: "job-a" });
  assert.deepEqual(ledger.register("bob", binding, "job-b"), { disposition: "accepted", jobId: "job-b" });
  const changed = { ...binding, requestIdentity: { ...binding.requestIdentity, sha256: "0".repeat(64) } };
  assert.equal(ledger.register("alice", changed, "unused").code, "IDEMPOTENCY_CONFLICT");
  retry.payload.idempotencyKey = "other-key";
  const other = { ...changed, original: sdk.ByteSequence.capture(encode(retry), limit) };
  assert.equal(ledger.register("alice", other, "unused").code, "REQUEST_ID_CONFLICT");
  const checkpoint = ledger.checkpoint(limit);
  const restored = sdk.GenerationSubmissionLedger.restore("service", checkpoint.copyBytes(), limit);
  assert.equal(restored.register("alice", binding, "unused").jobId, "job-a");
  assert.throws(() => sdk.GenerationSubmissionLedger.restore("other", checkpoint.copyBytes(), limit),
    error => error.diagnostic.code === "SDK.INVALID_STRUCTURE");
  restored.expire("job-a");
  const expired = sdk.GenerationSubmissionLedger.restore("service", restored.checkpoint(limit).copyBytes(), limit);
  assert.equal(expired.register("alice", binding, "unused").code, "IDEMPOTENCY_EXPIRED");
  expired.markStateLost();
  const lost = sdk.GenerationSubmissionLedger.restore("service", expired.checkpoint(limit).copyBytes(), limit);
  assert.equal(lost.register("bob", binding, "unused").code, "SERVICE_STATE_LOST");
});

test("Generation Exchange provider checkpoint advances and cannot roll back or revive an expired job", { skip }, async () => {
  const { submit, messages, initial, states } = await fixture();
  const ledger = new sdk.GenerationSubmissionLedger("service");
  ledger.register("alice", submit, initial.jobId);
  const terminal = sdk.inspectGenerationJobState(encode(states.at(-1)), limit, submit, initial).current;
  const candidate = await sdk.inspectGenerationCandidateBinding(
    encode(messages.find(message => message.operation === "candidate")), limit, submit, initial.jobId,
    read("12-generation-candidate.ostfp"), limits,
  );
  let stored;
  const storage = {
    async read() { return stored; },
    async replace(_key, expected, bytes) {
      if (expected !== stored?.revision) return { state: "conflict" };
      const revision = String(Number(stored?.revision ?? 0) + 1);
      stored = { revision, bytes };
      return { state: "saved", revision };
    },
  };
  const job = history => ({ requester: "alice", requestPath: "resources/request.json", submit, history });
  const save = (revision, jobs, state = ledger) =>
    sdk.saveGenerationProviderCheckpoint(storage, "provider", revision, state, jobs, 1_000_000, limit, limits);
  const queued = job(sdk.inspectGenerationJobHistory(submit, [initial]));
  const done = job(sdk.inspectGenerationJobHistory(submit, [initial, terminal], [candidate]));
  assert.equal((await save(undefined, [queued])).revision, "1");
  const beforeExpiry = ledger.checkpoint(limit);
  ledger.expire(initial.jobId);
  await assert.rejects(save("1", []), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  const live = sdk.GenerationSubmissionLedger.restore("service", beforeExpiry.copyBytes(), limit);
  assert.equal((await save("1", [done], live)).revision, "2");
  await assert.rejects(save("2", [queued], live), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  assert.equal((await save("2", [])).revision, "3");
  await assert.rejects(save("3", [done], live), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  assert.equal((await save("2", [])).state, "conflict");
});

test("Generation Exchange provider Submit acknowledges only confirmed durable writes", { skip }, async () => {
  const { submit } = await fixture();
  let stored, loseAcknowledgement = false, loseWrite = false;
  const storage = {
    async read() { return stored; },
    async replace(_key, expected, bytes) {
      if (expected !== stored?.revision) return { state: "conflict" };
      if (loseWrite) throw new Error("write result unavailable");
      const revision = String(Number(stored?.revision ?? 0) + 1);
      stored = { revision, bytes };
      if (loseAcknowledgement) throw new Error("acknowledgement unavailable");
      return { state: "saved", revision };
    },
  };
  const commit = (revision, jobId, messageId) => sdk.commitGenerationProviderSubmit(
    storage, "provider", revision, "service", "alice", submit, "resources/request.json",
    jobId, messageId, 1_000_000, limit, limits,
  );
  loseWrite = true;
  assert.deepEqual(await commit(undefined, "job", "first-attempt"), { state: "unknown" });
  loseWrite = false;
  loseAcknowledgement = true;
  const accepted = await commit(undefined, "job", "accepted");
  assert.equal(accepted.reconciled, true);
  assert.equal(sdk.inspectGenerationSubmission(accepted.response.copyBytes(), limit, submit).job.jobId, "job");
  assert.deepEqual(await commit(undefined, "never-created", "stale"), { state: "conflict" });
  loseAcknowledgement = false;
  const replay = await commit(accepted.revision, "unused", "replay");
  const response = sdk.inspectGenerationSubmission(replay.response.copyBytes(), limit, submit);
  assert.equal(response.disposition, "replayed");
  assert.equal(response.job.jobId, "job");
});

test("Generation Exchange provider publishes Candidate and Job State together", { skip }, async () => {
  const { submit, messages, initial, states } = await fixture();
  const ledger = new sdk.GenerationSubmissionLedger("service");
  ledger.register("alice", submit, initial.jobId);
  let stored;
  const storage = {
    async read() { return stored; },
    async replace(_key, expected, bytes) {
      if (expected !== stored?.revision) return { state: "conflict" };
      const revision = String(Number(stored?.revision ?? 0) + 1);
      stored = { revision, bytes };
      return { state: "saved", revision };
    },
  };
  const running = sdk.inspectGenerationJobState(encode(states[0]), limit, submit, initial).current;
  await sdk.saveGenerationProviderCheckpoint(storage, "provider", undefined, ledger, [{
    requester: "alice", requestPath: "resources/request.json", submit,
    history: sdk.inspectGenerationJobHistory(submit, [initial, running]),
  }], 1_000_000, limit, limits);
  const notice = messages.find(message => message.operation === "candidate");
  const publish = (revision, requester = "alice", message = notice) => sdk.commitGenerationProviderCandidate(
    storage, "provider", revision, "service", requester, initial.jobId, encode(message),
    read("12-generation-candidate.ostfp"), "published-state", 1_000_000, limit, limits,
  );
  await assert.rejects(publish("1", "bob"), error => error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE");
  const result = await publish("1");
  assert.equal(result.state, "saved");
  const received = sdk.inspectGenerationJobState(result.jobState.copyBytes(), limit, submit, running).current;
  assert.deepEqual(received.candidateIds, [notice.payload.candidate.id]);
  const restored = await sdk.restoreGenerationProviderCheckpoint("service", stored.bytes.copyBytes(), 1_000_000, limit, limits);
  assert.deepEqual(Buffer.from(restored.jobs[0].history.candidates[0].candidate.original.copyBytes()), encode(notice));
  assert.equal((await publish("2")).state, "replayed");
  assert.equal((await publish("1")).state, "conflict");
  const altered = structuredClone(notice);
  altered.payload.publishedAtSequence++;
  await assert.rejects(publish("2", "alice", altered), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
});

test("Generation Exchange provider controls are scoped and cancellation is durable", { skip }, async () => {
  const { submit, messages, initial, states, scenarios } = await fixture();
  const ledger = new sdk.GenerationSubmissionLedger("service");
  ledger.register("alice", submit, initial.jobId);
  let stored;
  const storage = {
    async read() { return stored; },
    async replace(_key, expected, bytes) {
      if (expected !== stored?.revision) return { state: "conflict" };
      const revision = String(Number(stored?.revision ?? 0) + 1);
      stored = { revision, bytes };
      return { state: "saved", revision };
    },
  };
  const running = sdk.inspectGenerationJobState(encode(states[0]), limit, submit, initial).current;
  await sdk.saveGenerationProviderCheckpoint(storage, "provider", undefined, ledger, [{
    requester: "alice", requestPath: "resources/request.json", submit,
    history: sdk.inspectGenerationJobHistory(submit, [initial, running]),
  }], 1_000_000, limit, limits);
  const poll = messages.find(message => message.operation === "statusRequest");
  const branch = scenarios.find(scenario => scenario.id === "alternative-early-cancellation").messages;
  const reply = (revision, request, allowCancel = false, requester = "alice") => sdk.respondGenerationProviderJob(
    storage, "provider", revision, "service", requester, encode(request), "provider-reply", allowCancel,
    1_000_000, limit, limits,
  );
  const payload = result => JSON.parse(new TextDecoder().decode(result.response.copyBytes())).payload;
  assert.equal(payload(await reply("1", poll, false, "bob")).diagnostics[0].code, "JOB_UNKNOWN");
  assert.equal(payload(await reply("1", poll)).sequence, 1);
  const ahead = { ...poll, payload: { ...poll.payload, afterSequence: 2 } };
  assert.equal(payload(await reply("1", ahead)).diagnostics[0].code, "SEQUENCE_CONFLICT");
  assert.equal(payload(await reply("1", branch[0])).disposition, "denied");
  const pending = await reply("1", branch[0], true);
  assert.equal(pending.state, "saved");
  assert.equal(payload(pending).job.cancellationRequested, true);
  const repeat = await reply(pending.revision, branch[0], true);
  assert.equal(repeat.state, "replied");
  assert.equal(payload(repeat).job.sequence, payload(pending).job.sequence);
  assert.equal((await reply("1", branch[0], true)).state, "conflict");
});

test("Generation Exchange provider worker transitions preserve cancellation and published IDs", { skip }, async () => {
  const { submit, initial, states } = await fixture();
  const storage = new SqliteEfficientCheckpointStorage(":memory:", 1_000_000);
  try {
    const accepted = await sdk.commitGenerationProviderSubmit(
      storage, "provider", undefined, "service", "alice", submit, "resources/request.json",
      initial.jobId, "accepted", 1_000_000, limit, limits,
    );
    const commit = (revision, state) => sdk.commitGenerationProviderJobState(
      storage, "provider", revision, "service", "alice", initial.jobId, encode(state), 1_000_000, limit, limits,
    );
    const running = await commit(accepted.revision, states[0]);
    assert.equal(running.state, "saved");
    assert.equal((await commit(running.revision, states[0])).state, "replayed");
    const unchanged = structuredClone(states[0]);
    unchanged.payload.sequence++;
    await assert.rejects(commit(running.revision, unchanged), error => error.diagnostic.code === "SDK.INVALID_STRUCTURE");
    const forged = structuredClone(unchanged);
    forged.payload.cancellationRequested = true;
    await assert.rejects(commit(running.revision, forged), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
    forged.payload.cancellationRequested = false;
    forged.payload.candidateIds = ["invented"];
    await assert.rejects(commit(running.revision, forged), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
    const failed = { ...unchanged, payload: { ...unchanged.payload, state: "failed",
      diagnostics: [{ code: "INTERNAL_ERROR", severity: "error" }] } };
    const terminal = await commit(running.revision, failed);
    assert.equal(terminal.state, "saved");
    assert.deepEqual(Buffer.from(terminal.jobState.copyBytes()), encode(failed));
    const restarted = { ...states[0], payload: { ...states[0].payload, sequence: 3 } };
    await assert.rejects(commit(terminal.revision, restarted), error => error.diagnostic.code === "SDK.STALE_ARTIFACT");
  } finally {
    storage.close();
  }
});
