"""Verify a DAW's exported OSTFP checkpoints and isolated freeze signal captures."""

import argparse
from array import array
from copy import deepcopy
from hashlib import file_digest, sha256
from io import BytesIO
import json
from math import isclose
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from wave import Error as WaveError, open as open_wave

from ostf_sdk import OstfpLimits, SdkError, inspect_draft_ostfp_track_freezes
from ostf_sdk._package import _open_draft_track_freeze_archive

LIMIT = 2_000_000
LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=32)
STAGES = ("live", "frozen", "mixed", "stale", "unfrozen", "undo")
EDIT_STAGES = ("edit-denied", "compound-failed", "compound-edit", "compound-undo", "compound-redo")
RESTORE_STAGES = ("stale", "undo", "edit-denied", "compound-failed", "compound-undo")
STEMS = ("pre-fader", "pre-send", "post-send", "master")
RATE = 12000
CAPTURE_INTERVALS = {"midi": (61440, 360000), "audio": (3840, 22500)}
TOLERANCE = 2  # PCM16 units, allowing independent quantization at each capture point.


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    require(len(data) <= LIMIT, f"{path.name}: capture exceeds {LIMIT} bytes")
    return data


def pcm16(data, name, frames=None):
    with open_wave(BytesIO(data), "rb") as wav:
        require((wav.getnchannels(), wav.getsampwidth(), wav.getframerate()) == (1, 2, RATE),
                f"{name}: expected mono PCM16 at {RATE} Hz")
        count = wav.getnframes()
        require(frames is None or count == frames, f"{name}: expected {frames} frames")
        samples = array("h", wav.readframes(count))
    require(len(samples) == count, f"{name}: PCM is truncated")
    return samples


def compare(actual, expected, name):
    for frame, (observed, target) in enumerate(zip(actual, expected, strict=True)):
        if abs(observed - target) > TOLERANCE:
            raise ValueError(f"{name}: frame {frame} has {observed}, expected {target:g}")


def production_view(project, path, added_asset=None):
    production = json.loads(project.read_member(path).copy_bytes())
    production.pop("trackFreezes", None)
    production.setdefault("assets", [])
    if added_asset is not None:
        production["assets"] = [row for row in production["assets"] if row["id"] != added_asset]
    return production


def manifest_view(project, path, render_id):
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    document = next(row for row in manifest["documents"] if row["path"] == path)
    document.pop("sha256")
    if render_id is not None:
        bindings = [row for row in manifest["bindings"]
                    if (row["documentPath"], row["resourceKind"], row["resourceId"])
                    == (path, "productionAsset", render_id)]
        require(len(bindings) == 1, "expected one Manifest binding for the new render")
        binding, = bindings
        manifest["bindings"].remove(binding)
        assets = [row for row in manifest["assets"] if row["id"] == binding["assetId"]]
        require(len(assets) == 1, "expected one Manifest asset for the new render")
        asset, = assets
        manifest["assets"].remove(asset)
        return manifest, {asset["path"]}
    return manifest, set()


def expected_recording(project, path, production, channel_id, frames):
    """Resolve a single native region and map its source offset to the capture clock."""
    score = json.loads(project.score.original.copy_bytes())
    require(score["ppq"] == 960 and score["timeline"]["tempoChanges"] == [{"at": 0, "bpm": 128}],
            "live: audio capture requires a fixed 128 BPM at 960 PPQ")
    regions = [region for region in production.get("audioRegions", []) if region["channelId"] == channel_id]
    require(len(regions) == 1, "live: expected one audio region on the selected channel")
    region, = regions
    require(region["playbackMode"] == "native" and not region["mute"] and region["gainDb"] == 0,
            "live: expected an unmuted native region at unity gain")
    # With this clock, one tick is exactly 375/64 frames.
    start, remainder = divmod(region["startTick"] * 375, 64)
    length, length_remainder = divmod(region["durationTicks"] * 375, 64)
    require(not remainder and not length_remainder and length == region["sourceFrameCount"]
            and start + length <= frames, "live: region must map one-to-one to whole frames inside the capture")
    asset = project.resolve_resource(path, "productionAsset", region["sourceAssetId"])
    values = pcm16(asset.copy_bytes(), "original region source")
    begin = region["sourceStartFrame"]
    require(begin + length <= len(values), "live: region exceeds the original WAV")
    return array("h", [0]) * start + values[begin:begin + length] + array("h", [0]) * (frames - start - length)


def edit_lane_index(production, slots, track_kind, device_id):
    expected = ["instrument", "effect"] if track_kind == "midi" else ["effect"]
    require([slot.role for slot in slots] == expected and slots[-1].device_id == device_id
            and not slots[-1].enabled and all(not slot.bypass for slot in slots)
            and all(slot.enabled for slot in slots[:-1]),
            "live: expected the selected polarity insert to be disabled at the end of the device chain")
    lanes = [(index, lane) for index, lane in enumerate(production.get("automation", []))
             if lane["target"].get("kind") == "deviceControl" and lane["target"].get("deviceId") == device_id]
    require(len(lanes) == 1, "live: expected one device-control lane for the selected insert")
    index, lane = lanes[0]
    require(lane["target"] == {"kind": "deviceControl", "deviceId": device_id, "parameter": "enabled"}
            and lane["valueType"] == "boolean" and lane["interpolation"] == "step"
            and lane["points"] == [{"atTick": 0, "value": False}]
            and type(lane["points"][0]["value"]) is bool,
            "live: expected a boolean enabled step lane with one false point at tick zero")
    return index


def verify_edit_trace(trace, hashes):
    rows = trace.get("stages") if isinstance(trace, dict) else None
    stages = ("undo", *EDIT_STAGES)
    require(isinstance(rows, list) and len(rows) == len(stages), "device edit trace: wrong stage count")
    outcomes = ("baseline", "rejected", "rejected", "saved", "saved", "saved")
    for index, (stage, outcome, row) in enumerate(zip(stages, outcomes, rows, strict=True)):
        require(isinstance(row, dict) and row.get("stage") == stage and row.get("outcome") == outcome
                and row.get("projectSha256") == hashes[f"{stage}.ostfp"],
                f"device edit trace: wrong outcome or ZIP identity at {stage}")
        revisions = (row.get("projectRevision"), row.get("storageRevision"))
        require(all(type(value) is int and value >= 0 for value in revisions),
                f"device edit trace: invalid revision at {stage}")
        if index:
            increment = int(outcome == "saved")
            require(revisions == tuple(value + increment for value in previous),
                    f"device edit trace: unexpected revision change at {stage}")
        previous = revisions


def capture_stages(device_edit):
    return (*STAGES, *EDIT_STAGES) if device_edit is not None else STAGES


def capture_request(channel_id, track_kind, device_edit):
    end_tick, frames = CAPTURE_INTERVALS[track_kind]
    return {
        "mode": "track-freeze", "captureVersion": 2 if device_edit is not None else 1,
        "trackKind": track_kind, "channelId": channel_id,
        **({"deviceId": device_edit} if device_edit is not None else {}),
        "sourceInterval": {"startTick": 0, "endTick": end_tick, "ppq": 960, "bpm": 128},
        "pcm": {"sampleRateHz": RATE, "channels": 1, "bitsPerSample": 16, "frameCount": frames},
        "stages": capture_stages(device_edit), "stems": STEMS,
        **({"deviceEditTrace": "device-edits.json"} if device_edit is not None else {}),
    }


def run_adapter(adapter, arguments, directory, request, timeout):
    adapter = adapter.resolve(strict=True)
    with adapter.open("rb") as stream:
        identity = file_digest(stream, "sha256").hexdigest()
    if directory.exists():
        require(directory.is_dir() and not any(directory.iterdir()), "Adapter capture directory must be empty.")
    else:
        directory.mkdir()
    encoded = json.dumps(request, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"
    command = [sys.executable, str(adapter)] if adapter.suffix.lower() == ".py" else [str(adapter)]
    with TemporaryDirectory(prefix="ostf-freeze-request-") as scratch:
        request_path = Path(scratch) / "case.json"
        request_path.write_bytes(encoded)
        subprocess.run([*command, *arguments, str(request_path), str(directory.resolve())],
                       check=True, timeout=timeout)
    return {"adapterSha256": identity, "captureRequestSha256": sha256(encoded).hexdigest(), "captureRequest": request}


def verify_capture(directory, channel_id, track_kind="midi", device_edit=None):
    end_tick, frames = CAPTURE_INTERVALS[track_kind]
    channel_kind = "track" if track_kind == "midi" else "audioTrack"
    hashes = {}

    def capture(name):
        content = read(directory / name)
        hashes[name] = sha256(content).hexdigest()
        return content

    def stem(stage, kind):
        name = f"{stage}-{kind}.wav"
        return pcm16(capture(name), name, frames)

    render_id = None
    for stage in capture_stages(device_edit):
        package = capture(f"{stage}.ostfp")
        project = _open_draft_track_freeze_archive(package, LIMITS)
        inspection = inspect_draft_ostfp_track_freezes(package, LIMITS)
        path = inspection.production_path
        require(path is not None, f"{stage}: no Production Session")
        frozen = stage in ("frozen", "mixed", *RESTORE_STAGES)
        if frozen:
            require(len(inspection.records) == 1, f"{stage}: expected exactly one freeze record")
            record = inspection.records[0]
            declaration = record.declaration
            require(not record.issues and not declaration.issues and declaration.channel_id == channel_id
                    and declaration.end_tick == end_tick
                    and declaration.input_project_sha256 == hashes["live.ostfp"],
                    f"{stage}: invalid freeze record, input revision or interval")
            if stage == "frozen":
                render_id = declaration.render_asset_id
            require(declaration.render_asset_id == render_id, f"{stage}: freeze render ID changed")
        else:
            require(not inspection.records, f"{stage}: expected a live track")

        if stage == "live":
            original_project = project
            expected_mixer = production_view(project, path)
            original_manifest, _ = manifest_view(project, path, None)
            original_members = set(project.member_paths)
            playback = project.inspect_playback_at(0)
            slots = project.inspect_production_device_chain(channel_id)
            if device_edit is not None:
                lane_index = edit_lane_index(expected_mixer, slots, track_kind, device_edit)
            elif track_kind == "midi":
                require([slot.role for slot in slots] == ["instrument", "effect"]
                        and all(slot.enabled and not slot.bypass for slot in slots),
                        "live: expected an active instrument followed by one active insert")
            else:
                require(not slots, "live: audio capture expects an empty device chain")
            if track_kind == "audio":
                recording = expected_recording(project, path, expected_mixer, channel_id, frames)
        else:
            require(project.score.original == original_project.score.original, f"{stage}: Score bytes changed")
            require(path == original_path, f"{stage}: Production path changed")
            manifest, added = manifest_view(project, path, render_id)
            require(manifest == original_manifest and not (added & original_members)
                    and set(project.member_paths) == original_members | added, f"{stage}: unexpected Manifest or ZIP members")
            for member in original_members - {"manifest.json", path}:
                require(project.read_member(member) == original_project.read_member(member),
                        f"{stage}: original member changed: {member}")
        current = production_view(project, path, render_id)
        channel = next((row for row in current["channels"] if row["id"] == channel_id), None)
        require(channel is not None and channel["kind"] == channel_kind and channel["audioChannels"] == 1,
                f"{stage}: expected a mono {track_kind} track")
        gain = 1.0 if stage in ("live", "frozen") else 0.5
        require(isclose(10 ** (channel["gainDb"] / 20), gain), f"{stage}: wrong saved fader gain")
        if stage == "live":
            original_path = path
            require(not project.production_routing.issues, "live: invalid routing")
            routes = [edge for edge in playback.routing.edges if edge.source_channel_id == channel_id]
            sends = [edge for edge in routes if edge.kind == "send" and edge.gate == "passes"]
            require(sorted(edge.tap_point or "" for edge in sends) == ["postFader", "preFader"]
                    and len({edge.target_channel_id for edge in sends}) == 1
                    and len(channel["sends"]) == 2
                    and all(isclose(10 ** (send["gainDb"] / 20), 0.5) for send in channel["sends"]),
                    "live: expected two enabled half-gain sends to the same bus")
            unity = {row["id"]: row for row in current["channels"]
                     if row["kind"] in ("bus", "master") and row["gainDb"] == 0
                     and row["pan"] == 0 and not row["mute"] and not row["deviceIds"]}
            bus = unity.get(sends[0].target_channel_id)
            master = unity.get(channel.get("outputChannelId"))
            require(bus is not None and bus["kind"] == "bus" and not bus.get("sends")
                    and master is not None and master["kind"] == "master" and not master.get("sends")
                    and bus.get("outputChannelId") == master["id"] and channel["pan"] == 0,
                    "live: expected direct output and a unity bus feeding the same unity master")
        elif stage == "mixed":
            next(row for row in expected_mixer["channels"] if row["id"] == channel_id)["gainDb"] = channel["gainDb"]
        if stage == "compound-edit":
            edited_mixer = deepcopy(expected_mixer)
            edited_mixer["automation"][lane_index]["points"][0]["value"] = True
        live_edit = stage in ("compound-edit", "compound-redo")
        require(current == (edited_mixer if live_edit else expected_mixer), f"{stage}: unexpected Production change")
        if live_edit:
            require(any(device.device_id == device_edit and device.enabled and not device.bypass
                        for device in project.inspect_playback_at(0).device_states),
                    f"{stage}: edited insert should be active")

        if render_id is not None:
            embedded = project.resolve_resource(path, "productionAsset", render_id).copy_bytes()
            if stage == "frozen":
                render_wave = embedded
                render_samples = pcm16(render_wave, "embedded render", frames)
                compare(render_samples, source, "frozen embedded render")
            require(embedded == render_wave, f"{stage}: embedded render bytes changed")
        if stage in RESTORE_STAGES:
            require(hashes[f"{stage}.ostfp"] == hashes["mixed.ostfp"],
                    f"{stage}: expected exact bytes of the last successful frozen mixer Save")
        if stage == "compound-redo":
            require(hashes["compound-redo.ostfp"] == hashes["compound-edit.ostfp"],
                    "compound-redo: expected exact bytes of the compound edit Save")

        captured = stem(stage, STEMS[0])
        if stage == "live":
            require(128 <= max(map(abs, captured)) <= 16000, "live: use a measurable nonclipping source")
            source = captured
            if track_kind == "audio":
                source = recording
                compare(captured, source, "live original region")
        else:
            compare(captured, (-sample for sample in source) if live_edit else source, f"{stage} pre-fader input")
        if frozen:
            compare(captured, render_samples, f"{stage} embedded pre-fader render")
        for kind, scale in zip(STEMS[1:], (0.5, 0.5 * gain, 0.5 + 1.5 * gain), strict=True):
            if live_edit:
                scale = -scale
            compare(stem(stage, kind), (sample * scale for sample in source), f"{stage} {kind}")
    if device_edit is not None:
        verify_edit_trace(json.loads(capture("device-edits.json")), hashes)
    return hashes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--channel", required=True, help="Production channel ID")
    parser.add_argument("--track-kind", choices=CAPTURE_INTERVALS, default="midi")
    parser.add_argument("--device-edit", metavar="DEVICE_ID", help="also check the frozen source edit profile")
    parser.add_argument("--host-adapter", type=Path, help="run a DAW adapter before verification")
    parser.add_argument("--adapter-arg", action="append", default=[], help="argument passed before the case and output paths")
    parser.add_argument("--adapter-timeout", type=int, default=900, metavar="SECONDS")
    parser.add_argument("--host-build", required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    args = parser.parse_args()
    if args.evidence.exists():
        parser.error("The evidence file must not already exist.")
    if args.adapter_arg and args.host_adapter is None:
        parser.error("--adapter-arg requires --host-adapter.")
    if args.adapter_timeout <= 0:
        parser.error("--adapter-timeout must be positive.")
    try:
        request = capture_request(args.channel, args.track_kind, args.device_edit)
        adapter_evidence = run_adapter(args.host_adapter, args.adapter_arg, args.directory, request,
                                       args.adapter_timeout) if args.host_adapter is not None else {}
        hashes = verify_capture(args.directory, args.channel, args.track_kind, args.device_edit)
        with args.evidence.open("x", encoding="utf-8") as output:
            json.dump({"kind": "OSTF-Track-Freeze-Capture-Check", "captureVersion": request["captureVersion"],
                       "hostBuild": args.host_build, "channelId": args.channel, "trackKind": args.track_kind,
                       **({"deviceId": args.device_edit} if args.device_edit is not None else {}),
                       **adapter_evidence,
                       "checkerSha256": sha256(Path(__file__).read_bytes()).hexdigest(),
                       "captureSha256": hashes}, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"DAW adapter returned exit status {error.returncode}.\n")
    except subprocess.TimeoutExpired:
        parser.exit(1, f"DAW adapter exceeded the {args.adapter_timeout}-second timeout.\n")
    except (OSError, EOFError, ValueError, WaveError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    count = len(request["stages"])
    print(f"{count} archive checkpoints and {count * len(STEMS)} audio captures checked")


if __name__ == "__main__":
    main()
