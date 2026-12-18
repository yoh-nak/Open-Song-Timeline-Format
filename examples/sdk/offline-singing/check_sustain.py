"""Compare one long IPA vowel with an independently authored event per note."""
import hashlib
import json
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch

from check_continuous import mix
from check_mapping import EXTENDED, refuse
from check_melisma import pitch, SOURCE as SPLIT
from negotiate import run
from reuse import previous

HERE = Path(__file__).resolve().parent
SOURCE = (HERE / "sustain.ostf").read_bytes()
HOLD = [("voice.lead", "sustain")]


def verify(root):
    with patch("negotiate.exchange") as exchange:
        for selection in ([], HOLD * 2, [("voice.lead", "missing")], [("wrong", "sustain")],
                          HOLD + [("voice.lead", "missing")]):
            refuse(run, SOURCE, root / "invalid", EXTENDED, holds=selection)
        for case in ("gap", "order", "end", "assigned", "consonant", "collision"):
            score = json.loads(SOURCE)
            clip = score["tracks"][0]["clips"][0]
            onset, vowel = clip["vocalPerformances"][0]["phonemeEvents"]
            if case == "gap":
                clip["notes"][0]["duration"] -= 1
            elif case == "order":
                score["lyrics"]["alignments"][0]["noteIds"].reverse()
            elif case == "end":
                vowel["duration"] -= 1
            elif case == "assigned":
                vowel["noteId"] = "lead.0"
            elif case == "consonant":
                vowel["symbol"] = "s"
            else:
                onset["id"] = "sustain.hold.0"
            refuse(run, json.dumps(score).encode(), root / "invalid", EXTENDED, holds=HOLD)
        exchange.assert_not_called()

    for name, command in [("held", EXTENDED), ("probe", ["node", str(HERE / "harmonic.mjs")])]:
        dest, reference = root / name, root / (name + "-split")
        plan = run(SOURCE, dest, command, holds=HOLD, inspect_only=True)
        assert not dest.exists()
        reports = run(SOURCE, dest, command, holds=HOLD, strict=name == "held")
        run(SPLIT, reference, command, strict=name == "held")
        audit, = reports[0]["holdExpansions"]
        assert plan[0]["holdExpansions"] == [audit] and "holdExpansions" not in reports[1]
        assert audit["sourceEventId"] == "sustain" and audit["symbol"] == "a"
        assert audit["ticks"] == [960, 1920, 2880, 3840]
        assert audit["frames"] == [24000, 60000, 108000, 156000]
        assert audit["noteIds"] == ["lead.0", "lead.1", "lead.2"]
        for i in range(2):
            job, pcm, states = previous(dest, i)
            other, expected, checkpoints = previous(reference, i)
            assert job["sourceSha256"] == hashlib.sha256(SOURCE).hexdigest()
            for key in ("notes", "alignments", "units", "pitchCurves", "pcm"):
                assert job[key] == other[key]
            assert pcm == expected
            # IDs differ by construction. Compare the state at each acoustic boundary.
            assert [(x["frame"], x["state"]) for x in states or []] == [
                (x["frame"], x["state"]) for x in checkpoints or []]
            assert (dest / f"{i}.wav").read_bytes() == (reference / f"{i}.wav").read_bytes()
        lead, pcm, _ = previous(dest, 0)
        onset, *parts = lead["phonemes"]
        assert onset["clip_offset_tick"] == -120 and onset["startFrame"] == 21000
        assert [p["id"] for p in parts] == audit["eventIds"]
        assert [p["resolvedNoteId"] for p in parts] == audit["noteIds"]
        print(name, len(pcm)//2, "frames, identical stems, unsupported", plan[0]["unsupported"])
        if name == "probe":
            assert len(plan[0]["unsupported"]) == 1 and "s.lead" in str(plan[0]["unsupported"])
            assert not any(pcm[:6000])
        else:
            assert len(pcm) == 135480*2 and any(pcm[:6000])
            mix(dest)

    score = json.loads(SOURCE)
    curve = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"][1]
    curve.update(interpolation="linear", points=[dict(at=t, value=v) for t, v in
                 [(960, -300), (1200, 50), (1680, 50), (1920, 375)]])
    data = json.dumps(score, ensure_ascii=False, indent=2).encode()
    (root / "glide.ostf").write_bytes(data)
    run(data, root / "glide", EXTENDED, strict=True, holds=HOLD, reuse=root / "held")
    run(data, root / "fresh", EXTENDED, strict=True, holds=HOLD)
    for i in range(2):
        _, pcm, states = previous(root / "glide", i)
        assert (pcm, states) == previous(root / "fresh", i)[1:]
        assert (pcm == previous(root / "held", i)[1]) == (i == 1)
    mix(root / "glide")
    samples = struct.unpack("<135480h", previous(root / "glide", 0)[1])
    for frame, midi in [(33000, 62), (80000, 65.5), (117000, 68.75)]:
        hz = pitch(samples, frame - 21000)
        print(frame, round(hz, 2), "Hz")
        assert abs(hz - 440 * 2 ** ((midi-69)/12)) < .25


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
