"""Compare velar voicing and release place on the same two notes."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_alveolar_d import D, kada
from check_alveolar_t import high_share
from check_fricative_z import fundamental
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_voice_choices import encode
from check_voiced_smooth import SMOOTH, wind
from continuous import D_RELEASE, EXTENDED, G_RELEASE, K_RELEASE, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

G = D + ["--velar-g"]


def pair(symbol, ticks=120):
    score = json.loads(kada(ticks))
    text, kana = {"ɡ": ("が", "ガ"), "k": ("か", "カ"), "d": ("だ", "ダ")}[symbol]
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "か"+text
    unit = score["lyrics"]["units"][1]
    unit.update(text=text, pronunciation=kana)
    unit["phonetics"][0]["symbols"] = [symbol, "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = symbol
    return encode(score)


def shade():
    score = json.loads(wind())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "かげのなか"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"], "かげのなか", "カゲノナカ",
                                        ("ka", "ɡe", "no", "na", "ka"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for i, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "kaɡenonaka" if not i else "aeoaa", strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    def save(name, data, cmd=G, prior=None, strict=True):
        return run(data, root / name, D, routes={"voice.lead": cmd}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    try:
        save("blocked", pair("ɡ"), D)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "ɡ"
    else:
        raise AssertionError("unadvertised velar accepted")
    labels = {"kaka": ("k", K_RELEASE), "kada": ("d", D_RELEASE), "kaga": ("ɡ", G_RELEASE)}
    for label, (symbol, _) in labels.items():
        data = pair(symbol)
        (root / (label+".ostf")).write_bytes(data)
        save(label, data)
    tracks = matched(root, labels)
    metrics = {}
    for label, (symbol, release) in labels.items():
        job, pcm, states = previous(root / label, 0)
        assert [e["startFrame"] for e in job["phonemes"]] == [21000, 24000, 72000, 78000]
        assert "ɡ" in job["capabilities"]["supportedIPA"] and "g" not in job["capabilities"]["supportedIPA"]
        split = 78000-job["pcm"]["startFrame"]
        x = tracks[label]
        closure = x[split-3600:split-1800]
        burst = x[split-release:split-release+240]
        metrics[label] = dict(closureRms=rms(closure), fundamental=fundamental(closure, 349.23),
                              burstRms=rms(burst), highShare=high_share(burst), vowelHz=pitch(x, split+4800))
        print(label, metrics[label], flush=True)
        assert abs(metrics[label]["vowelHz"]-349.23) < .5
        assert max(map(abs, x)) < 32767
    k, d, g = metrics.values()
    assert k["closureRms"] < 50 and 200 < g["closureRms"] < 3000
    assert g["fundamental"] > .6*g["closureRms"]
    assert g["highShare"] < d["highShare"]*.5 and g["burstRms"] > 500
    job, pcm, states = previous(root / "kaga", 0)
    for index in (2, 3):
        frame = states[index]["frame"]
        offset = frame-job["pcm"]["startFrame"]
        shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
        suffix = dict(job, resume=states[index], pcm=shape, phonemes=job["phonemes"][index:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*offset:]
        assert answer["checkpoints"] == states[index:]
    modes = save("partial", pair("ɡ"), prior="kada")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "kaga", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "kaga/mix.wav").read_bytes()
    save("short", pair("ɡ", 4), COMPACT + ["--glottal", "--velar-k", "--velar-g"])
    job, raw, _ = previous(root / "short", 0)
    x = struct.unpack(f"<{len(raw)//2}h", raw)
    assert job["phonemes"][2]["startFrame"] == 77800
    assert any(x[split-200:split]) and abs(pitch(x, split+4800)-349.23) < .6
    data = shade()
    (root / "shade.ostf").write_bytes(data)
    save("silence", data, SMOOTH, strict=False)
    cmd = SMOOTH + ["--velar-g"]
    save("shade", data, cmd)
    compact = cmd.copy()
    compact[compact.index("extended")] = "compact"
    modes = save("compact", data, compact, prior="shade")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    tracks = matched(root, ("silence", "shade", "compact"))
    original = previous(root / "silence", 0)[0]
    for name in ("shade", "compact"):
        job, pcm, _ = previous(root / name, 0)
        for key in ("notes", "phonemes", "pcm", "pitchCurves", "tempos", "units", "sourceSha256"):
            assert job[key] == original[key]
        assert previous(root / name, 1)[1] == previous(root / "silence", 1)[1]
        offset = 60000-job["pcm"]["startFrame"]
        x = tracks[name]
        assert rms(x[offset-1100:offset-820]) > 50 and abs(pitch(x, offset+4800)-370) < 1
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified voiced velar, 200-frame gate, resumes, partial mix and two singers")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
