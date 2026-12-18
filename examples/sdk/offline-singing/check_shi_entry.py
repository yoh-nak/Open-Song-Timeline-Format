"""Compare paired Japanese /ɕi/ and Spanish /si/ with identical lead bends."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_breath_variation import VARIED
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_s_resonance import bent, measure
from check_sibilant import band_share
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def song(step=0):
    score = json.loads(bent())
    lyrics = score["lyrics"]
    score["song"]["title"] = lyrics["phrases"][0]["text"] = "あ し sí sí し"
    for i in (1, 4):
        unit = lyrics["units"][i]
        unit.update(text="し", pronunciation="シ")
        unit["phonetics"][0].update(language="ja", symbols=["ɕ", "i"])
        for track in score["tracks"]:
            perf = track["clips"][0]["vocalPerformances"][0]
            perf["phonemeEvents"][2*i-1]["symbol"] = "ɕ"
    lead = score["tracks"][0]["clips"][0]
    for i, curve in enumerate(lead["vocalPerformances"][0]["pitchCurves"], 1):
        lead["notes"][i]["pitch"] = 80 if i <= 2 else 82
        curve["points"][-1]["value"] = (100 if i <= 2 else -100)+(step if i == 4 else 0)
    return encode(score)


def fixed(job, profile, old):
    rows = []
    for midi in (69, 76, 78, 79, 80, 81, 82, 85):
        part = deepcopy(job)
        left, right = part["phonemes"][3:5]
        cut = right["startFrame"]
        left.update(startFrame=cut-2400)
        right.update(endFrame=cut+14400)
        part["notes"][2].update(midi=midi, endFrame=cut+14400)
        part.update(phonemes=[left, right], pitchCurves=[],
                    pcm=dict(job["pcm"], startFrame=cut-2400, frameCount=16800))

        def audio(symbol, caps):
            left["symbol"] = symbol
            return samples(base64.b64decode(render(part, caps, profile)["audio"]))

        x = audio("ɕ", old)
        y = audio("ɕ", job["capabilities"])
        z = audio("s", job["capabilities"])
        assert x[:2400] == y[:2400] and z == audio("s", old)
        a, b, ref = [db(v, 2880, 480)-db(v, 7200, 1920) for v in (x, y, z)]
        assert abs(b-ref) < .3
        if midi == 81:
            for symbol in "auy":
                right["symbol"] = symbol
                assert audio("ɕ", old) == audio("ɕ", job["capabilities"])
        if midi == 69:
            assert x == y
        if midi in (81, 82):
            assert abs(a-ref) > 2.5
        rows.append(dict(midi=midi, beforeDb=a, afterDb=b, referenceDb=ref))
    return rows


def check(root):
    data = song()
    (root / "shi-si.ostf").write_bytes(data)
    results = {}
    base = VARIED+["--long-breath", "--close-support", "--fricative-sh"]
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = [name if token == "extended" else token for token in base]

        def save(label, source=data, prior=None):
            return run(source, root / label, base, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        caps = job["capabilities"]
        old = deepcopy(caps)
        assert "+palatal/2" in old["range"]["stateFormat"]
        old["range"]["stateFormat"] = old["range"]["stateFormat"].replace("+palatal/2", "+palatal/1")
        old["engineId"] = old["engineId"].replace("-shentry/", "/")
        x = samples(base64.b64decode(render(job, old, profile)["audio"]))
        y = samples(pcm)
        # Isolate place of articulation from phrase position and consonant length.
        paired = deepcopy(job)
        for event in paired["phonemes"]:
            if event["symbol"] in ("ɕ", "s"):
                event["symbol"] = "s" if event["symbol"] == "ɕ" else "ɕ"
        other = samples(base64.b64decode(render(paired, caps, profile)["audio"]))
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        row = results[name] = dict(bends=[])
        for i, curve in enumerate(job["pitchCurves"], 1):
            left, start = [s["frame"] for s in states[2*i-1:2*i+1]]
            t = start-origin
            symbol = job["phonemes"][2*i-1]["symbol"]
            assert symbol == "ɕssɕ"[i-1]
            assert x[left-origin:t] == y[left-origin:t] and any(y[left-origin:t])
            center = (left+start)//2-origin
            band = band_share(y[center-480:center+480])
            first, last = curve["points"]
            assert first["frame"] == start and last["frame"]-start == 1600
            midi = job["notes"][i]["midi"]
            a, b = [measure(z, t, midi, last["value"], 1600) for z in (x, y)]
            print(name, i, symbol.encode(), band, a, b, flush=True)
            assert abs(b["pitchErrorCents"]) <= 5
            ref = db(other, t+480, 480)-db(other, t+4800, 1920)
            assert abs(b["attackDb"]-ref) < .3
            assert abs(b["bendOffsetCents"]) <= 5 and b["boundaryStep"] == a["boundaryStep"]
            row["bends"].append(dict(symbol=symbol, highShare=band, before=a, after=b,
                                     swappedAttackDb=ref))
        for j, k in ((0, 1), (3, 2)):
            sh, s = row["bends"][j], row["bends"][k]
            assert s["highShare"]-sh["highShare"] > .2
            assert s["before"] == s["after"]
            assert abs(sh["after"]["attackDb"]-s["after"]["attackDb"]) < abs(
                sh["before"]["attackDb"]-s["before"]["attackDb"])
        row["fixed"] = fixed(job, profile, old)
        for i in (2, 8):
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
