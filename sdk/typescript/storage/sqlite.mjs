import { DatabaseSync } from "node:sqlite";
import { ByteSequence, SdkError } from "../dist/index.js";

export class SqliteEfficientCheckpointStorage {
  #database;
  #maxBytes;

  constructor(path, maxBytes) {
    if (!Number.isSafeInteger(maxBytes) || maxBytes < 0) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative checkpoint byte limit.");
    }
    this.#maxBytes = maxBytes;
    this.#database = new DatabaseSync(path);
    try {
      this.#database.exec("PRAGMA synchronous = FULL; PRAGMA busy_timeout = 5000;");
      this.#database.exec(`CREATE TABLE IF NOT EXISTS ostf_checkpoints (
        namespace TEXT PRIMARY KEY NOT NULL,
        revision INTEGER NOT NULL CHECK (typeof(revision) = 'integer' AND revision > 0),
        data BLOB NOT NULL
      )`);
    } catch (error) {
      this.#database.close();
      throw error;
    }
  }

  close() {
    this.#database.close();
  }

  async read(namespace) {
    const row = this.#database.prepare(`SELECT CAST(revision AS TEXT) AS revision,
      CASE WHEN length(data) <= ? THEN data END AS data FROM ostf_checkpoints WHERE namespace = ?`)
      .get(this.#maxBytes, namespace);
    if (row === undefined) return undefined;
    if (row.data === null) throw new SdkError("SDK.RESOURCE_LIMIT", "Stored checkpoint exceeds the byte limit.");
    return { revision: row.revision, bytes: ByteSequence.capture(row.data, this.#maxBytes) };
  }

  async replace(namespace, expectedRevision, data) {
    if (data.byteLength > this.#maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds the byte limit.");
    const bytes = data.copyBytes();
    const row = expectedRevision === undefined
      ? this.#database.prepare(`INSERT INTO ostf_checkpoints(namespace, revision, data) VALUES (?, 1, ?)
          ON CONFLICT(namespace) DO NOTHING RETURNING CAST(revision AS TEXT) AS revision`).get(namespace, bytes)
      : this.#database.prepare(`UPDATE ostf_checkpoints SET revision = revision + 1, data = ?
          WHERE namespace = ? AND CAST(revision AS TEXT) = ?
          RETURNING CAST(revision AS TEXT) AS revision`).get(bytes, namespace, expectedRevision);
    return row === undefined ? { state: "conflict" } : { state: "saved", revision: row.revision };
  }
}
