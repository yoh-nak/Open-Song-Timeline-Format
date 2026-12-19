"""Short native /mɯ/ gates with a scoop and a descending pitch curve."""
from concurrent.futures import ProcessPoolExecutor
import cmath
import json
import math
from pathlib import Path
import sys

from check_nasal_core import (CORE, EXTENDED, ON, WIDE, compare, db, encode, line, previous,
                              pulse_positions, read_stem, run, samples, suffix)

SHORT = ["--short-close-support"]
LENGTHS = (20, 40, 60, 100, 200)


def score(ms, edit=False):
    data = json.loads(line("ɯ", 74))
    data["timeline"]["tempoChanges"][0]["bpm"] = 110
    ticks = ms*6//5  # 960 PPQ, 75 BPM at the final gate
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        note = clip["notes"][-1]
        perf = clip["vocalPerformances"][0]
        note["duration"] = perf["phonemeEvents"][-1]["duration"] = ticks
        offset = 100 if v else (-50 if edit else -100)
        perf["pitchCurves"].append(dict(
            id=note["id"]+".arrival", targetNoteId=note["id"], unit="cents", interpolation="linear",
            points=[dict(at=note["start"], value=offset), dict(at=note["start"]+ticks//2, value=0)]))
    return encode(data)


def take(source, dest, flags, reuse=None):
    reports = run(source, dest, WIDE+flags+SHORT, {"voice.lead": EXTENDED+flags+SHORT},
                  strict=True, mix=True, reuse=reuse)
    return [r["mode"] for r in reports]


def prepare(args):
    root, ms = args
    folder = root/str(ms)
    folder.mkdir()
    source = score(ms)
    (folder/"song.ostf").write_bytes(source)
    take(source, folder/"before", ON)
    take(source, folder/"after", CORE)
    print(ms, flush=True)


def edit_curve(root):
    source = score(100, True)
    modes = take(source, root/"edit", CORE, root/"100"/"after")
    print("edit", modes, flush=True)
    assert modes == ["partial", "reused"]
    take(source, root/"fresh", CORE)
    for v in (0, 1):
        assert previous(root/"edit", v) == previous(root/"fresh", v)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


def verify(root):
    for ms in LENGTHS:
        folder = root/str(ms)
        for v, profile in enumerate(("extended", "compact-unrounded")):
            jobs = [previous(folder/name, v) for name in ("before", "after")]
            old, new = [j for j, _, _ in jobs]
            assert all(old[k] == new[k] for k in ("notes", "pitchCurves", "pcm", "phonemes", "units"))
            start = new["notes"][-1]["startFrame"]
            assert new["phonemes"][-2]["endFrame"] == new["phonemes"][-1]["startFrame"] == start
            assert new["phonemes"][-1]["endFrame"] == start+ms*48
            offset = start-new["pcm"]["startFrame"]
            phases = []
            for job, pcm, points in jobs:
                assert points[-1]["frame"] == start
                part = suffix(job, points[-1], len(points)-1)
                phases.append(pulse_positions(part, pcm[2*offset:], profile))
            assert phases[0] == phases[1]
            # Each recorded phase includes the increment for its own frame.
            p = phases[1][:ms*48]
            assert len(p) == ms*48
            errors = []
            for k, (a, b) in enumerate(zip(p, p[1:]), 1):
                cents = 1200*math.log2(((b-a) % 1)*48000/440)-500
                target = (100 if v else -100)*max(0, 1-2*k/len(p))
                errors.append(abs(cents-target))
            assert max(errors) < .001
            a, b = [samples(pcm) for _, pcm, _ in jobs]
            assert len(a) == len(b) == offset+ms*48+480 and a[:offset] == b[:offset]
            assert (a == b) == (ms <= 24)
            change = db(b[offset:offset+480])-db(a[offset:offset+480])
            # Project onto the curved glottal phase instead of a fixed D5 sinusoid.
            basis = [cmath.exp(-1j*math.tau*t) for t in p[:480]]
            amps = [abs(sum(y*z for y, z in zip(x[offset:offset+480], basis, strict=True)))
                    for x in (a, b)]
            gain = 20*math.log10(amps[1]/amps[0])
            print(ms, profile, round(change, 3), round(gain, 3), max(errors), flush=True)
            assert abs(change) < .8
            if ms > 24:
                assert .5 < gain < 4.5
                path = folder/f"{profile}.wav"
                compare(path, (a, b))
                pair = read_stem(path)
                assert abs(db(pair[:len(a)])-db(pair[-len(b):])) < .001


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, ms) for ms in LENGTHS]))
    edit_curve(root)
    verify(root)
