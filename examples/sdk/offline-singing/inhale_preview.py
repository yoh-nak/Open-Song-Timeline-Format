"""Render one explicitly selected breath as a separate, aligned host preview."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import struct
import wave

from reuse import previous

RATE = 48000
MS = RATE//1000


def smooth(t):
    t = min(1., max(0., t))
    return t*t*(3-2*t)


def texture(key, length, strength):
    # Broadband turbulence through three damped resonances. The mouth
    # opens then narrows, with a slower decay than the initial intake.
    seed, shade, timing = struct.unpack("<IHH", key[:8])
    scale = .92+.16*shade/65535
    crest = .31+.12*timing/65535
    bands = ((560, 210, 1.), (1480, 350, .72), (2820, 540, .38))
    poles = [math.exp(-math.pi*width/RATE) for _, width, _ in bands]
    last = [0.]*3
    prior = [0.]*3
    noise = 0.
    values = []
    for i in range(length):
        t = i/(length-1)
        envelope = smooth(t/crest)*smooth((1-t)/(1-crest))
        seed = (1664525*seed+1013904223) & 0xffffffff
        white = seed/2**31-1
        excitation = white-.72*noise
        noise = white
        sample = 0.
        for k, (center, _, gain) in enumerate(bands):
            r = poles[k]
            angle = math.tau*center*scale*(1+.12*envelope)/RATE
            current = (2*r*math.cos(angle)*last[k]-r*r*prior[k]
                       +math.sin(angle)*(1-r)*excitation)
            prior[k], last[k] = last[k], current
            sample += gain*current
        values.append(envelope*sample)
    rms = math.sqrt(sum(v*v for v in values)/length)
    gain = min(32768*.01*strength/rms, 32767/max(map(abs, values)))
    return struct.pack(f"<{length}h", *(round(gain*v) for v in values))


def layer(job, dry, left_id, right_id):
    shape = job["pcm"]
    origin = shape["startFrame"]
    size = shape["frameCount"]+job["capabilities"]["timing"]["tailFrames"]
    if (shape["rateHz"], shape["channels"], shape["format"], len(dry)) != (RATE, 1, "s16le", 2*size):
        raise ValueError("expected aligned 48 kHz mono PCM16")
    events = job["phonemes"]
    selected = [p for p in events if p["id"] in (left_id, right_id)]
    if len(selected) != 2 or [p["id"] for p in selected] != [left_id, right_id]:
        raise ValueError("expected two ordered event IDs")
    left, right = selected
    a, b = left["endFrame"], right["startFrame"]
    if (not origin <= a < b <= origin+shape["frameCount"]
            or any(p["startFrame"] < b and p["endFrame"] > a for p in events)
            or any(dry[2*(a-origin):2*(b-origin)])):
        raise ValueError("expected a silent gap between adjacent phonemes")
    if any(p["alphabet"] != "ipa" or p.get("namespace") is not None
           or p["symbol"] not in job["capabilities"]["supportedIPA"] for p in selected):
        raise ValueError("unsupported breath anchor")
    gap = b-a
    if gap <= 120*MS:
        raise ValueError("inhale needs more than 120 ms")
    token = json.dumps([job["voice"]["id"], left_id, right_id], ensure_ascii=False)
    key = hashlib.sha256(token.encode("utf8")).digest()
    stop = b-(20+key[8]%16)*MS
    start = max(a+25*MS, stop-320*MS)
    data = texture(key, stop-start, smooth((gap-120*MS)/(120*MS)))
    if not any(data):
        raise ValueError("inhale below PCM16 resolution")
    stem = bytearray(len(dry))
    stem[2*(start-origin):2*(stop-origin)] = data
    return bytes(stem), dict(startFrame=start, endFrame=stop, gapFrames=gap,
                             leftEvent=left_id, rightEvent=right_id)


def save(folder, index, left, right, output):
    job, dry, _ = previous(folder, index)
    stem, span = layer(job, dry, left, right)
    output.mkdir(parents=True, exist_ok=False)
    with wave.open(str(output/"inhale.wav"), "wb") as stream:
        stream.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        stream.writeframes(stem)
    info = dict(span, requestId=job["requestId"], voiceId=job["voice"]["id"],
                pcm=dict(job["pcm"], frameCount=len(stem)//2),
                pcmSha256=hashlib.sha256(stem).hexdigest())
    (output/"inhale.json").write_text(json.dumps(info, indent=2)+"\n", encoding="utf8")
    return stem, info


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("index", type=int)
    parser.add_argument("left")
    parser.add_argument("right")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    save(args.folder, args.index, args.left, args.right, args.output)
