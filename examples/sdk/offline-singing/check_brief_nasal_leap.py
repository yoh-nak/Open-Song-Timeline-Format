"""Shorten the pre-note nasal without moving the receiving vowel."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_nasal_leap import (COMPACT, CORE, EXTENDED, PROFILES, SHORT, capabilities, compare, db,
                              encode, previous, read_stem, render, run, samples, score, trajectory)

GATES = (5, 10, 15, 18, 24, 30)


def brief(ms, edit=False):
    data = json.loads(score(1460, edit))
    # 250 BPM at 960 PPQ gives 12 frames per tick. Keep the whole
    # 30 ms test region at this tempo and vary only the phoneme boundary.
    data["timeline"]["tempoChanges"][2].update(at=2760, bpm=250)
    for track in data["tracks"]:
        perf = track["clips"][0]["vocalPerformances"][0]
        left, nasal, vowel = perf["phonemeEvents"][-3:]
        nasal["duration"] = ms*4
        nasal["start"] = vowel["start"]-nasal["duration"]
        left["duration"] = nasal["start"]-left["start"]
        perf["pitchCurves"][-1]["points"][-1]["at"] = nasal["start"]
    return encode(data)


def generate(root):
    root.mkdir(parents=True)
    compact = COMPACT+CORE+SHORT
    extended = EXTENDED+CORE+SHORT
    policy = encode(dict(format="ipa-map/1", engines={
        capabilities(compact)["engineId"]: [{"language": "ja", "from": "ɯ", "to": "u"}]}))
    (root/"policy.json").write_bytes(policy)
    for name in [*map(str, GATES), "edit", "fresh"]:
        changed = name in ("edit", "fresh")
        source = brief(10 if changed else int(name), changed)
        (root/f"{name}.ostf").write_bytes(source)
        reports = run(source, root/name, compact, {"voice.lead": extended}, strict=True, mix=True,
                      ipa_map=policy, reuse=root/"10" if name == "edit" else None)
        modes = [r["mode"] for r in reports]
        print(name, modes, flush=True)
        assert modes == (["partial", "reused"] if name == "edit" else ["full", "full"])
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    for v in (0, 1):
        assert previous(root/"edit", v) == previous(root/"fresh", v)


def verify(root):
    vowel_at = set()
    for ms in GATES:
        for v, profile in enumerate(("extended", "compact")):
            job, pcm, points = previous(root/str(ms), v)
            vowel_at.add(points[-1]["frame"])
            assert points[-1]["frame"]-points[-2]["frame"] == ms*48
            assert job["phonemes"][-1]["symbol"] == ("u" if v else "ɯ")
            old = deepcopy(job)
            caps = old["capabilities"]
            caps.pop("fullShortNasalSlide")
            caps.pop("briefNasalLevel")
            caps.pop("nasalCycleLevel")
            caps["engineId"] = caps["engineId"].replace("-nasalcurve5-", "-nasalcurve3-")
            result = render(old, caps, PROFILES[profile])
            raw = base64.b64decode(result["audio"])
            if ms >= 18:
                assert raw == pcm
                continue
            before = trajectory(old, raw, result["checkpoints"], profile, ms*48)
            after = trajectory(job, pcm, points, profile, ms*48)
            sign = -1 if v else 1
            assert all(0 <= sign*(b-a) < 10 for a, b in zip(after[1:], after[2:]))
            # The tempo change splits the 40-cent departure. Its last
            # tick spans 12 frames, so one sample of pitch movement remains.
            step = 40/((320-ms*4)*12)
            assert abs(after[1]-after[0]-sign*step) < .0001
            assert abs(after[1]-(7460 if v else 5840)) < .0001
            assert abs(after[-1]-(6000 if v else 7300)) < .0001
            assert abs(after[-2]-after[-1]) < .08
            assert abs(before[0]-before[1]) > 200
            print(ms, profile, "onset cents", *(round(abs(p[0]-p[1]), 4) for p in (before, after)),
                  flush=True)
            a, b = samples(raw), samples(pcm)
            assert len(a) == len(b)
            target = root/f"{ms}-{profile}.wav"
            compare(target, (a, b))
            pair = read_stem(target)
            assert abs(db(pair[:len(a)])-db(pair[-len(b):])) < .001
            # Isolate level shaping from the change to pitch.
            plain = dict(job["capabilities"], briefNasalLevel=False)
            reply = render(dict(job, capabilities=plain), plain, PROFILES[profile])
            x = samples(base64.b64decode(reply["audio"]))
            start = points[-2]["frame"]-job["pcm"]["startFrame"]
            mid, end = start+ms*24, start+ms*48
            assert x[:start+1] == b[:start+1] and x[end-1:] == b[end-1:]
            if v:
                changes = [db(y[mid:end])-db(y[start:mid]) for y in (x, b)]
                print(ms, "half-gate dB", *(round(d, 3) for d in changes), flush=True)
                assert 0 < changes[1] < changes[0]-.8
            else:
                assert x == b
    assert len(vowel_at) == 1


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    verify(root)
