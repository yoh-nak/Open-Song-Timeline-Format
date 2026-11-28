"""Atomic local adoption of verified draft generation candidates."""

from dataclasses import dataclass
import json
import re

from . import ArtifactIdentity, ByteSequence, SdkError, _require_count
from ._dsp_fallback_replacement import verify_draft_dsp_fallback_replacement
from ._efficient_checkpoint_storage import EfficientCheckpointStorage, save_efficient_checkpoint
from ._json import _equal_json, parse_json
from ._native_generation import (
    DraftGenerationArtifacts, verify_draft_generation_package_scope, verify_draft_render_replacement_package_scope,
)
from ._package import inspect_native_ostfp_draft
from ._zip import OstfpLimits


def _checkpoint(project, receipts, max_bytes):
    header = json.dumps({"format": "OSTF-Draft-Adoption-1", "receipts": receipts}, separators=(",", ":")).encode()
    if len(header) > 0xffffffff or 4 + len(header) + project.byte_length > max_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Draft adoption checkpoint exceeds its byte limit.")
    return ByteSequence.capture(len(header).to_bytes(4, "big") + header + project.copy_bytes(), max_bytes)


@dataclass(frozen=True, slots=True)
class DraftAdoptionCheckpoint:
    revision: str
    project: ByteSequence
    receipts: tuple[dict[str, object], ...]


def read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None:
    _require_count(max_bytes, "max_bytes")
    if not isinstance(namespace, str) or not namespace:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected adoption namespace and byte limit.")
    row = storage.read(namespace)
    if row is None:
        return None
    if row.bytes.byte_length > max_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Draft adoption checkpoint exceeds its byte limit.")
    data = row.bytes.copy_bytes()
    end = 4 + int.from_bytes(data[:4], "big")
    if len(data) < 5 or end >= len(data):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft adoption checkpoint.")
    value = parse_json(data[4:end], require_number_round_trip=True)
    if (not isinstance(value, dict) or value.get("format") != "OSTF-Draft-Adoption-1"
            or not isinstance(value.get("receipts"), list)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft adoption checkpoint.")
    receipts = value["receipts"]
    ids = set()
    for receipt in receipts:
        identifier = receipt.get("id") if isinstance(receipt, dict) else None
        if not isinstance(identifier, str) or not identifier or identifier in ids:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft adoption checkpoint.")
        ids.add(identifier)
    return DraftAdoptionCheckpoint(row.revision, ByteSequence.capture(data[end:], max_bytes), tuple(receipts))


def initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray,
                              limits: OstfpLimits, max_bytes: int):
    _require_count(max_bytes, "max_bytes")
    inspected = inspect_native_ostfp_draft(project, limits)
    return save_efficient_checkpoint(storage, namespace, None, _checkpoint(inspected.original, [], max_bytes), max_bytes)


def adopt_draft_generation_candidate(
    storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str,
    base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
    request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int,
) -> dict[str, object]:
    _validate_adoption_id(adoption_id)
    candidate = ByteSequence.capture(output.project, limits.max_archive_bytes)
    verified = verify_draft_generation_package_scope(
        base, DraftGenerationArtifacts(candidate.copy_bytes(), output.context), limits, request, outcome, max_document_bytes,
    )
    receipt = {"id": adoption_id, "base": verified["baseIdentity"], "candidate": verified["candidateIdentity"],
               "outcome": verified["outcome"].identify().as_dict()}
    return _publish_adoption(storage, namespace, max_bytes, candidate, receipt)


def adopt_draft_render_replacement_candidate(
    storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str,
    base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits,
    request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int,
    previous_render_id: str, replacement_render_id: str,
) -> dict[str, object]:
    """Explicit adoption for a package with a verified single-Render replacement."""
    _validate_adoption_id(adoption_id)
    candidate = ByteSequence.capture(output.project, limits.max_archive_bytes)
    verified = verify_draft_render_replacement_package_scope(
        base, DraftGenerationArtifacts(candidate.copy_bytes(), output.context), limits, request, outcome,
        max_document_bytes, previous_render_id, replacement_render_id,
    )
    binding = verified["binding"]
    receipt = {"id": adoption_id, "base": binding.source_identity.as_dict(), "candidate": binding.candidate_identity.as_dict(),
               "outcome": verified["outcome_identity"].as_dict(),
               "renderReplacement": {"previousRenderId": previous_render_id, "replacementRenderId": replacement_render_id}}
    return _publish_adoption(storage, namespace, max_bytes, candidate, receipt)


def adopt_draft_dsp_fallback_replacement(
    storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str,
    source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str,
) -> dict[str, object]:
    """Atomically adopt a verified Portable DSP fallback replacement and record its receipt."""
    _validate_adoption_id(adoption_id)
    verified = verify_draft_dsp_fallback_replacement(source, expected, candidate, limits, alternative_id)
    receipt = {"id": adoption_id, "base": verified.base_identity.as_dict(),
               "candidate": verified.output.identify().as_dict(),
               "dspFallbackReplacement": {"alternativeId": verified.alternative_id}}
    return _publish_adoption(storage, namespace, max_bytes, verified.output, receipt)


def _validate_adoption_id(adoption_id):
    if not isinstance(adoption_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", adoption_id):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid draft adoption ID.")


def _publish_adoption(storage, namespace, max_bytes, candidate, receipt):
    expected_receipt = parse_json(json.dumps(receipt).encode())

    def replay(row):
        existing = next((item for item in row.receipts if item["id"] == receipt["id"]), None) if row else None
        if existing is None:
            return None
        if not _equal_json(existing, expected_receipt):
            raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Draft adoption ID already binds different artifacts.")
        return {"state": "adopted", "receipt": receipt, "replayed": True}

    current = read_draft_adoption(storage, namespace, max_bytes)
    repeated = replay(current)
    if repeated is not None:
        return repeated
    if current is None or current.project.identify().as_dict() != receipt["base"]:
        return {"state": "conflict"}
    result = save_efficient_checkpoint(storage, namespace, current.revision,
                                       _checkpoint(candidate, (*current.receipts, receipt), max_bytes), max_bytes)
    if result.state == "saved":
        return {"state": "adopted", "receipt": receipt, "replayed": False}
    if result.state == "conflict":
        return replay(read_draft_adoption(storage, namespace, max_bytes)) or {"state": "conflict"}
    return {"state": "unknown"}
