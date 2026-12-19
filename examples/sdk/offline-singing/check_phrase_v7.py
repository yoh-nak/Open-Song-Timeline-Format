"""Japanese/French wind duet with a singer-specific authored fallback."""
from concurrent.futures import ProcessPoolExecutor
import json
import hashlib
import math
from pathlib import Path
import sys

from check_balanced_breath import db, matched, previous, read_stem, samples
from check_phrase_v2 import capabilities
from check_mixed_entries import frequency
from negotiate import UnsupportedPhonemes, run
from wind_song import connected_singer, encode, voice_choices, wind

EXPLICIT = """
    --phrase-v6 --timed-vibrato --final-breath --breath-fade --balanced-breath
    --m-closure --n-fundamental --close-support --close-join --ni-bridge
    --ni-balance --ni-range --wide-m --descending-no
""".split()


def take(args, *, compare_flags=None, common_flags=(), lower_flags=(), old_lower_flags=()):
    root, label = args
    compact = int(label.endswith("-swap"))
    source = (root/("edit.ostf" if label in ("partial", "fresh") else "wind.ostf")).read_bytes()
    flags = ["--phrase-v6"] if label.startswith("old") else ["--phrase-v7"]
    if label.startswith("explicit"):
        flags = EXPLICIT
    if compare_flags is not None:
        flags = ["--phrase-v7", *common_flags] + ([] if label.startswith("old") else compare_flags)
    commands = [connected_singer("compact" if i == compact else "extended")+flags for i in range(2)]
    commands[1].extend(old_lower_flags if label.startswith("old") else lower_flags)
    prior = root/"new" if label == "partial" else None
    voice = ("voice.lead", "voice.lower")[compact]
    reports = run(source, root/label, commands[1], routes={"voice.lead": commands[0]},
                  voice_choices={voice: voice_choices(source, compact)},
                  strict=True, mix=True, reuse=prior)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    assert modes == (["reused", "partial"] if prior else ["full", "full"])


def generate(root, renderer=take):
    root.mkdir(parents=True)
    source = wind()
    (root/"wind.ostf").write_bytes(source)
    edit = json.loads(source)
    edit["tracks"][1]["clips"][0]["notes"][-1]["pitch"] += 2
    (root/"edit.ostf").write_bytes(encode(edit))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ["old", "new", "old-swap", "new-swap"]
        if renderer is take:
            labels += ["explicit", "explicit-swap"]
        list(pool.map(renderer, [(root, k) for k in labels]))
        list(pool.map(renderer, [(root, k) for k in ("partial", "fresh")]))


def verify(root):
    source = wind()
    assert (root/"wind.ostf").read_bytes() == source
    digest = hashlib.sha256(source).hexdigest()
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    rows = []
    for compact, tag in enumerate(("", "-swap")):
        commands = [connected_singer("compact" if i == compact else "extended") for i in range(2)]
        try:
            run(source, root/("blocked"+tag), commands[1]+["--phrase-v7"],
                routes={"voice.lead": commands[0]+["--phrase-v7"]}, strict=True, inspect_only=True)
        except UnsupportedPhonemes as exc:
            report = exc.report
            assert report["sourceSha256"] == digest and report["blockedVoiceCount"] == 1
            assert report["unsupportedEventCount"] == 9
            issues = report["voices"][compact]["unsupported"]
            assert len(issues) == 9 and not report["voices"][1-compact]["unsupported"]
            (root/f"diagnostics{tag}.json").write_bytes(encode(report))
        else:
            raise AssertionError("missing strict IPA diagnostics")
        old, new, explicit = [root/(k+tag) for k in ("old", "new", "explicit")]
        assert (new/"mix.wav").read_bytes() == (explicit/"mix.wav").read_bytes()
        matched(root/f"wind{tag}-ab.wav", [read_stem(d/"mix.wav") for d in (old, new)])
        for v in (0, 1):
            before, raw, points = previous(old, v)
            job, pcm, states = previous(new, v)
            assert (job, pcm, states) == previous(explicit, v)
            assert job["capabilities"] == capabilities(commands[v]+EXPLICIT)
            assert {k for k in job if job[k] != before[k]} == {"capabilities", "requestId"}
            assert job["sourceSha256"] == digest and not job["unsupported"]
            assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
            assert job["pcm"]["startFrame"] == 21600 and job["pcm"]["frameCount"] == 211200
            assert len(raw) == len(pcm) == 2*(211200+480)
            assert [s["frame"] for s in states] == [s["frame"] for s in points]
            assert [states[i]["frame"] for i in (0, 1, 24, 25, 30)] == [21600, 24000, 166200, 169800, 229200]
            assert [(p["frame"], p["value"]) for p in job["pitchCurves"][0]["points"]] == [
                (48000, 0), (60000, 20), (63600, 25), (67200, 0)]
            units = json.loads(source)["lyrics"]["units"]
            assert {u["id"]: u for u in units} == {u["id"]: u for u in job["units"]}
            assert {u["phonetics"][0]["language"] for u in units} == {"ja", "fr"}
            expected = [p for u in units for p in u["phonetics"][-1 if v == compact else 0]["symbols"]]
            assert [e["symbol"] for e in job["phonemes"]] == expected
            if v == compact:
                authored = json.loads(source)["tracks"][v]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
                assert [(e["id"], e["symbol"]) for e, p in zip(authored, expected, strict=True)
                        if e["symbol"] != p] == [(e["eventId"], e["symbol"]) for e in issues]
            x, y = samples(raw), samples(pcm)
            assert raw != pcm and max(map(abs, y)) < 32767
            hz = 440*2**((job["notes"][4]["midi"]-69+.2)/12)
            cents = 1200*math.log2(frequency(y, 60000-21600-1200, hz)/hz)
            print(tag, v, cents, db(y)-db(x), flush=True)
            assert abs(cents) < 5 and abs(db(y)-db(x)) < .1
            matched(root/f"voice{v}{tag}-ab.wav", [list(x), list(y)])
            rows.append(dict(swap=bool(tag), voice=v, bendErrorCents=cents, levelDeltaDb=db(y)-db(x)))
    (root/"measurements.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
