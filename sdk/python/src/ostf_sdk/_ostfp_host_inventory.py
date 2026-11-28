"""Read the saved version combination and local bindings of an inspected OSTFP."""

from ._json import parse_json
from ._package import OstfpInspection


def inspect_ostfp_host_inventory(project: OstfpInspection) -> dict[str, object]:
    """Return a host inventory without downloading or rewriting project content."""
    manifest = parse_json(project.read_member("manifest.json").copy_bytes(), require_number_round_trip=True)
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
