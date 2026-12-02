import assert from "node:assert/strict";
import { AiConnectionManager, ByteSequence } from "../../../sdk/typescript/dist/index.js";

const manager = new AiConnectionManager();
const grant = {
  clientId: "vocal-plugin", providerId: "mock-provider", endpointId: "local",
  principalId: "listener", scopeId: "song/chorus/bass", operations: ["arrange"],
  maxBytes: 50, expiresAtMs: Date.now() + 60_000,
};
const bytes = value => ByteSequence.capture(new TextEncoder().encode(value), 200);
const request = { requestId: "chorus-1", scopeId: grant.scopeId, operation: "arrange", payload: bytes("bass notes only") };
let release;
const submitted = [];
let sequence = 1;
let state = "running";
let jobId = "job-1";
let cancellationRequested;
const result = requestId => ({ requestId, jobId, sequence, state,
  ...(cancellationRequested !== undefined && { cancellationRequested }),
});
const adapter = {
  submit: approved => {
    submitted.push(approved);
    return new Promise(resolve => { release = resolve; });
  },
  status: async (id, knownId) => {
    assert.equal(id, request.requestId);
    assert.ok(knownId === undefined || knownId === "job-1");
    return result(id);
  },
  cancel: async id => result(id),
};
const first = manager.connect(grant, adapter);
const peer = manager.connect({ ...grant, clientId: "effect-plugin" }, adapter);
const errorCode = code => error => error.diagnostic?.code === code;
await assert.rejects(manager.submit(grant.clientId, first, { ...request, scopeId: "entire-song" }),
  errorCode("SDK.INVALID_ARGUMENT"));
await assert.rejects(manager.submit(grant.clientId, first, { ...request, payload: bytes("x".repeat(51)) }),
  errorCode("SDK.RESOURCE_LIMIT"));
assert.equal(submitted.length, 0);

const pending = manager.submit(grant.clientId, first, { ...request, privateMetadata: "must not be forwarded" });
assert.deepEqual(Object.keys(submitted[0]).sort(), ["operation", "payload", "requestId", "scopeId"]);
await assert.rejects(manager.status("effect-plugin", peer, request.requestId), errorCode("SDK.STALE_ARTIFACT"));
assert.throws(() => manager.disconnect("effect-plugin", first), errorCode("SDK.STALE_ARTIFACT"));
manager.disconnect(grant.clientId, first);
release(result(request.requestId));
await assert.rejects(pending, errorCode("SDK.STALE_ARTIFACT"));

const second = manager.connect(grant, adapter);
assert.notEqual(second, first);
await assert.rejects(manager.submit(grant.clientId, second, request), errorCode("SDK.IDEMPOTENCY_CONFLICT"));
const wrongRoute = manager.connect({ ...grant, providerId: "different-provider" }, adapter);
await assert.rejects(manager.status(grant.clientId, wrongRoute, request.requestId), errorCode("SDK.STALE_ARTIFACT"));
const noLookup = manager.connect(grant, { submit: adapter.submit });
await assert.rejects(manager.status(grant.clientId, noLookup, request.requestId), errorCode("SDK.UNSUPPORTED_FORMAT"));
const status = () => manager.status(grant.clientId, second, request.requestId);
const legacy = await status();
assert.equal(legacy.state, "running");
assert.equal(Object.hasOwn(legacy, "cancellationRequested"), false);
jobId = "foreign-job";
await assert.rejects(manager.status(grant.clientId, second, request.requestId), errorCode("SDK.STALE_ARTIFACT"));
jobId = "job-1";
assert.equal((await manager.cancel(grant.clientId, second, request.requestId)).state, "running");
cancellationRequested = "true";
await assert.rejects(status(), errorCode("SDK.INVALID_STRUCTURE"));
cancellationRequested = false;
assert.equal((await status()).cancellationRequested, false);
cancellationRequested = true;
await assert.rejects(status(), errorCode("SDK.STALE_ARTIFACT"));
sequence++;
assert.equal((await status()).cancellationRequested, true);
cancellationRequested = undefined;
assert.equal((await status()).cancellationRequested, true);
sequence++;
cancellationRequested = false;
await assert.rejects(status(), errorCode("SDK.STALE_ARTIFACT"));
cancellationRequested = true;
sequence++;
state = "cancelled";
assert.equal((await manager.status(grant.clientId, second, request.requestId)).state, "cancelled");
sequence++;
state = "running";
await assert.rejects(manager.status(grant.clientId, second, request.requestId), errorCode("SDK.STALE_ARTIFACT"));
assert.equal(submitted.length, 1);
console.log("PASS: AI scope, caller isolation, disconnect, reconnect and cancellation confirmation");
