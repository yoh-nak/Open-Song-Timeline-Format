# SPDX-License-Identifier: MIT
"""Check a saved fixed-filter preview against the source and exported WAVs."""

from argparse import ArgumentParser
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import wave

from pcm16_wav import _open_pcm_wav, resolve_pcm_frame_range
from portable_dsp_pcm_preview import MAX_PREVIEW_WINDOWS, verify_pcm_levels
from portable_dsp_wav_identity import check_measurement_stamp, read_measurement_json, wav_snapshot


def _preview_windows(preview, start, count):
    length = preview.get("framesPerWindow")
    rows = preview.get("windows", [])
    if length is None:
        if "framesPerWindow" in preview or "windows" in preview:
            raise ValueError("Window measurements require a window length.")
        return []
    if type(length) is not int or length <= 0 or not isinstance(rows, list):
        raise ValueError("Invalid preview windows.")
    if (count + length - 1) // length != len(rows) or len(rows) > MAX_PREVIEW_WINDOWS:
        raise ValueError("Unexpected number of preview windows.")
    for row, frame in zip(rows, range(start, start + count, length), strict=True):
        if not isinstance(row, dict) or any(type(row.get(key)) is not int for key in ("startFrame", "frames")):
            raise ValueError("Invalid preview window.")
        if (row["startFrame"], row["frames"]) != (frame, min(length, start + count - frame)):
            raise ValueError("The preview windows do not cover the selected range.")
    return rows


def verify_fixed_filter_preview(source, output, preview, *, replay_library=None):
    """Verify saved PCM measurements and optionally replay the Portable DSP render."""
    source, output = Path(source), Path(output)
    identity = preview.get("inputIdentities") if isinstance(preview, dict) else None
    if not isinstance(identity, dict) or set(identity) != {"source", "filter", "cutoffHz", "startFrame", "frameCount"}:
        raise ValueError("Expected a fixed-filter preview with inputIdentities.")
    filter_name, cutoff = identity["filter"], identity["cutoffHz"]
    start, count = identity["startFrame"], identity["frameCount"]
    if (filter_name not in ("one-pole-low-pass", "first-order-high-pass") or type(cutoff) not in (int, float)
            or not math.isfinite(cutoff) or cutoff <= 0 or type(start) is not int or type(count) is not int):
        raise ValueError("Invalid fixed-filter settings or selection.")
    source_stamp, source_identity = wav_snapshot(source)
    if identity["source"] != source_identity:
        raise ValueError("The source WAV no longer matches the preview identity.")
    output_stamp, output_identity = wav_snapshot(output)
    with (_open_pcm_wav(source, (2, 3, 4)) as (dry, dry_width, channels, rate),
          _open_pcm_wav(output, (2, 3)) as (wet, wet_width, wet_channels, wet_rate)):
        source_frames = dry.getnframes()
        resolve_pcm_frame_range(source_frames, start, count)
        if cutoff >= rate / 2:
            raise ValueError("The cutoff must be below source Nyquist.")
        dimensions = {"sampleRateHz": rate, "channels": channels, "sourceFrames": source_frames,
                      "sampleBits": min(dry_width, 3) * 8}
        if "startFrame" in preview or "frameCount" in preview:
            dimensions.update(startFrame=start, frameCount=count)
        elif (start, count) != (0, source_frames):
            raise ValueError("A ranged preview must report its start and frame count.")
        if dry_width == 4:
            dimensions["sourceContainerBits"] = 32
        if (any(type(preview.get(key)) is not int or preview[key] != value for key, value in dimensions.items())
                or (dry_width != 4 and "sourceContainerBits" in preview)):
            raise ValueError("The preview does not match the source WAV dimensions.")
        if (wet_width, wet_channels, wet_rate, wet.getnframes()) != (min(dry_width, 3), channels, rate, count):
            raise ValueError("The exported WAV does not match the expected dimensions.")
        windows = _preview_windows(preview, start, count)
        for row, frame, duration in [(preview, start, count)] + [
            (window, window["startFrame"], window["frames"]) for window in windows
        ]:
            verify_pcm_levels(dry, dry_width, channels, frame, duration, "before", row)
            verify_pcm_levels(wet, wet_width, channels, frame - start, duration, "after", row)

    if replay_library is not None:
        from portable_dsp_high_pass_wav import process_high_pass_wav
        from portable_dsp_low_pass_wav import process_low_pass_wav

        process = process_low_pass_wav if filter_name == "one-pole-low-pass" else process_high_pass_wav
        with TemporaryDirectory(prefix="portable-dsp-fixed-filter-replay-") as folder:
            replay = Path(folder) / "replay.wav"
            process(replay_library, source, replay, cutoff_hz=cutoff, start_frame=start, frame_count=count,
                    expected_input_identities=identity)
            if wav_snapshot(replay)[1]["sha256"] != output_identity["sha256"]:
                raise ValueError("The replay did not reproduce the exact output WAV bytes.")
    check_measurement_stamp(source, source_stamp, operation="fixed filter verification")
    check_measurement_stamp(output, output_stamp, operation="fixed filter verification")
    return {"source": source_identity, "output": output_identity, "verifiedWindows": len(windows),
            "replayed": replay_library is not None}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("preview", type=Path, help="Complete JSON returned by a fixed-filter preview.")
    parser.add_argument("--replay-library", type=Path, help="Render again with an installed Portable DSP C library.")
    args = parser.parse_args()
    try:
        result = verify_fixed_filter_preview(args.source, args.output, read_measurement_json(args.preview),
                                             replay_library=args.replay_library)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
