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
      this.#database.exec(`CREATE TABLE IF NOT EXISTS ostf_checkpoint_receipts (
        namespace TEXT NOT NULL,
        operation_id TEXT NOT NULL,
        expected_revision TEXT,
        revision TEXT NOT NULL,
        sha256 TEXT NOT NULL,
        byte_length INTEGER NOT NULL,
        PRIMARY KEY (namespace, operation_id)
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

  /**
   * Save by revision. An optional operation ID records a durable receipt in the same transaction.
   * @param {string} namespace
   * @param {string | undefined} expectedRevision
   * @param {ByteSequence} data
   * @param {string} [operationId]
   */
  async replace(namespace, expectedRevision, data, operationId) {
    if (data.byteLength > this.#maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds the byte limit.");
    if (operationId === undefined) return this.#replace(namespace, expectedRevision, data.copyBytes());
    const identity = await this.#saveIdentity(namespace, expectedRevision, data, operationId);
    const bytes = data.copyBytes();
    this.#database.exec("BEGIN IMMEDIATE");
    try {
      const receipt = this.#receipt(namespace, expectedRevision, operationId, identity);
      const result = receipt ?? this.#replace(namespace, expectedRevision, bytes);
      if (!receipt && result.state === "saved") {
        this.#database.prepare(`INSERT INTO ostf_checkpoint_receipts
          (namespace, operation_id, expected_revision, revision, sha256, byte_length) VALUES (?, ?, ?, ?, ?, ?)`)
          .run(namespace, operationId, expectedRevision ?? null, result.revision, identity.sha256, identity.byteLength);
        if (this.#receipt(namespace, expectedRevision, operationId, identity)?.revision !== result.revision) {
          throw new SdkError("SDK.INVALID_STRUCTURE", "Checkpoint receipt does not match the saved revision.");
        }
      }
      this.#database.exec("COMMIT");
      return result;
    } catch (error) {
      try {
        this.#database.exec("ROLLBACK");
      } catch {
        // Preserve the original failure if SQLite already ended the transaction.
      }
      throw error;
    }
  }

  /**
   * Read an original save receipt by proposed bytes or their retained exact identity.
   * @param {string} namespace
   * @param {string | undefined} expectedRevision
   * @param {ByteSequence | import("../dist/index.js").ArtifactIdentity} data
   * @param {string} operationId
   */
  async readSaveReceipt(namespace, expectedRevision, data, operationId) {
    const identity = await this.#saveIdentity(namespace, expectedRevision, data, operationId);
    return this.#receipt(namespace, expectedRevision, operationId, identity);
  }

  async #saveIdentity(namespace, expectedRevision, data, operationId) {
    if (typeof namespace !== "string" || !namespace || typeof operationId !== "string" || !operationId ||
        (expectedRevision !== undefined && (typeof expectedRevision !== "string" || !expectedRevision))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a namespace, operation ID and valid optional revision.");
    }
    const byteLength = data?.byteLength;
    if (!Number.isSafeInteger(byteLength) || byteLength < 0) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected the original byte length.");
    }
    if (byteLength > this.#maxBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds the byte limit.");
    if (data instanceof ByteSequence) return data.identify();
    const sha256 = data?.sha256;
    if (typeof sha256 !== "string" || sha256.length !== 64 || /[^a-f0-9]/u.test(sha256)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an exact SHA-256 identity.");
    }
    return { sha256, byteLength };
  }

  #receipt(namespace, expectedRevision, operationId, identity) {
    const row = this.#database.prepare(`SELECT expected_revision, revision, sha256, byte_length
      FROM ostf_checkpoint_receipts WHERE namespace = ? AND operation_id = ?`).get(namespace, operationId);
    if (row === undefined) return undefined;
    if (row.expected_revision !== (expectedRevision ?? null) || row.sha256 !== identity.sha256 ||
        row.byte_length !== identity.byteLength) {
      throw new SdkError("SDK.IDEMPOTENCY_CONFLICT", "Operation ID belongs to a different checkpoint save.");
    }
    return { state: "saved", revision: row.revision };
  }

  #replace(namespace, expectedRevision, bytes) {
    const row = expectedRevision === undefined
      ? this.#database.prepare(`INSERT INTO ostf_checkpoints(namespace, revision, data) VALUES (?, 1, ?)
          ON CONFLICT(namespace) DO NOTHING RETURNING CAST(revision AS TEXT) AS revision`).get(namespace, bytes)
      : this.#database.prepare(`UPDATE ostf_checkpoints SET revision = revision + 1, data = ?
          WHERE namespace = ? AND CAST(revision AS TEXT) = ?
          RETURNING CAST(revision AS TEXT) AS revision`).get(bytes, namespace, expectedRevision);
    return row === undefined ? { state: "conflict" } : { state: "saved", revision: row.revision };
  }
}
