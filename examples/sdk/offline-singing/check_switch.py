"""Switch the lead singer without rewriting a held vowel or resynthesizing harmony."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_continuous import mix
from check_mapping import COMPACT, EXTENDED, MAP, refuse
from negotiate import run
from reuse import previous

HERE = Path(__file__).resolve().parent
SCORE = (HERE / "switch.ostf").read_bytes()
POLICY = (HERE / "switch.json").read_bytes()
HOLD = [("voice.lead", "a.lead.2")]


def verify(root):
    def process(name, singer, prior=None, policy=POLICY, inspect=False, mapping=MAP):
        dest = root / name
        reports = run(SCORE, dest, EXTENDED, routes={"voice.lead": singer}, strict=True,
                      holds=HOLD, ipa_choices=policy, ipa_map=mapping, inspect_only=inspect,
                      reuse=root / prior if prior else None)
        if inspect:
            assert not dest.exists()
        else:
            mix(dest)
        return reports

    with patch("negotiate.exchange") as contact:
        for field, value in (("eventIds", ["s.lead.2", "a.lead.2.hold.0"]),
                             ("sourceSymbols", ["s", "a"]), ("language", "en"),
                             ("timing", {}), ("symbols", ["s", "a"])):
            bad = json.loads(POLICY)
            bad["choices"][2][field] = value
            refuse(process, "invalid", EXTENDED, policy=json.dumps(bad).encode())
        for version in (1, 2, 3):
            refuse(process, "invalid", EXTENDED, policy=POLICY.replace(b"/4", f"/{version}".encode()))
        bad = json.loads(SCORE)
        bad["lyrics"]["units"][2]["phonetics"][1]["symbols"] = ["s", "s"]
        refuse(run, json.dumps(bad).encode(), root / "invalid", EXTENDED, holds=HOLD, ipa_choices=POLICY)
        contact.assert_not_called()

    unmapped = run(SCORE, root / "dry", COMPACT, holds=HOLD, ipa_choices=POLICY, inspect_only=True)
    unsupported = [e["eventId"] for e in unmapped[0]["unsupported"] if e["symbol"] == "ɯ"]
    assert unsupported == ["a.lead", "a.lead.2.hold.0", "a.lead.2.hold.1", "a.lead.2.hold.2"]
    refuse(process, "invalid", COMPACT, mapping=None)
    invalid = json.loads(MAP)
    invalid["engines"]["formants-compact/1"][0]["to"] = "s"
    refuse(process, "invalid", COMPACT, mapping=json.dumps(invalid).encode())
    assert not (root / "invalid").exists()
    first = process("extended", EXTENDED)
    plan = process("inspection", COMPACT, inspect=True)
    second = process("compact", COMPACT, "extended")
    process("fresh", COMPACT)
    back = process("restored", EXTENDED, "compact")
    for reports, symbol in [(first, "ɯ"), (second, "u"), (back, "ɯ")]:
        parts = [d for d in reports[0]["ipaDecisions"] if d.get("sourceEventId") == "a.lead.2"]
        assert [p["noteId"] for p in parts] == ["lead.2", "lead.2b", "lead.2c"]
        assert [(p["startFrame"], p["endFrame"]) for p in parts] == [
            (108000, 124000), (124000, 140000), (140000, 156000)]
        assert all((p["language"], p["source"], p["selected"], p["requested"]) ==
                   ("ja", "u", "ɯ", symbol) for p in parts)
        assert all(p["action"] == ("native" if symbol == "ɯ" else "approximation") for p in parts)
        assert reports[0]["ipaDecisions"][2]["language"] == "es"
        assert reports[1]["ipaDecisions"][1]["language"] == "en"
        assert [p["language"] for p in reports[0]["ipaDecisions"][-2:]] == ["zh", "fr"]
    for i in range(2):
        assert plan[i]["ipaDecisions"] == second[i]["ipaDecisions"]
        original, pcm, states = previous(root / "extended", i)
        changed, audio, points = previous(root / "compact", i)
        assert original["sourceSha256"] == changed["sourceSha256"] == hashlib.sha256(SCORE).hexdigest()
        for key in ("notes", "alignments", "units", "pitchCurves", "pcm"):
            assert original[key] == changed[key]
        assert (pcm == audio) == (i == 1)
        assert (audio, points) == previous(root / "fresh", i)[1:]
        assert (pcm, states) == previous(root / "restored", i)[1:]
        assert (root / "extended" / f"{i}.wav").read_bytes() == (root / "restored" / f"{i}.wav").read_bytes()
    assert second[1]["mode"] == back[1]["mode"] == "reused"
    print("Repeated ja vowel, frames 108000..156000. Lower reused. Both stems restored exactly.")

    # Compare against an explicit three-event score with no hold or choice for this unit.
    split = json.loads(SCORE)
    events = split["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[4:5] = [dict(events[4], id=f"manual.{i}", start=1920+320*i, duration=320,
                        noteId=note, symbol="ɯ") for i, note in enumerate(("lead.2", "lead.2b", "lead.2c"))]
    policy = json.loads(POLICY)
    policy["choices"].pop()
    run(json.dumps(split).encode(), root / "manual", EXTENDED, strict=True,
        ipa_choices=json.dumps(policy).encode())
    assert previous(root / "manual", 0)[1] == previous(root / "extended", 0)[1]

    # A shorter note partition needs no edits to the pronunciation policy.
    score = json.loads(SCORE)
    clip = score["tracks"][0]["clips"][0]
    clip["notes"][3]["duration"] += clip["notes"].pop(4)["duration"]
    next(a for a in score["lyrics"]["alignments"] if a["id"] == "align.lead.2")["noteIds"].pop()
    updated = run(json.dumps(score).encode(), root / "two", EXTENDED, holds=HOLD,
                  ipa_choices=POLICY, inspect_only=True)
    assert [d["selected"] for d in updated[0]["ipaDecisions"] if d.get("sourceEventId")] == ["ɯ", "ɯ"]


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
