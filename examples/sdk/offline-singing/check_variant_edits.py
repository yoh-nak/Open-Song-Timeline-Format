"""Compare every member of successive edits with independent full renders."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from edit_variants import read_prior, update
from make_transfer import HERE, build, digest, package


def members(path):
    with ZipFile(path) as z:
        return {name:z.read(name) for name in z.namelist()}


def check(root, original, pin):
    prior = original
    for name, args, left in (("pitch", {"pitch": ("lead.3", "74")}, 154560),
                             ("lyrics", {"vowel": ("u.4", "eau", "o", "o")}, 202560)):
        dest = root / f"{name}.ostfp"
        result = update(prior, pin, dest, **args)
        assert digest(prior.read_bytes()) == pin
        old, new = members(prior), members(dest)
        score = json.loads(new["score.ostf"])
        assert score["tracks"][0]["clips"][0]["notes"][3]["pitch"] == 74
        if name == "lyrics":
            assert score["lyrics"]["phrases"][0]["text"].endswith(" eau")
            assert score["lyrics"]["units"][-1]["pronunciation"] == "o"
            for track in score["tracks"]:
                assert track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][-1]["symbol"] == "o"
        for key, report in result["renders"].items():
            path = f"assets/{key}.wav"
            if name == "pitch" and "lower" in key:
                assert report["mode"] == "reused" and old[path] == new[path]
            else:
                assert report["mode"] == "partial" and report["replacedFrames"] == [left,252480]
                assert report["verifiedOverlapFrames"] == 46560
                cut = 44 + 2*(left-21000)
                assert old[path][:cut] == new[path][:cut] and old[path][cut:] != new[path][cut:]
        full = root / f"{name}-fresh.ostfp"
        package(full, new["score.ostf"], True)
        control = members(full)
        assert new.keys() == control.keys()
        for key in new:
            assert new[key] == control[key], (name,key)
        pin = result["sha256"]
        prefix = root / name
        report = json.loads(subprocess.check_output(["node", HERE / "receive_variants.mjs", dest, pin,
            prefix, "extended", "compact", "allow-approximation", "--frames", "205001", "215001", sys.executable]))
        for i, row in enumerate(report):
            assert row["route"] == "resynthesized" and row["resumedAt"] == 204000
            path = f'assets/{row["voice"]}.{row["singer"]}.wav'
            offset = 44 + 2*(205001-21000)
            assert Path(f"{prefix}{i}.wav").read_bytes()[44:] == control[path][offset:offset+20000]
        print(name, len(new), "members identical, edited checkpoint replay passed", flush=True)
        prior = dest

    def reject(action, reason):
        try:
            action()
        except ValueError as exc:
            assert reason in str(exc), exc
        else:
            raise AssertionError(reason)
        assert not bad.exists()

    bad = root / "bad.ostfp"
    reject(lambda: update(original,pin,bad,pitch=("lead.3","74")), "unconfirmed project")
    score, cache = read_prior(prior,pin)
    first = cache["voice.lead.extended"][1]
    first["resumeIndex"] = cache["voice.lead.compact"][1]["resumeIndex"]
    reject(lambda: package(bad,members(prior)["score.ostf"],True,cache), "stale resume index")
    reject(lambda: update(prior,pin,bad,vowel=("u.4","new","new","?")), "single vowel")
    print("stale pin, wrong singer state and unsupported vowel rejected")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        if sys.argv[1:]:
            check(root, Path(sys.argv[1]), sys.argv[2])
        else:
            original = root / "original.ostfp"
            check(root, original, build(original, mixed=True))
