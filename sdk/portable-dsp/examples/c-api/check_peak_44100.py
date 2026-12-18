# SPDX-License-Identifier: MIT
"""Optional independent 44.1 kHz peak check. Tested with NumPy 2.3.5.
No network or playback. See the Portable DSP manual for the CC0 recording.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import wave

import numpy as np

from portable_dsp_loudness_wav import measure_wav


def reference(samples, factor):
    # Evaluate a periodic bandlimited interpolant via fractional FFT shifts.
    # Zero guards separate repetitions. The real Nyquist term becomes a cosine.
    n = 1 << (len(samples) + 8192 - 1).bit_length()
    spectrum = np.fft.rfft(samples.astype(np.float64), n=n, axis=0)
    phase = 2j * np.pi * np.fft.rfftfreq(n)[:, None]
    peak = 0.0
    for i in range(factor):
        y = np.fft.irfft(spectrum * np.exp(phase * (i / factor)), n=n, axis=0)
        peak = max(peak, float(np.abs(y).max()))
    return 20 * np.log10(peak)


def verify(name, pcm, report):
    ref = reference(pcm, 64)
    coarse = reference(pcm, 32)
    actual = report["truePeakDbtp"]
    error = actual - ref
    print(f"{name}: sample {20*np.log10(np.abs(pcm).max()):.6f}, "
          f"4x {actual:.6f}, FFT64 {ref:.6f}, delta {error:+.6f} dB")
    # Local regression budgets, not certification thresholds.
    if not (abs(ref-coarse) <= 0.01 and abs(error) <= 0.4):
        raise ValueError(name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worker", type=Path)
    parser.add_argument("recording", type=Path)
    args = parser.parse_args()
    data = args.recording.read_bytes()
    if hashlib.sha256(data).hexdigest() != "6b2859648225b8bfcaae5b25d92150863716f5bba7277cc3ba81d767b47ba2ff":
        parser.error("Expected the pinned VSCO-2-CE timp_snare.wav")
    with wave.open(str(args.recording)) as w:
        if (w.getframerate(), w.getnchannels(), w.getsampwidth()) != (44100, 2, 2):
            parser.error("Expected 44.1 kHz stereo PCM16")
        pcm = np.frombuffer(w.readframes(w.getnframes()), dtype="=i2").reshape(-1, 2) / 32768.0
    verify("timp_snare", pcm, measure_wav(args.recording, args.worker, report=True))
    for offset in (0, 0.125, 0.25, 0.375, 0.5):
        # Short bandlimited transient crossing the 4096-frame worker boundary.
        t = np.arange(8192) - 4096 - offset
        x = (0.95 * np.sinc(0.76*t) * np.exp(-(t/16)**2)).astype("=f4")[:, None]
        raw = subprocess.check_output([args.worker.resolve(), "--native-float", "1", str(len(x)), "44100"],
                                      input=x.tobytes())
        verify(f"pulse+{offset}", x, json.loads(raw))


if __name__ == "__main__":
    main()
