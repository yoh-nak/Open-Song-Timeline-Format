"""Diagnose an unsupported part of an explicit split without losing its other boundaries."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_choices import CHOICES, SCORE
from check_mapping import COMPACT, MAP
from check_timing import TIMING
from check_voice_choices import encode
from negotiate import UnsupportedPhonemes, exchange, run
from ostf_sdk._singing_preflight import _SelectionError
from reuse import previous


def verify(root):
    score = json.loads(SCORE)
    units = score["lyrics"]["units"]
    for seq in (["a", "ɯ"], ["ɯ"]):
        units[0]["phonetics"].append(dict(alphabet="ipa", language="ja", symbols=seq))
    units[3]["phonetics"].append(dict(alphabet="ipa", language="zh", symbols=["i"]))
    data = encode(score)
    (root / "voices.ostf").write_bytes(data)
    split = json.loads(TIMING)["choices"][0]
    split["symbols"] = ["a", "ɯ"]
    split["timing"].update(ticks=[960, 1440, 1920], eventIds=["alt.a", "alt.u"])
    merge = dict(voiceId="voice.lead", unitId="unit.sa", language="ja", symbols=["ɯ"],
                 eventIds=["s.lead", "a.lead"], sourceSymbols=["s", "ɯ"],
                 timing=dict(sourceTicks=[840, 960, 1920], ticks=[840, 1920], eventIds=["merged"]))
    policy = dict(format="ipa-choice/2", choices=[split, merge])
    changed = deepcopy(policy)
    changed["choices"][0]["timing"]["ticks"][1] = 1500

    def save(name, config, **options):
        return run(data, root / name, COMPACT, ipa_choices=encode(config), mix=True, **options)

    def select(plans):
        rows = []
        for plan in plans:
            group, = [g for g in plan["phonemeIssues"] if g["unitId"] == "u.3"]
            assert ["i"] in group["alternatives"] and "noAlternativeReason" not in group
            rows.append(dict(voiceId=plan["voiceId"], unitId="u.3",
                             selectionId=group["selectionId"], symbols=["i"]))
        return encode(dict(format="offline-selection/1", selections=rows))

    plans = save("dry", policy, inspect_only=True)
    old = select(plans)
    assert plans[1]["timingChanges"][0]["frames"] == [24000, 36000, 60000]
    with patch("negotiate.exchange", wraps=exchange) as calls:
        try:
            save("bad", changed, strict=True, apply_ipa=old)
        except _SelectionError as exc:
            report = exc.report
        else:
            raise AssertionError("stale timing was accepted")
        assert [c.args[1]["operation"] for c in calls.call_args_list] == ["capabilities"]
    recovery = report["recovery"]
    assert recovery["reusableSelections"] == json.loads(old)["selections"][:1]
    lead, lower = [{g["unitId"]: g for g in v["phonemeIssues"]} for v in recovery["voices"]]
    assert lower["u.3"]["selectionStatus"] == "conflict" and "u.3" not in lead
    for groups in (lead, lower):
        assert groups["u.1"]["noAlternativeReason"] == "unresolved-language"
        assert groups["u.4"]["noAlternativeReason"] == "no-compatible-variant"
        issue = groups["unit.sa"]
        assert issue["noAlternativeReason"] == "explicit-timing"
        assert issue["alternatives"] == [] and "selectionId" not in issue
        event, = issue["events"]
        assert event["sourceEventId"] is None
    merged = lead["unit.sa"]["timingChange"]
    assert merged["sourceTicks"] == [840, 960, 1920] and merged["frames"] == [21000, 60000]
    part = lower["unit.sa"]
    assert part["timingChange"]["eventIds"] == ["alt.a", "alt.u"]
    assert part["timingChange"]["frames"] == [24000, 39000, 60000]
    assert part["events"][0]["eventId"] == "alt.u" and part["events"][0]["startFrame"] == 39000
    (root / "recovery.json").write_bytes(encode(report))
    (root / "changed.json").write_bytes(encode(changed))
    try:
        save("blocked", changed, strict=True, apply_ipa=select([plans[0], recovery["voices"][1]]))
    except UnsupportedPhonemes as exc:
        assert exc.report["unsupportedEventCount"] == 6
    else:
        raise AssertionError("unresolved timing reached the renderer")
    assert not any((root / p).exists() for p in ("bad", "blocked", "dry"))

    # Choose a language explicitly, supply explicit vowel mappings, then select the remaining IPA.
    changed["choices"].extend(r for r in json.loads(CHOICES)["choices"] if r["unitId"] == "u.1")
    rules = json.loads(MAP)
    for engine, rows in rules["engines"].items():
        rules["engines"][engine] = [r for r in rows if r["language"] in ("ja", "fr", "en")]
    options = dict(ipa_map=encode(rules))
    fresh = save("dry", changed, inspect_only=True, **options)
    chosen = select(fresh)
    (root / "resolved.json").write_bytes(encode(changed))
    (root / "map.json").write_bytes(options["ipa_map"])
    (root / "selected.json").write_bytes(chosen)
    save("muted", changed, **options)
    result = save("resolved", changed, strict=True, reuse=root / "muted", apply_ipa=chosen, **options)
    save("fresh", changed, strict=True, apply_ipa=chosen, **options)
    assert (root / "resolved/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    for i, timing in enumerate((merged, part["timingChange"])):
        assert result[i]["timingChanges"] == [timing]
        job, pcm, _ = previous(root / "resolved", i)
        assert job["pcm"]["startFrame"] == 21000
        for a, b in zip(timing["frames"], timing["frames"][1:]):
            assert any(pcm[2*(a-21000):2*(b-21000)])
    print("Split boundary 36000 -> 39000, merged onset 21000, 6 blocked events, strict retry WAV exact")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
