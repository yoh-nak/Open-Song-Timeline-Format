import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { ByteSequence } from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const [database, key, expectedRevision, source] = process.argv.slice(2);
assert.ok(database && key && expectedRevision && source);
const limit = 1_000_000;
const store = new SqliteEfficientCheckpointStorage(database, limit);
try {
  const artifact = ByteSequence.capture(await readFile(source), limit);
  const result = await store.replace(key, expectedRevision, artifact);
  assert.equal(result.state, "saved");
  process.stdout.write(result.revision);
} finally {
  store.close();
}
