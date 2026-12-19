"""Compare the release of /m/ into high native and explicitly mapped vowels."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

from check_close_tail import component
from check_unrounded_tail import (COMPACT, EXTENDED, ON, WIDE, capabilities, compare, db,
                                  encode, line, previous, pulse_positions, read_stem, run,
                                  samples, suffix)

CORE = ON+["--nasal-core"]


def prepare(args):
    root, midi, fallback = args
    folder = root/str(midi)
    source = line("ɯ", midi)
    lower = COMPACT if fallback else WIDE
    for name, flags in (("before", ON), ("after", CORE)):
        policy = None
        if fallback:
            policy = encode(dict(format="ipa-map/1", engines={
                capabilities(lower+flags)["engineId"]: [{"language": "ja", "from": "ɯ", "to": "u"}]}))
        dest = folder/(name+"-mapped" if fallback else name)
        run(source, dest, lower+flags, {"voice.lead": EXTENDED+flags},
            strict=True, mix=True, ipa_map=policy, reuse=folder/name if fallback else None)
        if fallback:
            assert previous(dest, 0) == previous(folder/name, 0)
    return midi


def verify(root):
    for midi in (69, 74):
        folder = root/str(midi)
        for profile, v, tag in (("extended", 0, ""), ("compact-unrounded", 1, ""),
                                ("compact", 1, "-mapped")):
            jobs = [previous(folder/(label+tag), v) for label in ("before", "after")]
            old, new = [j for j, _, _ in jobs]
            assert all(old[k] == new[k] for k in ("units", "notes", "pitchCurves", "phonemes", "pcm"))
            assert [p["symbol"] for p in new["phonemes"][-2:]] == ["m", "u" if tag else "ɯ"]
            assert new["capabilities"]["range"]["stateFormat"].endswith("+nasal-core/1")
            start = new["phonemes"][-1]["startFrame"]-new["pcm"]["startFrame"]
            phases = []
            for job, pcm, points in jobs:
                part = suffix(job, points[-1], len(points)-1)
                phases.append(pulse_positions(part, pcm[2*start:], profile))
            assert phases[0] == phases[1]
            a, b = [samples(pcm) for _, pcm, _ in jobs]
            assert a[:start] == b[:start] and len(a) == len(b)
            if midi == 69:
                assert a == b
                continue
            hz = 440*2**((midi-69)/12)
            for delta in (-480, 0, 480, 1440):
                chunks = [x[start+delta:start+delta+480] for x in (a, b)]
                f0 = [component(x, hz) for x in chunks]
                level = [db(x) for x in chunks]
                print(profile, delta//48, *(round(x, 2) for x in f0+level), flush=True)
                if delta in (0, 480):
                    assert 1 < f0[1]-f0[0] < 6 and 0 < level[1]-level[0] < 2.5
                else:
                    assert abs(level[1]-level[0]) < .5
            path = root/f"{profile}.wav"
            compare(path, (a, b))
            pair = read_stem(path)
            assert abs(db(pair[:len(a)])-db(pair[-len(b):])) < .001
    for label in ("before", "after"):
        contrast = []
        for tag in ("", "-mapped"):
            job, pcm, _ = previous(root/"74"/(label+tag), 1)
            start = job["phonemes"][-1]["startFrame"]-job["pcm"]["startFrame"]
            hz = 440*2**((job["notes"][-1]["midi"]-69)/12)
            x = samples(pcm)[start:start+960]
            contrast.append(component(x, 3*hz)-component(x, 2*hz))
        print(label, "H3/H2", *[round(x, 2) for x in contrast])
        assert contrast[0]-contrast[1] > 6


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        for fallback in (False, True):
            list(pool.map(prepare, [(root, midi, fallback) for midi in (69, 74)]))
    verify(root)
