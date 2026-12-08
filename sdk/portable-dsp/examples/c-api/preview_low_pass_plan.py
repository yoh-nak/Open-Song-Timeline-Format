# SPDX-License-Identifier: MIT
"""Measure a WAV before and after a low-pass cutoff plan and plot its changes."""

from argparse import ArgumentParser
import json
import os
from pathlib import Path
from shutil import copyfile
import subprocess
from tempfile import TemporaryDirectory
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from plot_wav_pair import plot_wav_pair
from portable_dsp_low_pass_wav import process_low_pass_plan_wav


def preview_low_pass_plan(library, inspector, source, destination, *, cutoff_hz, changes, block_frames, window_frames):
    """Use the same source WAV for rendering and metering, then write one SVG."""
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")
    if window_frames < 1:
        raise ValueError("The measurement window must contain at least one frame.")
    with TemporaryDirectory(prefix="portable-dsp-cutoff-preview-") as folder:
        workspace = Path(folder)
        original = workspace / "source.wav"
        rendered = workspace / "rendered.wav"
        copyfile(source, original)
        result = process_low_pass_plan_wav(library, original, rendered, cutoff_hz=cutoff_hz,
                                           changes=changes, block_frames=block_frames)
        settings = result["changes"]
        if settings[0]["frame"] != 0:
            settings = [{"frame": 0, "cutoffHz": result["cutoffHz"]}, *settings]
        markers = [{"frame": event["frame"], "label": f'{event["cutoffHz"]:g} Hz'} for event in settings]
        plot_wav_pair(inspector, original, rendered, destination, workspace, window_frames=window_frames, markers=markers)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("inspector", type=Path, help="Built portable_dsp_wav_gain executable.")
    parser.add_argument("source", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--cutoff-hz", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--window-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    args = parser.parse_args()
    try:
        changes = json.loads(args.plan.read_text(encoding="utf-8"))
        result = preview_low_pass_plan(args.library, args.inspector.resolve(strict=True), args.source, args.destination,
                                      cutoff_hz=args.cutoff_hz, changes=changes, block_frames=args.block_frames,
                                      window_frames=args.window_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
