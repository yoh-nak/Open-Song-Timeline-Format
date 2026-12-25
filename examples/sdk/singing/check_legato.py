"""Render and measure a sustained vowel across explicit multi-note alignments."""
import json
import math
from pathlib import Path
import sys

from check_air import write_audio
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render


def source_bytes():
    score = json.loads(Path(__file__).with_name("voices.ostf").read_bytes())
    links = score["lyrics"]["alignments"]
    lead = [a for a in links if a["voiceId"] == "v.lead"]
    for start, stop in [(0, 4), (4, 8)]:
        lead[start]["noteIds"] = [a["noteIds"][0] for a in lead[start:stop]]
        for a in lead[start+1:stop]:
            links.remove(a)
    # A 1/8-quarter rest inside the second alignment must still separate notes.
    score["tracks"][0]["clips"][0]["notes"][5]["duration"] = 840
    raw = json.dumps(score, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def rms(samples):
    return math.sqrt(sum(x*x for x in samples) / len(samples))


def pitch(pcm, center):
    # Estimate the period from waveform similarity around the D4–A4 range.
    x = pcm[center-192:center+192]
    def error(lag):
        return sum((a-b)**2 for a, b in zip(x, x[lag:])) / (len(x)-lag)
    k = min(range(50, 88), key=error)
    a, b, c = map(error, (k-1, k, k+1))
    return 69 + 12 * math.log2(24000 / (k + .5*(a-c)/(a-2*b+c)) / 440)


def check(directory=None):
    raw = source_bytes()
    plan = _plan(raw, ["lead"])
    rows = plan["events"]
    assert [i for i,r in enumerate(rows) if r.get("joinPrevious")] == [1, 2, 3, 5, 7]
    stress = json.loads(raw)
    for i, note in enumerate(stress["tracks"][0]["clips"][0]["notes"][:4]):
        note.update(start=i*39, duration=39, pitch=(36, 84)[i % 2])
    short = _plan(json.dumps(stress).encode(), ["lead"])
    for singer in ("warm", "bright"):
        cast = {"lead": singer}
        extreme = _render(short, cast)
        assert max(map(abs, extreme)) <= 30000 and not any(extreme[2438:60000])
        for row in short["events"][1:4]:
            t = row["start"]
            assert rms(extreme[t-72:t+72]) > 1000
        pcm = _render(plan, cast)
        assert len(pcm) == 120000 and pcm == _render(plan, cast)
        assert not any(pcm[rows[5]["end"]:rows[6]["start"]])
        assert pcm[59999] == pcm[60000] == 0
        separate = dict(plan, events=[dict(r, joinPrevious=False) for r in rows])
        before = _render(separate, cast)
        for i in (1, 2, 3, 5, 7):
            t = rows[i]["start"]
            old, new = [rms(data[t-72:t+72]) for data in (before, pcm)]
            path = [pitch(pcm, t+d) for d in (-960, -360, 0, 360, 960)]
            print(singer, i, round(old), round(new), [round(x, 2) for x in path])
            assert new > 5*old and new > 1000
            left, right = rows[i-1]["pitch"], rows[i]["pitch"]
            assert abs(path[0]-left) < .1 and abs(path[-1]-right) < .1
            assert abs(path[2]-(left+right)/2) < .25
            assert all((b-a)*(right-left) >= 0 for a,b in zip(path,path[1:]))
        # Equal-pitch subdivision must sound exactly like one long vowel.
        a, b = rows[-2:]
        merged = dict(a, end=b["end"])
        assert pcm == _render(dict(plan, events=rows[:-2]+[merged]), cast)
        if directory:
            directory.mkdir(parents=True, exist_ok=True)
            (directory/"legato.ostf").write_bytes(raw)
            write_audio(directory/(singer+"-before.wav"), before)
            write_audio(directory/(singer+".wav"), pcm)


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
