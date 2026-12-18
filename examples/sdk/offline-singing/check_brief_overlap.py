"""Compare a 50 ms y after silence and in a connected i y ɛ sequence."""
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
from check_vowel_level import probe
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def phrase(linked):
    score = json.loads(SCORE)
    clip = score["tracks"][0]["clips"][0]
    events = clip["vocalPerformances"][0]["phonemeEvents"]
    for previous_gate, gate in ((clip["notes"][2], clip["notes"][3]), (events[4], events[5])):
        if linked:
            previous_gate["duration"] += 912
        gate.update(start=3792, duration=48)
    return encode(score)


def connected(job, profile, midi):
    # Precede the same 50 ms and 100 ms pair as the isolated probe with 120 ms of i.
    i, y, e = job["phonemes"][-3:]
    p, a, b = job["notes"][-3:]
    edge = e["startFrame"]
    start = edge-2400
    origin = start-5760
    notes = [dict(p, midi=midi+3, startFrame=origin, endFrame=start),
             dict(a, midi=midi+2, startFrame=start), dict(b, midi=midi, endFrame=edge+4800)]
    phones = [dict(i, startFrame=origin, endFrame=start), dict(y, startFrame=start),
              dict(e, endFrame=edge+4800)]
    shape = dict(job["pcm"], startFrame=origin, frameCount=edge+4800-origin)
    trial = dict(job, notes=notes, phonemes=phones, pcm=shape, pitchCurves=[])
    raw = base64.b64decode(render(trial, job["capabilities"], profile)["audio"])
    return struct.unpack(f"<{len(raw)//2}h", raw)[5760:]


def verify(root):
    fixed = singer("extended")

    def save(label, cmd, data, prior=None):
        return run(data, root / label, fixed, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    for name, linked in (("extended", False), ("compact-wide", True)):
        profile = PROFILES[name]
        data = phrase(linked)
        (root / (name+".ostf")).write_bytes(data)
        cmd = singer(name)+["--vowel-blend", "--short-vowels", "--vowel-level"]
        old = name+"-long"
        save(old, cmd, data)
        cmd.append("--brief-overlap")
        modes = save(name, cmd, data, old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        assert previous(root / name, 1) == previous(root / old, 1)
        for key in ("sourceSha256", "phonemes", "units", "notes", "tempos", "pitchCurves", "pcm"):
            assert job[key] == control[key]
        assert (states[5]["frame"], states[6]["frame"]) == (201600, 204000)
        split = 204000-job["pcm"]["startFrame"]
        assert a[:split-1440] == b[:split-1440] and max(map(abs, b)) < 32767
        if not linked:
            assert not any(b[split-48000:split-2400])
        assert rms(b[split-1920:split-720]) > 500
        assert abs(frequency(b, split+4800, 440)-440) < 1
        values = {"phrase": [levels(x, split)["excessDb"] for x in (a, b)]}
        assert values["phrase"][1] < .8*values["phrase"][0]
        print(name, values, flush=True)
        for i in (5, 6):
            frame = states[i]["frame"]
            offset = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            result = render(part, job["capabilities"], profile)
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[i:]
        for label in ("isolated", "connected"):
            rows = []
            for midi in (57, 62, 65, 69, 72):
                x, y = (connected(j, profile, midi) if label == "connected" else probe(j, profile, midi, 2400)
                        for j in (control, job))
                assert x[:960] == y[:960]
                if midi == 57:
                    assert x == y
                rows.append([midi, levels(x, 2400)["excessDb"], levels(y, 2400)["excessDb"]])
            values[label] = rows
            print(name, label, [sum(row[k] for row in rows)/5 for k in (1, 2)], flush=True)
            assert sum(row[2] for row in rows) < sum(row[1] for row in rows)
        for guard in ("gap", "left", "right"):
            assert probe(control, profile, 69, 2400, guard) == probe(job, profile, 69, 2400, guard)
        for width in (1440, 2880, 5760):
            assert probe(control, profile, 69, width) == probe(job, profile, 69, width)
        changes = {}
        for width in (1441, 1920, 2400, 2640, 2879, 2880):
            x, y = (probe(job, profile, 69, n) for n in (width-1, width))
            changes[width] = rms([u-v for u, v in zip(x[:width-1], y[:width-1])])
        values["deltaRms"] = changes
        print("one frame", max(changes.values()), flush=True)
        assert max(changes.values()) < 50
        # Repeat with the same singer and the opposite entry, keeping the
        # next note at the very same frame and reusing the untouched harmony.
        alt = name+"-alternate"
        alt_data = phrase(not linked)
        modes = save(alt+"-long", cmd[:-1], alt_data, old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        modes = save(alt, cmd, alt_data, name)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        before, after = matched(root, (alt+"-long", alt)).values()
        values["alternate"] = [levels(x, split)["excessDb"] for x in (before, after)]
        print(alt, values["alternate"], flush=True)
        # The source digest changes when the preceding note is lengthened.
        # The unchanged harmony keeps its samples and checkpoint sequence.
        lower, raw, points = previous(root / alt, 1)
        original, old_raw, old_points = previous(root / name, 1)
        assert lower["sourceSha256"] != original["sourceSha256"]
        assert (raw, points) == (old_raw, old_points)
        metrics[name] = values
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] -= 2
    changed = encode(edited)
    modes = save("partial", cmd, changed, name)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified isolated and connected short vowels, guards, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
