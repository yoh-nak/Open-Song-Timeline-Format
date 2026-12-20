"""Cross-check sender and receiver PPQ diagnostics without rewriting a project."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_tempo_onset import SYLLABLE
from check_placement import check_placement
from check_variant_edits import members
from edit_variants import update
from make_transfer import HERE, InexactTicks, _fixture_ppq, build, digest, package, encode


def inspect(path, pin, target):
    before = path.read_bytes()
    assert digest(before) == pin
    report = json.loads(subprocess.check_output(["node", HERE/"inspect_ppq.mjs", path, pin, str(target)]))
    source = members(path)["score.ostf"]
    score = json.loads(source)
    original = deepcopy(score)
    try:
        _fixture_ppq(score, target)
    except InexactTicks as exc:
        assert score == original
        assert exc.report == {k:report[k] for k in ("sourcePpq","targetPpq","issues")}
        assert report["issues"]
    else:
        assert not report["issues"] and score["ppq"] == target
    assert report["exactFixtureTicks"] == (not report["issues"]) == (target%report["requiredPpqMultiple"] == 0)
    assert report["scoreSha256"] == digest(source)
    assert len(report["verifiedStoredStems"]) == 4
    assert path.read_bytes() == before
    return report


def check(root, path, pin):
    clean = inspect(path,pin,480)
    assert clean["exactFixtureTicks"] and clean["requiredPpqMultiple"] == 40
    edited = root/"onset.ostfp"
    result = update(path,pin,edited,syllable=SYLLABLE,advance_ms="101.5")
    r = inspect(edited,result["sha256"],480)
    assert r["requiredPpqMultiple"] == 960
    assert [(e["eventId"],e["targetTicks"]) for e in r["issues"]] == [
        ("a.lead.1","839/2"),("s.lead.2","1799/2"),("s.lead.2","121/2")]
    assert inspect(edited,result["sha256"],1920)["exactFixtureTicks"]
    score = json.loads(members(edited)["score.ostf"])
    # Move the existing lower step by one tick, retaining its note and value.
    curve = score["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"][0]
    curve["points"][1]["at"] = 481
    both = root/"both.ostfp"
    both_pin = package(both,encode(score),True)
    issues = inspect(both,both_pin,480)["issues"]
    assert issues[:-1] == r["issues"] and issues[-1] == dict(
        path="/tracks/1/clips/0/vocalPerformances/0/pitchCurves/0/points/1/at", sourceTicks=481,
        targetTicks="481/2",voiceId="voice.lower",curveId="curve.lower",noteId="lower.a")
    odd = inspect(both,both_pin,101)["issues"]
    assert any(e.get("eventId")=="s.lead" and e["targetTicks"]=="-101/8" for e in odd)
    print("480 PPQ: original exact, three phoneme issues, then one additional pitch point",flush=True)
    assert inspect(both,both_pin,960)["exactFixtureTicks"]
    for invalid_pin, target in (("0"*64,480),(both_pin,0),(both_pin,960001)):
        bad = subprocess.run(["node",HERE/"inspect_ppq.mjs",both,invalid_pin,str(target)],capture_output=True)
        assert bad.returncode and not bad.stdout
    # An incompatible edit grid must not disable confirmed playback or original-clock synthesis.
    files = members(both)
    for mode in ("stored","resynthesized"):
        prefix = root/mode
        args = [sys.executable] if mode=="resynthesized" else []
        rows = json.loads(subprocess.check_output(["node",HERE/"receive_variants.mjs",both,both_pin,
            prefix,"extended","compact","allow-approximation",*args]))
        assert len(rows)==2
        for i,row in enumerate(rows):
            assert row["route"] == mode,row
            wav = files[f'assets/{row["voice"]}.{row["singer"]}.wav']
            assert Path(f"{prefix}{i}.wav").read_bytes() == wav
    assert digest(both.read_bytes()) == both_pin
    print("signed offsets and boundaries checked, stored and resynthesized stems identical")
    check_placement(root,both,both_pin)


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        if sys.argv[1:]:
            check(root,Path(sys.argv[1]),sys.argv[2])
        else:
            src = root/"original.ostfp"
            check(root,src,build(src,mixed=True,tempo_onset=True))
