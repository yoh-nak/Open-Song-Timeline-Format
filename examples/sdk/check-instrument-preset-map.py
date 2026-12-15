# SPDX-License-Identifier: MIT
"""Preflight a draft preset map using SDK 1.0 package and playback readers."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import re

from ostf_sdk import SdkError, inspect_edition_ostfp, inspect_ostfp_host_inventory, inspect_supplied_ostfp_external_asset
from preset_map_inputs import MAX_MAP, unique_object


patch = import_module("check-midi-patch-map")
files = import_module("check-soundfont-patch-handoff")
MAX_ASSET = 16_777_216


def require_fields(value, fields, pointer):
    if type(value) is not dict or value.keys() != set(fields.split()):
        raise SdkError("SDK.INVALID_STRUCTURE", "Unexpected or missing preset map fields.", pointer=pointer)


def read_map(mapping):
    require_fields(mapping, "format draft source destination", "")
    if mapping["format"] != "OSTF-Instrument-Preset-Map" or type(mapping["draft"]) is not int or mapping["draft"] != 1:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported instrument preset map.", pointer="/draft")
    source, destination = mapping["source"], mapping["destination"]
    require_fields(source, "scoreSha256 planId visitId trackId clipId eventId", "/source")
    require_fields(destination, "archiveSha256 renderer binding", "/destination")
    renderer, binding = destination["renderer"], destination["binding"]
    require_fields(renderer, "kind id", "/destination/renderer")
    kind = binding.get("kind") if isinstance(binding, dict) else None
    if kind == "bound-state":
        require_fields(binding, "kind channelId deviceId assetId sha256", "/destination/binding")
    elif kind == "external-bank-program":
        require_fields(binding, "kind assetId sha256 bank program", "/destination/binding")
        for name, maximum in (("bank", 16383), ("program", 127)):
            if type(binding[name]) is not int or not 0 <= binding[name] <= maximum:
                raise SdkError("SDK.INVALID_STRUCTURE", "Expected an integer Bank or Program in range.",
                               pointer=f"/destination/binding/{name}")
    else:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported preset binding.", pointer="/destination/binding/kind")
    for parent, values in (("/source", source), ("/destination/renderer", renderer),
                           ("/destination/binding", binding), ("/destination", {"archiveSha256": destination["archiveSha256"]})):
        for name, value in values.items():
            if name in ("bank", "program"):
                continue
            pattern = r"[0-9a-f]{64}" if name.lower().endswith("sha256") else r"\S{1,256}"
            if not isinstance(value, str) or not re.fullmatch(pattern, value):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid digest or identifier.", pointer=f"{parent}/{name}")
    return source, destination, renderer, binding


def preflight(source_archive, receiver_archive, mapping, allowed_renderer, asset=None):
    receipt, _ = prepare_binding(source_archive, receiver_archive, mapping, allowed_renderer, asset)
    return receipt


def prepare_binding(source_archive, receiver_archive, mapping, allowed_renderer, asset=None):
    source, destination, renderer, binding = read_map(mapping)
    external = binding["kind"] == "external-bank-program"
    supplied = {binding["assetId"]: asset} if external and asset is not None else {}
    project = inspect_edition_ostfp(source_archive, patch.LIMITS,
                                  external_assets=supplied if source_archive == receiver_archive else {})
    score_identity = project.score.original.identify().as_dict()
    if source["scoreSha256"] != score_identity["sha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The map refers to different Score bytes.", pointer="/source/scoreSha256")
    locator = (source["trackId"], source["clipId"], source["eventId"])
    selection, location, refusal = patch.inspect_patch_source(project, source["planId"], source["visitId"], locator=locator)
    if refusal is not None:
        return {"status": "refused", "selection": selection,
                "diagnostic": {"code": refusal, **location, "pointer": "/source", "cause": patch.CAUSES[refusal]}}, None
    if tuple(renderer[name] for name in ("kind", "id")) != allowed_renderer:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The receiver did not offer this renderer.", pointer="/destination/renderer")
    if patch.digest(receiver_archive) != destination["archiveSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The receiving archive differs from the map.", pointer="/destination/archiveSha256")
    receiver = inspect_edition_ostfp(receiver_archive, patch.LIMITS, external_assets=supplied)
    if external:
        declaration = next((row for row in inspect_ostfp_host_inventory(receiver)["externalAssets"]
                            if row["id"] == binding["assetId"]), None)
        if asset is None or declaration is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The declared external instrument asset is unavailable.",
                           pointer="/destination/binding/assetId")
        found = inspect_supplied_ostfp_external_asset(receiver, binding["assetId"], asset, MAX_ASSET)
        identity = found["identity"]
        if found["declaredSha256"] != binding["sha256"]:
            raise SdkError("SDK.STALE_ARTIFACT", "The map differs from the Manifest asset digest.",
                           pointer="/destination/binding/sha256")
    else:
        slots = receiver.inspect_production_device_chain(binding["channelId"])
        slot = next((item for item in slots if item.device_id == binding["deviceId"]), None)
        if (slot is None or slot.role != "instrument" or not slot.plugin or not slot.state or not slot.state_bytes
                or slot.state.status != "bound" or slot.state.asset_id != binding["assetId"]
                or (slot.plugin["format"], slot.plugin["pluginId"]) != allowed_renderer):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The mapped native device and bound state are unavailable.",
                           pointer="/destination/binding/deviceId")
        identity = slot.state_bytes.identify().as_dict()
        asset = slot.state_bytes.copy_bytes()
        if identity["sha256"] != binding["sha256"]:
            raise SdkError("SDK.STALE_ARTIFACT", "The map differs from the saved native state digest.",
                           pointer="/destination/binding/sha256")
    return {"status": "prepared", "scope": "preset-binding-only", "score": score_identity,
            "location": location, "selection": selection, "renderer": renderer, "binding": binding,
            "receiver": receiver.original.identify().as_dict(), "asset": identity}, asset


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("source", "receiver", "map"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--renderer", nargs=2, metavar=("KIND", "ID"), required=True)
    parser.add_argument("--asset", type=Path, help="Bytes already authorized by the receiving host")
    args = parser.parse_args()
    try:
        mapping = json.loads(files.read_bounded(args.map, MAX_MAP), object_pairs_hook=unique_object)
        archives = [files.read_bounded(path, patch.LIMITS.max_archive_bytes) for path in (args.source, args.receiver)]
        asset = files.read_bounded(args.asset, MAX_ASSET) if args.asset is not None else None
        result = preflight(*archives, mapping, tuple(args.renderer), asset)
    except SdkError as error:
        result = {"status": "refused", "diagnostic": {"code": error.diagnostic.code, "cause": error.diagnostic.message,
                                                      "pointer": error.pointer}}
        if hasattr(error, "asset_id"):
            result["diagnostic"]["targetId"] = error.asset_id
    except (OSError, ValueError) as error:
        result = {"status": "refused", "diagnostic": {"code": "SDK.INVALID_STRUCTURE", "cause": str(error)}}
    print(json.dumps(result, indent=2))
    return int(result["status"] != "prepared")


if __name__ == "__main__":
    raise SystemExit(main())
