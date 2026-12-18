"""Select a complete authored pronunciation across a singer switch and a note split."""
import json
from pathlib import Path
import struct
import sys
import tempfile
from unittest.mock import patch

from check_join import SOURCE
from check_mapping import COMPACT, EXTENDED, MAP, refuse
from check_melisma import pitch
from check_negotiation import node
from negotiate import run
from reuse import previous

HERE = Path(__file__).resolve().parent
POLICY = (HERE / "ranked.json").read_bytes()
OPTIONS = ["--soft-s", "--soft-onset"]


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2).encode()


def verify(root):
    score = json.loads(SOURCE)
    variants = score["lyrics"]["units"][1]["phonetics"]
    variants.append(dict(alphabet="ipa", language="ja", symbols=["s", "ɯ"]))
    data = encode(score)
    (root / "ranked.ostf").write_bytes(data)

    def save(name, singer, prior=None, policy=POLICY, inspect=False, mapping=None, strict=True):
        return run(data, root / name, singer + OPTIONS, routes={"voice.lower": node}, strict=strict,
                   hold_end_pitch=True, voice_ends=True, mix=True, ipa_choices=policy, ipa_map=mapping,
                   inspect_only=inspect, reuse=root / prior if prior else None)

    with patch("negotiate.exchange") as contact:
        for change in (dict(candidates=[]), dict(candidates=[["s", "u"]]*2),
                       dict(candidates=[["s", "y"]]), dict(language="en"), dict(timing={}),
                       dict(sourceSymbols=["s", "ɯ"]), dict(eventIds=["u.next", "s.next"])):
            bad = json.loads(POLICY)
            bad["choices"][0].update(change)
            refuse(save, "invalid", EXTENDED, policy=encode(bad))
        # Even a listed variant cannot replace the timed s with a vowel.
        variants.append(dict(alphabet="ipa", language="ja", symbols=["a", "ɯ"]))
        bad = json.loads(POLICY)
        bad["choices"][0]["candidates"][0][0] = "a"
        refuse(run, encode(score), root / "invalid", EXTENDED, ipa_choices=encode(bad))
        variants.pop()
        contact.assert_not_called()

    sole = json.loads(POLICY)
    sole["choices"][0]["candidates"].pop()
    refuse(save, "invalid", COMPACT, policy=encode(sole))
    missing = save("dry", COMPACT, policy=encode(sole), inspect=True, strict=False)
    assert missing[0]["unsupported"] == [dict(eventId="u.next", alphabet="ipa", symbol="ɯ")]
    mapped = save("dry", COMPACT, policy=encode(sole), inspect=True, mapping=MAP)
    decision = mapped[0]["ipaDecisions"][-1]
    assert decision["candidateRank"] is None and decision["action"] == "approximation"
    assert decision["selected"] == "ɯ" and decision["requested"] == "u"
    refuse(save, "invalid", COMPACT, policy=encode(sole), inspect=True,
           mapping=MAP.replace(b'"to": "u"', b'"to": "s"'))
    assert not (root / "invalid").exists() and not (root / "dry").exists()

    first = save("extended", EXTENDED)
    plan = save("dry", COMPACT, inspect=True, mapping=MAP)
    second = save("compact", COMPACT, "extended", mapping=MAP)
    assert plan[0]["ipaDecisions"] == second[0]["ipaDecisions"]
    back = save("back", EXTENDED, "compact")
    for name, reports, rank, vowel in [("extended", first, 1, "ɯ"), ("compact", second, 2, "u"),
                                       ("back", back, 1, "ɯ")]:
        if name != "extended":
            assert [r["mode"] for r in reports] == ["full", "reused"]
        onset, body = reports[0]["ipaDecisions"][-2:]
        assert all(d["candidateRank"] == rank and d["action"] == "native" for d in (onset, body))
        assert (body["source"], body["firstChoice"], body["selected"], body["requested"]) == (
            "u", "ɯ", vowel, vowel)
        assert onset["requested"] == "s" and onset["startFrame"] == 72000
        assert onset["endFrame"] == body["startFrame"] == 78000
        job, pcm, _ = previous(root / name, 0)
        assert job["units"] == score["lyrics"]["units"]
        assert job["capabilities"]["preSReleaseFrames"] == 576
        assert job["capabilities"]["postSAttackFrames"] == 288
        samples = struct.unpack(f"<{len(pcm)//2}h", pcm)
        hz = pitch(samples, 82800-job["pcm"]["startFrame"])
        assert abs(hz-349.23) < .25
        print(name, "rank", rank, "Hz", round(hz, 2))
    assert (root / "extended/mix.wav").read_bytes() == (root / "back/mix.wav").read_bytes()
    assert previous(root / "extended", 0)[1:] == previous(root / "back", 0)[1:]
    assert previous(root / "extended", 1)[1] == previous(root / "compact", 1)[1]

    # Only the vowel changes on the same singer. The consonant must remain identical.
    alternate = json.loads(POLICY)
    alternate["choices"][0]["candidates"].reverse()
    edit = save("edit", EXTENDED, "back", encode(alternate))
    save("fresh", EXTENDED, policy=encode(alternate))
    assert [r["mode"] for r in edit] == ["partial", "reused"]
    assert previous(root / "edit", 0)[1:] == previous(root / "fresh", 0)[1:]
    a, b = (previous(root / name, 0)[1] for name in ("back", "edit"))
    edge = 2 * (78000 - edit[0]["pcm"]["startFrame"])
    assert a[:edge] == b[:edge] and a[edge:] != b[edge:]

    # Two partially supported sequences must never yield an unauthored [s,u,u].
    split = json.loads(data)
    events = split["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[-1]["duration"] = 300
    events.append(dict(events[-1], id="second.u", start=1620))
    pairs = [["s", "ɯ", "u"], ["s", "u", "ɯ"]]
    split["lyrics"]["units"][1]["phonetics"] = [
        dict(alphabet="ipa", language="ja", symbols=s) for s in pairs]
    both = json.loads(POLICY)
    both["choices"][0].update(eventIds=["s.next", "u.next", "second.u"],
                              sourceSymbols=["s", "u", "u"], candidates=pairs)
    dry = run(encode(split), root / "dry", COMPACT, ipa_choices=encode(both), inspect_only=True)
    assert [d["selected"] for d in dry[0]["ipaDecisions"][-3:]] == pairs[0]
    assert dry[0]["unsupported"] == [dict(eventId="u.next", alphabet="ipa", symbol="ɯ")]

    # One original vowel selects one variant across all generated note-local events.
    held = (HERE / "sustain.ostf").read_bytes()
    policy = dict(format="ipa-choice/5", choices=[dict(voiceId="voice.lead", unitId="unit.sa",
                  language="ja", eventIds=["s.lead", "sustain"], sourceSymbols=["s", "a"],
                  candidates=[["s", "ɑ"], ["s", "a"]])])
    for singer, expected in [(EXTENDED, "ɑ"), (COMPACT, "a")]:
        plans = run(held, root / "dry", singer, holds=[("voice.lead", "sustain")],
                    strict=True, inspect_only=True, ipa_choices=encode(policy))
        assert [d["selected"] for d in plans[0]["ipaDecisions"]] == ["s"] + [expected]*3
    print("ordered selection, fallback, restored WAV and partial vowel edit verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
