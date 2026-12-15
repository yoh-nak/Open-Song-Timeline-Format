# SPDX-License-Identifier: MIT
"""Verify a host-authored MIDI 1.0 channel bend through a CLAP receiver."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
import re
from struct import iter_unpack

from check_stacked_note_daw import clap_timeline_frame, read_bounded
from check_vst3_address_fallback import FRAMES, RATE, TOLERANCE, reference_voice

# REAPER's saved MIDI item has a 960 PPQ grid at 120 BPM.
STORED = (
    ("note", 0, 4675, 1, 69, 64),
    ("note", 2400, 6600, 2, 69, 96),
    ("cc", 3600, 224, 2, 16383),
    ("cc", 4200, 224, 2, 0),
    ("cc", 4500, 224, 2, 8192),
)


def capture_files(directory):
    [trace_path] = sorted((directory / "trace").glob("notes-*.json"))
    return {
        "driver.txt": read_bounded(directory / "driver.txt", 1024),
        "stored-notes.txt": read_bounded(directory / "stored-notes.txt", 4096),
        "trace/notes-capture.json": read_bounded(trace_path, 1_000_000),
        "audio.f32le": read_bounded(directory / "audio.f32le", FRAMES * 8),
    }


def assess(files):
    stored = files["stored-notes.txt"].decode("ascii").splitlines()
    if stored != [" ".join(map(str, row)) for row in STORED]:
        raise ValueError("Saved MIDI gates, channels or bend values differ from the fixture.")

    expected = []
    voices = {}
    for kind, *fields in STORED:
        if kind == "note":
            start, end, channel, key, velocity = fields
            expected.extend(((start, [0x90 | channel, key, velocity]), (end, [0x80 | channel, key, 0])))
            voices[channel] = (start, end, velocity / 127, [])
        else:
            frame, status, channel, value = fields
            expected.append((frame, [status | channel, value & 127, value >> 7]))
            offset = value - 8192
            normalized = offset / (8192 if offset < 0 else 8191)
            voices[channel][3].append((frame, 440 * 2 ** (normalized / 6)))

    raw_trace = files["trace/notes-capture.json"]
    trace = json.loads(raw_trace)
    if trace["sampleRate"] != RATE or trace["omitted"] != 0:
        raise ValueError("Expected a complete 48 kHz CLAP trace.")
    observed = []
    for event in trace["events"]:
        frame = clap_timeline_frame(event, RATE)
        if frame < FRAMES:
            if event["type"] != 10 or event["port"] != 0:
                raise ValueError("Expected raw MIDI events on CLAP port zero.")
            observed.append((frame, event["midi"]))
    if observed != sorted(expected):
        raise ValueError("The CLAP callback did not receive the saved MIDI events at their expected frames.")

    pcm = files["audio.f32le"]
    if len(pcm) != FRAMES * 8:
        raise ValueError("Expected 10000 frames of stereo Float32 PCM.")
    peak = 0.0
    for frame, samples in enumerate(iter_unpack("<ff", pcm)):
        expected_sample = sum(reference_voice(frame, start, end, gain, frequency_steps=steps)
                              for start, end, gain, steps in voices.values())
        if not all(isfinite(sample) for sample in samples):
            raise ValueError(f"Nonfinite PCM sample at frame {frame}.")
        peak = max(peak, *(abs(sample - expected_sample) for sample in samples))
    if peak > TOLERANCE:
        raise ValueError(f"PCM differs from the channel-isolated bend reference by {peak}.")
    return pcm, {"traceSha256": sha256(raw_trace).hexdigest(), "maxAbsoluteError": peak}


def verify(root, retained=None):
    project = read_bounded(root / "notes.rpp", 1_000_000)
    files = {role: capture_files(root / role) for role in ("first", "reopen")}
    driver = files["first"]["driver.txt"].decode("ascii").strip()
    build = re.fullmatch(r"([0-9.]+)/x64 WASAPI 48000 (1024)", driver)
    if not build or driver != files["reopen"]["driver.txt"].decode("ascii").strip():
        raise ValueError("Expected matching REAPER x64 WASAPI settings on both captures.")
    before, first = assess(files["first"])
    after, reopen = assess(files["reopen"])
    if before != after:
        raise ValueError("PCM changed after reopening the saved project.")
    if retained is not None:
        retained.mkdir()
        (retained / "notes.rpp").write_bytes(project)
        for role, capture in files.items():
            (retained / role / "trace").mkdir(parents=True)
            for name, data in capture.items():
                (retained / role / name).write_bytes(data)
    return {
        "status": "verified",
        "scope": "host-authored-midi1-channel-bend-to-clap-after-project-reload",
        "sampleRateHz": RATE,
        "frames": FRAMES,
        "bendRangeSemitones": 2,
        "absoluteTolerance": TOLERANCE,
        "host": {"name": "REAPER", "version": build[1], "os": "Windows", "architecture": "x64",
                 "driver": "WASAPI", "blockFrames": int(build[2])},
        "projectSha256": sha256(project).hexdigest(),
        "pcmSha256": sha256(before).hexdigest(),
        "captures": {"first": first, "reopen": reopen},
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--retain", type=Path, help="Copy only verified evidence into a new directory")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.capture, args.retain), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify CLAP channel bend: {error}\n")
