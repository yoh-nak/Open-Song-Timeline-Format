import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { ByteSequence } from "../../../sdk/typescript/dist/index.js";
import { SqliteEfficientCheckpointStorage } from "../../../sdk/typescript/storage/sqlite.mjs";

const [step, path] = process.argv.slice(2);
assert.ok(["write", "verify"].includes(step) && path, "Expected write or verify and a SQLite path.");
const limit = 65536;
const namespace = "shared-score";
const source = new URL("../lyric-window/chorus.ostf", import.meta.url);
const score = ByteSequence.capture(await readFile(source), limit);
const store = new SqliteEfficientCheckpointStorage(path, limit);

try {
  const jsReceipt = { state: "saved", revision: "1" };
  if (step === "write") {
    assert.deepEqual(await store.replace(namespace, undefined, score, "save-js"), jsReceipt);
  } else {
    const pythonReceipt = { state: "saved", revision: "2" };
    assert.deepEqual(await store.readSaveReceipt(namespace, "1", await score.identify(), "save-python"), pythonReceipt);
    assert.deepEqual(await store.readSaveReceipt(namespace, undefined, score, "save-js"), jsReceipt);
    assert.deepEqual(await store.replace(namespace, "1", score, "save-python"), pythonReceipt);
    const current = await store.read(namespace);
    assert.equal(current.revision, pythonReceipt.revision);
    assert.deepEqual(current.bytes.copyBytes(), score.copyBytes());
  }
} finally {
  store.close();
}
