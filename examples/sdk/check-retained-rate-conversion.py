# SPDX-License-Identifier: MIT
"""Check a receiving DAW's converted media and three stereo render exports."""

import argparse
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import struct
from wave import Error as WaveError
from zipfile import BadZipFile


capture = import_module("check-retained-dawproject-capture")
DIGEST_LIMIT = 2_000_000


def output_range(first, end, output_rate, rounding, *, source_rate=capture.RATE):
    start, fractional_start = divmod(first * output_rate, source_rate)
    stop, fractional_end = divmod(end * output_rate, source_rate)
    if rounding == "up" and fractional_end:
        stop += 1
    if fractional_start or stop <= start:
        raise ValueError("The receiving rate must put the clip start on a whole frame and retain at least one frame.")
    return start, stop


def check(args):
    project, source, (first, end), original_wav, _ = capture.checked_handoff(
        args.dawproject, args.timeline_report, args.source_observation)
    start, stop = output_range(first, end, args.output_rate, args.end_rounding)
    saved_project = capture.read_bounded(args.saved_project, 64 * 1024 * 1024)
    received = capture.read_bounded(args.converted_media, DIGEST_LIMIT)
    if saved_project in (project, original_wav, received):
        raise ValueError("Provide the saved receiving project separately from the audio and exchange package.")
    count, reference = capture.float32_wave(received, 1, args.output_rate)
    samples = tuple(value for value, in struct.iter_unpack("<f", reference))
    if count != stop - start or not all(map(isfinite, samples)) or not any(samples):
        raise ValueError("Converted media must be finite, audible and cover the declared rounded interval.")
    if not isfinite(args.stereo_gain) or not 0 < args.stereo_gain <= 16:
        raise ValueError("The declared stereo gain must be positive, finite and at most 16.")

    diagnostics = []
    outputs = {}
    baseline = None
    for stage, path in zip(("before-save", "after-undo", "reopened"), args.exports, strict=True):
        wav = capture.read_bounded(path, DIGEST_LIMIT)
        frames, pcm = capture.float32_wave(wav, 2, args.output_rate)
        if not 0 <= args.export_origin < start or args.export_origin + frames <= stop:
            raise ValueError("Each WAV must cover the clip with a silent extent before and after it.")
        if baseline is None:
            baseline = pcm
        peak = 0.0
        first_bad = None
        for frame, channels in enumerate(struct.iter_unpack("<ff", pcm), args.export_origin):
            placed = start <= frame < stop
            expected = samples[frame - start] * args.stereo_gain if placed else 0
            tolerance = capture.FLOAT_TOLERANCE if placed else 0
            for channel, value in zip(("left", "right"), channels, strict=True):
                if not isfinite(value):
                    raise ValueError(f"Non-finite sample in {stage} at frame {frame} ({channel}).")
                error = abs(value - expected)
                peak = max(peak, error)
                if first_bad is None and error > tolerance:
                    first_bad = {"code": "RECEIVER.CONVERTED_MEDIA_PLAYBACK_MISMATCH", "stage": stage,
                                 "frame": frame, "channel": channel}
        if first_bad is not None:
            diagnostics.append(first_bad)
        if pcm != baseline:
            diagnostics.append({"code": "RECEIVER.REPLAY_PCM_CHANGED", "stage": stage})
        outputs[stage] = {"waveSha256": capture.digest(wav), "pcmSha256": capture.digest(pcm),
                          "frameRange": [args.export_origin, args.export_origin + frames], "maxAbsoluteError": peak}
    report = {
        "format": "OSTF-RetainedDawprojectCrossRate-1", "hostBuildDeclared": args.host_build,
        "sourceArchive": source["archiveIdentity"], "dawprojectSha256": capture.digest(project),
        "savedHostProjectSha256": capture.digest(saved_project), "sourceWaveSha256": capture.digest(original_wav),
        "convertedWaveSha256": capture.digest(received), "declaredConverter": args.converter,
        "sourceRateHz": capture.RATE, "sourceFrameRange": [first, end],
        "outputRateHz": args.output_rate, "targetFrameRange": [start, stop],
        "boundaryPolicy": f"exact-start-{args.end_rounding}-end", "stereoGain": args.stereo_gain,
        "clipTolerance": capture.FLOAT_TOLERANCE, "outputs": outputs, "diagnostics": diagnostics,
    }
    if args.process_playback:
        pcm_path, receipt_path, start_frame = args.process_playback
        reopened = outputs["reopened"]
        reference = {"sampleRateHz": args.output_rate, "exportFrameRange": reopened["frameRange"],
                     "exportWaveSha256": reopened["waveSha256"]}
        playback = capture.check_process_playback(reference, args.exports[-1], Path(pcm_path), Path(receipt_path),
                                                  int(start_frame))
        report["processPlayback"] = playback
        if not playback["matches"]:
            diagnostics.append({"code": "RECEIVER.PROCESS_PLAYBACK_MISMATCH",
                                "firstDifference": playback["firstDifference"]})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("dawproject", "timeline_report", "source_observation", "saved_project", "converted_media"):
        parser.add_argument(field, type=Path)
    parser.add_argument("exports", nargs=3, type=Path, metavar="WAV", help="Before save, after Undo, and after reopen")
    parser.add_argument("--output-rate", type=int, choices=(44100, 96000), required=True)
    parser.add_argument("--end-rounding", choices=("down", "up"), required=True)
    parser.add_argument("--export-origin", type=int, required=True)
    parser.add_argument("--stereo-gain", type=float, required=True)
    parser.add_argument("--host-build", required=True)
    parser.add_argument("--converter", required=True, help="Receiving host's declared resampling method or scope")
    parser.add_argument("--process-playback", nargs=3, metavar=("PCM", "RECEIPT", "CAPTURE_START"),
                        help="Compare the reopened stereo export to a process capture at the same rate")
    args = parser.parse_args()
    try:
        report = check(args)
    except (OSError, ValueError, KeyError, TypeError, BadZipFile, WaveError) as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps(report, indent=2))
    return int(bool(report["diagnostics"]))


if __name__ == "__main__":
    raise SystemExit(main())
