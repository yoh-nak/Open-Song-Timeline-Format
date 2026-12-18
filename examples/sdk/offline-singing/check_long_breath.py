"""Measure an extended vowel, a nasal and the recovery after a short rest."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_melisma import pitch
from check_palatal_flow import compare, samples
from check_rest_dynamics import CARRY, phrase
from check_voice_choices import encode
from continuous import BREATH_LIMIT, EXTENDED, LONG_BREATH_LIMIT, _carry_breath, render
from negotiate import run
from reuse import previous


def song(step=0):
    score = json.loads(phrase(0))
    score["timeline"]["duration"] += 3840
    score["timeline"]["sections"][-1]["duration"] += 3840
    for track in score["tracks"]:
        clip = track["clips"][0]
        clip["duration"] += 3840
        for item in clip["notes"] + clip["vocalPerformances"][0]["phonemeEvents"]:
            if item["start"] == 1920:
                item["duration"] += 3840
            elif item["start"] > 1920:
                item["start"] += 3840
        if track is score["tracks"][0]:
            clip["vocalPerformances"][0]["phonemeEvents"][-2]["duration"] -= 120
            clip["notes"][-1]["pitch"] += step
    return encode(score)


def db(x, start, width=4800):
    return 20*math.log10(rms(x[start:start+width])/32768)


def check(root):
    data = song()
    (root / "long.ostf").write_bytes(data)
    def save(label, source=data, prior=None):
        return run(source, root / label, CARRY, routes={"voice.lead": command},
                   strict=True, mix=True, reuse=root / prior if prior else None)
    command = CARRY+["--long-breath"]
    save("lead")
    job, pcm, states = previous(root / "lead", 0)
    origin = job["pcm"]["startFrame"]
    y = samples(pcm)
    caps = job["capabilities"]
    old = dict(caps)
    assert old.pop("longBreath")
    old["engineId"] = old["engineId"].replace("-longbreath-", "-")
    x = samples(base64.b64decode(render(job, old, EXTENDED)["audio"]))
    assert x[:BREATH_LIMIT] == y[:BREATH_LIMIT]
    compare(root / "long-ab.wav", (x, y))
    result = dict(levels=[], recovery=[])
    for ms in (3500, 4000, 5000, 6000, 7200, 7850):
        start = ms*48
        a, b = db(x, start), db(y, start)
        cents = 1200*math.log2(pitch(y, start)/pitch(x, start))
        print(ms, a, b, cents, flush=True)
        assert abs(cents) < 1
        result["levels"].append(dict(ms=ms, before=a, after=b, cents=cents))
    assert 1.5 < db(x, 7200*48)-db(y, 7200*48) < 2.2
    edge = states[5]["frame"]-origin
    assert edge == 372000 and not any(y[edge-6000:edge])
    for i in (4, 5):
        start = states[i]["frame"]
        offset = start-origin
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
        part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        reply = render(part, caps, EXTENDED)
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[i:]
    # Keep the last vowel fixed, varying only the previous gate in a renderer probe.
    point = states[4]
    cut = states[5]["frame"]-point["frame"]
    shape = dict(job["pcm"], startFrame=point["frame"], frameCount=cut+48000)
    for ms in (20, 125, 250):
        events = [dict(job["phonemes"][4], endFrame=states[5]["frame"]-ms*48), job["phonemes"][5]]
        part = dict(job, resume=point, pcm=shape, phonemes=events)
        pair = [samples(base64.b64decode(render(part, config, EXTENDED)["audio"])) for config in (old, caps)]
        assert all(not any(z[cut-ms*48:cut]) for z in pair)
        delta = db(pair[1], cut+4800)-db(pair[0], cut+4800)
        print("rest", ms, delta, flush=True)
        result["recovery"].append(dict(ms=ms, deltaDb=delta))
        if ms == 250:
            assert pair[0][cut:] == pair[1][cut:]
    assert result["recovery"][0]["deltaDb"] < result["recovery"][1]["deltaDb"] < 0
    age, points = 0, ()
    for _ in range(500):
        age, points = _carry_breath(age+240, 961, points, LONG_BREATH_LIMIT)
    assert len(points) <= 401 and points[-1][0] == LONG_BREATH_LIMIT
    assert 0 < sum(w for _, w in points) <= 1.0000001
    edited = song(1)
    modes = save("partial", edited, "lead")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", edited)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(result))

if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
