"""Regenerate both casts and reject stale manifests even under a new archive pin."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from make_transfer import HERE, build, digest, encode


def check(root):
    src = root / "variants.ostfp"
    pin = build(src, mixed=True)
    subprocess.run(["node", HERE / "check_variants.mjs", src, pin, sys.executable], check=True)
    with ZipFile(src) as z:
        files = {name: z.read(name) for name in z.namelist()}
    for case in ("language", "replacement", "singer", "wav"):
        changed = files.copy()
        t = json.loads(files["assets/transfer.json"])
        variant = t["voices"][0]["renders"][1]
        if case == "language":
            variant["decisions"][1]["language"] = "en"
        elif case == "replacement":
            variant["decisions"][1]["requested"] = "a"
        elif case == "singer":
            variant["capabilities"]["engineId"] = "formants-extended/1"
        else:
            changed["assets/voice.lead.compact.wav"] = files["assets/voice.lead.extended.wav"]
        changed["assets/transfer.json"] = encode(t)
        manifest = json.loads(files["manifest.json"])
        for a in manifest["assets"]:
            data = changed[a["path"]]
            a.update(sha256=digest(data), sizeBytes=len(data))
        changed["manifest.json"] = encode(manifest)
        bad = root / f"{case}.ostfp"
        with ZipFile(bad, "x") as z:
            for name, data in changed.items():
                z.writestr(name, data)
        result = subprocess.run(["node", HERE / "receive_variants.mjs", bad, digest(bad.read_bytes()),
                                 root / case, "compact", "extended", "allow-approximation"], capture_output=True)
        assert result.returncode and b"AssertionError" in result.stderr and not (root / f"{case}0.wav").exists()
        print("rejected", case)


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        check(Path(folder))
