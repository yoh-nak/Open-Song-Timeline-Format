"""Separate glottal pitch from waveform period estimates during an /m/ release."""
import base64
import json
import math
from pathlib import Path
import sys

from check_even_hold import BASE, MARKS, phrase
from check_join import rms
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_short_hold import capabilities
from check_stop_ending import suffix
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import _prepare, _project_score

SUPPORTED = ["--nasal-blend", "--nasal-balance", "--nasal-closure", "--nasal-support", "--nasal-register"]
PITCHES = (55, 60, 64, 67, 69, 72, 76, 79)


def lead(midi, nasal_ticks=120, symbol="i"):
    score = json.loads(phrase())
    for voice, track in enumerate(score["tracks"]):
        clip = track["clips"][0]
        if not voice:
            for note in clip["notes"]:
                note["pitch"] = midi
        for phone in clip["vocalPerformances"][0]["phonemeEvents"]:
            if phone["symbol"] == "m":
                phone.update(start=-nasal_ticks, duration=nasal_ticks)
            else:
                phone["symbol"] = symbol
    if symbol == "a":
        score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ま"
        unit = score["lyrics"]["units"][0]
        unit.update(text="ま", pronunciation="マ")
        unit["phonetics"][0]["symbols"] = ["m", "a"]
    return _project_score(encode(score), (), None, False)[0][0]


def take(request, caps, name):
    job = _prepare(request, caps)
    assert not job["unsupported"]
    reply = render(job, caps, PROFILES[name])
    return job, reply["checkpoints"], base64.b64decode(reply["audio"])


def stats(x, midi):
    levels = [20*math.log10(rms(x[i:i+240])) for i in range(720, 4080, 240)]
    step = max(abs(a-b) for a, b in zip(levels, levels[1:]))
    error = max(map(abs, pitch_cents(x, 7200-620*48, midi)[:7]))
    return step, error


def measure(output, command, name):
    flags = command+BASE+MARKS+["--even-hold-attack"]
    simple, old, new = [capabilities(flags+extra) for extra in ([], SUPPORTED, SUPPORTED+["--mi-opening"])]
    assert old["engineId"] != new["engineId"]
    pair = [[], []]
    steps = []
    for midi in PITCHES:
        request = lead(midi)
        before, after = [take(request, cap, name) for cap in (old, new)]
        job, states, raw = after
        assert job["pcm"] == before[0]["pcm"] and job["pcm"]["startFrame"] == 21000
        x, y = samples(before[2]), samples(raw)
        assert x[:1368] == y[:1368] and x != y and len(y) == len(x) == 51480
        a, b = stats(x, midi), stats(y, midi)
        print(name, midi, a, b, flush=True)
        steps.append((a[0], b[0]))
        if midi in (64, 67, 79):
            for dest, signal in zip(pair, (x, y)):
                part = list(signal[:16800])
                for i in range(480):
                    part[-1-i] = round(part[-1-i]*i/480)
                dest.extend(part+[0]*4800)
        if midi == 67:
            base = take(request, simple, name)
            error = stats(samples(base[2]), midi)[1]
            phases = [pulse_positions(j, data, name) for j, _, data in (base, before, after)]
            assert phases[0] == phases[1] == phases[2]
            hz = 440*2**((midi-69)/12)
            offset = max(abs(1200*math.log2(((v-u)%1)*48000/hz))
                         for u, v in zip(phases[0][:4320], phases[0][1:4321]))
            print(name, "base estimate, oscillator cents", error, offset, flush=True)
            assert error > 30 and offset < 1e-8 and b[1] < 2
            assert states[1]["frame"] == 24000
            resumed = render(suffix(job, states[1], 1), new, PROFILES[name])
            assert base64.b64decode(resumed["audio"]) == raw[6000:]
            assert resumed["checkpoints"] == states[1:]
    assert all(y <= x+.01 for x, y in steps)
    assert sum(y < x for x, y in steps) >= 6
    assert max(y for _, y in steps) < max(x for x, _ in steps)
    for request in (lead(67, 72), lead(67, symbol="a")):
        assert take(request, old, name)[2] == take(request, new, name)[2]
    compare(output / (name+".wav"), pair)


def verify(output):
    output.mkdir(parents=True, exist_ok=False)
    for command, name in ((COMPACT, "compact"), (EXTENDED, "extended")):
        measure(output, command, name)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
