# SPDX-License-Identifier: MIT
"""Replay host callback timing and the recovered PCM from a pinned master trace."""

from fractions import Fraction
from importlib import import_module
from io import BytesIO
import json
from struct import iter_unpack
import wave

from preset_map_inputs import read_bounded, unique_object

master = import_module("replay-retained-preset-live")
trace = import_module("check-frozen-transit-seek")
waveform = import_module("check-retained-dawproject-capture")
linear = import_module("check-native-linear-gain-playback")
PHASES = ("restored", "withdrawn", "reopened", "late")


def load_json(path):
    return json.loads(read_bounded(path, 65536), object_pairs_hook=unique_object)


def switch_frame(document, sample_rate):
    if document["omitted"]:
        raise ValueError("The parameter trace omitted events.")
    enabled = [event for event in document["events"]
               if event["type"] == 5 and event["paramId"] == 0 and event["value"] == 1]
    if not enabled:
        return None
    if len(enabled) != 1:
        raise ValueError("The trace contains more than one enable event.")
    event, = enabled
    return round(Fraction(event["transportSecondsQ31"] * sample_rate,
                          trace.CLAP_SECTIME_FACTOR)) + event["offset"]


def replay(directory, live_result, callback_sha256):
    root = directory / "callback"
    raw = read_bounded(root / "observation.json", 65536)
    if master.identity(raw)["sha256"] != callback_sha256:
        raise ValueError("The callback observation differs from the reviewed SHA-256.")
    contract = json.loads(raw, object_pairs_hook=unique_object)
    source = live_result["source"]
    sample_rate = live_result["sampleRateHz"]
    if (contract["format"] != "OSTF-RetainedPresetCallback-1" or contract["source"] != source
            or contract["sampleRateHz"] != sample_rate or set(contract["phases"]) != set(PHASES)):
        raise ValueError("The callback observation belongs to another recovery or clock.")
    offline = read_bounded(directory / "offline" / "restored.wav", 2_000_000)
    if master.identity(offline) != contract["offlineWave"]:
        raise ValueError("The offline reference audio differs from the reviewed bytes.")
    frames, pcm = waveform.float32_wave(offline, 2, sample_rate)
    if frames != contract["referenceFrames"]:
        raise ValueError("The offline reference has a different extent.")
    native_session = read_bounded(root / "saved.project", 8 * 1024 * 1024)
    if master.identity(native_session) != contract["savedProject"]:
        raise ValueError("The saved session differs from the project reopened for playback.")
    first, last = source["range"]
    if not 0 < first < last < frames:
        raise ValueError("The reference must cover the complete retained interval.")
    reopened_audio = read_bounded(root / "Audio Files" / "Retained audio.wav", 2_000_000)
    reopened_frames, reopened_pcm = waveform.float32_wave(reopened_audio, 1, sample_rate)
    if reopened_frames != last - first:
        raise ValueError("The saved media differs from the retained interval.")
    recovered_wave = read_bounded(root / "recovered.wav", 2_000_000)
    if master.identity(recovered_wave) != source["wave"]:
        raise ValueError("The saved media was derived from another recovered WAV.")
    with wave.open(BytesIO(recovered_wave), "rb") as stream:
        wave_pcm = stream.readframes(reopened_frames)
    if any(a != b / 32768 for (a,), (b,) in
           zip(iter_unpack("<f", reopened_pcm), iter_unpack("<h", wave_pcm), strict=True)):
        raise ValueError("The saved media samples differ from the recovered WAV.")
    expected = tuple(iter_unpack("<ff", pcm))
    for channel in ("left", "right"):
        mismatch, _ = waveform.compare_float_render(pcm, wave_pcm, 0, first, last, -3, channel)
        if mismatch is not None:
            raise ValueError("The offline reference differs from the recovered WAV and measured center pan.")
    measured = {}
    processes = set()
    for phase in PHASES:
        row, _, _ = replay_phase(root / phase, phase, contract["phases"][phase],
                                     expected, first, last, sample_rate, contract["tapSha256"], processes)
        measured[phase] = row
    result = {"scope": "retained-preset-host-master-blocks", "host": contract["host"],
              "device": contract["device"], "sampleRateHz": sample_rate, "phases": measured}
    if "activity" in contract:
        observation = contract["activity"]
        row, trace_file, document = replay_phase(
            root / "activity", "late", observation, expected, first, last, sample_rate,
            observation["tapSha256"], processes,
        )
        pcm = read_bounded(trace_file.with_suffix(".f32"), trace.CALLBACK_PCM_LIMIT)
        playing = linear.playing_callbacks(document, pcm, sample_rate)
        counters = linear.callback_resources(document, playing)
        if counters["status"] == "not-measured":
            raise ValueError("The promised callback activity is missing its calibration and counters.")
        result["activity"] = {**row, "recordedCallbacks": len(document["callbackTiming"]["blocks"]),
                              "tapSha256": observation["tapSha256"], "resources": counters}
    return result


def replay_phase(folder, phase, observation, expected, first, last, sample_rate, tap_sha256, processes):
    report = load_json(folder / "observed.json")
    pid = report["pid"]
    if (report["phase"] != phase or type(pid) is not int or pid <= 0 or pid in processes
            or report["pluginSha256"] != tap_sha256
            or master.identity(read_bounded(folder / "observed.json", 65536)) != observation["control"]
            or not all(report[key]["playing"] is True for key in ("before", "after", "end"))):
        raise ValueError(f"{phase}: invalid control observation or process reuse.")
    trace_file, document = trace.playing_trace(folder, "mix")
    if master.identity(read_bounded(trace_file, trace.TRACE_LIMIT)) != observation["trace"]:
        raise ValueError(f"{phase}: the callback trace differs from the reviewed bytes.")
    blocks, skips, digest = trace.playing_capture(folder, sample_rate=sample_rate)
    final_frame = blocks[-1][0] + len(blocks[-1][1]) // 2
    frames = len(expected)
    if skips or final_frame < frames or digest != observation["pcmSha256"]:
        raise ValueError(f"{phase}: incomplete or altered callback PCM.")
    entry = switch_frame(document, sample_rate)
    if phase == "withdrawn":
        if report["pset"] is not None or entry is not None:
            raise ValueError("A withdrawn preset enabled playback.")
    elif (report["pset"] != {"value": 1} or entry is None
          or not 0 < report["before"]["position"] <= entry < report["end"]["position"]):
        raise ValueError(f"{phase}: activation was not observed during playback.")
    if phase == "late":
        if not first < entry < last or not any(left or right for left, right in expected[first:entry]):
            raise ValueError("The late control did not delay otherwise audible media.")
    elif entry is not None and entry >= first:
        raise ValueError(f"{phase}: activation missed the start of the retained interval.")
    for start, block in blocks:
        for position, pair in enumerate(zip(block[::2], block[1::2]), start):
            if position >= frames:
                break
            reference = (0.0, 0.0) if entry is None or position < entry else expected[position]
            if pair != reference:
                raise ValueError(f"{phase}: master PCM differs at project frame {position}.")
    processes.add(pid)
    row = {"processId": pid, "enabledFrame": entry, "comparedStereoFrames": frames,
           "playingCallbacks": len(blocks), "endFrame": final_frame}
    return row, trace_file, document
