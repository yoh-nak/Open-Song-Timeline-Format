"""Measure timed k at phrase onset and between sung vowels."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_nasal_closure import CLOSE
from check_nasal_n import longer_phrase, word
from check_voice_choices import encode
from continuous import EXTENDED, K_RELEASE, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

VELAR = CLOSE + ["--velar-k"]


def voice():
    score = longer_phrase()
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "きみのこえ"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "きみのこえ", "キミノコエ",
                                     ("ki", "mi", "no", "ko", "e"), strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for index, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        if index == 0:
            events[1]["duration"] -= 120
            events.insert(2, dict(events[2], id="m.before.i", start=840, duration=120))
        for event, symbol in zip(events, "kiminokoe" if index == 0 else "iiooe", strict=True):
            event["symbol"] = symbol
    return encode(score)


def koko(ticks):
    score = word("n")
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ここ"
    for unit in score["lyrics"]["units"]:
        unit.update(text="こ", pronunciation="コ")
        unit["phonetics"][0]["symbols"] = ["k", "o"]
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for event, symbol in zip(events, "koko", strict=True):
        event["symbol"] = symbol
    events[1]["duration"] = events[2]["start"] = 1320-ticks
    events[2]["duration"] = ticks
    return encode(score)


def verify(root):
    source = voice()
    (root / "voice.ostf").write_bytes(source)

    def save(label, data=source, engine=VELAR, prior=None, strict=True):
        return run(data, root / label, CLOSE, routes={"voice.lead": engine}, strict=strict, mix=True,
                   reuse=root / prior if prior else None)

    try:
        save("blocked", engine=CLOSE)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 2
        assert all(p["symbol"] == "k" for p in exc.report["voices"][0]["unsupported"])
    else:
        raise AssertionError("unexpected k support")
    save("silence", engine=CLOSE, strict=False)
    modes = save("voice", prior="silence")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("silence", "voice")).values()
    job, pcm, states = previous(root / "voice", 0)
    assert previous(root / "voice", 1)[1] == previous(root / "silence", 1)[1]
    origin = job["pcm"]["startFrame"]
    results = {}
    for i, start, end in [(0, 21000, 24000), (6, 150000, 156000)]:
        consonant, vowel = job["phonemes"][i:i+2]
        assert consonant["symbol"] == "k" and consonant["startFrame"] == start
        assert consonant["endFrame"] == vowel["startFrame"] == end
        split = end-origin
        burst = split-min(K_RELEASE, (end-start)//2)
        closure = rms(new[burst-480:burst])
        release = rms(new[burst:burst+240])
        air = rms(new[split-480:split])
        print(start, burst+origin, closure, release, air, flush=True)
        assert not any(old[burst:split]) and closure < 50 and release > 1.3*air and air > 200
        results[vowel["symbol"]] = dict(burstFrame=burst+origin, closure=closure, burst=release, air=air)
        shape = dict(job["pcm"], startFrame=end, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[i+1], pcm=shape, phonemes=job["phonemes"][i+1:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
    (root / "measurements.json").write_bytes(encode(results))
    compact = COMPACT + ["--glottal", "--velar-k"]
    for ticks in (4, 120):
        label = f"k-{ticks}"
        save(label, koko(ticks), compact)
        request, audio, _ = previous(root / label, 0)
        split = 78000-request["pcm"]["startFrame"]
        samples = struct.unpack(f"<{len(audio)//2}h", audio)
        assert request["phonemes"][-1]["startFrame"] == 78000
        assert any(samples[split-25*ticks:split])
        assert abs(pitch(samples, split+4800)-349.23) < .5
    changed = json.loads(source)
    changed["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 2
    edited = encode(changed)
    reports = save("partial", edited, prior="voice")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    save("fresh", edited)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("Strict diagnostics, two resumes, compact gates and exact mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
