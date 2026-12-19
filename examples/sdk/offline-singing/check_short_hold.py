"""Measure two light pulses around a short note without storing intermediate WAVs."""
import base64
import json
import math
from pathlib import Path
import sys

from check_high_join import score
from check_join import rms
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import _VERSION, _prepare, _project_score, exchange

FLAGS = ["--glottal", "--legato", "--nasal-m", "--phrase-dynamics", "--vowel-entry",
         "--hold-attack", "vowel.1", "--hold-attack", "vowel.2"]


def phrase(ticks):
    data = json.loads(score((67, 67, 67)))
    clip = data["tracks"][0]["clips"][0]
    phones = clip["vocalPerformances"][0]["phonemeEvents"][1:]
    start = 0
    for note, phone, length in zip(clip["notes"], phones, (240, ticks, 2640-ticks), strict=True):
        note.update(start=start, duration=length)
        phone.update(start=start, duration=length)
        start += length
    return encode(data)


def capabilities(command):
    return exchange(command, dict(protocol=_VERSION, operation="capabilities"))


def measure(command, name, output):
    old, new = [capabilities(command+FLAGS+extra) for extra in ([], ["--short-hold-attack"])]
    assert new["engineId"] != old["engineId"]
    profile = PROFILES[name]
    pair = [[], []]
    prior = [0., 0.]
    for ticks in (96, 120, 144, 168, 191, 192):
        request = _project_score(phrase(ticks), (), None, False)[0][0]
        jobs = [_prepare(request, caps) for caps in (old, new)]
        assert all(not job["unsupported"] for job in jobs)
        job = jobs[1]
        results = [render(j, j["capabilities"], profile) for j in jobs]
        raw = [base64.b64decode(result["audio"]) for result in results]
        x, y = map(samples, raw)
        assert len(x) == len(y) == 135480
        middle = job["phonemes"][2]
        a, b = middle["startFrame"]-21000, middle["endFrame"]-21000
        assert (a, b) == (9000, 9000+25*ticks)
        assert x[:a-864] == y[:a-864] and x[a+1344:b-864] == y[a+1344:b-864]
        assert x[b+1344:] == y[b+1344:]
        reference = x
        if ticks in (96, 192):
            assert x == y
        if ticks == 192:
            # Legacy marks already work at 100 ms. Measure against an unmarked take.
            plain = capabilities(command+FLAGS[:5])
            reply = render(_prepare(request, plain), plain, profile)
            reference = samples(base64.b64decode(reply["audio"]))
        levels = [20*math.log10(rms(y[i:i+192])/rms(reference[i:i+192])) for i in (a, b)]
        cents = pitch_cents(y, a-48*580, 67)
        print(name, ticks, levels, max(map(abs, cents)), flush=True)
        assert max(map(abs, cents)) < 5
        if ticks == 96:
            continue
        assert all(-5.3 < v < p+.1 and v < 0 for v, p in zip(levels, prior))
        if ticks == 192:
            assert max(abs(v-p) for v, p in zip(levels, prior)) < .2
            continue
        prior = levels
        if ticks == 144:
            states = results[1]["checkpoints"]
            for index in (2, 3):
                cursor = states[index]["frame"]-21000
                assert cursor == (a if index == 2 else b)
                result = render(suffix(job, states[index], index), new, profile)
                assert base64.b64decode(result["audio"]) == raw[1][2*cursor:]
                assert result["checkpoints"] == states[index:]
        if ticks != 191:
            for dest, signal in zip(pair, (x, y)):
                part = list(signal[:28800])
                for i in range(480):
                    part[-1-i] = round(part[-1-i]*i/480)
                dest.extend(part+[0]*4800)
    compare(output / (name+".wav"), pair)


def verify(output):
    output.mkdir(parents=True, exist_ok=False)
    for command, name in ((COMPACT, "compact"), (EXTENDED, "extended")):
        measure(command, name, output)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
