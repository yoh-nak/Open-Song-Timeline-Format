"""Probe held /e/ at intermediate pitches and release depths from a saved vowel boundary."""
import base64
from pathlib import Path
import sys

from check_final_e import balance
from check_held_release import PROFILES, compare, db, encode, previous, render, samples, suffix


def pair(root, name, midi, ms, curve=False, phase=0.):
    job, _, states = previous(root/name, 0)
    part = suffix(job, states[13], 13)
    end = 76800+48*ms
    note = dict(job["notes"][-1], midi=midi, endFrame=end)
    part.update(notes=job["notes"][:-1]+[note],
                phonemes=[dict(part["phonemes"][0], endFrame=end)],
                pcm=dict(part["pcm"], frameCount=ms*48))
    if curve:
        part["pitchCurves"] = [dict(targetNoteId=note["id"], interpolation="linear",
                                    points=[dict(frame=note["startFrame"], value=-10),
                                            dict(frame=end, value=15)])]
    caps = dict(job["capabilities"], pulsePhaseCycles=phase)
    assert caps["clearFinalE"] and "-cleare4" in caps["engineId"]
    replies = [render(part, config, PROFILES[name])
               for config in (dict(caps, clearFinalE=False), caps)]
    assert replies[0]["checkpoints"] == replies[1]["checkpoints"]
    x, y = [samples(base64.b64decode(r["audio"])) for r in replies]
    assert len(x) == len(y) == ms*48+480 and max(map(abs, y)) < 32767
    assert x[:(ms-260)*48] == y[:(ms-260)*48]
    assert (x == y) == (curve or ms <= 600)
    if curve:
        plain = render(dict(part, pitchCurves=[]), caps, PROFILES[name])
        assert plain["audio"] != replies[1]["audio"]
    return x, y


def metrics(x, y, ms):
    blocks = range((ms-300)*48, ms*48, 2400)
    shift = max(abs(db(x[j:j+2400])-db(y[j:j+2400])) for j in blocks)
    steps = [balance(v[-2880:-480])-balance(v[-5280:-2880]) for v in (x, y)]
    return steps, shift


def probe(root, output, name, midi, ms, curve=False):
    x, y = pair(root, name, midi, ms, curve)
    steps, shift = metrics(x, y, ms)
    assert shift < 1 and abs(steps[1]) < 3.5
    if x != y:
        compare(output/f"{name}-{midi}-{ms}.wav", (x, y))
    print(name, midi, ms, curve, *(round(v, 2) for v in (*steps, shift)), flush=True)
    return dict(profile=name, midi=midi, ms=ms, curve=curve, steps=steps, maxLevelShift=shift)


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for name in ("compact", "extended"):
        for midi in (52, 54, 56, 58, 60):
            rows.append(probe(root, output, name, midi, 850))
        for ms in (600, 675, 725, 775, 1200):
            rows.append(probe(root, output, name, 56, ms))
        rows.append(probe(root, output, name, 56, 850, True))
    (output/"sweep.json").write_bytes(encode(rows))


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
