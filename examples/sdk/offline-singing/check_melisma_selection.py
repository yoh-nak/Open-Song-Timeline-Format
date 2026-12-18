"""Reselect a vowel without changing its three note gates or per-note pitch curves."""
import json
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch

from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY, SOURCE, pitch
from check_negotiation import node
from check_voice_choices import encode
from negotiate import exchange, run
from ostf_sdk._singing_preflight import _SelectionError
from reuse import previous


def verify(root):
    policy = json.loads(POLICY)
    policy["choices"][0]["symbols"] = ["s", "ɑ"]
    alternate = encode(policy)
    (root / "alternate.json").write_bytes(alternate)

    def save(name, engine=COMPACT, source=SOURCE, choices=alternate, **options):
        return run(source, root / name, COMPACT, routes={"voice.lead": engine},
                   ipa_choices=choices, mix=True, **options)

    save("before", EXTENDED, strict=True)
    plans = save("dry", inspect_only=True)
    group, = plans[0]["phonemeIssues"]
    assert group["alternatives"] == [["s", "a"]]
    assert [e["eventId"] for e in group["events"]] == ["held.0", "held.1", "held.2"]
    assert all(e["sourceEventId"] is None for e in group["events"])
    assert not plans[1]["unsupported"] and not (root / "dry").exists()
    timing = group["timingChange"]
    assert timing["symbolIndices"] == [0, 1, 1, 1]
    assert timing["frames"] == [21000, 24000, 60000, 108000, 156000]
    assert [n["midi"] for n in group["notes"]] == [62, 65, 69]
    assert [c["points"][0]["value"] for c in group["pitchCurves"]] == [0, 50, -25]
    (root / "plans.json").write_bytes(encode(plans))

    def select(issue):
        row = dict(voiceId="voice.lead", unitId="unit.sa", selectionId=issue["selectionId"],
                   symbols=["s", "a"])
        return encode(dict(format="offline-selection/1", selections=[row]))

    selected = select(group)
    (root / "selected.json").write_bytes(selected)
    reports = save("after", strict=True, apply_ipa=selected, reuse=root / "before")
    assert [r["mode"] for r in reports] == ["full", "reused"]
    assert reports[0]["timingChanges"] == [dict(timing, selectedSymbols=["s", "a"])]
    save("control", choices=POLICY, strict=True)
    assert (root / "after/mix.wav").read_bytes() == (root / "control/mix.wav").read_bytes()
    job, pcm, _ = previous(root / "after", 0)
    assert job["notes"] == group["notes"] and job["pitchCurves"] == group["pitchCurves"]
    assert [p["symbol"] for p in job["phonemes"]] == ["s", "a", "a", "a"]
    assert [p["resolvedNoteId"] for p in job["phonemes"]] == timing["noteIds"]
    samples = struct.unpack("<135480h", pcm)
    assert any(samples[:3000])
    measured = []
    for start, midi, cents in [(24000, 62, 0), (60000, 65, 50), (108000, 69, -25)]:
        hz = pitch(samples, start - 21000 + 9000)
        assert abs(hz - 440 * 2 ** ((midi - 69 + cents/100) / 12)) < .25
        measured.append(round(hz, 2))

    edited = json.loads(SOURCE)
    edited["tracks"][0]["clips"][0]["notes"][1]["pitch"] += 2
    changed = encode(edited)
    with patch("negotiate.exchange", wraps=exchange) as calls:
        for engine, data in [(COMPACT, changed), (node, SOURCE)]:
            try:
                save("bad", engine, data, strict=True, apply_ipa=selected)
            except _SelectionError as exc:
                voice, = exc.report["recovery"]["voices"]
                issue, = voice["phonemeIssues"]
            else:
                raise AssertionError("stale choice accepted")
            assert issue["timingChange"] == timing
            if engine == COMPACT:
                assert issue["notes"][1]["midi"] == 67
                refreshed = select(issue)
            else:
                assert issue["noAlternativeReason"] == "no-compatible-variant"
                assert issue["alternatives"] == [] and "selectionId" not in issue
        assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
        assert not (root / "bad").exists()
    updated = save("edited", source=changed, strict=True, apply_ipa=refreshed, reuse=root / "after")
    assert [r["mode"] for r in updated] == ["partial", "reused"]
    save("fresh", source=changed, choices=POLICY, strict=True)
    assert (root / "edited/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    edited_pcm = previous(root / "edited", 0)[1]
    shifted = pitch(struct.unpack("<135480h", edited_pcm), 60000 - 21000 + 9000)
    assert abs(shifted - 440 * 2 ** ((67.5 - 69) / 12)) < .25
    print("Measured Hz", measured, "edited middle", round(shifted, 2), "both reference mixes exact")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
