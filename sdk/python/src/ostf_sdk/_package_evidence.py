"""Build and verify projected Manifest bindings for native package evidence."""

import re

from . import ByteSequence, SdkError
from ._json import _equal_json, parse_json

PACKAGE_EVIDENCE_FAMILY = "OSTF-Draft-Package-Evidence"
PACKAGE_EVIDENCE_VERSION = "0.1.0-draft.1"
CANDIDATE_PACKAGE_EVIDENCE_FAMILY = "OSTF-Package-Evidence"
CANDIDATE_PACKAGE_EVIDENCE_VERSION = "0.1.0"


def build_package_evidence(manifest: dict[str, object], role: str, identifier: str) -> dict[str, object]:
    if (role not in ("generation", "reproducibility") or not isinstance(identifier, str)
            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid package evidence role or ID.")
    candidate = manifest.get("packageVersion") == "2.0.0"
    family = CANDIDATE_PACKAGE_EVIDENCE_FAMILY if candidate else PACKAGE_EVIDENCE_FAMILY
    subject = {**manifest, "documents": [doc for doc in manifest["documents"] if doc["family"] != family]}
    result = {"profile": family, "profileVersion": CANDIDATE_PACKAGE_EVIDENCE_VERSION if candidate else PACKAGE_EVIDENCE_VERSION,
              "kind": "generation-context" if role == "generation" else "reproducibility-claim", "id": identifier,
              "subject": subject}
    if role == "reproducibility":
        result["assertion"] = "unknown"
    return result


def verify_package_evidence_member(manifest: dict[str, object], role: str, identifier: str, member: ByteSequence) -> None:
    value = parse_json(member.copy_bytes(), require_number_round_trip=True)
    expected = build_package_evidence(manifest, role, identifier)
    if (not isinstance(value, dict) or value.get("profile") != expected["profile"]
            or value.get("profileVersion") != expected["profileVersion"]):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected the package evidence profile and version for this Manifest.")
    if not _equal_json(value, expected):
        raise SdkError("SDK.STALE_ARTIFACT", "Package evidence does not match its declared active subject.")
