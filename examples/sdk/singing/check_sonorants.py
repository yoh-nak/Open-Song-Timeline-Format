"""Measure voiced consonants in isolated notes and a repeated-pitch lead."""
import json
import math
from pathlib import Path
import sys

from check_air import write_audio
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render


def score_bytes():
    doc = json.loads(Path(__file__).with_name("voices.ostf").read_bytes())
    for unit, text in zip(doc["lyrics"]["units"], "ma na la mi ni li mo no".split()):
        unit.update(text=text, pronunciation=text,
                    phonetics=[dict(alphabet="ipa", language="es", symbols=list(text))])
    for note in doc["tracks"][0]["clips"][0]["notes"]:
        note["pitch"] = 62
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def distance(a, b):
    # Unit-energy distance removes a pure difference in level.
    def normalized(x):
        energy = math.sqrt(sum(v*v for v in x))
        return [v/energy for v in x]
    return math.sqrt(sum((u-v)**2 for u,v in zip(normalized(a), normalized(b))))


def check(directory=None):
    raw = score_bytes()
    plan = _plan(raw, ["lead"])
    assert not any(e["warning"] for e in plan["events"])
    for singer in ("warm", "bright"):
        cast = {"lead": singer}
        pcm = _render(plan, cast)
        assert pcm == _render(plan, cast)
        for pitch in (48, 62, 76):
            distances = []
            for vowel in ("a", "i", "o"):
                def single(c, length=6000):
                    row = dict(plan["events"][0], pitch=pitch, phones=[c,vowel], end=length)
                    return _render(dict(plan, frames=length, events=[row]), cast)
                outputs = [single(c) for c in "mnl"]
                assert len({x[1680:].tobytes() for x in outputs}) == 1
                for x,y in [(0,1),(0,2),(1,2)]:
                    distances.append(distance(outputs[x][200:480],outputs[y][200:480]))
                for c, data in zip("mnl",outputs):
                    short = single(c,600)
                    assert short[0] == short[-1] == 0 and max(map(abs,short)) <= 30000
                    assert abs(data[1680]-data[1679]) <= max(abs(data[j]-data[j-1])
                                                             for j in range(1681,2300)) + 2
            print(singer, pitch, round(min(distances),4),round(max(distances),4))
            assert min(distances) > .01
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            (directory/"syllables.ostf").write_bytes(raw)
            write_audio(directory/(singer+".wav"),pcm)
    print("PASS isolated onsets, unchanged vowels, short notes, PCM replay")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
