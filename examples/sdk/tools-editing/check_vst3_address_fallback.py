# SPDX-License-Identifier: MIT
"""Replay the VST3 address fallback, ambiguity control and saved-project captures."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from math import isfinite, sin, tau
from pathlib import Path
from struct import iter_unpack

from check_stacked_note_daw import read_vst3_capture, retain_capture_file
from check_vst3_note_trace import compare

RATE = 48000
FRAMES = 10000
TOLERANCE = 2e-7
CONTROL_REFERENCE_FRAMES = 1024


def reference_voice(frame, start, end, velocity, *, expression_gain=1.0, frequency_steps=(), base_frequency=440,
                    rate=RATE, expression_frame=3600):
    age = frame - start
    attack = (rate + 999) // 1000
    release = (rate + 99) // 100
    if age < 0 or frame >= end + release:
        return 0.0
    gain = velocity / 8 * min(1, (age + 1) / attack)
    if frame >= expression_frame:
        gain *= expression_gain
    if frame >= end:
        gain *= 1 - (frame - end + 1) / release
    phase_samples = age * base_frequency
    previous = base_frequency
    for position, frequency in frequency_steps:
        phase_samples += max(0, frame - position) * (frequency - previous)
        previous = frequency
    return gain * sin(phase_samples * tau / rate)


def assess_case(events, before, reopened, *, split):
    channel = int(split)
    expected = ((0, 0, 0, 64 / 127), (2400, 0, channel, 96 / 127), (3600, 3, 0, 32 / 127),
                (4800, 1, 0, 0), (7200, 1, channel, 0))
    if len(events) != len(expected):
        raise ValueError("Expected exactly five VST3 events within the measured window.")
    for event, (frame, event_type, midi_channel, value) in zip(events, expected, strict=True):
        if (event["frame"], event["type"], event["bus"], event["channel"], event["key"]) != (
                frame, event_type, 0, midi_channel, 69) or abs(event["value"] - value) > 1e-7:
            raise ValueError("A VST3 event differs from the fixture's position, address or value.")
    if any(event["noteId"] != -1 for event in events):
        raise ValueError("The address fallback fixture requires an unspecified native note ID on every event.")
    expected_errors = [0, 0, 0, 0, 0] if split else [0, 11, 0, 0, 5]
    if [event["blockError"] for event in events] != expected_errors:
        raise ValueError("VST3 block outcomes do not match the address fallback or ambiguity control.")
    if len(before) != FRAMES * 8 or before != reopened:
        raise ValueError("Expected byte-identical complete stereo Float32 PCM after reopening.")
    peak = 0.0
    for frame, samples in enumerate(iter_unpack("<ff", before)):
        if not all(isfinite(sample) for sample in samples):
            raise ValueError("Expected finite PCM in both channels.")
        if split or frame < CONTROL_REFERENCE_FRAMES:
            reference = reference_voice(frame, 0, 4800, 64 / 127, expression_gain=32 / 127)
            if split:
                reference += reference_voice(frame, 2400, 7200, 96 / 127)
            peak = max(peak, *(abs(sample - reference) for sample in samples))
    if peak > TOLERANCE:
        scope = "Split-channel PCM" if split else "Ambiguity control prefix PCM"
        raise ValueError(f"{scope} exceeds the allowed error against the calculated stereo reference.")
    return peak


def read_case(directory, *, split, retained=None):
    def source(name, limit):
        return retain_capture_file(directory / name, limit, retained / name if retained is not None else None)

    imported = []
    for name in ("trace/notes-0.json", "reopen/trace/notes-0.json"):
        # Parse the retained copy when exporting evidence, so hashes describe the verified bytes.
        source(name, 1_000_000)
        imported.append(read_vst3_capture((retained or directory) / name, RATE, project_end=FRAMES))
    trace, reopen = imported
    if compare([trace], [reopen])["status"] != "matched":
        raise ValueError("Reopened VST3 events differ from the first capture.")
    pcm, reopened_pcm = source("audio.f32le", FRAMES * 8), source("reopen/audio.f32le", FRAMES * 8)
    peak = assess_case(trace["events"], pcm, reopened_pcm, split=split)
    project = source("project.bin", 2_000_000)
    stored = source("stored-notes.txt", 4096)
    if not project or stored != source("reopen/stored-notes.txt", 4096):
        raise ValueError("Expected a saved project and matching note observations after reopening.")
    gates = [list(map(int, row.split())) for row in stored.splitlines()]
    allowed_ends = (7200,) if split else (4800, 7200)
    if not any(gates == [[0, 4800, 0, 69, 64], [2400, end, int(split), 69, 96]] for end in allowed_ends):
        raise ValueError("Saved note observations do not match the fixture.")
    return {
        "projectSha256": sha256(project).hexdigest(), "storedNotesSha256": sha256(stored).hexdigest(),
        "savedGates": gates,
        "traces": [trace, reopen], "captureSha256": sha256(pcm).hexdigest(),
        "reopenedCaptureSha256": sha256(reopened_pcm).hexdigest(),
        "referenceFrameRange": [0, FRAMES if split else CONTROL_REFERENCE_FRAMES],
        "maxAbsoluteError": peak, "reopenedPcmExactlyEqual": True,
    }


def verify(directory, retained=None):
    if retained is not None:
        retained.mkdir()
    cases = {
        case: read_case(directory / case, split=case == "split", retained=retained / case if retained else None)
        for case in ("split", "same")
    }
    return {
        "status": "verified", "sampleRateHz": RATE, "frames": FRAMES, "absoluteTolerance": TOLERANCE,
        "capabilities": {
            "nativeNoteIdentity": {"status": "refused", "code": "vst3-note-id-unspecified"},
            "channelPitchFallback": {"status": "verified", "case": "split"},
            "sameAddressOverlap": {"status": "refused", "code": "vst3-ambiguous-note-address", "case": "same"},
            "savedProjectReopen": {"status": "verified", "cases": list(cases)},
        },
        "cases": cases,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.directory, args.retain)
    except (OSError, ValueError) as error:
        result = {"status": "refused", "diagnostics": [{"code": "vst3-address-evidence-mismatch", "cause": str(error)}]}
    print(json.dumps(result, indent=2))
    return int(result["status"] != "verified")


if __name__ == "__main__":
    raise SystemExit(main())
