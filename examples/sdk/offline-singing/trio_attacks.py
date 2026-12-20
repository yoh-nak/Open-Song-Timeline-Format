"""Host A/B for simultaneous stop releases in the trio_vibrato fixture."""
from itertools import pairwise
import math
from pathlib import Path
import sys

from check_phrase_v7 import db, samples
from continuous import RATE, T_RELEASE, K_RELEASE
from trio_vibrato import VOICES, matched, previous, read_stem

MS = RATE // 1000
RELEASE = {"t": T_RELEASE, "k": K_RELEASE}


def gates(job):
    starts = {n["id"]: n["startFrame"] for n in job["notes"]}
    for stop, vowel in pairwise(job["phonemes"]):
        a, b = stop["startFrame"], stop["endFrame"]
        note = stop["resolvedNoteId"]
        if (stop["symbol"] in RELEASE and vowel["symbol"] in ("a", "o", "u", "y")
                and all(p["alphabet"] == "ipa" and p["namespace"] is None for p in (stop, vowel))
                and note and vowel["resolvedNoteId"] == note
                and starts.get(note) == b == vowel["startFrame"] and b-a >= 40*MS):
            # The synchronized /t/ can precede /u/ in one part and /y/ in another.
            yield a, b, stop["symbol"]


def peak(x, a, b):
    # Maximum 2 ms RMS over all sample offsets.
    width = 2*MS
    best = energy = sum(y*y for y in x[a:a+width])
    for i in range(a+width, b):
        energy += x[i]**2 - x[i-width]**2
        best = max(best, energy)
    return 10*math.log10(best/width/32768**2)


def preview(folder):
    entries = [previous(folder, i) for i in range(3)]
    jobs = [e[0] for e in entries]
    pcm = jobs[0]["pcm"]
    if (tuple(j["voice"]["id"] for j in jobs) != VOICES or pcm["rateHz"] != RATE
            or any(j["pcm"] != pcm or j["unsupported"] or j["sourceSha256"] != jobs[0]["sourceSha256"]
                   for j in jobs)):
        raise ValueError("expected aligned trio fixture")
    dry = [samples(e[1]) for e in entries]
    original = read_stem(folder/"mix.wav")
    if any(sum(t)//3 != y for t, y in zip(zip(*dry, strict=True), original, strict=True)):
        raise ValueError("unexpected mix")
    mix = list(original)
    rows = []
    for start, end, symbol in sorted(set.intersection(*(set(gates(j)) for j in jobs))):
        a, b = start-pcm["startFrame"], end-pcm["startFrame"]
        burst = b-min(RELEASE[symbol], (b-a)//2)
        shifts = (0, 5*MS//2, 5*MS)
        if not 0 <= a < b <= len(mix) or any(any(x[burst-5*MS:burst]) for x in dry):
            continue
        # Move only the transient into verified silence. Crossfade the two
        # noise segments at equal power, leaving the final aspiration intact.
        for i in range(burst-max(shifts), burst+10*MS):
            angle = max(0, i-burst-4*MS)*math.pi/(12*MS)
            total = dry[0][i]
            for x, shift in zip(dry[1:], shifts[1:], strict=True):
                total += round(math.cos(angle)*x[i+shift]+math.sin(angle)*x[i])
            mix[i] = total//3
        rows.append((symbol, peak(original, a, b), peak(mix, a, b), db(mix[a:b])-db(original[a:b])))
    assert len(rows) == 8 and max(map(abs, mix)) < 32767
    print(folder.name, [(s, round(p, 2), round(q, 2), round(d, 2)) for s, p, q, d in rows])
    return original, mix


def main(root, out):
    out.mkdir(parents=True, exist_ok=True)
    for tag in ("", "-swap"):
        pair = preview(root/("together"+tag))
        matched(out/("attacks"+tag+".wav"), pair)
        assert preview(root/("partial"+tag)) == preview(root/("fresh"+tag))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
