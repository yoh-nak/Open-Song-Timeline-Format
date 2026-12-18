"""Recheck a DAW's explicit IPA selections against the current score and voice jobs."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_mapping import COMPACT, EXTENDED, MAP
from check_voice_choices import HOLD, POLICIES, encode, example
from negotiate import UnsupportedPhonemes, exchange, run
from ostf_sdk._singing_preflight import _SelectionError
from reuse import previous

HERE = Path(__file__).resolve().parent


def limited_policies(root):
    policies = {}
    args = []
    for voice, raw in POLICIES.items():
        policy = json.loads(raw)
        for i in ([2] if voice == "voice.lead" else [3, 4]):
            policy["choices"][i]["candidates"].pop()
        policies[voice] = encode(policy)
        path = root / (voice + ".json")
        path.write_bytes(policies[voice])
        args.extend(["--voice-choices", voice, str(path)])
    return policies, args


def verify(root):
    data = example()
    score = root / "voices.ostf"
    score.write_bytes(data)
    policies, args = limited_policies(root)

    def save(name, selections=None, source=data, engine=COMPACT, files=policies, **kwargs):
        return run(source, root / name, engine, holds=HOLD, voice_choices=files, mix=True,
                   apply_ipa=encode(selections) if selections is not None else None, **kwargs)

    plans = save("dry", inspect_only=True)
    # These three exact sequences represent explicit test decisions, never an auto-accept rule.
    desired = {"u.2": ["s", "u"], "u.3": ["i"], "u.4": ["e"]}
    rows = [dict(voiceId=p["voiceId"], unitId=g["unitId"], selectionId=g["selectionId"],
                 symbols=desired[g["unitId"]]) for p in plans for g in p["phonemeIssues"]]
    assert len(rows) == 3 and len({r["selectionId"] for r in rows}) == 3
    selected = dict(format="offline-selection/1", selections=rows)
    path = root / "selected.json"
    path.write_bytes(encode(selected))
    (root / "plans.json").write_bytes(encode(plans))

    def reject(selection=selected, **options):
        with patch("negotiate.exchange", wraps=exchange) as calls:
            try:
                save("bad", selection, **options)
            except _SelectionError as exc:
                report = exc.report
            else:
                raise AssertionError("invalid batch accepted")
            assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
            assert not (root / "bad").exists()
            return report

    reject(source=data + b"\n")
    changed = json.loads(data)
    changed["timeline"]["tempoChanges"][1]["bpm"] = 80
    fresh = reject(source=encode(changed))["recovery"]
    assert not fresh["reusableSelections"]
    assert sum(len(g["events"]) for v in fresh["voices"] for g in v["phonemeIssues"]) == 5
    assert all(g["selectionStatus"] == "conflict" for v in fresh["voices"] for g in v["phonemeIssues"])
    reject(engine=EXTENDED)
    reject(engine=COMPACT + ["--soft-onset"])
    reject(start_frame=0)
    reject(ipa_map=MAP)
    resolved = reject(files=POLICIES)["recovery"]
    assert resolved["voices"] == [] and resolved["reusableSelections"] == []
    assert "recovery" not in reject(dict(selected, selections=[]))
    assert "recovery" not in reject(dict(selected, selections=rows + rows[:1]))
    for change in (dict(symbols=["a"]), dict(selectionId="0"*64), dict(voiceId="voice.lead"),
                   dict(unitId="unknown"), dict(command="ignored")):
        bad = deepcopy(selected)
        bad["selections"][-1].update(change)
        reject(bad, reuse=root / "absent")

    partial = dict(selected, selections=rows[:2])
    try:
        save("blocked", partial, strict=True)
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 1
        pending, = exc.report["voices"][1]["phonemeIssues"]
        assert pending["selectionId"] == rows[2]["selectionId"]
    else:
        raise AssertionError("unresolved strict batch rendered")
    assert not (root / "blocked").exists()
    plan = save("dry", selected, inspect_only=True, strict=True)
    assert not (root / "dry").exists() and all(not p["unsupported"] for p in plan)
    assert [d["requested"] for d in plan[0]["ipaDecisions"] if d.get("sourceEventId")] == ["u"]*3
    save("muted")
    reports = save("applied", selected, strict=True, reuse=root / "muted")
    save("reference", files=POLICIES, strict=True)
    for i in range(2):
        assert reports[i]["appliedAlternatives"] == plan[i]["appliedAlternatives"]
        job, pcm, states = previous(root / "applied", i)
        assert (pcm, states) == previous(root / "reference", i)[1:]
        assert pcm != previous(root / "muted", i)[1]
        for key in ("notes", "units", "alignments", "pitchCurves", "pcm", "sourceSha256"):
            assert job[key] == previous(root / "muted", i)[0][key]
    assert (root / "applied/mix.wav").read_bytes() == (root / "reference/mix.wav").read_bytes()
    assert score.read_bytes() == data and path.read_bytes() == encode(selected)
    cli = [sys.executable, str(HERE / "negotiate.py"), "--strict", "--inspect", "--mix",
           "--hold", *HOLD[0], *args, "--apply-ipa", str(path), str(score), str(root / "cli")]
    for engine, status in [(COMPACT, 0), (EXTENDED, 3)]:
        result = subprocess.run(cli + engine, capture_output=True, timeout=30)
        assert result.returncode == status and not result.stderr
        reply = json.loads(result.stdout)
        if status:
            assert reply["code"] == "invalid-ipa-selection"
        else:
            assert reply == plan
    assert not (root / "cli").exists()
    print("3 decisions, 5 events, modes", [r["mode"] for r in reports], "fresh mix identical")
    print("Stale and invalid batches refused before render, CLI exit 0/3 verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
