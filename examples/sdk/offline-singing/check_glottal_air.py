"""Compare airflow across three A4 entries after a long phrase."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_breath_variation import VARIED, correlation
from check_long_breath import db, song
from check_melisma import pitch
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def repeated(step=0):
    score = json.loads(song())
    lyrics = score["lyrics"]
    score["song"]["title"] = lyrics["phrases"][0]["text"] = "ああ、あ あ あ"
    for unit in lyrics["units"]:
        unit.update(text="あ", pronunciation="ア")
        unit["phonetics"][0]["symbols"] = ["a"]
    for track in score["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        events[:] = [e for e in events if e["symbol"] != "m"]
        for i, (note, event, start, length) in enumerate(zip(
                clip["notes"], events, (0, 960, 4800, 5280, 5760), (960, 3840, 480, 480, 480), strict=True)):
            note.update(start=start, duration=length)
            if i >= 2:
                note["pitch"] = 69+(step if i == 4 else 0) if track is score["tracks"][0] else 57
            event.update(start=start, duration=length-(96 if 1 <= i <= 3 else 0), symbol="a")
    return encode(score)


def residual(x, start):
    # At 440 Hz exactly 11 cycles fit in 1200 frames. Subtract them
    # inside the steady part of the vowel to suppress periodic harmonics.
    return [x[i+1200]-x[i] for i in range(start+5760, start+10560)]


def check(root):
    data = repeated()
    (root / "repeat.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        cmd = [name if token == "extended" else token for token in VARIED]+["--long-breath"]
        def save(label, source=data, prior=None):
            return run(source, root / label, VARIED, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)
        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        caps = job["capabilities"]
        profile = PROFILES[name]
        origin = job["pcm"]["startFrame"]
        starts = [s["frame"]-origin for s in states[2:]]
        y = samples(pcm)
        assert starts == [228000, 252000, 276000]
        old = dict(caps)
        assert old.pop("glottalAirClock")
        old["engineId"] = old["engineId"].replace("-breathvariation2/", "-breathvariation/")
        x = samples(base64.b64decode(render(job, old, profile)["audio"]))
        compare(root / (name+"-ab.wav"), (x, y))
        row = results[name] = {}
        for label, z in (("before", x), ("after", y)):
            noise = [residual(z, t) for t in starts]
            corr = [correlation(noise[i], noise[i+1]) for i in (0, 1)]
            levels = [db(z, t+5760) for t in starts]
            hz = [pitch(z, t+5760) for t in starts]
            print(name, label, corr, levels, hz, flush=True)
            assert all(not any(z[t-4800:t]) for t in starts)
            assert all(abs(f-440) < 1 for f in hz)
            row[label] = dict(correlation=corr, db=levels, hz=hz)
        assert min(row["before"]["correlation"]) > .94
        assert max(map(abs, row["after"]["correlation"])) < .25
        for key, limit in (("db", .05), ("hz", .1)):
            assert all(abs(a-b) < limit for a, b in zip(row["before"][key], row["after"][key], strict=True))
        for i in (2, 3, 4):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        edited = repeated(1)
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
