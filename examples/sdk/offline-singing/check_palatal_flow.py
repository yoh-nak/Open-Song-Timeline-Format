"""Compare aspiration into six palatal vowels at several pitches and noise seeds."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import wave

from blue_sky import engine
from check_blue_sky import frame
from check_join import rms
from check_mixed_entries import frequency
from check_opening import STARTS, phrase
from check_release_bridge import dip
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def samples(raw):
    return struct.unpack(f"<{len(raw)//2}h", raw)


def compare(path, pair):
    target = min(map(rms, pair))
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        for i, x in enumerate(pair):
            scale = target/rms(x)
            y = [round(v*scale) for v in x]
            assert abs(rms(y)-target) < 1 and max(map(abs, y)) < 32767
            if i:
                stream.writeframes(bytes(48000))
            stream.writeframes(struct.pack(f"<{len(y)}h", *y))


def measure(pair, origin, midi):
    hz = 440*2**((midi-69)/12)
    rows = []
    for at in STARTS:
        edge = frame(at)-origin
        a, b = [dip(x[edge-480:edge+1920]) for x in pair]
        levels = [rms(x[edge+2880:edge+3840]) for x in pair]
        delta = 20*math.log10(levels[1]/levels[0])
        measured = frequency(pair[1], edge+1560, hz)
        rows.append(dict(before=a, after=b, deltaDb=delta, errorHz=measured-hz))
    return rows


def verify(root):
    source = phrase()
    (root / "flow.ostf").write_bytes(source)

    def save(label, data=source, prior=None, flow=True):
        flags = ["--palatal-h", "--palatal-opening"] + (["--palatal-flow"] if flow else [])
        return run(data, root / label, engine("compact-wide")+flags, strict=True, mix=True,
                   routes={"voice.lead": engine("extended")+flags}, reuse=root / prior if prior else None)

    save("before", flow=False)
    assert [r["mode"] for r in save("after", prior="before")] == ["full", "full"]
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        job, pcm, states = previous(root / "after", i)
        old, raw, _ = previous(root / "before", i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "tempos", "pcm"):
            assert old[key] == job[key]
        origin = job["pcm"]["startFrame"]
        profile = PROFILES[name]
        pair = [samples(raw), samples(pcm)]
        compare(root / (name+"-ab.wav"), pair)
        for k, at in enumerate(STARTS):
            c, v = job["phonemes"][2*k:2*k+2]
            assert c["startFrame"] == frame(at-96) and c["endFrame"] == v["startFrame"] == frame(at)
            assert v["endFrame"] == frame(at+(384 if k < 3 else 144))
        for k in (1, 4, 5, 9):
            first = states[k]["frame"]
            offset = first-origin
            shape = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
            reply = render(part, job["capabilities"], profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        # Direct renderer probes vary pitch and the voice ID that seeds the air noise.
        for suffix in ("", ".alternate"):
            for midi in ((65, 57, 60, 69, 72) if not i else (60, 55, 62, 65, 69)):
                if not suffix and midi == job["notes"][0]["midi"]:
                    trial = pair
                else:
                    trial = []
                    for original in (old, job):
                        voice = dict(original["voice"], id=original["voice"]["id"]+suffix)
                        notes = [dict(n, midi=midi) for n in original["notes"]]
                        result = render(dict(original, voice=voice, notes=notes), original["capabilities"], profile)
                        trial.append(samples(base64.b64decode(result["audio"])))
                assert all(max(map(abs, x)) < 32767 for x in trial)
                metrics[f"{name}{suffix}/{midi}"] = measure(trial, origin, midi)
    for key, k in (("extended/65", 2), ("compact-wide/60", 0)):
        r = metrics[key][k]
        print(key, r, flush=True)
        assert r["before"]-r["after"] > .5
    for alt in (False, True):
        rows = [r for key, group in metrics.items() if (".alternate" in key) == alt for r in group]
        means = [sum(r[k] for r in rows)/len(rows) for k in ("before", "after")]
        print(alt, len(rows), means, "worse", sum(r["after"] > r["before"] for r in rows),
              "max Hz/dB", max(abs(r["errorHz"]) for r in rows), max(abs(r["deltaDb"]) for r in rows),
              flush=True)
        assert len(rows) == 60 and means[1] < means[0]
        assert all(r["after"] <= r["before"] and abs(r["errorHz"]) < .5
                   and abs(r["deltaDb"]) < .1 for r in rows)
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][2]["pitch"] += 2
    changed = encode(edited)
    assert [r["mode"] for r in save("partial", changed, "after")] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
