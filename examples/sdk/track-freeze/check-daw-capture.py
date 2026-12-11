"""Verify a DAW's exported OSTFP checkpoints and isolated freeze signal captures."""

import argparse
from array import array
from copy import deepcopy
from hashlib import file_digest, sha256
from io import BytesIO
import json
from math import isclose
from pathlib import Path
from re import fullmatch
import subprocess
import sys
from tempfile import TemporaryDirectory
from wave import Error as WaveError, open as open_wave

from ostf_sdk import OstfpLimits, SdkError, inspect_draft_ostfp_track_freezes, open_project
from ostf_sdk._json import _equal_json, _parse_exact_json
from ostf_sdk._package import _open_draft_track_freeze_archive

LIMIT = 2_000_000
LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=32)
STAGES = ("live", "frozen", "mixed", "stale", "unfrozen", "undo")
EDIT_STAGES = ("edit-denied", "compound-failed", "compound-edit", "compound-undo", "compound-redo")
RERENDER_STAGES = ("rerender-winner", "rerender-save-conflict", "rerender-stale", "rerender-saved",
                   "rerender-undo", "rerender-redo")
BATCH_STAGES = ("batch-frozen", "batch-winner", "batch-conflict", "batch-stale", "batch-live", "batch-undo", "batch-redo")
RESTORE_STAGES = ("stale", "undo", "edit-denied", "compound-failed", "compound-undo")
STEMS = ("pre-fader", "pre-send", "post-send", "master")
RATE = 12000
CAPTURE_INTERVALS = {"midi": (61440, 360000), "audio": (3840, 22500)}
TOLERANCE = 2  # PCM16 units, allowing independent quantization at each capture point.
COMPETING_GAIN = 0.25
EVIDENCE_KIND = "OSTF-Track-Freeze-Capture-Check"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    require(len(data) <= LIMIT, f"{path.name}: capture exceeds {LIMIT} bytes")
    return data


def file_sha256(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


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
    production = _parse_exact_json(project.read_member(path).copy_bytes())
    production.pop("trackFreezes", None)
    production.setdefault("assets", [])
    if added_asset is not None:
        production["assets"] = [row for row in production["assets"] if row["id"] != added_asset]
    return production


def manifest_view(project, path, render_id):
    manifest = _parse_exact_json(project.read_member("manifest.json").copy_bytes())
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


def check_members(before, after, path, stage, added_asset=None):
    original, _ = manifest_view(before, path, None)
    current, added = manifest_view(after, path, added_asset)
    members = set(before.member_paths)
    require(_equal_json(current, original) and not (added & members)
            and set(after.member_paths) == members | added, f"{stage}: unexpected Manifest or ZIP members")
    for member in members - {"manifest.json", path}:
        require(after.read_member(member) == before.read_member(member), f"{stage}: original member changed: {member}")


def expected_recording(project, path, production, channel_id, frames):
    """Resolve a single native region and map its source offset to the capture clock."""
    score = _parse_exact_json(project.score.original.copy_bytes())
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
    begin = int(region["sourceStartFrame"])
    start, length = int(start), int(length)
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


def verify_trace(trace, hashes, stages, outcomes, label):
    rows = trace.get("stages") if isinstance(trace, dict) else None
    require(isinstance(rows, list) and len(rows) == len(stages), f"{label}: wrong stage count")
    for index, (stage, outcome, row) in enumerate(zip(stages, outcomes, rows, strict=True)):
        require(isinstance(row, dict) and row.get("stage") == stage and row.get("outcome") == outcome
                and row.get("projectSha256") == hashes[f"{stage}.ostfp"],
                f"{label}: wrong outcome or ZIP identity at {stage}")
        revisions = (row.get("projectRevision"), row.get("storageRevision"))
        require(all(type(value) is int and value >= 0 for value in revisions),
                f"{label}: invalid revision at {stage}")
        if index:
            increment = int(outcome == "saved")
            require(revisions == tuple(value + increment for value in previous),
                    f"{label}: unexpected revision change at {stage}")
        previous = revisions
    return rows


def capture_stages(device_edit, rerender=False, all_track_midi=None):
    if all_track_midi is not None:
        return (*STAGES, *BATCH_STAGES)
    if rerender:
        return (*STAGES, *RERENDER_STAGES)
    return (*STAGES, *EDIT_STAGES) if device_edit is not None else STAGES


def capture_request(channel_id, track_kind, device_edit, rerender=False, all_track_midi=None):
    end_tick, frames = CAPTURE_INTERVALS[track_kind]
    request = {
        "mode": "track-freeze", "captureVersion": 1,
        "trackKind": track_kind, "channelId": channel_id,
        "sourceInterval": {"startTick": 0, "endTick": end_tick, "ppq": 960, "bpm": 128},
        "pcm": {"sampleRateHz": RATE, "channels": 1, "bitsPerSample": 16, "frameCount": frames},
        "stages": capture_stages(device_edit, rerender, all_track_midi), "stems": STEMS,
    }
    if all_track_midi is not None:
        request.update(captureVersion=4, allTrackUnfreeze={
            "midiChannelId": all_track_midi, "midiEndTick": CAPTURE_INTERVALS["midi"][0],
            "midiFrameCount": CAPTURE_INTERVALS["midi"][1], "midiStem": "midi-pre-fader",
            "midiStages": BATCH_STAGES, "trace": "all-track-unfreeze.json", "winnerGain": COMPETING_GAIN,
        })
    elif rerender:
        request.update(captureVersion=3, rerenderTrace="rerender.json", rerenderWinnerGain=COMPETING_GAIN)
    elif device_edit is not None:
        request.update(captureVersion=2, deviceId=device_edit, deviceEditTrace="device-edits.json")
    return request


def encode_request(request):
    return json.dumps(request, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"


def run_adapter(adapter, arguments, directory, request, timeout):
    adapter = adapter.resolve(strict=True)
    identity = file_sha256(adapter)
    if directory.exists():
        require(directory.is_dir() and not any(directory.iterdir()), "Adapter capture directory must be empty.")
    else:
        directory.mkdir()
    encoded = encode_request(request)
    command = [sys.executable, str(adapter)] if adapter.suffix.lower() == ".py" else [str(adapter)]
    with TemporaryDirectory(prefix="ostf-freeze-request-") as scratch:
        request_path = Path(scratch) / "case.json"
        request_path.write_bytes(encoded)
        subprocess.run([*command, *arguments, str(request_path), str(directory.resolve())],
                       check=True, timeout=timeout)
    return {"adapterSha256": identity, "captureRequestSha256": sha256(encoded).hexdigest(), "captureRequest": request}


def verify_capture(directory, channel_id, track_kind="midi", device_edit=None, rerender=False, *, all_track_midi=None):
    if all_track_midi is not None:
        require(track_kind == "audio" and all_track_midi != channel_id, "All-track capture requires distinct audio and MIDI channels.")
    end_tick, frames = CAPTURE_INTERVALS[track_kind]
    channel_kind = "track" if track_kind == "midi" else "audioTrack"
    hashes = {}

    def capture(name):
        content = read(directory / name)
        hashes[name] = sha256(content).hexdigest()
        return content

    def stem(stage, kind, frame_limit=frames):
        name = f"{stage}-{kind}.wav"
        return pcm16(capture(name), name, frame_limit)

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
            check_members(original_project, project, path, stage, render_id)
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
            mixed_project = project
            next(row for row in expected_mixer["channels"] if row["id"] == channel_id)["gainDb"] = channel["gainDb"]
        if stage == "compound-edit":
            edited_mixer = deepcopy(expected_mixer)
            edited_mixer["automation"][lane_index]["points"][0]["value"] = True
        live_edit = stage in ("compound-edit", "compound-redo")
        require(_equal_json(current, edited_mixer if live_edit else expected_mixer), f"{stage}: unexpected Production change")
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
        verify_trace(json.loads(capture("device-edits.json")), hashes, ("undo", *EDIT_STAGES),
                     ("baseline", "rejected", "rejected", "saved", "saved", "saved"), "device edit trace")
    if rerender:
        verify_rerender(capture, stem, hashes, mixed_project, source)
    if all_track_midi is not None:
        verify_all_track_unfreeze(capture, stem, hashes, mixed_project, source, all_track_midi)
    return hashes


def verify_rerender(capture, stem, hashes, mixed, source):
    baseline = inspect_draft_ostfp_track_freezes(mixed.original.copy_bytes(), LIMITS)
    old, = baseline.records
    path = baseline.production_path
    old_id = old.declaration.render_asset_id
    channel_id = old.declaration.channel_id
    winner_bytes = capture("rerender-winner.ostfp")
    winner = _open_draft_track_freeze_archive(winner_bytes, LIMITS)
    require(inspect_draft_ostfp_track_freezes(winner_bytes, LIMITS).records == baseline.records,
            "rerender-winner: original freeze record changed")
    check_members(mixed, winner, path, "rerender-winner")
    expected = production_view(mixed, path)
    after = production_view(winner, path)
    channel = next(row for row in after["channels"] if row["id"] == channel_id)
    require(isclose(10 ** (channel["gainDb"] / 20), COMPETING_GAIN), "rerender-winner: expected quarter fader gain")
    next(row for row in expected["channels"] if row["id"] == channel_id)["gainDb"] = channel["gainDb"]
    require(_equal_json(after, expected), "rerender-winner: expected only the fader to change")

    replacement_bytes = capture("rerender-saved.ostfp")
    replaced = _open_draft_track_freeze_archive(replacement_bytes, LIMITS)
    inspection = inspect_draft_ostfp_track_freezes(replacement_bytes, LIMITS)
    require(inspection.production_path == path and len(inspection.records) == 1,
            "rerender-saved: expected one replacement on the original Production path")
    replacement, = inspection.records
    declaration = replacement.declaration
    require(not replacement.issues and not declaration.issues and declaration.channel_id == channel_id
            and declaration.end_tick == old.declaration.end_tick and declaration.render_asset_id != old_id
            and declaration.input_project_sha256 == hashes["rerender-winner.ostfp"],
            "rerender-saved: invalid replacement record or input digest")
    new_id = declaration.render_asset_id
    check_members(winner, replaced, path, "rerender-saved", new_id)
    require(_equal_json(production_view(replaced, path, new_id), expected), "rerender-saved: unexpected Production change")
    original_wav = winner.resolve_resource(path, "productionAsset", old_id)
    require(replaced.resolve_resource(path, "productionAsset", old_id) == original_wav,
            "rerender-saved: previous render binding or bytes changed")
    new_wav = replaced.resolve_resource(path, "productionAsset", new_id)
    old_pcm = pcm16(original_wav.copy_bytes(), "original bound render", len(source))
    new_pcm = pcm16(new_wav.copy_bytes(), "replacement bound render", len(source))
    compare(new_pcm, source, "replacement render from the deterministic source")

    for stage in RERENDER_STAGES:
        replaced_stage = stage in ("rerender-saved", "rerender-redo")
        if stage not in ("rerender-winner", "rerender-saved"):
            expected_bytes = replacement_bytes if replaced_stage else winner_bytes
            require(capture(f"{stage}.ostfp") == expected_bytes, f"{stage}: expected exact saved ZIP bytes")
        samples = new_pcm if replaced_stage else old_pcm
        for kind, scale in zip(STEMS, (1, 0.5, 0.5 * COMPETING_GAIN, 0.5 + 1.5 * COMPETING_GAIN), strict=True):
            compare(stem(stage, kind), (sample * scale for sample in samples), f"{stage} {kind}")

    stages = ("undo", *RERENDER_STAGES)
    rows = verify_trace(json.loads(capture("rerender.json")), hashes, stages,
                        ("baseline", "saved", "rejected", "rejected", "saved", "saved", "saved"), "rerender trace")
    for stage, row in zip(stages, rows, strict=True):
        selected = new_id if stage in ("rerender-saved", "rerender-redo") else old_id
        require(row.get("selectedRenderAssetId") == selected, f"rerender trace: wrong selected render at {stage}")
    reported = {row["stage"]: row for row in rows}
    for stage, input_stage in (("rerender-save-conflict", "undo"), ("rerender-stale", "undo"),
                               ("rerender-saved", "rerender-winner")):
        require(reported[stage].get("inputProjectSha256") == hashes[f"{input_stage}.ostfp"],
                f"rerender trace: wrong render input digest at {stage}")


def verify_all_track_unfreeze(capture, stem, hashes, mixed, audio_source, midi_id):
    baseline = inspect_draft_ostfp_track_freezes(mixed.original.copy_bytes(), LIMITS)
    audio_record, = baseline.records
    path = baseline.production_path
    audio_id = audio_record.declaration.channel_id
    audio_wav_id = audio_record.declaration.render_asset_id
    midi_end, midi_frames = CAPTURE_INTERVALS["midi"]

    both_bytes = capture("batch-frozen.ostfp")
    both = _open_draft_track_freeze_archive(both_bytes, LIMITS)
    review = inspect_draft_ostfp_track_freezes(both_bytes, LIMITS)
    require(len(review.records) == 2 and review.records[0] == audio_record, "batch-frozen: expected the original audio freeze and a new MIDI freeze")
    midi_record = review.records[1]
    declaration = midi_record.declaration
    require(not midi_record.issues and not declaration.issues and declaration.channel_id == midi_id
            and declaration.end_tick == midi_end and declaration.input_project_sha256 == hashes["undo.ostfp"],
            "batch-frozen: invalid MIDI freeze or input ZIP digest")
    midi_wav_id = declaration.render_asset_id
    check_members(mixed, both, path, "batch-frozen", midi_wav_id)
    require(_equal_json(production_view(both, path, midi_wav_id), production_view(mixed, path)),
            "batch-frozen: expected only a new MIDI freeze")
    expected = production_view(both, path)
    midi_channels = [row for row in expected["channels"] if row["id"] == midi_id]
    require(len(midi_channels) == 1 and midi_channels[0]["kind"] == "track" and midi_channels[0]["audioChannels"] == 1,
            "batch-frozen: expected a mono MIDI track")

    winner_bytes = capture("batch-winner.ostfp")
    winner = _open_draft_track_freeze_archive(winner_bytes, LIMITS)
    require(inspect_draft_ostfp_track_freezes(winner_bytes, LIMITS).records == review.records,
            "batch-winner: a saved freeze changed")
    check_members(both, winner, path, "batch-winner")
    after = production_view(winner, path)
    winner_gain = next(row["gainDb"] for row in after["channels"] if row["id"] == audio_id)
    require(isclose(10 ** (winner_gain / 20), COMPETING_GAIN), "batch-winner: expected quarter audio fader gain")
    next(row for row in expected["channels"] if row["id"] == audio_id)["gainDb"] = winner_gain
    require(_equal_json(after, expected), "batch-winner: expected only the audio fader to change")

    live_bytes = capture("batch-live.ostfp")
    require(not inspect_draft_ostfp_track_freezes(live_bytes, LIMITS).records, "batch-live: expected both tracks live")
    live = open_project(live_bytes, LIMITS)
    check_members(winner, live, path, "batch-live")
    require(_equal_json(production_view(live, path), expected), "batch-live: unexpected Production change")
    audio_wav = winner.resolve_resource(path, "productionAsset", audio_wav_id)
    midi_wav = winner.resolve_resource(path, "productionAsset", midi_wav_id)
    require(live.resolve_resource(path, "productionAsset", audio_wav_id) == audio_wav
            and live.resolve_resource(path, "productionAsset", midi_wav_id) == midi_wav,
            "batch-live: a retained render changed")
    frozen_audio = pcm16(audio_wav.copy_bytes(), "bound audio render", len(audio_source))
    frozen_midi = pcm16(midi_wav.copy_bytes(), "bound MIDI render", midi_frames)
    live_midi = stem("batch-live", "midi-pre-fader", midi_frames)
    require(128 <= max(map(abs, live_midi)) <= 16000, "batch-live: expected a measurable live MIDI signal")
    compare(live_midi, frozen_midi, "batch-live MIDI versus deterministic render")

    for stage in BATCH_STAGES:
        is_live = stage in ("batch-live", "batch-redo")
        if stage not in ("batch-frozen", "batch-winner", "batch-live"):
            require(capture(f"{stage}.ostfp") == (live_bytes if is_live else winner_bytes),
                    f"{stage}: expected exact saved ZIP bytes")
        if stage != "batch-live":
            compare(stem(stage, "midi-pre-fader", midi_frames), live_midi if is_live else frozen_midi, f"{stage} MIDI input")
        gain = 0.5 if stage == "batch-frozen" else COMPETING_GAIN
        samples = audio_source if is_live else frozen_audio
        for kind, scale in zip(STEMS, (1, 0.5, 0.5 * gain, 0.5 + 1.5 * gain), strict=True):
            compare(stem(stage, kind), (sample * scale for sample in samples), f"{stage} {kind}")

    stages = ("undo", *BATCH_STAGES)
    rows = verify_trace(json.loads(capture("all-track-unfreeze.json")), hashes, stages,
                        ("baseline", "saved", "saved", "rejected", "rejected", "saved", "saved", "saved"),
                        "all-track trace")
    for stage, row in zip(stages, rows, strict=True):
        selected = {} if stage in ("batch-live", "batch-redo") else {audio_id: audio_wav_id}
        if stage not in ("undo", "batch-live", "batch-redo"):
            selected[midi_id] = midi_wav_id
        require(row.get("selectedRenderAssetIds") == selected, f"all-track trace: wrong selected renders at {stage}")
    reported = {row["stage"]: row for row in rows}
    for stage, input_stage in (("batch-conflict", "batch-frozen"), ("batch-stale", "batch-frozen"),
                               ("batch-live", "batch-winner")):
        require(reported[stage].get("expectedProjectSha256") == hashes[f"{input_stage}.ostfp"],
                f"all-track trace: wrong reviewed ZIP digest at {stage}")


def verify_evidence(report, request, hashes, *, source_commit=None, host_fingerprints=None):
    require(isinstance(report, dict) and report.get("kind") == EVIDENCE_KIND,
            "Unsupported track-freeze capture report.")
    if source_commit is not None:
        require(report.get("sourceCommit") == source_commit, "Recorded source commit differs from the expected commit.")
        require(report.get("checkerSha256") == file_sha256(Path(__file__)), "Recorded checker differs from this checkout.")
    for field, observed in (host_fingerprints or {}).items():
        require(report.get(field) == observed, f"The supplied file differs from recorded {field}.")
    version = report.get("captureVersion")
    midi_id = request.get("allTrackUnfreeze", {}).get("midiChannelId")
    require(type(version) is int and version == request["captureVersion"]
            and report.get("channelId") == request["channelId"] and report.get("trackKind") == request["trackKind"]
            and report.get("deviceId") == request.get("deviceId") and report.get("midiChannelId") == midi_id,
            "The report's capture profile differs from the selected profile.")
    if any(field in report for field in ("adapterSha256", "captureRequest", "captureRequestSha256")):
        encoded = encode_request(request)
        require(json.dumps(report.get("captureRequest"), sort_keys=True) == json.dumps(request, sort_keys=True)
                and report.get("captureRequestSha256") == sha256(encoded).hexdigest(),
                "The recorded adapter request differs from the capture profile.")
    expected = report.get("captureSha256")
    require(isinstance(expected, dict) and expected.keys() == hashes.keys(),
            "The capture file set differs from the report.")
    for name, digest in hashes.items():
        require(expected[name] == digest, f"{name}: SHA-256 differs from the report.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--channel", required=True, help="Production channel ID")
    parser.add_argument("--track-kind", choices=CAPTURE_INTERVALS, default="midi")
    profile = parser.add_mutually_exclusive_group()
    profile.add_argument("--device-edit", metavar="DEVICE_ID", help="also check the frozen source edit profile")
    profile.add_argument("--rerender", action="store_true", help="also check the replacement render profile")
    profile.add_argument("--all-track-unfreeze", metavar="MIDI_CHANNEL_ID", help="also check two-track unfreeze")
    parser.add_argument("--host-adapter", type=Path, help="run a DAW adapter before verification")
    parser.add_argument("--adapter-arg", action="append", default=[], help="argument passed before the case and output paths")
    parser.add_argument("--adapter-timeout", type=int, default=900, metavar="SECONDS")
    parser.add_argument("--host-build")
    parser.add_argument("--host-evidence", nargs=2, type=Path, metavar=("HOST_EXECUTABLE", "TRANSACTION_LOG"),
                        help="Record or verify exact DAW executable and transaction log fingerprints")
    parser.add_argument("--source-commit", help="Record a Git SHA or require that SHA and the same checker on replay")
    evidence = parser.add_mutually_exclusive_group(required=True)
    evidence.add_argument("--evidence", type=Path, help="Write a new capture report")
    evidence.add_argument("--verify-evidence", type=Path, help="Replay and compare captures with a retained report")
    args = parser.parse_args()
    if args.source_commit is not None and not fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    if args.verify_evidence is not None:
        if args.host_adapter is not None or args.host_build is not None:
            parser.error("Offline verification does not start an adapter or record a host build.")
    elif not args.host_build or not args.host_build.strip():
        parser.error("Writing evidence requires --host-build.")
    elif args.evidence.exists():
        parser.error("The evidence file must not already exist.")
    if args.adapter_arg and args.host_adapter is None:
        parser.error("--adapter-arg requires --host-adapter.")
    if args.adapter_timeout <= 0:
        parser.error("--adapter-timeout must be positive.")
    if args.all_track_unfreeze is not None and (args.track_kind != "audio" or args.all_track_unfreeze == args.channel):
        parser.error("--all-track-unfreeze requires --track-kind audio and a separate MIDI channel ID.")
    try:
        host_executable, host_log = args.host_evidence or (None, None)
        host_fingerprints = {} if host_executable is None else {"hostExecutableSha256": file_sha256(host_executable)}
        request = capture_request(args.channel, args.track_kind, args.device_edit, args.rerender, args.all_track_unfreeze)
        adapter_evidence = run_adapter(args.host_adapter, args.adapter_arg, args.directory, request,
                                       args.adapter_timeout) if args.host_adapter is not None else {}
        if args.host_adapter is not None and host_executable is not None:
            require(host_fingerprints["hostExecutableSha256"] == file_sha256(host_executable),
                    "The DAW executable changed during capture.")
        if host_log is not None:
            host_fingerprints["hostTransactionLogSha256"] = file_sha256(host_log)
        hashes = verify_capture(args.directory, args.channel, args.track_kind, args.device_edit, args.rerender,
                                all_track_midi=args.all_track_unfreeze)
        if args.verify_evidence is not None:
            verify_evidence(json.loads(read(args.verify_evidence)), request, hashes,
                            source_commit=args.source_commit, host_fingerprints=host_fingerprints)
        else:
            with args.evidence.open("x", encoding="utf-8") as output:
                json.dump({"kind": EVIDENCE_KIND, "captureVersion": request["captureVersion"],
                           "hostBuild": args.host_build, "channelId": args.channel, "trackKind": args.track_kind,
                           **({"deviceId": args.device_edit} if args.device_edit is not None else {}),
                           **({"midiChannelId": args.all_track_unfreeze} if args.all_track_unfreeze is not None else {}),
                           **adapter_evidence,
                           **host_fingerprints,
                           **({"sourceCommit": args.source_commit} if args.source_commit is not None else {}),
                           "checkerSha256": file_sha256(Path(__file__)),
                           "captureSha256": hashes}, output, ensure_ascii=False, indent=2)
                output.write("\n")
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"DAW adapter returned exit status {error.returncode}.\n")
    except subprocess.TimeoutExpired:
        parser.exit(1, f"DAW adapter exceeded the {args.adapter_timeout}-second timeout.\n")
    except (OSError, EOFError, ValueError, WaveError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    count = len(request["stages"])
    extra_stems = len(BATCH_STAGES) if args.all_track_unfreeze is not None else 0
    result = "verified against the report" if args.verify_evidence is not None else "checked"
    print(f"{count} archive checkpoints and {count * len(STEMS) + extra_stems} audio captures {result}")


if __name__ == "__main__":
    main()
