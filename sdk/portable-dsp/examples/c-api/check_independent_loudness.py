# SPDX-License-Identifier: MIT
"""Independent offline v1 evaluator for short PCM16 fixtures. NumPy 2.3.5."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import tempfile
import wave

import numpy as np

from compare_loudness import compare
from portable_dsp_loudness_wav import measure_wav


def biquad(x, numerator, denominator):
    # Direct form I, with separate input/output histories per channel.
    b0, b1, b2 = numerator
    a1, a2 = denominator
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0*v + b1*x1 + b2*x2 - a1*y1 - a2*y2
        out.append(y)
        x2, x1, y2, y1 = x1, v, y1, y
    return out


def weighted(x, hz):
    # Reconstruct the K stages from their analog design parameters.
    def stage(freq, q):
        k = math.tan(math.pi*freq/hz)
        d = 1 + k/q + k*k
        return k, d, (2*(k*k-1)/d, (1-k/q+k*k)/d)

    q = 0.7071752369554196
    k, d, shelf = stage(1681.974450955533, q)
    h = 10**(3.999843853973347/20)
    b = h**0.4996667741545416
    num = ((h+b*k/q+k*k)/d, 2*(k*k-h)/d, (h-b*k/q+k*k)/d)
    _, _, high_pass = stage(38.13547087602444, 0.5003270373238773)
    return biquad(biquad(x.tolist(), num, shelf), (1, -2, 1), high_pass)


def peak(x):
    # Direct zero insertion + full linear convolution, BS.1770-5 Annex 2.
    half = [14,-239,-155,-68,90,240,271,122,-161,-424,-477,-218,
            272,730,832,390,-487,-1364,-1641,-838,1125,3810,6388,7964]
    up = np.zeros(len(x)*4)
    up[::4] = x
    return float(np.max(np.abs(np.convolve(up, half + half[::-1])))) / 8192


def level(power):
    return 10*math.log10(power)-0.691 if power > 0 else None


def gated(values, relative, inclusive):
    test = np.greater_equal if inclusive else np.greater
    values = values[test(values, 10**((-70+0.691)/10))]
    return values[test(values, values.mean()*relative)] if values.size else values


def reference(path, start, count):
    with wave.open(str(path)) as source:
        hz, channels = source.getframerate(), source.getnchannels()
        if source.getsampwidth() != 2 or channels not in (1, 2) or hz not in (44100, 48000):
            raise ValueError("Expected mono or stereo PCM16 at 44100 or 48000 Hz")
        source.setpos(start)
        pcm = np.frombuffer(source.readframes(count), dtype="=i2").reshape(count, channels)/32768.0
    tick = hz//100
    power = sum(np.square(weighted(x, hz)) for x in pcm.T)
    ticks = power[:count//tick*tick].reshape(-1, tick).mean(axis=1)

    def windows(n):
        return np.convolve(ticks, np.ones(n)/n, "valid") if len(ticks) >= n else np.array([])

    m, s = windows(40), windows(300)
    blocks, short = m[::10], s[::10]
    i = gated(blocks, 0.1, False)
    lra = np.sort(gated(short, 0.01, True))
    lo, hi = [level(lra[((len(lra)-1)*p+50)//100]) if len(lra) else None for p in (10, 95)]
    tp = max(peak(x) for x in pcm.T)
    hop_end = count//(10*tick)*(10*tick)
    result = dict(contract="portable-dsp.loudness/1", mode="offline", playbackMask=31, offlineMask=127,
                  units=dict(time="frame", loudness="LUFS", range="LU", peak="linearFS", truePeakDbtp="dBTP"),
                  sampleRateHz=hz, channels=channels, layout="M" if channels == 1 else "LR",
                  frames=count, requested=[start, start+count], processed=[start, start+count],
                  grid10msEnd=start+len(ticks)*tick, grid100msEnd=start+hop_end, loudnessEndFrame=hop_end,
                  pcmF32LeSha256=hashlib.sha256(pcm.astype("<f4").tobytes()).hexdigest(),
                  samplePeak=float(np.max(np.abs(pcm))), truePeak=tp, truePeakDbtp=20*math.log10(tp) if tp else None,
                  blocks=len(blocks), gatedBlocks=len(i), integratedLufs=level(i.mean()) if len(i) else None,
                  lraWindows=len(short), lraGatedWindows=len(lra), lraLowLufs=lo, lraHighLufs=hi,
                  loudnessRangeLu=hi-lo if hi is not None else None)
    for key, values in (("Momentary", m), ("ShortTerm", s)):
        index = int(np.argmax(values)) if values.size and values.max() > 0 else None
        result["max"+key+"StartFrame"] = index*tick if index is not None else None
        result["max"+key+"Lufs"] = level(values[index]) if index is not None else None
        result[key[0].lower()+key[1:]+"Lufs"] = level(values[::10][-1]) if values.size else None
    return result


def check(path, worker, start, count):
    expected = reference(path, start, count)
    actual = measure_wav(path, worker, report=True, start_frame=start, frame_count=count)
    delta = compare(expected, actual)
    for key, value in delta.items():
        if value is not None and abs(value) > (1e-7 if key.endswith(("Lufs", "Dbtp", "Lu")) else 0):
            raise ValueError((path.name, key, value))
    print(path.name, count, "frames, largest absolute delta", max(abs(x or 0) for x in delta.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worker", type=Path)
    parser.add_argument("--recording", type=Path, help="Optional pinned timp_snare.wav")
    parser.add_argument("--emit", type=Path, help="Write the independent report for that recording")
    args = parser.parse_args()
    if args.emit and not args.recording:
        parser.error("--emit needs --recording")
    with tempfile.TemporaryDirectory() as folder:
        for hz in (44100, 48000):
            for ch in (1, 2):
                path = Path(folder) / f"{hz}-{ch}.wav"
                n = hz*8 + hz//100 + 13
                rng = np.random.default_rng(hz+ch)
                samples = rng.integers(-30000, 30001, (n+2, ch), dtype=np.int32)
                samples[1:hz*3+1] //= 128
                samples[hz*3+1:hz*5+1] //= 3
                samples[[0, -1]] = 32767
                samples[1:hz//10+1] = 0
                with wave.open(str(path), "wb") as w:
                    w.setparams((ch, 2, hz, 0, "NONE", ""))
                    w.writeframes(samples.astype("=i2").tobytes())
                for count in (hz//10, hz*4//10-1, n):
                    check(path, args.worker, 1, count)
    if args.recording:
        if hashlib.sha256(args.recording.read_bytes()).hexdigest() != "6b2859648225b8bfcaae5b25d92150863716f5bba7277cc3ba81d767b47ba2ff":
            parser.error("Recording digest mismatch")
        check(args.recording, args.worker, 0, 101788)
        if args.emit:
            with args.emit.open("x", encoding="utf-8") as out:
                json.dump(reference(args.recording, 0, 101788), out, allow_nan=False, indent=2)


if __name__ == "__main__":
    main()
