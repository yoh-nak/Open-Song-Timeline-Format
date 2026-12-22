"""Independent ctypes host. Run next to the built DLL with Python 3.10+."""
import ctypes as c
import math
from pathlib import Path
import struct
import wave

dll = c.CDLL(str(Path("ostf_synth.dll").resolve()))
u, handle, fp = c.c_uint32, c.c_void_p, c.POINTER(c.c_float)


class Event(c.Structure):
    _fields_ = [("frame", u), ("status", c.c_ubyte), ("a", c.c_ubyte),
                ("b", c.c_ubyte), ("reserved", c.c_ubyte)]


dll.ostf_synth_create.argtypes = [u, u]
dll.ostf_synth_create.restype = handle
dll.ostf_synth_destroy.argtypes = [handle]
dll.ostf_synth_destroy.restype = None
dll.ostf_synth_patch.argtypes = [handle, u, u, u, fp]
dll.ostf_synth_process.argtypes = [handle, fp, fp, u, c.POINTER(Event), u]


def render():
    table = (c.c_float * 1024)(*(0.7*math.sin(t) + 0.3*math.sin(3*t)
                                for t in (math.tau*i/1024 for i in range(1024))))
    synth = dll.ostf_synth_create(48000, 32)
    if not synth:
        raise RuntimeError("prepare")
    try:
        score = []
        for ch in range(4):
            if dll.ostf_synth_patch(synth, 0, ch, ch, table if ch == 2 else None):
                raise RuntimeError("patch")
            score.append((0, 192+ch, ch, 0))
            for i, key in enumerate((57, 64, 69, 72, 76, 72, 69, 64)):
                at = ch*96000 + i*10800
                score.extend([(at, 144+ch, key, 105), (at+9000, 128+ch, key, 0)])
            for i, key in enumerate((57, 53, 60, 55)):
                at = 384000 + i*48000 + ch*840
                pitch = key + (0, 7, 12, 16)[ch]
                score.extend([(at, 144+ch, pitch, 92), (at+43200, 128+ch, pitch, 0)])
        score.sort(key=lambda e: e[0])
        left, right = (c.c_float*128)(), (c.c_float*128)()
        k = 0
        pcm = bytearray()
        peak = 0
        for start in range(0, 576000, 128):
            events = []
            while k < len(score) and score[k][0] < start+128:
                at, status, a, b = score[k]
                events.append(Event(at-start, status, a, b, 0))
                k += 1
            block = (Event*len(events))(*events)
            if dll.ostf_synth_process(synth, left, right, 128, block, len(events)):
                raise RuntimeError(start)
            for l, r in zip(left, right):
                peak = max(peak, abs(l), abs(r))
                pcm.extend(struct.pack("<hh", round(l*32767), round(r*32767)))
        if k != len(score) or not 0 < peak < 1:
            raise RuntimeError("unexpected audio")
        with wave.open("synth-demo.wav", "wb") as out:
            out.setparams((2, 2, 48000, 0, "NONE", "NONE"))
            out.writeframes(pcm)
        print("576000 stereo frames, peak", peak)
    finally:
        dll.ostf_synth_destroy(synth)


if __name__ == "__main__":
    render()
