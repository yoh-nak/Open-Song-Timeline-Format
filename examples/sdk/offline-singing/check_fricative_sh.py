"""Separate ɕ from s by spectrum and from t͡ɕ by the absence of closure."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_affricate_tch import TCH, syllables
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT, MAP, SCORE
from check_melisma import pitch
from check_palatal_k import front_ratio
from check_sibilant import band_share
from check_velar_k import voice
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

SH = TCH + ["--fricative-sh"]


def pair(symbol, ticks=120):
    score = json.loads(syllables(True, ticks))
    text, kana = {"s": ("さ", "サ"), "ɕ": ("しゃ", "シャ"), "t͡ɕ": ("ちゃ", "チャ")}[symbol]
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "か"+text
    unit = score["lyrics"]["units"][1]
    unit.update(text=text, pronunciation=kana)
    unit["phonetics"][0]["symbols"] = [symbol, "a"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = symbol
    return encode(score)


def stars():
    score = json.loads(voice())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ほしのこえ"
    for unit, text, reading, ipa in zip(score["lyrics"]["units"][:2], "ほし", "ホシ", ("ho", "ɕi"), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for index, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "hoɕinokoe" if index == 0 else "oiooe", strict=True):
            event["symbol"] = symbol
    return encode(score)


def mixed(root):
    score = json.loads(SCORE)
    score["lyrics"]["phrases"][0]["text"] = "し ah sí 雨 est"
    unit = score["lyrics"]["units"][0]
    unit.update(text="し", pronunciation="シ")
    unit["phonetics"][0]["symbols"] = ["ɕ", "i"]
    for track in score["tracks"]:
        for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if event["unitId"] == unit["id"]:
                event["symbol"] = "ɕ" if event["symbol"] == "s" else "i"
    source = encode(score)
    (root / "mixed-sh.ostf").write_bytes(source)
    compact = COMPACT + ["--glottal", "--sibilant", "--fricative-sh"]
    policy = json.loads(MAP)
    rules = policy["engines"].pop("formants-compact/1")
    policy["engines"]["glottal-formants-compact-fricative-sh-sibilant/1"] = rules
    mapping = encode(policy)
    (root / "compact-sh.json").write_bytes(mapping)
    run(source, root / "extended", SH, strict=True, mix=True)
    run(source, root / "compact", compact, strict=True, mix=True, ipa_map=mapping, reuse=root / "extended")
    for index in (0, 1):
        a = previous(root / "extended", index)[0]
        b = previous(root / "compact", index)[0]
        for key in ("sourceSha256", "units", "notes", "pitchCurves", "pcm", "tempos"):
            assert a[key] == b[key]
        for p, q in zip(a["phonemes"], b["phonemes"], strict=True):
            assert q == dict(p, symbol={"ɑ": "a", "y": "i", "ɛ": "e"}.get(p["symbol"], p["symbol"]))
    for label, x in matched(root, ("extended", "compact")).items():
        lead = previous(root / label, 0)[0]
        shares = []
        for i, phone in [(0, "ɕ"), (3, "s")]:
            event = lead["phonemes"][i]
            assert event["symbol"] == phone
            center = (event["startFrame"]+event["endFrame"])//2 - lead["pcm"]["startFrame"]
            shares.append(band_share(x[center-480:center+480]))
        print(label, "mixed high shares", shares, flush=True)
        assert shares[1] > shares[0]+.15


def verify(root):
    def save(label, data, engine=SH, prior=None, strict=True):
        return run(data, root / label, TCH, routes={"voice.lead": engine}, strict=strict,
                   mix=True, reuse=root / prior if prior else None)

    data = pair("ɕ")
    try:
        save("blocked", data, TCH)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "ɕ"
    else:
        raise AssertionError("t͡ɕ support implied ɕ support")
    labels = {"kasa": "s", "kasha": "ɕ", "kacha": "t͡ɕ"}
    for label, phone in labels.items():
        source = pair(phone)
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
                              frictionRms=rms(hiss), vowelDb=front_ratio(x, split), hz=hz)
        print(label, metrics[label], flush=True)
        assert abs(hz-349.23) < .5
        shape = dict(job["pcm"], startFrame=78000, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[-1], pcm=shape, phonemes=job["phonemes"][-1:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
    s, sh, ch = (metrics[name] for name in labels)
    assert min(s["earlyRms"], sh["earlyRms"]) > 500 and ch["earlyRms"] < 50
    assert s["highShare"]-sh["highShare"] > .2
    assert .65 < sh["frictionRms"]/s["frictionRms"] < 1.5
    assert sh["vowelDb"]-s["vowelDb"] > 6
    (root / "measurements.json").write_bytes(encode(metrics))
    modes = save("partial", data, prior="kacha")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "kasha", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "kasha/mix.wav").read_bytes()
    compact = COMPACT + ["--glottal", "--velar-k", "--fricative-sh"]
    save("short", pair("ɕ", 4), compact)
    short, raw, _ = previous(root / "short", 0)
    assert not {"t͡ɕ", "kʲ"}.intersection(short["capabilities"]["supportedIPA"])
    assert short["phonemes"][-1]["startFrame"] == 78000
    samples = struct.unpack(f"<{len(raw)//2}h", raw)
    assert any(samples[split-200:split]) and abs(pitch(samples, split+4800)-349.23) < .5
    song = stars()
    (root / "stars.ostf").write_bytes(song)
    save("silence", song, TCH, strict=False)
    save("stars", song)
    matched(root, ("silence", "stars"))
    assert previous(root / "silence", 1)[1] == previous(root / "stars", 1)[1]
    mixed(root)
    print("Strict diagnostic, compact gate, vowel resumes, lower PCM and partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
