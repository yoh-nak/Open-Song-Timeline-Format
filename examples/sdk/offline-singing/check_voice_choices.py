"""Keep independent pronunciation preferences on two voices sharing mixed-language lyrics."""
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_mapping import COMPACT, EXTENDED, MAP, refuse
from check_switch import HOLD, SCORE
from negotiate import run
from reuse import previous

HERE = Path(__file__).resolve().parent
POLICIES = {f"voice.{name}": (HERE / f"{name}-choices.json").read_bytes() for name in ("lead", "lower")}
OPTIONS = ["--soft-s", "--soft-onset"]


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2).encode()


def example():
    # Synthetic alternatives for routing tests, not a pronunciation dictionary.
    score = json.loads(SCORE)
    units = score["lyrics"]["units"]
    for i, lang, tokens in [(0, "ja", ["s", "u"]), (0, "ja", ["ɯ"]), (0, "ja", ["u"]),
                            (2, "ja", ["s", "u"]), (2, "es", ["u"]),
                            (3, "zh", ["i"]), (4, "fr", ["e"])]:
        units[i]["phonetics"].append(dict(alphabet="ipa", language=lang, symbols=tokens))
    return encode(score)


def verify(root):
    data = example()
    (root / "voices.ostf").write_bytes(data)

    def save(name, lead=EXTENDED, prior=None, policies=POLICIES, **kwargs):
        return run(data, root / name, EXTENDED + OPTIONS, routes={"voice.lead": lead + OPTIONS},
                   strict=True, holds=HOLD, mix=True, voice_choices=policies,
                   reuse=root / prior if prior else None, **kwargs)

    with patch("negotiate.exchange") as contact:
        refuse(save, "invalid", policies={"voice.lower": POLICIES["voice.lead"]})
        refuse(save, "invalid", policies={"unknown": POLICIES["voice.lead"]})
        refuse(save, "invalid", ipa_choices=POLICIES["voice.lead"])
        first = json.loads(POLICIES["voice.lead"])
        first["choices"].append(json.loads(POLICIES["voice.lower"])["choices"][0])
        refuse(save, "invalid", policies={"voice.lead": encode(first)})
        contact.assert_not_called()

    initial = save("both")
    plan = save("inspect", COMPACT, inspect_only=True)
    assert not (root / "inspect").exists()
    # Splitting a shared policy into track files must preserve the complete plan.
    shared = dict(format="ipa-choice/5", choices=[
        row for data_file in POLICIES.values() for row in json.loads(data_file)["choices"]])
    combined = save("dry", COMPACT, policies=None, ipa_choices=encode(shared), inspect_only=True)
    assert combined == plan
    single = save("dry", COMPACT, policies={"voice.lead": POLICIES["voice.lead"]}, inspect_only=True)
    assert single[0] == plan[0] and "ipaCandidates" not in single[1]
    assert all(d["source"] == d["requested"] for d in single[1]["ipaDecisions"])
    switched = save("switched", COMPACT, "both")
    assert [r["mode"] for r in switched] == ["full", "reused"]
    assert initial[1]["ipaCandidates"] == switched[1]["ipaCandidates"]
    assert initial[1]["ipaDecisions"] == switched[1]["ipaDecisions"]
    assert previous(root / "both", 1) == previous(root / "switched", 1)
    assert previous(root / "both", 0)[1] != previous(root / "switched", 0)[1]
    for i, languages in enumerate((["ja", "en", "ja", "zh", "fr"], ["ja", "en", "es", "zh", "fr"])):
        assert plan[i]["ipaCandidates"] == switched[i]["ipaCandidates"]
        assert plan[i]["ipaDecisions"] == switched[i]["ipaDecisions"]
        assert [r["language"] for r in plan[i]["ipaCandidates"]] == languages
        assert not plan[i]["unsupported"]
        a, b = (previous(root / folder, i)[0] for folder in ("both", "switched"))
        for key in ("sourceSha256", "units", "notes", "alignments", "pitchCurves", "pcm"):
            assert a[key] == b[key]
        assert [dict(p, symbol="") for p in a["phonemes"]] == [dict(p, symbol="") for p in b["phonemes"]]
    assert [r["candidateRank"] for r in plan[0]["ipaCandidates"]] == [2]*5
    assert [r["candidates"][0]["missingIPA"] for r in plan[0]["ipaCandidates"]] == [
        ["ɯ"], ["ɑ"], ["ɯ"], ["y"], ["ɛ"]]
    assert [r["candidateRank"] for r in plan[1]["ipaCandidates"]] == [1]*5
    assert [r["selected"] for r in initial[0]["ipaDecisions"]] == ["s", "ɯ", "ɑ", "s", "ɯ", "ɯ", "ɯ", "y", "ɛ"]
    assert [r["selected"] for r in initial[1]["ipaDecisions"]] == ["u", "a", "u", "y", "ɛ"]
    assert [r["selected"] for r in switched[0]["ipaDecisions"]] == ["s", "u", "a", "s", "u", "u", "u", "i", "e"]

    # No native choice for the final unit. Keep the missing token visible after approximation.
    limited = json.loads(POLICIES["voice.lead"])
    limited["choices"][-1]["candidates"].pop()
    policies = {**POLICIES, "voice.lead": encode(limited)}
    refuse(save, "invalid", COMPACT, policies=policies)
    fallback = save("inspect", COMPACT, policies=policies, inspect_only=True, ipa_map=MAP)
    final = fallback[0]["ipaCandidates"][-1]
    assert final["candidateRank"] is None and final["candidates"][0]["missingIPA"] == ["ɛ"]
    assert fallback[0]["ipaDecisions"][-1]["action"] == "approximation"

    lower = json.loads(POLICIES["voice.lower"])
    lower["choices"][1]["candidates"].reverse()
    changed = {**POLICIES, "voice.lower": encode(lower)}
    edit = save("edit", COMPACT, "switched", changed)
    assert [r["mode"] for r in edit] == ["reused", "partial"]
    assert edit[1]["ipaDecisions"][1]["selected"] == "ɑ"
    assert previous(root / "switched", 0) == previous(root / "edit", 0)
    save("fresh", COMPACT, policies=changed)
    assert previous(root / "edit", 1)[1:] == previous(root / "fresh", 1)[1:]
    assert (root / "edit/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    save("restored", prior="edit")
    assert (root / "both/mix.wav").read_bytes() == (root / "restored/mix.wav").read_bytes()
    print("Five tags, lead ranks 2/2/2/2/2, unchanged lower; lower edit", edit[1]["replacedFrames"])
    print("Fresh and restored WAV comparisons passed")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
