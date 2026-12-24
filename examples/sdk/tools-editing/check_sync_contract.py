"""Compare independent Project Sync consumers using the same committed score."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent

if __name__ == "__main__":
    python = json.loads(subprocess.check_output([sys.executable, "-B", HERE / "project_sync.py", "--managed"]))
    node = json.loads(subprocess.check_output(["node", HERE / "project-sync.mjs"]))
    if python != node or python["editRevision"] != 2 or python["undoRevision"] != 3:
        raise SystemExit(f"Project Sync mismatch: {python!r}, {node!r}")
    print("Project Sync: 24 delivery orders per SDK, publication race, managed grants, SQLite conflicts and lost receipts, JS replay and harmony edit/Undo/Redo passed")
