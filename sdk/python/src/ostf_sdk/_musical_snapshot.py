"""History-free musical projection of a closed fixed 5.4 package."""
from dataclasses import dataclass

from . import ByteSequence, SdkError
from ._json import _omit_validated_root_array_items, parse_json
from ._package import OstfpInspection, _closed_musical_snapshot_documents, _is_fixed_transfer_history, inspect_ostfp
from ._zip import OstfpLimits, _write_stored_ostfp


@dataclass(frozen=True, slots=True)
class MusicalSnapshotProjection:
    original: ByteSequence
    snapshot: OstfpInspection
    omitted_member_paths: tuple[str, ...]


def _has_extension_data(node):
    pending = [node]
    while pending:
        item = pending.pop()
        if isinstance(item, dict):
            if "extensions" in item and item["extensions"] != {}:
                return True
            pending.extend(value for value in item.values() if isinstance(value, (dict, list)))
        elif isinstance(item, list):
            pending.extend(value for value in item if isinstance(value, (dict, list)))
    return False


def project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection:
    """Keep the Score and supported active musical owners, including assets also used by history."""
    parent = inspect_ostfp(source, limits)
    manifest_bytes = parent.read_member("manifest.json")
    manifest = parse_json(manifest_bytes.copy_bytes())
    history = set()
    for doc in manifest["documents"]:
        if _is_fixed_transfer_history(doc):
            history.add(doc["path"])
        elif doc["role"] not in ("productionSession", "expression", "dsp"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "A companion needs review before musical projection.")
    if (parent.unresolved_external_asset_ids or parent.unbound_resources or
            any(use.status != "bound" for use in parent.resource_uses)):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Musical projection requires closed local input.")
    if not history:
        _closed_musical_snapshot_documents(parent)
        return MusicalSnapshotProjection(parent.original, parent, ())
    owners = [parent.score_path] + [doc["path"] for doc in manifest["documents"] if doc["path"] not in history]
    if (manifest.get("metadata") or _has_extension_data(manifest) or
            any(_has_extension_data(parse_json(parent.read_member(path).copy_bytes())) for path in owners)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Metadata or extension dependencies need review before removing history.")
    bound = {row["assetId"] for row in manifest["bindings"]}
    music = {row["assetId"] for row in manifest["bindings"] if row["documentPath"] not in history}
    omitted = set(history)
    for asset in manifest["assets"]:
        if asset["id"] not in bound:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "An asset has no identified owner.")
        if asset["id"] not in music:
            omitted.add(asset["path"])
    for field, key in (("documents", "path"), ("assets", "path"), ("bindings", "documentPath")):
        indices = {i for i, row in enumerate(manifest[field]) if row[key] in omitted}
        if indices:
            manifest_bytes = _omit_validated_root_array_items(manifest_bytes.copy_bytes(), field, indices, limits.max_expanded_bytes)
    trailing = [(row["path"], parent.read_member(row["path"])) for row in manifest["documents"] + manifest["assets"]
                if row["path"] not in omitted]
    output = _write_stored_ostfp(parent.score_path, parent.read_member("mimetype"), manifest_bytes,
                                 parent.score.original, trailing, limits)
    snapshot = inspect_ostfp(output.copy_bytes(), limits)
    _closed_musical_snapshot_documents(snapshot)
    return MusicalSnapshotProjection(parent.original, snapshot, tuple(path for path in parent.member_paths if path in omitted))
