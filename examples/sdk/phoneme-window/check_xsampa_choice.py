"""One ranked lower-voice vowel edit on a mixed IPA and X-SAMPA score."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_xsampa_host import HOST, events, render, UnsupportedPhonemes
import negotiate


def verify(root):
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    last = score["lyrics"]["units"][-1]
    last["phonetics"].extend(dict(alphabet="ipa", language="fr", symbols=[v]) for v in ("e", "a", "ɯ"))
    target, = [e for e in events(score) if e["id"] == "a.lower.4"]
    target.update(alphabet="xsampa", symbol="E")
    source = json.dumps(score).encode()
    cmd = [sys.executable, "-B", str(HOST/"continuous.py"), "--singer"]
    lead, route = cmd + ["extended"], {"voice.lower": cmd + ["compact"]}
    rules = (HOST/"compact.json").read_bytes()

    def policy(*symbols, old="ɛ"):
        row = dict(voiceId="voice.lower", unitId=last["id"], language="fr",
                   eventIds=[target["id"]], sourceSymbols=[old], candidates=[[s] for s in symbols])
        return {"voice.lower": json.dumps(dict(format="ipa-choice/5", choices=[row])).encode()}

    choice = policy("ɛ", "a")
    with patch("negotiate.exchange", wraps=negotiate.exchange) as calls:
        for invalid in (policy("e", old="E"), policy("o"), policy("a", "a")):
            try:
                render(source, root/"invalid", lead, route, voice_choices=invalid, ipa_map=rules)
            except ValueError:
                pass
            else:
                raise AssertionError("stale, absent or duplicate candidate accepted")
        assert not calls.called and not (root/"invalid").exists()
    try:
        render(source, root/"blocked", lead, route, voice_choices=policy("ɯ"), ipa_map=rules)
    except UnsupportedPhonemes as exc:
        problem, = exc.notation["diagnostics"]
        assert problem["symbol"] == "E" and problem["ipa"] == "ɯ"
        assert not (root/"blocked").exists()
    else:
        raise AssertionError("unsupported French candidate accepted")
    _, preview = render(source, root/"dry", lead, route, inspect_only=True,
                        voice_choices=choice, ipa_map=rules)
    entry, = preview["selections"]
    assert (entry["symbol"], entry["ipa"], entry["firstChoice"], entry["selected"],
            entry["requested"], entry["candidateRank"]) == ("E", "ɛ", "ɛ", "a", "a", 2)
    assert preview["choiceSha256"]["voice.lower"] == sha256(choice["voice.lower"]).hexdigest()
    assert len(preview["approximations"]) == 3 and not (root/"dry").exists()
    render(source, root/"before", lead, route, ipa_map=rules)
    changed, audit = render(source, root/"edited", lead, route, reuse=root/"before",
                            voice_choices=choice, ipa_map=rules)
    assert preview == audit == json.loads((root/"edited/notation.json").read_bytes())
    assert [r["mode"] for r in changed] == ["reused", "partial"]
    render(source, root/"fresh", lead, route, voice_choices=choice, ipa_map=rules)
    for name in ("0.wav", "1.wav", "mix.wav"):
        data = (root/"edited"/name).read_bytes()
        assert data == (root/"fresh"/name).read_bytes()
        assert (data == (root/"before"/name).read_bytes()) == (name == "0.wav")
    before, after = [json.loads((root/d/"1.request.json").read_bytes()) for d in ("before", "edited")]
    for key in ("units", "notes", "pitchCurves", "pcm"):
        assert before[key] == after[key]
    diff = [(a, b) for a,b in zip(before["phonemes"], after["phonemes"], strict=True) if a != b]
    (old, new), = diff
    assert old["id"] == target["id"] and old["symbol"] == "e" and new == dict(old, symbol="a")
    assert source == json.dumps(score).encode()
    print("PASS", entry, changed[1]["replacedFrames"], changed[1]["pcmDifference"])


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp))
