"""Measure two coherent tones through the existing OSTF 5.4 stereo graph."""
import argparse
import json
import math
from pathlib import Path
import struct
import sys
import wave

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sdk/python/src"))
from ostf_sdk import OstfpLimits, inspect_ostfp, render_portable_dsp_serial

RATE = 48000
FRAMES = 4800


def amplitude(samples, hz):
    step = math.tau * hz / RATE
    return 2 * math.hypot(*(
        math.fsum(x * fn(i * step) for i, x in enumerate(samples))
        for fn in (math.cos, math.sin)
    )) / len(samples)


def measure(project, hz, preview):
    tone = [0.9 * math.sin(math.tau * ((hz * i) % RATE) / RATE) for i in range(FRAMES)]
    raw = b"".join(struct.pack("<dd", x, 0) for x in tone)
    result = render_portable_dsp_serial(project, "soft", raw, dict(
        sampleRateHz=RATE, channels=2, includeTail=False, maxFrames=FRAMES,
        maxNodeSamples=2 * FRAMES, maxDelaySamples=0))
    if result["status"] != "complete" or result["completedFrames"] != FRAMES:
        raise RuntimeError(result["failure"])
    left, right = zip(*struct.iter_unpack("<dd", result["output"].copy_bytes()))
    if len(left) != FRAMES or any(right) or not all(map(math.isfinite, left)):
        raise ValueError("Unexpected frame count, channel leakage or nonfinite signal")
    error = max(abs(y - math.tanh(x)) for x, y in zip(tone, left))
    probe = min(3 * hz, RATE - 3 * hz)
    fundamental = amplitude(left, hz)
    if error > 2**-48 or abs(amplitude(tone, hz) - 0.9) > 1e-12 or amplitude(tone, probe) > 1e-12:
        raise ValueError("Unexpected transfer or impure input")
    if preview:
        for name, signal in (("dry", tone), ("wet", left)):
            with wave.open(str(preview / f"{hz}-{name}.wav"), "wb") as wav:
                wav.setparams((1, 2, RATE, 0, "NONE", ""))
                wav.writeframes(b"".join(struct.pack("<h", round(x * 8192)) for x in signal) * 10)
    return dict(inputHz=hz, probeHz=probe, fundamentalPeak=round(fundamental, 9),
                probeDbc=round(20 * math.log10(amplitude(left, probe) / fundamental), 6))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, help="new directory for attenuated mono WAVs")
    args = parser.parse_args()
    if args.preview:
        args.preview.mkdir()
    source = inspect_ostfp((ROOT / "examples/sdk/serial-tanh.ostfp").read_bytes(),
                           OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8))
    print(json.dumps([measure(source, hz, args.preview) for hz in (1000, 9000)], indent=2))
