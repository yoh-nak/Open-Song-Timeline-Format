"""Measure octave and fifth descents either side of the old 100 ms gate."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_e_to_o import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, encode,
                          pulse_positions, read_stem, samples, score, suffix, take)
from continuous import _syllable_slide, render
from negotiate import _mix_pcm, _mix_plan, _project_score


def descending(bpm, interval):
    data = json.loads(score("fall"))
    data["timeline"]["tempoChanges"][1]["bpm"] = bpm
    for v, track in enumerate(data["tracks"]):
        notes = track["clips"][0]["notes"]
        notes[3]["pitch"] = 74-7*v
        for note in notes[4:]:
            note["pitch"] = notes[3]["pitch"]-interval
    return encode(data)


def pitches(result, name):
    job, states, pcm = result
    phase = pulse_positions(job, pcm, name)
    start, edge = [s["frame"]-job["pcm"]["startFrame"] for s in states[7:9]]
    return [69+12*math.log2(((phase[i]-phase[i-1]) % 1)*48000/440)
            for i in range(start+(edge-start)//2, edge+1)]


def guards():
    # One-frame gate edits in the engine clock, independent of score rounding.
    def approach(left, right, *, gap=0, delta=-12, curves=()):
        a = dict(id="a", startFrame=-left, endFrame=0, midi=74)
        b = dict(id="b", startFrame=gap, endFrame=gap+right, midi=74+delta)
        def event(note, symbol):
            return dict(note, resolvedNoteId=note["id"], unit_id=note["id"], alphabet="ipa", symbol=symbol)
        return _syllable_slide(event(a, "e"), event(b, "o"), {"a": a, "b": b},
                               curves, {"e", "o"}, brief=True, front=True)[0]

    for side in (0, 1):
        def length(n):
            return approach(n, 6000) if side == 0 else approach(6000, n)
        assert [length(n) for n in (4799, 4800, 4801)] == [1599, 1600, 1600]
        assert [length(n) for n in (1919, 1920, 1921)] == [480]*3
        assert length(576) == 0
        assert all(length(n) <= length(n+1) <= (n+1)//3 for n in range(576, 4801))
    for option in (dict(gap=1), dict(delta=-13), dict(delta=0), dict(curves=("a",)), dict(curves=("b",))):
        assert approach(3840, 3840, **option) == 0


def check(args):
    root, name, interval = args
    caps = capabilities((COMPACT if name == "compact" else EXTENDED)+["--phrase-v3"])
    old = dict(caps)
    assert old.pop("shortVowelSlide")
    assert old.pop("quickVowelSlide")
    old["engineId"] = old["engineId"].replace("-shortslide2", "")
    assert old["engineId"] != caps["engineId"]
    for bpm in (250, 201, 200, 320):
        requests, _ = _project_score((root/f"{interval}-{bpm}.ostf").read_bytes(), (), None, False)
        stems = []
        for request in requests:
            before, after = [take(request, c, name) for c in (old, caps)]
            stems.append((before, after))
            job, states, pcm = after
            assert before[0]["pcm"] == job["pcm"] and before[0]["phonemes"] == job["phonemes"]
            start, edge = [s["frame"]-job["pcm"]["startFrame"] for s in states[7:9]]
            assert edge-start == round(960000/bpm)
            if bpm == 200:
                assert before[2] == pcm
                continue
            a, b = pitches(before, name), pitches(after, name)
            goal = job["notes"][4]["midi"]
            assert abs(a[-2]-goal-interval) < .001 and abs(a[-1]-goal) < .001
            assert abs(b[0]-goal-interval) < .001 and abs(b[-1]-goal) < .001
            steps = [100*(p-q) for p, q in zip(b, b[1:])]
            assert min(steps) > -1e-6 and max(steps) < 4
            # The overlap level pass can reach back before the pitch ramp.
            # The first half of /e/ remains exact, and its pitch holds
            # through the first two thirds.
            mid = start+(edge-start)//2
            assert before[2][:2*mid] == pcm[:2*mid]
            assert max(abs(p-goal-interval) for p in b[:(edge-start)//6]) < .001
            assert max(map(abs, samples(pcm))) < 32767
            print(name, interval, bpm, job["voice"]["id"], round(max(steps), 3), flush=True)
            if bpm == 250:
                for i in (7, 8):
                    part = suffix(job, states[i], i)
                    reply = render(part, caps, PROFILES[name])
                    offset = states[i]["frame"]-job["pcm"]["startFrame"]
                    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                    assert reply["checkpoints"] == states[i:]
        if bpm == 250:
            takes = []
            for voices in zip(*stems, strict=True):
                plan = _mix_plan([(None, v[0]) for v in voices])
                takes.append(samples(_mix_pcm(plan, voices)))
            path = root/f"{name}-{interval}.wav"
            compare(path, takes)
            pair = read_stem(path)
            n = len(takes[0])
            assert abs(db(pair[:n])-db(pair[-n:])) < .001


if __name__ == "__main__":
    guards()
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    for interval in (7, 12):
        for bpm in (200, 201, 250, 320):
            (target/f"{interval}-{bpm}.ostf").write_bytes(descending(bpm, interval))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name, n) for n in (12, 7) for name in ("compact", "extended")]))
