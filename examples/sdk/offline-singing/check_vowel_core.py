"""Compare brief y with same-pitch i, y and ɛ references before and after overlap."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_brief_overlap import phrase
from check_join import rms
from check_legato import matched
from check_mixed_entries import frequency
from check_nasal_n import amplitude
from check_unrounded_ku import singer
from check_voice_choices import encode
from check_vowel_level import probe
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def short_score(ticks):
    score = json.loads(phrase(True))
    clip = score["tracks"][0]["clips"][0]
    events = clip["vocalPerformances"][0]["phonemeEvents"]
    for left, gate in ((clip["notes"][2], clip["notes"][3]), (events[4], events[5])):
        left["duration"] += 48-ticks
        gate.update(start=3840-ticks, duration=ticks)
    return encode(score)


def spectrum(x, hz, width):
    center = width//2
    span = min(480, width//3)
    v = [amplitude(x[center-span:center+span], hz*k) for k in range(1, 9)]
    return [a/math.hypot(*v) for a in v]


def sample(job, profile, midi, width, ref=None):
    # The control holds a single tract across both gates. The oscillator,
    # attack, first note and measurement window are identical in each pair.
    left, right = job["phonemes"][-2:]
    a, b = job["notes"][-2:]
    start = right["startFrame"]-width
    notes = [dict(a, midi=midi+2, startFrame=start), dict(b, midi=midi, endFrame=start+width+4800)]
    phones = [dict(left, startFrame=start, symbol=ref or left["symbol"]),
              dict(right, endFrame=start+width+4800, symbol=ref or right["symbol"])]
    shape = dict(job["pcm"], startFrame=start, frameCount=width+4800)
    trial = dict(job, notes=notes, phonemes=phones, pcm=shape, pitchCurves=[])
    raw = base64.b64decode(render(trial, job["capabilities"], profile)["audio"])
    return struct.unpack(f"<{len(raw)//2}h", raw)


def verify(root):
    fixed = singer("extended")

    def save(label, cmd, data, prior=None):
        return run(data, root / label, fixed, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    data = short_score(24)
    (root / "short.ostf").write_bytes(data)
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = singer(name)+["--vowel-blend", "--short-vowels", "--vowel-level", "--brief-overlap"]
        old = name+"-before"
        save(old, cmd, data)
        cmd.append("--vowel-core")
        reports = save(name, cmd, data, old)
        assert [r["mode"] for r in reports] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        for key in ("sourceSha256", "phonemes", "units", "notes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == control[key]
        assert previous(root / name, 1) == previous(root / old, 1)
        assert (states[5]["frame"], states[6]["frame"]) == (202800, 204000)
        split = 204000-job["pcm"]["startFrame"]
        assert a[:split-1200] == b[:split-1200] and max(map(abs, b)) < 32767
        assert abs(frequency(b, split+4800, 440)-440) < 1

        def edge(x):
            return [round(rms(x[j:j+240])) for j in range(split-1200, split+720, 240)]

        # Keep the preceding i and the exact checkpoint. Change only the
        # upcoming vowel to y to establish the sustained reference.
        held = dict(job["phonemes"][6], symbol="y", endFrame=208800)
        shape = dict(job["pcm"], startFrame=202800, frameCount=6000)
        trial = dict(job, resume=states[5], pcm=shape, phonemes=[job["phonemes"][5], held])
        raw = base64.b64decode(render(trial, job["capabilities"], profile)["audio"])
        ref = spectrum(struct.unpack_from("<1200h", raw), 493.883, 1200)
        distances = [math.dist(ref, spectrum(x[split-1200:split], 493.883, 1200)) for x in (a, b)]
        assert distances[1] < distances[0]
        values = dict(levels=[edge(a), edge(b)], connected=distances)
        old_levels, new_levels = values["levels"]
        assert min(new_levels) > 500 and max(new_levels) < .85*max(old_levels)
        assert max(abs(20*math.log10(x/y)) for x, y in zip(new_levels, new_levels[1:])) < 4
        print(name, values, flush=True)
        for i in (5, 6):
            offset = states[i]["frame"]-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=states[i]["frame"], frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            result = render(part, job["capabilities"], profile)
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[i:]
        for ms in (25, 35, 40, 50):
            width = ms*48
            rows = []
            for midi in (57, 62, 65, 69, 72):
                hz = 440*2**((midi+2-69)/12)
                refs = [spectrum(sample(job, profile, midi, width, s), hz, width) for s in "iyɛ"]
                x, y = (sample(j, profile, midi, width) for j in (control, job))
                original, core = (spectrum(z, hz, width) for z in (x, y))
                errors = [math.dist(core, ref) for ref in refs]
                prior = math.dist(original, refs[1])
                if ms == 50:
                    assert x == y
                else:
                    assert errors[1] < prior and errors[1] < min(errors[0], errors[2])
                rows.append(dict(midi=midi, before=prior, distances=errors))
            values[str(ms)] = rows
            print(ms, sum(r["before"] for r in rows)/5, sum(r["distances"][1] for r in rows)/5, flush=True)
        for guard in ("left", "right", "gap"):
            assert probe(control, profile, 65, 1200, guard) == probe(job, profile, 65, 1200, guard)
        tiny = dict(job["phonemes"][6], endFrame=204240)
        shape = dict(job["pcm"], startFrame=202800, frameCount=1440)
        trial = dict(job, pcm=shape, phonemes=[job["phonemes"][5], tiny])
        outputs = [render(dict(trial, capabilities=c), c, profile)["audio"]
                   for c in (control["capabilities"], job["capabilities"])]
        assert outputs[0] == outputs[1]
        metrics[name] = values
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 4
    changed = encode(edited)
    modes = save("partial", cmd, changed, name)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified short vowel spectra, unchanged 50 ms controls, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
