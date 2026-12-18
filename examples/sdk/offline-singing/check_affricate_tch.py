"""Contrast t͡s and t͡ɕ on the same vowel, then sing ちいさなて."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_affricate_ts import TS, pair
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT, SCORE
from check_melisma import pitch
from check_nasal_n import longer_phrase
from check_palatal_k import front_ratio
from check_sibilant import band_share
from check_voice_choices import encode
from continuous import EXTENDED, TS_RELEASE, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

TCH = TS + ["--affricate-tch"]


def syllables(palatal, ticks=120):
    score = json.loads(pair("t͡s", ticks, "a"))
    text, reading, symbol = ("ちゃ", "チャ", "t͡ɕ") if palatal else ("つぁ", "ツァ", "t͡s")
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "か"+text
    unit = score["lyrics"]["units"][1]
    unit.update(text=text, pronunciation=reading)
    unit["phonetics"][0]["symbols"] = [symbol, "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = symbol
    return encode(score)


def hand():
    score = longer_phrase()
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ちいさなて"
    phones = (["t͡ɕ", "i"], ["i"], ["s", "a"], ["n", "a"], ["t", "e"])
    for unit, char, reading, ipa in zip(score["lyrics"]["units"], "ちいさなて", "チイサナテ", phones, strict=True):
        unit.update(text=char, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = ipa
    for index, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        if index == 0:
            events[-2]["duration"] -= 120
            events.insert(-1, dict(events[-1], id="t.before.e", start=3720, duration=120))
        symbols = [p for unit in phones for p in unit] if index == 0 else list("iiaae")
        for event, symbol in zip(events, symbols, strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    def save(label, data, engine=TCH, prior=None, strict=True):
        return run(data, root / label, TS, routes={"voice.lead": engine}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    plain, front = syllables(False), syllables(True)
    for label, data in (("katsa", plain), ("kacha", front)):
        (root / (label+".ostf")).write_bytes(data)
    try:
        save("blocked", front, TS)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "t͡ɕ"
    else:
        raise AssertionError("t͡s should not imply t͡ɕ")
    save("legacy", plain, TS)
    save("katsa", plain)
    assert previous(root / "legacy", 0)[1] == previous(root / "katsa", 0)[1]
    modes = save("kacha", front, prior="katsa")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", front)
    assert previous(root / "kacha", 0) == previous(root / "fresh", 0)
    assert (root / "kacha/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    tracks = matched(root, ("katsa", "kacha"))
    metrics = {}
    for label, x in tracks.items():
        job, pcm, states = previous(root / label, 0)
        assert [p["startFrame"] for p in job["phonemes"]] == [21000, 24000, 72000, 78000]
        split = 78000-job["pcm"]["startFrame"]
        noise = x[split-2640:split-1680]
        hz = pitch(x, split+4800)
        metrics[label] = dict(highShare=band_share(noise), earlyDb=front_ratio(x, split),
                              frictionRms=rms(noise), settledHz=hz)
        print(label, metrics[label], flush=True)
        assert rms(noise) > 500 and abs(hz-349.23) < .5
        shape = dict(job["pcm"], startFrame=78000, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
    old, new = tracks.values()
    assert old[:split-TS_RELEASE] == new[:split-TS_RELEASE]
    assert metrics["katsa"]["highShare"] - metrics["kacha"]["highShare"] > .2
    assert metrics["kacha"]["earlyDb"] > metrics["katsa"]["earlyDb"]+6
    assert .65 < metrics["kacha"]["frictionRms"]/metrics["katsa"]["frictionRms"] < 1.5
    (root / "measurements.json").write_bytes(encode(metrics))
    compact = COMPACT + ["--glottal", "--velar-k", "--affricate-tch"]
    save("short", syllables(True, 4), compact)
    short, raw, _ = previous(root / "short", 0)
    assert not {"kʲ", "t͡s"}.intersection(short["capabilities"]["supportedIPA"])
    assert short["phonemes"][-1]["startFrame"] == 78000
    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    assert any(samples[split-130:split]) and abs(pitch(samples, split+4800)-349.23) < .5
    song = hand()
    (root / "hand.ostf").write_bytes(song)
    save("silence", song, TS, strict=False)
    save("hand", song)
    matched(root, ("silence", "hand"))
    assert previous(root / "silence", 1)[1] == previous(root / "hand", 1)[1]
    # The five-language regression score uses no t͡ɕ. Enabling the new
    # inventory on both voices must leave its rendered bytes untouched.
    for label, engine in (("mixed-before", TS), ("mixed-after", TCH)):
        run(SCORE, root / label, engine, strict=True, mix=True)
    assert (root / "mixed-before/mix.wav").read_bytes() == (root / "mixed-after/mix.wav").read_bytes()
    for i in (0, 1):
        assert previous(root / "mixed-before", i)[1] == previous(root / "mixed-after", i)[1]
    print("Diagnostics, legacy ts, compact gate, resumes, exact partial and mixed-language PCM verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
