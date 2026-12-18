"""Switch synthetic singers without modifying authored IPA or PCM placement."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_continuous import COMMAND, mix
from negotiate import exchange, run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _map_phones, _read_map
from reuse import previous

HERE = Path(__file__).resolve().parent
SCORE = (HERE / "mixed.ostf").read_bytes()
MAP = (HERE / "compact.json").read_bytes()
EXTENDED = COMMAND + ["--singer", "extended"]
COMPACT = COMMAND + ["--singer", "compact"]


def refuse(fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError("unsafe mapping accepted")


def verify(root):
    requests = _requests(SCORE)
    rules = _read_map(MAP)
    with patch("negotiate.exchange", wraps=exchange) as calls:
        plans = run(SCORE, root / "dry", COMPACT, inspect_only=True, ipa_map=MAP)
        assert all(not p["unsupported"] for p in plans)
        refuse(run, SCORE, root / "dry", COMPACT, strict=True)
        assert all(c.args[1]["operation"] == "capabilities" for c in calls.call_args_list)
        assert not (root / "dry").exists()

    def save(label, engine, prior=None, mapping=MAP, routes=None):
        dest = root / label
        results = run(SCORE, dest, engine, routes, strict=True, reuse=prior, ipa_map=mapping)
        mix(dest)
        for i, (r, source) in enumerate(zip(results, requests)):
            job, pcm, _ = previous(dest, i)
            assert job["sourceSha256"] == source["sourceSha256"]
            assert job["units"] == source["units"] and job["notes"] == source["notes"]
            assert job["pitchCurves"] == source["pitchCurves"] and job["pcm"] == source["pcm"]
            assert not r["diagnostics"] and not job["unsupported"]
            assert len(r["ipaDecisions"]) == len(source["phonemes"]) == len(job["phonemes"])
            for old, event, decision in zip(source["phonemes"], job["phonemes"], r["ipaDecisions"]):
                assert event == dict(old, symbol=decision["requested"])
                assert old["symbol"] == decision["source"]
                a = 2 * (event["startFrame"] - job["pcm"]["startFrame"])
                b = 2 * (event["endFrame"] - job["pcm"]["startFrame"])
                assert any(pcm[a:b]), event["id"]
        return results

    first = save("extended", EXTENDED)
    assert all(d["action"] == "native" for r in first for d in r["ipaDecisions"])
    second = save("compact", COMPACT, root / "extended")
    for i, r in enumerate(second):
        assert r["mode"] == "full" and first[i]["requestId"] != r["requestId"]
        assert r["outputPcm"] == first[i]["outputPcm"]
        assert r["ipaDecisions"] == plans[i]["ipaDecisions"]
        changed = [(d["language"], d["source"], d["requested"]) for d in r["ipaDecisions"]
                   if d["action"] == "approximation"]
        assert changed == [("ja","ɯ","u"), ("en","ɑ","a"), ("zh","y","i"), ("fr","ɛ","e")]
        print(r["voiceId"], "mapped", len(changed), "frames", r["outputPcm"]["frameCount"])

    both = save("split", EXTENDED, root / "compact", routes={"voice.lower": COMPACT})
    assert [r["mode"] for r in both] == ["full", "reused"]
    for i, label in enumerate(["extended", "compact"]):
        assert (root / "split" / f"{i}.wav").read_bytes() == (root / label / f"{i}.wav").read_bytes()
    save("restored", EXTENDED, root / "split")
    assert (root / "restored" / "duet.wav").read_bytes() == (root / "extended" / "duet.wav").read_bytes()

    # Changing only one explicit rule must invalidate its audio and all affected state.
    alternative = MAP.replace(b'"to": "i"', b'"to": "u"')
    edited = save("edited", COMPACT, root / "compact", alternative)
    control = save("control", COMPACT, mapping=alternative)
    for i, result in enumerate(edited):
        assert result["mode"] == "partial" and result["replacedFrames"][0] == 154560
        assert result["renderSha256"] == control[i]["renderSha256"] != second[i]["renderSha256"]
        assert (root / "edited" / f"{i}.wav").read_bytes() == (root / "control" / f"{i}.wav").read_bytes()

    caps = plans[0]["capabilities"]
    original = requests[0]
    for case in ("multiple", "missing", "different", "other", "namespace"):
        test = deepcopy(original)
        unit = next(u for u in test["units"] if u["id"] == "unit.sa")
        phone = test["phonemes"][1]
        if case == "multiple":
            unit["phonetics"].append(dict(unit["phonetics"][0], language="fr"))
        elif case == "missing":
            unit["phonetics"][0].pop("language")
        elif case == "different":
            unit["phonetics"][0]["language"] = "fr"
        elif case == "other":
            phone["alphabet"] = "xsampa"
        else:
            phone["namespace"] = "custom"
        projected, decisions = _map_phones(test, caps, rules)
        assert projected["phonemes"][1]["symbol"] == "ɯ" and decisions[1]["action"] != "approximation"
    refuse(_read_map, b'{"format":"ipa-map/1","engines":{},"engines":{}}')
    config = json.loads(MAP)
    rows = config["engines"][caps["engineId"]]
    rows.append(rows[0])
    refuse(_read_map, json.dumps(config).encode())
    refuse(run, SCORE, root / "bad", COMPACT, ipa_map=MAP.replace(b'"to": "i"', b'"to": "x"'))
    assert not (root / "bad").exists() and SCORE == (HERE / "mixed.ostf").read_bytes()
    print("switch, unchanged gates, voiced events, round trip, partial rule edit and refusal checks passed")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        root.mkdir(parents=True, exist_ok=False)
        verify(root)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
