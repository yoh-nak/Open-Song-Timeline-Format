"""Scope verification for an externally prepared Portable DSP fallback replacement."""

from dataclasses import dataclass

from . import ArtifactIdentity, ByteSequence, SdkError
from ._json import _equal_json, parse_json
from ._package import inspect_native_ostfp_draft
from ._zip import OstfpLimits


@dataclass(frozen=True, slots=True)
class DraftDspFallbackReplacement:
    base_identity: ArtifactIdentity
    alternative_id: str
    previous_asset_id: str
    asset_id: str
    output_identity: ArtifactIdentity
    output: ByteSequence


def verify_draft_dsp_fallback_replacement(
    source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str,
) -> DraftDspFallbackReplacement:
    """Validate one authored replacement and return the captured candidate for host commit."""
    base = inspect_native_ostfp_draft(source, limits)
    base_identity = base.original.identify()
    if base_identity != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Fallback replacement base has changed.")
    result = inspect_native_ostfp_draft(candidate, limits)

    def outside():
        return SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate changes data outside the Portable DSP fallback replacement scope.")

    def read(project, path):
        return parse_json(project.read_member(path).copy_bytes(), require_number_round_trip=True)

    before, after = read(base, "manifest.json"), read(result, "manifest.json")
    paths = {row["role"]: row["path"] for row in before["documents"]}
    production_path, dsp_path = paths.get("productionSession"), paths.get("dsp")
    if production_path is None or dsp_path is None:
        raise outside()
    old_production, production = read(base, production_path), read(result, production_path)
    old_dsp, dsp = read(base, dsp_path), read(result, dsp_path)
    old = next((row for row in old_dsp.get("renderAlternatives", []) if row["id"] == alternative_id), {})
    replacement = next((row for row in dsp.get("renderAlternatives", []) if row["id"] == alternative_id), {})
    old_id, new_id = old.get("audioAssetId"), replacement.get("audioAssetId")
    if not isinstance(old_id, str) or not isinstance(new_id, str) or old_id == new_id or not old.get("regionIds"):
        raise outside()
    old_assets = {row["id"]: row for row in old_production.get("assets", [])}
    if new_id in old_assets:
        raise outside()
    region_ids = set(old["regionIds"])
    for row in production.get("audioRegions", []):
        if row["id"] in region_ids:
            if row["sourceAssetId"] != new_id:
                raise outside()
            row["sourceAssetId"] = old_id
    asset_rows = production.get("assets", [])
    added = next((row for row in asset_rows if row["id"] == new_id), None)
    previous = old_assets.get(old_id)
    metadata = ("mediaType", "sampleRateHz", "frameCount", "audioChannels", "byteLength")
    if added is None or previous is None or any(not _equal_json(added.get(key), previous.get(key)) for key in metadata):
        raise outside()
    asset_rows.remove(added)
    replacement["audioAssetId"] = old_id
    dsp["productionSha256"] = old_dsp["productionSha256"]
    if not _equal_json(production, old_production) or not _equal_json(dsp, old_dsp):
        raise outside()

    binding = next((row for row in after["bindings"] if row["documentPath"] == production_path
                    and row["resourceKind"] == "productionAsset" and row["resourceId"] == new_id), None)
    if binding is None:
        raise outside()
    asset = next((row for row in after["assets"] if row["id"] == binding["assetId"]), None)
    base_paths = set(base.member_paths)
    if asset is None or asset.get("path") in base_paths or any(row["id"] == asset["id"] for row in before["assets"]):
        raise outside()
    after["bindings"].remove(binding)
    after["assets"].remove(asset)
    old_documents = {row["path"]: row for row in before["documents"]}
    for row in after["documents"]:
        if row["path"] in (production_path, dsp_path):
            row["sha256"] = old_documents[row["path"]]["sha256"]
    result_paths = set(result.member_paths)
    if not _equal_json(before, after) or result_paths != base_paths | {asset["path"]}:
        raise outside()
    for path in base_paths - {"manifest.json", production_path, dsp_path}:
        if base.read_member(path).identify() != result.read_member(path).identify():
            raise outside()
    previous_identity = base.resolve_resource(production_path, "productionAsset", old_id).identify()
    output_identity = result.resolve_resource(production_path, "productionAsset", new_id).identify()
    if previous_identity == output_identity:
        raise outside()
    return DraftDspFallbackReplacement(base_identity, alternative_id, old_id, new_id, output_identity, result.original)
