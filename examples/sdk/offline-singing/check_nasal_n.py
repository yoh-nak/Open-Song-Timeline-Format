"""Contrast m and n on identical gates with a shared lower vowel."""
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import SOURCE
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_nasal import NASAL, phrase
from check_voice_choices import encode
from negotiate import UnsupportedPhonemes, run
from reuse import previous

BOTH = NASAL + ["--nasal-n"]


def word(second):
    score = json.loads(SOURCE)
    lyric, kana = ("まめ", "マメ") if second == "m" else ("まね", "マネ")
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = lyric
    for unit, text, reading, phones in zip(score["lyrics"]["units"], lyric, kana,
                                            (["m", "a"], [second, "e"]), strict=True):
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = phones
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for event, symbol in zip(events, ["m", "a", second, "e"], strict=True):
        event["symbol"] = symbol
    return score


def longer_phrase():
    score = phrase()
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "ねえ、なまえ"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "ねえなまえ", "ネエナマエ",
                                     ("ne", "e", "na", "ma", "e"), strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
        for track in score["tracks"]:
            for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
                if event["unitId"] == unit["id"]:
                    event["symbol"] = ipa[0] if event["symbol"] in ("s", "m") else ipa[-1]
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[4]["duration"] -= 120
    events.insert(5, dict(events[5], id="m.before.a", symbol="m", start=2760, duration=120))
    return score


def amplitude(samples, hz):
    step = math.tau * hz / 48000
    window = [x * (.5 - .5*math.cos(math.tau*i/(len(samples)-1))) for i, x in enumerate(samples)]
    return math.hypot(sum(x*math.cos(step*i) for i, x in enumerate(window)),
                      sum(x*math.sin(step*i) for i, x in enumerate(window)))


def verify(root):
    def save(name, data, engine=BOTH, prior=None, strict=True):
        return run(data, root / name, engine, strict=strict, mix=True,
                   reuse=root / prior if prior else None)

    m, n = (encode(word(s)) for s in ("m", "n"))
    for name, data in [("mame", m), ("mane", n)]:
        (root / (name + ".ostf")).write_bytes(data)
    try:
        save("blocked", n, NASAL)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        assert exc.report["voices"][0]["unsupported"][0]["symbol"] == "n"
    else:
        raise AssertionError("m-only profile accepted n")
    assert not (root / "blocked").exists()
    save("m-only", m, NASAL)
    save("mame", m)
    assert (root / "m-only/mix.wav").read_bytes() == (root / "mame/mix.wav").read_bytes()
    reports = save("mane", n, prior="mame")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    save("fresh", n)
    assert previous(root / "mane", 0) == previous(root / "fresh", 0)
    assert (root / "mane/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    tracks = matched(root, ("mame", "mane"))
    results = {}
    for label, samples in tracks.items():
        job = previous(root / label, 0)[0]
        nasal, vowel = job["phonemes"][-2:]
        assert (nasal["startFrame"], nasal["endFrame"], vowel["startFrame"]) == (72000, 78000, 78000)
        a = 72000 - job["pcm"]["startFrame"]
        hz = pitch(samples, a+960, frames=2880)
        assert abs(hz-349.23) < .5
        center = samples[a+960:a+3840]
        ratio = 20*math.log10(amplitude(center, 5*hz) / amplitude(center, 3*hz))
        results[label] = dict(nasalHz=hz, fifthToThirdDb=ratio)
        print(label, results[label])
    assert results["mane"]["fifthToThirdDb"] > results["mame"]["fifthToThirdDb"] + 6
    assert tracks["mame"][:a-1152] == tracks["mane"][:a-1152]
    assert tracks["mame"][a-1152:a] != tracks["mane"][a-1152:a]
    (root / "measurements.json").write_bytes(encode(results))
    # An n-only inventory must neither claim m nor anticipate it as a supported sound.
    compact = COMPACT + ["--glottal", "--nasal-n"]
    save("n-only", n, compact, strict=False)
    limited, pcm, _ = previous(root / "n-only", 0)
    assert [u["symbol"] for u in limited["unsupported"]] == ["m"]
    assert not any(pcm[:6000]) and any(pcm[2*a:2*(a+6000)])
    save("compact", n, compact + ["--nasal-m"])
    assert (root / "compact/0.wav").read_bytes() != (root / "mane/0.wav").read_bytes()
    phrase_data = encode(longer_phrase())
    (root / "phrase.ostf").write_bytes(phrase_data)
    save("phrase", phrase_data)
    lead = previous(root / "phrase", 0)[0]
    assert [p["symbol"] for p in lead["phonemes"]] == list("neenamae")
    print("Both inventories, 24 ms transition, legacy m, lower reuse and exact incremental mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
