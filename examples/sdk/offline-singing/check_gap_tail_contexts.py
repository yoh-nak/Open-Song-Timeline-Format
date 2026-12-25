"""Exercise gap-tail shaping on additional pitches, rests and following phones."""
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_gap_tail import SINGERS, render, rms, source
from ostf_sdk import validate_core_vocal_references

CASES = [(key, vowel, pickup, gap) for gap in (12, 48, 68, 96)
         for key, vowel, pickup in [(71, "i", "m"), (73, "e", "n"), (75, "o", "")]]


def score():
    doc = json.loads(source([(k,v) for k,v,_,_ in CASES]))
    clip = doc["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    units = doc["lyrics"]["units"]
    kept = []
    for i, (_, _, consonant, gap) in enumerate(CASES):
        vowel, onset, following = events[3*i:3*i+3]
        start = vowel["start"] + vowel["duration"] + gap
        clip["notes"][2*i]["duration"] = vowel["duration"]
        part = units[2*i+1]
        part["text"] = part["pronunciation"] = consonant+"a"
        part["phonetics"][0]["symbols"] = list(part["text"])
        kept.append(vowel)
        if consonant:
            onset.update(symbol=consonant, start=start, duration=following["start"]-start)
            kept.append(onset)
        else:
            length = following["start"]+following["duration"]-start
            following.update(start=start, duration=length)
            clip["notes"][2*i+1].update(start=start, duration=length)
        kept.append(following)
    perf["phonemeEvents"] = kept
    doc["lyrics"]["phrases"][0]["text"] = " ".join(u["text"] for u in units)
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def check(root):
    raw = score()
    root.mkdir(exist_ok=True, parents=True)
    (root/"contexts.ostf").write_bytes(raw)
    flags = ["--nasal-m", "--nasal-n", "--gap-vowel-balance"]
    all_rows = []
    for singer in SINGERS:
        a = render(raw, root/(singer+"-before"), singer, flags)
        b = render(raw, root/(singer+"-after"), singer, flags+["--gap-tail-shape"])
        rows = []
        previous = 0
        for i, (_, _, _, gap) in enumerate(CASES):
            edge = 38400*i+20000
            assert a[previous:edge-480] == b[previous:edge-480]
            assert a[edge-1] == b[edge-1] == 0
            assert not any(b[edge:edge+gap*25])
            assert any(b[edge+gap*25:edge+gap*25+480])
            x,y = a[edge-480:edge], b[edge-480:edge]
            if gap*25 >= 1920:
                assert x == y
            assert abs(20*math.log10(rms(x)/rms(y))) < .001
            rows.append([20*math.log10(rms(w[240:])/rms(w[:240])) for w in (x,y)])
            previous = edge
        assert a[previous:] == b[previous:]
        all_rows.append(rows)
    diffs = [[abs(v-w) for v,w in zip(x,y,strict=True)] for x,y in zip(*all_rows,strict=True)]
    for case, pair in zip(CASES, diffs, strict=True):
        print(case, [round(v,4) for v in pair])
    (root/"diffs.json").write_text(json.dumps(diffs),"utf8")
    assert all(y <= x + .001 for x,y in diffs)
    for offset in range(3):
        assert any(y < x - .01 for x,y in diffs[offset::3])


if __name__ == "__main__":
    if len(sys.argv) == 2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
