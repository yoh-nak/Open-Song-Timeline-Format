# SPDX-License-Identifier: MIT
"""Compare a low-pass preview and excerpt with a separate full render."""

from argparse import ArgumentParser
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks
from portable_dsp_low_pass_wav import preview_low_pass_plan_wav, process_low_pass_plan_wav
from portable_dsp_wav_identity import check_measurement_stamp, read_measurement_json, wav_snapshot


def _verify_levels(reader, width, channels, start, count, prefix, expected):
    scale = 1 << (min(width, 3) * 8 - 1)
    peaks = [0] * channels
    squares = [0] * channels
    reader.setpos(start)
    for block in _read_pcm_blocks(reader, count, width, channels, DEFAULT_BLOCK_FRAMES):
        for index, value in enumerate(block):
            channel = index % channels
            sample = int(value * scale)
            peaks[channel] = max(peaks[channel], abs(sample))
            squares[channel] += sample * sample
    peak = [value / scale for value in peaks]
    rms = [math.sqrt(value / max(1, count)) / scale for value in squares]
    if expected[f"{prefix}PeakLinear"] != peak or expected[f"{prefix}RmsLinear"] != rms:
        raise ValueError(f"The {prefix} measurements differ from PCM at frame {start}.")


def _verify_comparison(source, full, excerpt, preview):
    start, count = preview["startFrame"], preview["frameCount"]
    with (_open_pcm_wav(source, (2, 3, 4)) as (dry, dry_width, channels, rate),
          _open_pcm_wav(full, (2, 3)) as (wet, wet_width, wet_channels, wet_rate),
          _open_pcm_wav(excerpt, (2, 3)) as (clip, clip_width, clip_channels, clip_rate)):
        expected = (min(dry_width, 3), channels, rate)
        if (preview["sampleBits"], preview["channels"], preview["sampleRateHz"], preview["sourceFrames"]) != (
                expected[0] * 8, channels, rate, dry.getnframes()):
            raise ValueError("The preview has unexpected WAV dimensions.")
        if ((wet_width, wet_channels, wet_rate, wet.getnframes()) != (*expected, dry.getnframes())
                or (clip_width, clip_channels, clip_rate, clip.getnframes()) != (*expected, count)):
            raise ValueError("The full render or excerpt has unexpected WAV dimensions.")
        wet.setpos(start)
        for offset in range(0, count, DEFAULT_BLOCK_FRAMES):
            frames = min(DEFAULT_BLOCK_FRAMES, count - offset)
            chunk = clip.readframes(frames)
            if len(chunk) != frames * channels * clip_width or chunk != wet.readframes(frames):
                raise ValueError(f"The excerpt PCM differs from the full render at frame {start + offset}.")

        for row, frame, duration in [(preview, start, count)] + [
            (window, window["startFrame"], window["frames"]) for window in preview.get("windows", [])
        ]:
            _verify_levels(dry, dry_width, channels, frame, duration, "before", row)
            _verify_levels(clip, clip_width, channels, frame - start, duration, "after", row)


def verify_low_pass_excerpt(library, source, *, cutoff_hz, changes, start_frame, frame_count,
                            frames_per_window=None, reference_library=None):
    """Return a JSON-serializable comparison after all PCM and level checks pass."""
    source = Path(source)
    stamp, identity = wav_snapshot(source)
    settings = {"cutoff_hz": cutoff_hz, "changes": changes}
    selection = {"start_frame": start_frame, "frame_count": frame_count}
    preview = preview_low_pass_plan_wav(
        library, source, **settings, **selection, include_input_identities=True,
        frames_per_window=frames_per_window, block_frames=257,
    )
    if preview["inputIdentities"]["source"] != identity:
        raise ValueError("The input WAV changed before preview.")
    if (preview["startFrame"], preview["frameCount"]) != (start_frame, frame_count):
        raise ValueError("The preview range does not match the requested selection.")
    windows = [] if frames_per_window is None else [
        (frame, min(frames_per_window, start_frame + frame_count - frame))
        for frame in range(start_frame, start_frame + frame_count, frames_per_window)
    ]
    if [(row["startFrame"], row["frames"]) for row in preview.get("windows", [])] != windows:
        raise ValueError("The preview windows do not match the requested selection.")
    with TemporaryDirectory(prefix="portable-dsp-cutoff-excerpt-") as folder:
        full, excerpt = (Path(folder) / name for name in ("full-render.wav", "excerpt.wav"))
        process_low_pass_plan_wav(reference_library or library, source, full, **settings)
        receipt = process_low_pass_plan_wav(
            library, source, excerpt, **settings, **selection, block_frames=509,
            expected_input_identities=preview["inputIdentities"],
        )
        _verify_comparison(source, full, excerpt, preview)
        check_measurement_stamp(source, stamp, operation="low-pass excerpt comparison")
        return {"preview": preview, "render": receipt, "excerpt": wav_snapshot(excerpt)[1],
                "fullRender": wav_snapshot(full)[1], "verifiedWindows": len(preview.get("windows", []))}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("plan", type=Path, help="JSON array of cutoff changes.")
    parser.add_argument("--cutoff-hz", type=float, required=True)
    parser.add_argument("--start-frame", type=int, required=True)
    parser.add_argument("--frame-count", type=int, required=True)
    parser.add_argument("--frames-per-window", type=int)
    parser.add_argument("--reference-library", type=Path, help="Optional independent C ABI build for the full render.")
    args = parser.parse_args()
    try:
        result = verify_low_pass_excerpt(
            args.library, args.source, cutoff_hz=args.cutoff_hz, changes=read_measurement_json(args.plan),
            start_frame=args.start_frame, frame_count=args.frame_count, frames_per_window=args.frames_per_window,
            reference_library=args.reference_library,
        )
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
