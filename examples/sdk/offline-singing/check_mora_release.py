"""Measure a medial ɴ opening into a vowel on two singer profiles."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_mora_nasal import MORA, book
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def forever():
    score = json.loads(book())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "えいえんを"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "えいえんを", "エイエンオ",
                                     "eieɴo", strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = [ipa]
    for track in score["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        events[:] = [e for e in events if e["symbol"] != "h"]
        for event, symbol in zip(events, "eieɴo", strict=True):
            event["symbol"] = symbol
        events[2]["duration"] = 960
    return encode(score)


def reversal(samples, edge):
    levels = [20*math.log10(rms(samples[i:i+480])) for i in range(edge-1920, edge+721, 240)]
    return sum(abs(b-a) for a, b in zip(levels, levels[1:]))-abs(levels[-1]-levels[0])


def probe(job, profile, vowel, width=9600, gap=0):
    nasal, target = job["phonemes"][-2:]
    edge = target["startFrame"]
    start = edge-width-gap
    phones = [dict(nasal, startFrame=start, endFrame=edge-gap),
              dict(target, symbol=vowel, endFrame=edge+4800)]
    shape = dict(job["pcm"], startFrame=start, frameCount=width+gap+4800)
    answer = render(dict(job, pcm=shape, phonemes=phones), job["capabilities"], profile)
    raw = base64.b64decode(answer["audio"])
    return struct.unpack(f"<{len(raw)//2}h", raw)


def verify(root):
    data = forever()
    (root / "forever.ostf").write_bytes(data)

    def save(label, cmd, prior=None, source=data):
        return run(source, root / label, MORA, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    prior = None
    reference = None
    for name in ("extended", "compact"):
        profile = PROFILES[name]
        cmd = MORA.copy()
        cmd[cmd.index("extended")] = name
        old = name+"-sweep"
        modes = save(old, cmd, prior)
        if prior:
            assert [r["mode"] for r in modes] == ["full", "reused"]
        cmd.append("--mora-release")
        modes = save(name, cmd, old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        if reference is None:
            reference = control
        else:
            assert pcm != previous(root / prior, 0)[1]
        for key in ("sourceSha256", "units", "notes", "pitchCurves", "phonemes", "tempos", "pcm"):
            assert job[key] == control[key] == reference[key]
        assert previous(root / name, 1) == previous(root / "extended-sweep", 1)
        frame = job["phonemes"][-1]["startFrame"]
        assert frame == previous(root / name, 1)[0]["phonemes"][-1]["startFrame"] == 204000
        split = frame-job["pcm"]["startFrame"]
        assert a[:split-1152] == b[:split-1152] and a[split-1152:split] != b[split-1152:split]
        assert max(map(abs, b)) < 32767
        values = dict(phrase=[reversal(x, split) for x in (a, b)],
                      hz=[pitch(b, split+k, 2400) for k in (-43200, 4800)])
        print(name, values, flush=True)
        assert values["phrase"][1] < .6*values["phrase"][0]
        assert abs(values["hz"][0]-369.99) < 1 and abs(values["hz"][1]-329.63) < 1
        for vowel in "aiueo":
            x, y = (probe(j, profile, vowel) for j in (control, job))
            values[vowel] = [reversal(z, 9600) for z in (x, y)]
            print(vowel, values[vowel], flush=True)
            if vowel in "iu":
                assert x == y
            else:
                assert values[vowel][1] < values[vowel][0]
        for width, gap in ((240, 0), (9600, 1)):
            assert probe(control, profile, "o", width, gap) == probe(job, profile, "o", width, gap)
        metrics[name] = values
        shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
        part = dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:])
        result = render(part, job["capabilities"], profile)
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[-1:]
        prior = name
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    changed = encode(edited)
    modes = save("partial", cmd, prior, changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, source=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified nasal release, two profiles, five vowels, resume and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
