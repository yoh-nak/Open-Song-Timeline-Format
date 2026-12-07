"""Stage a verified original PCM WAVE for an unbound Production resource."""

from . import ArtifactIdentity, ByteSequence, SdkError
from ._generation_exchange import _pcm_wave_frames
from ._json import _append_validated_root_array_member, parse_json
from ._package import inspect_edition_ostfp
from ._zip import OstfpLimits, _write_stored_ostfp
from ._zip_path import zip_path_key


def bind_ostfp_production_wave(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    resource_id: str, asset_id: str, member_path: str, wav: bytes | bytearray,
) -> ByteSequence:
    """Stage a verified original PCM WAVE for an unbound Production audio source."""
    if not all(isinstance(value, str) and value for value in (resource_id, asset_id, member_path)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a resource ID, package asset ID and member path.")
    wav_bytes = ByteSequence.capture(wav, limits.max_expanded_bytes)
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed OSTFP has changed.")
    manifest = project.read_member("manifest.json")
    descriptor = parse_json(manifest.copy_bytes())
    documents = descriptor["documents"]
    production_companion = next((document for document in documents if document["role"] == "productionSession"), None)
    if (production_companion is None or "history" in descriptor
            or any(document["role"] not in {"productionSession", "expression", "dsp"} for document in documents)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Production with optional Expression or DSP companions and no package history.")
    path = production_companion["path"]
    if not any(row.document_path == path and row.resource_kind == "productionAsset" and row.resource_id == resource_id
               for row in project.unbound_resources):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The selected Production resource is not unbound.")
    key = zip_path_key(member_path)
    if (any(zip_path_key(name) == key for name in project.member_paths)
            or any(asset["id"] == asset_id or ("path" in asset and zip_path_key(asset["path"]) == key)
                   for asset in descriptor["assets"])):
        raise SdkError("SDK.INVALID_ARGUMENT", "The package asset ID or member path already exists.")
    production = parse_json(project.read_member(path).copy_bytes())
    saved, = (asset for asset in production["assets"] if asset["id"] == resource_id)
    supplied = wav_bytes.identify()
    pcm = _pcm_wave_frames(wav_bytes)
    if (saved["purpose"] != "audioSource" or saved.get("mediaType") != "audio/wav"
            or saved.get("sha256") != supplied.sha256 or saved.get("byteLength") != supplied.byte_length
            or pcm is None or pcm != (saved.get("frameCount"), saved.get("audioChannels"), saved.get("sampleRateHz"))):
        raise SdkError("SDK.INVALID_ARGUMENT", "The supplied PCM WAVE does not match the saved source identity and audio layout.")
    with_asset = _append_validated_root_array_member(
        manifest.copy_bytes(), "assets", {"id": asset_id, "path": member_path, "purpose": "audioSource",
        "mediaType": "audio/wav", "sha256": supplied.sha256, "sizeBytes": supplied.byte_length}, limits.max_expanded_bytes,
    )
    with_binding = _append_validated_root_array_member(
        with_asset.copy_bytes(), "bindings", {"documentPath": path, "resourceKind": "productionAsset",
        "resourceId": resource_id, "assetId": asset_id}, limits.max_expanded_bytes,
    )
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(name, project.read_member(name)) for name in project.member_paths if name not in reserved]
    trailing.append((member_path, wav_bytes))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), with_binding,
                                 project.score.original, trailing, limits)
    reopened = inspect_edition_ostfp(output.copy_bytes(), limits)
    reopened.resolve_resource(path, "productionAsset", resource_id)
    return reopened.original
