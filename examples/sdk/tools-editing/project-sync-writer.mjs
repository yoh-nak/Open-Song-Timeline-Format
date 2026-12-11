import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { sdkModule } from "./reference-sdk.mjs";

const { ByteSequence, SdkError } = await import(sdkModule("index.js"));
const { SqliteEfficientCheckpointStorage } = await import(sdkModule("../storage/sqlite.mjs"));

const [database, key, expectedRevision, source, operationId] = process.argv.slice(2);
assert.ok(database && key && expectedRevision && source);
const limit = 1_000_000;
const store = new SqliteEfficientCheckpointStorage(database, limit);
try {
  const artifact = ByteSequence.capture(await readFile(source), limit);
  if (operationId) {
    process.stdout.write("ready\n");
    for await (const _chunk of process.stdin) { /* Wait for the parent to close the gate. */ }
  }
  const result = await store.replace(key, expectedRevision, artifact, operationId);
  assert.equal(result.state, "saved");
  process.stdout.write(operationId ? JSON.stringify(result) : result.revision);
} catch (error) {
  if (!operationId || !(error instanceof SdkError) || error.diagnostic.code !== "SDK.IDEMPOTENCY_CONFLICT") throw error;
  process.stdout.write(JSON.stringify({ code: error.diagnostic.code }));
} finally {
  store.close();
}
