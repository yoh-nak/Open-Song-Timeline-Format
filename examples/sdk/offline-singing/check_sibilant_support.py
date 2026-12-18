"""Check s shaping with later engine options and across the onset checkpoint."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_brief_slide import short_phrase
from check_join import rms
from check_mixed_curve import SUPPORT
from check_palatal_flow import compare, samples
from check_quick_voicing import stable_window
from check_sibilant import band_share
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import exchange, run
from reuse import previous


def measure(x, start, end, midi):
    center = (start+end)//2
    return dict(band=band_share(x[center-480:center+480]), consonantRms=rms(x[start:end]),
                firstMsRms=rms(x[end:end+48]), jump=abs(x[end]-x[end-1]),
                periodicMs=stable_window(x, end, midi))


def check(root):
    data = short_phrase()
    (root / "su.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        cmd = BASE+[name]+OPTIONS+SUPPORT+["--vowel-blend", "--syllable-slide"]
        def save(label, source=data, prior=None):
            return run(source, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        profile = PROFILES[name]
        caps = job["capabilities"]
        old = deepcopy(caps)
        assert old.pop("shapedS") and "-sibilant2-" in old["engineId"]
        old["engineId"] = old["engineId"].replace("-sibilant2-", "-sibilant-")
        raw = base64.b64decode(render(job, old, profile)["audio"])
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        # The first consonant is independent of any later vowel support.
        count = states[1]["frame"]-origin
        assert count == 3000
        query = dict(protocol=job["protocol"], operation="capabilities")
        for options in ([], ["--close-support"], SUPPORT+["--curve-join", "--short-close-support"]):
            config = exchange(BASE+[name]+OPTIONS+options, query)
            part = dict(job, capabilities=config, phonemes=job["phonemes"][:1],
                        pcm=dict(job["pcm"], frameCount=count))
            first = base64.b64decode(render(part, config, profile)["audio"])
            assert first[:2*count] == pcm[:2*count]
        rows = results[name] = []
        for i, midi in ((0, 69), (3, 81)):
            assert job["phonemes"][i]["symbol"] == "s"
            a, b = [s["frame"]-origin for s in states[i:i+2]]
            before, after = [measure(z, a, b, midi) for z in (x, y)]
            print(name, i, before, after, flush=True)
            assert after["band"] > before["band"]+.5
            assert .75 < after["consonantRms"]/before["consonantRms"] < 1.25
            assert after["jump"] < 10 and after["periodicMs"] <= before["periodicMs"]+1
            assert 0 < after["firstMsRms"] < rms(y[b+960:b+1440])
            rows.append(dict(frame=b+origin, before=before, after=after))
        for i in (1, 3, 4):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        score = json.loads(data)
        score["tracks"][0]["clips"][0]["notes"][2]["pitch"] -= 1
        edited = encode(score)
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
