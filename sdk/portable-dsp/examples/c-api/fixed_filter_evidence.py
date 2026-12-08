# SPDX-License-Identifier: MIT
"""Capture or replay the two fixed-filter WAV excerpts used by distribution CI."""

import argparse
import json
from pathlib import Path
import wave

from portable_dsp_high_pass_wav import preview_high_pass_wav, process_high_pass_wav
from portable_dsp_low_pass_wav import preview_low_pass_wav, process_low_pass_wav
from portable_dsp_wav_identity import read_measurement_json
from verify_fixed_filter_preview import verify_fixed_filter_preview


FILTERS = {
    "low-pass": ("one-pole-low-pass", preview_low_pass_wav, process_low_pass_wav),
    "high-pass": ("first-order-high-pass", preview_high_pass_wav, process_high_pass_wav),
}
CUTOFF, START, COUNT, WINDOW = 12000, 257, 771, 256


def _source_pcm():
    frames = ((frame * 17 % 521 - 260, frame * 29 % 283 - 141) for frame in range(1289))
    return b"".join(sample.to_bytes(3, "little", signed=True) for frame in frames for sample in frame)


def _verify_source(source):
    pcm = _source_pcm()
    with wave.open(str(source), "rb") as audio:
        if audio.getparams()[:4] != (2, 3, 48000, len(pcm) // 6) or audio.readframes(len(pcm) // 6) != pcm:
            raise ValueError("The retained source does not match the fixed-filter fixture.")


def capture(library, directory):
    directory.mkdir()
    source = directory / "source.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(_source_pcm())
    reports = {}
    settings = {"cutoff_hz": CUTOFF, "start_frame": START, "frame_count": COUNT}
    for name, (_, measure, render) in FILTERS.items():
        preview = measure(library, source, **settings, frames_per_window=WINDOW, block_frames=257,
                          include_input_identities=True)
        output = directory / f"{name}.wav"
        render(library, source, output, **settings, block_frames=509,
               expected_input_identities=preview["inputIdentities"])
        reports[name] = verify_fixed_filter_preview(source, output, preview)
        (directory / f"{name}.json").write_text(json.dumps(preview, allow_nan=False, indent=2) + "\n", encoding="utf-8")
    return reports


def replay(library, directory):
    source = directory / "source.wav"
    _verify_source(source)
    reports = {}
    for name, (filter_name, _, _) in FILTERS.items():
        preview = read_measurement_json(directory / f"{name}.json")
        identity = preview.get("inputIdentities") if isinstance(preview, dict) else None
        expected = {"filter": filter_name, "cutoffHz": CUTOFF, "startFrame": START, "frameCount": COUNT}
        if (not isinstance(identity, dict) or any(identity.get(key) != value for key, value in expected.items())
                or preview.get("framesPerWindow") != WINDOW):
            raise ValueError(f"The {name} preview does not match the distribution fixture settings.")
        reports[name] = verify_fixed_filter_preview(source, directory / f"{name}.wav", preview, replay_library=library)
    return reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("capture", "replay"))
    parser.add_argument("library", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    command = capture if args.operation == "capture" else replay
    try:
        report = command(args.library, args.directory)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report, allow_nan=False))


if __name__ == "__main__":
    main()
