"""SQLite storage for jointly checkpointed Efficient Exchange commit state."""

from pathlib import Path
from re import fullmatch
import sqlite3
from threading import RLock

from . import ArtifactIdentity, ByteSequence, SdkError, _require_count
from ._efficient_checkpoint_storage import EfficientCheckpointRecord, EfficientCheckpointWrite


class SqliteEfficientCheckpointStorage:
    def __init__(self, path: str | Path, max_bytes: int) -> None:
        _require_count(max_bytes, "max_bytes")
        self._max_bytes = max_bytes
        self._lock = RLock()
        self._connection = sqlite3.connect(path, timeout=5, isolation_level=None, check_same_thread=False)
        try:
            self._connection.execute("PRAGMA synchronous = FULL")
            self._connection.execute("""CREATE TABLE IF NOT EXISTS ostf_checkpoints (
                namespace TEXT PRIMARY KEY NOT NULL,
                revision INTEGER NOT NULL CHECK (typeof(revision) = 'integer' AND revision > 0),
                data BLOB NOT NULL
            )""")
            self._connection.execute("""CREATE TABLE IF NOT EXISTS ostf_checkpoint_receipts (
                namespace TEXT NOT NULL,
                operation_id TEXT NOT NULL,
                expected_revision TEXT,
                revision TEXT NOT NULL,
                sha256 TEXT NOT NULL,
                byte_length INTEGER NOT NULL,
                PRIMARY KEY (namespace, operation_id)
            )""")
        except Exception:
            self._connection.close()
            raise

    def close(self) -> None:
        with self._lock:
            self._connection.close()

    def read(self, namespace: str) -> EfficientCheckpointRecord | None:
        with self._lock:
            row = self._connection.execute(
                """SELECT CAST(revision AS TEXT), CASE WHEN length(data) <= ? THEN data END
                   FROM ostf_checkpoints WHERE namespace = ?""", (self._max_bytes, namespace)).fetchone()
        if row is None:
            return None
        revision, data = row
        if data is None:
            raise SdkError("SDK.RESOURCE_LIMIT", "Stored checkpoint exceeds the byte limit.")
        return EfficientCheckpointRecord(revision, ByteSequence.capture(data, self._max_bytes))

    def replace(
        self, namespace: str, expected_revision: str | None, data: ByteSequence, operation_id: str | None = None,
    ) -> EfficientCheckpointWrite:
        """Save by revision, optionally storing an operation receipt in the same transaction."""
        if data.byte_length > self._max_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds the byte limit.")
        if operation_id is None:
            with self._lock:
                return self._replace(namespace, expected_revision, data.copy_bytes())
        identity = self._save_identity(namespace, expected_revision, data, operation_id)
        with self._lock:
            self._connection.execute("BEGIN IMMEDIATE")
            try:
                receipt = self._receipt(namespace, expected_revision, operation_id, identity)
                result = receipt if receipt is not None else self._replace(namespace, expected_revision, data.copy_bytes())
                if receipt is None and result.state == "saved":
                    self._connection.execute(
                        """INSERT INTO ostf_checkpoint_receipts
                           (namespace, operation_id, expected_revision, revision, sha256, byte_length)
                           VALUES (?, ?, ?, ?, ?, ?)""",
                        (namespace, operation_id, expected_revision, result.revision, identity.sha256, identity.byte_length),
                    )
                    if self._receipt(namespace, expected_revision, operation_id, identity) != result:
                        raise SdkError("SDK.INVALID_STRUCTURE", "Checkpoint receipt does not match the saved revision.")
                self._connection.commit()
                return result
            finally:
                if self._connection.in_transaction:
                    self._connection.rollback()

    def read_save_receipt(
        self, namespace: str, expected_revision: str | None, data: ByteSequence | ArtifactIdentity, operation_id: str,
    ) -> EfficientCheckpointWrite | None:
        """Read an original save receipt by proposed bytes or their retained exact identity."""
        identity = self._save_identity(namespace, expected_revision, data, operation_id)
        with self._lock:
            return self._receipt(namespace, expected_revision, operation_id, identity)

    def _save_identity(
        self, namespace: str, expected_revision: str | None, data: ByteSequence | ArtifactIdentity, operation_id: str,
    ) -> ArtifactIdentity:
        if (not isinstance(namespace, str) or not namespace or not isinstance(operation_id, str) or not operation_id
                or (expected_revision is not None and (not isinstance(expected_revision, str) or not expected_revision))):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a namespace, operation ID and valid optional revision.")
        if not isinstance(data, (ByteSequence, ArtifactIdentity)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected owned bytes or an exact byte identity.")
        _require_count(data.byte_length, "byte_length")
        if data.byte_length > self._max_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds the byte limit.")
        if isinstance(data, ByteSequence):
            return data.identify()
        if not isinstance(data.sha256, str) or fullmatch("[a-f0-9]{64}", data.sha256) is None:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an exact SHA-256 identity.")
        return data

    def _receipt(
        self, namespace: str, expected_revision: str | None, operation_id: str, identity: ArtifactIdentity,
    ) -> EfficientCheckpointWrite | None:
        row = self._connection.execute(
            """SELECT expected_revision, revision, sha256, byte_length
               FROM ostf_checkpoint_receipts WHERE namespace = ? AND operation_id = ?""",
            (namespace, operation_id),
        ).fetchone()
        if row is None:
            return None
        expected, revision, sha256, byte_length = row
        if (expected, sha256, byte_length) != (expected_revision, identity.sha256, identity.byte_length):
            raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Operation ID belongs to a different checkpoint save.")
        return EfficientCheckpointWrite("saved", revision)

    def _replace(self, namespace: str, expected_revision: str | None, data: bytes) -> EfficientCheckpointWrite:
        if expected_revision is None:
            rows = self._connection.execute(
                """INSERT INTO ostf_checkpoints(namespace, revision, data) VALUES (?, 1, ?)
                   ON CONFLICT(namespace) DO NOTHING RETURNING CAST(revision AS TEXT)""",
                (namespace, data)).fetchall()
        else:
            rows = self._connection.execute(
                """UPDATE ostf_checkpoints SET revision = revision + 1, data = ?
                   WHERE namespace = ? AND CAST(revision AS TEXT) = ?
                   RETURNING CAST(revision AS TEXT)""", (data, namespace, expected_revision)).fetchall()
        return EfficientCheckpointWrite("saved", rows[0][0]) if rows else EfficientCheckpointWrite("conflict")
