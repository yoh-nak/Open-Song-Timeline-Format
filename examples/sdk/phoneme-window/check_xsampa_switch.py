"""Mixed IPA/X-SAMPA singer change. Optional output directory keeps comparison WAVs."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_xsampa_host import HOST, events, render, UnsupportedPhonemes
import negotiate


def verify(root):
    score = json.loads((HOST / "mixed.ostf").read_bytes())
    for e in events(score):
        if e["symbol"] in ("ɯ", "ɑ", "ɛ"):
            e.update(alphabet="xsampa", symbol={"ɯ": "M", "ɑ": "A", "ɛ": "E"}[e["symbol"]])
    source = json.dumps(score).encode()
    cmd = [sys.executable, "-B", str(HOST / "continuous.py"), "--singer"]
    lead = cmd + ["extended"]
    route = {"voice.lower": cmd + ["compact"]}
    rules = (HOST / "compact.json").read_bytes()
    with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
        try:
            render(source, root/"bad", lead, route)
        except UnsupportedPhonemes as exc:
            assert exc.report["blockedVoiceCount"] == 1
            issues = exc.notation["diagnostics"]
            assert exc.notation["sourceSha256"] == sha256(source).hexdigest()
            assert [(i["alphabet"], i["symbol"], i["ipa"]) for i in issues] == [
                ("xsampa", "M", "ɯ"), ("xsampa", "A", "ɑ"), ("ipa", "y", "y"), ("xsampa", "E", "ɛ")]
            assert all(i["voiceId"] == "voice.lower" for i in issues)
        else:
            raise AssertionError("unapproved substitutions")
        assert not (root/"bad").exists()
        _, preview = render(source, root/"dry", lead, route, inspect_only=True, ipa_map=rules)
        assert not (root/"dry").exists()
        assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
    assert preview["mapSha256"] == sha256(rules).hexdigest()
    assert [(d["language"], d["symbol"], d["requested"]) for d in preview["approximations"]] == [
        ("ja", "M", "u"), ("en", "A", "a"), ("zh", "y", "i"), ("fr", "E", "e")]
    assert all(d["engineId"] == "formants-compact/1" and d["voiceId"] == "voice.lower"
               for d in preview["approximations"])
    original, _ = render(source, root/"original", lead)
    switched, audit = render(source, root/"switch", lead, route, reuse=root/"original", ipa_map=rules)
    assert audit == preview == json.loads((root/"switch/notation.json").read_bytes())
    assert [r["mode"] for r in switched] == ["reused", "full"]
    assert [r["outputPcm"] for r in switched] == [r["outputPcm"] for r in original]
    render(source, root/"fresh", lead, route, ipa_map=rules)
    for name in ("0.wav", "1.wav", "mix.wav"):
        wav = (root/"switch"/name).read_bytes()
        assert wav == (root/"fresh"/name).read_bytes()
        assert (wav == (root/"original"/name).read_bytes()) == (name == "0.wav")
    print("PASS 4 refusals, 4 explicit approximations, lead reused, lower rebuilt, fresh WAVs matched")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp))
