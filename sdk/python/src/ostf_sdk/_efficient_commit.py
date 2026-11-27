"""Atomic in-memory reference host for Efficient Exchange commits."""

from dataclasses import dataclass
import json
import re
from threading import RLock
from typing import Callable, Literal

from . import ByteSequence, SdkError, _require_count
from ._efficient_exchange import BoundInventoryInspection, EfficientProposalInspection, _blob_identity
from ._efficient_transactions import EfficientTransactionStore
from ._json import parse_json

CommitDiagnostic = Literal["access-denied", "stale-base", "already-terminal"]


@dataclass(frozen=True, slots=True)
class EfficientCommitReceipt:
    transaction_id: str
    proposal_sha256: str
    commit_key: str
    outcome: Literal["applied", "not-applied", "unknown"]
    result_inventory_sha256: str | None = None
    diagnostic: CommitDiagnostic | Literal["outcome-unknown"] | None = None


def _canonical(value: object) -> str:
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def _musical_view(inventory: BoundInventoryInspection) -> str:
    if inventory.kind != "musical-snapshot":
        raise SdkError("SDK.INVALID_ARGUMENT", "Commit requires a musical snapshot.")
    manifest = parse_json(inventory.inventory_bytes.copy_bytes(), require_number_round_trip=True)["manifest"]
    return _canonical({
        "projectId": inventory.project_id, "score": manifest["score"],
        "documents": sorted(_canonical(value) for value in manifest["documents"]),
        "assets": sorted(_canonical(value) for value in manifest["assets"]),
        "bindings": sorted(_canonical(value) for value in manifest["bindings"]),
        "members": sorted(_canonical([item.path, item.sha256, item.byte_length, item.media_type])
                          for item in inventory.members if item.path not in ("manifest.json", "mimetype")),
    })


class EfficientCommitHost:
    """In-memory reference host for one project and authenticated caller/service scope."""

    def __init__(self, initial: BoundInventoryInspection, max_receipts: int) -> None:
        _require_count(max_receipts, "max_receipts")
        _musical_view(initial)
        self._active = initial
        self._max_receipts = max_receipts
        self._receipts: dict[str, EfficientCommitReceipt] = {}
        self._applied: set[str] = set()
        self._committing = False
        self._lock = RLock()

    def current(self) -> BoundInventoryInspection:
        with self._lock:
            return self._active

    def recover(self, transaction_id: str, proposal_sha256: str, commit_key: str) -> EfficientCommitReceipt:
        """Absence is unknown and does not authorize a retry with a new key."""
        with self._lock:
            receipt = self._receipts.get(commit_key)
            if receipt and (receipt.transaction_id, receipt.proposal_sha256) != (transaction_id, proposal_sha256):
                raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Commit key already binds another proposal.")
            return receipt or EfficientCommitReceipt(transaction_id, proposal_sha256, commit_key, "unknown", diagnostic="outcome-unknown")

    def checkpoint(self, transactions: EfficientTransactionStore, max_bytes: int) -> ByteSequence:
        with self._lock:
            if self._committing:
                _invalid_checkpoint()
            transaction_bytes = transactions.checkpoint(max_bytes)
            retained = parse_json(transaction_bytes.copy_bytes())
            checked_store = EfficientTransactionStore.restore(
                transaction_bytes.copy_bytes(), max_bytes, len(retained["records"]), retained["namespace"])
            receipts = tuple(self._receipts.values())
            _check_receipt_coverage(receipts, checked_store, self._active)
            value = {"format": "OSTF-Local-Commit-Checkpoint", "version": 1,
                     "active": self._active.inventory_identity.as_dict(), "transactions": retained,
                     "receipts": [_receipt_dict(receipt) for receipt in receipts]}
            return ByteSequence.capture(json.dumps(value, separators=(",", ":")).encode("utf-8"), max_bytes)

    @classmethod
    def restore(
        cls, source: bytes | bytearray, max_bytes: int, max_receipts: int, max_transactions: int,
        namespace: str, active: BoundInventoryInspection,
    ) -> tuple["EfficientCommitHost", EfficientTransactionStore]:
        original = ByteSequence.capture(source, max_bytes)
        row = _checkpoint_row(parse_json(original.copy_bytes()), ("format", "version", "active", "transactions", "receipts"))
        if (row.get("format") != "OSTF-Local-Commit-Checkpoint" or type(row.get("version")) is not float
                or row["version"] != 1 or not isinstance(row.get("receipts"), list)
                or _blob_identity(row.get("active"), "/active") != active.inventory_identity):
            _invalid_checkpoint()
        host = cls(active, max_receipts)
        if len(row["receipts"]) > max_receipts:
            raise SdkError("SDK.RESOURCE_LIMIT", "Commit receipt retention is full.")
        tx_bytes = json.dumps(row.get("transactions"), separators=(",", ":")).encode("utf-8")
        transactions = EfficientTransactionStore.restore(tx_bytes, max_bytes, max_transactions, namespace)
        receipts = tuple(_read_receipt(value) for value in row["receipts"])
        _check_receipt_coverage(receipts, transactions, active)
        for receipt in receipts:
            host._receipts[receipt.commit_key] = receipt
            if receipt.outcome == "applied":
                host._applied.add(receipt.transaction_id)
        return host, transactions

    def commit(
        self, transactions: EfficientTransactionStore, proposal: EfficientProposalInspection, commit_key: str,
        host_check: Callable[[BoundInventoryInspection, BoundInventoryInspection], bool],
    ) -> EfficientCommitReceipt:
        """The synchronous host check must re-evaluate authority and current dependencies."""
        with self._lock:
            if self._committing or not isinstance(commit_key, str) or not 1 <= len(commit_key) <= 200:
                raise SdkError("SDK.INVALID_ARGUMENT", "Invalid or reentrant commit.")
            transaction_id, identity = proposal.transaction_id, proposal.proposal_identity
            retained = self._receipts.get(commit_key)
            if retained is not None:
                if (retained.transaction_id, retained.proposal_sha256) != (transaction_id, identity.sha256):
                    raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Commit key already binds another proposal.")
                return retained
            if len(self._receipts) >= self._max_receipts:
                raise SdkError("SDK.RESOURCE_LIMIT", "Commit receipt retention is full.")
            base, result = proposal.base_inventory, proposal.result_inventory
            if base is None or result is None or base.project_id != self._active.project_id or result.project_id != self._active.project_id:
                raise SdkError("SDK.INVALID_ARGUMENT", "Commit requires pinned snapshots of the active project.")
            bound = parse_json(proposal.proposal_bytes.copy_bytes(), require_number_round_trip=True)
            if (_blob_identity(bound["baseInventory"], "/baseInventory") != base.inventory_identity
                    or _blob_identity(bound["resultInventory"], "/resultInventory") != result.inventory_identity):
                raise SdkError("SDK.STALE_ARTIFACT", "Proposal and supplied snapshots do not match.")
            status = transactions.query(transaction_id, identity)
            self._committing = True
            try:
                if status.phase != "ready" or transaction_id in self._applied:
                    diagnostic: CommitDiagnostic = "already-terminal"
                elif _musical_view(self._active) != _musical_view(base):
                    diagnostic = "stale-base"
                elif host_check(self._active, result) is not True:
                    diagnostic = "access-denied"
                else:
                    _musical_view(result)
                    applied = EfficientCommitReceipt(transaction_id, identity.sha256, commit_key, "applied",
                                                     result.inventory_identity.sha256)

                    def publish() -> None:
                        self._receipts[commit_key] = applied
                        self._applied.add(transaction_id)
                        self._active = result

                    if transactions.apply_accepted(transaction_id, identity, publish):
                        return applied
                    diagnostic = "already-terminal"
                receipt = EfficientCommitReceipt(transaction_id, identity.sha256, commit_key, "not-applied", diagnostic=diagnostic)
                self._receipts[commit_key] = receipt
                return receipt
            finally:
                self._committing = False


def _invalid_checkpoint() -> None:
    raise SdkError("SDK.INVALID_STRUCTURE", "Commit checkpoint does not match the active inventory or retained transactions.")


def _checkpoint_row(value: object, keys: tuple[str, ...]) -> dict:
    if not isinstance(value, dict) or value.keys() - set(keys):
        _invalid_checkpoint()
    return value


def _receipt_dict(receipt: EfficientCommitReceipt) -> dict[str, object]:
    row = {"transactionId": receipt.transaction_id, "proposalSha256": receipt.proposal_sha256,
           "commitKey": receipt.commit_key, "outcome": receipt.outcome}
    if receipt.result_inventory_sha256 is not None:
        row["resultInventorySha256"] = receipt.result_inventory_sha256
    if receipt.diagnostic is not None:
        row["diagnostic"] = receipt.diagnostic
    return row


def _read_receipt(value: object) -> EfficientCommitReceipt:
    row = _checkpoint_row(value, ("transactionId", "proposalSha256", "commitKey", "outcome",
                                  "resultInventorySha256", "diagnostic"))
    transaction_id, proposal, key = (row.get(field) for field in ("transactionId", "proposalSha256", "commitKey"))
    if (not isinstance(transaction_id, str) or not isinstance(proposal, str) or not re.fullmatch(r"[0-9a-f]{64}", proposal)
            or not isinstance(key, str) or not 1 <= len(key) <= 200):
        _invalid_checkpoint()
    outcome, result, diagnostic = (row.get(field) for field in ("outcome", "resultInventorySha256", "diagnostic"))
    if outcome == "applied" and isinstance(result, str) and re.fullmatch(r"[0-9a-f]{64}", result) and "diagnostic" not in row:
        return EfficientCommitReceipt(transaction_id, proposal, key, outcome, result)
    if outcome == "not-applied" and "resultInventorySha256" not in row and diagnostic in ("access-denied", "stale-base", "already-terminal"):
        return EfficientCommitReceipt(transaction_id, proposal, key, outcome, diagnostic=diagnostic)
    _invalid_checkpoint()


def _check_receipt_coverage(
    receipts: tuple[EfficientCommitReceipt, ...], transactions: EfficientTransactionStore, active: BoundInventoryInspection,
) -> None:
    keys, applied = set(), set()
    latest = None
    for receipt in receipts:
        if receipt.commit_key in keys:
            _invalid_checkpoint()
        keys.add(receipt.commit_key)
        transaction = transactions.query_digest(receipt.transaction_id, receipt.proposal_sha256)
        if receipt.outcome == "applied":
            if transaction.phase != "applied" or receipt.transaction_id in applied:
                _invalid_checkpoint()
            applied.add(receipt.transaction_id)
            latest = receipt.result_inventory_sha256
    if (latest is not None and latest != active.inventory_identity.sha256) or any(
        snapshot.phase == "applied" and snapshot.transaction_id not in applied for snapshot in transactions.snapshots()
    ):
        _invalid_checkpoint()
