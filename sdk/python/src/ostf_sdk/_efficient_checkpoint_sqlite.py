"""SQLite storage for jointly checkpointed Efficient Exchange commit state."""

from pathlib import Path
import sqlite3
from threading import RLock

from . import ByteSequence, SdkError, _require_count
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

    def replace(self, namespace: str, expected_revision: str | None, data: ByteSequence) -> EfficientCheckpointWrite:
        if data.byte_length > self._max_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds the byte limit.")
        with self._lock:
            if expected_revision is None:
                rows = self._connection.execute(
                    """INSERT INTO ostf_checkpoints(namespace, revision, data) VALUES (?, 1, ?)
                       ON CONFLICT(namespace) DO NOTHING RETURNING CAST(revision AS TEXT)""",
                    (namespace, data.copy_bytes())).fetchall()
            else:
                rows = self._connection.execute(
                    """UPDATE ostf_checkpoints SET revision = revision + 1, data = ?
                       WHERE namespace = ? AND CAST(revision AS TEXT) = ?
                       RETURNING CAST(revision AS TEXT)""", (data.copy_bytes(), namespace, expected_revision)).fetchall()
        return EfficientCheckpointWrite("saved", rows[0][0]) if rows else EfficientCheckpointWrite("conflict")
