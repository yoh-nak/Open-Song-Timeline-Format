# SPDX-License-Identifier: MIT
"""Shift one steady mono PCM16 sustain by cents without changing its duration."""

import argparse
import json
import math
from statistics import median
import struct
import wave

from pcm16_wav import _open_pcm_wav, new_pcm16_wav, resolve_pcm_frame_range
from portable_dsp_pitch_wav import _estimate


def _period(samples, rate):
    # Check overlapping windows including the last full window. Keep the
    # search within the existing estimator's 1024-frame lag budget.
    last = math.ceil(rate / 80)
    size = 4 * last
    if len(samples) < size:
        raise ValueError("Select at least 50 ms of steady pitched audio.")
    hops = math.ceil((len(samples) - size) / (size / 2))
    periods = []
    for i in range(hops + 1):
        start = round(i * (len(samples) - size) / max(1, hops))
        block = [v / 32768 for v in samples[start:start + size]]
        lag, quality, _ = _estimate(block, math.floor(rate / 1000), last)
        if lag is None or quality < 0.95 or not 80 <= rate / lag <= 1000:
            raise ValueError("No reliable sustained pitch in the selection.")
        periods.append(lag)
    period = median(periods)
    if any(abs(1200 * math.log2(p / period)) > 15 for p in periods):
        raise ValueError("Pitch varies by more than 15 cents from the median.")
    return period


def _overlap_add(samples, period, ratio):
    # Each output grain copies and resamples the nearest original cycle.
    # This shifts the spectral envelope too. Fractional offsets prevent accumulated rounding of the period.
    count = len(samples)
    output = [0.0] * count
    weights = [0.0] * count
    hop = period / ratio
    for k in range(-2, math.ceil(count / hop) + 2):
        center = k * hop
        offset = round(center / period) * period - center
        for i in range(max(0, math.ceil(center - hop)), min(count, math.ceil(center + hop))):
            x = center + offset + (i - center) * ratio
            if not 0 <= x < count - 1:
                continue
            j = int(x)
            sample = samples[j] + (samples[j + 1] - samples[j]) * (x - j)
            weight = 0.5 + 0.5 * math.cos(math.pi * (i - center) / hop)
            output[i] += weight * sample
            weights[i] += weight
    for i, dry in enumerate(samples):
        fade = min(1.0, min(i, count - 1 - i) / (2 * period))
        wet = output[i] / weights[i] if weights[i] > 1e-9 else dry
        yield round(dry + fade * (wet - dry))


def shift_sustain_wav(source, destination, *, cents, start_frame=0, frame_count=None):
    """Write a new WAV. The half-open selection is measured in source frames."""
    if type(cents) not in (int, float) or not -600 <= cents <= 600:
        raise ValueError("Supply a shift from -600 to 600 cents.")
    with _open_pcm_wav(source, (2,)) as (wav, _, channels, rate):
        total = wav.getnframes()
        start, count = resolve_pcm_frame_range(total, start_frame, frame_count)
        if channels != 1 or not 16000 <= rate <= 48000 or count > rate:
            raise ValueError("Expected mono PCM16 at 16–48 kHz and a selection up to one second.")
        wav.setpos(start)
        data = wav.readframes(count)
        if len(data) != 2 * count:
            raise ValueError("Incomplete PCM selection.")
        samples = struct.unpack(f"<{count}h", data)
        period = _period(samples, rate)
        ratio = 2 ** (cents / 1200)
        if cents:
            data = struct.pack(f"<{count}h", *_overlap_add(samples, period, ratio))
        with new_pcm16_wav(destination, channels=1, rate=rate, frames=total) as output:
            wav.rewind()
            for boundary in (start, total):
                while wav.tell() < boundary:
                    block = wav.readframes(min(4096, boundary - wav.tell()))
                    if not block:
                        raise ValueError("Incomplete PCM data.")
                    output.writeframesraw(block)
                if boundary == start:
                    output.writeframesraw(data)
                    wav.setpos(start + count)
    return {"sourcePitchHz": rate / period, "targetPitchHz": rate / period * ratio,
            "startFrame": start, "frameCount": count, "outputFrames": total, "sampleRateHz": rate}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--cents", required=True, type=float)
    parser.add_argument("--start-frame", type=int, default=0)
    parser.add_argument("--frame-count", type=int)
    try:
        print(json.dumps(shift_sustain_wav(**vars(parser.parse_args()))))
    except (EOFError, OSError, ValueError, wave.Error) as error:
        parser.exit(2, f"pitch shift: {error}\n")
