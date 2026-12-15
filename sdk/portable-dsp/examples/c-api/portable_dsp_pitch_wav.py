# SPDX-License-Identifier: MIT
"""Offline single-pitch analysis of a selected channel and PCM WAVE window."""

import argparse
from itertools import groupby
import json
import math
import wave

from pcm16_wav import _open_pcm_wav, _read_pcm_blocks, resolve_pcm_frame_range

MAX_WINDOW_FRAMES = 4096
MAX_LAG_FRAMES = 1024
MAX_WINDOWS = 64
PERIODICITY_THRESHOLD = 0.15
RMS_FLOOR = 0.001


def _estimate(samples, first_lag, last_lag):
    """Find the first sufficiently periodic trough in a normalized difference curve."""
    mean = sum(samples) / len(samples)
    rms = math.sqrt(sum((value - mean) ** 2 for value in samples) / len(samples))
    if rms < RMS_FLOOR:
        return None, None, "below-level-floor"

    # Compare the same number of sample pairs at every lag, including neighbors
    # of the search bounds needed for interpolation.
    comparison_frames = len(samples) - last_lag - 1
    reference = samples[:comparison_frames]
    curve = [1.0]
    total = 0.0
    for lag in range(1, last_lag + 2):
        shifted = samples[lag:lag + comparison_frames]
        difference = sum((a - b) ** 2 for a, b in zip(reference, shifted, strict=True))
        total += difference
        curve.append(lag * difference / total if total else 1.0)

    for lag in range(first_lag, last_lag + 1):
        left, center, right = curve[lag - 1:lag + 2]
        if center < PERIODICITY_THRESHOLD and center < left and center <= right:
            offset = (left - right) / (2.0 * (left - 2.0 * center + right))
            return lag + offset, 1.0 - center, None
    return None, None, "no-periodic-candidate"


def analyze_pitch_wav(source, *, start_frame, frame_count, channel=0, min_hz=80.0, max_hz=1000.0):
    """Estimate one dominant period in an explicit window. Channel indices are zero-based."""
    return _analyze_windows(source, start_frame, frame_count, channel, min_hz, max_hz, 0, 1)[0]


def analyze_pitch_contour_wav(source, *, start_frame, window_frames, hop_frames, window_count,
                              channel=0, min_hz=80.0, max_hz=1000.0):
    """Analyze a bounded sequence of full windows, retaining unvoiced windows."""
    if type(hop_frames) is not int or hop_frames < 1:
        raise ValueError("hop_frames must be a positive integer.")
    if type(window_count) is not int or not 1 <= window_count <= MAX_WINDOWS:
        raise ValueError(f"window_count must be an integer from 1 to {MAX_WINDOWS}.")
    windows = _analyze_windows(source, start_frame, window_frames, channel, min_hz, max_hz,
                               hop_frames, window_count)
    return {"resultVersion": 1, "hopFrames": hop_frames, "windows": windows}


def analyze_note_candidates_wav(source, *, start_frame, window_frames, window_count,
                                channel=0, min_hz=80.0, max_hz=1000.0, min_note_windows=2):
    """Group adjacent windows around the same A440 MIDI pitch on the source frame grid."""
    if type(min_note_windows) is not int or not 1 <= min_note_windows <= MAX_WINDOWS:
        raise ValueError(f"min_note_windows must be an integer from 1 to {MAX_WINDOWS}.")
    contour = analyze_pitch_contour_wav(
        source, start_frame=start_frame, window_frames=window_frames, hop_frames=window_frames,
        window_count=window_count, channel=channel, min_hz=min_hz, max_hz=max_hz,
    )
    candidates = []
    for midi_pitch, same_pitch in groupby(contour["windows"], key=_nearest_midi_pitch):
        run = list(same_pitch)
        if midi_pitch is not None and len(run) >= min_note_windows:
            candidates.append({
                "midiPitch": midi_pitch,
                "startFrame": run[0]["startFrame"],
                "endFrameExclusive": run[-1]["startFrame"] + window_frames,
                "windowCount": len(run),
            })
    return contour | {"minNoteWindows": min_note_windows, "noteCandidates": candidates}


def _nearest_midi_pitch(window):
    hz = window["pitchHz"]
    if hz is None:
        return None
    pitch = math.floor(69.5 + 12.0 * math.log2(hz / 440.0))
    return pitch if 0 <= pitch <= 127 else None


def _analyze_windows(source, start_frame, frame_count, channel, min_hz, max_hz, hop_frames, window_count):
    if type(frame_count) is not int or not 1 <= frame_count <= MAX_WINDOW_FRAMES:
        raise ValueError(f"frame_count must be an integer from 1 to {MAX_WINDOW_FRAMES}.")
    if type(start_frame) is not int:
        raise ValueError("start_frame must be an integer.")
    if not (type(min_hz) in (int, float) and type(max_hz) in (int, float)
            and 1 <= min_hz < max_hz):
        raise ValueError("Expected an ordered pitch range of at least 1 Hz.")

    with _open_pcm_wav(source, (2, 3, 4)) as (original, width, channels, rate):
        if type(channel) is not int or not 0 <= channel < channels:
            raise ValueError("channel must select an existing input channel.")
        if max_hz > rate / 4:
            raise ValueError("max_hz must be at most one quarter of the sample rate.")
        first_lag = math.floor(rate / max_hz)
        last_lag = math.ceil(rate / min_hz)
        if last_lag > MAX_LAG_FRAMES or frame_count < 3 * last_lag + 1:
            raise ValueError("Pitch range exceeds the lag budget or needs a longer window.")
        extent = frame_count + hop_frames * (window_count - 1)
        resolve_pcm_frame_range(original.getnframes(), start_frame, extent)
        windows = []
        for index in range(window_count):
            start = start_frame + hop_frames * index
            original.setpos(start)
            block = next(_read_pcm_blocks(original, frame_count, width, channels, frame_count))
            lag, periodicity, reason = _estimate(block[channel::channels], first_lag, last_lag)
            pitch = rate / lag if lag is not None else None
            if pitch is not None and not min_hz <= pitch <= max_hz:
                pitch, periodicity, reason = None, None, "outside-pitch-range"
            windows.append({
                "resultVersion": 1,
                "startFrame": start,
                "frameCount": frame_count,
                "channel": channel,
                "sampleRateHz": rate,
                "sampleBits": 8 * min(width, 3),
                "containerBits": 8 * width,
                "pitchHz": pitch,
                "periodicity": periodicity,
                "reason": reason,
            })
        return windows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("--start-frame", type=int, required=True)
    parser.add_argument("--frame-count", type=int, required=True)
    parser.add_argument("--channel", type=int, default=0)
    parser.add_argument("--min-hz", type=float, default=80.0)
    parser.add_argument("--max-hz", type=float, default=1000.0)
    parser.add_argument("--hop-frames", type=int)
    parser.add_argument("--window-count", type=int)
    parser.add_argument("--min-note-windows", type=int, help="Group adjacent full windows into MIDI pitch candidates.")
    args = parser.parse_args()
    options = vars(args)
    hop_frames = options.pop("hop_frames")
    window_count = options.pop("window_count")
    min_note_windows = options.pop("min_note_windows")
    try:
        if min_note_windows is not None:
            if hop_frames is not None:
                raise ValueError("Note candidates use adjacent windows. Omit --hop-frames.")
            options["window_frames"] = options.pop("frame_count")
            result = analyze_note_candidates_wav(**options, window_count=window_count,
                                                 min_note_windows=min_note_windows)
        elif hop_frames is None and window_count is None:
            result = analyze_pitch_wav(**options)
        else:
            options["window_frames"] = options.pop("frame_count")
            result = analyze_pitch_contour_wav(**options, hop_frames=hop_frames, window_count=window_count)
        print(json.dumps(result, allow_nan=False))
    except (EOFError, OSError, ValueError, wave.Error) as error:
        parser.exit(2, f"pitch analysis: {error}\n")


if __name__ == "__main__":
    main()
