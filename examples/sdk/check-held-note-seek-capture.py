# SPDX-License-Identifier: MIT
"""Verify native cold seek or muted prefix playback for a two-note instrument fixture."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import struct
import sys

from ostfp_handoff_preview import digest

wave_reader = import_module("check-retained-dawproject-capture")
sys.path.insert(0, str(Path(__file__).resolve().parent / "tools-editing"))
from check_sidechain_daw_wave import host_artifact_identity
from check_stacked_note_daw import clap_timeline_frame


RATE = 48000
SEEK = 12000
ANCHOR = 48000
END = 96000
RELEASE = 480
STRIDE = 8
PROCESS_CAPTURE_LIMIT = RATE * 10 * STRIDE


def samples(pcm, start, end):
    return pcm[start * STRIDE:end * STRIDE]


def read_capture(folder):
    receipt_bytes = wave_reader.read_bounded(folder / "capture.json", 4096)
    receipt = json.loads(receipt_bytes)
    capture = wave_reader.read_bounded(folder / "loopback.f32le", PROCESS_CAPTURE_LIMIT)
    keys = ("processId", "sampleRateHz", "channels", "frames", "packets", "discontinuities", "timestampErrors")
    if (not isinstance(receipt, dict) or any(type(receipt.get(key)) is not int for key in keys) or receipt["processId"] < 1
            or receipt["sampleRateHz"] != RATE or receipt["channels"] != 2
            or len(capture) != receipt["frames"] * STRIDE or receipt["packets"] <= 0
            or receipt["discontinuities"] != 0 or receipt["timestampErrors"] != 0):
        raise ValueError("Expected continuous 48 kHz stereo process capture with no timestamp errors.")
    return receipt_bytes, receipt, capture


def read_trace(trace_path):
    trace_bytes = wave_reader.read_bounded(trace_path, 1_000_000)
    trace = json.loads(trace_bytes)
    if (not isinstance(trace, dict) or trace.get("sampleRate") != RATE or trace.get("omitted") != 0
            or not isinstance(trace.get("events"), list) or not all(isinstance(event, dict) for event in trace["events"])):
        raise ValueError("Expected a complete 48 kHz CLAP trace.")
    events = trace["events"]
    actual = [(clap_timeline_frame(event, RATE), event["type"], event["key"]) for event in events]
    ids = [event["noteId"] for event in events]
    active = [event["frame"] for event in events]
    if (len(events) != 4 or any(type(value) is not int or value < 0 for value in (*ids, *active))
            or ids[0] != ids[1] or ids[2] != ids[3] or ids[0] == ids[2]
            or any(event["channel"] != 0 for event in events)):
        raise ValueError("The instrument trace does not bind the two note lifetimes.")
    return trace_bytes, actual, ids, active


def unique_capture_offset(capture, signature):
    offset = capture.find(signature)
    if offset < 0 or offset % STRIDE or not any(signature) or capture.find(signature, offset + 1) != -1:
        raise ValueError("Expected a unique, frame-aligned PCM signature in the process capture.")
    return offset // STRIDE


def verify(folder, trace_path, host, instrument):
    receipt_bytes, receipt, capture = read_capture(folder)
    trace_bytes, actual, ids, active = read_trace(trace_path)
    if actual != [(0, 0, 69), (SEEK, 1, 69), (ANCHOR, 0, 72), (72000, 1, 72)]:
        raise ValueError("The instrument trace does not show the fixture release and following note.")
    if (not SEEK < active[1] - active[0] < ANCHOR
            or active[2] - active[1] != ANCHOR - SEEK or active[3] - active[2] != 24000):
        raise ValueError("The instrument trace does not bind the seek and note lifetimes to the activation clock.")

    reference_bytes = wave_reader.read_bounded(folder / "reference.wav", 2_000_000)
    cut_bytes = wave_reader.read_bounded(folder / "cut.wav", 2_000_000)
    ref_frames, reference = wave_reader.float32_wave(reference_bytes, 2)
    cut_frames, cut = wave_reader.float32_wave(cut_bytes, 2)
    onset = unique_capture_offset(capture, samples(reference, 0, 128))
    prior_count = active[1] - active[0]
    seek = onset + prior_count
    if (ref_frames != END or cut_frames != END - SEEK or seek + cut_frames > receipt["frames"]
            or samples(capture, onset, seek) != samples(reference, 0, prior_count)):
        raise ValueError("The process capture differs from the continuous prefix.")
    tail = samples(capture, seek, seek + RELEASE)
    if not any(tail) or not all(isfinite(value) for (value,) in struct.iter_unpack("<f", tail)):
        raise ValueError("Expected a finite, audible release after repositioning.")
    gap = samples(cut, RELEASE, ANCHOR - SEEK)
    if (any(gap) or not any(samples(reference, SEEK + RELEASE, ANCHOR))
            or samples(reference, ANCHOR + RELEASE, END) != samples(cut, ANCHOR - SEEK + RELEASE, cut_frames)
            or samples(capture, seek + RELEASE, seek + cut_frames) != samples(cut, RELEASE, cut_frames)):
        raise ValueError("The silent held-note interval or subsequent note does not match the cold-seek reference.")

    return {"format": "OSTF-NativeHeldNoteSeekObservation-1", "outcome": "held-note-not-reconstructed",
            "sampleRateHz": RATE, "seekSongFrame": SEEK, "anchorSongFrame": ANCHOR,
            "observedEvents": [{"activationFrame": frame, "songFrame": song, "type": kind, "pitch": pitch, "noteId": note_id}
                               for frame, (song, kind, pitch), note_id in zip(active, actual, ids, strict=True)],
            "captureFrameRanges": {"continuousPrefix": [onset, seek], "release": [seek, seek + RELEASE],
                                   "silentBeforeNextNote": [seek + RELEASE, seek + ANCHOR - SEEK],
                                   "coldSeekMatch": [seek + RELEASE, seek + cut_frames]},
            "artifacts": {"host": host_artifact_identity(host), "instrument": host_artifact_identity(instrument),
                          "traceSha256": digest(trace_bytes), "captureSha256": digest(capture),
                          "captureReceiptSha256": digest(receipt_bytes),
                          "referenceSha256": digest(reference_bytes), "cutSha256": digest(cut_bytes)}}


def verify_muted_prefix(folder, trace_path, host, instrument, requested, gate_module=None):
    receipt_bytes, receipt, capture = read_capture(folder)
    trace_bytes, actual, ids, active = read_trace(trace_path)
    expected = [(0, 0, 69), (ANCHOR, 1, 69), (ANCHOR, 0, 72), (72000, 1, 72)]
    if actual != expected or [frame - active[0] for frame in active] != [row[0] for row in expected]:
        raise ValueError("The gated playback did not process both notes continuously from frame zero.")
    reference_bytes = wave_reader.read_bounded(folder / "reference.wav", 2_000_000)
    reference_frames, reference = wave_reader.float32_wave(reference_bytes, 2)
    if reference_frames != END or not any(samples(reference, requested, requested + 1)):
        raise ValueError("Expected the full reference export and an audible sample at the requested boundary.")
    # The transition between the two pitches gives a unique signature after the gate opens.
    anchor_start = ANCHOR - 64
    origin = unique_capture_offset(capture, samples(reference, anchor_start, ANCHOR + 192)) - anchor_start
    if origin < 0 or origin + END > receipt["frames"]:
        raise ValueError("The live capture does not cover the whole gated playback.")
    rendering = {"live": samples(capture, origin, origin + END)}
    artifacts = {"host": host_artifact_identity(host), "instrument": host_artifact_identity(instrument),
                 "savedProject": host_artifact_identity(folder / "gated.project"),
                 "traceSha256": digest(trace_bytes), "captureSha256": digest(capture),
                 "captureReceiptSha256": digest(receipt_bytes), "referenceSha256": digest(reference_bytes)}
    if gate_module is not None:
        artifacts["gateModule"] = host_artifact_identity(gate_module)
    for name, filename in (("offline", "gated-bounce.wav"), ("reopened", "gated-reopened.wav")):
        payload = wave_reader.read_bounded(folder / filename, 2_000_000)
        frames, pcm = wave_reader.float32_wave(payload, 2)
        if frames != END:
            raise ValueError(f"The {name} export has the wrong extent.")
        rendering[name] = pcm
        artifacts[filename] = digest(payload)
    outcomes = {}
    for name, pcm in rendering.items():
        opening = next((frame for frame in range(ANCHOR) if any(samples(pcm, frame, frame + 1))), None)
        if opening is None or opening < requested or samples(pcm, opening, END) != samples(reference, opening, END):
            raise ValueError(f"The {name} output leaks before the gate or differs after it opens.")
        outcomes[name] = {"firstAudibleSongFrame": opening, "delayFrames": opening - requested,
                          "exactFromRequestedFrame": pcm == bytes(requested * STRIDE) + samples(reference, requested, END)}
    if rendering["offline"] != rendering["reopened"]:
        raise ValueError("The gated offline waveform changed after saving and reopening.")
    return {"format": "OSTF-NativeMutedPrefixObservation-1", "requestedFirstAudibleFrame": requested,
            "sampleRateHz": RATE, "liveCaptureOrigin": origin, "waveforms": outcomes,
            "observedEvents": [{"activationFrame": frame, "songFrame": song, "type": kind, "pitch": pitch, "noteId": note_id}
                               for frame, (song, kind, pitch), note_id in zip(active, actual, ids, strict=True)],
            "artifacts": artifacts}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("trace", type=Path)
    parser.add_argument("host", type=Path)
    parser.add_argument("instrument", type=Path)
    parser.add_argument("--muted-prefix-frame", type=int, help="Check gated continuous playback at this requested frame")
    parser.add_argument("--gate-module", type=Path, help="Record the optional effect binary used as the gate")
    parser.add_argument("--require-exact-prefix", action="store_true", help="Fail unless every gate opens at the requested frame")
    args = parser.parse_args()
    if args.muted_prefix_frame is None and (args.gate_module is not None or args.require_exact_prefix):
        parser.error("Gate options require --muted-prefix-frame.")
    try:
        if args.muted_prefix_frame is None:
            result = verify(args.folder, args.trace, args.host, args.instrument)
        elif not 0 < args.muted_prefix_frame < ANCHOR - 64:
            parser.error("The muted prefix must end within the first note and before the alignment signature.")
        else:
            result = verify_muted_prefix(args.folder, args.trace, args.host, args.instrument, args.muted_prefix_frame,
                                         args.gate_module)
            if args.require_exact_prefix:
                delayed = [f"{name}: {item['delayFrames']} frames" for name, item in result["waveforms"].items()
                           if not item["exactFromRequestedFrame"]]
                if delayed:
                    parser.exit(2, f"Gate did not open at the requested frame ({', '.join(delayed)}).\n")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
