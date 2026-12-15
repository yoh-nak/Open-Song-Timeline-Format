#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Replay the plain and scoped CLAP receivers' native MIDI 1.0 control."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import struct


EXPECTED_MESSAGES = [
    (0, [0xB0, 121, 0]),
    (0, [0x90, 69, 64]),
    (2400, [0x80, 69, 0]),
    (2400, [0x90, 69, 96]),
    (4800, [0x80, 69, 0]),
]
WINDOW_FRAMES = 6000
FRAME_BYTES = 8


def capture(path, should_sound):
    trace = json.loads(path.read_bytes())
    timing = trace["callbackTiming"]
    pcm_info = trace["callbackPcm"]
    if (trace["sampleRate"] != 48000 or trace["omitted"] or timing["omitted"]
            or not timing["blocks"] or any(
                frames != 512 or outcome != 1 for frames, _, outcome in timing["blocks"]
            )):
        raise ValueError(f"{path}: expected complete successful 48 kHz, 512-frame callbacks")
    frames = sum(block[0] for block in timing["blocks"])
    pcm_path = path.with_suffix(".f32")
    if (not pcm_info["written"] or pcm_info["file"] != pcm_path.name
            or pcm_info["encoding"] != "float32-interleaved" or pcm_info["byteOrder"] != "little"
            or pcm_info["channels"] != 2 or pcm_info["frames"] != frames
            or pcm_info["activationFrames"] != frames):
        raise ValueError(f"{path}: expected complete little-endian stereo callback PCM")
    events = trace["events"]
    if not events or any(event["type"] != 10 or event["port"] != 0
                         or event["offset"] != event["frame"] % 512 for event in events):
        raise ValueError(f"{path}: expected located MIDI 1.0 messages on the first port")
    onset = events[0]["frame"]
    if onset < 0 or [(event["frame"] - onset, event["midi"])
                     for event in events] != EXPECTED_MESSAGES:
        raise ValueError(f"{path}: unexpected MIDI 1.0 control sequence")
    pcm = pcm_path.read_bytes()
    if len(pcm) != frames * FRAME_BYTES or onset + WINDOW_FRAMES > frames:
        raise ValueError(f"{path}: missing PCM in the comparison window")
    start, end = onset * FRAME_BYTES, (onset + WINDOW_FRAMES) * FRAME_BYTES
    if any(pcm[:start]) or any(pcm[end:]):
        raise ValueError(f"{path}: expected silence outside the comparison window")
    window = pcm[start:end]
    peak = 0.0
    for left, right in struct.iter_unpack("<ff", window):
        if not math.isfinite(left) or left != right:
            raise ValueError(f"{path}: expected identical finite samples on both channels")
        peak = max(peak, abs(left))
    if (peak > 0) != should_sound:
        raise ValueError(f"{path}: unexpected sounding or silent receiver")
    return window, {"callbacks": len(timing["blocks"]), "onset": onset, "peak": peak}


def compare(before, reopened, should_sound):
    first, first_report = capture(before, should_sound)
    second, second_report = capture(reopened, should_sound)
    if first != second:
        raise ValueError("Project reopen changed the aligned callback PCM")
    return {
        "frames": WINDOW_FRAMES,
        "sha256": hashlib.sha256(first).hexdigest(),
        "before": first_report,
        "reopened": second_report,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plain", nargs=2, type=Path, required=True, metavar=("BEFORE", "REOPENED"))
    parser.add_argument("--scoped", nargs=2, type=Path, required=True, metavar=("BEFORE", "REOPENED"))
    args = parser.parse_args()
    try:
        result = {"plainMidi1": compare(*args.plain, True), "scopedMpeUmp": compare(*args.scoped, False)}
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
