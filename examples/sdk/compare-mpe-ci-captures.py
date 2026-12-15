# SPDX-License-Identifier: MIT
"""Recheck device-free MIDI-CI distribution captures across operating systems."""

import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import re


session_check = import_module("check-mpe-ci-session")
planner = import_module("check-mpe-adoption")


def compare_captures(captures, source_commit):
    observed = {}
    expected = None
    report_pairs = set()
    for operating_system, directory in captures:
        if operating_system in observed:
            raise ValueError(f"Duplicate capture for {operating_system}.")
        archive, _, plan = planner.read_replay_plan(directory / "plan")
        session = (directory / "session.json").read_bytes()
        recovery = (directory / "recovery.json").read_bytes()
        receipt = json.loads((directory / "verified.json").read_bytes())
        replay = session_check.verification_receipt(plan, session, recovery)
        metadata = {"os": operating_system, "sourceCommit": source_commit, "sdkVersion": planner.SDK_VERSION,
                    "fixtureSha256": sha256(archive).hexdigest()}
        if (any(receipt.get(key) != value for key, value in (replay | metadata).items())
                or not isinstance(receipt.get("architecture"), str) or not receipt["architecture"].strip()):
            raise ValueError(f"Capture receipt, fixture or environment differs for {operating_system}.")
        hashes = (replay["sessionSha256"], replay["recoverySha256"])
        if hashes in report_pairs:
            raise ValueError(f"Duplicate session and recovery reports for {operating_system}.")
        report_pairs.add(hashes)
        stable = {"scoreSha256": replay["scoreSha256"], "messages": plan["messages"],
                  "sessionCases": replay["sessionCases"], "recoveryCases": replay["recoveryCases"]}
        if expected is not None and stable != expected:
            raise ValueError(f"Replayed Score or outcomes differ for {operating_system}.")
        expected = stable
        observed[operating_system] = receipt
    if len(observed) < 2:
        raise ValueError("At least two distinct operating-system captures are required.")
    return {"version": 1, "sourceCommit": source_commit, "sdkVersion": planner.SDK_VERSION,
            "matched": expected, "captures": observed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--capture", nargs=2, action="append", required=True, metavar=("OS", "DIRECTORY"))
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    try:
        print(json.dumps(compare_captures(((os, Path(path)) for os, path in args.capture), args.source_commit), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, f"MIDI-CI capture comparison failed: {error}\n")


if __name__ == "__main__":
    main()
