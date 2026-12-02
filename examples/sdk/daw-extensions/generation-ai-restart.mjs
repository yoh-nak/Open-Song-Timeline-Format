import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtemp, readFile, rm, rmdir } from "node:fs/promises";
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
    const transport = sdk.createGenerationExchangeAiAdapter(binding, request.scopeId, maxMessage, async bytes => {
      if (decode(bytes).operation === "submit") {
        submits++;
        assert.equal(mode, "send");
        assert.ok(await store.read("attempt"), "Journal must be written before provider submission");
        const committed = await sdk.commitGenerationProviderSubmit(store, "provider", undefined, "service", "alice",
          binding, "resources/request.json", "job-1", nextId(), maxStore, maxMessage, limits);
        assert.ok(committed.response);
        throw new Error("Lost acknowledgement");
      }
      const revision = (await store.read("provider")).revision;
      const reply = await sdk.respondGenerationProviderJob(store, "provider", revision, "service", "alice",
        bytes.copyBytes(), nextId(), false, maxStore, maxMessage, limits);
      return reply.response;
    }, nextId, original => sdk.readGenerationProviderSubmission(store, "provider", "service", "alice",
      original.copyBytes(), nextId(), maxStore, maxMessage, limits));
    const reserve = async attempt => (await store.replace("attempt", undefined, encode(attempt))).state === "saved";
    const manager = new sdk.AiConnectionManager();
    const connection = manager.connect(grant, transport);
    const code = value => error => error.diagnostic?.code === value;
    if (mode === "send") {
      await assert.rejects(manager.submit("daw", connection, request, reserve), /Lost acknowledgement/);
      assert.equal(submits, 1);
    } else {
      const stored = await store.read("attempt");
      const attempt = decode(stored.bytes);
      assert.deepEqual(Object.keys(attempt).sort(), [
        "clientId", "endpointId", "operation", "payloadIdentity", "principalId", "providerId", "requestId", "scopeId", "version",
      ]);
      const providerBefore = (await store.read("provider")).revision;
      const wrong = manager.connect({ ...grant, principalId: "bob" }, transport);
      await assert.rejects(manager.resume("daw", wrong, request, attempt), code("SDK.STALE_ARTIFACT"));
      await assert.rejects(manager.resume("daw", connection, { ...request, payload: encode("changed") }, attempt),
        code("SDK.STALE_ARTIFACT"));
      const duplicate = new sdk.AiConnectionManager();
      const duplicateConnection = duplicate.connect(grant, transport);
      await assert.rejects(duplicate.submit("daw", duplicateConnection, request, reserve), code("SDK.IDEMPOTENCY_CONFLICT"));
      const recovered = await manager.resume("daw", connection, request, attempt);
      assert.equal(recovered.jobId, "job-1");
      assert.deepEqual(await manager.status("daw", connection, request.requestId), recovered);
      assert.equal((await store.read("provider")).revision, providerBefore);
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
    console.log("PASS: two client processes, journal before Submit, restart recovery without a second Submit");
  } finally {
    for (const name of ["state.sqlite", "state.sqlite-wal", "state.sqlite-shm"]) {
      await rm(join(folder, name), { force: true });
    }
    await rmdir(folder);
  }
}
