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
from ostfp_handoff_preview import LIMITS, digest, mono_pcm16, pcm_window
from preset_map_inputs import read_bounded

probe = import_module("assess-retained-clap-state")
GAIN_RENDERER = probe.receiver.REFERENCE_GAIN_MAPPING["renderer"]


def location(path, pointer, target):
    return {"memberPath": path, "pointer": pointer, "targetId": target}


def refuse(code, cause, **details):
    return {"status": "refused", "code": code, "cause": cause, **details}


def prepare(source, pin, region_id):
    if digest(source) != pin:
        return refuse("SDK.STALE_ARTIFACT", "The selected OSTFP is different from the reviewed archive.",
                      targetId="archive", pointer="/originalIdentity/sha256"), None, ()
    project = inspect_edition_ostfp(source, LIMITS)
    report = {"format": "OSTF-NativeGainChainObservation-1", "sdkVersion": SDK_VERSION,
              "archiveIdentity": project.original.identify().as_dict(), "regionId": region_id}
    if project.required_opaque_document_paths:
        path = project.required_opaque_document_paths[0]
        return {**report, **refuse("HANDOFF_CHAIN_UNSUPPORTED", "A required companion needs a separate semantic review.",
                                   **location(path, "", region_id))}, None, ()
    placement = project.inspect_native_audio_region_placement(region_id, 4096)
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
        plan.append(({**device_location, "order": order, "savedState": slot.state_bytes.identify().as_dict()},
                     slot.state_bytes.copy_bytes()))
    asset = project.resolve_resource(path, "productionAsset", placement.source_asset_id)
    _, pcm = mono_pcm16(asset.copy_bytes(), rate)
    source_range, cropped = pcm_window(pcm, placement, rate)
    dry = b"".join(struct.pack("<f", sample / 32768) for sample, in struct.iter_unpack("<h", cropped))
    return {**report, "status": "prepared", "targetId": channel, "sampleRateHz": rate, "channelId": channel,
            "targetFrameRange": [first, end], "inputAssetFrameRange": source_range,
            "inputAssetIdentity": asset.identify().as_dict(), "inputFloat32Sha256": digest(dry)}, dry, plan


def observe(source, pin, region_id, host, module, peer=None):
    report, dry, plan = prepare(source, pin, region_id)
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
    parser.add_argument("--host", required=True, type=Path)
    parser.add_argument("--module", required=True, type=Path)
    parser.add_argument("--peer-wav", type=Path)
    args = parser.parse_args()
    try:
        report = observe(read_bounded(args.archive, LIMITS.max_archive_bytes), args.expected_archive_sha256,
                         args.region, args.host, args.module, args.peer_wav)
    except SdkError as error:
        report = refuse(error.diagnostic.code, error.diagnostic.message, pointer=error.pointer, targetId=args.region)
    except (ValueError, OSError) as error:
        report = refuse("HANDOFF_CHAIN_INPUT_UNAVAILABLE", str(error), targetId=args.region, pointer="/audioRegions")
    print(json.dumps(report, indent=2))
    peer_failed = args.peer_wav is not None and report.get("peerObservation", {}).get("status") != "verified"
    return int(report["status"] != "verified" or peer_failed)


if __name__ == "__main__":
    raise SystemExit(main())
