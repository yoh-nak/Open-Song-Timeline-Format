"""Compare a held vowel with and without a longer companion stem."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_breath_fade import BASE, PROFILES, db, encode, matched, previous, render, samples, suffix, transpose
from check_phrase_v6 import COMPACT, EXTENDED, read_stem
from negotiate import run


def prepare(args):
    root, label = args
    data = json.loads(transpose(0))
    clip = data["tracks"][1]["clips"][0]
    clip["notes"][-1]["duration"] = clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] = 864
    if label in ("partial", "fresh"):
        clip["notes"][-1]["pitch"] += 1
    source = encode(data)
    (root/f"{label}.ostf").write_bytes(source)
    prior = root/"normal" if label == "partial" else None
    lead, lower = (COMPACT, EXTENDED) if label.startswith("swap") else (EXTENDED, COMPACT)
    flags = BASE+["--breath-fade"]
    reports = run(source, root/label, lower+flags, routes={"voice.lead": lead+flags},
                  strict=True, mix=True, reuse=prior, voice_ends=not label.endswith("-common"))
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    assert modes == (["reused", "partial"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        for pair in (("normal", "swap"), ("partial", "fresh"), ("normal-common", "swap-common")):
            list(pool.map(prepare, [(root, label) for label in pair]))


def measure(args):
    root, label, name = args
    a, b = root/(label+"-common"), root/label
    assert a.with_suffix(".ostf").read_bytes() == b.with_suffix(".ostf").read_bytes()
    assert previous(a, 0) == previous(b, 0)
    lead = samples(previous(b, 0)[1])
    old, raw, points = previous(a, 1)
    job, pcm, states = previous(b, 1)
    assert not job["unsupported"] and old["phonemes"] == job["phonemes"] and points == states
    assert job["pcm"]["startFrame"] == old["pcm"]["startFrame"] == 24923
    n = job["pcm"]["frameCount"]
    x, y = samples(raw), samples(pcm)
    assert n == 355449 and len(y) == n+480 and len(x) == len(lead) == 360292
    assert x[:n-240] == y[:n-240] and not any(x[n:]) and any(y[n:]) and y[-1] == 0
    padded = y+(0,)*(len(x)-len(y))
    mixes = []
    for folder, lower in ((a, x), (b, padded)):
        mix = read_stem(folder/"mix.wav")
        assert len(mix) == len(lead)
        assert all(m == (p+q)//2 for m, p, q in zip(mix, lead, lower, strict=True))
        mixes.append(mix)
    matched(root/f"{label}-ab.wav", mixes)
    matched(root/f"{name}-ab.wav", [list(x), list(padded)])
    # Vowel substitutions below are renderer probes with a fixed incoming
    # checkpoint, not additional lyrics or language coverage.
    rows = []
    for symbol in "aiueo":
        pair = []
        for request, reference in ((old, raw), (job, pcm)):
            part = deepcopy(suffix(request, states[-1], 35))
            part["phonemes"][0]["symbol"] = symbol
            result = render(part, request["capabilities"], PROFILES[name])
            audio = base64.b64decode(result["audio"])
            if symbol == "o":
                assert audio == reference[2*(states[-1]["frame"]-24923):]
            pair.append(samples(audio))
        left, right = pair
        gate = len(right)-480
        assert left[:gate-240] == right[:gate-240] and not any(left[gate:])
        assert right[-1] == 0 and any(right[gate:]) and max(map(abs, right)) < 32767
        rows.append(dict(singer=name, vowel=symbol, commonDbfs=db(left[gate-240:gate]),
                         separateDbfs=db(right[gate-240:gate]), tailDbfs=db(right[gate:])))
    print(name, rows, flush=True)
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"normal/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(measure, [(root, "normal", "compact"), (root, "swap", "extended")]))
    (root/"endings.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
