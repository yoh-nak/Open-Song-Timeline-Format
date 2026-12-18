"""Contrast a single timed t͡s with t and s before the same vowel."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_alveolar_t import ALVEOLAR, kata
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_sibilant import band_share
from check_velar_k import voice
from check_voice_choices import encode
from continuous import EXTENDED, TS_RELEASE, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

TS = ALVEOLAR + ["--affricate-ts"]


def pair(symbol, ticks=120, vowel="ɯ"):
    score = json.loads(kata(ticks))
    text, reading = {"s": ("す", "ス"), "t": ("とぅ", "トゥ"), "t͡s": ("つ", "ツ")}[symbol]
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "か"+text
    unit = score["lyrics"]["units"][1]
    unit.update(text=text, pronunciation=reading)
    unit["phonetics"][0]["symbols"] = [symbol, vowel]
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[2]["symbol"], events[3]["symbol"] = symbol, vowel
    return encode(score)


def moon():
    score = json.loads(voice())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "つきのこえ"
    for unit, text, reading, onset, vowel in zip(score["lyrics"]["units"][:2], "つき", "ツキ",
                                                  ("t͡s", "kʲ"), "ɯi", strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = [onset, vowel]
    for i, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, ("t͡s", "ɯ", "kʲ", "i") if i == 0 else ("ɯ", "i")):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    def save(label, data, engine=TS, prior=None, strict=True, mapping=None):
        return run(data, root / label, ALVEOLAR, routes={"voice.lead": engine},
                   strict=strict, mix=True, ipa_map=mapping, reuse=root / prior if prior else None)

    data = pair("t͡s")
    try:
        save("blocked", data, ALVEOLAR)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "t͡s"
    else:
        raise AssertionError("t and s support implied affricate support")
    for label, phone in (("stop", "t"), ("kasu", "s"), ("katsu", "t͡s")):
        source = pair(phone)
        (root / (label+".ostf")).write_bytes(source)
        save(label, source)
    tracks = matched(root, ("stop", "kasu", "katsu"))
    metrics = {}
    for label, x in tracks.items():
        job = previous(root / label, 0)[0]
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
        split = 78000-job["pcm"]["startFrame"]
        closure = rms(x[split-4800:split-4080])
        hiss = x[split-2640:split-1680]
        level = rms(hiss)
        hz = pitch(x, split+4800)
        metrics[label] = dict(closure=closure, friction=level, hz=hz)
        print(label, metrics[label], flush=True)
        assert abs(hz-349.23) < .5
    assert metrics["stop"]["friction"] < 50
    assert metrics["kasu"]["closure"] > 500 and metrics["kasu"]["friction"] > 500
    job, pcm, states = previous(root / "katsu", 0)
    x = tracks["katsu"]
    hiss = x[split-2640:split-1680]
    assert metrics["katsu"]["closure"] < 50 and rms(hiss) > 500
    metrics["katsu"]["highShare"] = band_share(hiss)
    assert metrics["katsu"]["highShare"] > .55
    assert rms(x[split-TS_RELEASE:split-TS_RELEASE+240]) > rms(hiss)
    (root / "measurements.json").write_bytes(encode(metrics))
    shape = dict(job["pcm"], startFrame=78000, frameCount=job["pcm"]["frameCount"]-split)
    suffix = dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:])
    answer = render(suffix, job["capabilities"], EXTENDED)
    assert base64.b64decode(answer["audio"]) == pcm[2*split:]
    modes = save("partial", data, prior="kasu")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "katsu", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "katsu/mix.wav").read_bytes()
    compact = COMPACT + ["--glottal", "--velar-k", "--affricate-ts"]
    save("short", pair("t͡s", 4, "u"), compact)
    short, raw, _ = previous(root / "short", 0)
    assert "t" not in short["capabilities"]["supportedIPA"]
    assert short["capabilities"]["timing"]["lookaheadFrames"] == TS_RELEASE
    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    assert any(samples[split-130:split]) and abs(pitch(samples, split+4800)-349.23) < .5
    try:
        save("unmapped", data, compact)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "ɯ"
    else:
        raise AssertionError("compact should require a vowel mapping")
    policy = encode(dict(format="ipa-map/1", engines={
        short["capabilities"]["engineId"]: [{"language": "ja", "from": "ɯ", "to": "u"}]}))
    (root / "compact.json").write_bytes(policy)
    save("mapped", data, compact, mapping=policy)
    mapped = previous(root / "mapped", 0)[0]
    assert [e["symbol"] for e in mapped["phonemes"]] == ["k", "a", "t͡s", "u"]
    for field in ("sourceSha256", "units", "notes", "pitchCurves", "pcm"):
        assert job[field] == mapped[field]
    song = moon()
    (root / "moon.ostf").write_bytes(song)
    save("silence", song, ALVEOLAR, strict=False)
    save("moon", song)
    matched(root, ("silence", "moon"))
    assert previous(root / "silence", 1)[1] == previous(root / "moon", 1)[1]
    print("Diagnostic, short gate, vowel resume, lower PCM and partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
