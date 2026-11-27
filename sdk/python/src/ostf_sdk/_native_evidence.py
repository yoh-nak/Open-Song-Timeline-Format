"""Author exact native draft evidence bindings."""

import re
import json
from dataclasses import dataclass
from typing import Literal

from . import ByteSequence, SdkError
from ._json import _equal_json, parse_json
from ._package import OstfpInspection, inspect_native_ostfp_draft
from ._zip import OstfpLimits


def author_draft_evidence(
    source: bytes | bytearray, limits: OstfpLimits, *,
    kind: Literal["generation-context", "reproducibility-claim"], identifier: str,
    history_id: str | None = None,
) -> dict[str, object]:
    """Author a binding to an exact draft artifact with no execution or observation."""
    return _build_draft_evidence(source, limits, kind, identifier, history_id)[0]


def _build_draft_evidence(source, limits, kind, identifier, history_id):
    if (kind not in ("generation-context", "reproducibility-claim") or not isinstance(identifier, str)
            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a supported draft evidence kind and ID.")
    project = inspect_native_ostfp_draft(source, limits)
    result: dict[str, object] = {
        "profile": "OSTF-Draft-Evidence", "profileVersion": "0.1.0-draft.1", "kind": kind, "id": identifier,
        "subject": {"packageVersion": "2.0.0-draft.1", "artifact": project.original.identify().as_dict(),
                    "score": project.score.original.identify().as_dict()},
    }
    if kind == "reproducibility-claim":
        result["assertion"] = "unknown"
    if history_id is not None:
        entries = project.history.entries if project.history else ()
        entry = next((item for item in entries if item.id == history_id and item.kind == "project"), None)
        if entry is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a project history entry for the historical source.")
        result["historicalSource"] = {"id": entry.id, "artifact": {"sha256": entry.sha256, "byteLength": entry.byte_length}}
    return result, project


@dataclass(frozen=True, slots=True)
class DraftEvidenceVerification:
    original: ByteSequence
    binding: dict[str, object]
    project: OstfpInspection


def verify_draft_evidence(
    source: bytes | bytearray, limits: OstfpLimits, evidence: bytes | bytearray, max_evidence_bytes: int,
) -> DraftEvidenceVerification:
    """Verify bounded external JSON against the exact draft package it claims."""
    original = ByteSequence.capture(evidence, max_evidence_bytes)
    record = parse_json(original.copy_bytes(), require_number_round_trip=True)
    if not isinstance(record, dict):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a draft evidence object.")
    kind, identifier = record.get("kind"), record.get("id")
    if (record.get("profile") != "OSTF-Draft-Evidence" or record.get("profileVersion") != "0.1.0-draft.1"
            or kind not in ("generation-context", "reproducibility-claim") or not isinstance(identifier, str)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft evidence discriminator or history reference.")
    history_id = None
    if "historicalSource" in record:
        historical_source = record["historicalSource"]
        if not isinstance(historical_source, dict) or not isinstance(historical_source.get("id"), str):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid draft evidence discriminator or history reference.")
        history_id = historical_source["id"]
    binding, project = _build_draft_evidence(source, limits, kind, identifier, history_id)
    expected = parse_json(json.dumps(binding).encode("utf-8"))
    if not _equal_json(record, expected):
        raise SdkError("SDK.STALE_ARTIFACT", "Draft evidence does not match the supported binding for this package.")
    return DraftEvidenceVerification(original, binding, project)
