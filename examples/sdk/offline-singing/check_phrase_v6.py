"""Combine nasal, open vowel and stop transitions in a Japanese/Spanish duet."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path
import sys

from check_mi_arrival import take
from check_nasal_crossing import rms, trace
from check_open_bridge import (BASE, curve_error, excitation, generate, high_line, level,
                               matched, previous, read_stem, samples)
from check_phrase_v2 import capabilities, COMPACT, EXTENDED
from check_stop_closure import drop
from check_stop_rise import steps
from negotiate import UnsupportedPhonemes
from wind_song import encode

STOPS = ["--alveolar-t", "--bilabial-p", "--velar-k"]


def bird(edit):
    song = json.loads(high_line(edit))
    lyrics = song["lyrics"]
    lyrics["phrases"][1]["text"] = "no me iré、あのとり"
    song["song"]["title"] = "。".join(p["text"] for p in lyrics["phrases"])
    for unit, kana, phones in zip(lyrics["units"][13:15], "とり", ("to", "ɾi"), strict=True):
        unit.update(text=kana, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(phones)
    for track in song["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, phone in zip(events[21:25], "toɾi", strict=True):
            event["symbol"] = phone
    return encode(song)


def measure(args):
    root, swap, voice = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(voice) else "extended"
    command = COMPACT if name == "compact" else EXTENDED
    entries = [previous(root/(label+tag), voice) for label in ("old", "new")]
    (old, raw, points), (job, pcm, states) = entries
    explicit = BASE+["--open-bridge", "--stop-closure", "--voiced-rise"]+STOPS
    assert job["capabilities"] == capabilities(command+explicit)
    assert not job["unsupported"] and len(states) == 36
    assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
    assert [s["frame"] for s in states] == [s["frame"] for s in points]
    assert [t["bpm"] for t in job["tempos"]] == [104, 84, 72, 96, 66]
    assert job["pcm"]["startFrame"] == 24923 and len(raw) == len(pcm) == 2*(359812+480)
    assert [states[k]["frame"] for k in (21, 22, 29, 31)] == [203766, 207766, 298099, 311099]
    assert [job["phonemes"][k]["symbol"] for k in (21, 22, 29, 30, 31)] == list("tonoa")
    assert {u["phonetics"][0]["language"] for u in job["units"]} == {"ja", "es"}
    x, y = samples(raw), samples(pcm)
    assert max(map(abs, y)) < 32767

    def metric(z):
        a, b, c = (states[k]["frame"]-24923 for k in (21, 22, 31))
        return [drop(z, a), steps(z, b)[0], level(z, c)]

    before, after = metric(x), metric(y)
    assert before[0] < after[0] and 0 < after[1] < before[1] and after[2] > before[2]
    phase, _, _ = excitation(entries[1], name)
    error = curve_error(job, states, phase)
    assert error < .001
    nasal = []
    if voice:
        for entry in entries:
            result = trace(*entry, name, 29, interval=(70, 60), raw_drive=True)
            nasal.append(rms(result[-1]))
        assert nasal[1] < nasal[0]
    return dict(singer=name, voice=voice, before=before, after=after, curveCents=error, nasalRmsCents=nasal)


def verify(root):
    source = (root/"lines.ostf").read_bytes()
    assert source == bird(False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        # A worker must return the full two-voice diagnostic and stay usable.
        try:
            pool.submit(take, source, root/"unsupported", ["--phrase-v5"], False).result()
        except UnsupportedPhonemes as exc:
            report = exc.report
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert report["blockedVoiceCount"] == report["unsupportedEventCount"] == 2
            assert {v["trackId"] for v in report["voices"]} == {"lead", "lower"}
            assert not (root/"unsupported/mix.wav").exists()
            for voice in report["voices"]:
                assert voice["unsupported"] == [dict(eventId=voice["trackId"]+".5.p0.line1",
                                                    alphabet="ipa", symbol="t")]
            (root/"unsupported.json").write_bytes(encode(report))
        else:
            raise AssertionError("expected unsupported /t/ before enabling stops")
        rows = list(pool.map(measure, [(root, swap, v) for swap in (False, True) for v in (0, 1)]))
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    for tag in ("", "-swap"):
        matched(root/f"bird{tag}-ab.wav", [read_stem(root/(label+tag)/"mix.wav") for label in ("old", "new")])
    (root/"metrics.json").write_bytes(encode(rows))
    print(rows)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, ["--phrase-v5"]+STOPS, ["--phrase-v6"], bird)
    verify(root)
