"""Compare timed h with the same engine's explicit unsupported-phone silence."""
import base64
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import COMPACT
from check_melisma import pitch
from check_nasal_n import word
from check_vibrato import MOD
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import UnsupportedPhonemes, run
from reuse import previous

AIR = MOD + ["--aspirate"]


def syllables(vowel):
    score = word("n")
    text, kana = {"a": ("はは", "ハハ"), "e": ("はへ", "ハヘ"), "na": ("はな", "ハナ")}[vowel]
    phones = "ha" + ("na" if vowel == "na" else "h"+vowel)
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = text
    for unit, char, reading, pair in zip(score["lyrics"]["units"], text, kana, (phones[:2], phones[2:]), strict=True):
        unit.update(text=char, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(pair)
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for event, phone in zip(events, phones, strict=True):
        event["symbol"] = phone
    return encode(score)


def verify(root):
    data = syllables("a")
    (root / "haha.ostf").write_bytes(data)

    def save(label, source=data, engine=AIR, prior=None, strict=True):
        return run(source, root / label, MOD, routes={"voice.lead": engine},
                   strict=strict, mix=True, reuse=root / prior if prior else None)

    try:
        save("blocked", engine=MOD)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 2
    else:
        raise AssertionError("h accepted by old inventory")
    save("silence", engine=MOD, strict=False)
    modes = save("haha", prior="silence")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("silence", "haha")).values()
    job, pcm, points = previous(root / "haha", 0)
    for i in (1, 3):
        # Re-enter at the vowel without the preceding h in the request.
        offset = points[i]["frame"] - job["pcm"]["startFrame"]
        shape = dict(job["pcm"], startFrame=points[i]["frame"],
                     frameCount=job["pcm"]["frameCount"]-offset)
        suffix = dict(job, pcm=shape, phonemes=job["phonemes"][i:], resume=points[i])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*offset:]
        assert answer["checkpoints"] == points[i:]
    assert [p["startFrame"] for p in job["phonemes"]] == [21000, 24000, 72000, 78000]
    assert not any(old[:3000])
    assert previous(root / "haha", 1)[1] == previous(root / "silence", 1)[1]
    results = []
    for start, stop in [(0, 3000), (51000, 57000)]:
        air = rms(new[start+720:stop-864])
        vowel = rms(new[stop+1440:stop+4320])
        join = [rms(new[i:i+240]) for i in range(stop-480, stop+1440, 240)]
        print("h, vowel, join", round(air), round(vowel), list(map(round, join)))
        assert 0.03 < air/vowel < .85 and min(join) > 100
        results.append(dict(air=air, vowel=vowel, join=join))
    hz = pitch(new, 57000+2400)
    print("second vowel Hz", hz)
    assert abs(hz-349.23) < 1
    (root / "measurements.json").write_bytes(encode(dict(windows=results, hz=hz)))
    changed = syllables("e")
    edits = save("partial", changed, prior="haha")
    assert [r["mode"] for r in edits] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    a, e = (previous(root / name, 0)[1] for name in ("haha", "fresh"))
    cut = 2*(57000-864)
    assert a[:cut] == e[:cut] and a[cut:114000] != e[cut:114000]
    save("compact", engine=COMPACT + ["--glottal", "--aspirate"])
    compact, alt, _ = previous(root / "compact", 0)
    assert compact["pcm"] == job["pcm"] and not compact["unsupported"]
    assert alt != a and any(alt[:6000])
    hana = syllables("na")
    (root / "hana.ostf").write_bytes(hana)
    save("hana", hana)
    save("legacy", hana, engine=MOD, strict=False)
    matched(root, ("legacy", "hana"))
    print("Strict diagnostics, singer switch, lookahead, lower reuse and exact mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
