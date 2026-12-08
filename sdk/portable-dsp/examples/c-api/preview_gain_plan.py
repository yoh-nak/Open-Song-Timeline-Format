# SPDX-License-Identifier: MIT
"""Measure peak and RMS before and after a WAV gain plan, then plot both."""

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
from portable_dsp_gain_plan_wav import process_gain_plan_wav


def gain_markers(plan, frames):
    events = plan["events"]
    markers = []
    if not events or events[0]["frame"] > 0:
        markers.append({"frame": 0, "label": f'Gain {plan["initialGain"]:g}'})
    for index, event in enumerate(events):
        frame, length, gain = event["frame"], event["rampFrames"], event["linearGain"]
        if length <= 1:
            markers.append({"frame": frame, "label": f"Gain {gain:g}"})
            continue
        completed_frame = frame + length - 1
        next_frame = events[index + 1]["frame"] if index + 1 < len(events) else frames
        markers.append({"frame": frame, "label": f"Ramp toward {gain:g}"})
        if completed_frame < next_frame:
            markers.append({"frame": completed_frame, "label": f"Gain {gain:g} reached"})
    return markers


def preview_gain_plan(library, inspector, source, destination, *, plan, block_frames, window_frames):
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(f"Destination already exists: {destination}")
    if window_frames < 1:
        raise ValueError("The measurement window must contain at least one frame.")
    with TemporaryDirectory(prefix="portable-dsp-gain-preview-") as folder:
        workspace = Path(folder)
        before, after = workspace / "before.wav", workspace / "after.wav"
        copyfile(source, before)
        result = process_gain_plan_wav(library, before, after, plan=plan, block_frames=block_frames)
        plot_wav_pair(inspector, before, after, destination, workspace, window_frames=window_frames,
                      markers=gain_markers(plan, result["outputFrames"]))
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("inspector", type=Path, help="Built portable_dsp_wav_gain executable.")
    parser.add_argument("source", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--window-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        result = preview_gain_plan(args.library, args.inspector.resolve(strict=True), args.source, args.destination,
                                   plan=plan, block_frames=args.block_frames, window_frames=args.window_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
