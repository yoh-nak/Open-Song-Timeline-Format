# SPDX-License-Identifier: MIT
"""Check a saved, static CLAP gain chain on one reviewed native audio region."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError, inspect_edition_ostfp
from ostf_sdk.validation import preflight_edition_ostfp
from ostfp_handoff_preview import LIMITS, digest, external_asset_paths, mono_pcm16, pcm_window, read_external_assets
from preset_map_inputs import read_bounded

probe = import_module("assess-retained-clap-state")
GAIN_RENDERER = probe.receiver.REFERENCE_GAIN_MAPPING["renderer"]


def location(path, pointer, target):
    return {"memberPath": path, "pointer": pointer, "targetId": target}


def refuse(code, cause, **details):
    return {"status": "refused", "code": code, "cause": cause, **details}


def prepare(source, pin, region_id, *, external_assets=None, preset_matches=None):
    if digest(source) != pin:
        return refuse("SDK.STALE_ARTIFACT", "The selected OSTFP is different from the reviewed archive.",
                      targetId="archive", pointer="/originalIdentity/sha256"), None, ()
    try:
        project = inspect_edition_ostfp(source, LIMITS, external_assets=external_assets)
    except SdkError as error:
        opening = preflight_edition_ostfp(source, LIMITS, external_assets=external_assets)
        findings = opening["findings"]
        finding = findings[0] if findings else {"code": error.diagnostic.code, "cause": error.diagnostic.message}
        return {"status": "refused", **finding, "findings": findings}, None, ()
    report = {"format": "OSTF-NativeGainChainObservation-1", "sdkVersion": SDK_VERSION,
              "archiveIdentity": project.original.identify().as_dict(), "regionId": region_id}
    if project.required_opaque_document_paths:
        path = project.required_opaque_document_paths[0]
        return {**report, **refuse("HANDOFF_CHAIN_UNSUPPORTED", "A required companion needs a separate semantic review.",
                                   **location(path, "", region_id))}, None, ()
    try:
        placement = project.inspect_native_audio_region_placement(region_id, 4096)
    except SdkError as error:
        manifest = probe.receiver.inventory_contract.load_json(project.read_member("manifest.json").copy_bytes())
        documents = manifest.get("documents", [])
        production_entry = next(((index, row) for index, row in enumerate(documents)
                                 if row["role"] == "productionSession"), None)
        if production_entry is None:
            where = location("manifest.json", "/documents", region_id)
        else:
            index, descriptor = production_entry
            path = descriptor["path"]
            if path in project.opaque_document_paths:
                where = location("manifest.json", f"/documents/{index}", region_id)
            else:
                where = location(path, error.pointer or "/audioRegions", region_id)
        return {**report, **refuse(error.diagnostic.code, error.diagnostic.message, **where)}, None, ()
    path = placement.document_path
    production = probe.receiver.inventory_contract.load_json(project.read_member(path).copy_bytes())
    index, region = next((index, row) for index, row in enumerate(production["audioRegions"]) if row["id"] == region_id)
    region_location = location(path, f"/audioRegions/{index}", region_id)
    rate = placement.sample_rate_hz
    first, end = placement.start.sample_frame, placement.end.sample_frame
    if (rate not in (48000, 96000) or placement.start.denominator != "1" or placement.end.denominator != "1"
            or end - first != placement.source_frame_count or region.get("mute") or region.get("gainDb", 0) != 0
            or region.get("fadeInTicks") or region.get("fadeOutTicks")):
        return {**report, **refuse("HANDOFF_CHAIN_REGION_UNSUPPORTED",
                                   "Use an integral native region at 48 or 96 kHz with unity gain and no fades.",
                                   **region_location)}, None, ()
    for key in ("automation", "sidechains", "audioTakeGroups", "audioModel"):
        if production.get(key):
            return {**report, **refuse("HANDOFF_CHAIN_UNSUPPORTED", "This static serial chain cannot apply the document feature.",
                                      **location(path, f"/{key}", region_id))}, None, ()
    channel = placement.channel_id
    channel_index = next(index for index, item in enumerate(production["channels"]) if item["id"] == channel)
    chain_location = location(path, f"/channels/{channel_index}/deviceIds", channel)
    slots = project.inspect_production_device_chain(channel)
    if not 1 <= len(slots) <= 8:
        return {**report, **refuse("HANDOFF_CHAIN_DEVICE_LIMIT", "Use one to eight saved device slots.",
                                   **chain_location)}, None, ()
    devices = {row["id"]: (index, row) for index, row in enumerate(production["devices"])}
    preset_matches = preset_matches or {}
    declarations = {}
    if preset_matches:
        manifest = probe.receiver.inventory_contract.load_json(project.read_member("manifest.json").copy_bytes())
        declarations = {row["id"]: (index, row) for index, row in enumerate(manifest.get("externalAssets", []))}
        active = {slot.device_id for slot in slots if slot.enabled and not slot.bypass}
        device_id = next((identifier for identifier in preset_matches if identifier not in active), None)
        if device_id is not None:
            return {**report, **refuse("HANDOFF_CHAIN_PRESET_TARGET_UNAVAILABLE",
                                       "Choose an active device in this channel for each preset match.",
                                       **{**chain_location, "targetId": device_id})}, None, ()
    plan = []
    for order, slot in enumerate(slots):
        device_index, device = devices[slot.device_id]
        device_location = location(path, f"/devices/{device_index}", slot.device_id)
        if not slot.enabled or slot.bypass:
            plan.append(({**device_location, "order": order,
                          "status": "bypassed" if slot.enabled else "disabled"}, None))
            continue
        expected = {"format": GAIN_RENDERER["kind"], "pluginId": GAIN_RENDERER["id"]}
        if slot.role != "effect" or slot.plugin != expected or device.get("rendererSelection") != "native":
            return {**report, **refuse("HANDOFF_CHAIN_DEVICE_UNSUPPORTED", "The slot requires another native adapter.",
                                       **device_location)}, None, ()
        if slot.state_bytes is None or not 0 < slot.state_bytes.byte_length <= 4096:
            return {**report, **refuse("HANDOFF_CHAIN_STATE_UNAVAILABLE", "The active slot requires bounded bound state.",
                                       **{**device_location, "pointer": device_location["pointer"] + "/stateAssetId"})}, None, ()
        row = {**device_location, "order": order, "savedState": slot.state_bytes.identify().as_dict()}
        preset_id = preset_matches.get(slot.device_id)
        if preset_id is not None:
            declaration_index, declaration = declarations.get(preset_id, (None, {}))
            pointer = f"/externalAssets/{declaration_index}" if declaration_index is not None else "/externalAssets"
            preset_location = {**location("manifest.json", pointer, preset_id), "deviceId": slot.device_id}
            if declaration.get("purpose") != "pluginPreset":
                return {**report, **refuse("HANDOFF_CHAIN_PRESET_UNDECLARED", "Choose a declared external plug-in preset.",
                                           **preset_location)}, None, ()
            try:
                preset = project.resolve_external_asset(preset_id)
            except SdkError as error:
                return {**report, **refuse(error.diagnostic.code, error.diagnostic.message, **preset_location)}, None, ()
            if preset.identify() != slot.state_bytes.identify():
                return {**report, **refuse("HANDOFF_CHAIN_PRESET_STATE_MISMATCH",
                                           "The verified external preset differs from this device's saved state.",
                                           **{**device_location, "pointer": device_location["pointer"] + "/stateAssetId"},
                                           externalAssetId=preset_id)}, None, ()
            row["verifiedPreset"] = {"assetId": preset_id, "identity": preset.identify().as_dict()}
        plan.append((row, slot.state_bytes.copy_bytes()))
    asset = project.resolve_resource(path, "productionAsset", placement.source_asset_id)
    _, pcm = mono_pcm16(asset.copy_bytes(), rate)
    source_range, cropped = pcm_window(pcm, placement, rate)
    dry = b"".join(struct.pack("<f", sample / 32768) for sample, in struct.iter_unpack("<h", cropped))
    return {**report, "status": "prepared", "targetId": channel, "sampleRateHz": rate, "channelId": channel,
            "targetFrameRange": [first, end], "inputAssetFrameRange": source_range,
            "inputAssetIdentity": asset.identify().as_dict(), "inputFloat32Sha256": digest(dry)}, dry, plan


def observe(source, pin, region_id, host, module, peer=None, *, external_assets=None, preset_matches=None):
    report, dry, plan = prepare(source, pin, region_id, external_assets=external_assets, preset_matches=preset_matches)
    if dry is None:
        return report
    rows = report["devices"] = []
    with TemporaryDirectory(prefix="ostf-gain-chain-") as folder:
        directory = Path(folder)
        staged, input_path, output_path = (directory / name for name in ("state.bin", "dry.f32", "rendered.f32"))
        for row, state in plan:
            if state is None:
                rows.append(row)
                continue
            staged.write_bytes(state)
            input_path.write_bytes(dry)
            output_path.unlink(missing_ok=True)
            command = [str(host.resolve()), str(module.resolve()), "--gain-offline-check",
                       str(staged), str(input_path), str(output_path), str(report["sampleRateHz"])]
            try:
                completed = subprocess.run(command, capture_output=True, timeout=20, check=True)
                result = json.loads(completed.stdout)
                if result not in ({"status": "state-refused"}, {"status": "state-restored", "offline": "refused"},
                                  {"status": "state-restored", "offline": "rendered"}):
                    raise ValueError("Unexpected reference host output.")
            except (OSError, ValueError, subprocess.SubprocessError):
                return {**report, **refuse("HANDOFF_NATIVE_PROBE_UNAVAILABLE",
                                           "The reference host did not report a result for the slot.", **row)}
            if result["status"] == "state-refused":
                return {**report, **refuse("HANDOFF_NATIVE_EFFECT_UNUSABLE", "The actual CLAP state load was refused.",
                                           **{**row, "pointer": row["pointer"] + "/stateAssetId"})}
            measured = probe.verify_offline(result, output_path, dry, state, report["sampleRateHz"])
            if measured["status"] != "verified":
                return {**report, **refuse(measured["code"], "The slot did not reproduce the expected static gain.", **row)}
            rows.append({**row, **measured})
            stereo = read_bounded(output_path, len(dry) * 2)
            dry = b"".join(stereo[offset:offset + 4] for offset in range(0, len(stereo), 8))
        stereo = b"".join(dry[offset:offset + 4] * 2 for offset in range(0, len(dry), 4))
        report.update(status="verified", outputFloat32Sha256=digest(stereo))
        if peer is not None:
            output_path.write_bytes(stereo)
            report["peerObservation"] = probe.verify_peer_wav(peer, report, output_path)
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--expected-archive-sha256", required=True)
    parser.add_argument("--region", required=True)
    parser.add_argument("--host", type=Path)
    parser.add_argument("--module", type=Path)
    parser.add_argument("--peer-wav", type=Path)
    parser.add_argument("--assess-only", action="store_true", help="Check input, order and saved states without running CLAP")
    parser.add_argument("--external-asset", nargs=2, action="append", default=[], metavar=("ID", "FILE"),
                        help="Locally authorized bytes for a declared Manifest external asset")
    parser.add_argument("--match-preset", nargs=2, action="append", default=[], metavar=("DEVICE_ID", "ASSET_ID"),
                        help="Check a declared CLAP preset against a specific device's bound saved state")
    args = parser.parse_args()
    if args.assess_only and args.peer_wav is not None:
        parser.error("--peer-wav requires an actual native render.")
    if not args.assess_only and (args.host is None or args.module is None):
        parser.error("Supply --host and --module to run the reference CLAP chain.")
    presets = dict(args.match_preset)
    if len(presets) != len(args.match_preset) or any(not key or not value for key, value in presets.items()):
        parser.error("Pass one nonempty external asset ID per device.")
    paths = external_asset_paths(parser, args.external_asset)
    try:
        source = read_bounded(args.archive, LIMITS.max_archive_bytes)
        pin = args.expected_archive_sha256
        if digest(source) != pin:
            report, _, _ = prepare(source, pin, args.region)
        else:
            assets = read_external_assets(paths)
            options = {"external_assets": assets, "preset_matches": presets}
            if args.assess_only:
                report, _, plan = prepare(source, pin, args.region, **options)
                if report["status"] == "prepared":
                    report["devices"] = [{**row, "status": row.get("status", "state-ready")} for row, _ in plan]
            else:
                report = observe(source, pin, args.region, args.host, args.module, args.peer_wav, **options)
    except SdkError as error:
        report = refuse(error.diagnostic.code, error.diagnostic.message, pointer=error.pointer,
                        targetId=getattr(error, "target_id", args.region))
    except (ValueError, OSError) as error:
        report = refuse("HANDOFF_CHAIN_INPUT_UNAVAILABLE", str(error), targetId=args.region, pointer="/audioRegions")
    print(json.dumps(report, indent=2))
    peer_failed = args.peer_wav is not None and report.get("peerObservation", {}).get("status") != "verified"
    return int(report["status"] != ("prepared" if args.assess_only else "verified") or peer_failed)


if __name__ == "__main__":
    raise SystemExit(main())
