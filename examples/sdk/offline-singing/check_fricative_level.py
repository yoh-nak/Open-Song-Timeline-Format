"""Separate lead-in duration from phrase dynamics in high /si/ and /ɕi/."""
import base64
from copy import deepcopy
from pathlib import Path
import sys
import tempfile

from check_breath_variation import VARIED
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_s_resonance import measure
from check_shi_entry import song
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def probes(job, profile, old):
    rows = []
    for symbol in ("ɕ", "s"):
        for gap in (0, 1800, 3600):
            for midi in (69, 80, 82):
                pairs = []
                for width in (1200, 3000):
                    part = deepcopy(job)
                    prev, lead, vowel = part["phonemes"][2:5]
                    cut = vowel["startFrame"]
                    start = cut-width
                    origin = start-gap-4800
                    prev.update(startFrame=origin, endFrame=start-gap)
                    lead.update(symbol=symbol, startFrame=start)
                    vowel.update(endFrame=cut+14400)
                    part["notes"][2].update(midi=midi, endFrame=cut+14400)
                    part.update(phonemes=[prev, lead, vowel], pitchCurves=[],
                                pcm=dict(job["pcm"], startFrame=origin, frameCount=cut+14400-origin))
                    x, y = [samples(base64.b64decode(render(part, caps, profile)["audio"]))
                            for caps in (old, job["capabilities"])]
                    t = cut-origin
                    assert x[:t] == y[:t] and x[t+3600:] == y[t+3600:]
                    if midi == 69:
                        assert x == y
                    a, b = [db(z, t+480, 480)-db(z, t+4800, 1920) for z in (x, y)]
                    assert abs(b-a) < 1.51
                    pairs.append((a, b))
                before, after = [abs(a-b) for a, b in zip(*pairs)]
                if gap and midi > 69:
                    assert after < before and after < .35
                rows.append(dict(symbol=symbol, gapFrames=gap, midi=midi, beforeDb=before, afterDb=after))
    return rows


def check(root):
    data = song()
    (root / "shi-si.ostf").write_bytes(data)
    results = {}
    base = VARIED+["--long-breath", "--close-support", "--fricative-sh", "--fricative-level"]
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = [name if token == "extended" else token for token in base]

        def save(label, source=data, prior=None):
            return run(source, root / label, base, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        caps = job["capabilities"]
        old = dict(caps)
        assert old.pop("fricativeLevel")
        old["engineId"] = old["engineId"].replace("-friclevel/", "/")
        prior = render(job, old, profile)
        x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
        assert prior["checkpoints"] == states
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        row = results[name] = dict(bends=[])
        last_end = 0
        for i, curve in enumerate(job["pitchCurves"], 1):
            first, last = curve["points"]
            t = first["frame"]-origin
            assert states[2*i]["frame"] == first["frame"]
            assert x[last_end:t] == y[last_end:t]
            last_end = t+3600
            midi = job["notes"][i]["midi"]
            a, b = [measure(z, t, midi, last["value"], last["frame"]-first["frame"]) for z in (x, y)]
            print(name, i, a, b, flush=True)
            assert abs(b["bendOffsetCents"]) <= 5 and a["boundaryStep"] == b["boundaryStep"]
            row["bends"].append(dict(before=a, after=b))
        assert x[last_end:] == y[last_end:]
        first, second = row["bends"][:2]
        assert abs(first["after"]["attackDb"]-second["after"]["attackDb"]) < abs(
            first["before"]["attackDb"]-second["before"]["attackDb"])
        row["probes"] = probes(job, profile, old)
        for i in (2, 6, 8):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        edited = song(-50)
        modes = save(name+"-partial", edited, name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
