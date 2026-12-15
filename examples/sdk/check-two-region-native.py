# SPDX-License-Identifier: MIT
"""Replay native save, Undo, reopen and render evidence from a two-region handoff."""

import argparse
from base64 import b64decode
from hashlib import file_digest
from importlib import import_module
from io import BytesIO
import json
from math import isclose
from pathlib import Path
import re
import shutil
import struct
from tempfile import TemporaryDirectory
import wave
from zipfile import ZipFile

from ostf_sdk import SDK_VERSION, SdkError, inspect_edition_ostfp
from ostfp_handoff_preview import LIMITS, digest, mono_pcm16
from preset_map_inputs import read_bounded

bundle_example = import_module("receive-two-region-dawproject")
audio_check = import_module("check-retained-dawproject-capture")
gain_example = import_module("place-external-ostfp-audio")
callback_check = import_module("check-native-linear-gain-playback")
device_check = import_module("check-saved-gain-device")
RATE, FRAMES = bundle_example.RATE, 54128
SNAPSHOTS = {"import.json", "move.json", "undo.json", "reopen.json"}
CALLBACK_SIZES = (256, 1024)
SUSTAINED_FRAMES = 216000
# A full Float32 CLAP trace holds at most 524288 stereo frames, including idle time.
SUSTAINED_CAPTURE_LIMITS = {"trace": 1024 * 1024, "callbackPcm": 524288 * 8,
                            "packetClock": 2 * 1024 * 1024, "loopbackPcm": 7500 * RATE * 8 // 1000}


def project_media(directory, filename, clips, gain_state=None):
    source = read_bounded(directory / filename, 131072)
    saved = json.loads(source)
    tracks = [track for track in saved["tracks"] if track["kind"] == "Audio"]
    masters = [track for track in saved["tracks"] if track["kind"] == "Master"]
    output, = saved["outputs"]
    if (saved["sample_rate"] != RATE or len(tracks) != len(clips) or saved["busses"]
            or len(masters) > 1 or len(saved["tracks"]) != len(tracks) + len(masters)
            or (output["first_channel"], output["format"]) != (0, "Stereo")
            or len(saved["sources"]) != len(clips)):
        raise ValueError(f"{filename} does not describe the two-region unity output.")
    channels = 1 if gain_state is None else 2
    for index, track in enumerate((*tracks, *masters)):
        mixer = track["mixer"]
        inserts = [insert for insert in mixer["inserts"] if insert]
        if gain_state is not None and index == 0:
            if len(inserts) != 1:
                raise ValueError(f"{filename} does not contain exactly one gain insert.")
            insert = inserts[0]
            if (insert["plugin"] != "clap:" + gain_example.GAIN_PLUGIN
                    or insert["active"] is not True or insert["bypass"] is not False or insert["params"]
                    or b64decode(insert["state"], validate=True) != gain_state):
                raise ValueError(f"{filename} does not retain the enabled CLAP gain state.")
            inserts = []
        if (track["instrument"] or track["automation"] or mixer["output"] != "Main" or mixer["mute"]
                or mixer["solo"] or mixer["volume_db"] or mixer["trim_db"] or mixer["phase_invert"]
                or inserts or any(mixer["sends"])
                or mixer["pan"] != ([-1, 1] if track["kind"] == "Master" or channels == 2 else [0])):
            raise ValueError(f"{filename} changes the reference mixer route.")
    sources = {item["id"]: item for item in saved["sources"]}
    media = []
    for track, (first, end, expected) in zip(tracks, clips, strict=True):
        clip, = (item for playlist in track["playlists"] for item in playlist["clips"])
        if (track["kind"] != "Audio" or track["format"] != ("Mono" if channels == 1 else "Stereo")
                or [clip["start"], clip["length"]] != [first, end - first]
                or clip["muted"] or clip["gain_db"] or clip["gain_env"] or clip["stretch"] != 1
                or clip["looping"] or clip["fade_in"]["len"] or clip["fade_out"]["len"]):
            raise ValueError(f"{filename} changes the reference clip at frame {first}.")
        audio = clip["content"]["Audio"]
        item = sources[audio["source"]]
        resource = (directory / item["path"]).resolve(strict=True)
        if (audio["offset"] or not resource.is_relative_to(directory.resolve()) or Path(item["path"]).is_absolute()
                or (item["frames"], item["sample_rate"], item["channels"]) != (end - first, RATE, channels)):
            raise ValueError(f"{filename} changes the embedded media reference for frame {first}.")
        payload = read_bounded(resource, LIMITS.max_expanded_bytes)
        frames, actual = audio_check.float32_wave(payload, channels)
        if channels == 1:
            matches = audio_check.compare_float_render(actual, expected, 0, 0, frames, 0) == (None, 0.0)
        else:
            matches = actual == stereo_gain(expected, 1.0)
        if frames != end - first or not matches:
            raise ValueError(f"The saved media differs from the reviewed WAV for frame {first}.")
        media.append({"trackId": track["id"], "clipId": clip["id"], "sourceId": item["id"],
                      "targetFrameRange": [first, end], "path": item["path"], "waveSha256": digest(payload)})
    return {"projectSha256": digest(source), "media": media}


def snapshot_clips(capture, label):
    state = json.loads(read_bounded(capture / f"{label}.json", 131072))
    if state["sample_rate"] != RATE or len(state["tracks"]) != 2:
        raise ValueError(f"{label} changed the reported session layout.")
    return [(track["id"], clip["id"], clip["source"], clip["start"], clip["end"], clip["offset"])
            for track in state["tracks"] for clip in track["clips"]]


def bundle_clips(bundle, review):
    clips = []
    with ZipFile(BytesIO(bundle)) as archive:
        for name in ("retained", "external"):
            track = review[name]
            first, end = track["targetFrameRange"]
            frames, pcm = mono_pcm16(archive.read(track["wavePath"]))
            if frames != end - first:
                raise ValueError("The reviewed WAV does not cover its planned clip.")
            clips.append((first, end, pcm))
    return clips


def check_transit(capture, bundle, review, expected):
    host = json.loads(read_bounded(capture / "host.json", 65536))
    if (host["dawprojectSha256"] != digest(bundle) or host["sampleRateHz"] != RATE
            or host["exportFrameRange"] != [0, FRAMES] or host["driver"] != "null"):
        raise ValueError("The capture does not identify the reviewed DAWproject and render range.")
    clips = bundle_clips(bundle, review)
    first = snapshot_clips(capture, "import")
    moved = snapshot_clips(capture, "move")
    expected_move = [first[0], (*first[1][:3], 44000, 50000, first[1][-1])]
    if (moved != expected_move or snapshot_clips(capture, "undo") != first
            or snapshot_clips(capture, "reopen") != first):
        raise ValueError("The second clip's move, Undo or reopened placement differs.")
    runs = {}
    for render_name, project_name in (("saved", "initial.transit"), ("reopened", "reopened.transit")):
        run = project_media(capture / "native", project_name, clips)
        if [(clip["trackId"], clip["clipId"], clip["sourceId"], *clip["targetFrameRange"], 0)
            for clip in run["media"]] != first:
            raise ValueError(f"{project_name} differs from the observed clip identities and positions.")
        rendered = read_bounded(capture / f"{render_name}.wav", LIMITS.max_expanded_bytes)
        frames, pcm = audio_check.float32_wave(rendered, 2)
        if frames != FRAMES:
            raise ValueError(f"{render_name} has a different frame count.")
        rendered_pcm = expected + bytes(frames * 2 - len(expected))
        errors = [audio_check.compare_float_render(pcm, rendered_pcm, 0, 0, frames, -3, channel)
                  for channel in ("left", "right")]
        if any(frame is not None for frame, _ in errors):
            raise ValueError(f"{render_name} differs from the checked audio at {errors}.")
        # Float32 tolerance applies to audible frames. Silence must match exactly.
        for start, stop in ((0, clips[0][0]), (clips[0][1], clips[1][0]), (clips[1][1], frames)):
            if any(left or right for left, right in struct.iter_unpack("<ff", pcm[start * 8:stop * 8])):
                raise ValueError(f"{render_name} contains audio in silence range [{start}, {stop}).")
        runs[render_name] = {**run, "renderSha256": digest(rendered), "float32Sha256": digest(pcm),
                             "maxFloat32Error": max(error for _, error in errors)}
    if runs["saved"]["float32Sha256"] != runs["reopened"]["float32Sha256"]:
        raise ValueError("The Transit render changed after reopening.")
    return {"status": "verified", "sdkVersion": SDK_VERSION, "host": host, "archiveIdentity": review["archiveIdentity"],
            "receiptSha256": review["receiptSha256"], "savedNativeState": review["savedNativeState"],
            "silenceBetweenClips": review["silenceBetweenClips"], "runs": runs}


def reaper_tracks(project, phase, *, restored=False):
    document = project.decode("utf-8-sig")
    bodies = re.split(r"(?m)^  <TRACK [^\n]+\n", document)
    speed = re.findall(r"(?ms)^  <MASTERPLAYSPEEDENV\s*\n(.*?)^  >\s*$", bodies[0])
    master_fields = {line.strip() for line in bodies[0].splitlines()}
    if (len(bodies) != 3 or not {"MASTERMUTESOLO 0", "MASTER_VOLUME 1 0 -1 -1 1"} <= master_fields
            or len(speed) != 1 or "ACT 0 -1" not in {line.strip() for line in speed[0].splitlines()}
            or re.search(r"(?m)^ +PT\b", speed[0])
            or re.search(r"(?m)^ +(<(?!MASTERPLAYSPEEDENV\b)\w*ENV|AUXRECV|HWOUT)\b", document)
            or re.search(r"(?m)^ +<FXCHAIN", bodies[0] + bodies[2])
            or len(re.findall(r"(?m)^ +<FXCHAIN", bodies[1])) != int(restored)):
        raise ValueError(f"{phase} changes the REAPER reference routing.")
    return bodies[1:]


def reaper_media(capture, track, first, end, pcm, phase, require_relative_paths):
    position, = re.findall(r"(?m)^      POSITION ([0-9.]+)\s*$", track)
    length, = re.findall(r"(?m)^      LENGTH ([0-9.]+)\s*$", track)
    path, = re.findall(r'(?m)^        FILE "([^"]+)"\s*$', track)
    if require_relative_paths and Path(path).is_absolute():
        raise ValueError("Use relative media references before retaining REAPER evidence.")
    required = {"VOLPAN 1 0 1 -1 1", "MUTESOLO 0 0 0", "SOFFS 0"}
    if (not required <= {line.strip() for line in track.splitlines()}
            or not isclose(float(position) * RATE, first, rel_tol=0, abs_tol=1e-6)
            or not isclose(float(length) * RATE, end - first, rel_tol=0, abs_tol=1e-6)):
        raise ValueError(f"{phase} changes the REAPER clip at {first}.")
    resource = (capture / path).resolve(strict=True)
    if not resource.is_relative_to(capture.resolve()):
        raise ValueError("The REAPER save refers to media outside the evidence directory.")
    payload = read_bounded(resource, LIMITS.max_expanded_bytes)
    if mono_pcm16(payload) != (end - first, pcm):
        raise ValueError(f"{phase} refers to different input media at {first}.")
    return {"targetFrameRange": [first, end], "path": resource.relative_to(capture.resolve()).as_posix(),
            "waveSha256": digest(payload)}


def reaper_render(capture, phase, expected):
    exported = read_bounded(capture / f"{phase}.wav", LIMITS.max_expanded_bytes)
    with wave.open(BytesIO(exported), "rb") as stream:
        if stream.getparams()[:4] != (2, 3, RATE, FRAMES) or stream.readframes(FRAMES) != expected:
            raise ValueError(f"{phase} does not match the stereo PCM24 reference.")
    return {"renderSha256": digest(exported), "pcm24Sha256": digest(expected)}


def check_reaper(capture, bundle, review, expected, *, require_relative_paths=False):
    host = json.loads(read_bounded(capture / "host.json", 65536))
    if (host["dawprojectSha256"] != digest(bundle) or host["sampleRateHz"] != RATE
            or host["exportFrameRange"] != [0, FRAMES]):
        raise ValueError("The REAPER capture does not identify the reviewed DAWproject and render range.")
    clips = bundle_clips(bundle, review)
    source = expected + bytes(FRAMES * 2 - len(expected))
    expected_pcm24 = b"".join((b"\0" + value) * 2 for (value,) in struct.iter_unpack("<2s", source))
    runs = {}
    for phase in ("saved", "reopened"):
        project = read_bounded(capture / f"{phase}.rpp", 131072)
        tracks = reaper_tracks(project, phase)
        media = [reaper_media(capture, track, *clip, phase, require_relative_paths)
                 for track, clip in zip(tracks, clips, strict=True)]
        runs[phase] = {"projectSha256": digest(project), **reaper_render(capture, phase, expected_pcm24), "media": media}
    return {"host": host, "runs": runs}


def stereo_gain(pcm, gain):
    return b"".join(struct.pack("<ff", value * gain / 32768, value * gain / 32768)
                    for value, in struct.iter_unpack("<h", pcm))


def check_gain_callbacks(capture, native, state, program, start, end, required_end):
    host = json.loads(read_bounded(capture / "host.json", 65536))
    if (host["reopenedProjectSha256"] != digest(native) or host["stateSha256"] != digest(state)
            or host["driver"] != "dummy" or host["sampleRateHz"] != RATE
            or not re.fullmatch(r"[a-f0-9]{64}", host["hostBinarySha256"])
            or set(host["runs"]) != {str(size) for size in CALLBACK_SIZES}):
        raise ValueError("The callback evidence does not identify the reopened project, state and expected device.")
    expected = stereo_gain(program, 0.75)
    observations = {}
    for size in CALLBACK_SIZES:
        key = str(size)
        path = capture / key
        trace_bytes = read_bounded(path / "trace.json", LIMITS.max_expanded_bytes)
        pcm = read_bounded(path / "callback.f32le", LIMITS.max_expanded_bytes)
        details = host["runs"][key]
        if (details["blockFrames"] != size or details["traceSha256"] != digest(trace_bytes)
                or details["callbackPcmSha256"] != digest(pcm)
                or not re.fullmatch(r"[a-f0-9]{64}", details["tracedPluginSha256"])):
            raise ValueError(f"The {size}-frame capture differs from its recorded identities.")
        trace = json.loads(trace_bytes)
        blocks = callback_check.playing_callbacks(trace, pcm, RATE)
        if any(count != size or type(status) is not int or status != 1 for _, _, count, _, status in blocks):
            raise ValueError(f"The {size}-frame playback has an unexpected callback size or status.")
        played = blocks[-1][0] + size
        if played < required_end:
            raise ValueError(f"The {size}-frame playback ended before the reviewed presentation.")
        base = blocks[0][1]
        pcm_window = pcm[(base + start) * 8:(base + end) * 8]
        if pcm_window != expected:
            raise ValueError(f"The {size}-frame gain insertion PCM differs from the restored-state reference.")
        outside = pcm[base * 8:(base + start) * 8] + pcm[(base + end) * 8:(base + played) * 8]
        if any(left or right for left, right in struct.iter_unpack("<ff", outside)):
            raise ValueError(f"The {size}-frame gain insertion has nonzero samples outside its clip.")
        maximum = max(nanoseconds for _, _, _, nanoseconds, _ in blocks)
        if maximum * RATE > size * 1_000_000_000:
            raise ValueError(f"The {size}-frame capture exceeds a playback callback period.")
        observations[key] = {**details, "projectCoverage": [0, played], "playingCallbacks": len(blocks),
                             "maxCallbackNanoseconds": maximum, "sourceClipFloat32Sha256": digest(pcm_window)}
        resources = callback_check.callback_resources(trace, blocks)
        if resources["status"] != "not-measured":
            observations[key]["resources"] = resources
        qpc = callback_check.callback_qpc_spans(trace, blocks)
        if qpc is not None:
            observations[key]["qpc"] = qpc
    if len({item["tracedPluginSha256"] for item in observations.values()}) != 1:
        raise ValueError("The two callback sizes do not identify the same traced plug-in.")
    return {"scope": "native-gain-insertion-output-on-dummy-device", "host": host["host"],
            "device": host["driver"], "sampleRateHz": RATE, "reopenedProjectSha256": digest(native),
            "stateSha256": digest(state), "hostBinarySha256": host["hostBinarySha256"],
            "runs": observations, "resourceActivity": "measured" if all(
                "resources" in item for item in observations.values()) else "not-measured"}


def check_gain_peer(capture, reference, state, program_clip, external_clip):
    host = json.loads(read_bounded(capture / "capture.json", 65536))
    reference_runs = reference["runs"]
    candidate_plugin = host["tracedPluginSha256"]
    if (host["stateSha256"] != digest(state) or not re.fullmatch(r"[a-f0-9]{64}", host["hostBinarySha256"])
            or host["hostBinarySha256"] == reference["hostBinarySha256"]
            or set(host["runs"]) != {"saved", "reopened"}
            or {run["tracedPluginSha256"] for run in reference_runs.values()} != {candidate_plugin}):
        raise ValueError("Expected an independent host with the same gain binary and exact saved state.")
    start, end, program = program_clip
    external_start, external_end, external = external_clip
    insertion = stereo_gain(program, 0.75)
    if {run["sourceClipFloat32Sha256"] for run in reference_runs.values()} != {digest(insertion)}:
        raise ValueError("The reference host did not reproduce the gain insertion waveform.")
    expected = bytearray(FRAMES * 8)
    expected[start * 8:end * 8] = insertion
    expected[external_start * 8:external_end * 8] = stereo_gain(external, 1.0)
    phases = {}
    for phase, run in host["runs"].items():
        project = project_media(capture, phase + ".transit", (program_clip, external_clip), gain_state=state)
        wave_bytes = read_bounded(capture / (phase + ".wav"), LIMITS.max_expanded_bytes)
        frames, master = audio_check.float32_wave(wave_bytes, 2)
        device = run["device"]
        if (run["projectSha256"] != project["projectSha256"] or run["waveSha256"] != digest(wave_bytes)
                or frames != FRAMES or master != expected or not isinstance(device, str) or not device.strip()
                or device == "No hardware (silent)" or type(run["stopPosition"]) is not int
                or run["stopPosition"] <= FRAMES):
            raise ValueError(f"{phase} differs from the reviewed project, offline export or playback receipt.")
        traced, = run["traces"]
        name = traced["trace"]
        if not re.fullmatch(r"mix-[0-9]{1,6}\.json", name):
            raise ValueError("Expected a local gain trace filename.")
        trace_path = capture / phase / name
        trace_bytes = read_bounded(trace_path, LIMITS.max_expanded_bytes)
        pcm = read_bounded(trace_path.with_suffix(".f32"), LIMITS.max_expanded_bytes)
        if traced["traceSha256"] != digest(trace_bytes) or traced["pcmSha256"] != digest(pcm):
            raise ValueError(f"{phase} trace or PCM differs from its retained identity.")
        trace = json.loads(trace_bytes)
        blocks = callback_check.playing_callbacks(trace, pcm, RATE)
        played = sum(size for _, _, size, _, _ in blocks)
        # The offline bounce ends at FRAMES. Require the live trace to include the following guard.
        if (played <= FRAMES or any(type(status) is not int or status != 1 or ns * RATE > size * 10**9
                                        for _, _, size, ns, status in blocks)):
            raise ValueError(f"{phase} did not complete the reviewed playback within its callback periods.")
        base = blocks[0][1]
        active = pcm[(base + start) * 8:(base + end) * 8]
        outside = pcm[base * 8:(base + start) * 8] + pcm[(base + end) * 8:(base + played) * 8]
        if active != insertion or any(left or right for left, right in struct.iter_unpack("<ff", outside)):
            raise ValueError(f"{phase} insertion PCM disagrees with the reference host.")
        resources = callback_check.callback_resources(trace, blocks)
        qpc = callback_check.callback_qpc_spans(trace, blocks)
        if resources["status"] == "not-measured" or qpc is None:
            raise ValueError(f"{phase} evidence has no calibrated observation for its playing windows.")
        phases[phase] = {**project, "masterFloat32Sha256": digest(master), "waveSha256": digest(wave_bytes),
                         "offlineMasterComparedFrames": frames, "insertionFloat32Sha256": digest(active),
                         "playingCallbacks": len(blocks), "blockSizes": sorted({block[2] for block in blocks}),
                         "maxCallbackNanoseconds": max(block[3] for block in blocks), "projectCoverage": [0, played],
                         "reportedDevice": device, "trace": traced, "resources": resources, "qpc": qpc}
    result = {"scope": "independent-native-gain-insertion-playback-and-offline-master",
              "host": host["host"], "os": host["os"], "arch": host["arch"],
              "hostBinarySha256": host["hostBinarySha256"], "sampleRateHz": RATE,
              "tracedPluginSha256": candidate_plugin, "stateSha256": digest(state), "runs": phases}
    loopback = capture / "master-loopback"
    if loopback.is_dir():
        result["masterLoopback"] = check_sustained_gain(loopback, result, expected, insertion, start, end)
        diagnostics = loopback / "endpoint-diagnostics"
        if diagnostics.is_dir():
            result["endpointDiagnostics"] = check_endpoint_diagnostics(diagnostics, result, expected)
    return result


def first_audible(pcm):
    return next((i for i, (left, right) in enumerate(struct.iter_unpack("<ff", pcm)) if left or right), None)


def check_sustained_gain(directory, peer, offline_master, insertion, start, end):
    """Verify process-mix PCM independently of insertion output, using packet timestamps."""
    receipts = json.loads(read_bounded(directory / "capture.json", 65536))
    reopened = peer["runs"]["reopened"]
    if (any(receipts[key] != peer[key] for key in ("host", "os", "arch", "hostBinarySha256", "tracedPluginSha256"))
            or receipts["projectSha256"] != reopened["projectSha256"]
            or receipts["offlineWaveSha256"] != reopened["waveSha256"]
            or not re.fullmatch(r"[a-f0-9]{64}", receipts["probeSha256"])
            or set(receipts["runs"]) != {"poll", "event"}):
        raise ValueError("The process loopback does not identify the verified host, binary and reopened project.")
    master = offline_master.ljust(SUSTAINED_FRAMES * 8, b"\0")
    master_anchor = first_audible(master)
    if master_anchor is None or not start <= master_anchor < end:
        raise ValueError("The offline master does not start with the reviewed gain region.")
    results = {}
    for mode, receipt in receipts["runs"].items():
        phase = directory / mode
        name = receipt["trace"]
        if not re.fullmatch(r"mix-[0-9]{1,6}\.json", name):
            raise ValueError("Expected a local gain trace filename.")
        paths = {"trace": phase / name, "callbackPcm": (phase / name).with_suffix(".f32"),
                 "packetClock": phase / "packet-clock.json", "loopbackPcm": phase / "loopback.f32le"}
        payload = {label: read_bounded(path, SUSTAINED_CAPTURE_LIMITS[label]) for label, path in paths.items()}
        if any(digest(raw) != receipt[label + "Sha256"] for label, raw in payload.items()):
            raise ValueError(f"{mode} loopback evidence differs from its recorded identity.")
        plugin = json.loads(payload["trace"])
        clock = json.loads(payload["packetClock"])
        blocks = callback_check.playing_callbacks(plugin, payload["callbackPcm"], RATE)
        qpc = callback_check.callback_qpc_spans(plugin, blocks)
        resources = callback_check.callback_resources(plugin, blocks)
        played = sum(block[2] for block in blocks)
        pid = receipt["processId"]
        if (qpc is None or resources["status"] == "not-measured" or type(pid) is not int
                or qpc["processId"] != pid or clock["processId"] != pid or clock["sampleRateHz"] != RATE
                or clock["packetClock"]["waitMode"] != mode
                or clock["packetClock"]["qpcFrequencyHz"] != qpc["frequencyHz"]
                or type(receipt["stopPosition"]) is not int or receipt["stopPosition"] < SUSTAINED_FRAMES
                or receipt["reportedDevice"] != reopened["reportedDevice"]
                or not 0 < receipt["playSentQpc"] <= qpc["windows"][0][3]
                or played < SUSTAINED_FRAMES
                or any(type(status) is not int or status != 1 or ns * RATE > size * 10**9
                       for _, _, size, ns, status in blocks)):
            raise ValueError(f"{mode} does not cover sustained playback in the matching process and clock.")
        launch = {key: clock["packetClock"][key] for key in ("captureReadyQpc", "qpcFrequencyHz")}
        launch.update(playSentQpc=receipt["playSentQpc"], playReplyQpc=receipt["playReplyQpc"])
        launch = callback_check.PACKETS.compare_launch_clock(clock["packetClock"], launch)
        base = blocks[0][1]
        playback = payload["callbackPcm"][base * 8:(base + SUSTAINED_FRAMES) * 8]
        if (playback[start * 8:end * 8] != insertion
                or any(first_audible(playback[left * 8:right * 8]) is not None
                       for left, right in ((0, start), (end, SUSTAINED_FRAMES)))):
            raise ValueError(f"{mode} sustained insertion PCM differs from the reference.")
        copied_onset = first_audible(payload["loopbackPcm"])
        if copied_onset is None:
            raise ValueError(f"{mode} process loopback is silent.")
        packet_info = callback_check.PACKETS.inspect(clock, payload["loopbackPcm"], [copied_onset])
        comparison = callback_check.PACKETS.compare_master(
            clock, payload["loopbackPcm"], packet_info["anchors"][0], master, master_anchor,
            (0, SUSTAINED_FRAMES), require_continuity=True)
        if not comparison["continuity"]["matches"]:
            raise ValueError(f"{mode} master loopback differs: {comparison['continuity']['issueCodes']}.")
        results[mode] = {"trace": name, "inputs": {label: digest(raw) for label, raw in payload.items()},
                         "playingCallbacks": len(blocks), "playingFrames": played, "processId": pid,
                         "blockSizes": sorted({block[2] for block in blocks}),
                         "maxCallbackNanoseconds": max(block[3] for block in blocks),
                         "callbackResources": resources, "launch": launch,
                         "packetClock": packet_info, "comparison": comparison}
    return {"scope": "sustained-windows-process-mix-and-insertion", "probeSha256": receipts["probeSha256"],
            "sampleRateHz": RATE, "runs": results}


def check_endpoint_diagnostics(directory, peer, offline_master):
    """Compare a host endpoint with an independent player given the same offline PCM."""
    host_receipt = json.loads(read_bounded(directory / "host/capture.json", 65536))
    control = json.loads(read_bounded(directory / "control/control.json", 65536))
    reopened = peer["runs"]["reopened"]
    if (any(host_receipt[key] != peer[key] for key in ("host", "hostBinarySha256", "tracedPluginSha256"))
            or host_receipt["projectSha256"] != reopened["projectSha256"]
            or host_receipt["offlineWaveSha256"] != reopened["waveSha256"]
            or control["referenceWaveSha256"] != reopened["waveSha256"]
            or control["nativeInputSha256"] != digest(offline_master)
            or host_receipt["probeSha256"] != peer["masterLoopback"]["probeSha256"]
            or control["probeSha256"] != host_receipt["probeSha256"]
            or set(host_receipt["runs"]) != {"endpoint"} or set(control["runs"]) != {"process", "endpoint"}):
        raise ValueError("Expected peer endpoint and an independent control captured from the same reference PCM.")
    host = host_receipt["runs"]["endpoint"]
    if (host["reportedDevice"] != reopened["reportedDevice"] or type(host["stopPosition"]) is not int
            or host["stopPosition"] < FRAMES):
        raise ValueError("The endpoint run does not identify playback of the verified host project.")
    sources = {
        "hostEndpoint": ("endpoint", directory / "host/endpoint", host, "packet-clock.json", "loopback.f32le",
                         "packetClockSha256", "loopbackPcmSha256"),
        **{f"control{name.title()}": (name, directory / "control" / name, run, "capture.json", "capture.f32le",
                                     "captureSha256", "pcmSha256") for name, run in control["runs"].items()},
    }
    results = {}
    for label, (mode, root, run, clock_name, pcm_name, clock_hash, pcm_hash) in sources.items():
        clock_bytes = read_bounded(root / clock_name, SUSTAINED_CAPTURE_LIMITS["packetClock"])
        pcm = read_bounded(root / pcm_name, SUSTAINED_CAPTURE_LIMITS["loopbackPcm"])
        trace = json.loads(clock_bytes)
        if (run["processId"] != trace["processId"] or run[clock_hash] != digest(clock_bytes)
                or run[pcm_hash] != digest(pcm) or trace["sampleRateHz"] != RATE):
            raise ValueError(f"{label} does not match its verified process and capture identities.")
        if mode == "endpoint" and (type(trace.get("sessionChecks")) is not int or trace["sessionChecks"] < 1
                                   or "playbackLevels" not in trace):
            raise ValueError(f"{label} requires an isolated endpoint and recorded playback levels.")
        if label != "hostEndpoint":
            player_bytes = read_bounded(root / "player.json", 65536)
            player = json.loads(player_bytes)
            if (run["playerSha256"] != digest(player_bytes) or player["fixture"] != "saved-graph-reference-pcm"
                    or player["status"] != "observed" or player["sampleRateHz"] != RATE
                    or player["endpointMixRateHz"] != RATE or player["channels"] != 2
                    or player["sharedModeRateConversion"] is not False or player["preparedPcmMatched"] is not True
                    or player["savedGraphFrames"] * 8 != len(offline_master)
                    or player["submittedFrames"] < player["savedGraphFrames"]):
                raise ValueError("The native player did not submit the reviewed Float32 master.")
        results[label] = device_check.compare_stream_reference(trace, pcm, offline_master, RATE, 0, stream_name=mode)
    if len({run["processId"] for _, _, run, *_ in sources.values()}) != len(sources):
        raise ValueError("Expected independent host and control playback processes.")
    if results["controlProcess"]["status"] != "matched":
        raise ValueError("The independent control did not reproduce the source PCM in the process mix.")
    if any(results[label]["endpointSignalRange"] is None for label in ("hostEndpoint", "controlEndpoint")):
        raise ValueError("Both endpoint runs must contain an observed signal.")
    return {"scope": "shared-endpoint-diagnostics-with-independent-native-pcm-control",
            "probeSha256": control["probeSha256"], "referenceFloat32Sha256": digest(offline_master),
            "endpointActivePcmEqual": results["hostEndpoint"]["endpointSignalSha256"]
                                      == results["controlEndpoint"]["endpointSignalSha256"],
            "captures": results}


def check_restored_gain(capture, source, receipt, review, bundle, audio, *, require_relative_paths=False, peer=None):
    options = {"external_assets": {"optional-audio": audio}}
    scan = read_bounded(capture / "scan.json", 65536)
    plan, state = bundle_example.receiver.prepare(source, receipt, review["receiptSha256"], scan,
                                                   select_native=True, **options)
    reference = gain_example.GAIN_HEADER + struct.pack("<f", 0.75)
    renderer = {"kind": "clap", "id": gain_example.GAIN_PLUGIN}
    if state != reference or plan["nativeDiscovery"]["renderer"] != renderer or "automationPlan" in plan:
        raise ValueError("The reviewed OSTFP does not select the static reference gain device.")
    host = json.loads(read_bounded(capture / "host.json", 65536))
    if (host["archiveSha256"] != digest(source) or host["sampleRateHz"] != RATE
            or host["exportFrameRange"] != [0, FRAMES]):
        raise ValueError("The restored-gain capture does not identify the reviewed OSTFP and render range.")
    project = inspect_edition_ostfp(source, LIMITS, **options)
    production = json.loads(project.read_member("production.json").copy_bytes())
    dry_region, = (region for region in production["audioRegions"] if region["id"] == "source-region")
    dry = project.resolve_resource("production.json", "productionAsset", dry_region["sourceAssetId"]).copy_bytes()
    if {"sha256": digest(dry), "byteLength": len(dry)} != plan["inputIdentity"]:
        raise ValueError("The selected dry media differs from the reviewed input.")
    _, dry_pcm = mono_pcm16(dry)
    first, end = plan["targetFrameRange"]
    cut_start, cut_end = plan["inputAssetFrameRange"]
    program = dry_pcm[cut_start * 2:cut_end * 2]
    retained, external = bundle_clips(bundle, review)
    if (first, end) != retained[:2] or len(program) != (end - first) * 2:
        raise ValueError("The selected dry crop does not match the reviewed placement.")
    expected = bytearray(FRAMES * 6)
    for start, stop, pcm, scale in ((first, end, program, 192), (*external, 256)):
        expected[start * 6:stop * 6] = b"".join(
            (sample * scale).to_bytes(3, "little", signed=True) * 2 for sample, in struct.iter_unpack("<h", pcm)
        )
    runs = {}
    for phase in ("saved", "reopened"):
        native = read_bounded(capture / f"{phase}.rpp", 131072)
        effect_track, external_track = reaper_tracks(native, phase, restored=True)
        plug_in, = re.findall(r'(?m)^      <CLAP "[^"]+" (\S+) ', effect_track)
        encoded, = re.findall(r"(?m)^        <STATE\s*\n[ ]+([A-Za-z0-9+/=]+)\s*\n[ ]+>\s*$", effect_track)
        enabled = re.findall(r"(?m)^      BYPASS (.+)$", effect_track)
        if (plug_in != renderer["id"] or b64decode(encoded, validate=True) != state or enabled != ["0 0 0"]
                or len(re.findall(r"(?m)^      <CLAP ", effect_track)) != 1):
            raise ValueError(f"{phase} does not contain the enabled CLAP effect and reviewed state bytes.")
        media = [reaper_media(capture, effect_track, first, end, program, phase, require_relative_paths),
                 reaper_media(capture, external_track, *external, phase, require_relative_paths)]
        runs[phase] = {"projectSha256": digest(native), "stateSha256": digest(state),
                       **reaper_render(capture, phase, expected), "media": media}
    result = {"scope": "offline-native-CLAP-gain", "host": host, "renderer": renderer,
              "gain": 0.75, "savedState": plan["savedState"], "runs": runs}
    callbacks = capture / "callbacks"
    if callbacks.is_dir():
        result["callbacks"] = check_gain_callbacks(callbacks, native, state, program, first, end, external[1])
    if peer is not None:
        if "callbacks" not in result:
            raise ValueError("The gain peer requires replayable reference host callback evidence.")
        result["peer"] = check_gain_peer(peer, result["callbacks"], state, (first, end, program), external)
    return result


def retain(directory, inventory, transit, reaper, bundle, review, expected, result, *, restored_gain=None, inputs=None,
           gain_peer=None):
    if directory.exists():
        raise FileExistsError(directory)
    transit_files = {"host.json", "saved.wav", "reopened.wav", "native/initial.transit", "native/reopened.transit",
                     *SNAPSHOTS}
    transit_files.update(f"native/{media['path']}" for run in result["runs"].values() for media in run["media"])
    reaper_files = {"host.json", "saved.rpp", "reopened.rpp", "saved.wav", "reopened.wav"}
    reaper_files.update(media["path"] for run in result["reaper"]["runs"].values() for media in run["media"])
    captures = [("transit", transit, transit_files), ("reaper", reaper, reaper_files)]
    if restored_gain is not None:
        files = reaper_files.intersection({"host.json", "saved.rpp", "reopened.rpp", "saved.wav", "reopened.wav"})
        files.add("scan.json")
        files.update(media["path"] for run in result["restoredGain"]["runs"].values() for media in run["media"])
        if "callbacks" in result["restoredGain"]:
            files.add("callbacks/host.json")
            files.update(f"callbacks/{size}/{name}" for size in CALLBACK_SIZES
                         for name in ("trace.json", "callback.f32le"))
        captures.append(("restored-gain", restored_gain, files))
    if gain_peer is not None:
        files = {"capture.json"}
        for phase, run in result["restoredGain"]["peer"]["runs"].items():
            trace = Path(phase, run["trace"]["trace"])
            files.update({phase + ".transit", phase + ".wav", trace.as_posix(), trace.with_suffix(".f32").as_posix()})
            files.update(media["path"] for media in run["media"])
        if "masterLoopback" in result["restoredGain"]["peer"]:
            files.add("master-loopback/capture.json")
            for mode, run in result["restoredGain"]["peer"]["masterLoopback"]["runs"].items():
                root = Path("master-loopback", mode)
                trace = root / run["trace"]
                files.update(path.as_posix() for path in
                             (trace, trace.with_suffix(".f32"), root / "packet-clock.json", root / "loopback.f32le"))
        if "endpointDiagnostics" in result["restoredGain"]["peer"]:
            root = Path("master-loopback/endpoint-diagnostics")
            files.update((root / name).as_posix() for name in
                         ("host/capture.json", "host/endpoint/packet-clock.json", "host/endpoint/loopback.f32le",
                          "control/control.json"))
            files.update((root / "control" / mode / name).as_posix() for mode in ("process", "endpoint")
                         for name in ("capture.json", "capture.f32le", "player.json"))
        captures.append(("restored-gain-peer", gain_peer, files))
    with TemporaryDirectory(dir=directory.parent) as temporary:
        stage = Path(temporary) / "reviewed-capture"
        stage.mkdir()
        (stage / "scan.json").write_bytes(inventory)
        for label, root, files in captures:
            for name in sorted(files):
                source = (root / name).resolve(strict=True)
                if not source.is_relative_to(root.resolve()):
                    raise ValueError("A capture file points outside its evidence directory.")
                target = stage / label / name
                target.parent.mkdir(parents=True, exist_ok=True)
                if label == "transit" and name in SNAPSHOTS:
                    state = json.loads(read_bounded(source, 131072))
                    tracks = [{"id": track["id"], "clips": [
                        {key: clip[key] for key in ("id", "source", "start", "end", "offset")} for clip in track["clips"]
                    ]} for track in state["tracks"]]
                    target.write_text(json.dumps({"sample_rate": state["sample_rate"], "tracks": tracks},
                                                 indent=2, allow_nan=False) + "\n", encoding="utf-8", newline="\n")
                else:
                    shutil.copyfile(source, target)
        replayed = check_transit(stage / "transit", bundle, review, expected)
        replayed["reaper"] = check_reaper(stage / "reaper", bundle, review, expected, require_relative_paths=True)
        if restored_gain is not None:
            source, receipt, audio = inputs
            replayed["restoredGain"] = check_restored_gain(stage / "restored-gain", source, receipt, review,
                                                         bundle, audio, require_relative_paths=True,
                                                         peer=(stage / "restored-gain-peer") if gain_peer else None)
        if replayed != result:
            raise ValueError("The copied evidence changed during retention.")
        stage.rename(directory)


def load_reviewed_native_report(path, expected_sha256, source, receipt):
    raw = read_bounded(path, LIMITS.max_expanded_bytes)
    if digest(raw) != expected_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The native review does not match its pinned hash.",
                       pointer="/nativeReview")
    try:
        reviewed = bundle_example.receiver.inventory_contract.load_json(raw)
    except ValueError as error:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a JSON native capture report.",
                       pointer="/nativeReview") from error
    if not isinstance(reviewed, dict) or reviewed.get("status") != "verified" or not isinstance(reviewed.get("runs"), dict):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a verified native capture report.", pointer="/nativeReview")
    if reviewed.get("archiveIdentity") != {"sha256": digest(source), "byteLength": len(source)}:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed native capture belongs to different OSTFP bytes.",
                       pointer="/nativeReview/archiveIdentity")
    if reviewed.get("receiptSha256") != digest(receipt):
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed native capture belongs to a different handoff receipt.",
                       pointer="/nativeReview/receiptSha256")
    return reviewed


def assess_host_binary(reviewed, export_sha256, slot, executable):
    host = reviewed.get("host") if slot == "primary" else reviewed.get("reaper")
    if slot == "secondary" and isinstance(host, dict):
        host = host.get("host")
    pointer = "/nativeReview/host" if slot == "primary" else "/nativeReview/reaper/host"
    if not isinstance(host, dict) or host.get("dawprojectSha256") != export_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The selected host review identifies a different handoff export.",
                       pointer=pointer + "/dawprojectSha256")
    expected = host.get("hostBinarySha256")
    pointer += "/hostBinarySha256"
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise SdkError("SDK.INVALID_STRUCTURE", "The selected host review has no valid executable hash.", pointer=pointer)
    try:
        if not executable.is_file():
            raise FileNotFoundError(executable)
        with executable.open("rb") as stream:
            observed = file_digest(stream, "sha256").hexdigest()
    except OSError:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The selected local host executable could not be read.",
                       pointer=pointer) from None
    if observed != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "The selected executable differs from the reviewed host.",
                       pointer=pointer)
    return {"slot": slot, "sha256": observed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "receipt", "inventory", "external_wave"):
        parser.add_argument(name, type=Path)
    parser.add_argument("capture", type=Path, nargs="?")
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--reaper", type=Path, help="Optional second-host capture made by a placement adapter")
    parser.add_argument("--restored-gain", type=Path, help="Optional offline capture of the installed native gain")
    parser.add_argument("--restored-gain-peer", type=Path, help="Optional independent playback and export of the same gain")
    parser.add_argument("--retain", type=Path, help="Copy the files used by the verified two-host replay")
    parser.add_argument("--reviewed-native-report", type=Path, help="Pin replay to an existing native capture report")
    parser.add_argument("--reviewed-native-report-sha256", help="Trusted hash of the native capture report")
    parser.add_argument("--assess-only", action="store_true",
                        help="Verify current handoff inputs and the pinned review before opening a native capture")
    parser.add_argument("--host-executable", type=Path, help="Check the selected local executable without launching it")
    parser.add_argument("--host-slot", choices=("primary", "secondary"),
                        help="Select the primary or secondary host in the pinned native capture report")
    args = parser.parse_args()
    if not args.assess_only and args.capture is None:
        parser.error("A native capture is required for replay.")
    if args.assess_only and (args.reviewed_native_report is None or any(
        option is not None for option in (args.capture, args.reaper, args.restored_gain, args.restored_gain_peer, args.retain)
    )):
        parser.error("--assess-only requires a reviewed native report and no capture or output paths.")
    if ((args.host_slot is None) != (args.host_executable is None)
            or (args.host_slot is not None and not args.assess_only)):
        parser.error("--host-slot and --host-executable must be used together with --assess-only.")
    if args.retain is not None and args.reaper is None:
        parser.error("--retain requires captures from both hosts.")
    if args.restored_gain_peer is not None and args.restored_gain is None:
        parser.error("--restored-gain-peer requires --restored-gain.")
    pin = args.reviewed_native_report_sha256
    if (args.reviewed_native_report is None) != (pin is None) or (
        pin is not None and re.fullmatch(r"[0-9a-f]{64}", pin) is None
    ):
        parser.error("Provide the reviewed native report and its lowercase SHA-256 together.")
    source = read_bounded(args.archive, LIMITS.max_archive_bytes)
    receipt = read_bounded(args.receipt, 65536)
    reviewed = None
    if args.reviewed_native_report is not None:
        try:
            reviewed = load_reviewed_native_report(args.reviewed_native_report, pin, source, receipt)
        except SdkError as error:
            print(json.dumps({"status": "refused", "code": error.diagnostic.code,
                              "pointer": error.pointer, "cause": error.diagnostic.message}))
            return 1
    inventory = read_bounded(args.inventory, 65536)
    audio = read_bounded(args.external_wave, LIMITS.max_expanded_bytes)
    review, bundle, expected = bundle_example.prepare(source, receipt, args.receipt_sha256, inventory,
                                                     audio, "optional-audio", "external-region")
    if bundle is None:
        if args.assess_only:
            print(json.dumps(review, indent=2, allow_nan=False))
            return 1
        parser.exit(1, json.dumps(review) + "\n")
    if reviewed is not None:
        host = reviewed.get("host")
        if not isinstance(host, dict) or host.get("dawprojectSha256") != review["dawprojectSha256"]:
            print(json.dumps({"status": "refused", "code": "SDK.STALE_ARTIFACT",
                              "pointer": "/nativeReview/host/dawprojectSha256",
                              "cause": "The reviewed native capture identifies a different handoff export."}))
            return 1
        if args.assess_only:
            ready = {"status": "ready", "scope": "reviewed-handoff-inputs",
                     "archiveIdentity": review["archiveIdentity"], "receiptSha256": review["receiptSha256"],
                     "nativeReviewSha256": pin, "dawprojectSha256": review["dawprojectSha256"]}
            if args.host_executable is not None:
                try:
                    ready["hostExecutable"] = assess_host_binary(
                        reviewed, review["dawprojectSha256"], args.host_slot, args.host_executable)
                except SdkError as error:
                    print(json.dumps({"status": "refused", "code": error.diagnostic.code,
                                      "pointer": error.pointer, "cause": error.diagnostic.message}))
                    return 1
            print(json.dumps(ready))
            return 0
    result = check_transit(args.capture, bundle, review, expected)
    if args.reaper is not None:
        result["reaper"] = check_reaper(args.reaper, bundle, review, expected,
                                       require_relative_paths=args.retain is not None)
    if args.restored_gain is not None:
        result["restoredGain"] = check_restored_gain(args.restored_gain, source, receipt, review, bundle, audio,
                                                     require_relative_paths=args.retain is not None,
                                                     peer=args.restored_gain_peer)
    # Compare the persisted JSON model. Some capture helpers use tuples in
    # memory, which are arrays when written into the pinned report.
    serialized = json.dumps(result, indent=2, allow_nan=False)
    if reviewed is not None and json.loads(serialized) != reviewed:
        print(json.dumps({"status": "refused", "code": "SDK.STALE_ARTIFACT", "pointer": "/nativeReview/runs",
                          "cause": "The saved native capture differs from the reviewed result."}))
        return 1
    if args.retain is not None:
        retain(args.retain, inventory, args.capture, args.reaper, bundle, review, expected, result,
               restored_gain=args.restored_gain, inputs=(source, receipt, audio), gain_peer=args.restored_gain_peer)
    print(serialized)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
