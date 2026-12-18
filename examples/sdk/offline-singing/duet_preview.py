"""Optional two-stem listening preview for aligned 48 kHz mono s16 WAVs."""
import argparse
import json
import math
from pathlib import Path
import struct
import wave

RATE = 48000


def read_stem(path):
    with wave.open(str(path), "rb") as stream:
        if stream.getparams()[:3] != (1, 2, RATE):
            raise ValueError("expected 48 kHz mono PCM16")
        n = stream.getnframes()
        return struct.unpack(f"<{n}h", stream.readframes(n))


VOWELS = frozenset("aiueoɯɑyɛ")


def vowel_mask(job, size):
    """Mark only explicit supported IPA vowels. Any overlapping other phone vetoes."""
    mask = bytearray(size)
    origin = job["pcm"]["startFrame"]
    allowed = VOWELS.intersection(job["capabilities"]["supportedIPA"])
    for value in (1, 0):
        for phone in job["phonemes"]:
            vowel = (phone["alphabet"] == "ipa" and phone.get("namespace") is None
                     and phone["symbol"] in allowed)
            if vowel != value:
                continue
            a = phone["startFrame"]-origin
            b = phone["endFrame"]-origin
            if not 0 <= a < b <= job["pcm"]["frameCount"] <= size:
                raise ValueError("invalid phoneme range")
            mask[a:b] = bytes([value])*(b-a)
    return mask


def preview(left, right, *, masks=None):
    if not left or len(left) != len(right):
        raise ValueError("expected two nonempty aligned stems of equal length")
    # Estimate interference in a centred 40 ms window every 5 ms. The
    # reference is the sum of stem powers, so a shared fade stays a fade.
    hop = RATE//200
    n = len(left)
    if masks is not None and (len(masks) != 2 or any(len(mask) != n for mask in masks)):
        raise ValueError("expected one aligned vowel mask per stem")
    # Leave the end of each voice untouched. Fade the correction out
    # over 100 ms before the last 220 ms of its final vowel.
    release = n
    if masks is not None:
        release = min(mask.rfind(b"\1")+1 for mask in masks)
    gains = []
    valid = []
    for center in range(0, n+hop, hop):
        a, b = max(0, center-4*hop), min(n, center+4*hop)
        # A gain control point reaches one hop in either direction, less
        # than its analysis window. Never let consonants drive that point.
        if masks is not None and any(mask.find(b"\0", a, b) >= 0 for mask in masks):
            valid.append(False)
            gains.append(0.)
            continue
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
        gain = max(-1.8, min(3.5, db)) * amount**2*(3-2*amount)
        gains.append(gain)
        valid.append(power > (b-a)*100**2 and center < release-hop-RATE*.22)
    if masks is not None:
        # Counter fluctuating interference, not a stable level difference.
        # Centre each run in dB so a constant offset cannot lift a whole vowel.
        first = 0
        while first < len(gains):
            if not valid[first]:
                gains[first] = 0.
                first += 1
                continue
            end = first+1
            while end < len(gains) and valid[end]:
                end += 1
            mean = sum(gains[first:end])/(end-first)
            for k in range(first, end):
                fade = min(1., (k-first)/4, (end-1-k)/4,
                           (release-k*hop-hop-RATE*.22)/(RATE*.1))
                gains[k] = max(-1.8, min(3.5, gains[k]-mean))*fade**2*(3-2*fade)
            first = end
    out = []
    for i, (x, y) in enumerate(zip(left, right)):
        k, j = divmod(i, hop)
        t = j/hop
        db = gains[k]+(gains[k+1]-gains[k])*t
        out.append(((x+y)//2)*10**(db/20))
    if masks is not None:
        # Reduce only the added correction if boosting would clip. A global
        # normalization would change protected consonants and tails.
        wet = 1.
        for x, y, v in zip(left, right, out):
            dry = (x+y)//2
            if v > 32767 or v < -32768:
                limit = 32767 if v > 0 else -32768
                wet = min(wet, (limit-dry)/(v-dry))
        if wet < 1:
            for i, (x, y) in enumerate(zip(left, right)):
                dry = (x+y)//2
                out[i] = dry+wet*(out[i]-dry)
        return list(map(round, out))
    scale = 32767/max(32767, max(map(abs, out)))
    return [round(v*scale) for v in out]


def save(folder, *, vowels_only=False):
    plan = json.loads((folder / "mix.json").read_bytes())
    n = plan["pcm"]["frameCount"]
    if (plan["format"] != "offline-mix/1" or plan["divisor"] != 2
            or [(s["file"], s["frameCount"]) for s in plan["stems"]] != [("0.wav", n), ("1.wav", n)]
            or plan["pcm"]["rateHz"] != RATE or plan["pcm"]["channels"] != 1
            or plan["pcm"]["format"] != "s16le"):
        raise ValueError("expected an aligned two-voice offline-mix/1")
    masks = None
    if vowels_only:
        from reuse import previous
        stems, masks = [], []
        for i, stem in enumerate(plan["stems"]):
            job, pcm, _ = previous(folder, i)
            if (job["requestId"] != stem["requestId"] or job["voice"]["id"] != stem["voiceId"]
                    or job["capabilities"]["engineId"] != stem["engineId"]
                    or job["sourceSha256"] != plan["sourceSha256"]
                    or job["pcm"] != dict(plan["pcm"], frameCount=plan["bodyFrameCount"])
                    or len(pcm) != 2*n):
                raise ValueError("preview stem does not match mix plan")
            stems.append(struct.unpack(f"<{n}h", pcm))
            masks.append(vowel_mask(job, n))
        left, right = stems
    else:
        left, right = [read_stem(folder / f"{i}.wav") for i in range(2)]
    if len(left) != n or len(right) != n:
        raise ValueError("stem length differs from mix plan")
    result = preview(left, right, masks=masks)
    name = "vowels.wav" if vowels_only else "preview.wav"
    with wave.open(str(folder / name), "wb") as stream:
        stream.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        stream.writeframes(struct.pack(f"<{len(result)}h", *result))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--vowels-only", action="store_true",
                        help="protect consonants using both verified render receipts")
    args = parser.parse_args()
    save(args.folder, vowels_only=args.vowels_only)
