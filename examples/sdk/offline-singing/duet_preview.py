"""Optional two-stem listening preview for aligned 48 kHz mono s16 WAVs."""
import json
import math
from pathlib import Path
import struct
import sys
import wave

RATE = 48000


def read_stem(path):
    with wave.open(str(path), "rb") as stream:
        if stream.getparams()[:3] != (1, 2, RATE):
            raise ValueError("expected 48 kHz mono PCM16")
        n = stream.getnframes()
        return struct.unpack(f"<{n}h", stream.readframes(n))


def preview(left, right):
    if not left or len(left) != len(right):
        raise ValueError("expected two nonempty aligned stems of equal length")
    # Estimate interference in a centred 40 ms window every 5 ms. The
    # reference is the sum of stem powers, so a shared fade stays a fade.
    hop = RATE//200
    n = len(left)
    gains = []
    for center in range(0, n+hop, hop):
        a, b = max(0, center-4*hop), min(n, center+4*hop)
        cross = power = 0
        for i in range(a, b):
            x, y = left[i], right[i]
            cross += 2*x*y
            power += x*x+y*y
        ratio = cross/power if power > (b-a)*100**2 else 0.
        # Ignore weak interference. Limit recovery of a null and never
        # synthesize new signal where the two stems cancel completely.
        amount = min(1., max(0., (abs(ratio)-.18)/.25))
        db = -10*math.log10(max(.01, 1+ratio))
        gains.append(max(-1.8, min(3.5, db)) * amount**2*(3-2*amount))
    out = []
    for i, (x, y) in enumerate(zip(left, right)):
        k, j = divmod(i, hop)
        t = j/hop
        db = gains[k]+(gains[k+1]-gains[k])*t
        out.append(((x+y)//2)*10**(db/20))
    scale = 32767/max(32767, max(map(abs, out)))
    return [round(v*scale) for v in out]


def save(folder):
    plan = json.loads((folder / "mix.json").read_bytes())
    n = plan["pcm"]["frameCount"]
    if (plan["format"] != "offline-mix/1" or plan["divisor"] != 2
            or [(s["file"], s["frameCount"]) for s in plan["stems"]] != [("0.wav", n), ("1.wav", n)]
            or plan["pcm"]["rateHz"] != RATE or plan["pcm"]["channels"] != 1
            or plan["pcm"]["format"] != "s16le"):
        raise ValueError("expected an aligned two-voice offline-mix/1")
    left, right = [read_stem(folder / f"{i}.wav") for i in range(2)]
    if len(left) != n or len(right) != n:
        raise ValueError("stem length differs from mix plan")
    result = preview(left, right)
    with wave.open(str(folder / "preview.wav"), "wb") as stream:
        stream.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(result)}h", *result))
    return result


if __name__ == "__main__":
    save(Path(sys.argv[1]))
