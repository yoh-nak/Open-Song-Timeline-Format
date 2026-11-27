"""Conditional joint-checkpoint publication and uncertain-write reconciliation."""

from dataclasses import dataclass
from typing import Literal, Protocol

from . import ByteSequence, SdkError, _require_count


@dataclass(frozen=True, slots=True)
class EfficientCheckpointRecord:
    revision: str
    bytes: ByteSequence


@dataclass(frozen=True, slots=True)
class EfficientCheckpointWrite:
    state: Literal["saved", "conflict", "unknown"]
    revision: str | None = None
    reconciled: bool = False


class EfficientCheckpointStorage(Protocol):
    def read(self, namespace: str) -> EfficientCheckpointRecord | None: ...

    def replace(
        self, namespace: str, expected_revision: str | None, data: ByteSequence,
    ) -> EfficientCheckpointWrite:
        """Atomically compare the revision and durably replace the full checkpoint."""
        ...


def save_efficient_checkpoint(
    storage: EfficientCheckpointStorage, namespace: str, expected_revision: str | None,
    data: ByteSequence, max_bytes: int,
) -> EfficientCheckpointWrite:
    """Never resubmit a write after an uncertain storage failure."""
    _require_count(max_bytes, "max_bytes")
    if not isinstance(namespace, str) or not namespace or (
            expected_revision is not None and (not isinstance(expected_revision, str) or not expected_revision)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a namespace and valid optional revision.")
    if data.byte_length > max_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds storage byte limit.")
    expected = data.identify()
    try:
        written = storage.replace(namespace, expected_revision, data)
        if written.state == "conflict":
            return EfficientCheckpointWrite("conflict")
        if (written.state == "saved" and isinstance(written.revision, str) and written.revision
                and written.revision != expected_revision):
            return EfficientCheckpointWrite("saved", written.revision)
    except Exception:
        # A failure may have occurred after the storage transaction committed.
        pass
    try:
        read = storage.read(namespace)
        if (read is not None and isinstance(read.revision, str) and read.revision
                and read.revision != expected_revision and read.bytes.byte_length == expected.byte_length
                and read.bytes.identify() == expected):
            return EfficientCheckpointWrite("saved", read.revision, reconciled=True)
    except Exception:
        pass
    return EfficientCheckpointWrite("unknown")
