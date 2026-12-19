"""Compare an uninterrupted hold with explicit pulses in the same lyric."""
import base64
import json
import math
from pathlib import Path
import sys

from check_join import rms
from check_moon import command, encode, lead_choices
from check_palatal_flow import compare, samples
from check_phrase_holds import song
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from check_vibrato_level import pitch_cents
from continuous import PROFILES, _hold_attack, render
from duet_preview import read_stem, save
from negotiate import run
from reuse import previous

MARKS = ["--hold-attack", "lead.n1.p1.hold2", "--hold-attack", "lead.n14.p1.hold1"]
FLAGS = ["--oral-opening", "--vibrato-level", "--vibrato-join"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    data = song()
    changed = json.loads(data)
    notes = changed["tracks"][0]["clips"][0]["notes"]
    next(n for n in notes if n["id"] == "lead.n14.hold1")["pitch"] -= 3
    for label, prior in (("hold", None), ("pulse", "hold"), ("edit", "pulse"), ("fresh", None)):
        source = data if label in ("hold", "pulse") else encode(changed)
        (root / (label+".ostf")).write_bytes(source)
        engine = command("compact", True)+FLAGS+([] if label == "hold" else MARKS)
        reports = run(source, root / label, command("compact-wide", True)+FLAGS+["--vibrato-rate", "5.75"],
                      routes={"voice.lead": engine}, strict=True, mix=True,
                      voice_choices={"voice.lead": lead_choices(source)}, reuse=root / prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(label, modes, flush=True)
        assert modes == {"pulse": ["full", "reused"], "edit": ["partial", "reused"]}.get(label, ["full", "full"])


def verify(root):
    assert (root / "hold.ostf").read_bytes() == (root / "pulse.ostf").read_bytes() == song()
    control, raw, _ = previous(root / "hold", 0)
    job, pcm, states = previous(root / "pulse", 0)
    assert control["pcm"] == job["pcm"] and job["pcm"]["startFrame"] == 21600
    assert previous(root / "hold", 1) == previous(root / "pulse", 1)
    assert job["capabilities"]["engineId"] != control["capabilities"]["engineId"]
    x, y = samples(raw), samples(pcm)
    assert len(x) == len(y) == 406080
    notes = {n["id"]: n for n in job["notes"]}
    assert pulse_positions(control, raw, "compact") == pulse_positions(job, pcm, "compact")
    cursor = 0
    for frame, midi in ((67200, 67), (251700, 65)):
        index = next(i for i, p in enumerate(job["phonemes"]) if p["startFrame"] == frame)
        left, right = job["phonemes"][index-1:index+1]
        assert right["id"] in MARKS and _hold_attack(left, right, notes, {})
        for fields in (dict(unit_id="other"), dict(symbol="a"), dict(namespace="private"),
                       dict(startFrame=frame+1), dict(endFrame=frame+4799)):
            assert not _hold_attack(left, dict(right, **fields), notes, {})
        assert not _hold_attack(left, right, notes, {right["resolvedNoteId"]: []})
        split = frame-21600
        assert x[cursor:split-864] == y[cursor:split-864]
        cursor = split+1344
        levels = []
        for ms in (-18, -4, 0, 24):
            start = split+ms*48
            a, b = (rms(v[start:start+192]) for v in (x, y))
            assert b > 100
            levels.append(20*math.log10(b/a))
        assert min(levels[0], levels[-1]) > -.3 and all(-5.3 < v < -4 for v in levels[1:3])
        old, new = (pitch_cents(v, split-620*48, midi) for v in (x, y))
        delta = max(abs(a-b) for a, b in zip(old, new))
        print(frame, levels, delta, flush=True)
        # The period fit is sensitive to the level ramp. Phase is checked exactly above.
        assert all(abs(v) < 25 for v in new)
        assert states[index]["frame"] == frame
        result = render(suffix(job, states[index], index), job["capabilities"], PROFILES["compact"])
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[index:]
    assert x[cursor:] == y[cursor:]
    mixes = [read_stem(root / label / "mix.wav") for label in ("hold", "pulse")]
    compare(root / "lead.wav", [x, y])
    compare(root / "duet.wav", mixes)
    assert tuple(save(root / "pulse", phrase_unison=True)) == mixes[1]
    assert json.loads((root / "pulse/phrase-unison.json").read_bytes())["regions"] == []
    for i in range(2):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert (root / "edit/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
