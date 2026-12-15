# SPDX-License-Identifier: MIT
"""Map WAV note candidates to exact Source Ticks in a standalone Core score."""

from argparse import ArgumentParser
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from ostf_sdk import CoreNotePlacement, SdkError, read_core_source_tick_positions, stage_core_note_placements


MAX_INPUT_BYTES = 1_000_000
MAX_CHECKS = 20_000
MAX_NOTES = 64
MAX_POSITION = (1 << 53) - 1


def _integer(value, name, minimum=0, maximum=MAX_POSITION):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{name} must be an integer in [{minimum}, {maximum}].")
    return value


def _json_object(source):
    if not isinstance(source, bytes) or len(source) > MAX_INPUT_BYTES:
        raise ValueError("Expected input bytes within the size limit.")
    result = json.loads(source.decode("utf-8"))
    if not isinstance(result, dict):
        raise ValueError("Expected a JSON object.")
    return result


def preview_audio_note_alignment(core, analysis, *, wav_origin_tick, snap_ticks=None):
    """Use an explicitly placed WAV frame origin and retain fractional note boundaries."""
    origin = _integer(wav_origin_tick, "WAV origin tick")
    if snap_ticks is not None:
        _integer(snap_ticks, "Snap grid spacing", 1)
    report = _json_object(analysis)
    candidates = report.get("noteCandidates")
    windows = report.get("windows")
    if (type(report.get("resultVersion")) is not int or report["resultVersion"] != 1
            or not isinstance(candidates, list) or len(candidates) > MAX_NOTES
            or not isinstance(windows, list) or not 1 <= len(windows) <= MAX_NOTES):
        raise ValueError("Expected a bounded WAV note-candidate report version 1.")
    window_map = _read_windows(windows, report.get("hopFrames"))
    sample_rate, channel, first_frame, window_frames = window_map
    minimum = _integer(report.get("minNoteWindows"), "Minimum note windows", 1, MAX_NOTES)
    previous = first_frame
    last_frame = _integer(first_frame + window_frames * len(windows), "Analysis end")
    aligned = []
    for candidate in candidates:
        if not isinstance(candidate, dict):
            raise ValueError("Expected a note candidate object.")
        start = _integer(candidate.get("startFrame"), "Candidate start", previous, last_frame)
        end = _integer(candidate.get("endFrameExclusive"), "Candidate end", start + 1, last_frame)
        count = _integer(candidate.get("windowCount"), "Candidate window count", minimum, MAX_NOTES)
        pitch = _integer(candidate.get("midiPitch"), "MIDI pitch", maximum=127)
        if (start - first_frame) % window_frames or end - start != count * window_frames:
            raise ValueError("Candidate bounds must cover full analysis windows.")
        aligned.append({"midiPitch": pitch, "startFrame": start, "endFrameExclusive": end})
        previous = end
    frames = [frame for note in aligned for frame in (note["startFrame"], note["endFrameExclusive"])]
    positions = iter(read_core_source_tick_positions(core, frames, sample_rate, origin, MAX_INPUT_BYTES, MAX_CHECKS))
    for note in aligned:
        start, end = next(positions), next(positions)
        start_tick = {"numerator": start.numerator, "denominator": start.denominator}
        end_tick = {"numerator": end.numerator, "denominator": end.denominator}
        note.update(startSourceTick=start_tick, endSourceTickExclusive=end_tick)
        if snap_ticks is not None:
            note["gridPreview"] = _snap_range(start_tick, end_tick, snap_ticks)
    result = {"resultVersion": 1, "scoreSha256": hashlib.sha256(core).hexdigest(),
              "analysisSha256": hashlib.sha256(analysis).hexdigest(), "wavOriginTick": origin,
              "sampleRateHz": sample_rate, "channel": channel, "noteCandidates": aligned}
    if snap_ticks is not None:
        result["snapTicks"] = snap_ticks
    return result


def _snap_range(start, end, spacing):
    exact_start = Fraction(int(start["numerator"]), int(start["denominator"]))
    exact_end = Fraction(int(end["numerator"]), int(end["denominator"]))
    rounded_start = spacing * round(exact_start / spacing)
    rounded_end = spacing * round(exact_end / spacing)
    if rounded_end > MAX_POSITION:
        return {"status": "outside-tick-range"}
    if rounded_start == rounded_end:
        return {"status": "collapsed", "atTick": rounded_start}
    start_error, end_error = rounded_start - exact_start, rounded_end - exact_end
    return {
        "status": "mapped", "startTick": rounded_start, "endTickExclusive": rounded_end,
        "startErrorTicks": {"numerator": str(start_error.numerator), "denominator": str(start_error.denominator)},
        "endErrorTicks": {"numerator": str(end_error.numerator), "denominator": str(end_error.denominator)},
    }


def stage_audio_note_alignment(core, analysis, review, *, track_id, clip_id):
    """Recompute an accepted grid preview and insert its Notes into an existing empty Clip."""
    if not isinstance(track_id, str) or not track_id or not isinstance(clip_id, str) or not clip_id:
        raise ValueError("Staging requires nonempty Track and Clip IDs.")
    accepted = _json_object(review)
    snap = _integer(accepted.get("snapTicks"), "Reviewed snap grid", 1)
    expected = preview_audio_note_alignment(core, analysis, wav_origin_tick=accepted.get("wavOriginTick"),
                                            snap_ticks=snap)
    if json.dumps(accepted, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError("The reviewed alignment differs from the current score or analysis.")
    candidates = expected["noteCandidates"]
    if not candidates or any(note["gridPreview"]["status"] != "mapped" for note in candidates):
        raise ValueError("Staging requires at least one candidate and a positive grid duration for every candidate.")

    notes = [
        CoreNotePlacement(f"audio-note.{expected['analysisSha256'][:16]}.{index}",
                          note["gridPreview"]["startTick"], note["gridPreview"]["endTickExclusive"], note["midiPitch"])
        for index, note in enumerate(candidates, 1)
    ]
    return stage_core_note_placements(
        core, notes, track_id=track_id, clip_id=clip_id, expected_sha256=expected["scoreSha256"],
        max_input_bytes=MAX_INPUT_BYTES, max_checks=MAX_CHECKS,
    ).copy_bytes()


def _read_windows(windows, hop):
    if not isinstance(windows[0], dict):
        raise ValueError("Expected an analysis window object.")
    window_frames = _integer(hop, "Window hop", 1, 4096)
    rate = _integer(windows[0].get("sampleRateHz"), "Sample rate", 1, 768000)
    channel = _integer(windows[0].get("channel"), "Channel", maximum=1)
    start = _integer(windows[0].get("startFrame"), "Window start")
    for index, window in enumerate(windows):
        if not isinstance(window, dict):
            raise ValueError("Expected an analysis window object.")
        if (_integer(window.get("startFrame"), "Window start") != start + index * window_frames
                or _integer(window.get("frameCount"), "Window frame count") != window_frames
                or _integer(window.get("sampleRateHz"), "Sample rate") != rate
                or _integer(window.get("channel"), "Channel") != channel):
            raise ValueError("Note alignment requires consecutive full windows on one audio clock and channel.")
    return rate, channel, start, window_frames


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("analysis", type=Path)
    parser.add_argument("--wav-origin-tick", type=int, help="Source Tick corresponding to WAV frame zero.")
    parser.add_argument("--snap-ticks", type=int, help="Preview rounding on this grid from Source Tick zero.")
    parser.add_argument("--review", type=Path, help="Previously reviewed alignment JSON with a snap grid.")
    parser.add_argument("--track", help="Track ID for staging.")
    parser.add_argument("--clip", help="Empty Clip ID for staging.")
    parser.add_argument("--stage-output", type=Path, help="An unused path for the candidate Core score.")
    args = parser.parse_args()
    try:
        with args.score.open("rb") as score, args.analysis.open("rb") as analysis:
            core, report = score.read(MAX_INPUT_BYTES + 1), analysis.read(MAX_INPUT_BYTES + 1)
        staging = (args.review, args.track, args.clip, args.stage_output)
        if any(value is not None for value in staging):
            if not all(staging) or args.wav_origin_tick is not None or args.snap_ticks is not None:
                raise ValueError("Staging requires --review, --track, --clip and --stage-output. Use the reviewed origin and grid.")
            with args.review.open("rb") as source:
                output = stage_audio_note_alignment(core, report, source.read(MAX_INPUT_BYTES + 1),
                                                    track_id=args.track, clip_id=args.clip)
            with args.stage_output.open("xb") as destination:
                destination.write(output)
        else:
            result = preview_audio_note_alignment(core, report, wav_origin_tick=args.wav_origin_tick,
                                                  snap_ticks=args.snap_ticks)
            print(json.dumps(result))
    except (OSError, ValueError, SdkError) as error:
        parser.exit(2, f"note alignment: {error}\n")


if __name__ == "__main__":
    main()
