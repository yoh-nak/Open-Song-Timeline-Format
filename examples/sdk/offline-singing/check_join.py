"""Measure voiced release into an explicitly timed s owned by the next lyric."""
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_continuous import COMMAND
from check_mapping import EXTENDED
from check_melisma import pitch
from check_negotiation import node
from negotiate import run
from reuse import previous

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "join.ostf").read_bytes()
SOFT = EXTENDED + ["--soft-s"]


def rms(samples):
    return math.sqrt(sum(s*s for s in samples)/len(samples))


def verify(root):
    def save(name, data=SOURCE, engine=SOFT, prior=None):
        return run(data, root / name, engine, routes={"voice.lower": node},
                   strict=True, voice_ends=True, mix=True, hold_end_pitch=True,
                   reuse=root / prior if prior else None)

    save("original", engine=EXTENDED)
    reports = save("soft", prior="original")
    assert [r["mode"] for r in reports] == ["full", "reused"]
    old, before, _ = previous(root / "original", 0)
    job, after, _ = previous(root / "soft", 0)
    assert previous(root / "original", 1)[1] == previous(root / "soft", 1)[1]
    for key in ("sourceSha256", "phonemes", "notes", "units", "pitchCurves", "pcm", "endPitch"):
        assert job[key] == old[key]
    assert job["capabilities"]["preSReleaseFrames"] == 576
    assert job["capabilities"]["timing"]["lookaheadFrames"] == 1440
    _, vowel, consonant, following = job["phonemes"]
    assert vowel["endFrame"] == consonant["startFrame"] == 72000
    assert consonant["endFrame"] == following["startFrame"] == job["notes"][1]["startFrame"] == 78000
    assert job["notes"][0]["endFrame"] == 60000
    offset = job["pcm"]["startFrame"]
    edge = 72000 - offset
    a, b = [struct.unpack(f"<{len(pcm)//2}h", pcm) for pcm in (before, after)]
    assert a[:edge-576] == b[:edge-576]
    assert abs(pitch(b, 63000-offset) - 466.16) < .25
    for samples in (a, b):
        print("last 2 ms RMS", round(rms(samples[edge-96:edge]), 2),
              "boundary delta", abs(samples[edge] - samples[edge-1]),
              "middle s RMS", round(rms(samples[edge+2000:edge+4000]), 2))
    assert rms(b[edge-96:edge]) < rms(a[edge-96:edge]) * .25
    assert abs(b[edge] - b[edge-1]) < abs(a[edge] - a[edge-1])
    assert a[edge+2000:edge+4000] == b[edge+2000:edge+4000] and any(b[edge+2000:edge+4000])
    assert any(b[edge+6000:edge+9000])

    # Changing the next syllable must invalidate its preceding transition.
    score = json.loads(SOURCE)
    score["lyrics"]["phrases"][0]["text"] = "さう"
    unit = score["lyrics"]["units"][1]
    unit.update(text="う", pronunciation="ウ")
    unit["phonetics"][0]["symbols"] = ["u", "u"]
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["symbol"] = "u"
    changed = json.dumps(score).encode()
    edit = save("edited", changed, prior="soft")
    save("fresh", changed)
    assert [r["mode"] for r in edit] == ["partial", "reused"]
    assert edit[0]["replacedFrames"][0] == 72000-1440
    assert previous(root / "edited", 0)[1:] == previous(root / "fresh", 0)[1:]
    restored = save("restored", prior="edited")
    assert restored[0]["mode"] == "partial"
    assert previous(root / "restored", 0)[1:] == (after, previous(root / "soft", 0)[2])
    assert (root / "restored/mix.wav").read_bytes() == (root / "soft/mix.wav").read_bytes()

    # No effect for an existing coda, a rest or an unrelated vowel transition.
    gap = json.loads(SOURCE)
    gap["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][1]["duration"] -= 1
    for label, data in [("gap", json.dumps(gap).encode()), ("coda", (HERE / "coda.ostf").read_bytes()),
                        ("vowels", changed)]:
        save(label, data, COMMAND)
        save(label+"-soft", data, COMMAND + ["--soft-s"])
        assert previous(root / label, 0)[1] == previous(root / (label+"-soft"), 0)[1]
    # Eight ticks at 60 BPM give 400 frames. Only the final 200 may be attenuated.
    short = json.loads(SOURCE)
    clip = short["tracks"][0]["clips"][0]
    clip["notes"][0]["duration"] = 1196
    clip["vocalPerformances"][0]["phonemeEvents"][1].update(start=1192, duration=8)
    short_data = json.dumps(short).encode()
    save("short", short_data, COMMAND)
    save("short-soft", short_data, COMMAND + ["--soft-s"])
    normal = previous(root / "short", 0)[1]
    req, soft, _ = previous(root / "short-soft", 0)
    assert req["capabilities"]["timing"]["lookaheadFrames"] == 576
    assert normal[:2*(edge-200)] == soft[:2*(edge-200)]
    assert normal[2*(edge-200):2*edge] != soft[2*(edge-200):2*edge]
    print("short vowel, unchanged controls and incremental restoration verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
