"""Build and verify projected Manifest bindings for native package evidence."""

import re

from . import ByteSequence, SdkError
from ._json import _equal_json, parse_json

PACKAGE_EVIDENCE_FAMILY = "OSTF-Draft-Package-Evidence"
PACKAGE_EVIDENCE_VERSION = "0.1.0-draft.1"


def build_package_evidence(manifest: dict[str, object], role: str, identifier: str) -> dict[str, object]:
    if (role not in ("generation", "reproducibility") or not isinstance(identifier, str)
            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid package evidence role or ID.")
    subject = {**manifest, "documents": [doc for doc in manifest["documents"] if doc["family"] != PACKAGE_EVIDENCE_FAMILY]}
    result = {"profile": PACKAGE_EVIDENCE_FAMILY, "profileVersion": PACKAGE_EVIDENCE_VERSION,
              "kind": "generation-context" if role == "generation" else "reproducibility-claim", "id": identifier,
              "subject": subject}
    if role == "reproducibility":
        result["assertion"] = "unknown"
    return result


def verify_package_evidence_member(manifest: dict[str, object], role: str, identifier: str, member: ByteSequence) -> None:
    value = parse_json(member.copy_bytes(), require_number_round_trip=True)
    if (not isinstance(value, dict) or value.get("profile") != PACKAGE_EVIDENCE_FAMILY
            or value.get("profileVersion") != PACKAGE_EVIDENCE_VERSION):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a draft package evidence profile and version.")
    if not _equal_json(value, build_package_evidence(manifest, role, identifier)):
        raise SdkError("SDK.STALE_ARTIFACT", "Package evidence does not match its declared active subject.")
