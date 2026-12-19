"""Measure the glottal trajectory and the rendered vowel after a short rest."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_mapping import COMPACT, EXTENDED
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_short_na import FLAGS, score
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

GAPS = (0, 20, 40, 60, 80, 100, 120)
STEPS = (0, 4, 0, -3, 0, 5, 0)


def melody(edit=False):
    data = json.loads(score([(gap, 60) for gap in GAPS]))
    for v, track in enumerate(data["tracks"]):
        notes = track["clips"][0]["notes"]
        base = notes[0]["pitch"]
        for note, step in zip(notes, STEPS, strict=True):
            note["pitch"] = base+step
        if edit and not v:
            notes[4]["pitch"] += 2
    return encode(data)


def inspect(folder, name, voice):
    job, pcm, points = previous(folder, voice)
    origin = job["pcm"]["startFrame"]
    x = samples(pcm)
    phases = pulse_positions(job, pcm, name)
    phase_at = 0
    rows = []
    for i, note in enumerate(job["notes"]):
        start = points[2*i]["frame"]-origin
        edge = points[2*i+1]["frame"]-origin
        assert edge-start == 2880 and start-phase_at == sum(GAPS[:i+1])*48
        assert not any(x[start-GAPS[i]*48:start])
        target = 440*2**((note["midi"]-69)/12)

        def cents(offset):
            at = phase_at+offset
            return 1200*math.log2((phases[at]-phases[at-1])%1*48000/target)

        body = 1200*math.log2(frequency(x, edge+1920, target)/target)
        rows.append((cents(1), cents(1440), cents(2880), body))
        phase_at += 48*220
    print(name, voice, [[round(x, 2) for x in row] for row in rows], flush=True)
    return rows


def check_exclusions(job, name):
    # Cover each potential join with a curve on either its source or destination.
    curves = [dict(targetNoteId=n["id"], interpolation="linear",
                   points=[dict(frame=n["startFrame"], value=25),
                           dict(frame=n["endFrame"], value=-10)])
              for n in job["notes"][1::2]]
    separate = [dict(unit, phraseId=unit["id"]) for unit in job["units"]]
    for probe in (dict(job, pitchCurves=curves), dict(job, units=separate)):
        caps = probe["capabilities"]
        baseline = render(probe, dict(caps, restNasalSlide=False), PROFILES[name])
        active = render(probe, caps, PROFILES[name])
        assert baseline["audio"] == active["audio"]
        assert baseline["checkpoints"] == active["checkpoints"]


def verify(root, output, name, command):
    dry, shaped = root / "dry", root / "shaped"
    base = command+FLAGS+["--na-attack"]
    active = base+["--rest-nasal-slide"]
    run(melody(), dry, base, strict=True, mix=True)
    run(melody(), shaped, active, strict=True, mix=True)
    for v in (0, 1):
        before = inspect(dry, name, v)
        after = inspect(shaped, name, v)
        job, pcm, points = previous(shaped, v)
        if name == "compact" and v == 0:
            check_exclusions(job, name)
        old, control, _ = previous(dry, v)
        assert old["pcm"] == job["pcm"] and pcm != control
        for i, (start, middle, arrival, body) in enumerate(after):
            assert abs(before[i][0]) < .001 and abs(arrival) < .001 and abs(body) < 1
            if i in (0, 6):
                assert abs(start) < .001
                pos = 2*(points[2*i]["frame"]-points[0]["frame"])
                assert pcm[pos:pos+21120] == control[pos:pos+21120]
            else:
                assert start*(STEPS[i-1]-STEPS[i]) > 0 and 5 < abs(start) < 95
                assert abs(middle-start/2) < .001
        for index in (2, 8):
            part = suffix(job, points[index], index)
            response = render(part, job["capabilities"], PROFILES[name])
            pos = 2*(points[index]["frame"]-points[0]["frame"])
            assert base64.b64decode(response["audio"]) == pcm[pos:]
            assert response["checkpoints"] == points[index:]
    for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
        compare(output / (name+"-"+label+".wav"), [read_stem(f / filename) for f in (dry, shaped)])
    if name == "compact":
        edited, fresh = root / "edit", root / "fresh"
        reports = run(melody(True), edited, active, strict=True, mix=True, reuse=shaped)
        assert [r["mode"] for r in reports] == ["partial", "reused"]
        run(melody(True), fresh, active, strict=True, mix=True)
        for v in (0, 1):
            assert previous(edited, v) == previous(fresh, v)
        assert (edited / "mix.wav").read_bytes() == (fresh / "mix.wav").read_bytes()
        assert (edited / "mix.wav").read_bytes() != (shaped / "mix.wav").read_bytes()


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output / "rest-na.ostf").write_bytes(melody())
    for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
        with TemporaryDirectory() as temp:
            verify(Path(temp), output, name, command)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
