"""Check periodic energy emerging from k and s in a rapid Japanese phrase."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import wave

from check_join import rms
from check_legato import matched
from check_unrounded_ku import singer, unrounded
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def shadow():
    score = json.loads(unrounded())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "かくすかげ"
    syllables = ("ka", "kɯ", "sɯ", "ka", "ɡe")
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "かくすかげ", "カクスカゲ",
                                     syllables, strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for index, track in enumerate(score["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        perf["pitchCurves"][0]["points"][-1]["at"] = 480
        events = perf["phonemeEvents"]
        vowels = [e for e in events if e["symbol"] not in ("k", "ɡ")]
        events.clear()
        for i, (note, event, ipa, at, length) in enumerate(zip(
                clip["notes"], vowels, syllables, (0, 480, 600, 720, 840),
                (480, 120, 120, 120, 720), strict=True)):
            note.update(start=at, duration=length)
            if not index:
                events.append(dict(event, id=f"attack.{i}", start=at-80, duration=80, symbol=ipa[0]))
            events.append(dict(event, start=at, duration=length-(80 if not index and i < 4 else 0),
                               symbol=ipa[1]))
    return encode(score)


def periodicity(samples, start, midi):
    # Normalized correlation one written period apart over an 8 ms window.
    lag = round(48000/(440*2**((midi-69)/12)))
    a = samples[start:start+384]
    b = samples[start+lag:start+lag+384]
    return sum(x*y for x, y in zip(a, b))/(math.hypot(*a)*math.hypot(*b))


def stable_window(samples, start, midi):
    # Window start, not a sample-accurate estimate of first voicing.
    values = [periodicity(samples, start+i*48, midi) for i in range(18)]
    return next(i for i in range(15) if min(values[i:i+4]) > .95)


def compare(root, old, name, origin):
    # Fade cut points away from the test syllables and match the excerpts
    # separately so that long notes outside the loop cannot bias the comparison.
    clips = []
    for label in (old, name):
        with wave.open(str(root / (label+".wav")), "rb") as track:
            track.setpos(30000-origin)
            x = struct.unpack("<36000h", track.readframes(36000))
        clips.append([v*min(1., i/240, (35999-i)/240) for i, v in enumerate(x)])
    target = min(map(rms, clips))
    with wave.open(str(root / (name+"-ab.wav")), "wb") as out:
        out.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        for clip in clips*2:
            scale = target/rms(clip)
            samples = [round(v*scale) for v in clip]
            assert abs(rms(samples)-target) < 1 and samples[0] == samples[-1] == 0
            out.writeframes(struct.pack("<36000h", *samples))
            out.writeframes(bytes(24000))


def verify(root):
    data = shadow()
    (root / "shadow.ostf").write_bytes(data)
    fixed = singer("extended")

    def save(label, cmd, prior=None, source=data):
        return run(source, root / label, fixed, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    for name in ("extended", "compact-wide"):
        cmd = singer(name)
        old = name+"-before"
        save(old, cmd)
        cmd.append("--quick-voicing")
        reports = save(name, cmd, old)
        assert [r["mode"] for r in reports] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        lower = previous(root / name, 1)
        assert lower == previous(root / old, 1)
        for key in ("sourceSha256", "units", "phonemes", "notes", "tempos", "pitchCurves", "pcm"):
            assert job[key] == control[key]
        origin = job["pcm"]["startFrame"]
        assert a[:36000-origin] == b[:36000-origin] and max(map(abs, b)) < 32767
        compare(root, old, name, origin)
        values = []
        for i, frame in enumerate((36000, 42000, 48000), 1):
            consonant, vowel = job["phonemes"][2*i:2*i+2]
            assert consonant["endFrame"] == vowel["startFrame"] == lower[0]["phonemes"][i]["startFrame"] == frame
            assert vowel["endFrame"] == frame+2000
            assert frame-consonant["startFrame"] == (2000 if i == 1 else 4000)
            split = frame-origin
            midi = job["notes"][i]["midi"]
            row = dict(frame=frame, early=[periodicity(x, split+144, midi) for x in (a, b)],
                       body=[periodicity(x, split+720, midi) for x in (a, b)],
                       rms=[round(rms(x[split:split+480])) for x in (a, b)])
            row["windowMs"] = [stable_window(x, split, midi) for x in (a, b)]
            assert row["windowMs"][1] < row["windowMs"][0]
            assert row["early"][1] > row["early"][0] and min(row["body"]) > .99
            assert 0 < row["rms"][1] < 2*row["rms"][0]
            print(name, row, flush=True)
            values.append(row)
            offset = states[2*i+1]["frame"]-origin
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[2*i+1], pcm=shape, phonemes=job["phonemes"][2*i+1:])
            result = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[2*i+1:]
            # Start at the exact same checkpoint in both engines to isolate
            # the duration guard from the changed power of earlier syllables.
            for width in (480, 4320, 7200):
                shape = dict(job["pcm"], startFrame=frame, frameCount=width)
                part = dict(job, resume=states[2*i+1], pcm=shape,
                            phonemes=[dict(vowel, endFrame=frame+width)])
                outputs = [render(dict(part, capabilities=c), c, PROFILES[name])["audio"]
                           for c in (control["capabilities"], job["capabilities"])]
                assert outputs[0] == outputs[1]
        metrics[name] = values
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 2
    changed = encode(edited)
    modes = save("partial", cmd, name, changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, source=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified rapid vowels, lower alignment, checkpoints and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
