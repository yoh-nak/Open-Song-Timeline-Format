"""Measure descending i/u after the full lead-in, including its filter state."""
import base64
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_back_step import back_step
from check_front_join import span
from check_front_step import center_error, pair
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import COMPACT_WIDE, EXTENDED, render
from mixed_entries import BASE, FULL, LINE, OPTIONS
from negotiate import _plan_voice, _project_score, run
from reuse import previous


def sing_line(score, folder, name, prior=None):
    # Opt both profiles into the same short-vowel controls. Leave the
    # regular extended host route and the chorus unchanged.
    command = BASE+[name]+OPTIONS+LINE+["--short-vowels", "--brief-overlap",
                                       "--vowel-core", "--short-close-support"]
    return run(score, folder, FULL, routes={"voice.lead": command}, strict=True,
               mix=True, reuse=prior)


def verify(output, root, name, profile, pitch):
    score = back_step(pitch, 48, 2)
    (output/f"{name}.ostf").write_bytes(score)
    sing_line(score, root/"base", name)
    job, data, states = previous(root/"base", 0)
    origin = job["pcm"]["startFrame"]
    caps = job["capabilities"]
    assert caps["backArrival"]
    old = render(job, dict(caps, backArrival=False), profile)
    before, after = samples(base64.b64decode(old["audio"])), samples(data)
    assert len(before) == len(after)
    edge = 111600-origin
    assert before[:108000-origin] == after[:108000-origin]
    assert span(after, edge) < span(before, edge)
    print(name, "full", span(before, edge), span(after, edge), flush=True)
    compare(output/f"{name}.wav", [x[:114000-origin+7200] for x in (before, after)])
    for i in (4, 5, 6):
        tail = render(suffix(job, states[i], i), caps, profile)
        assert base64.b64decode(tail["audio"]) == data[2*(states[i]["frame"]-origin):]
        assert tail["checkpoints"] == states[i:]

    # Only the pitch and duration of the final three notes vary. Resume at
    # the first /i/ using the state accumulated during the preceding lyrics.
    rows = []
    for midi in range(pitch-1, pitch+2):
        for ticks in (24, 48):
            for step in (1, 2, 3, -2):
                requests, exp = _project_score(back_step(midi, ticks, step), (), None, False)
                plan, _ = _plan_voice(requests[0], caps, {}, {}, exp, True, False)
                assert plan["phonemes"][:4] == job["phonemes"][:4]
                part = suffix(plan, states[4], 4)
                a, b = pair(part, caps, profile, "backArrival")
                if (midi, ticks, step) == (pitch, 48, 2):
                    assert b == after[108000-origin:] and a == before[108000-origin:]
                if step not in (1, 2) or midi > pitch:
                    assert a == b
                if a == b:
                    continue
                assert abs(center_error(b, 3600+ticks*25, midi)) <= 15
                rows.append([span(x, k) for k in (3600, 3600+ticks*50) for x in (a, b)])
    means = [sum(col)/len(rows) for col in zip(*rows)]
    print(name, len(rows), means, "largest increases",
          [max(r[i+1]-r[i] for r in rows) for i in (0, 2)], flush=True)
    assert len(rows) == (8 if name == "compact-wide" else 4)
    assert means[1] < .75*means[0]
    assert means[3] < means[2]+.2

    edit = back_step(pitch, 48, 2, True)
    modes = sing_line(edit, root/"edit", name, root/"base")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing_line(edit, root/"fresh", name)
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert previous(root/"edit", 1)[1] == previous(root/"base", 1)[1]
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    for name, profile, pitch in (("compact-wide", COMPACT_WIDE, 78), ("extended", EXTENDED, 76)):
        with TemporaryDirectory() as temp:
            verify(output, Path(temp), name, profile, pitch)
