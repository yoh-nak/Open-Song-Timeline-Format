# SPDX-License-Identifier: MIT
"""Capture and replay the Portable DSP distribution cutoff-plan fixture."""

import argparse
import json
from pathlib import Path
import wave

from portable_dsp_wav_identity import read_measurement_json
from verify_low_pass_excerpt import verify_low_pass_excerpt


def _write_source(path):
    with wave.open(str(path), "wb") as audio:
        audio.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
        frames = ((frame * 17 % 521 - 260, frame * 29 % 283 - 141) for frame in range(1289))
        audio.writeframes(b"".join(sample.to_bytes(3, "little", signed=True) for pair in frames for sample in pair))


def _compare(library, directory):
    plan = read_measurement_json(directory / "plan.json")
    if not isinstance(plan, dict) or not plan.keys() == {
        "version", "cutoffHz", "changes", "startFrame", "frameCount", "framesPerWindow",
    } or type(plan["version"]) is not int or plan["version"] != 1:
        raise ValueError("Invalid cutoff evidence plan.")
    return verify_low_pass_excerpt(
        library, directory / "source.wav", cutoff_hz=plan["cutoffHz"], changes=plan["changes"],
        start_frame=plan["startFrame"], frame_count=plan["frameCount"], frames_per_window=plan["framesPerWindow"],
    )


def capture(library, directory):
    directory.mkdir()
    _write_source(directory / "source.wav")
    # Include a cutoff before the selection, at its opening, within it and after it.
    plan = {"version": 1, "cutoffHz": 12000, "startFrame": 257, "frameCount": 771, "framesPerWindow": 256,
            "changes": [{"frame": frame, "cutoffHz": cutoff} for frame, cutoff in
                        ((121, 16000), (257, 6000), (514, 3000), (766, 9600), (1120, 4500))]}
    (directory / "plan.json").write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")
    comparison = _compare(library, directory)
    (directory / "comparison.json").write_text(json.dumps(comparison, indent=2) + "\n", encoding="utf-8")
    return comparison


def replay(library, directory):
    expected = read_measurement_json(directory / "comparison.json")
    observed = _compare(library, directory)
    if observed != expected:
        raise ValueError("The replay does not reproduce the saved cutoff measurements and render hashes.")
    return observed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("capture", "replay"))
    parser.add_argument("library", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    command = capture if args.operation == "capture" else replay
    try:
        report = command(args.library, args.directory)
    except (OSError, ArithmeticError, TypeError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main()
