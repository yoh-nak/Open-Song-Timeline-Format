"""Bounded local retention for one host-selected Efficient Exchange namespace."""

from dataclasses import dataclass, replace
import json
from threading import RLock
from typing import Callable, Literal

from . import ArtifactIdentity, ByteSequence, SdkError, _require_count
from ._efficient_exchange import EfficientProposalInspection, EfficientProposalResources, _DIAGNOSTIC_CODES, _digest, _id
from ._json import parse_json

Phase = Literal["waiting-resources", "awaiting-host", "ready", "rejected", "discarded", "expired", "applied"]
Terminal = Literal["rejected", "discarded", "expired"]
_TERMINAL = ("rejected", "discarded", "expired")


@dataclass(frozen=True, slots=True)
class EfficientTransactionSnapshot:
    transaction_id: str
    proposal: ArtifactIdentity
    sequence: int
    phase: Phase
    missing_blobs: tuple[ArtifactIdentity, ...]
    reason: str | None = None


class EfficientTransactionStore:
    """In-memory retention for one authenticated caller/service namespace."""

    def __init__(self, max_transactions: int, namespace: str | None = None) -> None:
        _require_count(max_transactions, "max_transactions")
        self._max_transactions = max_transactions
        self._records: dict[str, EfficientTransactionSnapshot] = {}
        self._keys: dict[str, str] = {}
        self._lock = RLock()
        self._namespace = namespace
        self._recheck: set[str] = set()
        self._previously_ready: set[str] = set()

    def retain(
        self, proposal: EfficientProposalInspection, preflight: EfficientProposalResources,
    ) -> EfficientTransactionSnapshot:
        if proposal.proposal_identity != preflight.proposal_identity:
            raise SdkError("SDK.STALE_ARTIFACT", "Preflight belongs to another proposal.")
        with self._lock:
            transaction_id = proposal.transaction_id
            existing = self._records.get(transaction_id)
            key_owner = self._keys.get(proposal.idempotency_key)
            if existing is not None or key_owner is not None:
                if (existing is None or key_owner != transaction_id
                        or existing.proposal != proposal.proposal_identity):
                    raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Transaction ID or key already binds a different proposal.")
                return existing
            if len(self._records) >= self._max_transactions:
                raise SdkError("SDK.RESOURCE_LIMIT", "Transaction retention is full.")
            snapshot = self._from_preflight(transaction_id, preflight, 0)
            self._records[transaction_id] = snapshot
            self._keys[proposal.idempotency_key] = transaction_id
            return snapshot

    def query(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot:
        with self._lock:
            current = self._records.get(transaction_id)
            if current is None or current.proposal != proposal:
                raise SdkError("SDK.STALE_ARTIFACT", "Transaction or exact proposal is not retained.")
            return current

    def query_digest(self, transaction_id: str, proposal_sha256: str) -> EfficientTransactionSnapshot:
        with self._lock:
            current = self._records.get(transaction_id)
            if current is None or current.proposal.sha256 != proposal_sha256:
                raise SdkError("SDK.STALE_ARTIFACT", "Transaction or exact proposal is not retained.")
            return current

    def refresh(self, transaction_id: str, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot:
        with self._lock:
            current = self.query(transaction_id, preflight.proposal_identity)
            if current.phase not in ("waiting-resources", "awaiting-host"):
                return current
            successor = self._from_preflight(transaction_id, preflight, current.sequence + 1)
            if successor.phase == "waiting-resources" and transaction_id in self._previously_ready:
                return current
            self._recheck.discard(transaction_id)
            if (current.phase, current.missing_blobs) == (successor.phase, successor.missing_blobs):
                return current
            self._records[transaction_id] = successor
            return successor

    def accept(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot:
        """Host-only transition after independent scope, semantic and authority checks."""
        with self._lock:
            current = self.query(transaction_id, proposal)
            if current.phase == "ready":
                return current
            if current.phase != "awaiting-host" or transaction_id in self._recheck:
                raise SdkError("SDK.INVALID_ARGUMENT", "Transaction is not awaiting host acceptance.")
            return self._transition(current, "ready")

    def end(
        self, transaction_id: str, proposal: ArtifactIdentity, phase: Terminal, reason: str,
    ) -> EfficientTransactionSnapshot:
        if phase not in _TERMINAL or not isinstance(reason, str) or not reason:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a terminal phase and a nonempty reason.")
        with self._lock:
            current = self.query(transaction_id, proposal)
            if current.phase in (*_TERMINAL, "applied"):
                return current
            return self._transition(current, phase, reason)

    def apply_accepted(self, transaction_id: str, proposal: ArtifactIdentity, publish: Callable[[], None]) -> bool:
        """Host boundary for synchronous in-memory publication of an accepted result."""
        with self._lock:
            current = self.query(transaction_id, proposal)
            if current.phase != "ready":
                return False
            publish()
            self._transition(current, "applied")
            return True

    def snapshots(self) -> tuple[EfficientTransactionSnapshot, ...]:
        with self._lock:
            return tuple(self._records.values())

    def checkpoint(self, max_bytes: int) -> ByteSequence:
        """Export a storage checkpoint for this host-assigned namespace."""
        if not isinstance(self._namespace, str) or not self._namespace:
            _checkpoint_error()
        with self._lock:
            records = []
            for key, transaction_id in self._keys.items():
                row = self._records[transaction_id]
                phase = "ready" if transaction_id in self._previously_ready and row.phase == "awaiting-host" else row.phase
                record = {
                    "idempotencyKey": key, "transactionId": transaction_id, "proposal": row.proposal.as_dict(),
                    "sequence": row.sequence, "phase": phase,
                    "missingBlobs": [identity.as_dict() for identity in row.missing_blobs],
                }
                if row.reason is not None:
                    record["reason"] = row.reason
                records.append(record)
            output = json.dumps({"format": "OSTF-Local-Transaction-Checkpoint", "version": 1,
                                 "namespace": self._namespace, "records": records}, separators=(",", ":"))
            return ByteSequence.capture(output.encode("utf-8"), max_bytes)

    @classmethod
    def restore(
        cls, source: bytes | bytearray, max_bytes: int, max_transactions: int, namespace: str,
    ) -> "EfficientTransactionStore":
        """Restore all records or fail without returning a partial store."""
        if not isinstance(namespace, str) or not namespace:
            _checkpoint_error()
        original = ByteSequence.capture(source, max_bytes)
        root = _checkpoint_object(parse_json(original.copy_bytes()), ("format", "version", "namespace", "records"))
        records = root.get("records")
        if (root.get("format") != "OSTF-Local-Transaction-Checkpoint" or type(root.get("version")) is not float
                or root["version"] != 1 or root.get("namespace") != namespace or not isinstance(records, list)):
            _checkpoint_error()
        store = cls(max_transactions, namespace)
        if len(records) > max_transactions:
            raise SdkError("SDK.RESOURCE_LIMIT", "Transaction checkpoint exceeds retention capacity.")
        for item in records:
            row = _checkpoint_object(item, ("idempotencyKey", "transactionId", "proposal", "sequence", "phase",
                                             "missingBlobs", "reason"))
            key, phase, reason = row.get("idempotencyKey"), row.get("phase"), row.get("reason")
            transaction_id = _id(row.get("transactionId"), "/records/transactionId")
            sequence = _checkpoint_count(row.get("sequence"))
            missing = row.get("missingBlobs")
            if (not isinstance(key, str) or not 1 <= len(key) <= 200 or key in store._keys
                    or transaction_id in store._records or not isinstance(missing, list)
                    or phase not in ("waiting-resources", "awaiting-host", "ready", "applied", *_TERMINAL)):
                _checkpoint_error()
            terminal = phase in _TERMINAL
            if ((phase == "waiting-resources") != bool(missing)
                    or (terminal and (not isinstance(reason, str) or not reason))
                    or (not terminal and "reason" in row)):
                _checkpoint_error()
            proposal = _checkpoint_identity(row.get("proposal"))
            if phase in ("ready", "awaiting-host"):
                store._recheck.add(transaction_id)
                if phase == "ready":
                    store._previously_ready.add(transaction_id)
                phase = "awaiting-host"
            store._records[transaction_id] = EfficientTransactionSnapshot(
                transaction_id, proposal, sequence, phase, tuple(_checkpoint_identity(blob) for blob in missing), reason)
            store._keys[key] = transaction_id
        return store

    @staticmethod
    def _from_preflight(
        transaction_id: str, preflight: EfficientProposalResources, sequence: int,
    ) -> EfficientTransactionSnapshot:
        missing = tuple(preflight.missing_blobs)
        if (preflight.state == "waiting-resources") != bool(missing):
            raise SdkError("SDK.INVALID_ARGUMENT", "Inconsistent local preflight resource evidence.")
        phase = "waiting-resources" if preflight.state == "waiting-resources" else "awaiting-host"
        return EfficientTransactionSnapshot(transaction_id, preflight.proposal_identity, sequence, phase, missing)

    def _transition(
        self, current: EfficientTransactionSnapshot, phase: Phase, reason: str | None = None,
    ) -> EfficientTransactionSnapshot:
        successor = replace(current, phase=phase, sequence=current.sequence + 1, missing_blobs=(), reason=reason)
        self._records[current.transaction_id] = successor
        return successor


def make_efficient_proposal_status(
    snapshot: EfficientTransactionSnapshot, message_id: str, max_message_bytes: int,
    in_reply_to: str | None = None, diagnostic_code: str | None = None,
) -> ByteSequence:
    """Serialize a wire state, excluding local host-pending evidence."""
    _id(message_id, "/messageId")
    if in_reply_to is not None:
        _id(in_reply_to, "/inReplyTo")
    _id(snapshot.transaction_id, "/payload/transactionId")
    _digest(snapshot.proposal.sha256, "/payload/proposalSha256")
    _require_count(snapshot.sequence, "sequence")
    if (snapshot.phase not in ("waiting-resources", "ready", "rejected", "discarded", "expired", "applied")
            or (snapshot.phase == "waiting-resources") != bool(snapshot.missing_blobs)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Local transaction phase cannot be serialized as ProposalStatus.")
    code = diagnostic_code
    if code is None:
        code = {"expired": "transaction-expired", "discarded": "already-terminal"}.get(snapshot.phase)
    if ((snapshot.phase == "rejected" and (not snapshot.reason or code is None))
            or (code is not None and (not snapshot.reason or code not in _DIAGNOSTIC_CODES))):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a valid wire diagnostic for this transaction state.")
    message = {
        "protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0",
        "operation": "proposalStatus", "messageId": message_id,
        "payload": {"transactionId": snapshot.transaction_id, "proposalSha256": snapshot.proposal.sha256,
                    "sequence": snapshot.sequence, "state": snapshot.phase,
                    "missingBlobs": [item.as_dict() for item in snapshot.missing_blobs],
                    "diagnostics": [] if code is None else [{"code": code, "message": snapshot.reason}]},
    }
    if in_reply_to is not None:
        message["inReplyTo"] = in_reply_to
    return ByteSequence.capture(json.dumps(message, separators=(",", ":")).encode("utf-8"), max_message_bytes)


def _checkpoint_error() -> None:
    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid local transaction checkpoint or namespace.")


def _checkpoint_object(value: object, keys: tuple[str, ...]) -> dict:
    if not isinstance(value, dict) or value.keys() - set(keys):
        _checkpoint_error()
    return value


def _checkpoint_count(value: object) -> int:
    if type(value) is not float or not value.is_integer() or not 0 <= value <= 9007199254740991:
        _checkpoint_error()
    return int(value)


def _checkpoint_identity(value: object) -> ArtifactIdentity:
    row = _checkpoint_object(value, ("sha256", "byteLength"))
    return ArtifactIdentity(_digest(row.get("sha256"), "/checkpoint/sha256"),
                            _checkpoint_count(row.get("byteLength")))
