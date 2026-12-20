# SPDX-License-Identifier: MIT
"""Copy a closed session to a new location and verify Node host recall."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def verify(folder, node):
    host = Path(__file__).with_name("reopen_pitch.cjs").resolve()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for item in ("source.wav", "analysis.json", "up.curve.json", "down.curve.json",
                     "ramp.curve.json", "up.receipt.json", "down.receipt.json", "ramp.receipt.json"):
            shutil.copyfile(folder / item, work / item)

        def reopen(name, expect=None):
            dest = work / (name + ".wav")
            process = subprocess.run([node, host, sys.executable, "source.wav", "analysis.json",
                                      name + ".curve.json", name + ".receipt.json", dest],
                                     cwd=work, capture_output=True, text=True)
            if expect:
                if not process.returncode or expect not in process.stderr or dest.exists():
                    raise ValueError("Mutation was not refused: " + process.stderr)
            elif (process.returncode or not json.loads(process.stdout)["verified"]
                  or dest.read_bytes() != (folder / dest.name).read_bytes()):
                raise ValueError("Host recall failed: " + process.stderr)

        for item in ("source.wav", "analysis.json", "up.curve.json"):
            path = work / item
            original = path.read_bytes()
            path.write_bytes(original + b" ")
            reopen("up", "stale session")
            path.write_bytes(original)
        receipt = work / "up.receipt.json"
        original = receipt.read_bytes()
        obj = json.loads(original)
        obj["startFrame"] += 1
        receipt.write_text(json.dumps(obj))
        reopen("up", "render mismatch")
        receipt.write_bytes(original)
        for name in ("up", "down", "ramp"):
            reopen(name)
        print("3 identical WAVs, 4 rejected mutations, relocated session")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    verify(args.folder, args.node)
