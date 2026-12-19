"""Check unequal pitch intervals around /u/ against held vowel spectra."""
import base64
import json
from math import dist
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_back_arrival import sing_line
from check_back_step import back_step
from check_front_join import span
from check_front_step import center_error, pair
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from check_vowel_core import spectrum
from continuous import COMPACT_WIDE, EXTENDED, render
from negotiate import _plan_voice, _project_score
from reuse import previous


def unequal(midi, ticks, step):
    song = json.loads(back_step(midi, ticks, 1))
    song["tracks"][0]["clips"][0]["notes"][-1]["pitch"] = midi+step
    return encode(song)


def sweep(job, states, profile, pitch):
    caps = job["capabilities"]
    rows = []
    for midi in range(pitch-1, pitch+2):
        hz = 440*2**((midi-69)/12)
        for ticks in (24, 48, 60):
            width = ticks*50
            for step in (-2, 2):
                req, exp = _project_score(unequal(midi, ticks, step), (), None, False)
                plan, _ = _plan_voice(req[0], caps, {}, {}, exp, True, False)
                part = suffix(plan, states[4], 4)
                old, new = pair(part, caps, profile, "exitRamp")
                if ticks == 60:
                    assert old == new
                    continue
                # Remove the outgoing transition, leaving the incoming
                # syllable, note pitch and analysis window in place.
                def core(x):
                    return spectrum(x[3600:3600+width], hz, width)

                def held(symbol):
                    phones = [part["phonemes"][0], dict(part["phonemes"][1], symbol=symbol)]
                    control = dict(part, phonemes=phones, pcm=dict(part["pcm"], frameCount=3600+width))
                    return core(samples(base64.b64decode(render(control, caps, profile)["audio"])))

                u, i = held("u"), held("i")
                delta = center_error(new, 3600+width//2, midi)
                row = [span(x, 3600+width) for x in (old, new)]
                row += [dist(core(x), u) for x in (old, new)] + [dist(core(new), i)]
                print(midi, ticks, step, [round(v, 4) for v in row], delta, flush=True)
                assert abs(delta) <= 15
                rows.append(row)
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print("means", means, "closer to u", sum(r[3] < r[4] for r in rows), flush=True)
    assert means[1] < .8*means[0] and means[3] < means[2]
    assert all(r[3] < r[4] and r[1]-r[0] < .1 for r in rows)


def verify(output, root, name, profile, pitch):
    score = unequal(pitch, 48, -2)
    (output/f"{name}.ostf").write_bytes(score)
    sing_line(score, root/"base", name)
    job, data, states = previous(root/"base", 0)
    caps = job["capabilities"]
    origin = job["pcm"]["startFrame"]
    before, after = pair(job, caps, profile, "exitRamp")
    assert after == samples(data)
    edge = 114000-origin
    print(name, span(before, edge), span(after, edge), flush=True)
    assert span(after, edge) < span(before, edge)
    compare(output/f"{name}.wav", [x[:edge+7200] for x in (before, after)])
    for k in (4, 5, 6):
        tail = render(suffix(job, states[k], k), caps, profile)
        assert tail["checkpoints"] == states[k:]
        assert base64.b64decode(tail["audio"]) == data[2*(states[k]["frame"]-origin):]
    sweep(job, states, profile, pitch)
    edit = unequal(pitch, 48, 2)
    reports = sing_line(edit, root/"edit", name, root/"base")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    sing_line(edit, root/"fresh", name)
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert previous(root/"edit", 1)[1] == previous(root/"base", 1)[1]
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    for name, profile, pitch in (("compact-wide", COMPACT_WIDE, 78), ("extended", EXTENDED, 77)):
        with TemporaryDirectory() as temp:
            verify(output, Path(temp), name, profile, pitch)
