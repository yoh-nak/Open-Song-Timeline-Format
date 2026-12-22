"""Measure relative pitch from DLL output and render a bend demo."""
import ctypes as c
import math
import struct
import wave
from automation import dll, render


def wheel(at, value, channel=0):
    return at, 224+channel, value & 127, value >> 7


def period(signal, rate):
    # Search a broad interval around A4 using normalized autocorrelation.
    # Subsample peak from the parabola through the three strongest neighbors.
    x = signal[rate//10:rate//10+2048]
    norm = sum(a*a for a in x)
    assert norm > 1e-10
    corr = {}
    for lag in range(rate//540, rate//350+1):
        y = signal[rate//10+lag:rate//10+lag+len(x)]
        corr[lag] = sum(a*b for a, b in zip(x, y))/math.sqrt(norm*sum(b*b for b in y))
    i = max(corr, key=corr.get)
    assert corr[i] > 0.9 and min(corr) < i < max(corr)
    return i + (corr[i-1]-corr[i+1])/(2*(corr[i-1]+corr[i+1]-2*corr[i]))


def verify(s, rate):
    errors = []
    for engine in range(4):
        notes = [(0, 192, engine, 0), (0, 176, 10, 0), (0, 191, 10, 127),
                 (0, 144, 69, 112), (0, 159, 62, 99)]
        length = rate//10+2600
        ref, right = render(s, notes, length, 128)
        base = period(ref, rate)
        for value in (0, 4096, 8193, 12288, 16383):
            l, r = render(s, notes+[wheel(511, value)], length, 257)
            assert r == right and l[:511] == ref[:511] and l[511:] != ref[511:]
            cents = 1200*math.log2(base/period(l, rate))
            target = 200*(value-8192)/(8192 if value < 8192 else 8191)
            errors.append(abs(cents-target))
            assert errors[-1] < 2, (rate, engine, value, cents, target)
        moves = notes + [wheel(63, 0), wheel(64, 16383), wheel(127, 8192),
                         wheel(511, 0), wheel(512, 8193), wheel(1023, 16383),
                         wheel(3000, 8192)]
        result = render(s, moves, length, 4096)
        for width in (1, 63, 128, 257, 512):
            assert render(s, moves, length, width) == result
        assert abs(1200*math.log2(base/period(result[0], rate))) < 2
        assert render(s, notes, length, 127) == (ref, right)
    # Force long-delay wrap and reuse after unrelated old contents.
    low = [(0, 192, 3, 0), wheel(0, 0), (500, 144, 0, 100), wheel(18000, 16383)]
    first = render(s, low, 35000, 512)
    render(s, [(0, 192, 3, 0), (0, 144, 127, 110)], 35000, 128)
    assert first == render(s, low, 35000, 127)
    print(rate, "Hz: max relative error (cents)", round(max(errors), 5))


def demo(s):
    score = []
    for i in range(4):
        start = i*144000
        score.extend([(start, 192, i, 0), (start, 144, 57, 110),
                      (start+62000, 128, 57, 0), (start+72000, 144, 64, 110),
                      (start+134000, 128, 64, 0)])
        for at, sign in ((start, 8191), (start+72000, -8192)):
            for j in range(201):
                value = 8192 + round(sign*math.sin(math.pi*j/200)**2)
                score.append(wheel(at+7200+j*240, value))
    l, r = render(s, score, 576000, 128)
    peak = max(map(abs, l+r))
    assert 0 < peak < 1
    with wave.open("bend.wav", "wb") as out:
        out.setparams((2, 2, 48000, 0, "NONE", "NONE"))
        out.writeframes(b"".join(struct.pack("<hh", round(x*26000/peak), round(y*26000/peak))
                                 for x, y in zip(l, r)))


if __name__ == "__main__":
    table = (c.c_float*1024)(*(math.sin(math.tau*i/1024) for i in range(1024)))
    for rate in (32000, 44100, 48000, 96000):
        s = dll.ostf_synth_create(rate, 32)
        if not s:
            raise RuntimeError("prepare")
        try:
            for engine in (1, 2, 3):
                if dll.ostf_synth_patch(s, 0, engine, engine, table if engine == 2 else None):
                    raise RuntimeError("patch")
            verify(s, rate)
            if rate == 48000:
                demo(s)
        finally:
            dll.ostf_synth_destroy(s)
