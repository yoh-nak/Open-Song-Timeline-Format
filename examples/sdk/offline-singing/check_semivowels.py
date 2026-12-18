"""Check timed j and w on matching gates and compare singer profiles."""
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
from check_palatal_k import front_ratio
from check_voice_choices import encode
from check_voiced_smooth import SMOOTH, wind
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

FLAGS = ["--glide-j", "--glide-w"]
BOTH = ALVEOLAR + FLAGS


def pair(symbol, ticks=120):
    score = json.loads(kata(ticks))
    text, kana = {"j": ("や", "ヤ"), "w": ("わ", "ワ")}[symbol]
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "か"+text
    unit = score["lyrics"]["units"][1]
    unit.update(text=text, pronunciation=kana)
    unit["phonetics"][0]["symbols"] = [symbol, "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = symbol
    return encode(score)


def breeze():
    score = json.loads(wind())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "よわいかぜ"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"], "よわいかぜ", "ヨワイカゼ",
                                        ("jo", "wa", "i", "ka", "ze"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for i, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        if not i:
            events.pop(4)
            events[3]["duration"] += 35
        for event, symbol in zip(events, "jowaikaze" if not i else "oaiae", strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    def save(label, data, cmd=BOTH, prior=None, strict=True):
        return run(data, root / label, ALVEOLAR, routes={"voice.lead": cmd}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    for symbol, other in zip("jw", reversed(FLAGS)):
        try:
            save("blocked-"+symbol, pair(symbol), ALVEOLAR+[other])
        except UnsupportedPhonemes as exc:
            assert exc.report["unsupportedEventCount"] == 1
            assert exc.report["voices"][0]["unsupported"][0]["symbol"] == symbol
        else:
            raise AssertionError("independent IPA inventory required")
    cases = {"kaya": pair("j"), "kawa": pair("w")}
    for label, data in cases.items():
        (root / (label+".ostf")).write_bytes(data)
        save(label, data)
    metrics = {}
    for label, x in matched(root, cases).items():
        job, pcm, states = previous(root / label, 0)
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
        split = 78000-job["pcm"]["startFrame"]
        early = front_ratio(x, split-6000)
        late = front_ratio(x, split+2400)
        hz = pitch(x, split+4800)
        metrics[label] = dict(earlyDb=early, vowelDb=late, vowelHz=hz)
        print(label, metrics[label], flush=True)
        assert abs(hz-349.23) < .5 and max(map(abs, x)) < 32767
        assert all(rms(x[i:i+480]) > 100 for i in range(split-5520, split+480, 480))
        for index in (2, 3):
            frame = states[index]["frame"]
            offset = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            suffix = dict(job, resume=states[index], pcm=shape, phonemes=job["phonemes"][index:])
            answer = render(suffix, job["capabilities"], EXTENDED)
            assert base64.b64decode(answer["audio"]) == pcm[2*offset:]
            assert answer["checkpoints"] == states[index:]
    j, w = metrics.values()
    assert j["earlyDb"]-w["earlyDb"] > 10 and abs(j["vowelDb"]-w["vowelDb"]) < .5
    modes = save("partial", cases["kawa"], prior="kaya")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "kawa", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "kawa/mix.wav").read_bytes()
    for symbol, flag in zip("jw", FLAGS):
        label = "short-"+symbol
        save(label, pair(symbol, 4), COMPACT + ["--glottal", "--velar-k", flag])
        job, raw, _ = previous(root / label, 0)
        x = struct.unpack(f"<{len(raw)//2}h", raw)
        assert job["phonemes"][2]["startFrame"] == 77800
        assert any(x[split-200:split]) and abs(pitch(x, split+4800)-349.23) < .6
    data = breeze()
    (root / "breeze.ostf").write_bytes(data)
    save("silence", data, SMOOTH, strict=False)
    save("breeze", data, SMOOTH+FLAGS)
    compact = SMOOTH+FLAGS
    compact[compact.index("extended")] = "compact"
    modes = save("compact", data, compact, prior="breeze")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    tracks = matched(root, ("silence", "breeze", "compact"))
    original = previous(root / "silence", 0)[0]
    for name in ("breeze", "compact"):
        job = previous(root / name, 0)[0]
        for key in ("notes", "phonemes", "pcm", "pitchCurves", "tempos", "units", "sourceSha256"):
            assert job[key] == original[key]
        assert previous(root / name, 1)[1] == previous(root / "silence", 1)[1]
        for event in job["phonemes"]:
            start = event["startFrame"]-job["pcm"]["startFrame"]
            end = event["endFrame"]-job["pcm"]["startFrame"]
            assert rms(tracks[name][start:end]) > 50
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified two glides, four resumes, short gates, two singers and exact partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
