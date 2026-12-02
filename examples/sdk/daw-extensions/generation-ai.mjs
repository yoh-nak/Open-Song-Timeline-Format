import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import * as sdk from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const baseline = new URL("../../../reference/ostf-5.4.0/examples/", import.meta.url);
const read = name => readFile(new URL(name, baseline));
const max = 100_000;
const storageMax = 1_000_000;
const limits = { maxArchiveBytes: storageMax, maxExpandedBytes: storageMax, maxMembers: 100 };
const encode = value => Buffer.from(JSON.stringify(value));
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));
const binding = await sdk.inspectGenerationSubmitBinding(await read("11-generation-submit.json"), max, max,
  await read("10-generative-portable-project.ostfp"), limits, "resources/request.json");
const request = {
  requestId: decode(binding.requestBytes).id, scopeId: "approved-score", operation: "generate", payload: binding.original,
};

const store = new SqliteEfficientCheckpointStorage(":memory:", storageMax);
try {
  let serial = 0;
  let requester = "alice";
  let allowCancel = false;
  let forgedReply = false;
  let cancellation;
  const steps = [];
  const nextId = () => `wire-${++serial}`;
  const adapter = sdk.createGenerationExchangeAiAdapter(binding, request.scopeId, max, async bytes => {
    const message = decode(bytes);
    steps.push(message.operation);
    const revision = (await store.read("provider"))?.revision;
    const result = message.operation === "submit"
      ? await sdk.commitGenerationProviderSubmit(store, "provider", revision, "service", requester, binding,
        "resources/request.json", "job-1", nextId(), storageMax, max, limits)
      : await sdk.respondGenerationProviderJob(store, "provider", revision, "service", requester,
        bytes.copyBytes(), nextId(), allowCancel, storageMax, max, limits);
    assert.ok(result.response);
    if (message.operation === "submit") throw new Error("simulated loss after provider commit");
    const reply = decode(result.response);
    if (message.operation === "cancel" && reply.payload.disposition === "requested") cancellation = reply;
    if (forgedReply) {
      reply.inReplyTo = "unrelated-message";
      return sdk.ByteSequence.capture(encode(reply), max);
    }
    return result.response;
  }, nextId, async original => {
    const receipt = await sdk.readGenerationProviderSubmission(store, "provider", "service", requester,
      original.copyBytes(), nextId(), storageMax, max, limits);
    if (receipt && forgedReply) {
      return sdk.ByteSequence.capture(encode({ ...decode(receipt), inReplyTo: "unrelated-submit" }), max);
    }
    return receipt;
  });

  const errorCode = code => error => error.diagnostic?.code === code;
  const altered = binding.original.copyBytes();
  altered[0] ^= 1;
  await assert.rejects(adapter.submit({ ...request, payload: sdk.ByteSequence.capture(altered, max) }),
    errorCode("SDK.STALE_ARTIFACT"));
  assert.deepEqual(steps, []);

  const manager = new sdk.AiConnectionManager();
  const grant = { clientId: "daw", providerId: "mock", endpointId: "local", principalId: "alice",
    scopeId: request.scopeId, operations: ["generate"], maxBytes: max, expiresAtMs: Date.now() + 60_000 };
  const first = manager.connect(grant, adapter);
  const recover = (who, bytes) => sdk.readGenerationProviderSubmission(store, "provider", "service", who,
    bytes, nextId(), storageMax, max, limits);
  assert.equal(await recover("alice", binding.original.copyBytes()), undefined);
  await assert.rejects(manager.submit("daw", first, request), /loss after provider commit/);
  const retainedRevision = (await store.read("provider")).revision;
  manager.disconnect("daw", first);
  const reopened = manager.connect(grant, adapter);
  await assert.rejects(manager.submit("daw", reopened, request), errorCode("SDK.IDEMPOTENCY_CONFLICT"));
  await assert.rejects(manager.cancel("daw", reopened, request.requestId), errorCode("SDK.STALE_ARTIFACT"));
  const changedSubmit = encode({ ...decode(binding.original), messageId: "different-submit" });
  assert.equal(await recover("alice", changedSubmit), undefined);
  requester = "bob";
  await assert.rejects(manager.status("daw", reopened, request.requestId), errorCode("SDK.UNRESOLVED_RESOURCE"));
  requester = "alice";
  forgedReply = true;
  await assert.rejects(manager.status("daw", reopened, request.requestId), errorCode("SDK.STALE_ARTIFACT"));
  forgedReply = false;
  const queued = await manager.status("daw", reopened, request.requestId);
  assert.equal(queued.jobId, "job-1");
  assert.equal((await store.read("provider")).revision, retainedRevision);
  forgedReply = true;
  await assert.rejects(manager.status("daw", reopened, request.requestId), errorCode("SDK.STALE_ARTIFACT"));
  forgedReply = false;
  requester = "bob";
  await assert.rejects(manager.status("daw", reopened, request.requestId), /JOB_UNKNOWN/);
  requester = "alice";
  assert.deepEqual(await manager.status("daw", reopened, request.requestId), queued);
  await assert.rejects(manager.cancel("daw", reopened, request.requestId), /denied cancellation/);
  allowCancel = true;
  const pending = await manager.cancel("daw", reopened, request.requestId);
  assert.equal(pending.state, "queued");
  assert.equal(cancellation.payload.job.cancellationRequested, true);
  const revision = (await store.read("provider")).revision;
  const worker = { protocol: "OSTF-Generation-Exchange", protocolVersion: "1.1.0",
    messageId: nextId(), operation: "jobState",
    payload: { ...cancellation.payload.job, sequence: pending.sequence + 1, state: "cancelled" } };
  const final = await sdk.commitGenerationProviderJobState(store, "provider", revision, "service", "alice",
    queued.jobId, encode(worker), storageMax, max, limits);
  assert.equal(final.state, "saved");
  assert.equal((await manager.status("daw", reopened, request.requestId)).state, "cancelled");
  assert.equal(steps.filter(step => step === "submit").length, 1);
  const stored = await store.read("provider");
  const { ledger } = await sdk.restoreGenerationProviderCheckpoint("service", stored.bytes.copyBytes(),
    storageMax, max, limits);
  ledger.expire(queued.jobId);
  const expired = await sdk.saveGenerationProviderCheckpoint(store, "provider", stored.revision,
    ledger, [], storageMax, max, limits);
  assert.equal(expired.state, "saved");
  assert.equal(await recover("alice", binding.original.copyBytes()), undefined);
  assert.equal((await store.read("provider")).revision, expired.revision);
  console.log("PASS: lost Submit acknowledgement, read-only recovery, requester isolation and cancellation");
} finally {
  store.close();
}
