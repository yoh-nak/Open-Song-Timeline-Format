"""Check staggered timing, gain limits, skipped entries and resumed PCM."""
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import sys

from connected_si import read
from focus_s import windows
from weighted_s import fixtures, measure, mixes, previous_by_voice, rms, shifted


def check(root):
    counts = Counter()
    for folder, offset, velocity, label in fixtures(root):
        source = shifted(offset, velocity)
        full = previous_by_voice(folder / "full")
        assert full == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0, 1)]
        assert [r["mode"] for r in reports] == ["reused", "partial"]
        assert reports[1]["resumedAt"] == 100800
        lead, lower = (full[k][0] for k in ("voice.lead", "voice.lower"))
        onset = 136800 + offset * 75 // 2
        note = lower["notes"][7]
        assert note["startFrame"] == onset
        phones = [p for p in lower["phonemes"] if p["resolvedNoteId"] == note["id"]]
        assert [(p["symbol"], p["startFrame"], p["endFrame"]) for p in phones] == [
            ("s", onset-900, onset), ("o", onset, onset+4800)]
        curve = lower["pitchCurves"][2]
        assert curve["targetNoteId"] == note["id"]
        assert [p["frame"] for p in curve["points"]] == [onset, onset+1125, onset+2100, onset+4800]
        assert not list(windows(lead, dict(lower, phonemes=[
            dict(p, namespace="private") for p in lower["phonemes"]])))
        for db, spans, audio in mixes(full, source):
            target = folder / str(db)
            data = json.loads((target / "weighted.json").read_bytes())
            assert data["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert data["spans"] == spans and data["lowerDb"] == db
            assert (data["startFrame"], data["frameCount"]) == (28800, 162480)
            dry, fixed, wet = (audio[k] for k in ("local", "fixed", "weighted"))
            if offset <= 0:
                assert not spans and dry == wet == fixed
                counts["skipped"] += 1
            else:
                span, = spans
                assert (span["startFrame"], span["endFrame"]) == (136800, onset-900)
                a, b = 108000, onset-900-28800
                assert dry[:a+1] == wet[:a+1] and dry[b-1:] == wet[b-1:]
                depth = span["depthDb"]
                assert 0 <= depth <= 6
                ratio = span["lowerRms"] / span["leadRms"]
                if depth == 0:
                    assert wet == dry and ratio <= 10**(-.3)
                    counts["bypass"] += 1
                elif depth == 6:
                    assert wet == fixed and ratio >= 1
                    counts["maximum"] += 1
                else:
                    assert wet != fixed and wet != dry
                    assert abs(ratio * 10**(-depth/20) - 10**(-.3)) < 1e-10
                    counts["partial"] += 1
                print(offset, velocity, label, db, round(depth, 3), flush=True)
            for name, mix in audio.items():
                saved = read(target / (name + ".wav"))
                gain = data["gains"][name]
                assert gain == 2048 / rms(mix) and abs(rms(saved)-2048) < .1
                assert saved == [round(v*gain) for v in mix]
    print(counts)
    assert counts["skipped"] == 24 and sum(counts.values()) == 48
    assert all(counts[k] for k in ("maximum", "partial", "bypass"))
    for a, b in ((0, 1000), (1000, 0), (0, 0)):
        row, = measure({"voice.lead": [a]*2400, "voice.lower": [b]*2400},
                       0, [dict(startFrame=0, endFrame=2400)])
        assert row["depthDb"] == 0


if __name__ == "__main__":
    check(Path(sys.argv[1]))
