# SPDX-License-Identifier: MIT
"""Verify or reproduce a retained gain-plan excerpt without opening an OSTFP."""

from argparse import ArgumentParser
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, _open_pcm_wav, _read_pcm_blocks, resolve_pcm_frame_range
from portable_dsp_gain_plan_wav import (
    _gain_input_identities, preview_gain_plan_wav, process_gain_plan_wav,
)
from portable_dsp_pcm_preview import MAX_PREVIEW_WINDOWS, _PcmLevels
from portable_dsp_wav_identity import read_measurement_json, wav_snapshot


FILES = {"source.wav", "full-render.wav", "gain-excerpt.wav", "gain-plan.json",
         "input-identities.json", "preview.json", "render.json"}


def _levels(audio, width, channels, start, count, prefix):
    audio.setpos(start)
    measured = _PcmLevels(channels, 1 << (8 * width - 1))
    for block in _read_pcm_blocks(audio, count, width, channels, DEFAULT_BLOCK_FRAMES):
        measured.update(block)
    return measured.report(prefix, count)


def verify_gain_excerpt(directory, *, library=None):
    capture = read_measurement_json(directory / "capture.json")
    files = capture["files"]
    if capture["version"] != 1 or files.keys() != FILES:
        raise ValueError("Unexpected gain excerpt manifest.")
    for name, expected in files.items():
        _, identity = wav_snapshot(directory / name)
        if {key: identity[key] for key in ("byteLength", "sha256")} != expected:
            raise ValueError(f"Captured file identity does not match: {name}")

    plan = read_measurement_json(directory / "gain-plan.json")
    preview = read_measurement_json(directory / "preview.json")
    receipt = read_measurement_json(directory / "render.json")
    identities = read_measurement_json(directory / "input-identities.json")
    source, full, excerpt = (directory / name for name in ("source.wav", "full-render.wav", "gain-excerpt.wav"))
    with (_open_pcm_wav(source, (2, 3)) as (dry, width, channels, rate),
          _open_pcm_wav(full, (2, 3)) as (wet, wet_width, wet_channels, wet_rate),
          _open_pcm_wav(excerpt, (2, 3)) as (clip, clip_width, clip_channels, clip_rate)):
        # Source, full render and saved excerpt use the same packed PCM dimensions.
        frames = dry.getnframes()
        start, count = resolve_pcm_frame_range(frames, preview["startFrame"], preview["frameCount"])
        if ((wet_width, wet_channels, wet_rate, wet.getnframes()) != (width, channels, rate, frames)
                or (clip_width, clip_channels, clip_rate, clip.getnframes()) != (width, channels, rate, count)):
            raise ValueError("Captured WAV dimensions do not match the excerpt range.")
        wet.setpos(start)
        saved_pcm = clip.readframes(count)
        if len(saved_pcm) != count * channels * width or wet.readframes(count) != saved_pcm:
            raise ValueError("The excerpt PCM does not match the full render at the selected frames.")
        expected_identities = _gain_input_identities({"name": source.name} | files[source.name], plan, start, count)
        if identities != expected_identities or preview["inputIdentities"] != identities:
            raise ValueError("Preview input identities do not match the captured WAV, gain plan and frame range.")
        dimensions = {"sampleRateHz": rate, "channels": channels, "sourceFrames": frames,
                      "startFrame": start, "frameCount": count}
        window_size = preview["framesPerWindow"]
        if type(window_size) is not int or window_size < 1 or (count + window_size - 1) // window_size > MAX_PREVIEW_WINDOWS:
            raise ValueError("Invalid gain excerpt window size.")
        expected_preview = dimensions | {
            "sampleBits": width * 8, "inputIdentities": identities, "framesPerWindow": window_size, "windows": [],
        }
        expected_preview.update(_levels(dry, width, channels, start, count, "before"))
        expected_preview.update(_levels(clip, width, channels, 0, count, "after"))
        for offset in range(0, count, window_size):
            length = min(window_size, count - offset)
            row = {"startFrame": start + offset, "frames": length}
            row.update(_levels(dry, width, channels, start + offset, length, "before"))
            row.update(_levels(clip, width, channels, offset, length, "after"))
            expected_preview["windows"].append(row)
        if preview != expected_preview:
            raise ValueError("The captured preview measurements do not match the saved PCM.")

    expected_audio = dimensions | {"outputFrames": count, "tailFrames": 0, "initialGain": plan["initialGain"],
                                   "eventCount": len(plan["events"])}
    if width == 3:
        expected_audio["sampleBits"] = 24
    if receipt != {"artifact": {"name": excerpt.name, "mediaType": "audio/wav"}, "audioResult": expected_audio}:
        raise ValueError("The render report does not match the saved excerpt.")

    if library is not None:
        options = {"plan": plan, "start_frame": start, "frame_count": count, "block_frames": 11}
        observed = preview_gain_plan_wav(library, source, **options, frames_per_window=window_size,
                                         include_input_identities=True)
        if observed != preview:
            raise ValueError("The replay did not reproduce the saved preview.")
        with TemporaryDirectory(prefix="portable-dsp-excerpt-") as folder:
            path = Path(folder) / excerpt.name
            audio = process_gain_plan_wav(library, source, path, **options, reject_clipping=True,
                                          expected_input_identities=identities)
            if audio != expected_audio or path.read_bytes() != excerpt.read_bytes():
                raise ValueError("The replay did not reproduce the saved WAV.")
    return {"verifiedFiles": sorted(files), "startFrame": start, "frameCount": count,
            "verifiedWindows": len(expected_preview["windows"]), "replayed": library is not None}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--library", type=Path, help="Reproduce the preview and excerpt with this C ABI library.")
    args = parser.parse_args()
    try:
        result = verify_gain_excerpt(args.capture, library=args.library)
    except (OSError, ArithmeticError, AttributeError, EOFError, KeyError, RuntimeError, TypeError, ValueError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
