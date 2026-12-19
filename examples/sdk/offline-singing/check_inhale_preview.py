"""Check explicit inhale stems against real renders with four rest lengths."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_bend_turn import BASE, reprise
from check_bilingual_gaps import db
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from duet_preview import read_stem
from inhale_preview import layer, save
from negotiate import run
from reuse import previous

FLAGS = BASE+["--bent-air-level", "--bent-sustain"]


def score(ms, edit=False):
    data = json.loads(reprise(edit))
    delta, remainder = divmod((ms-250)*48, 30)
    assert remainder == 0
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["duration"] += delta
        for n in clip["notes"][-3:]:
            n["start"] += delta
        for p in clip["vocalPerformances"][0]["phonemeEvents"][-6:]:
            p["start"] += delta
    return encode(data)


def reject(job, pcm, a, b, reason):
    try:
        layer(job, pcm, a, b)
    except ValueError as error:
        assert reason in str(error), error
    else:
        raise AssertionError(reason)


def verify(folder, ms, v, output):
    job, dry, _ = previous(folder, v)
    left, right = job["phonemes"][16:18]
    a, b = left["id"], right["id"]
    assert left["endFrame"] == 145800 and right["startFrame"] == 145800+48*ms
    assert not any(dry[2*124200:2*(124200+48*ms)])
    if ms == 120:
        reject(job, dry, a, b, "120 ms")
        return
    stem, info = layer(job, dry, a, b)
    assert (stem, info) == layer(job, dry, a, b)
    start, stop = info["startFrame"]-21600, info["endFrame"]-21600
    x = samples(stem)
    assert len(stem) == len(dry) and not any(x[:start+1]) and not any(x[stop-1:])
    assert start >= 124200+1200 and stop <= 124200+48*(ms-20)
    assert stop-start <= 320*48 and (ms != 500 or stop-start == 320*48)
    level = db(x[start:stop])
    print(ms, v, (stop-start)/48, round(level, 3), flush=True)
    assert abs(level-(-51.725 if ms == 160 else -40)) < .05
    if ms != 250:
        return
    reject(job, dry, b, a, "ordered")
    reject(job, dry, a, job["phonemes"][18]["id"], "adjacent")
    dirty = bytearray(dry)
    dirty[2*124201] = 1
    reject(job, dirty, a, b, "silent")
    unknown = deepcopy(job)
    unknown["phonemes"][17]["symbol"] = "?"
    reject(unknown, dry, a, b, "unsupported")
    destination = output/("lead" if not v else "lower")
    saved, report = save(folder, v, a, b, destination)
    assert saved == stem and report["pcmSha256"] == hashlib.sha256(stem).hexdigest()
    assert report["pcm"]["startFrame"] == 21600 and report["pcm"]["frameCount"] == len(x)
    assert read_stem(destination/"inhale.wav") == x
    assert json.loads((destination/"inhale.json").read_bytes()) == report
    assert previous(folder, v)[1] == dry
    return x


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"reprise.ostf").write_bytes(score(250))
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for ms in (120, 160, 500, 250):
            folder = root/str(ms)
            run(score(ms), folder, engine("compact")+FLAGS,
                routes={"voice.lower": engine("extended")+FLAGS}, strict=True, mix=True)
            layers = [verify(folder, ms, v, output) for v in (0, 1)]
        assert layers[0] != layers[1]
        dry = [read_stem(folder/f"{v}.wav") for v in (0, 1)]
        wet = [tuple(a+b for a, b in zip(x, y, strict=True)) for x, y in zip(dry, layers, strict=True)]
        mix = read_stem(folder/"mix.wav")
        preview = tuple((a+b)//2 for a, b in zip(*wet, strict=True))
        assert mix[:124200] == preview[:124200] and mix[136200:] == preview[136200:]
        assert not any(mix[124200:136200]) and any(preview[124200:136200])
        compare(output/"lead.wav", [dry[0], wet[0]])
        compare(output/"duet.wav", [mix, preview])
        for label in ("edit", "fresh"):
            reports = run(score(250, True), root/label, engine("compact")+FLAGS,
                          routes={"voice.lower": engine("extended")+FLAGS}, strict=True, mix=True,
                          reuse=folder if label == "edit" else None)
            if label == "edit":
                assert [r["mode"] for r in reports] == ["partial", "reused"]
        for v in (0, 1):
            job, pcm, states = previous(root/"edit", v)
            assert (job, pcm, states) == previous(root/"fresh", v)
            a, b = job["phonemes"][16:18]
            assert samples(layer(job, pcm, a["id"], b["id"])[0]) == layers[v]


if __name__ == "__main__":
    check(Path(sys.argv[1]))
