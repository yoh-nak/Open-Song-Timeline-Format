"""Short contiguous vowels around 40 ms under a 120 to 125 BPM tempo change."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_direct_short_fall import (COMPACT, EXTENDED, PROFILES, capabilities, compare,
                                     db, descending, encode, pitches, read_stem, render,
                                     samples, suffix, take)
from negotiate import _mix_pcm, _mix_plan, _project_score


def quick(ticks, interval):
    data = json.loads(descending(125, abs(interval)))
    for track in data["tracks"]:
        clip = track["clips"][0]
        notes = clip["notes"]
        if interval > 0:
            base = notes[3]["pitch"]
            notes[3]["pitch"] -= interval
            for note in notes[4:]:
                note["pitch"] = base
        # Keep the last /a/ fixed. Give /i/ the time saved on /e/ and /o/.
        for i in range(3, 6):
            begin = 960+(i-3)*ticks
            for gate in (notes[i], clip["vocalPerformances"][0]["phonemeEvents"][i+4]):
                gate.update(start=begin, duration=ticks if i < 5 else 1920-begin)
    return encode(data)


CASES = ((80, -12), (84, 7), (50, -7), (100, 12), (120, -12), (125, -12))


def check(args):
    root, name = args
    caps = capabilities((COMPACT if name == "compact" else EXTENDED)+["--phrase-v3"])
    old = dict(caps)
    assert old.pop("quickVowelSlide")
    old["engineId"] = old["engineId"].replace("-shortslide2", "-shortslide")
    assert old["engineId"] != caps["engineId"]
    for ticks, interval in CASES:
        source = (root/f"{ticks}.ostf").read_bytes()
        requests, _ = _project_score(source, (), None, False)
        stems = []
        for request in requests:
            before, after = [take(request, c, name) for c in (old, caps)]
            stems.append((before, after))
            job, states, pcm = after
            assert before[0]["pcm"] == job["pcm"] and before[0]["phonemes"] == job["phonemes"]
            start, edge, end = [s["frame"]-job["pcm"]["startFrame"] for s in states[7:10]]
            assert edge-start == end-edge == ticks*24
            if ticks == 125:
                assert before[2] == pcm
                continue
            a, b = pitches(before, name), pitches(after, name)
            target = job["notes"][4]["midi"]
            direction = 1 if interval > 0 else -1
            steps = [100*(q-p)*direction for p, q in zip(b, b[1:])]
            peak = max(abs(p-q)*100 for p, q in zip(a, a[1:]))
            assert min(steps) > -1e-6 and max(steps) < min(5, peak)
            assert abs(b[-1]-target) < .001
            assert max(abs(p-target+interval) for p in b[:ticks*4]) < .001
            mid = (start+edge)//2
            assert before[2][:2*mid] == pcm[:2*mid]
            assert max(map(abs, samples(pcm))) < 32767
            print(name, ticks/2, interval, job["voice"]["id"], round(peak, 3), round(max(steps), 3), flush=True)
            if ticks in (80, 84):
                for i in (7, 8):
                    part = suffix(job, states[i], i)
                    reply = render(part, caps, PROFILES[name])
                    offset = states[i]["frame"]-job["pcm"]["startFrame"]
                    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                    assert reply["checkpoints"] == states[i:]
        if ticks in (80, 84):
            mixes = []
            for voices in zip(*stems, strict=True):
                plan = _mix_plan([(None, item[0]) for item in voices])
                mixes.append(samples(_mix_pcm(plan, voices)))
            path = root/f"{name}-{ticks}.wav"
            compare(path, mixes)
            pair = read_stem(path)
            n = len(mixes[0])
            assert abs(db(pair[:n])-db(pair[-n:])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    for ticks, interval in CASES:
        (target/f"{ticks}.ostf").write_bytes(quick(ticks, interval))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name) for name in ("compact", "extended")]))
