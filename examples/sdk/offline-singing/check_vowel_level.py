"""Measure y to ɛ at five pitches and two lengths, then resume the full duet."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import SCORE
from check_mixed_entries import frequency
from check_unrounded_ku import singer
from check_voice_choices import encode
from check_vowel_blend import levels
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def probe(job, profile, midi, width, guard=None):
    # Isolate the last pair with two adjacent note gates in the frame domain.
    left, right = job["notes"][-2:]
    a, b = job["phonemes"][-2:]
    edge = b["startFrame"]
    start = edge-width
    notes = [dict(left, midi=midi+2, startFrame=start), dict(right, midi=midi, endFrame=edge+4800)]
    phones = [dict(a, startFrame=start, endFrame=edge-int(guard == "gap")), dict(b, endFrame=edge+4800)]
    curves = []
    if guard in ("left", "right"):
        note = notes[int(guard == "right")]
        curves.append(dict(job["pitchCurves"][0], targetNoteId=note["id"],
                           points=[dict(frame=note["startFrame"], value=20, at=0)]))
    shape = dict(job["pcm"], startFrame=start, frameCount=width+4800)
    trial = dict(job, notes=notes, phonemes=phones, pitchCurves=curves, pcm=shape)
    raw = base64.b64decode(render(trial, job["capabilities"], profile)["audio"])
    return struct.unpack(f"<{len(raw)//2}h", raw)


def verify(root):
    fixed = singer("extended")

    def save(label, cmd, prior=None, data=SCORE):
        return run(data, root / label, fixed, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = singer(name)+["--vowel-blend", "--short-vowels"]
        old = name+"-blend"
        save(old, cmd)
        cmd.append("--vowel-level")
        modes = save(name, cmd, old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control, _, prior = previous(root / old, 0)
        assert states == prior
        assert previous(root / name, 1) == previous(root / old, 1)
        for key in ("sourceSha256", "phonemes", "units", "notes", "tempos", "pitchCurves", "pcm"):
            assert job[key] == control[key]
        origin = job["pcm"]["startFrame"]
        assert a[:156000-origin-1440] == b[:156000-origin-1440]
        values = {}
        for i in (5, 6):
            frame = states[i]["frame"]
            split = frame-origin
            assert a[split-1:split+1] == b[split-1:split+1]
            values[str(frame)] = [levels(x, split)["excessDb"] for x in (a, b)]
            target = 493.883 if i == 5 else 440.
            assert abs(frequency(b, split+4800, target)-target) < 1
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            result = render(part, job["capabilities"], profile)
            assert base64.b64decode(result["audio"]) == pcm[2*split:]
            assert result["checkpoints"] == states[i:]
        assert a[204000-origin:] == b[204000-origin:]
        for guard in ("gap", "left", "right"):
            assert probe(control, profile, 69, 5760, guard) == probe(job, profile, 69, 5760, guard)
        # The CLI combination enables shortVowelSlide as well as vowelLevel.
        # Isolate only the gain stage for the sub-60 ms probe. Keep the
        # independent CLI control for the long probe and full duet above.
        level_control = dict(job, capabilities=dict(job["capabilities"], vowelLevel=False))
        for width in (2400, 5760):
            reference = level_control if width == 2400 else control
            rows = []
            for midi in (57, 62, 65, 69, 72):
                x, y = (probe(j, profile, midi, width) for j in (reference, job))
                assert x[:width-1440] == y[:width-1440] and x[width-1:] == y[width-1:]
                assert all(abs(v) <= abs(u) for u, v in zip(x, y))
                before, after = (levels(z, width)["excessDb"] for z in (x, y))
                assert after <= before+.01
                rows.append([midi, before, after])
            values[str(width)] = rows
            print(name, width, sum(v[1] for v in rows)/5, sum(v[2] for v in rows)/5, flush=True)
            assert sum(v[2] for v in rows) < sum(v[1] for v in rows)
        assert values["204000"][1] < .75*values["204000"][0]
        # Compare the same voiced prefix as a one-frame edit changes the
        # amount of overlap. Neither edge should switch the entire effect on.
        deltas = {}
        for width in (1440, 1441, 2160, 2879, 2880, 2881):
            x, y = (probe(job, profile, 69, n) for n in (width-1, width))
            delta = rms([p-q for p, q in zip(x[:width-1], y[:width-1])])
            deltas[str(width)] = delta
        print(name, deltas, flush=True)
        assert max(deltas.values()) < 100
        values["frameDeltaRms"] = deltas
        metrics[name] = values
        print(name, values["156000"], values["204000"], flush=True)
    edited = json.loads(SCORE)
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 3
    changed = encode(edited)
    modes = save("partial", cmd, name, changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, data=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified overlap levels, curve and gap guards, checkpoints, partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
