"""Compare held-release revisions over variable vibrato rates and vowel lengths."""
import base64
import math
from pathlib import Path
from statistics import mean
import sys
from unittest.mock import patch

import continuous
from check_held_release import PROFILES, db, encode, pitch_error, previous, render, samples, suffix
from check_palatal_flow import compare
from continuous import RATE, _ease, _release_cents, _vibrato_cents


def rise(values):
    lowest = values[0]
    peak = 0.
    for value in values:
        peak = max(peak, value-lowest)
        lowest = min(lowest, value)
    return peak


def scan():
    results = []
    for rate in (4, 5, 5.5, 6, 7):
        rows = []
        for ms in (850, 950, 1050, 1200, 1320, 1470, 1600, 1900):
            end = ms*48
            for phase in range(12):
                old, new = [], []
                for t in range(110, -1, -2):
                    remaining = 48*t
                    c = _vibrato_cents(end-remaining, 12480, end, rate,
                                       phase*math.tau/12, evolving=True)
                    old.append(c+_ease(1-remaining*rate/RATE)*(-24-c))
                    new.append(_release_cents(c, remaining, max(.220*RATE, RATE/rate), 1.))
                rows.append((rise(old), rise(new)))
        assert max(b for _, b in rows) < .01
        results.append(dict(rate=rate, probes=len(rows), oldMax=max(a for a, _ in rows),
                            newMax=max(b for _, b in rows)))
    return results


def revisions(folder, name, voice, ms, rate):
    job, _, states = previous(folder/f"5-{name}-relax", voice)
    request = suffix(job, states[13], 13)
    end = 76800+48*ms
    request.update(notes=job["notes"][:-1]+[dict(job["notes"][-1], endFrame=end)],
                   phonemes=[dict(request["phonemes"][0], endFrame=end)],
                   pcm=dict(request["pcm"], frameCount=ms*48))
    caps = dict(job["capabilities"], vibratoRateHz=rate)

    def audio():
        return samples(base64.b64decode(render(request, caps, PROFILES[name])["audio"]))

    # Recreate revision 1 in memory only. Do not write synthetic host receipts.
    def prior(cents, remaining, span, strength):
        return cents+strength*_ease(1-remaining/(RATE/rate))*(-24.-cents)

    with patch.object(continuous, "_release_cents", prior):
        x = audio()
    y = audio()
    return request["notes"][-1]["midi"], x, y


def probe(folder, output, name, voice, ms, rate):
    midi, x, y = revisions(folder, name, voice, ms, rate)
    assert len(x) == len(y) == ms*48+480
    assert x[:(ms-250)*48] == y[:(ms-250)*48]
    assert (x == y) == (ms <= 600)
    assert max(map(abs, y)) < 32767
    pitches = [[pitch_error(v, (ms-t)*48, midi) for t in range(116, 35, -10)] for v in (x, y)]
    levels = [[db(v[j:j+2400]) for j in range((ms-250)*48, ms*48, 2400)] for v in (x, y)]
    assert max(abs(a-b) for a, b in zip(*levels)) < 1
    compare(output/f"{name}-{voice}-{ms}-{rate}.wav", (x, y))
    return dict(ms=ms, rate=rate, profile=name, voice=voice, cents=pitches, db=levels,
                rebound=list(map(rise, pitches)))


def verify(folder, output):
    output.mkdir(parents=True, exist_ok=False)
    grid = scan()
    print(grid, flush=True)
    rows = []
    for i, (ms, rate) in enumerate(((600, 4), (700, 7), (850, 4), (950, 7), (1050, 5),
                                     (1200, 5.5), (1320, 6), (1470, 7), (1600, 4), (1900, 7))):
        row = probe(folder, output, ("compact", "extended")[i%2], (i//2)%2, ms, rate)
        rows.append(row)
        print(ms, rate, row["rebound"], flush=True)
    full = [r["rebound"] for r in rows if r["ms"] >= 850]
    print("full-depth means", list(map(mean, zip(*full))))
    (output/"results.json").write_bytes(encode(dict(grid=grid, pcm=rows)))


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
