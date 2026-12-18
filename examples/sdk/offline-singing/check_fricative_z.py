"""Verify simultaneous pitch and friction inside a timed IPA z."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_fricative_sh import SH, pair
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_sibilant import band_share
from check_velar_k import voice
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

Z = SH + ["--fricative-z"]


def kaza(ticks=120):
    score = json.loads(pair("s", ticks))
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "かざ"
    unit = score["lyrics"]["units"][1]
    unit.update(text="ざ", pronunciation="ザ")
    unit["phonetics"][0]["symbols"] = ["z", "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = "z"
    return encode(score)


def wind():
    score = json.loads(voice())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "かぜのこえ"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"][:2], "かぜ", "カゼ", ("ka", "ze"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for index, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "kazenokoe" if index == 0 else "aeooe", strict=True):
            event["symbol"] = symbol
    return encode(score)


def fundamental(x, hz):
    angle = math.tau * hz / 48000
    return math.sqrt(2) * abs(sum(v * complex(math.cos(angle*i), math.sin(angle*i))
                                  for i, v in enumerate(x))) / len(x)


def verify(root):
    def save(label, data, engine=Z, prior=None, strict=True):
        return run(data, root / label, SH, routes={"voice.lead": engine}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    data = kaza()
    try:
        save("blocked", data, SH)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "z"
    else:
        raise AssertionError("s support implied z support")
    labels = {"kasa": pair("s"), "kaza": data}
    for label, source in labels.items():
        (root / (label+".ostf")).write_bytes(source)
        save(label, source)
    tracks = matched(root, labels)
    metrics = {}
    for label, x in tracks.items():
        job, pcm, states = previous(root / label, 0)
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
        split = 78000-job["pcm"]["startFrame"]
        hiss = x[split-2640:split-1680]
        hz = pitch(x, split+4800)
        metrics[label] = dict(earlyRms=rms(x[split-4800:split-4080]), highShare=band_share(hiss),
                              frictionRms=rms(hiss), fundamental=fundamental(x[split-4800:split-1200], 349.23), hz=hz)
        print(label, metrics[label], flush=True)
        assert abs(hz-349.23) < .5
        shape = dict(job["pcm"], startFrame=78000, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
    s, z = metrics.values()
    assert z["fundamental"] > max(300, 8*s["fundamental"])
    assert .05 < z["highShare"] < s["highShare"]-.1
    (root / "measurements.json").write_bytes(encode(metrics))
    modes = save("partial", data, prior="kasa")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "kaza", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "kaza/mix.wav").read_bytes()
    compact = COMPACT + ["--glottal", "--velar-k", "--fricative-z"]
    save("short", kaza(4), compact)
    short, raw, _ = previous(root / "short", 0)
    assert "z" in short["capabilities"]["supportedIPA"]
    assert short["phonemes"][-1]["startFrame"] == 78000
    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    assert any(samples[split-200:split]) and abs(pitch(samples, split+4800)-349.23) < .5
    song = wind()
    (root / "wind.ostf").write_bytes(song)
    save("silence", song, SH, strict=False)
    save("wind", song)
    matched(root, ("silence", "wind"))
    assert previous(root / "silence", 1)[1] == previous(root / "wind", 1)[1]
    before, after = (previous(root / label, 0)[0] for label in ("silence", "wind"))
    for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
        assert before[key] == after[key]
    print("Verified voiced friction, short gate, vowel resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
