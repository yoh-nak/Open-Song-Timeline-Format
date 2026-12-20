"""Exercise asymmetric /s/ gates, retiming and cross-process checkpoint replay."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_variant_edits import members
from edit_variants import update
from make_transfer import HERE, build, digest, package

SU = ("u.2", "su", "su", "s", "u")


def check(root, prior, pin):
    for ticks in (120, 96):
        dest = root / f"su-{ticks}.ostfp"
        result = update(prior, pin, dest, syllable=SU, advance_ticks=None if ticks == 120 else ticks)
        assert digest(prior.read_bytes()) == pin
        old, new = members(prior), members(dest)
        score = json.loads(new["score.ostf"])
        previous = json.loads(old["score.ostf"])
        assert score["lyrics"]["phrases"][0]["text"] == "す ah su 雨 est"
        unit = score["lyrics"]["units"][2]
        assert unit["text"] == unit["pronunciation"] == "su"
        assert unit["phonetics"] == [dict(alphabet="ipa", language="es", symbols=["s", "u"])]
        assert score["lyrics"]["alignments"] == previous["lyrics"]["alignments"]
        onset = 108000-50*ticks
        transfer = json.loads(new["assets/transfer.json"])
        for i, v in enumerate(transfer["voices"]):
            j = v["request"]
            clip = score["tracks"][i]["clips"][0]
            assert clip["notes"] == previous["tracks"][i]["clips"][0]["notes"]
            events = [e for e in j["phonemes"] if e["unit_id"] == "u.2"]
            assert [e["symbol"] for e in events] == (["u"] if i else ["s","u"])
            assert events[-1]["startFrame"] == 108000 and events[-1]["endFrame"] == 156000
            if not i:
                assert (events[0]["startFrame"], events[0]["endFrame"]) == (onset,108000)
                assert j["phonemes"][2]["endFrame"] == onset
            for r in v["renders"]:
                key = r["assetId"]
                path = f"assets/{key}.wav"
                report = result["renders"][key]
                if ticks == 120:
                    left = (108000 if i else onset)-1440
                    assert report == dict(mode="partial", resumedAt=60000,
                                          verifiedOverlapFrames=left-60000, replacedFrames=[left,252480])
                    cut = 44+2*(left-21000)
                    assert new[path][:cut] == old[path][:cut] and new[path][cut:] != old[path][cut:]
                else:
                    assert report["mode"] == ("reused" if i else "full")
                    assert (new[path] == old[path]) == bool(i)
        control = root / f"full-{ticks}.ostfp"
        package(control, new["score.ostf"], True)
        assert members(control) == new
        pin = result["sha256"]
        for cast in (("extended","compact"),("compact","extended")):
            prefix = root / f"{ticks}-{cast[0]}-"
            start, end = onset+1, 112001
            reports = json.loads(subprocess.check_output(["node", HERE/"receive_variants.mjs", dest,
                pin, prefix, *cast, "allow-approximation", "--frames", str(start), str(end), sys.executable]))
            assert len(reports) == 2
            for i, row in enumerate(reports):
                assert row["route"] == "resynthesized", row
                assert row["resumedAt"] == (60000 if i else onset)
                wav = new[f'assets/{row["voice"]}.{cast[i]}.wav']
                assert Path(f"{prefix}{i}.wav").read_bytes()[44:] == wav[44+2*(start-21000):44+2*(end-21000)]
        print(ticks, "ticks, onset", onset, "full members and four resumed ranges identical", flush=True)
        prior = dest

    bad = root / "rejected.ostfp"
    for kwargs in (dict(syllable=SU,advance_ticks=0), dict(syllable=SU,advance_ticks=960),
                   dict(syllable=("u.2","tu","tu","t","u")), dict(syllable=("u.4","su","su","s","u")),
                   dict(syllable=("unit.sa","su","su","s","u"),advance_ticks=60),
                   dict(vowel=("u.4","eau","o","o"),advance_ticks=120)):
        try:
            update(prior,pin,bad,**kwargs)
        except ValueError:
            assert not bad.exists()
        else:
            raise AssertionError(kwargs)
    print("six invalid syllable/timing requests rejected")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        if sys.argv[1:]:
            check(root, Path(sys.argv[1]), sys.argv[2])
        else:
            original = root / "original.ostfp"
            check(root, original, build(original, mixed=True))
