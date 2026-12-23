# SPDX-License-Identifier: MIT
"""Preview disjoint voiced-span edits together. Apply via pitch_handoff.py."""
import argparse
import json
from pathlib import Path
import struct
import subprocess
import wave

from pitch_revise_span import revise_many
from pitch_session import _document, _json


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("trusted", help="handoffSha256 retained from the reviewed preview")
    parser.add_argument("plan", type=Path, help='JSON list of [start, end, cents, "relative"|"replace"]')
    parser.add_argument("folder", type=Path, help="new preview folder")
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    try:
        result = revise_many(args.source, args.handoff, args.trusted, _json(_document(args.plan)),
                             args.folder, args.node)
        print(json.dumps(result))
    except (ValueError, KeyError, TypeError, OSError, EOFError, struct.error, wave.Error,
            RecursionError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch batch: {exc}\n")
