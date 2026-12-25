"""Check isolated /s/ and /h/ attacks and optionally save matched-level PCM."""
import json
import math
from pathlib import Path
import sys
import wave
from array import array

from ostf_sdk._singing import _plan, _render
from ostf_sdk import validate_core_vocal_references


def score_bytes():
    doc = json.loads(Path(__file__).with_name("voices.ostf").read_bytes())
    for i, unit in enumerate(doc["lyrics"]["units"]):
        c, v = "sh"[i % 2], "aeoi"[i // 2]
        unit.update(text=c + v, pronunciation=c + v,
                    phonetics=[dict(alphabet="ipa", language="en", symbols=[c, v])])
    for note in doc["tracks"][0]["clips"][0]["notes"]:
        note["pitch"] = 62
    source = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(source, len(source))
    return source


def roughness(samples):
    # Mean squared first difference relative to signal energy.
    return sum((b-a)**2 for a, b in zip(samples, samples[1:])) / sum(x*x for x in samples)


def write_audio(path, pcm):
    rms = math.sqrt(sum(x*x for x in pcm) / len(pcm))
    output = array("h", (round(x * 3000 / rms) for x in pcm))
    if sys.byteorder != "little":
        output.byteswap()
    with wave.open(str(path), "wb") as wav:
        wav.setparams((1, 2, 24000, len(output), "NONE", "NONE"))
        wav.writeframes(output.tobytes())


def check(directory=None):
    source = score_bytes()
    plan = _plan(source, ["lead"])
    assert len(plan["events"]) == 8 and plan["frames"] == 120000
    for singer in ("warm", "bright"):
        cast = {"lead": singer}
        pcm = _render(plan, cast)
        assert pcm == _render(plan, cast) and max(map(abs, pcm)) <= 30000
        ratios = []
        for row in plan["events"]:
            start = row["start"]
            attack = pcm[start+240:start+1000]
            ratios.append(roughness(attack))
            assert pcm[start] == pcm[row["end"]-1] == 0
            assert max(map(abs, attack)) > 1000
        print(singer, [round(v, 3) for v in ratios])
        assert min(ratios[::2]) > 2.7 and max(ratios[1::2]) < 1.
        for size in (600, 2400, 15000):
            event = dict(plan["events"][0], start=0, end=size)
            def render(c, v):
                single = dict(plan, frames=size, events=[dict(event, phones=[c, v])])
                return _render(single, cast)
            s, h = render("s", "a"), render("h", "a")
            onset = min(size // 3, 1680)
            assert s[:onset] != h[:onset] and s[onset:] == h[onset:]
            assert h[:onset//2] != render("h", "i")[:onset//2]
        if directory:
            directory.mkdir(exist_ok=True, parents=True)
            (directory/"air.ostf").write_bytes(source)
            write_audio(directory/(singer+".wav"), pcm)


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
