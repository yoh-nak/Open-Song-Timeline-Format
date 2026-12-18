# SPDX-License-Identifier: MIT
"""Shift one steady mono PCM16 sustain by cents without changing its duration."""

import argparse
import base64
import hashlib
import json
import math
from pathlib import Path
from statistics import median
import struct
import tempfile
import wave

from pcm16_wav import _open_pcm_wav, new_pcm16_wav, resolve_pcm_frame_range
from portable_dsp_analysis import analyze_pcm_window


def _measure(samples, rate, origin):
    # Check overlapping windows including the last full window. Keep the
    # search within the existing estimator's 1024-frame lag budget.
    last = math.ceil(rate / 80)
    size = 4 * last
    if len(samples) < size:
        raise ValueError("Selection needs at least 4 * ceil(sampleRateHz / 80) frames.")
    hops = math.ceil((len(samples) - size) / (size / 2))
    windows = []
    for i in range(hops + 1):
        start = round(i * (len(samples) - size) / max(1, hops))
        block = [v / 32768 for v in samples[start:start + size]]
        window = analyze_pcm_window(block, sample_rate_hz=rate, start_frame=origin + start)
        if window["reason"] or window["periodicity"] < 0.95:
            raise PitchRefusal(window["reason"] or "low-periodicity", window)
        windows.append(window)
    period = median(rate / w["pitchHz"] for w in windows)
    for window in windows:
        if abs(1200 * math.log2(window["pitchHz"] * period / rate)) > 15:
            raise PitchRefusal("unstable-pitch", window)
    return period, windows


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


class PitchRefusal(ValueError):
    def __init__(self, reason, window=None):
        super().__init__(reason)
        self.window = window


def _render(wav, channels, rate, cents, start_frame, frame_count, digest):
    if type(cents) not in (int, float) or not -600 <= cents <= 600:
        raise ValueError("Supply a shift from -600 to 600 cents.")
    total = wav.getnframes()
    start, count = resolve_pcm_frame_range(total, start_frame, frame_count)
    if channels != 1 or not 16000 <= rate <= 48000 or count > rate:
        raise ValueError("Expected mono PCM16 at 16–48 kHz and a selection up to one second.")
    wav.setpos(start)
    data = wav.readframes(count)
    if len(data) != 2 * count:
        raise ValueError("Incomplete PCM selection.")
    samples = struct.unpack(f"<{count}h", data)
    period, windows = _measure(samples, rate, start)
    ratio = 2 ** (cents / 1200)
    if cents:
        data = struct.pack(f"<{count}h", *_overlap_add(samples, period, ratio))
    result = {"sourcePitchHz": rate / period, "targetPitchHz": rate / period * ratio,
              "startFrame": start, "frameCount": count, "outputFrames": total, "sampleRateHz": rate}
    if digest:
        result.update(operation="pitch-shift", version=1, sourceSha256=digest, cents=float(cents),
                      endFrameExclusive=start + count, fadeFrames=2 * period, windows=windows,
                      selectionSha256=hashlib.sha256(data).hexdigest())
        binding = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False)
        result["previewId"] = hashlib.sha256(binding.encode()).hexdigest()
    return result, data


def _publish(wav, destination, result, data):
    start, count = result["startFrame"], result["frameCount"]
    total = result["outputFrames"]
    with new_pcm16_wav(destination, channels=1, rate=result["sampleRateHz"], frames=total) as output:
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


def shift_sustain_wav(source, destination, *, cents, start_frame=0, frame_count=None):
    """Legacy direct example. Hosts use the reviewed range operation below."""
    with _open_pcm_wav(source, (2,)) as (wav, _, channels, rate):
        result, data = _render(wav, channels, rate, cents, start_frame, frame_count, None)
        _publish(wav, destination, result, data)
        return result


def _range_edit(source, request, destination=None):
    # Host paths stay out of the portable request. Apply never trusts supplied PCM.
    apply = destination is not None
    keys = {"operation", "version", "action", "sourceSha256", "startFrame", "frameCount", "cents"}
    if apply:
        keys.add("previewId")
    if (type(request) is not dict or set(request) != keys or request["operation"] != "pitch-shift"
            or type(request["version"]) is not int or request["version"] != 1
            or request["action"] != ("apply" if apply else "preview")
            or any(type(request[k]) is not int for k in ("startFrame", "frameCount"))):
        raise PitchRefusal("invalid-request")
    with tempfile.TemporaryDirectory() as folder:
        snapshot = Path(folder) / "snapshot.wav"
        digest = hashlib.sha256()
        with open(source, "rb") as original, snapshot.open("xb") as copy:
            while block := original.read(65536):
                digest.update(block)
                copy.write(block)
        if digest.hexdigest() != request["sourceSha256"]:
            raise PitchRefusal("stale-source")
        with _open_pcm_wav(snapshot, (2,)) as (wav, _, channels, rate):
            result, data = _render(wav, channels, rate, request["cents"], request["startFrame"],
                                   request["frameCount"], digest.hexdigest())
            if apply:
                if request["previewId"] != result["previewId"]:
                    raise PitchRefusal("stale-preview")
                _publish(wav, destination, result, data)
            else:
                result["pcm16leBase64"] = base64.b64encode(data).decode("ascii")
            result["action"] = request["action"]
            return result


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
