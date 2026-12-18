"""Exercise authored IPA selection independently from engine-specific approximation."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_continuous import mix
from check_mapping import COMPACT, EXTENDED, MAP, refuse
from negotiate import run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _choices
from reuse import previous

HERE = Path(__file__).resolve().parent
SCORE = (HERE / "variants.ostf").read_bytes()
CHOICES = (HERE / "choices.json").read_bytes()


def verify(root):
    # Compare the JSON representation: SDK alignment ID tuples serialize as arrays.
    requests = json.loads(json.dumps(_requests(SCORE)))

    def save(name, choices, prior=None, engine=EXTENDED, mapping=None):
        dest = root / name
        reports = run(SCORE, dest, engine, strict=True, reuse=prior, ipa_map=mapping, ipa_choices=choices)
        mix(dest)
        for i, original in enumerate(requests):
            job, pcm, _ = previous(dest, i)
            for key in ("units", "alignments", "notes", "pitchCurves", "sourceSha256", "pcm"):
                assert job[key] == original[key]
            assert len(original["phonemes"]) == len(job["phonemes"])
            for old, new in zip(original["phonemes"], job["phonemes"]):
                assert new == dict(old, symbol=new["symbol"])
                begin = 2 * (new["startFrame"] - job["pcm"]["startFrame"])
                end = 2 * (new["endFrame"] - job["pcm"]["startFrame"])
                assert any(pcm[begin:end])
        return reports

    save("written", None)
    selected = save("selected", CHOICES, root / "written")
    full = save("full", CHOICES)
    assert [r["mode"] for r in selected] == ["partial", "reused"]
    for i, report in enumerate(selected):
        assert report["renderSha256"] == full[i]["renderSha256"]
        assert (root / "selected" / f"{i}.wav").read_bytes() == (root / "full" / f"{i}.wav").read_bytes()
    assert (root / "written/0.wav").read_bytes() != (root / "selected/0.wav").read_bytes()
    lead = selected[0]["ipaDecisions"]
    lower = selected[1]["ipaDecisions"]
    assert (lead[2]["language"], lead[2]["selection"], lead[2]["requested"]) == ("es", "unique", "a")
    assert (lower[1]["language"], lower[1]["selection"], lower[1]["requested"]) == ("en", "preferred", "ɑ")
    assert [e["selected"] for e in lead[3:5]] == ["s", "ɯ"]
    assert "selected" not in lower[2]
    print("lead", selected[0]["replacedFrames"], "lower reused; both WAVs matched full render")

    config = json.loads(CHOICES)
    override = deepcopy(config)
    override["choices"][1]["symbols"] = ["a"]
    changed = save("explicit", json.dumps(override).encode(), root / "selected")
    assert changed[0]["mode"] == "reused" and changed[1]["mode"] == "partial"
    assert changed[1]["ipaDecisions"][1]["selection"] == "explicit"
    save("restored", None, root / "explicit")
    assert (root / "restored/duet.wav").read_bytes() == (root / "written/duet.wav").read_bytes()

    compact = save("compact", CHOICES, root / "selected", COMPACT, MAP)
    event = compact[0]["ipaDecisions"][4]
    assert [event[k] for k in ("source", "selected", "requested", "action")] == [
        "u", "ɯ", "u", "approximation"]
    assert compact[1]["ipaDecisions"][1]["requested"] == "a"
    inspection = run(SCORE, root / "dry", COMPACT, inspect_only=True, ipa_map=MAP, ipa_choices=CHOICES)
    assert not (root / "dry").exists()
    for plan, result in zip(inspection, compact):
        assert plan["ipaDecisions"] == result["ipaDecisions"] and not plan["unsupported"]
    print("explicit override, restoration, inspection and compact approximation passed")

    with patch("negotiate.exchange") as engine:
        for change in (dict(language="xx"), dict(voiceId="absent"), dict(unitId="missing"),
                       dict(symbols=["u"]), dict(sourceSymbols=["s", "i"]),
                       dict(eventIds=["a.lead.2", "s.lead.2"]),
                       dict(voiceId="voice.lower", eventIds=["a.lower.2"], sourceSymbols=["u"])):
            invalid = deepcopy(config)
            invalid["choices"][2].update(change)
            refuse(run, SCORE, root / "bad", EXTENDED, ipa_choices=json.dumps(invalid).encode())
        invalid = deepcopy(config)
        invalid["choices"].append(config["choices"][0])
        refuse(run, SCORE, root / "bad", EXTENDED, ipa_choices=json.dumps(invalid).encode())
        engine.assert_not_called()
        assert not (root / "bad").exists()
    for preferred in (False, True):
        ambiguous = deepcopy(requests)
        unit = next(u for u in ambiguous[1]["units"] if u["id"] == "u.1")
        for variant in unit["phonetics"]:
            if variant["language"] == "en":
                variant["preferred"] = preferred
        refuse(_choices, ambiguous, CHOICES)
    assert SCORE == (HERE / "variants.ostf").read_bytes()
    print("stale, ambiguous, duplicate and mismatched choices refused")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        root.mkdir(parents=True, exist_ok=False)
        verify(root)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
