"""Independent token expectations for the shared offline host example."""
from copy import deepcopy
import json
from pathlib import Path

from candidates import convert_tokens
from timed_notation import transcribe

PAIRS = list(zip(
    "a e i o u y ɑ ɛ ɯ h k m n p s t z ç ɕ ɸ ɾ b d f j l r v w x æ ð ŋ ə ɡ ɣ ɪ ɲ ɹ ʃ ʊ ʌ ʒ β θ".split(),
    "a e i o u y A E M h k m n p s t z C s\\ p\\ 4 b d f j l r v w x { D N @ g G I J r\\ S U V Z B T".split(),
    strict=True,
))


def check():
    fixture = Path(__file__).resolve().parents[1] / "offline-singing/mixed.ostf"
    score = json.loads(fixture.read_bytes())
    event = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0]
    assert event["id"] == "s.lead" and event["start"] == -120
    for ipa, xsampa in PAIRS:
        event["symbol"] = ipa
        original = deepcopy(score)
        expected = deepcopy(score)
        for track in expected["tracks"]:
            for clip in track["clips"]:
                for perf in clip.get("vocalPerformances", []):
                    for phone in perf["phonemeEvents"]:
                        if phone["unitId"] == "unit.sa":
                            phone.update(alphabet="xsampa",
                                         symbol=xsampa if phone["id"] == "s.lead" else "M")
        converted, issues = transcribe(score, ["unit.sa"], "ipa", "xsampa")
        assert not issues and converted == expected and score == original
        assert transcribe(json.loads(json.dumps(converted)), ["unit.sa"],
                          "xsampa", "ipa") == (original, [])
        for language in ("ja", "en", "es"):
            candidate = dict(alphabet="ipa", language=language, symbols=[ipa])
            target = dict(alphabet="xsampa", language=language, symbols=[xsampa])
            assert convert_tokens(candidate, "xsampa") == (target, [])
            assert convert_tokens(target, "ipa") == (candidate, [])

    for change, code in [
        (dict(symbol="s", namespace="example.v1"), "unsupported-notation"),
        (dict(symbol="s", alphabet="other", namespace="example.v2"), "unexpected-source-alphabet"),
        (dict(symbol="sː"), "unmapped-token"),
    ]:
        trial = deepcopy(score)
        trial["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0].update(change)
        before = deepcopy(trial)
        result, issues = transcribe(trial, ["unit.sa", "u.1"], "ipa", "xsampa")
        assert result is None and before == trial and len(issues) == 1
        assert issues[0]["code"] == code and issues[0]["eventId"] == "s.lead"
    print("PASS 45 timed round trips, 135 labelled candidate pairs, 3 atomic refusals")


if __name__ == "__main__":
    check()
