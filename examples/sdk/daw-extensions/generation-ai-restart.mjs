import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { randomUUID } from "node:crypto";
import { mkdtemp, readFile, rm, rmdir } from "node:fs/promises";
import { createServer } from "node:http";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import * as sdk from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const maxMessage = 100_000;
const maxStore = 1_000_000;
const limits = { maxArchiveBytes: maxStore, maxExpandedBytes: maxStore, maxMembers: 100 };
const baseline = new URL("../../../reference/ostf-5.4.0/examples/", import.meta.url);
const read = name => readFile(new URL(name, baseline));
const encode = value => sdk.ByteSequence.capture(Buffer.from(JSON.stringify(value)), maxMessage);
const decode = bytes => JSON.parse(Buffer.from(bytes.copyBytes()));

async function withGenerationServer(store, nextId, exercise) {
  const grants = new Map();
  const scope = "/providers/mock/scopes/approved-score";
  const route = scope + "/recovery";
  const controlRoute = scope + "/control";
  const issue = (requester, { expiresAt = Date.now() + 60_000, canCancel = false } = {}) => {
    const token = randomUUID();
    grants.set(token, { requester, expiresAt, canCancel });
    return token;
  };
  let pauseRead;
  let pauseWrite;
  let dropCancelReply = false;
  const server = createServer(async (incoming, outgoing) => {
    const send = (status, body) => outgoing.writeHead(status, {
      "Cache-Control": "no-store",
      "Content-Type": "application/json",
    }).end(body);
    const token = /^Bearer ([\w-]+)$/.exec(incoming.headers.authorization ?? "")?.[1];
    const grant = grants.get(token);
    const authorized = () => grant !== undefined && grants.get(token) === grant && Date.now() < grant.expiresAt;
    if (!authorized()) return send(401);
    if (incoming.method !== "POST" || ![route, controlRoute].includes(incoming.url)) return send(403);
    let size = 0;
    const chunks = [];
    try {
      for await (const chunk of incoming.iterator({ destroyOnReturn: false })) {
        size += chunk.length;
        if (size > maxMessage) return send(413);
        chunks.push(chunk);
      }
      const message = Buffer.concat(chunks, size);
      const guardedStore = {
        async read(key) {
          if (pauseRead) await pauseRead();
          return store.read(key);
        },
        async replace(key, revision, bytes) {
          if (pauseWrite) await pauseWrite();
          if (!authorized()) return { state: "conflict" };
          // The reference SQLite compare-and-write runs synchronously on this event loop.
          return store.replace(key, revision, bytes);
        },
      };
      let receipt;
      if (incoming.url === route) {
        receipt = await sdk.readGenerationProviderSubmission(guardedStore, "provider", "service",
          grant.requester, message, nextId(), maxStore, maxMessage, limits, authorized);
      } else {
        const operation = JSON.parse(message)?.operation;
        if (!["statusRequest", "cancel"].includes(operation)) return send(400);
        if (operation === "cancel" && !grant.canCancel) return send(403);
        if (!authorized()) return send(401);
        const checkpoint = await store.read("provider");
        if (!checkpoint) return send(404);
        const result = await sdk.respondGenerationProviderJob(guardedStore, "provider", checkpoint.revision,
          "service", grant.requester, message, nextId(), grant.canCancel, maxStore, maxMessage, limits);
        if (!authorized()) return send(401);
        if (result.state === "conflict") return send(409);
        if (result.state === "unknown") return send(503);
        if (operation === "cancel" && result.state === "saved" && dropCancelReply) {
          dropCancelReply = false;
          outgoing.destroy();
          return;
        }
        receipt = result.response;
      }
      // Check again at the transport handoff, before sending any receipt bytes.
      if (!authorized()) return send(401);
      send(receipt ? 200 : 404, receipt?.copyBytes());
    } catch (error) {
      if (!authorized()) return send(401);
      if (error instanceof SyntaxError ||
          ["SDK.INVALID_ARGUMENT", "SDK.INVALID_STRUCTURE"].includes(error.diagnostic?.code)) return send(400);
      send(500);
    }
  });
  await new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(0, "127.0.0.1", resolve);
  });
  try {
    const origin = `http://127.0.0.1:${server.address().port}`;
    const lookup = (token, bytes, path = route) => fetch(origin + path, {
      method: "POST", headers: token ? { Authorization: `Bearer ${token}` } : {}, body: bytes,
    });
    await exercise({ issue, revoke: token => grants.delete(token), lookup,
      control: (token, bytes) => lookup(token, bytes, controlRoute),
      dropNextCancelReply: () => { dropCancelReply = true; },
      pauseReads: fn => { pauseRead = fn; }, pauseWrites: fn => { pauseWrite = fn; } });
  } finally {
    await new Promise(resolve => server.close(resolve));
  }
}

async function run(mode, path) {
  const store = new SqliteEfficientCheckpointStorage(path, maxStore);
  try {
    const binding = await sdk.inspectGenerationSubmitBinding(await read("11-generation-submit.json"),
      maxMessage, maxMessage, await read("10-generative-portable-project.ostfp"), limits, "resources/request.json");
    const request = { requestId: decode(binding.requestBytes).id, scopeId: "approved-score",
      operation: "generate", payload: binding.original };
    const grant = { clientId: "daw", providerId: "mock", endpointId: "local", principalId: "alice",
      scopeId: request.scopeId, operations: ["generate"], maxBytes: maxMessage, expiresAtMs: Date.now() + 60_000 };
    let serial = 0;
    const nextId = () => `${mode}-${++serial}`;
    let submits = 0;
    const send = async bytes => {
      assert.equal(decode(bytes).operation, "submit");
      assert.equal(mode, "send");
      submits++;
      assert.ok(await store.read("attempt"), "Journal must be written before provider submission");
      const committed = await sdk.commitGenerationProviderSubmit(store, "provider", undefined, "service", "alice",
        binding, "resources/request.json", "job-1", nextId(), maxStore, maxMessage, limits);
      assert.ok(committed.response);
      throw new Error("Lost acknowledgement");
    };
    const reserve = async attempt => (await store.replace("attempt", undefined, encode(attempt))).state === "saved";
    const manager = new sdk.AiConnectionManager();
    const code = value => error => error.diagnostic?.code === value;
    if (mode === "send") {
      const connection = manager.connect(grant,
        sdk.createGenerationExchangeAiAdapter(binding, request.scopeId, maxMessage, send, nextId));
      await assert.rejects(manager.submit("daw", connection, request, reserve), /Lost acknowledgement/);
      assert.equal(submits, 1);
    } else {
      const stored = await store.read("attempt");
      const attempt = decode(stored.bytes);
      assert.deepEqual(Object.keys(attempt).sort(), [
        "clientId", "endpointId", "operation", "payloadIdentity", "principalId", "providerId", "requestId", "scopeId", "version",
      ]);
      const providerBefore = (await store.read("provider")).revision;
      let checks = 0;
      await assert.rejects(sdk.readGenerationProviderSubmission(store, "provider", "service", "alice",
        binding.original.copyBytes(), nextId(), maxStore, maxMessage, limits, async () => ++checks === 1),
      code("SDK.STALE_ARTIFACT"));
      assert.equal(checks, 2);
      await withGenerationServer(store, nextId, async ({
        issue, revoke, lookup, control, pauseReads, pauseWrites, dropNextCancelReply,
      }) => {
        const bytes = binding.original.copyBytes();
        const old = issue("alice");
        const bob = issue("bob");
        const expired = issue("alice", { expiresAt: Date.now() - 1 });
        revoke(old);
        const fresh = issue("alice", { canCancel: true });
        assert.equal((await lookup(undefined, bytes)).status, 401);
        assert.equal((await lookup(old, bytes)).status, 401);
        assert.equal((await lookup(expired, bytes)).status, 401);
        assert.equal((await lookup(fresh, bytes, "/providers/other/scopes/approved-score/recovery")).status, 403);
        assert.equal((await lookup(fresh, bytes, "/providers/mock/scopes/other-score/recovery")).status, 403);
        assert.equal((await lookup(bob, bytes)).status, 404);
        assert.equal((await lookup(fresh, Buffer.concat([bytes, Buffer.from("\n")]))).status, 404);
        assert.equal((await lookup(fresh, Buffer.alloc(maxMessage + 1))).status, 413);

        const inflight = issue("alice");
        const entered = Promise.withResolvers();
        const proceed = Promise.withResolvers();
        pauseReads(async () => { entered.resolve(); await proceed.promise; });
        const pending = lookup(inflight, bytes);
        await Promise.race([entered.promise, pending.then(response => assert.fail(`Read did not pause: ${response.status}`))]);
        revoke(inflight);
        proceed.resolve();
        const rejected = await pending;
        assert.equal(rejected.status, 401);
        assert.equal(await rejected.text(), "");
        pauseReads(undefined);

        const receive = async reply => {
          assert.equal(reply.status, 200);
          return sdk.ByteSequence.capture(new Uint8Array(await reply.arrayBuffer()), maxMessage);
        };
        let activeToken = fresh;
        let cancelCalls = 0;
        const transport = sdk.createGenerationExchangeAiAdapter(binding, request.scopeId, maxMessage,
          async message => {
            const { operation } = decode(message);
            assert.notEqual(operation, "submit");
            if (operation === "cancel") cancelCalls++;
            return receive(await control(activeToken, message.copyBytes()));
          }, nextId, async original => {
            const reply = await lookup(activeToken, original.copyBytes());
            return reply.status === 404 ? undefined : receive(reply);
          });
        const connection = manager.connect(grant, transport);
        const wrong = manager.connect({ ...grant, principalId: "bob" }, transport);
        await assert.rejects(manager.resume("daw", wrong, request, attempt), code("SDK.STALE_ARTIFACT"));
        await assert.rejects(manager.resume("daw", connection, { ...request, payload: encode("changed") }, attempt),
          code("SDK.STALE_ARTIFACT"));
        const duplicate = new sdk.AiConnectionManager();
        const duplicateConnection = duplicate.connect(grant, transport);
        await assert.rejects(duplicate.submit("daw", duplicateConnection, request, reserve), code("SDK.IDEMPOTENCY_CONFLICT"));
        const recovered = await manager.resume("daw", connection, request, attempt);
        assert.equal(recovered.jobId, "job-1");
        assert.equal(recovered.cancellationRequested, false);
        assert.deepEqual(await manager.status("daw", connection, request.requestId), recovered);
        assert.equal((await store.read("provider")).revision, providerBefore);

        const acceptance = decode(await receive(await lookup(fresh, bytes)));
        const job = acceptance.payload.job;
        const envelope = {
          protocol: "OSTF-Generation-Exchange", protocolVersion: "1.1.0",
          messageId: nextId(), operation: "cancel",
          payload: { jobId: job.jobId, requestSha256: job.requestSha256 },
        };
        const cancellation = encode(envelope).copyBytes();
        assert.equal((await control(old, cancellation)).status, 401);
        assert.equal((await control(issue("alice"), cancellation)).status, 403);
        assert.equal((await lookup(fresh, cancellation, "/providers/mock/scopes/other-score/control")).status, 403);
        const foreign = await receive(await control(issue("bob", { canCancel: true }), cancellation));
        assert.equal(decode(foreign).payload.diagnostics[0].code, "JOB_UNKNOWN");

        const writeToken = issue("alice", { canCancel: true });
        const writing = Promise.withResolvers();
        const finishWrite = Promise.withResolvers();
        pauseWrites(async () => { writing.resolve(); await finishWrite.promise; });
        const inFlightCancel = control(writeToken, cancellation);
        await Promise.race([writing.promise, inFlightCancel.then(response =>
          assert.fail(`Cancellation write did not pause: ${response.status}`))]);
        revoke(writeToken);
        finishWrite.resolve();
        const denied = await inFlightCancel;
        assert.equal(denied.status, 401);
        assert.equal(await denied.text(), "");
        pauseWrites(undefined);
        assert.equal((await store.read("provider")).revision, providerBefore);

        dropNextCancelReply();
        await assert.rejects(manager.cancel("daw", connection, request.requestId),
          error => error.cause?.code === "UND_ERR_SOCKET");
        const checkpoint = await store.read("provider");
        assert.notEqual(checkpoint.revision, providerBefore);
        manager.disconnect("daw", connection);
        revoke(fresh);
        activeToken = issue("alice"); // Status permission suffices for recovery.
        const renewed = manager.connect(grant, transport);
        const requested = await manager.status("daw", renewed, request.requestId);
        assert.equal(requested.cancellationRequested, true);
        assert.equal(requested.state, recovered.state);
        assert.equal(requested.sequence, recovered.sequence + 1);
        assert.equal(cancelCalls, 1);
        assert.equal((await store.read("provider")).revision, checkpoint.revision);
        const terminal = encode({
          ...envelope, operation: "jobState", messageId: nextId(),
          payload: { ...job, state: "cancelled", sequence: requested.sequence + 1, cancellationRequested: true },
        });
        const worker = await sdk.commitGenerationProviderJobState(store, "provider", checkpoint.revision, "service",
          "alice", recovered.jobId, terminal.copyBytes(), maxStore, maxMessage, limits);
        assert.equal(worker.state, "saved");
        assert.equal((await manager.status("daw", renewed, request.requestId)).state, "cancelled");
      });
      assert.equal((await store.read("attempt")).revision, stored.revision);
      assert.equal(submits, 0);
    }
  } finally {
    store.close();
  }
}

const [mode, path] = process.argv.slice(2);
if (mode) {
  await run(mode, path);
} else {
  const folder = await mkdtemp(join(tmpdir(), "ostf-ai-restart-"));
  const database = join(folder, "state.sqlite");
  try {
    for (const phase of ["send", "resume"]) {
      const child = spawnSync(process.execPath, [fileURLToPath(import.meta.url), phase, database], { stdio: "inherit" });
      assert.equal(child.status, 0);
    }
    console.log("PASS: authenticated HTTP recovery, revocation, lost cancellation reply and read-only recovery of acceptance");
  } finally {
    for (const name of ["state.sqlite", "state.sqlite-wal", "state.sqlite-shm"]) {
      await rm(join(folder, name), { force: true });
    }
    await rmdir(folder);
  }
}
