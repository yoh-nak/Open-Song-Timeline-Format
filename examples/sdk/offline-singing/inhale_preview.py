"""Render one explicitly selected breath as a separate, aligned host preview."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import struct
import wave

from duet_preview import VOWELS
from reuse import previous, previous_by_voice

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


def clear_span(job, others, start, stop):
    """Find a contiguous window outside other voices' consonants and unknowns."""
    blocked = []
    seen = {job["voice"]["id"]}
    for other in others:
        voice = other["voice"]["id"]
        if (other["sourceSha256"] != job["sourceSha256"] or other["pcm"] != job["pcm"]
                or voice in seen):
            raise ValueError("expected distinct aligned voices from one score")
        seen.add(voice)
        vowels = VOWELS.intersection(other["capabilities"]["supportedIPA"])
        for p in other["phonemes"]:
            if p["alphabet"] == "ipa" and p.get("namespace") is None and p["symbol"] in vowels:
                continue
            a, b = max(start, p["startFrame"]), min(stop, p["endFrame"])
            if a < b:
                blocked.append((a, b))
    # Merge overlaps while finding the longest free run. Prefer the later
    # run on a tie, keeping the breath close to the following entrance.
    cursor = start
    best = (0, start, start)
    for a, b in sorted(blocked)+[(stop, stop)]:
        best = max(best, (a-cursor, cursor, a))
        cursor = max(cursor, b)
    return best[1:]


def _plan(job, dry, left_id, right_id, others):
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
    a, b = clear_span(job, others, a, b)
    available = b-a
    if available <= 120*MS:
        raise ValueError("no clear inhale window over 120 ms")
    token = json.dumps([job["voice"]["id"], left_id, right_id], ensure_ascii=False)
    key = hashlib.sha256(token.encode("utf8")).digest()
    stop = b-(20+key[8]%16)*MS
    start = max(a+25*MS, stop-320*MS)
    span = dict(startFrame=start, endFrame=stop, gapFrames=gap,
                leftEvent=left_id, rightEvent=right_id)
    if others:
        span.update(clearStartFrame=a, clearEndFrame=b,
                    protectedRequests=sorted(o["requestId"] for o in others))
    return span, key, smooth((available-120*MS)/(120*MS))


def _audio(job, dry, plan):
    span, key, strength = plan
    origin = job["pcm"]["startFrame"]
    start, stop = span["startFrame"], span["endFrame"]
    data = texture(key, stop-start, strength)
    if not any(data) and "inhaleGain" not in span:
        raise ValueError("inhale below PCM16 resolution")
    stem = bytearray(len(dry))
    stem[2*(start-origin):2*(stop-origin)] = data
    return bytes(stem), span


def layer(job, dry, left_id, right_id, *, others=()):
    return _audio(job, dry, _plan(job, dry, left_id, right_id, others))


def _vowel_level(job, dry, anchor, step):
    """Nearest connected vowel, up to 120 ms at the phrase edge."""
    events = job["phonemes"]
    i = next(i for i, p in enumerate(events) if p["id"] == anchor)
    origin = job["pcm"]["startFrame"]
    edge = events[i]["endFrame" if step < 0 else "startFrame"]
    vowels = VOWELS.intersection(job["capabilities"]["supportedIPA"])
    while 0 <= i < len(events):
        p = events[i]
        a, b = p["startFrame"], p["endFrame"]
        if (b if step < 0 else a) != edge:
            break
        if p["alphabet"] == "ipa" and p.get("namespace") is None and p["symbol"] in vowels:
            n = min(b-a, 120*MS)
            start = (b-n if step < 0 else a)-origin
            if n <= 0 or start < 0 or start+n > len(dry)//2:
                raise ValueError("invalid vowel window")
            signal = struct.unpack_from(f"<{n}h", dry, 2*start)
            return math.sqrt(sum(x*x for x in signal)/n)/32768
        edge = a if step < 0 else b
        i += step
    raise ValueError("no connected vowel for inhale level")


def ensemble(voices, anchors, *, follow_level=False):
    """One selected gap per breathing voice, ordered by entrance then stable ID."""
    if not anchors or not anchors.keys() <= voices.keys():
        raise ValueError("expected a nonempty selection of known voice IDs")
    if any(key != job["voice"]["id"] for key, (job, _, _) in voices.items()):
        raise ValueError("voice key differs from render")
    plans = {}
    for voice, (left, right) in anchors.items():
        job, dry, _ = voices[voice]
        others = [v[0] for key, v in voices.items() if key != voice]
        plans[voice] = _plan(job, dry, left, right, others)

    def order(voice):
        span = plans[voice][0]
        event = next(p for p in voices[voice][0]["phonemes"] if p["id"] == span["rightEvent"])
        return event["startFrame"], voice

    queue = sorted(plans, key=order)
    layers = {}
    for i, voice in enumerate(queue):
        span, key, strength = plans[voice]
        a, b = span["startFrame"], span["endFrame"]
        # Calculate from the unmodified spans. Even in a dense group
        # retain at least 90 ms or the entire original shorter intake.
        limit = max(0, b-a-90*MS)
        left = right = 0
        for j, other in enumerate(queue):
            if i == j:
                continue
            peer = plans[other][0]
            overlap = min(b, peer["endFrame"])-max(a, peer["startFrame"])
            trim = min((b-a)//3, max(0, (overlap-25*MS)//2))
            if i < j:
                right = max(right, trim)
            else:
                left = max(left, trim)
        if left+right > limit:
            left = round(left*limit/(left+right))
            right = limit-left
        adjusted = dict(span, startFrame=a+left, endFrame=b-right)
        job, dry, _ = voices[voice]
        if follow_level:
            before = _vowel_level(job, dry, span["leftEvent"], -1)
            after = _vowel_level(job, dry, span["rightEvent"], 1)
            # Keep the intake at least 22 dB below the mean vowel level
            # in dB, with no boost above the original gap-based envelope.
            gain = min(1., math.sqrt(before*after)*10**(18/20))
            adjusted.update(beforeRms=before, afterRms=after, inhaleGain=gain)
            strength *= gain
        layers[voice] = _audio(job, dry, (adjusted, key, strength))
    return layers


def save(folder, index, left, right, output, *, protect_voices=False):
    others = []
    if protect_voices:
        voices = list(previous_by_voice(folder).values())
        if not 0 <= index < len(voices) or len(voices) < 2:
            raise ValueError("expected a valid stem index and at least one other voice")
        job, dry, _ = voices.pop(index)
        others = [item[0] for item in voices]
    else:
        job, dry, _ = previous(folder, index)
    stem, span = layer(job, dry, left, right, others=others)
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
    parser.add_argument("--protect-voices", action="store_true",
                        help="reserve consonants and unknown phones in other aligned voices")
    args = parser.parse_args()
    save(args.folder, args.index, args.left, args.right, args.output, protect_voices=args.protect_voices)
