"""Compare voiced and voiceless alveolar stops on identical note clocks."""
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
from continuous import D_RELEASE, EXTENDED, T_RELEASE, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

D = ALVEOLAR + ["--alveolar-d"]


def kada(ticks=120):
    score = json.loads(kata(ticks))
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "かだ"
    unit = score["lyrics"]["units"][1]
    unit.update(text="だ", pronunciation="ダ")
    unit["phonetics"][0]["symbols"] = ["d", "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = "d"
    return encode(score)


def window():
    score = json.loads(wind())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "まどのそと"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"], "まどのそと", "マドノソト",
                                        ("ma", "do", "no", "so", "to"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for i, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "madonosoto" if not i else "aoooo", strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    def save(name, data, cmd=D, prior=None, strict=True):
        return run(data, root / name, ALVEOLAR, routes={"voice.lead": cmd}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    try:
        save("blocked", kada(), ALVEOLAR)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "d"
    else:
        raise AssertionError("t support implied d support")
    for label, data in (("kata", kata()), ("kada", kada())):
        (root / (label+".ostf")).write_bytes(data)
        save(label, data)
    tracks = matched(root, ("kata", "kada"))
    metrics = {}
    for label, release in (("kata", T_RELEASE), ("kada", D_RELEASE)):
        job, pcm, states = previous(root / label, 0)
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
        x = tracks[label]
        split = 78000-job["pcm"]["startFrame"]
        closure = x[split-3600:split-1200]
        burst = x[split-release:split-release+240]
        metrics[label] = dict(closureRms=rms(closure), fundamental=fundamental(closure, 349.23),
                              burstRms=rms(burst), highShare=high_share(burst), vowelHz=pitch(x, split+4800))
        print(label, metrics[label], flush=True)
        assert abs(metrics[label]["vowelHz"]-349.23) < .5
        assert high_share(burst) > .2 and rms(burst) > 500
        for index in (2, 3):
            frame = states[index]["frame"]
            offset = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            suffix = dict(job, resume=states[index], pcm=shape, phonemes=job["phonemes"][index:])
            answer = render(suffix, job["capabilities"], EXTENDED)
            assert base64.b64decode(answer["audio"]) == pcm[2*offset:]
            assert answer["checkpoints"] == states[index:]
    t, d = metrics.values()
    assert t["closureRms"] < 50 and 200 < d["closureRms"] < 3000
    assert d["fundamental"] > .6*d["closureRms"] and d["burstRms"] < t["burstRms"]
    modes = save("partial", kada(), prior="kata")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "kada", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "kada/mix.wav").read_bytes()
    compact = COMPACT + ["--glottal", "--velar-k", "--alveolar-d"]
    save("short", kada(4), compact)
    job, raw, _ = previous(root / "short", 0)
    x = struct.unpack(f"<{len(raw)//2}h", raw)
    assert job["phonemes"][2]["startFrame"] == 77800
    assert any(x[split-200:split]) and abs(pitch(x, split+4800)-349.23) < .6
    data = window()
    (root / "window.ostf").write_bytes(data)
    save("silence", data, SMOOTH, strict=False)
    cmd = SMOOTH + ["--alveolar-d"]
    save("window", data, cmd)
    small = cmd.copy()
    small[small.index("extended")] = "compact"
    modes = save("compact", data, small, prior="window")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    matched(root, ("silence", "window", "compact"))
    original = previous(root / "silence", 0)[0]
    for name in ("window", "compact"):
        job, pcm, _ = previous(root / name, 0)
        for key in ("notes", "phonemes", "pcm", "pitchCurves", "tempos", "units", "sourceSha256"):
            assert job[key] == original[key]
        assert previous(root / name, 1)[1] == previous(root / "silence", 1)[1]
        x = struct.unpack(f"<{len(pcm)//2}h", pcm)
        offset = 60000-job["pcm"]["startFrame"]
        assert rms(x[offset-1000:offset-600]) > 50 and abs(pitch(x, offset+4800)-370) < 1
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified d closure and release, short gate, resumes, partial mix and two singers")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
