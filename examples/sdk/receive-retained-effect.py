# SPDX-License-Identifier: MIT
"""Prepare retained audio or bound native effect state for a receiving host."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import re
import wave

from ostf_sdk import SDK_VERSION, SdkError
from ostfp_handoff_preview import (
    LIMITS, PCM_FRAME_LIMIT, PRESET_LIMIT, ExternalAssetInputError, digest, external_asset_paths,
    inspect_preview, read_external_assets, write_new_handoff_file,
)
from preset_map_inputs import read_bounded

inventory_contract = import_module("check-instrument-preset-map-fallback")
REFERENCE_GAIN_MAPPING = {
    "renderer": {"kind": "clap", "id": "org.ostf.portable-dsp.gain-preview"},
    "sourceParameterId": "input-level", "parameterId": 0, "unit": "linearGain",
    "minimum": 0, "maximum": 2, "interpolation": "step",
}


def native_gain_plan(renderer, target, lane, mapping, start, frame_count):
    if (not isinstance(mapping, dict) or renderer != REFERENCE_GAIN_MAPPING["renderer"]
            or target.get("parameterId") != REFERENCE_GAIN_MAPPING["sourceParameterId"]
            or type(mapping.get("parameterId")) is not int
            or any(type(mapping.get(field)) not in (int, float) for field in ("minimum", "maximum"))):
        return None
    interpolation = mapping.get("interpolation")
    plan = {"laneId": lane.get("laneId"), "clock": "project-audio-frame", "parameter": mapping}
    if interpolation == "step" and mapping == REFERENCE_GAIN_MAPPING and "steps" in lane:
        steps = [{"frame": 0, "linearGain": lane["initialGain"]}, *lane["steps"]]
        return {**plan, "points": [{"frame": start + point["frame"], "value": point["linearGain"],
                                    "normalizedValue": point["linearGain"] / 2} for point in steps]}
    if interpolation == "linear" and "segments" in lane:
        required = {**REFERENCE_GAIN_MAPPING, "interpolation": "linear", "delivery": "sample-hold-per-frame"}
        limit = mapping.get("maxEvents")
        if type(limit) is not int or not 1 <= limit <= PCM_FRAME_LIMIT or mapping != {**required, "maxEvents": limit}:
            return None
        if frame_count > limit:
            raise SdkError("SDK.RESOURCE_LIMIT", "The adapter's declared event budget cannot cover the linear lane.",
                           pointer="/automation/0")
        segments = [{**row, "startFrame": start + row["startFrame"], "endFrame": start + row["endFrame"]}
                    for row in lane["segments"]]
        return {**plan, "segments": segments, "eventCount": frame_count}
    return None


def assess_native_failure(inventory_bytes, discovery, preview, slot):
    # The scan describes discovery. A separate host observation describes failed restoration.
    inventory = inventory_contract.load_json(inventory_bytes)
    if "nativeEffectFailure" not in inventory:
        return None
    target = inventory["nativeEffectFailure"]
    pointer = "/inventory/nativeEffectFailure"
    if (not isinstance(target, dict)
            or target.keys() != {"archiveSha256", "deviceId", "reason"}
            or not isinstance(target["archiveSha256"], str)
            or not re.fullmatch(r"[0-9a-f]{64}", target["archiveSha256"])
            or not isinstance(target["deviceId"], str) or not target["deviceId"]
            or target["reason"] not in ("load-failed", "state-restore-failed", "routing-unsupported")):
        raise SdkError("SDK.INVALID_DOCUMENT", "Expected a host failure for one saved effect.", pointer=pointer)
    if (target["archiveSha256"] != preview["archiveIdentity"]["sha256"]
            or target["deviceId"] != slot.device_id or discovery["status"] != "listed"):
        raise SdkError("SDK.STALE_ARTIFACT", "The host failure does not match the reviewed archive and listed effect.",
                       pointer=pointer)
    return {"code": "HANDOFF_NATIVE_EFFECT_UNUSABLE", "targetId": slot.device_id,
            "pointer": pointer, "reason": target["reason"],
            "cause": "The receiving host reported that the saved effect could not be restored."}


def prepare(source, receipt_bytes, expected_receipt_sha256, inventory_bytes, *, external_preset=None, external_assets=None,
            select_native=False, automation_mapping=None, expected_archive_sha256=None):
    if expected_archive_sha256 is not None:
        if len(source) > LIMITS.max_archive_bytes or len(receipt_bytes) > 65_536:
            raise SdkError("SDK.RESOURCE_LIMIT", "The reviewed archive or receipt exceeds the receiver's byte limit.")
        source, receipt_bytes = bytes(source), bytes(receipt_bytes)
        if digest(source) != expected_archive_sha256:
            return {"status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                    "pointer": "/originalIdentity/sha256",
                    "cause": "The archive changed since the previous assessment."}, None
    if digest(receipt_bytes) != expected_receipt_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The handoff receipt does not match the reviewed bytes.", pointer="/receipt")
    receipt = inventory_contract.load_json(receipt_bytes)
    subjects = receipt["subjects"]
    reviewed_receipt = receipt_bytes if expected_archive_sha256 is not None and not select_native else None
    preview, payload, project = inspect_preview(source, subjects, subjects["coverage"], check_portable_render=True,
                                                external_preset=external_preset, external_assets=external_assets,
                                                reviewed_receipt_bytes=reviewed_receipt)
    if payload is None:
        return preview, None
    slot, = project.inspect_production_device_chain(subjects["coverage"]["sourceChannelId"])
    renderer = {"kind": slot.plugin["format"], "id": slot.plugin["pluginId"]}
    discovery = inventory_contract.renderer_availability(inventory_bytes, renderer)
    try:
        native_failure = assess_native_failure(inventory_bytes, discovery, preview, slot)
    except SdkError as error:
        return {"status": "refused", "code": error.diagnostic.code, "targetId": slot.device_id,
                "pointer": error.pointer, "cause": error.diagnostic.message}, None
    if select_native and native_failure is not None:
        return {**native_failure, "status": "refused", "nativeDiscovery": discovery}, None
    if select_native:
        production = inventory_contract.load_json(project.read_member("production.json").copy_bytes())
        index, device = next((index, row) for index, row in enumerate(production["devices"]) if row["id"] == slot.device_id)
        location = {"targetId": slot.device_id, "memberPath": "production.json", "nativeDiscovery": discovery}
        if discovery["status"] != "listed":
            return {**location, "status": "refused", "code": "HANDOFF_NATIVE_EFFECT_NOT_LISTED",
                    "pointer": f"/devices/{index}/plugin", "cause": "The receiving scan does not list the saved effect."}, None
        if production.get("sidechains"):
            return {**location, "status": "refused", "code": "HANDOFF_NATIVE_MAPPING_UNSUPPORTED",
                    "pointer": "/sidechains", "cause": "The native adapter still needs to map the saved sidechain routing."}, None
        if slot.role != "effect" or not slot.enabled or slot.bypass or device.get("rendererSelection") != "native":
            return {**location, "status": "refused", "code": "HANDOFF_NATIVE_ROUTE_UNSUPPORTED",
                    "pointer": f"/devices/{index}", "cause": "Expected an enabled native effect on the saved source route."}, None
        state = slot.state_bytes.copy_bytes()
        start, end = preview["sourceClockBoundaries"][0], preview["sourceClockBoundaries"][-1]
        plan = {}
        if production.get("automation") or automation_mapping is not None:
            lane = preview["portableRender"].get("automation", {})
            target = production["automation"][0]["target"] if production.get("automation") else {}
            try:
                mapped = native_gain_plan(renderer, target, lane, automation_mapping,
                                          start["sampleFrame"], end["sampleFrame"] - start["sampleFrame"])
            except SdkError as error:
                return {**location, "status": "refused", "code": error.diagnostic.code,
                        "pointer": error.pointer, "cause": error.diagnostic.message}, None
            if mapped is None:
                return {**location, "status": "refused", "code": "HANDOFF_NATIVE_MAPPING_UNSUPPORTED",
                        "pointer": "/automation", "cause": "Expected a checked gain lane and a compatible automation delivery map."}, None
            plan["automationPlan"] = mapped
        asset_fields = ["suppliedPreset"]
        if external_assets:
            asset_fields.extend(("verifiedExternalAssets", "resourceBindingFindings", "externalAssetFindings"))
        return {**location, "status": "native-state-ready", "pointer": f"/devices/{index}/stateAssetId",
                "archiveIdentity": preview["archiveIdentity"], "receiptSha256": expected_receipt_sha256,
                "savedState": slot.state_bytes.identify().as_dict(),
                "inputIdentity": subjects["input"], "inputAssetFrameRange": preview["portableRender"]["inputAssetFrameRange"],
                "targetFrameRange": [start["sampleFrame"], end["sampleFrame"]],
                "sampleRateHz": preview.get("sampleRateHz", 48000), "sourceAudioChannels": 1,
                "coverage": preview["coverage"],
                "requiresHostStateLoad": True, "requiresHostRouting": True, **plan,
                **{key: preview[key] for key in asset_fields if key in preview}}, state
    if discovery["status"] == "listed" and native_failure is None:
        return {"status": "refused", "code": "HANDOFF_NATIVE_EFFECT_LISTED", "nativeDiscovery": discovery,
                "targetId": slot.device_id, "cause": "This receiver exports only for an unavailable native effect."}, None
    production = inventory_contract.load_json(project.read_member("production.json").copy_bytes())
    device_index = next(index for index, row in enumerate(production["devices"]) if row["id"] == slot.device_id)
    source_range = preview["sourceClockBoundaries"]
    return {**preview, "receiptSha256": expected_receipt_sha256, "nativeDiscovery": discovery,
            "targetFrameRange": [source_range[0]["sampleFrame"], source_range[-1]["sampleFrame"]],
            "savedState": slot.state_bytes.identify().as_dict(), "wavSha256": digest(payload),
            "retainedRenderSubjects": {name: subjects[name]
                                       for name in ("score", "production", "dsp", "input", "settings", "retainedWav")},
            "nativeEffectDiagnostic": native_failure or {"code": "HANDOFF_NATIVE_EFFECT_NOT_LISTED", "targetId": slot.device_id,
                                       "memberPath": "production.json", "pointer": f"/devices/{device_index}/plugin",
                                       "cause": "The receiving scan does not list the saved native effect."}}, payload


def delivery_assessment(source, receipt, inventory, preset, assets, mapping, *, native, payload):
    """Identify the exact reviewed delivery, without recording host-local paths."""

    def identify(data):
        return {"sha256": digest(data), "byteLength": len(data)}

    record = {
        "format": "OSTF-RetainedEffectDelivery-1",
        "sdkVersion": SDK_VERSION,
        "operation": "native-state" if native else "retained-audio",
        "archive": identify(source),
        "receipt": identify(receipt),
        "inventory": identify(inventory),
        "preset": identify(preset) if preset is not None else None,
        "externalAssets": {key: identify(data) for key, data in sorted(assets.items())},
        "automationMapping": identify(mapping) if mapping is not None else None,
        "payload": identify(payload),
    }
    data = json.dumps(record, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode("ascii")
    return {**record, "sha256": digest(data)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--expected-archive-sha256",
                        help="Archive SHA-256 from the receiving host's opening assessment")
    parser.add_argument("--inventory", required=True, type=Path)
    parser.add_argument("--expected-assessment-sha256",
                        help="Reuse a delivery assessment only if every checked input and the payload still match")
    parser.add_argument("--external-preset", type=Path, help="Locally authorized bytes for the declared preset")
    parser.add_argument("--external-asset", nargs=2, action="append", default=[], metavar=("ID", "FILE"),
                        help="Locally authorized bytes for a manifest asset ID. Repeat for each supplied asset.")
    parser.add_argument("--native-automation-map", type=Path, help="Verified native mapping for one gain lane")
    parser.add_argument("--assess-native", action="store_true", help="Use the native-state route during assessment")
    destination = parser.add_mutually_exclusive_group(required=True)
    destination.add_argument("--assess-only", action="store_true",
                             help="Check delivery eligibility and report the payload digest without writing a file")
    destination.add_argument("--assess-routes", action="store_true",
                             help="Check retained audio and native-state delivery independently without writing output")
    destination.add_argument("--output", type=Path, help="New retained WAV for a missing effect")
    destination.add_argument("--native-state-output", type=Path, help="New opaque state file for a listed effect")
    args = parser.parse_args()
    for flag, pin in (("--receipt-sha256", args.receipt_sha256),
                      ("--expected-archive-sha256", args.expected_archive_sha256),
                      ("--expected-assessment-sha256", args.expected_assessment_sha256)):
        if pin is not None and not re.fullmatch(r"[0-9a-f]{64}", pin):
            parser.error(f"{flag} requires a lowercase SHA-256 digest.")
    if args.assess_native and not args.assess_only:
        parser.error("--assess-native requires --assess-only.")
    native = args.assess_native or args.native_state_output is not None
    if args.native_automation_map is not None and not (native or args.assess_routes):
        parser.error("--native-automation-map requires --native-state-output, --assess-native or --assess-routes.")
    if args.assess_routes and args.expected_assessment_sha256 is not None:
        parser.error("Use --expected-assessment-sha256 when confirming a single delivery.")
    asset_paths = external_asset_paths(parser, args.external_asset)
    try:
        source = read_bounded(args.archive, LIMITS.max_archive_bytes)
        if args.expected_archive_sha256 is not None and digest(source) != args.expected_archive_sha256:
            report = {"status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                      "pointer": "/originalIdentity/sha256",
                      "cause": "The archive changed since the previous assessment."}
            print(json.dumps(report, indent=2))
            return 1
        receipt = read_bounded(args.receipt, 65536)
        inventory = read_bounded(args.inventory, inventory_contract.INVENTORY_LIMIT)
        mapping = (read_bounded(args.native_automation_map, 4096)
                   if args.native_automation_map is not None and not args.assess_routes else None)
        preset = read_bounded(args.external_preset, PRESET_LIMIT) if args.external_preset is not None else None
        assets = read_external_assets(asset_paths)
        if args.assess_routes:
            routes = {}
            for name, select_native in (("retainedAudio", False), ("nativeState", True)):
                mapping = None
                try:
                    if select_native and args.native_automation_map is not None:
                        mapping = read_bounded(args.native_automation_map, 4096)
                        automation = inventory_contract.load_json(mapping)
                    else:
                        automation = None
                except (OSError, TypeError, ValueError) as error:
                    if isinstance(error, SdkError):
                        code, cause = error.diagnostic.code, error.diagnostic.message
                    elif isinstance(error, OSError):
                        code, cause = "SDK.UNRESOLVED_RESOURCE", "The native automation map could not be read."
                    else:
                        code, cause = "SDK.INVALID_DOCUMENT", "The native automation map is not valid JSON."
                    routes[name] = {"status": "refused", "code": code, "targetId": "automationMapping",
                                    "pointer": "/automation", "cause": cause}
                    continue
                route, payload = prepare(source, receipt, args.receipt_sha256, inventory, external_preset=preset,
                                         external_assets=assets, select_native=select_native,
                                         expected_archive_sha256=args.expected_archive_sha256, automation_mapping=automation)
                if payload is not None:
                    route["assessment"] = delivery_assessment(source, receipt, inventory, preset, assets, mapping,
                                                               native=select_native, payload=payload)
                    route["delivery"] = "assessment-only"
                routes[name] = route
            print(json.dumps({"format": "OSTF-RetainedEffectRoutes-1", "sdkVersion": SDK_VERSION,
                              "status": "assessed", "archiveIdentity": {"sha256": digest(source), "byteLength": len(source)},
                              "routes": routes}, indent=2))
            return 0
        report, payload = prepare(source, receipt, args.receipt_sha256, inventory,
                                  external_preset=preset, external_assets=assets,
                                  select_native=native, expected_archive_sha256=args.expected_archive_sha256,
                                  automation_mapping=inventory_contract.load_json(mapping) if mapping is not None else None)
        if payload is not None and (args.assess_only or args.expected_assessment_sha256 is not None):
            assessment = delivery_assessment(source, receipt, inventory, preset, assets, mapping,
                                             native=native, payload=payload)
            if args.expected_assessment_sha256 is not None and assessment["sha256"] != args.expected_assessment_sha256:
                print(json.dumps({"status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": report["targetId"],
                                  "pointer": "/assessment/sha256",
                                  "cause": "The checked delivery changed since the previous assessment."}, indent=2))
                return 1
            report["assessment"] = assessment
        if payload is not None and args.assess_only:
            report["delivery"] = "assessment-only"
        elif payload is not None:
            write_new_handoff_file(args.output or args.native_state_output, payload)
    except (EOFError, KeyError, OSError, TypeError, ValueError, wave.Error) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else "HANDOFF_RECEIVE_REFUSED"
        if isinstance(error, FileExistsError):
            code = "HANDOFF_OUTPUT_EXISTS"
        report = {"status": "refused", "code": code, "cause": str(error),
                  "pointer": error.pointer if isinstance(error, SdkError) else None}
        if isinstance(error, ExternalAssetInputError):
            report["targetId"] = error.target_id
            if isinstance(error.__cause__, OSError):
                report["code"] = "HANDOFF_RECEIVE_REFUSED"
        payload = None
    print(json.dumps(report, indent=2))
    return int(payload is None)


if __name__ == "__main__":
    raise SystemExit(main())
