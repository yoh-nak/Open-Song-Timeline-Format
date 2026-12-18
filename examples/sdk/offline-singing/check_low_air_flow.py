"""Compare low-register excitation across a real /pi/ edit in a duet."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys

from blind_phrase import encode, take
from check_brief_entry import sing
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_vowel_context import score
from continuous import PROFILES, render
from reuse import previous

TRIAL = "--low-air-flow"


def phrase(vowel):
    data = json.loads(score(vowel))
    data["tracks"][1]["clips"][0]["notes"][14]["pitch"] = 55
    return encode(data)


def prepare(root):
    for vowel in "ai":
        (root / f"p{vowel}.ostf").write_bytes(phrase(vowel))
    for mode, enabled, v, prior in (("base", False, "i", None),
                                     ("edit", True, "a", None),
                                     ("fresh", True, "i", None),
                                     ("partial", True, "i", root / "edit")):
        sing(phrase(v), root / mode, "extended", enabled, prior, trial=TRIAL)
        print(mode, flush=True)


def verify(root):
    results = {}
    for i in (0, 1):
        job, pcm, states = previous(root / "fresh", i)
        old, raw, _ = previous(root / "base", i)
        assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        assert (job, pcm, states) == previous(root / "partial", i)
        report = json.loads((root / "partial" / f"{i}.report.json").read_bytes())
        assert report["mode"] == "partial" and report["verifiedOverlapFrames"] == 4800
        if not i:
            assert pcm == raw
            continue
        origin = job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        assert x[:153600-origin] == y[:153600-origin] and x[187800-origin:] == y[187800-origin:]
        for k in (22, 24):
            phone = job["phonemes"][k]
            note = next(n for n in job["notes"] if n["id"] == phone["resolvedNoteId"])
            period = round(48000/(440*2**((note["midi"]-69)/12)))
            edge = phone["startFrame"]-origin
            length = phone["endFrame"]-phone["startFrame"]
            levels = [[db(z, edge+j*period, period) for j in range(-1, 4)] for z in (x, y)]
            delta = [b-a for a, b in zip(*levels)]
            assert .15 < delta[1] < .5 and abs(delta[2]) < .5
            assert max(map(abs, delta[3:])) < .05
            assert abs(db(x, edge, length)-db(y, edge, length)) < .05
            results[phone["symbol"]] = dict(period=period, levels=levels, delta=delta)
        # The tract and power follower retain the changed excitation.
        # Check continuation through both the changed vowel and following tap.
        for k in (24, 25):
            req = suffix(job, states[k], k)
            reply = render(req, job["capabilities"], PROFILES["compact-wide"])
            assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-origin):]
            assert reply["checkpoints"] == states[k:]
        for guard in ("curve", "namespace", "high"):
            req = deepcopy(suffix(job, states[24], 24))
            vowel = req["phonemes"][0]
            if guard == "curve":
                req["pitchCurves"].append(dict(req["pitchCurves"][0], targetNoteId=vowel["resolvedNoteId"],
                                              points=[dict(frame=vowel["startFrame"], value=10)]))
            elif guard == "namespace":
                vowel["namespace"] = "private"
            else:
                next(n for n in req["notes"] if n["id"] == vowel["resolvedNoteId"])["midi"] = 69
            pair = [render(req, dict(job["capabilities"], lowAirFlow=flag), PROFILES["compact-wide"])
                    for flag in (False, True)]
            assert pair[0]["audio"] == pair[1]["audio"]
            assert pair[0]["checkpoints"] == pair[1]["checkpoints"]
    assert (root / "fresh/mix.wav").read_bytes() == (root / "partial/mix.wav").read_bytes()
    for part in ("lower", "duet"):
        compare(root / f"{part}.wav", [take(root / m, part) for m in ("base", "fresh")])
    (root / "levels.json").write_bytes(encode(results))


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=False)
    prepare(dest)
    verify(dest)
