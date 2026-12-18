"""Compare bare vowel attacks after silence and across continuous notes."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_bilabial import LIPS, winter
from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_soft_ending import SOFT_END
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import run
from reuse import previous

ENTRY = SOFT_END + ["--vowel-entry"]


def song():
    score = json.loads(winter("ɸ"))
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ああ、あまい"
    for unit, text, kana, phones in zip(score["lyrics"]["units"], "あああまい", "アアアマイ",
                                        ("a", "a", "a", "ma", "i"), strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(phones)
    for index, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        events[:] = [e for e in events if e["symbol"] not in ("ɸ", "s")]
        for event, symbol in zip(events, "aaamai" if index == 0 else "aaaai", strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    source = song()
    (root / "amai.ostf").write_bytes(source)

    def save(name, data=source, engine=ENTRY, prior=None, **opts):
        return run(data, root / name, LIPS, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None, **opts)

    save("direct", engine=SOFT_END)
    modes = save("entry", prior="direct")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("direct", "entry")).values()
    job, pcm, states = previous(root / "entry", 0)
    control = previous(root / "direct", 0)[0]
    assert previous(root / "direct", 1)[1] == previous(root / "entry", 1)[1]
    for key in ("notes", "phonemes", "pcm", "pitchCurves", "tempos"):
        assert control[key] == job[key]
    assert states[0]["state"] == states[2]["state"] != states[1]["state"]
    origin = job["pcm"]["startFrame"]
    assert not any(new[102000-origin:108000-origin])
    results = {}
    for frame in (24000, 108000):
        start = frame-origin
        def change(lo, hi):
            a, b = (rms(x[start+lo*48:start+hi*48]) for x in (old, new))
            return 20*math.log10(b/a)
        a, b = (pitch(x, start+3840, 2400) for x in (old, new))
        v = dict(firstDb=change(0, 10), settledDb=change(80, 130), cents=1200*math.log2(b/a))
        print(frame, v, flush=True)
        assert v["firstDb"] < -4 and abs(v["settledDb"]) < 1 and abs(v["cents"]) < 1
        results[frame] = v
    (root / "measurements.json").write_bytes(encode(results))
    for i in (1, 2):
        start = states[i]["frame"]
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-start+origin)
        part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
        answer = render(part, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*(start-origin):]
        assert answer["checkpoints"] == states[i:]
    save("zero", start_frame=0)
    assert previous(root / "zero", 0)[1][2*origin:] == pcm
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][2]["pitch"] -= 2
    changed = encode(edited)
    reports = save("partial", changed, prior="entry")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    for label, data in [("consonant", winter("ɸ")), ("short-gap", song())]:
        if label == "short-gap":
            score = json.loads(data)
            events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            events[1]["duration"] = 936  # 25 ms before the third vowel
            data = encode(score)
        save(label, data)
        save(label+"-control", data, SOFT_END)
        cut = 0 if label == "consonant" else 2*(108000-origin)
        assert previous(root / label, 0)[1][cut:] == previous(root / (label+"-control"), 0)[1][cut:]
    print("Bare and connected vowels, consonants, gap, origin, resumes and exact mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
