"""Verify a host's per-singer language limits before offline rendering."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_bound_singer import HOST, cast
from xsampa_host import render
import negotiate


def example():
    config = cast("extended")
    inventory = {"ja": ["s", "ɯ"], "en": ["ɑ"], "es": ["s", "i"], "zh": ["y"], "fr": ["ɛ"]}
    config["language_policies"] = {
        v: dict(singerBinding=deepcopy(pin), ipaByLanguage=deepcopy(inventory))
        for v, pin in config["singer_bindings"].items()}
    return config


def check(root):
    doc = json.loads((HOST/"mixed.ostf").read_bytes())
    for track in doc["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        events[1 if track is doc["tracks"][0] else 0].update(alphabet="xsampa", symbol="M")
    source = json.dumps(doc, ensure_ascii=False).encode()
    config = example()
    out = root/"blocked"
    with patch.object(negotiate, "render", side_effect=AssertionError("unexpected render")):
        for case in ("same-symbol", "missing-language", "ambiguous", "stale", "duplicate", "missing-voice"):
            opts = deepcopy(config)
            policies = opts["language_policies"]
            lead = policies["voice.lead"]
            data = source
            if case == "same-symbol":
                lead["ipaByLanguage"]["es"] = ["i"]
            elif case == "missing-language":
                for policy in policies.values():
                    del policy["ipaByLanguage"]["ja"]
            elif case == "ambiguous":
                edited = deepcopy(doc)
                edited["lyrics"]["units"][0]["phonetics"].append(
                    dict(alphabet="ipa", language="es", symbols=["s", "i"]))
                data = json.dumps(edited).encode()
            elif case == "stale":
                lead["singerBinding"]["singer"]["version"] = "2"
            elif case == "duplicate":
                lead["ipaByLanguage"]["es"].append("s")
            else:
                del policies["voice.lower"]
            try:
                render(data, out, **opts)
                raise AssertionError(case)
            except negotiate.SingerLanguageError as exc:
                issues = exc.notation["diagnostics"]
                code, ids = {
                    "same-symbol": ("unsupported-language-phoneme", {"s.lead.2"}),
                    "missing-language": ("unsupported-language", {"s.lead", "a.lead", "a.lower"}),
                    "ambiguous": ("unresolved-language", {"s.lead", "a.lead", "a.lower"})
                }[case]
                assert {i["eventId"] for i in issues} == ids and len(issues) == len(ids)
                assert all(i["code"] == code and i["startFrame"] < i["endFrame"] for i in issues)
                for i in issues:
                    if i["requested"] == "ɯ":
                        assert (i["inputAlphabet"], i["inputSymbol"]) == ("xsampa", "M")
            except negotiate.SingerBindingError as exc:
                assert exc.report["code"] == {
                    "stale": "language-policy-binding-mismatch",
                    "duplicate": "invalid-language-inventory",
                    "missing-voice": "language-policy-voice-set-mismatch"}[case]
            assert not out.exists()
            print(case, "PASS")
        mapped = cast("compact")
        mapped["language_policies"] = deepcopy(config["language_policies"])
        lead = mapped["language_policies"]["voice.lead"]
        lead["singerBinding"] = mapped["singer_bindings"]["voice.lead"]
        replacements = [("ja", "ɯ", "u"), ("en", "ɑ", "a"), ("zh", "y", "i"), ("fr", "ɛ", "e")]
        rules = [{"language": lang, "from": src, "to": dst} for lang, src, dst in replacements]
        mapped["ipa_map"] = json.dumps({"format": "ipa-map/1", "engines": {
            "glottal-formants-compact/1": rules}}).encode()
        try:
            render(source, out, inspect_only=True, **mapped)
            raise AssertionError("unchecked approximations")
        except negotiate.SingerLanguageError as exc:
            assert [(i["language"], i["source"], i["requested"]) for i in exc.issues] == replacements
            assert all(i["action"] == "approximation" for i in exc.issues)
        for lang, _, target in replacements:
            lead["ipaByLanguage"][lang].append(target)
        _, trace = render(source, out, inspect_only=True, **mapped)
        assert len(trace["approximations"]) == 4 and not out.exists()
        print("explicit map blocked then allowed PASS")
    reports, audit = render(source, root/"checked", **config)
    assert sum(len(r["ipaDecisions"]) for r in reports) == 12 and not audit["diagnostics"]
    render(source, root/"base", **cast("extended"))
    files = list((root/"base").glob("*.wav"))
    assert len(files) == 3, files
    for f in files:
        assert f.read_bytes() == (root/"checked"/f.name).read_bytes()
    print("12 events, two stems and mix exact")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
