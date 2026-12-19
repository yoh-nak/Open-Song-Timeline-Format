"""Mixed singers and two melodic lines with all phrase-v1 controls enabled."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_bilingual_gaps import db
from check_mapping import COMPACT, EXTENDED
from check_me_recovery import rise
from check_mi_recovery import ACTIVE, check_limits
from check_mixed_entries import frequency
from check_na_attack import contrast
from check_palatal_flow import compare, samples
from check_short_hold import capabilities
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_lines import FLAGS, excess, lines
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

BUNDLE = ["--phrase-v1"]
EXPLICIT = ACTIVE+["--s-sustain"]


def phrase(edit=False):
    data = json.loads(lines())
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        for i in (0, 3, 4, 7, 10, 11):
            clip["notes"][i]["duration"] = 184
            clip["vocalPerformances"][0]["phonemeEvents"][2*i+1]["duration"] = 184
        for note, shift in zip(clip["notes"][7:], (0, -2, -3, -2, 0, 1, 0), strict=True):
            note["pitch"] += shift
        if edit and not v:
            clip["notes"][8]["pitch"] += 2
    return encode(data)


def measure(folder, v, name):
    control, raw, _ = previous(folder/"old", v)
    job, pcm, points = previous(folder/"new", v)
    assert job["pcm"] == control["pcm"] and job["pcm"]["startFrame"] == 21600
    assert len(pcm) == 214380*2 and job["phonemes"] == control["phonemes"]
    assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
    x, y = samples(raw), samples(pcm)
    errors = []
    for i, note in enumerate(job["notes"]):
        start = points[2*i]["frame"]-21600
        edge = points[2*i+1]["frame"]-21600
        assert edge+21600 == note["startFrame"]
        if i:
            end = job["phonemes"][2*i-1]["endFrame"]-21600
            assert not any(y[end:start])
        target = 440*2**((note["midi"]-69)/12)
        errors.append(abs(1200*math.log2(frequency(y, edge+1440, target)/target)))
        if i%7 == 0:
            assert contrast(y, start, edge) > contrast(x, start, edge)+1.5
        if i%7 == 1:
            def slope(z, offset=start):
                stop = offset+min(edge-start, 2640)
                return db(z[stop-720:stop])-db(z[offset+480:offset+1200])
            print(name, i, round(slope(x), 3), round(slope(y), 3), flush=True)
            # Isolate the level correction from the change in glottal pitch.
            part = suffix(job, points[2*i], 2*i)
            reference = render(part, dict(job["capabilities"], miRecovery=False), PROFILES[name])
            dry = samples(base64.b64decode(reference["audio"]))
            limit = job["phonemes"][2*i+1]["endFrame"]-21600
            assert dry[2160:limit-start] == y[start+2160:limit]
            assert slope(y) < slope(dry, 0)
            assert reference["checkpoints"] == points[2*i:]
        if i%7 in (4, 5):
            assert rise(y, start) < rise(x, start)
        if i%7 == 6:
            assert .5 < excess(y, edge) < 1 and excess(y, edge) < excess(x, edge)
    print(name, "max cents", round(max(errors), 3), flush=True)
    assert len(errors) == 14 and max(errors) < .3
    for index in (14, 16, 27):
        part = suffix(job, points[index], index)
        reply = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(reply["audio"]) == pcm[(points[index]["frame"]-21600)*2:]
        assert reply["checkpoints"] == points[index:]


def check(output):
    check_limits()
    output.mkdir(parents=True, exist_ok=False)
    (output/"phrase.ostf").write_bytes(phrase())
    for command in (COMPACT, EXTENDED):
        assert capabilities(command+BUNDLE) == capabilities(command+EXPLICIT)
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        for label, flags in (("old", FLAGS), ("new", BUNDLE), ("edit", BUNDLE), ("fresh", EXPLICIT)):
            reports = run(phrase(label in ("edit", "fresh")), folder/label, COMPACT+flags,
                          routes={"voice.lower": EXTENDED+flags}, strict=True, mix=True,
                          reuse=folder/"new" if label == "edit" else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            assert modes == (["partial", "reused"] if label == "edit" else ["full", "full"])
        for v, name in enumerate(("compact", "extended")):
            assert previous(folder/"edit", v) == previous(folder/"fresh", v)
            measure(folder, v, name)
        assert (folder/"edit/mix.wav").read_bytes() == (folder/"fresh/mix.wav").read_bytes()
        assert (folder/"edit/mix.wav").read_bytes() != (folder/"new/mix.wav").read_bytes()
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output/(label+".wav"), [read_stem(folder/k/filename) for k in ("old", "new")])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
