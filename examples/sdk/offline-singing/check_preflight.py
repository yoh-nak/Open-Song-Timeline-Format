"""Collect all unresolved phones before rendering and explicitly approve alternatives."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_mapping import COMPACT, EXTENDED, MAP
from check_negotiation import node
from check_timing import SCORE as TIMED_SCORE, TIMING
from check_voice_choices import HOLD, POLICIES, encode, example
from negotiate import UnsupportedPhonemes, exchange, run
from reuse import previous

HERE = Path(__file__).resolve().parent


def verify(root):
    data = example()
    score = root / "voices.ostf"
    score.write_bytes(data)
    limited = {}
    args = []
    for voice, raw in POLICIES.items():
        policy = json.loads(raw)
        for index in ([2] if voice == "voice.lead" else [3, 4]):
            policy["choices"][index]["candidates"].pop()
        limited[voice] = encode(policy)
        path = root / (voice + ".json")
        path.write_bytes(limited[voice])
        args.extend(["--voice-choices", voice, str(path)])

    def check(name, policies=limited, **kwargs):
        return run(data, root / name, COMPACT, holds=HOLD, voice_choices=policies, mix=True, **kwargs)

    with patch("negotiate.exchange", wraps=exchange) as calls:
        try:
            check("blocked", strict=True)
        except UnsupportedPhonemes as exc:
            report = exc.report
        else:
            raise AssertionError("strict render accepted missing phones")
        assert [c.args[1]["operation"] for c in calls.call_args_list] == ["capabilities"]
        assert not (root / "blocked").exists()
        calls.reset_mock()
        try:
            check("two-engines", strict=True, routes={"voice.lower": node})
        except UnsupportedPhonemes as exc:
            assert exc.report["blockedVoiceCount"] == 2
            assert exc.report["voices"][1]["capabilities"]["engineId"] == "harmonic/1"
        else:
            raise AssertionError("second route was not checked")
        assert [c.args[1]["operation"] for c in calls.call_args_list] == ["capabilities"] * 2

    # A ready route remains visible, but must not render ahead of a blocked one.
    with patch("negotiate.exchange", wraps=exchange) as calls:
        try:
            check("partial", strict=True, routes={"voice.lead": EXTENDED}, reuse=root / "absent")
        except UnsupportedPhonemes as exc:
            assert exc.report["blockedVoiceCount"] == 1 and exc.report["unsupportedEventCount"] == 2
            assert not exc.report["voices"][0]["unsupported"]
            assert "phonemeIssues" not in exc.report["voices"][0]
        else:
            raise AssertionError("ready voice rendered before completing preflight")
        assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
        assert not (root / "partial").exists()
    assert report["sourceSha256"] == hashlib.sha256(data).hexdigest()
    assert report["blockedVoiceCount"] == 2 and report["unsupportedEventCount"] == 5
    assert report["voices"] == check("dry", inspect_only=True)
    lead, lower = report["voices"]
    assert (lead["trackId"], lead["clipId"], lead["ppq"]) == ("lead", "clip.lead", 960)
    unit, = lead["phonemeIssues"]
    assert (unit["text"], unit["pronunciation"], unit["language"]) == ("su", "su", "ja")
    assert unit["alternatives"] == [["s", "u"]]
    assert unit["sourceEventIds"] == ["s.lead.2", "a.lead.2"]
    assert [e["noteId"] for e in unit["events"]] == ["lead.2", "lead.2b", "lead.2c"]
    for i, event in enumerate(unit["events"]):
        assert event["sourceEventId"] == "a.lead.2" and event["symbol"] == "ɯ"
        assert (event["startTick"], event["endTick"]) == (2880+320*i, 3200+320*i)
        assert (event["startFrame"], event["endFrame"]) == (108000+16000*i, 124000+16000*i)
    assert [(g["language"], g["alternatives"]) for g in lower["phonemeIssues"]] == [
        ("zh", [["i"]]), ("fr", [["e"]])]
    cli = [sys.executable, str(HERE / "negotiate.py"), "--strict", "--inspect", "--mix",
           "--hold", *HOLD[0], *args, str(score), str(root / "cli"), *COMPACT]
    result = subprocess.run(cli, capture_output=True, timeout=30)
    assert result.returncode == 2 and json.loads(result.stdout) == report and not result.stderr
    assert not (root / "cli").exists()
    (root / "preflight.json").write_bytes(encode(report))

    muted = check("muted")
    for i, plan in enumerate(report["voices"]):
        assert muted[i]["phonemeIssues"] == plan["phonemeIssues"]
        job, pcm, _ = previous(root / "muted", i)
        origin = job["pcm"]["startFrame"]
        for issue in plan["phonemeIssues"]:
            for event in issue["events"]:
                assert not any(pcm[2*(event["startFrame"]-origin):2*(event["endFrame"]-origin)])
    # Suggestions are advisory. Only the supplied policy or mapping unblocks strict output.
    accepted = check("approved", POLICIES, strict=True)
    mapped = check("mapped", strict=True, ipa_map=MAP)
    assert all("phonemeIssues" not in r for r in accepted + mapped)
    assert (root / "approved/mix.wav").read_bytes() == (root / "mapped/mix.wav").read_bytes()
    assert all(any(previous(root / "approved", i)[1]) for i in range(2))
    # No guessing across languages, no fabricated one-to-one links for retimed events.
    raw = json.loads(data)
    raw["lyrics"]["units"][2]["phonetics"].remove(
        dict(alphabet="ipa", language="ja", symbols=["s", "u"]))
    blocked = run(encode(raw), root / "dry", COMPACT, inspect_only=True, holds=HOLD, voice_choices=limited)
    assert blocked[0]["phonemeIssues"][0]["alternatives"] == []
    timed = run(TIMED_SCORE, root / "dry", node, ipa_choices=TIMING, inspect_only=True)
    split = timed[1]["phonemeIssues"][0]
    assert split["sourceEventIds"] == ["a.lower"] and split["alternatives"] == []
    assert all(e["sourceEventId"] is None for e in split["events"])
    assert not (root / "dry").exists()
    print("2 blocked voices, 3 units, 5 timed events, strict CLI exit 2, zero render requests")
    print("Explicit variants and mappings produced identical WAVs")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
