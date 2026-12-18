"""Render explicit one-to-many and many-to-one IPA choices over a tempo boundary."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_choices import SCORE
from check_continuous import mix
from check_mapping import EXTENDED, COMPACT, MAP, refuse
from negotiate import run
from ostf_sdk._offline_singing import _requests
from ostf_sdk._singing_mapping import _choices
from reuse import previous

TIMING = Path(__file__).with_name("timing.json").read_bytes()


def verify(root):
    base = root / "written"
    changed = root / "consonants"
    run(SCORE, base, EXTENDED, strict=True)
    plans = run(SCORE, root / "dry", EXTENDED, inspect_only=True, ipa_choices=TIMING)
    reports = run(SCORE, changed, EXTENDED, strict=True, reuse=base, ipa_choices=TIMING)
    full = run(SCORE, root / "full", EXTENDED, strict=True, ipa_choices=TIMING)
    assert [r["mode"] for r in reports] == ["reused", "full"]
    assert plans[1]["timingChanges"] == reports[1]["timingChanges"]
    assert not (root / "dry").exists()
    for i, report in enumerate(reports):
        assert report["renderSha256"] == full[i]["renderSha256"]
        assert (changed / f"{i}.wav").read_bytes() == (root / "full" / f"{i}.wav").read_bytes()
    mix(base)
    mix(changed)
    old, before, _ = previous(base, 1)
    new, after, _ = previous(changed, 1)
    for field in ("units", "notes", "pitchCurves", "alignments", "pcm", "sourceSha256"):
        assert old[field] == new[field]
    assert len(new["phonemes"]) == 7 and len(old["phonemes"]) == 5
    assert new["phonemes"][2] == old["phonemes"][1]
    assert new["phonemes"][5:] == old["phonemes"][3:]
    assert before != after and len(before) == len(after) == 231480*2
    assert new["phonemes"][1]["clip_offset_tick"] == 120
    assert [a["frames"] for a in reports[1]["timingChanges"]] == [
        [24000, 27000, 60000], [108000, 111000, 156000]]
    for event in new["phonemes"]:
        a, b = (event[k] - 21000 for k in ("startFrame", "endFrame"))
        assert any(after[2*a:2*b])
    restored = root / "restored"
    run(SCORE, restored, EXTENDED, reuse=changed)
    mix(restored)
    assert (base / "duet.wav").read_bytes() == (restored / "duet.wav").read_bytes()
    print("two 3000-frame consonants, unchanged upper voice and exact restored mix")

    # A separate fixture authors two alternative vocalizations of the first unit.
    score = json.loads(SCORE)
    unit = score["lyrics"]["units"][0]
    unit["phonetics"].extend([dict(alphabet="ipa", language="ja", symbols=seq)
                              for seq in (["a", "i"], ["ɯ"])])
    source = json.dumps(score, ensure_ascii=False).encode()
    config = json.loads(TIMING)
    lower = config["choices"][0]
    lower["symbols"] = ["a", "i"]
    lower["timing"].update(ticks=[960, 1440, 1920], eventIds=["alt.a", "alt.i"])
    lead = dict(voiceId="voice.lead", unitId="unit.sa", language="ja", symbols=["ɯ"],
                eventIds=["s.lead", "a.lead"], sourceSymbols=["s", "ɯ"],
                timing=dict(sourceTicks=[840, 960, 1920], ticks=[840, 1920], eventIds=["alt.u"]))
    # Resolve the unrelated multilingual "ah" for the compact singer too.
    ah = json.loads(Path(__file__).with_name("choices.json").read_bytes())["choices"]
    config["choices"] = [lower, lead] + [row for row in ah if row["unitId"] == "u.1"]
    reports = run(source, root / "vowels", COMPACT, strict=True, ipa_map=MAP,
                  ipa_choices=json.dumps(config).encode())
    assert reports[1]["timingChanges"][0]["frames"] == [24000, 36000, 60000]
    assert reports[0]["timingChanges"][0]["frames"] == [21000, 60000]
    assert reports[0]["ipaDecisions"][0]["requested"] == "u"
    assert reports[0]["ipaDecisions"][0]["source"] is None
    first = previous(root / "vowels", 0)[0]["phonemes"][0]
    assert first["clip_offset_tick"] == -120 and first["note_id"] == "lead.a"
    print("split 12000 + 24000 frames; merged 39000 frames including pre-roll")

    with patch("negotiate.exchange") as engine:
        for change in (dict(ticks=[960, 1920]), dict(ticks=[959, 1080, 1920]),
                       dict(ticks=[960, 1080, 1921]), dict(ticks=[960, 960, 1920]),
                       dict(ticks=[960, 1080.5, 1920]), dict(sourceTicks=[961, 1920]),
                       dict(eventIds=["dup", "dup"]), dict(eventIds=["a.lead", "alt"]),
                       dict(eventIds=["lower.third.s", "alt"])):
            bad = json.loads(TIMING)
            bad["choices"][0]["timing"].update(change)
            refuse(run, SCORE, root / "invalid", EXTENDED, ipa_choices=json.dumps(bad).encode())
        refuse(run, SCORE, root / "invalid", EXTENDED,
               ipa_choices=TIMING.replace(b"ipa-choice/2", b"ipa-choice/1"))
        engine.assert_not_called()
    requests = _requests(source)
    for field, value in (("resolvedNoteId", "lead.1"), ("start_tick", 961)):
        bad = deepcopy(requests)
        bad[0]["phonemes"][1][field] = value
        refuse(_choices, bad, json.dumps(config).encode())
    bad = deepcopy(requests)
    bad[1]["ppq"] = 32767
    bad[1]["tempos"] = [{"at": 0, "bpm": 1000}]
    lower["timing"]["ticks"] = [960, 961, 1920]
    refuse(_choices, bad, json.dumps(config).encode())
    print("stale timing, boundary, ID, clock, gap and note checks passed")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        root.mkdir(parents=True, exist_ok=False)
        verify(root)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
