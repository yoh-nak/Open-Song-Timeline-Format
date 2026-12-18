"""Measure pre-contact resonance in ひろげて and そら in the complete duet."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from blue_sky import engine, score
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def rise(x, start, length):
    # 8 ms windows at 1 ms hops, ending before the tongue contact.
    levels = [db(x, start+i, 384) for i in range(0, length-383, 48)]
    return max(levels)-levels[0]


def sweep(job, profile, old):
    rows = []
    for symbol in "aiuo":
        for width in (2160, 2880, 3600):
            part = deepcopy(job)
            left, tap, right = part["phonemes"][16:19]
            cut = right["startFrame"]
            start = cut-width-4800
            left.update(startFrame=start, endFrame=cut-width, symbol=symbol)
            tap.update(startFrame=cut-width)
            right.update(endFrame=cut+4800)
            part.update(phonemes=[left, tap, right], pcm=dict(part["pcm"], startFrame=start,
                                                            frameCount=width+9600))
            x, y = [samples(base64.b64decode(render(part, caps, profile)["audio"]))
                    for caps in (old, job["capabilities"])]
            length = width-1344
            assert x[:4800] == y[:4800] and x[4800+length:] == y[4800+length:]
            a, b = [rise(z, 4800, length) for z in (x, y)]
            assert b <= a+.01
            if a > 5:
                assert b < a-2
            rows.append(dict(symbol=symbol, width=width, beforeDb=a, afterDb=b))
    return rows


def check(root):
    data = score()
    (root / "sky.ostf").write_bytes(data)
    results = {}

    def command(name):
        return engine(name)+["--friction-clock", "--close-support", "--short-close-support"]

    def save(label, source=data, prior=None):
        return run(source, root / label, command("compact-wide"),
                   routes={"voice.lead": command("extended")}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    save("duet")
    for index, name in enumerate(("extended", "compact-wide")):
        job, pcm, states = previous(root / "duet", index)
        profile = PROFILES[name]
        caps = job["capabilities"]
        old = dict(caps)
        assert old.pop("tapLevel")
        old["engineId"] = old["engineId"].replace("-tapsmooth3", "-tapsmooth2")
        prior = render(job, old, profile)
        assert prior["checkpoints"] == states and len(states) == 31
        x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert len(job["notes"]) == 18 and len(job["tempos"]) == 3
        row = results[name] = dict(phrase=[])
        for i in (17, 28):
            event = job["phonemes"][i]
            assert event["symbol"] == "ɾ"
            t = event["startFrame"]-origin
            length = event["endFrame"]-event["startFrame"]-1344
            a, b = [rise(z, t, length) for z in (x, y)]
            print(name, i, a, b, flush=True)
            row["phrase"].append(dict(frame=t+origin, beforeDb=a, afterDb=b))
            if i == 17 and index == 0:
                assert b < a-2 and x[:t] == y[:t] and x[t+length:] == y[t+length:]
                compare(root / "lead-ab.wav", (x, y))
            else:
                assert x[t:t+length] == y[t:t+length]
        if index:
            assert x == y
        for i in (17, 18, 28):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        row["sweep"] = sweep(job, profile, old)
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][9]["pitch"] += 1
    changed = encode(edited)
    modes = save("partial", changed, "duet")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
