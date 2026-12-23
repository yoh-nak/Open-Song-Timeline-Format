# SPDX-License-Identifier: MIT
"""Reopen the saved duet in separate processes and regenerate only the bass."""
from base64 import b64decode, b64encode
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from ensemble_infill import example
from scoped import encode
from staged import Arrangement
from test_staged import USE


def call(path, *args, data=None):
    cmd = ["node", Path(__file__).with_name("saved-session.mjs"), path, "duet", *args]
    return json.loads(subprocess.check_output(cmd, input=encode(data) if data else b""))


def save(path):
    source, q, session, results = example()
    selections = {name: result["selected"] for name, result in results.items()}
    records = {cid: session.export_record(cid).decode("ascii")
               for ids in selections.values() for cid in ids.values()}
    return call(path, "save", data=dict(source=b64encode(source).decode(), context=q,
                                       selections=selections, records=records))


def new_bass(path, saved, seed):
    return new_part(path, saved, "ab", "bass", seed)


def new_part(path, saved, name, role, seed):
    """Generate one part from the selected saved structure and harmony."""
    def read(stage):
        item = call(path, "candidate", USE, name, stage)
        if item["id"] != saved["selections"][name][stage]:
            raise ValueError("saved selection changed")
        return item

    structure = read("structure")
    q = structure["request"]["input"]["context"]
    session = Arrangement(b64decode(saved["score"]), q)
    for item in (structure, read("harmony")):
        session.choose(session.restore(item)["id"])
    candidate = session.offer_groove(role, seed)
    cid = candidate["id"]
    return dict(id=cid, raw=session.export_record(cid).decode("ascii"))


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        path = Path(folder)/"duet.sqlite"
        save(path)
        saved = call(path, "open", USE)
        replacement = new_bass(path, saved, 3)
        staged = call(path, "stage-part", USE, saved["version"], "ab", "bass", data=replacement)
        diff = call(path, "compare", USE, "original", "variation")
        applied = call(path, "apply", USE, staged["version"], "variation", diff["right"])
        undone = call(path, "undo", USE, applied["version"])
        print("Changed roles", sorted({(e["before"] or e["after"])["role"] for e in diff["events"]}))
        print("Original restored", undone["score"] == saved["score"])
