"""Write a level-matched control and recovery example without hiding the gap."""
from pathlib import Path
from struct import iter_unpack, pack
from math import isfinite
import wave

a = Path("original.f32").read_bytes()
b = Path("recovered.f32").read_bytes()
start, end = 22000 * 8, 26320 * 8
if (len(a) != 72000 * 8 or len(b) != len(a) or b[:start] != a[:start]
        or b[start:end] != bytes(end-start) or not any(a[start:end]) or b[end:] != a[end:]):
    raise ValueError("expected exactly the 90 ms gap, with identical audio on both sides")
pcm = bytearray()
for (value,) in iter_unpack("<f", a + bytes(12000 * 8) + b):
    if not isfinite(value) or abs(value) > 1:
        raise ValueError("invalid audio")
    pcm.extend(pack("<h", round(value * 32767)))
with wave.open("recovery-ab.wav", "wb") as output:
    output.setparams((2, 2, 48000, 156000, "NONE", "not compressed"))
    output.writeframes(pcm)
print("Stereo PCM16, 48000 Hz, 156000 frames; silence at [106000, 110320)")
