# SPDX-License-Identifier: MIT
"""Stage and receive checked preset audition audio with the draft OSTFP freeze contract."""

from argparse import ArgumentParser
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile
import wave

from ostf_sdk import (
    OstfpLimits, SdkError, inspect_draft_ostfp_track_freezes, inspect_edition_ostfp,
    read_core_source_frame_positions, stage_draft_track_freeze, stage_draft_track_unfreeze,
)
from preset_map_inputs import MAX_MAP, read_bounded as read, unique_object

audio = import_module("check-instrument-preset-map-audio")
patch = import_module("check-midi-patch-map")
digest = patch.digest
LIMIT = 262_144
LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=8)
RENDER_ID = "preset-audition"
RENDER_PATH = f"assets/track-freeze/{RENDER_ID}.wav"
INVENTORY_LIMIT = 65_536
INVENTORY_FORMAT = "OSTF-PresetFallbackRendererInventory-1"
INPUT_LIMITS = {"source.ostfp": patch.LIMITS.max_archive_bytes, "native.ostfp": patch.LIMITS.max_archive_bytes,
                "native.map.json": MAX_MAP, "native.receipt.json": MAX_MAP}


def load_json(data):
    return json.loads(data, object_pairs_hook=unique_object)


def audition_score():
    # The DAW captures used a single acceptance note, so project that measured
    # input onto a linear Score rather than representing the entire source Visit.
    score = json.dumps({
        "format": "OSTF", "version": "6.0.0", "ppq": audio.RATE // 2,
        "song": {"title": "Mapped preset audition"},
        "timeline": {"duration": audio.FRAMES, "sections": [],
                     "tempoChanges": [{"at": 0, "bpm": 120}],
                     "meterChanges": [{"at": 0, "numerator": 4, "denominator": 4}]},
        "harmony": {"chords": [], "scales": []},
        "tracks": [{"id": "lead", "name": "Lead", "trackType": "melodic", "clips": [{
            "id": "audition", "start": 0, "duration": audio.FRAMES,
            "notes": [{"id": "note", "start": audio.START, "duration": audio.END - audio.START,
                       "pitch": 69, "velocity": 80}],
        }]}],
        "soundSlots": [], "lyrics": {"documents": [], "phrases": [], "units": [], "alignments": []}, "resources": [],
    }, separators=(",", ":")).encode("utf-8")
    ticks = [0, audio.START, audio.END, audio.FRAMES]
    clock = read_core_source_frame_positions(score, ticks, audio.RATE, len(score), 32)
    if [(point.source_tick, point.sample_frame, point.denominator) for point in clock] != [
        (tick, tick, "1") for tick in ticks
    ]:
        raise ValueError("The audition ticks differ from the measured frame positions.")
    return score


def audition_input(files):
    playback = import_module("check-instrument-preset-map-playback")
    archives = [files[name] for name in ("source.ostfp", "native.ostfp")]
    mapping, receipt = (load_json(files[name]) for name in ("native.map.json", "native.receipt.json"))
    current, native_state = playback.recheck(archives, mapping, receipt, ("clap", playback.native.PLUGIN_ID), None)
    if current["status"] != "prepared" or native_state is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The source Visit and native preset are unavailable.", pointer="/source")
    score = audition_score()
    live = playback.native.package(score, native_state, current["renderer"]["id"])
    return live, current


def freeze(live, wav, channel_id):
    return stage_draft_track_freeze(live, LIMITS, wav, channel_id=channel_id, render_asset_id=RENDER_ID,
                                   end_tick=audio.FRAMES, input_project_sha256=digest(live)).output.copy_bytes()


def stage(directory):
    evidence = import_module("check-instrument-preset-map-evidence")
    report, files = evidence.verify(directory)
    if "peerHostAudio" not in report:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected both saved host audition captures.", pointer="/hostAudio")
    live, binding = audition_input(files)
    wav = files["before.wav"]
    frozen = freeze(live, wav, binding["binding"]["channelId"])
    receipt = {"scope": "mapped-preset-audition-fallback", "frozenSha256": digest(frozen), "liveSha256": digest(live),
               "waveSha256": digest(wav), "pcmSha256": report["hostAudio"]["pcmSha256"]["before"],
               "sourceFrameRange": [0, audio.FRAMES], "sampleRateHz": audio.RATE, "preset": binding}
    return live, frozen, receipt


def renderer_availability(payload, renderer):
    if len(payload) > INVENTORY_LIMIT:
        raise SdkError("SDK.RESOURCE_LIMIT", "The renderer inventory exceeds its byte limit.", pointer="/inventory")
    try:
        inventory = load_json(payload)
    except ValueError as error:
        raise SdkError("SDK.INVALID_DOCUMENT", "The renderer inventory is not valid JSON.", pointer="/inventory") from error
    ids = inventory.get("rendererIds") if isinstance(inventory, dict) else None
    if (not isinstance(ids, list) or len(ids) > 4096
            or any(not isinstance(item, str) or not item or item != item.strip() or len(item) > 1024 for item in ids)
            or len(ids) != len(set(ids)) or inventory.get("format") != INVENTORY_FORMAT):
        raise SdkError("SDK.INVALID_DOCUMENT", "Expected a bounded renderer inventory with unique IDs.",
                       pointer="/inventory")
    if inventory.get("rendererKind") != renderer["kind"]:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The inventory does not cover the mapped renderer format.",
                       pointer="/inventory/rendererKind")
    status = "listed" if renderer["id"] in ids else "not-listed"
    return {"status": status, "renderer": renderer, "inventorySha256": digest(payload)}


def inspect_reviewed_freeze(frozen, channel, live_sha256):
    inspection = inspect_draft_ostfp_track_freezes(frozen, LIMITS)
    if len(inspection.records) != 1:
        raise SdkError("SDK.STALE_ARTIFACT", "Expected one saved audition freeze.", pointer="/trackFreezes")
    record, = inspection.records
    declaration = record.declaration
    if (record.issues or declaration.issues or declaration.channel_id != channel
            or declaration.render_asset_id != RENDER_ID or declaration.end_tick != audio.FRAMES
            or record.expected_frame_count != audio.FRAMES or declaration.input_project_sha256 != live_sha256):
        raise SdkError("SDK.STALE_ARTIFACT", "The saved freeze does not cover the mapped audition.", pointer="/trackFreezes")
    return inspection.production_path, declaration.render_asset_id


def open_frozen(frozen, receipt_bytes, expected_receipt_sha256, native_inventory):
    """Read the saved audition from the pinned OSTFP, using the receipt as authorization."""
    if digest(receipt_bytes) != expected_receipt_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The receipt differs from the reviewed handoff.", pointer="/handoff")
    receipt = load_json(receipt_bytes)
    if (digest(frozen) != receipt["frozenSha256"] or receipt["scope"] != "mapped-preset-audition-fallback"
            or receipt["sourceFrameRange"] != [0, audio.FRAMES] or receipt["sampleRateHz"] != audio.RATE):
        raise SdkError("SDK.STALE_ARTIFACT", "The saved audition or its time range changed.", pointer="/frozen")
    preset = receipt["preset"]
    binding = preset["binding"]
    renderer = preset["renderer"]
    channel = binding["channelId"]
    production_path, render_id = inspect_reviewed_freeze(frozen, channel, receipt["liveSha256"])

    staged = stage_draft_track_unfreeze(frozen, LIMITS, channel_id=channel,
                                        expected_project_sha256=receipt["frozenSha256"])
    project = inspect_edition_ostfp(staged.output.copy_bytes(), LIMITS)
    score = project.score.original.copy_bytes()
    slot, = project.inspect_production_device_chain(channel)
    if (slot.role != "instrument" or slot.device_id != binding["deviceId"] or slot.state is None
            or slot.state.status != "bound" or slot.state.asset_id != binding["assetId"]
            or not slot.plugin or (slot.plugin.get("format"), slot.plugin.get("pluginId")) != (renderer["kind"], renderer["id"])):
        raise SdkError("SDK.STALE_ARTIFACT", "The saved instrument does not match the reviewed binding.",
                       pointer="/preset/binding")
    state = slot.state_bytes.copy_bytes()
    if slot.state_bytes.identify().as_dict() != preset["asset"] or digest(state) != binding["sha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The saved instrument state differs from the reviewed state.",
                       pointer="/preset/asset")
    if score != audition_score():
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "This reference receiver expects the bounded audition Score.",
                       pointer="/score")
    wav = project.resolve_resource(production_path, "productionAsset", render_id).copy_bytes()
    if digest(wav) != receipt["waveSha256"] or digest(audio.read_capture(wav)) != receipt["pcmSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The retained render differs from the reviewed WAV.", pointer="/render")
    discovery = renderer_availability(native_inventory, renderer)
    native = discovery["status"] == "listed"
    report = {"status": "native-available" if native else "retained-audio", "nativeDiscovery": discovery,
              "frozenSha256": receipt["frozenSha256"], "stateSha256": binding["sha256"],
              "sourceFrameRange": receipt["sourceFrameRange"], "sampleRateHz": audio.RATE}
    if native:
        note, = load_json(score)["tracks"][0]["clips"][0]["notes"]
        report["auditionNote"] = {"pitch": note["pitch"], "velocity": note["velocity"],
                                  "frameRange": [note["start"], note["start"] + note["duration"]]}
    return report, state if native else wav


def receive(directory, handoff, expected_receipt_sha256, *, native_available=False, native_inventory=None):
    if native_available and native_inventory is not None:
        raise ValueError("Supply one source of native renderer availability.")
    receipt_bytes = read(handoff / "handoff.json", MAX_MAP)
    if digest(receipt_bytes) != expected_receipt_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The receipt differs from the reviewed handoff.", pointer="/handoff")
    receipt = load_json(receipt_bytes)
    inputs = {name: read(directory / name, limit) for name, limit in INPUT_LIMITS.items()}
    live, binding = audition_input(inputs)
    if (receipt["scope"] != "mapped-preset-audition-fallback" or receipt["preset"] != binding
            or receipt["liveSha256"] != digest(live)
            or receipt["sourceFrameRange"] != [0, audio.FRAMES] or receipt["sampleRateHz"] != audio.RATE):
        raise SdkError("SDK.STALE_ARTIFACT", "The mapped preset or audition input changed.", pointer="/preset")
    if read(handoff / "linear.ostfp", LIMIT) != live:
        raise SdkError("SDK.STALE_ARTIFACT", "The stored audition project differs from the mapped input.", pointer="/linear")
    frozen = read(handoff / "frozen.ostfp", LIMIT)
    if digest(frozen) != receipt["frozenSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The frozen package differs from the reviewed handoff.", pointer="/frozen")
    channel = binding["binding"]["channelId"]
    inspect_reviewed_freeze(frozen, channel, digest(live))
    with ZipFile(BytesIO(frozen)) as archive:
        wav = archive.read(RENDER_PATH)
    if (digest(wav) != receipt["waveSha256"] or digest(audio.read_capture(wav)) != receipt["pcmSha256"]
            or freeze(live, wav, channel) != frozen):
        raise SdkError("SDK.STALE_ARTIFACT", "The saved render or its dependencies changed.", pointer="/render")
    selection = {}
    if native_inventory is not None:
        observation = renderer_availability(native_inventory, binding["renderer"])
        selection["nativeDiscovery"] = observation
        native_available = observation["status"] == "listed"
    if native_available:
        return None, {"status": "native-available", "frozenSha256": receipt["frozenSha256"], **selection}
    return wav, {"status": "retained-audio", **receipt, **selection}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("--receive", type=Path, metavar="OUTPUT_WAV")
    parser.add_argument("--receipt-sha256")
    availability = parser.add_mutually_exclusive_group()
    availability.add_argument("--native-available", action="store_true")
    availability.add_argument("--native-inventory", type=Path, help="JSON inventory from the receiving host's renderer scan")
    args = parser.parse_args()
    if args.receive is None and (args.receipt_sha256 or args.native_available or args.native_inventory):
        parser.error("Receive options require --receive.")
    if args.receive is not None and not args.receipt_sha256:
        parser.error("--receive requires the independently recorded --receipt-sha256.")
    try:
        if args.receive is None:
            live, frozen, result = stage(args.evidence)
            receipt = (json.dumps(result, indent=2) + "\n").encode("utf-8")
            args.handoff.mkdir()
            for name, data in (("linear.ostfp", live), ("frozen.ostfp", frozen), ("handoff.json", receipt)):
                (args.handoff / name).write_bytes(data)
            result = {"status": "staged", "receiptSha256": digest(receipt), **result}
        else:
            inventory = read(args.native_inventory, INVENTORY_LIMIT) if args.native_inventory else None
            wav, result = receive(args.evidence, args.handoff, args.receipt_sha256, native_available=args.native_available,
                                  native_inventory=inventory)
            if wav is not None:
                with args.receive.open("xb") as output:
                    output.write(wav)
    except (EOFError, KeyError, OSError, TypeError, ValueError, wave.Error) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else "REFERENCE.PRESET_FALLBACK_REFUSED"
        print(json.dumps({"status": "refused", "code": code, "cause": str(error),
                          "pointer": error.pointer if isinstance(error, SdkError) else None}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
