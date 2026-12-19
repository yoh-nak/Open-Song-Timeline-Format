"""Check the optional lead-forward mix using the thirds/fifths render folders."""
from copy import deepcopy
from pathlib import Path
from statistics import mean
import sys

from check_join import rms
from check_palatal_flow import samples
from check_repeated_s import db
from check_s_inflection import pitch_error
from duet_preview import read_stem
from first_hearing import PHRASES, previous
from octave_preview import focus, save


def guards():
    p = dict(id="v", alphabet="ipa", symbol="a", startFrame=0, endFrame=7200)
    job = dict(phonemes=[p], pcm=dict(startFrame=0, frameCount=7200),
               capabilities=dict(supportedIPA=["a", "t"]))
    left, right = [2000]*7200, [4000]*7200
    assert focus((job, job), left, right)[1][0]["trimDb"] == 3
    for x, y in ((left, left), (right, left), ([0]*7200, right), (left, [0]*7200)):
        assert focus((job, job), x, y) == (y, [])
    for change in (dict(symbol="t"), dict(namespace="private"), dict(endFrame=4700)):
        other = deepcopy(job)
        other["phonemes"][0].update(change)
        assert focus((job, other), left, right) == (right, [])


def verify(root, output):
    guards()
    output.mkdir(parents=True, exist_ok=False)
    rows, pitch, untouched = [], [], 0
    for name in ("compact", "extended"):
        for i in range(len(PHRASES)):
            label = f"{i}-{name}"
            base, alt, dest = root/label, root/(label+"-shift"), output/label
            report = save(base, alt, dest, harmony=True, lead_focus=True)
            chosen = alt if report["selected"] else base
            a, b = [previous(chosen, k) for k in (0, 1)]
            x, y = samples(a[1]), samples(b[1])
            z, events = focus((a[0], b[0]), x, y)
            assert events == report["leadFocus"]
            assert (dest/"selected.wav").read_bytes() == (chosen/"mix.wav").read_bytes()
            original = read_stem(dest/"selected.wav")
            mixed = read_stem(dest/"focused.wav")
            assert len(original) == len(mixed) == 65280 and report["startFrame"] == 21600
            assert all(v == (u+w)//2 for v, u, w in zip(mixed, x, z, strict=True))
            pair = read_stem(dest/"focus-compare.wav")
            assert len(pair) == 2*65280+24000 and not any(pair[65280:-65280])
            assert abs(rms(pair[:65280])-rms(pair[-65280:])) < 1
            protected = bytearray([1])*len(y)
            ids = {event["phonemeId"] for event in events}
            for k, (p, note) in enumerate(zip(b[0]["phonemes"][1::2], b[0]["notes"], strict=True)):
                s, e = p["startFrame"]-21600, p["endFrame"]-21600
                stop = e-(2160 if k == 6 else 960)
                if a[0]["phonemes"][2*k+1]["id"] not in ids:
                    untouched += 1
                    continue
                protected[s+96:stop] = bytes(stop-s-96)
                body = slice(s+960, stop)
                head = slice(s, s+960)
                before, after = (db(v[body])-db(x[body]) for v in (y, z))
                early, late = (db(v[head])-db(x[head]) for v in (y, z))
                assert before > .75 and 0 <= after < before and 0 <= late < early
                rows.append((before, after, early, late))
                mid = (s+e)//2-720
                pitch.append(abs(pitch_error(y, mid, note["midi"])-pitch_error(z, mid, note["midi"])))
            assert all(u == v if flag else abs(u)*10**(-3/20)-.5 <= abs(v) <= abs(u)
                       for flag, u, v in zip(protected, y, z, strict=True))
            assert all(not flag or u == v for flag, u, v in zip(protected, original, mixed, strict=True))
    print(len(rows), untouched, list(map(mean, zip(*rows))), list(map(max, zip(*rows))), max(pitch))
    assert len(rows) == 21 and untouched == 91 and max(pitch) < .5


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
