"""Verify the published example collection against its baseline and manifest."""
import hashlib
import json
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]


def check():
    lock = json.loads((ROOT / "baseline.lock.json").read_bytes())
    records = {entry["path"]: entry for entry in lock["members"]
               if entry["path"].startswith("examples/")}
    inherited = ROOT / "examples/5.4"
    if {f"examples/{item.name}" for item in inherited.iterdir()} != set(records):
        raise ValueError("5.4 example library differs from the baseline inventory")
    for name, entry in records.items():
        payload = (inherited / Path(name).name).read_bytes()
        if len(payload) != entry["byteLength"] or hashlib.sha256(payload).hexdigest() != entry["sha256"]:
            raise ValueError(f"Inherited example differs from the release: {name}")

    demo = ROOT / "examples/6.0/a-path-into-the-chorus.ostf"
    score_bytes = demo.read_bytes()
    score = json.loads(score_bytes)
    with zipfile.ZipFile(demo.with_suffix(".ostfp")) as project:
        manifest = json.loads(project.read("manifest.json"))
        ref = manifest["score"]
        if (score["format"], score["version"], manifest["packageFormat"],
                manifest["packageVersion"]) != ("OSTF", "6.0.0", "OSTFP", "2.0.0"):
            raise ValueError("Unexpected demo edition")
        if (ref["format"] != score["format"] or ref["version"] != score["version"]
                or project.read(ref["path"]) != score_bytes
                or ref["sha256"] != hashlib.sha256(score_bytes).hexdigest()):
            raise ValueError("The project must contain the exact standalone demo score")
    print(f"Verified {len(records)} inherited examples and the paired 6.0 song files.")


if __name__ == "__main__":
    check()
