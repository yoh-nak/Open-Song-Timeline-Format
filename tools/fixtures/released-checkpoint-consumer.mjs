import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { ByteSequence, inspectOstfp } from "ostf-sdk-development";
import { SqliteEfficientCheckpointStorage } from "ostf-sdk-development/storage/sqlite";

export { ByteSequence, inspectOstfp, SqliteEfficientCheckpointStorage };

export async function saveEdit(store, namespace, original, edited) {
  assert.deepEqual(await store.replace(namespace, undefined, original, "create"), { state: "saved", revision: "1" });
  assert.deepEqual(await store.replace(namespace, "1", edited, "edit"), { state: "saved", revision: "2" });
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const { path, namespace, originalArchive, editedArchive } = JSON.parse(readFileSync(0, "utf8"));
  const limit = 65536;
  const store = new SqliteEfficientCheckpointStorage(path, limit);
  const original = ByteSequence.capture(Buffer.from(originalArchive, "base64"), limit);
  const edited = ByteSequence.capture(Buffer.from(editedArchive, "base64"), limit);
  await saveEdit(store, namespace, original, edited);
  // Commit succeeded. Terminate before sending a reply or closing the SQLite connection.
  process.exit(73);
}
