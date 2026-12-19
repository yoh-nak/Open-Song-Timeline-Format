"""Opposite pitch bends on the final /so/ of a Japanese/Spanish duet."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import wave
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_pasito import BASE, song
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_lines import excess
from continuous import PROFILES, _sustain_curve_weight, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous


def ending(edit=False):
    data = json.loads(song())
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        note = clip["notes"][-1]
        depth = -100 if v else (200 if edit else 100)
        clip["vocalPerformances"][0]["pitchCurves"].append(dict(
            id=note["id"]+".last", targetNoteId=note["id"], unit="cents", interpolation="linear",
            points=[dict(at=3480+dt, value=value) for dt, value in ((0, 0), (560, depth), (840, depth))]))
    return encode(data)


def guards():
    def weight(points):
        return _sustain_curve_weight(dict(interpolation="linear", points=[
            dict(frame=k, value=value) for k, value in points]), 0)
    assert 0 < weight([(0, 0), (4800, 40), (6000, 35)]) < 1
    assert weight([(0, 0), (3840, 24), (7680, 0)]) == 0
    assert weight([(0, 0), (6720, 35), (8640, 25)]) == weight(
        [(0, 0), (6720, 35), (7680, 30), (8640, 25)])
    assert weight([(0, 0), (7680, -48), (8100, 50)]) == 1
    assert weight([(0, 0), (4800, 80)]) == 0
    assert weight([(0, 0), (4800, -60)]) == .5
    assert weight([(0, 20), (4800, 25)]) == 0


def verify(folder, v, name):
    old, before, prior = previous(folder/"off", v)
    job, after, states = previous(folder/"on", v)
    assert old["pcm"] == job["pcm"] and prior == states
    assert old["pitchCurves"] == job["pitchCurves"]
    assert states[-1]["frame"] == 120600 and job["pcm"]["startFrame"] == 21600
    assert job["phonemes"][-1]["endFrame"] == 145800
    edge = 99000
    x, y = samples(before), samples(after)
    assert len(y) == 124680 and x[:edge+480] == y[:edge+480] and x[edge+3840:] == y[edge+3840:]
    a, b = excess(x, edge), excess(y, edge)
    assert a > 1.4 and .7 < b < .8
    phases = pulse_positions(job, after, name)
    assert phases == pulse_positions(old, before, name)
    target = 440*2**((job["notes"][-1]["midi"]-69)/12)
    depth = -100 if v else 100
    worst = 0.
    for i in range(25200):
        k = edge-3600+i
        actual = 1200*math.log2((phases[k]-phases[k-1])%1*48000/target)
        expected = depth*min(i/16800, 1.)
        worst = max(worst, abs(actual-expected))
    assert worst < .001
    final = target*2**(depth/1200)
    error = 1200*math.log2(frequency(y, edge+17280, final)/final)
    print(name, round(a, 3), round(b, 3), "PCM cents", round(error, 3), flush=True)
    assert abs(error) < 2
    for index in (15, 16):
        part = suffix(job, states[index], index)
        answer = render(part, job["capabilities"], PROFILES[name])
        start = states[index]["frame"]-21600
        assert base64.b64decode(answer["audio"]) == after[2*start:]
        assert answer["checkpoints"] == states[index:]
    fast = deepcopy(part)
    for point in fast["pitchCurves"][-1]["points"][1:]:
        point["value"] *= 3
    assert render(fast, job["capabilities"], PROFILES[name])["audio"] == render(
        fast, old["capabilities"], PROFILES[name])["audio"]
    assert previous(folder/"edit", v) == previous(folder/"fresh", v)


def focus(path, before, after):
    # Start in the preceding vowel, 100 ms before /o/. Keep the release
    # and tail intact. Apply the same 5 ms fade to both cut-ins.
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        for raw in (before, after, before, after):
            data = bytearray(raw[2*94200:])
            assert len(data) == 2*30480
            for i in range(240):
                value = int.from_bytes(data[2*i:2*i+2], "little", signed=True)
                data[2*i:2*i+2] = round(value*i/239).to_bytes(2, "little", signed=True)
            stream.writeframes(data)
            stream.writeframes(bytes(2*12720))


def check(output):
    guards()
    output.mkdir(parents=True, exist_ok=False)
    (output/"ending.ostf").write_bytes(ending())
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        for label in ("off", "on", "edit", "fresh"):
            flags = BASE+["--bent-air-level"]+([] if label == "off" else ["--bent-sustain"])
            reports = run(ending(label in ("edit", "fresh")), folder/label, engine("compact")+flags,
                          routes={"voice.lower": engine("extended")+flags}, strict=True, mix=True,
                          reuse=folder/"on" if label == "edit" else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            assert modes == (["partial", "reused"] if label == "edit" else ["full", "full"])
        for v, name in enumerate(("compact", "extended")):
            verify(folder, v, name)
        assert (folder/"edit/mix.wav").read_bytes() == (folder/"fresh/mix.wav").read_bytes()
        assert (folder/"edit/mix.wav").read_bytes() != (folder/"on/mix.wav").read_bytes()
        focus(output/"ending.wav", previous(folder/"off", 0)[1], previous(folder/"on", 0)[1])
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output/(label+".wav"), [read_stem(folder/k/filename) for k in ("off", "on")])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
