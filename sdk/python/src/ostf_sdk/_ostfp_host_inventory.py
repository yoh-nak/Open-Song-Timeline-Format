"""Read the saved version combination and local bindings of an inspected OSTFP."""

from ._json import parse_json
from ._package import OstfpInspection
from . import ByteSequence, SdkError


def inspect_ostfp_host_inventory(project: OstfpInspection) -> dict[str, object]:
    """Return a host inventory without downloading or rewriting project content."""
    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
    assets = {asset["id"]: asset for asset in manifest["assets"]}
    bindings = []
    for binding in manifest["bindings"]:
        asset = assets[binding["assetId"]]
        bindings.append({**binding, "memberPath": asset["path"], "purpose": asset["purpose"],
                         "mediaType": asset["mediaType"], "sha256": asset["sha256"],
                         "byteLength": int(asset["sizeBytes"])})
    inventory = {
        "identity": project.original.identify().as_dict(),
        "packageVersion": manifest["packageVersion"],
        "score": manifest["score"],
        "documents": manifest["documents"],
        "assets": [{**asset, "sizeBytes": int(asset["sizeBytes"])} for asset in manifest["assets"]],
        "bindings": bindings,
        "externalAssets": manifest.get("externalAssets", []),
        "unresolvedExternalAssetIds": list(project.unresolved_external_asset_ids),
        "unboundResources": [
            {"documentPath": row.document_path, "resourceKind": row.resource_kind, "resourceId": row.resource_id}
            for row in project.unbound_resources
        ],
        "requiredOpaqueDocumentPaths": list(project.required_opaque_document_paths),
    }

    if project.history is not None:
        inventory["history"] = {
            "sourceHistoryId": project.history.source_history_id,
            "entries": [
                {"id": row.id, "path": row.path, "kind": row.kind, "formatVersion": row.format_version,
                 "sha256": row.sha256, "byteLength": row.byte_length}
                for row in project.history.entries
            ],
        }
    return inventory


def inspect_supplied_ostfp_external_asset(
    project: OstfpInspection, asset_id: str, source: bytes | bytearray, max_byte_length: int,
) -> dict[str, object]:
    """Check bytes supplied by a host after authorization, without fetching the URI."""
    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
    index, declaration = next(((index, asset) for index, asset in enumerate(manifest.get("externalAssets", []))
                               if asset["id"] == asset_id), (-1, None))
    if declaration is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a declared external asset ID.", pointer="/externalAssets")
    captured = ByteSequence.capture(source, max_byte_length)
    identity = captured.identify()
    declared_sha256 = declaration.get("sha256")
    if declared_sha256 is not None and identity.sha256 != declared_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Supplied external asset does not match its declared SHA-256.",
                       pointer=f"/externalAssets/{index}/sha256")
    return {"assetId": asset_id, "archiveIdentity": project.original.identify().as_dict(),
            "identity": identity.as_dict(), "declaredSha256": declared_sha256, "bytes": captured}
