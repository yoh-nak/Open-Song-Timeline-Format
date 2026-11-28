"""Draft-1 history validation over bounded ZIP members."""

import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import NoReturn

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._zip_path import decode_zip_path, zip_path_key

_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}")
_DIGEST = re.compile(r"[0-9a-f]{64}")
_KINDS = {"core", "project", "generation-message", "efficient-message"}


@dataclass(frozen=True, slots=True)
class NativeHistoryEntry:
    id: str
    path: str
    kind: str
    format_version: str
    sha256: str
    byte_length: int


@dataclass(frozen=True, slots=True)
class NativeHistoryValidation:
    entries: tuple[NativeHistoryEntry, ...]
    source_history_id: str | None


def _invalid(message: str) -> NoReturn:
    raise SdkError("SDK.INVALID_MANIFEST", message)


def _record(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        _invalid("Expected a history or migration object.")
    return value


def validate_native_ostfp_history(
    manifest: object, members: Mapping[str, ByteSequence], active_paths: Sequence[str],
) -> NativeHistoryValidation:
    """Validate history fields against bounded members and resolved active paths."""
    root = _record(manifest)
    if root.get("packageFormat") != "OSTFP" or root.get("packageVersion") not in ("2.0.0-draft.1", "2.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected draft or candidate OSTFP Manifest.")
    history = root.get("history", [])
    if not isinstance(history, list) or len(history) > len(members):
        _invalid("Invalid history member list.")
    paths = {zip_path_key(path) for path in ("mimetype", "manifest.json", *active_paths)}
    ids: dict[str, str] = {}
    entries = []
    for index, value in enumerate(history):
        row = _record(value)
        identifier, path, kind = row.get("id"), row.get("path"), row.get("kind")
        version, digest, length = row.get("formatVersion"), row.get("sha256"), row.get("byteLength")
        location = f"/history/{index}"
        if (len(row) != 6 or not isinstance(identifier, str) or not _ID.fullmatch(identifier)
                or not isinstance(path, str) or path.endswith("/")
                or not isinstance(kind, str) or kind not in _KINDS or not isinstance(version, str) or not version
                or not isinstance(digest, str) or not _DIGEST.fullmatch(digest)
                or isinstance(length, bool) or not isinstance(length, (int, float))
                or not 1 <= length <= MAX_SAFE_INTEGER or length % 1):
            _invalid(f"Invalid history entry at {location}.")
        try:
            encoded_path = path.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise SdkError("SDK.INVALID_MANIFEST", f"Invalid history path at {location}.") from exc
        decode_zip_path(encoded_path, 0x800)
        key = zip_path_key(path)
        if identifier in ids or key in paths:
            _invalid(f"Duplicate history ID or member path at {location}.")
        member = members.get(path)
        if (member is None or member.byte_length != length
                or member.identify() != ArtifactIdentity(digest, int(length))):
            _invalid(f"Missing history member or identity mismatch at {location}.")
        ids[identifier] = kind
        paths.add(key)
        entries.append(NativeHistoryEntry(identifier, path, kind, version, digest, int(length)))
    source_id = None
    if "migration" in root:
        migration = _record(root["migration"])
        source = migration.get("sourceHistoryId")
        if len(migration) != 1 or not isinstance(source, str) or ids.get(source) != "project":
            _invalid("/migration/sourceHistoryId must identify a project history entry.")
        source_id = source
    return NativeHistoryValidation(tuple(entries), source_id)
