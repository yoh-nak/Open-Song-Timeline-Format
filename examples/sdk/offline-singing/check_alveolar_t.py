"""Compare k and t before a on identical gates, then sing きみのうた."""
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
from check_nasal_n import amplitude
from check_palatal_k import PALATAL, pair
from check_velar_k import voice
from check_voice_choices import encode
from continuous import EXTENDED, K_RELEASE, T_RELEASE, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

ALVEOLAR = PALATAL + ["--alveolar-t"]


def kata(ticks=120, first=False):
    score = json.loads(pair(False))
    text = "たた" if first else "かた"
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = text
    for unit in score["lyrics"]["units"][0 if first else 1:]:
        unit.update(text="た", pronunciation="タ")
        unit["phonetics"][0]["symbols"] = ["t", "a"]
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    if first:
        events[0]["symbol"] = "t"
    events[1]["duration"] = events[2]["start"] = 1320-ticks
    events[2].update(symbol="t", duration=ticks)
    return encode(score)


def song():
    score = json.loads(voice())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "きみのうた"
    for unit, text, reading, phones in zip(score["lyrics"]["units"], "きみのうた", "キミノウタ",
            (["kʲ", "i"], ["m", "i"], ["n", "o"], ["ɯ"], ["t", "a"]), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = phones
    for i, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        if i == 0:
            events.pop(6)
            events[5]["duration"] += 120
            events[6]["duration"] -= 120
            events.insert(7, dict(events[-1], id="t.before.a", start=3720, duration=120))
        phones = ["kʲ", "i", "m", "i", "n", "o", "ɯ", "t", "a"] if i == 0 else list("iioɯa")
        for event, phone in zip(events, phones, strict=True):
            event["symbol"] = phone
    return encode(score)


def high_share(x):
    # First 5 ms, Hann window with 200 Hz bins.
    power = [amplitude(x, 200*k)**2 for k in range(1, 120)]
    return sum(power[19:59])/sum(power)


def verify(root):
    def save(name, source, engine=ALVEOLAR, prior=None, strict=True):
        return run(source, root / name, PALATAL, routes={"voice.lead": engine}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    k, t = pair(False), kata()
    for name, data in (("kaka", k), ("kata", t)):
        (root / (name+".ostf")).write_bytes(data)
    try:
        save("blocked", t, PALATAL)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "t"
    else:
        raise AssertionError("unadvertised t accepted")
    save("legacy", k, PALATAL)
    save("kaka", k)
    assert previous(root / "legacy", 0)[1] == previous(root / "kaka", 0)[1]
    modes = save("kata", t, prior="kaka")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", t)
    assert previous(root / "kata", 0) == previous(root / "fresh", 0)
    assert (root / "kata/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    tracks = matched(root, ("kaka", "kata"))
    results = {}
    for label, release in [("kaka", K_RELEASE), ("kata", T_RELEASE)]:
        job, pcm, states = previous(root / label, 0)
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
        split = 78000-job["pcm"]["startFrame"]
        x = tracks[label]
        start = split-release
        share = high_share(x[start:start+240])
        hz = pitch(x, split+4800)
        results[label] = dict(burstFrame=78000-release, highShare=share, vowelHz=hz)
        print(label, results[label], flush=True)
        assert rms(x[start-480:start]) < 50 and rms(x[start:start+240]) > 1000
        assert abs(hz-349.23) < .5
        shape = dict(job["pcm"], startFrame=78000, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
    assert results["kata"]["highShare"] > results["kaka"]["highShare"]+.3
    (root / "measurements.json").write_bytes(encode(results))
    save("short", kata(4, True), COMPACT + ["--glottal", "--alveolar-t"])
    job, pcm, _ = previous(root / "short", 0)
    assert job["phonemes"][-1]["startFrame"] == 78000
    assert "k" not in job["capabilities"]["supportedIPA"]
    samples = struct.unpack(f"<{len(pcm)//2}h", pcm)
    assert any(samples[split-100:split]) and abs(pitch(samples, split+4800)-349.23) < .5
    data = song()
    (root / "song.ostf").write_bytes(data)
    save("silence", data, PALATAL, strict=False)
    save("song", data)
    matched(root, ("silence", "song"))
    lead = previous(root / "song", 0)[0]
    assert [e["startFrame"] for e in lead["phonemes"][-2:]] == [198000, 204000]
    assert previous(root / "silence", 1)[1] == previous(root / "song", 1)[1]
    print("Strict t diagnostic, plain k, compact short gate, resumes and exact mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
