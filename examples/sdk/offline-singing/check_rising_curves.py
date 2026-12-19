"""Measure short rising /e/ to /o/ arrivals in the oscillator and mixed PCM."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_direct_short_fall import descending, pitches
from check_e_to_o import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, encode,
                          read_stem, samples, step, suffix, take)
from negotiate import _mix_pcm, _mix_plan, _project_score


def rising(bpm, interval):
    data = json.loads(descending(bpm, -interval))
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        for n in clip["notes"][3:]:
            n["pitch"] -= 10
        n = clip["notes"][4]
        clip["vocalPerformances"][0]["pitchCurves"] = [
            dict(id=n["id"]+".rise", targetNoteId=n["id"], unit="cents", interpolation="linear",
                 points=[dict(at=1280, value=-18 if v else 18), dict(at=1400, value=0)])]
    return encode(data)


def first_version(left, right, notes, curves, vowels, **options):
    # This fixture uses whole notes for both vowels and gates of 40–100 ms.
    length, cents = slide(left, right, notes, curves, vowels, **options)
    if length and cents > 0 and right["resolvedNoteId"] in curves:
        gate = min(p["endFrame"]-p["startFrame"] for p in (left, right))
        assert length == gate//3
        length = max(480, round(length*continuous._brief_fraction(gate)))
    return length, cents


slide = continuous._syllable_slide


def dip(x, edge):
    # Compare the weakest 20 ms window against the quieter shoulder.
    levels = [db(x[i-480:i+480]) for i in range(edge-1200, edge+1201, 120)]
    return min(levels[0], levels[-1])-min(levels)


@patch.object(continuous, "_support_curved_o", lambda *args: None)
def check(args):
    # Isolate the original slide comparison from the later /o/ level pass.
    root, name, interval = args
    caps = capabilities((EXTENDED if name == "extended" else COMPACT)+["--phrase-v3", "--vowel-arrival"])
    for bpm in (320, 400, 500, 200):
        requests, _ = _project_score((root/f"{interval}-{bpm}.ostf").read_bytes(), (), None, False)
        pairs = []
        for v, req in enumerate(requests):
            with patch.object(continuous, "_syllable_slide", first_version):
                old = take(req, caps, name)
                a = pitches(old, name)
            new = take(req, caps, name)
            pairs.append((old, new))
            job, states, pcm = new
            assert old[0] == job and not job["unsupported"]
            if bpm == 200:
                assert old == new
                continue
            b = pitches(new, name)
            target = job["notes"][4]["midi"]+(-.18 if v else .18)
            assert abs(b[-1]-target) < .001 and abs(a[-1]-target) < .001
            assert all(p <= q+1e-8 for p, q in zip(b, b[1:]))
            assert max(abs(p-job["notes"][3]["midi"]) for p in b[:(len(b)-1)//3]) < .001
            rates = [max(100*(q-p) for p, q in zip(x, x[1:])) for x in (a, b)]
            assert rates[1] < rates[0]
            start, edge = [s["frame"]-job["pcm"]["startFrame"] for s in states[7:9]]
            assert edge-start == 960000//bpm
            levels = [step(samples(x), edge) for x in (old[2], pcm)]
            assert max(map(abs, samples(pcm))) < 32767
            dips = [dip(samples(x), edge) for x in (old[2], pcm)]
            print(name, interval, bpm, v, *(round(x, 4) for x in rates+levels+dips), flush=True)
            if bpm == 320:
                for i in (7, 8):
                    offset = states[i]["frame"]-job["pcm"]["startFrame"]
                    reply = continuous.render(suffix(job, states[i], i), caps, PROFILES[name])
                    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                    assert reply["checkpoints"] == states[i:]
        if bpm == 320:
            takes = []
            for voices in zip(*pairs, strict=True):
                plan = _mix_plan([(None, v[0]) for v in voices])
                takes.append(samples(_mix_pcm(plan, voices)))
            path = root/f"{name}-{interval}.wav"
            compare(path, takes)
            ab = read_stem(path)
            n = len(takes[0])
            assert abs(db(ab[:n])-db(ab[-n:])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    for interval in (3, 7):
        for bpm in (200, 320, 400, 500):
            (target/f"{interval}-{bpm}.ostf").write_bytes(rising(bpm, interval))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name, interval) for name in ("extended", "compact")
                              for interval in (3, 7)]))
