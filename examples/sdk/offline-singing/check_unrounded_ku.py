"""Compare authored k ɯ against an explicit Japanese-only k u approximation."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import MAP, SCORE
from check_melisma import pitch
from check_mora_stop import STOPS, music
from check_nasal_n import amplitude
from check_voice_choices import encode
from continuous import K_RELEASE, PROFILES, render
from negotiate import UnsupportedPhonemes, run
from ostf_sdk._offline_singing import _requests
from reuse import previous


def unrounded():
    score = json.loads(music())
    score["lyrics"]["units"][3]["phonetics"][0]["symbols"] = ["k", "ɯ"]
    for track in score["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        assert events[-2]["symbol"] == "u"
        events[-2]["symbol"] = "ɯ"
    return encode(score)


def singer(name):
    cmd = STOPS + ["--mora-stop"]
    cmd[cmd.index("extended")] = name
    return cmd


def verify(root):
    data = unrounded()
    (root / "music.ostf").write_bytes(data)
    source = _requests(data)[0]
    fixed = singer("extended")

    def save(label, name, prior=None, mapping=None, score=data):
        return run(score, root / label, fixed, routes={"voice.lead": singer(name)}, mix=True,
                   strict=True, reuse=root / prior if prior else None, ipa_map=mapping)

    def blocked(label, **options):
        try:
            save(label, "compact", **options)
        except UnsupportedPhonemes as exc:
            report = exc.report
            assert report["unsupportedEventCount"] == report["blockedVoiceCount"] == 1
            lead, lower = report["voices"]
            assert lead["unsupported"][0]["symbol"] == "ɯ" and not lower["unsupported"]
            assert not (root / label).exists()
            return report
        raise AssertionError("unmapped vowel accepted")

    report = blocked("blocked")
    (root / "preflight.json").write_bytes(encode(report))
    engine = report["voices"][0]["capabilities"]["engineId"]
    mapping = encode(dict(format="ipa-map/1", engines={engine: [
        {"language": "ja", "from": "ɯ", "to": "u"}]}))
    (root / "approximation.json").write_bytes(mapping)
    other = json.loads(data)
    other["lyrics"]["units"][3]["phonetics"][0]["language"] = "ko"
    blocked("different-language", mapping=mapping, score=encode(other))

    prior = None
    audit = {}
    for name in ("extended", "compact", "compact-unrounded"):
        reports = save(name, name, prior, mapping)
        if prior:
            assert [r["mode"] for r in reports] == ["full", "reused"]
        job, raw, states = previous(root / name, 0)
        assert previous(root / name, 1) == previous(root / "extended", 1)
        for key in ("sourceSha256", "units", "notes", "tempos", "pitchCurves", "pcm"):
            assert job[key] == source[key]
        decision = reports[0]["ipaDecisions"][-2]
        assert decision["source"] == "ɯ" and decision["language"] == "ja"
        expected = "u" if name == "compact" else "ɯ"
        assert decision["action"] == ("approximation" if name == "compact" else "native")
        assert decision["requested"] == expected
        assert reports[1]["ipaDecisions"][-2]["action"] == "native"
        for old, new in zip(source["phonemes"], job["phonemes"], strict=True):
            assert new == dict(old, symbol=expected if old["symbol"] == "ɯ" else old["symbol"])
        assert not job["unsupported"] and not reports[0]["diagnostics"]
        audit[name] = decision
        if name == "compact-unrounded":
            for i in (-3, -2):
                frame = states[i]["frame"]
                offset = frame-job["pcm"]["startFrame"]
                shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
                part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
                result = render(part, job["capabilities"], PROFILES[name])
                assert base64.b64decode(result["audio"]) == raw[2*offset:]
                assert result["checkpoints"] == states[i:]
        prior = name
    (root / "decisions.json").write_bytes(encode(audit))
    tracks = matched(root, audit)
    frame = source["phonemes"][-2]["startFrame"]
    assert frame == 156000 and source["phonemes"][-3]["startFrame"] == 150000
    split = frame-source["pcm"]["startFrame"]
    a, b = tracks["compact"], tracks["compact-unrounded"]
    assert a[:split-K_RELEASE] == b[:split-K_RELEASE]
    assert a[split-K_RELEASE:split] != b[split-K_RELEASE:split]
    metrics = {}
    for name, x in tracks.items():
        window = x[split+4800:split+9600]
        hz = pitch(x, split+4800)
        contrast = 20*math.log10(amplitude(window, 4*hz)/amplitude(window, 2*hz))
        metrics[name] = dict(vowelHz=hz, fourthToSecondDb=contrast, rms=rms(window))
        print(name, metrics[name], flush=True)
        assert abs(hz-369.994) < .7 and rms(window) > 500 and max(map(abs, x)) < 32767
    assert metrics["compact-unrounded"]["fourthToSecondDb"] > 0 > metrics["compact"]["fourthToSecondDb"]
    assert metrics["compact-unrounded"]["fourthToSecondDb"]-metrics["compact"]["fourthToSecondDb"] > 20
    (root / "measurements.json").write_bytes(encode(metrics))
    # Change the pitch on く while retaining the lower voice and original IPA.
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 2
    changed = encode(edited)
    modes = save("partial", prior, prior, mapping, changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", prior, mapping=mapping, score=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    # Explicitly bind the existing example rules to these two exact commands.
    # Native IPA must win even when the same Japanese rule remains installed.
    rows = json.loads(MAP)["engines"]["formants-compact/1"]
    engines = {previous(root / key, 0)[0]["capabilities"]["engineId"]: rows
               for key in ("compact", "compact-unrounded")}
    rules = encode(dict(format="ipa-map/1", engines=engines))
    (root / "mixed-map.json").write_bytes(rules)
    mixed = {}
    last = None
    for label, name in (("original", "extended"), ("mapped", "compact"),
                        ("native", "compact-unrounded"), ("restored", "extended")):
        reports = save(label, name, last, rules, SCORE)
        if last:
            assert [r["mode"] for r in reports] == ["full", "reused"]
        assert previous(root / label, 1) == previous(root / "original", 1)
        lead = previous(root / label, 0)[0]
        original = previous(root / "original", 0)[0]
        for key in ("sourceSha256", "units", "notes", "tempos", "pitchCurves", "pcm"):
            assert lead[key] == original[key]
        choices = reports[0]["ipaDecisions"]
        assert {d["language"] for d in choices} == {"ja", "en", "es", "zh", "fr"}
        changes = [(d["source"], d["requested"]) for d in choices if d["action"] == "approximation"]
        expected = [("ɑ", "a"), ("y", "i"), ("ɛ", "e")] if name != "extended" else []
        if name == "compact":
            expected.insert(0, ("ɯ", "u"))
        assert changes == expected and not reports[0]["diagnostics"]
        assert all(d["action"] in ("native", "approximation") for d in choices)
        mixed[label] = choices
        last = label
    assert (root / "restored/mix.wav").read_bytes() == (root / "original/mix.wav").read_bytes()
    matched(root, ("original", "mapped", "native"))
    (root / "mixed-decisions.json").write_bytes(encode(mixed))
    print("Verified unrounded vowel, language guard, resumes, partial mix and mixed singer round trip")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
