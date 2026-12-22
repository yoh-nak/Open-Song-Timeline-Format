"""Exercise the DLL through ctypes. Run in the build directory."""
import ctypes as c
import math
import struct
import wave
from listen import Event, dll, handle

dll.ostf_synth_reset.argtypes = [handle]
dll.ostf_synth_reset.restype = None


def render(s, events, frames, width):
    dll.ostf_synth_reset(s)
    events = sorted(events, key=lambda e: e[0])
    k = 0
    left, right = [], []
    for at in range(0, frames, width):
        n = min(width, frames-at)
        local = []
        while k < len(events) and events[k][0] < at+n:
            t, status, a, b = events[k]
            local.append(Event(t-at, status, a, b, 0))
            k += 1
        block = (Event*len(local))(*local)
        l, r = (c.c_float*n)(), (c.c_float*n)()
        if dll.ostf_synth_process(s, l, r, n, block, len(local)):
            raise RuntimeError(at)
        left.extend(l)
        right.extend(r)
    assert k == len(events)
    return left, right


def verify(s, rate):
    for engine in range(4):
        # Different channels hard-panned to isolate an unchanged reference.
        notes = [(0, 192, engine, 0), (0, 176, 10, 0), (0, 191, 10, 127),
                 (0, 144, 69, 105), (0, 159, 67, 105)]
        original, reference = render(s, notes, 4096, 4096)
        events = notes + [(511, 176, 74, 0), (550, 176, 74, 127),
                          (740, 176, 74, 0), (740, 176, 74, 100),
                          (1024, 176, 72, 0), (1800, 128, 69, 0)]
        result, other = render(s, events, 4096, 4096)
        assert other == reference and result[:511] == original[:511]
        assert result[511] != original[511] and not any(result[2300:])
        for width in (1, 63, 128, 257, 512):
            assert render(s, events, 4096, width) == (result, other)
        assert render(s, notes, 4096, 128) == (original, reference)
    # Fixed saw input reveals the exact transition length after a silent lead-in.
    length = (rate+199)//200
    def after_silence(delay):
        ev = [(0, 176, 74, 0), (delay, 144, 69, 100)]
        return render(s, ev, delay+2, 63)[0][-1]
    assert after_silence(length-3) != after_silence(length-2)
    assert after_silence(length-2) == after_silence(length+5)
    for value, ms in ((0, 5), (64, 40), (127, 320)):
        events = [(0, 176, 72, value), (0, 144, 69, 100), (1000, 128, 69, 0)]
        l, _ = render(s, events, rate//2, 128)
        last = max(i for i, x in enumerate(l) if x)
        assert abs(last+1-1000-rate*ms/1000) <= 12, (rate, value, last)
    print(rate, "Hz: four engines, channel isolation, exact partitions, reset, ramps and tails OK")


def demo(s):
    score = []
    for engine in range(4):
        at = engine*144000
        score.extend([(at, 192, engine, 0), (at, 176, 74, 0), (at, 176, 72, 0)])
        for i in range(96):
            score.append((at+1200+i*1200, 176, 74, round(i*127/95)))
        for i, key in enumerate((57, 64, 69, 72, 76)):
            t = at+1200+i*24000
            score.extend([(t, 176, 72, i*31), (t, 144, key, 112), (t+18000, 128, key, 0)])
    l, r = render(s, score, 576000, 128)
    peak = max(map(abs, l+r))
    assert 0 < peak < 1
    with wave.open("automation.wav", "wb") as f:
        f.setparams((2, 2, 48000, 0, "NONE", "NONE"))
        f.writeframes(b"".join(struct.pack("<hh", round(x*26000/peak), round(y*26000/peak))
                               for x, y in zip(l, r)))


if __name__ == "__main__":
    wave_data = (c.c_float*1024)(*(0.7*math.sin(math.tau*i/1024) +
                                    0.3*math.sin(3*math.tau*i/1024) for i in range(1024)))
    for rate in (32000, 44100, 48000, 96000):
        s = dll.ostf_synth_create(rate, 32)
        if not s:
            raise RuntimeError("prepare")
        try:
            for i in (1, 2, 3):
                if dll.ostf_synth_patch(s, 0, i, i, wave_data if i == 2 else None):
                    raise RuntimeError("patch")
            verify(s, rate)
            if rate == 48000:
                demo(s)
        finally:
            dll.ostf_synth_destroy(s)
