"""Contrast h and ɸ on identical ɯ gates, then change the singer."""
import base64
from pathlib import Path
import sys
import tempfile

from check_aspirate import AIR
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_nasal_n import longer_phrase, word
from check_sibilant import band_share
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

LIPS = AIR + ["--bilabial"]


def phrase(first, second):
    score = word("m")
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ふふ"
    for unit, onset in zip(score["lyrics"]["units"], (first, second), strict=True):
        unit.update(text="ふ", pronunciation="フ")
        unit["phonetics"][0]["symbols"] = [onset, "ɯ"]
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for event, phone in zip(events, (first, "ɯ", second, "ɯ"), strict=True):
        event["symbol"] = phone
    return encode(score)


def winter(onset):
    score = longer_phrase()
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ふう、さむい"
    pairs = (onset+"ɯ", "ɯ", "sa", "mɯ", "i")
    for unit, text, kana, phones in zip(score["lyrics"]["units"], "ふうさむい", "フウサムイ", pairs, strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(phones)
    # The lower voice sustains vowels without doubling the consonants.
    for track, symbols in zip(score["tracks"], ("".join(pairs), "ɯɯaɯi"), strict=True):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, symbols, strict=True):
            event["symbol"] = symbol
    return encode(score)


def verify(root):
    data = phrase("ɸ", "ɸ")
    control = phrase("h", "h")
    (root / "fufu.ostf").write_bytes(data)
    (root / "control.ostf").write_bytes(control)

    def save(name, source=data, engine=LIPS, prior=None, mapping=None):
        return run(source, root / name, AIR, routes={"voice.lead": engine},
                   strict=True, mix=True, ipa_map=mapping, reuse=root / prior if prior else None)

    compact = COMPACT + ["--glottal", "--bilabial"]
    for label, engine, missing in [("old", AIR, "ɸ"), ("compact", compact, "ɯ")]:
        try:
            save(label, engine=engine)
        except UnsupportedPhonemes as exc:
            assert exc.report["unsupportedEventCount"] == 2
            assert all(p["symbol"] == missing for p in exc.report["voices"][0]["unsupported"])
        else:
            raise AssertionError("unsupported phone accepted")
        assert not (root / label).exists()
    save("legacy", control, AIR)
    save("control", control)
    assert previous(root / "legacy", 0)[1] == previous(root / "control", 0)[1]
    save("fufu")
    tracks = matched(root, ("control", "fufu"))
    measurements = {}
    for label, samples in tracks.items():
        job, pcm, points = previous(root / label, 0)
        assert [p["startFrame"] for p in job["phonemes"]] == [21000, 24000, 72000, 78000]
        values = []
        for i, start, stop in [(1, 0, 3000), (3, 51000, 57000)]:
            center = (start+stop)//2
            noise = samples[center-480:center+480]
            share = band_share(noise)
            level = rms(noise)
            floor = min(rms(samples[j:j+240]) for j in range(stop-480, stop+1440, 240))
            print(label, share, level, floor)
            assert floor > 100
            values.append(dict(bandShare=share, rms=level, minJoinRms=floor))
            shape = dict(job["pcm"], startFrame=points[i]["frame"],
                         frameCount=job["pcm"]["frameCount"]-stop)
            suffix = dict(job, pcm=shape, phonemes=job["phonemes"][i:], resume=points[i])
            answer = render(suffix, job["capabilities"], EXTENDED)
            assert base64.b64decode(answer["audio"]) == pcm[2*stop:]
        hz = pitch(samples, 59400)
        assert abs(hz-349.23) < 1
        measurements[label] = dict(windows=values, secondHz=hz)
    for a, b in zip(measurements["control"]["windows"], measurements["fufu"]["windows"]):
        assert b["bandShare"] > a["bandShare"] + .12
        assert .5 < b["rms"]/a["rms"] < 2
    (root / "measurements.json").write_bytes(encode(measurements))
    save("one", phrase("ɸ", "h"))
    reports = save("partial", prior="one")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "fufu", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fufu/mix.wav").read_bytes()
    policy = encode(dict(format="ipa-map/1", engines={
        "glottal-formants-compact-bilabial/1": [{"language": "ja", "from": "ɯ", "to": "u"}]}))
    (root / "compact.json").write_bytes(policy)
    save("mapped", engine=compact, prior="fufu", mapping=policy)
    mapped = previous(root / "mapped", 0)[0]
    assert [p["symbol"] for p in mapped["phonemes"]] == list("ɸuɸu")
    for key in ("pcm", "units", "notes", "pitchCurves", "sourceSha256"):
        assert mapped[key] == job[key]
    for name, onset in [("winter-h", "h"), ("winter", "ɸ")]:
        source = winter(onset)
        (root / (name + ".ostf")).write_bytes(source)
        save(name, source)
    assert previous(root / "winter-h", 1)[1] == previous(root / "winter", 1)[1]
    lead, _, _ = previous(root / "winter", 0)
    assert [e["symbol"] for e in lead["phonemes"]] == list("ɸɯɯsamɯi")
    matched(root, ("winter-h", "winter"))
    print("Legacy h, vowel resumes, partial mix and explicit compact mapping verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
