"""Test p and b on matching gates and during a singer switch with IPA fallback."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_alveolar_t import ALVEOLAR, high_share, kata
from check_fricative_z import fundamental
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_voice_choices import encode
from check_voiced_smooth import SMOOTH, wind
from continuous import B_RELEASE, EXTENDED, P_RELEASE, T_RELEASE, render
from mixed_entries import mapping
from negotiate import UnsupportedPhonemes, run
from reuse import previous

FLAGS = ["--bilabial-p", "--bilabial-b"]
BOTH = ALVEOLAR + FLAGS


def pair(symbol, ticks=120):
    score = json.loads(kata(ticks))
    text, kana = {"p": ("ぱ", "パ"), "b": ("ば", "バ")}[symbol]
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "か"+text
    unit = score["lyrics"]["units"][1]
    unit.update(text=text, pronunciation=kana)
    unit["phonetics"][0]["symbols"] = [symbol, "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = symbol
    return encode(score)


def papa():
    score = json.loads(wind())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "パパとぼく"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"], "パパとぼく", "パパトボク",
                                        ("pa", "pa", "to", "bo", "kɯ"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for i, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "papatobokɯ" if not i else "aaooɯ", strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    def save(name, data, cmd=BOTH, prior=None, strict=True, policy=None):
        return run(data, root / name, ALVEOLAR, routes={"voice.lead": cmd}, strict=strict,
                   mix=True, ipa_map=policy, reuse=root / prior if prior else None)

    for symbol, missing in zip("pb", reversed(FLAGS)):
        try:
            save("blocked-"+symbol, pair(symbol), ALVEOLAR+[missing])
        except UnsupportedPhonemes as exc:
            assert exc.report["unsupportedEventCount"] == 1
            assert exc.report["voices"][0]["unsupported"][0]["symbol"] == symbol
        else:
            raise AssertionError("independent lip stop inventory required")
    cases = {"kata": (kata(), T_RELEASE), "kapa": (pair("p"), P_RELEASE), "kaba": (pair("b"), B_RELEASE)}
    for label, (source, _) in cases.items():
        (root / (label+".ostf")).write_bytes(source)
        save(label, source)
    tracks = matched(root, cases)
    metrics = {}
    for label, (_, release) in cases.items():
        job, pcm, states = previous(root / label, 0)
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
        split = 78000-job["pcm"]["startFrame"]
        x = tracks[label]
        closure = x[split-3600:split-1800]
        burst = x[split-release:split-release+240]
        metrics[label] = dict(closureRms=rms(closure), fundamental=fundamental(closure, 349.23),
                              burstRms=rms(burst), highShare=high_share(burst), vowelHz=pitch(x, split+4800))
        print(label, metrics[label], flush=True)
        assert abs(metrics[label]["vowelHz"]-349.23) < .5
        assert max(map(abs, x)) < 32767 and rms(burst) > 500
        if label == "kata":
            continue
        for index in (2, 3):
            frame = states[index]["frame"]
            offset = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            suffix = dict(job, resume=states[index], pcm=shape, phonemes=job["phonemes"][index:])
            answer = render(suffix, job["capabilities"], EXTENDED)
            assert base64.b64decode(answer["audio"]) == pcm[2*offset:]
            assert answer["checkpoints"] == states[index:]
    t, p, b = metrics.values()
    assert p["closureRms"] < 50 and 200 < b["closureRms"] < 3000
    assert b["fundamental"] > .6*b["closureRms"]
    assert max(p["highShare"], b["highShare"]) < .5*t["highShare"]
    assert max(p["burstRms"], b["burstRms"]) < 1.25*t["burstRms"]
    modes = save("partial", pair("b"), prior="kapa")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "kaba", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "kaba/mix.wav").read_bytes()
    for symbol, flag in zip("pb", FLAGS):
        label = "short-"+symbol
        save(label, pair(symbol, 4), COMPACT + ["--glottal", "--velar-k", flag])
        job, raw, _ = previous(root / label, 0)
        x = struct.unpack(f"<{len(raw)//2}h", raw)
        assert job["phonemes"][2]["startFrame"] == 77800
        assert any(x[split-200:split]) and abs(pitch(x, split+4800)-349.23) < .6
    song = papa()
    (root / "papa.ostf").write_bytes(song)
    save("silence", song, SMOOTH, strict=False)
    save("papa", song, SMOOTH+FLAGS)
    compact = SMOOTH+FLAGS
    compact[compact.index("extended")] = "compact"
    _, policy = mapping(compact)
    modes = save("compact", song, compact, prior="papa", policy=policy)
    assert [r["mode"] for r in modes] == ["full", "reused"]
    changes = [(d["source"], d["requested"]) for d in modes[0]["ipaDecisions"] if d["action"] == "approximation"]
    assert changes == [("ɯ", "u")]
    tracks = matched(root, ("silence", "papa", "compact"))
    original = previous(root / "silence", 0)[0]
    for name in ("papa", "compact"):
        job = previous(root / name, 0)[0]
        for key in ("notes", "pcm", "pitchCurves", "tempos", "units", "sourceSha256"):
            assert job[key] == original[key]
        assert previous(root / name, 1)[1] == previous(root / "silence", 1)[1]
        for event, source in zip(job["phonemes"], original["phonemes"], strict=True):
            assert event == dict(source, symbol=event["symbol"])
            start = event["startFrame"]-job["pcm"]["startFrame"]
            end = event["endFrame"]-job["pcm"]["startFrame"]
            assert rms(tracks[name][start:end]) > 50
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified p and b, short gates, four resumes, partial mix and IPA fallback")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
