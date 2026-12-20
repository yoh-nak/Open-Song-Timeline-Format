# SPDX-License-Identifier: MIT
"""Replay the four pinned mono singing takes in the supplied directory."""

import base64
import hashlib
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import wave

from portable_dsp_analysis import analyze_pcm_window
from portable_dsp_shift_wav import PitchRefusal, _range_edit


def _read(path):
    with wave.open(str(path)) as wav:
        count = wav.getnframes()
        return wav.getframerate(), struct.unpack(f"<{count}h", wav.readframes(count))


def _audit(source, start, cents, *, capture=None):
    count = 7728
    end = start + count
    rate, before = _read(source)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    request = dict(operation="pitch-shift", version=1, action="preview", sourceSha256=digest,
                   startFrame=start, frameCount=count, cents=cents)
    preview = _range_edit(source, request)
    with tempfile.TemporaryDirectory() as folder:
        output = Path(folder) / "edited.wav"
        _range_edit(source, dict(request, action="apply", previewId=preview["previewId"]), output)
        new_rate, after = _read(output)
    if rate != new_rate or len(before) != len(after):
        raise ValueError("Duration changed")
    if before[:start] != after[:start] or before[end:] != after[end:]:
        raise ValueError("Exterior PCM changed")
    if base64.b64decode(preview["pcm16leBase64"]) != struct.pack(f"<{count}h", *after[start:end]):
        raise ValueError("Preview mismatch")
    if hashlib.sha256(source.read_bytes()).hexdigest() != digest:
        raise ValueError("Source changed")

    def step(x, i):
        return x[i] - x[i-1]

    seams = [abs(step(after, i) - step(before, i)) for i in (start, end)]
    fade = math.ceil(preview["fadeFrames"])
    peaks = []
    for edge in (range(start, start + fade + 1), range(end - fade, end + 1)):
        peaks.append([max(abs(step(x, i)) for i in edge) for x in (before, after)])
    errors = []
    for window in preview["windows"][1:-1]:
        i = window["startFrame"]
        samples = [v / 32768 for v in after[i:window["endFrameExclusive"]]]
        measured = analyze_pcm_window(samples, sample_rate_hz=rate, start_frame=i)
        if measured["pitchHz"] is None:
            raise ValueError("Output pitch unavailable")
        errors.append(round(1200 * math.log2(measured["pitchHz"] / window["pitchHz"]) - cents, 3))
    if capture is not None:
        capture.extend((before, after))
    return dict(**request, file=source.name, sampleRateHz=rate, inputFrames=len(before),
                outputFrames=len(after), exteriorEqual=True, previewEqual=True, originalEqual=True,
                sourceHz=round(preview["sourcePitchHz"], 3), pitchErrorsCents=errors,
                seamStepChangePCM16=seams, fadeFramesCeil=fade, fadePeakStepsBeforeAfter=peaks)


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    cases = [("A3.wav", 17646, 200), ("A3-2.wav", 16542, -200),
             ("A3-3.wav", 13230, 200), ("A3-4.wav", 24270, -200)]
    evidence = json.loads(Path(__file__).with_name("pitch_range_voice.json").read_text("utf-8"))
    for row in evidence["results"]:
        if hashlib.sha256((directory / row["file"]).read_bytes()).hexdigest() != row["sourceSha256"]:
            sys.exit("Wrong source take: " + row["file"])
    # Keep the excluded passage as a negative control.
    unstable = directory / "A3-2.wav"
    try:
        _range_edit(unstable, dict(operation="pitch-shift", version=1, action="preview",
                                  sourceSha256=hashlib.sha256(unstable.read_bytes()).hexdigest(),
                                  startFrame=22062, frameCount=7728, cents=-200))
    except PitchRefusal as error:
        if str(error) != "unstable-pitch":
            raise
    else:
        sys.exit("Expected rejection of unstable pitch")
    results = [_audit(directory / name, start, cents) for name, start, cents in cases]
    print(json.dumps(results, indent=2))
    if any(any(r["seamStepChangePCM16"]) or max(map(abs, r["pitchErrorsCents"])) > 5
           or any(post > 2 * pre for pre, post in r["fadePeakStepsBeforeAfter"]) for r in results):
        sys.exit("Review pitch or boundary outliers")
