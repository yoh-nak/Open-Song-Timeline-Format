"""Run both consumers and reject re-packed stale evidence. No saved inputs overwritten."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from make_transfer import HERE, build, digest, encode


def check(root):
    src = root / "voices.ostfp"
    pin = build(src)
    subprocess.run(["node", HERE / "check_transfer.mjs", src, pin, sys.executable], check=True)
    reader = ["node", HERE / "receive_transfer.mjs"]
    with ZipFile(src) as z:
        files = {name: z.read(name) for name in z.namelist()}
    for mode in ("stored", "resynthesized"):
        args = [sys.executable] if mode == "resynthesized" else []
        report = json.loads(subprocess.check_output([*reader, src, pin, root / mode, *args]))
        assert report["route"] == mode
        for i, voice in enumerate(("lead", "lower")):
            assert (root / f"{mode}{i}.wav").read_bytes() == files[f"assets/voice.{voice}.wav"]

    for case in ("wav", "time", "score", "lyrics", "pitch"):
        changed = files.copy()
        manifest = json.loads(files["manifest.json"])
        if case == "wav":
            key = "assets/voice.lead.wav"
            changed[key] = files[key][:-1] + bytes([files[key][-1] ^ 1])
        elif case == "score":
            changed["score.ostf"] += b" "
            manifest["score"]["sha256"] = digest(changed["score.ostf"])
        else:
            key = "assets/transfer.json"
            t = json.loads(files[key])
            j = t["voices"][0]["request"]
            if case == "time":
                j["phonemes"][0]["startFrame"] += 1
            elif case == "lyrics":
                j["units"][0]["pronunciation"] = "changed"
            else:
                j["pitchCurves"][0]["points"][1]["value"] += 1
            changed[key] = encode(t)
        for a in manifest["assets"]:
            data = changed[a["path"]]
            a.update(sha256=digest(data), sizeBytes=len(data))
        changed["manifest.json"] = encode(manifest)
        bad = root / f"{case}.ostfp"
        with ZipFile(bad, "x") as z:
            for name, data in changed.items():
                z.writestr(name, data)
        result = subprocess.run([*reader, bad, digest(bad.read_bytes()), root / case], capture_output=True)
        assert result.returncode and b"AssertionError" in result.stderr and not (root / f"{case}0.wav").exists()
        print("rejected", case)


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        check(Path(folder))
