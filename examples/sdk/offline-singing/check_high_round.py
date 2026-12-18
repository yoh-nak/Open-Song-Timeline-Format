"""Check continuous high bends between front and rounded vowels."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import level
from check_mixed_curve import SUPPORT
from check_rounded_bend import rounded
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def high(jump=0):
    song = json.loads(rounded(jump))
    for note in song["tracks"][0]["clips"][0]["notes"][2:4]:
        note["pitch"] += 8
    return encode(song)


def measure(x, split, midi):
    levels, errors = [], []
    for ms in range(-75, 16, 3):
        target = midi+ms*(.002 if ms < 0 else .001)
        center = split+48*ms
        cents = max(range(100*midi-50, 100*midi+51, 2), key=lambda n: level(x, center, n/100))
        errors.append(abs(cents-100*target))
        levels.append(level(x, center, target))
    return dict(spanDb=max(levels)-min(levels), peakCents=max(errors), db=levels)


def check_window(x, split, midi):
    row = measure(x, split, midi)
    print(midi, row["spanDb"], row["peakCents"], flush=True)
    assert row["spanDb"] < 4
    assert row["peakCents"] < 20
    return row


def probes(job, name):
    result = {}
    for direction in ("forward", "reverse"):
        a, b = "iu" if direction == "forward" else "ui"
        phones = [dict(job["phonemes"][4], startFrame=144000, symbol=a),
                  dict(job["phonemes"][5], endFrame=168000, symbol=b)]
        for midi in (83, 84):
            part = dict(job, phonemes=phones, pcm=dict(job["pcm"], startFrame=144000, frameCount=24000),
                        notes=[dict(n, midi=n["midi"]+midi-84) for n in job["notes"]])
            reply = render(part, job["capabilities"], PROFILES[name])
            result[direction+str(midi)] = check_window(samples(base64.b64decode(reply["audio"])), 12000, midi)
    return result


def verify(root):
    source = high()
    (root / "mixed-bends.ostf").write_bytes(source)
    results = {}
    for name in ("extended", "compact-wide"):
        def save(label, data=source, join=True, prior=None):
            cmd = BASE+[name]+OPTIONS+SUPPORT+["--vowel-blend"]+(["--curve-join"] if join else [])
            return run(data, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, join=False)
        modes = save(name, prior=control)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        old, raw, _ = previous(root / control, 0)
        job, pcm, states = previous(root / name, 0)
        for field in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert old[field] == job[field]
        assert [p["symbol"] for p in job["phonemes"][4:6]] == ["i", "u"]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        split = 156000-origin
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        compare(root / (name+"-ab.wav"), (x, y))
        results[name] = dict(control=measure(x, split, 84), joined=check_window(y, split, 84),
                             probes=probes(job, name))
        part = dict(job, resume=states[5], phonemes=job["phonemes"][5:],
                    pcm=dict(job["pcm"], startFrame=156000, frameCount=job["pcm"]["frameCount"]-split))
        result = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[5:]
        edited = high(jump=1)
        modes = save(name+"-partial", edited, prior=name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        updated = previous(root / (name+"-partial"), 0)
        assert updated == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
        assert updated[1] != pcm
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
