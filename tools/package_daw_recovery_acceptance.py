#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Stage the reviewed native recovery and both recorded DAW sessions for offline replay."""

import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import BadZipFile

from package_frozen_acceptance import assert_no_local_path, assert_transit_media, json_bytes, read_limited, relocate_project
from package_source import ROOT, write_verified_source_zip


SCRIPTS = ROOT / "examples/sdk"
sys.path.insert(0, str(SCRIPTS))
replay = import_module("replay-daw-recovery-acceptance")


def package(inputs, captures, native_pin, wheel, release_receipt, output):
    release_bytes = read_limited(release_receipt, 65536)
    release = json.loads(release_bytes)
    wheel_name = f"ostf_sdk_development-{release['sdkVersion']}-py3-none-any.whl"
    wheel_bytes = read_limited(wheel, 4_000_000)
    wheel_identity = release["assets"][wheel_name]
    if (wheel.name != wheel_name or len(wheel_bytes) != wheel_identity["byteLength"]
            or sha256(wheel_bytes).hexdigest() != wheel_identity["sha256"]):
        raise ValueError("The wheel differs from its published release receipt.")

    with TemporaryDirectory(prefix="ostf-daw-recovery-", dir=output.parent) as folder:
        stage = Path(folder)
        evidence = stage / "evidence"
        evidence.mkdir()
        limits = (2_000_000, 65536, 2_000_000, 65536, 4096, 4_000_000)
        for name, path, limit in zip(replay.NAMES, inputs, limits, strict=True):
            (evidence / name).write_bytes(read_limited(path, limit))
        if replay.file_identity(evidence / "native-recovery.json")["sha256"] != native_pin:
            raise ValueError("The native report differs from its reviewed SHA-256.")

        pinned = stage / wheel_name
        pinned.write_bytes(wheel_bytes)
        site = replay.python_site_for(pinned, stage)
        retained = stage / "recorded"
        original = replay.measure(SCRIPTS, evidence, site, capture_paths=captures, retain=retained)
        for label in ("reaper", "transit"):
            (retained / label).rename(evidence / label)

        relocations = {}
        report_path = evidence / "reaper/host-report.json"
        observation = json.loads(report_path.read_bytes())
        prior_report = replay.file_identity(report_path)
        for phase in ("fallback", "reopen"):
            name = f"reaper/{phase}.rpp"
            relocated = relocate_project(evidence, name, relocations, {"retained.wav"})
            observation["observations"][phase]["projectSha256"] = relocated
            original["receivers"][0]["observations"][phase]["projectSha256"] = relocated
        report_path.write_bytes(json_bytes(observation))
        (evidence / "capture-relocation.json").write_bytes(json_bytes({
            "reaperProjects": relocations,
            "reaperObservation": {"original": prior_report, "relocated": replay.file_identity(report_path)},
        }))
        assert_transit_media(evidence / "transit")
        expected = replay.measure(SCRIPTS, evidence, site)
        if expected != original or expected["nativeRecoveryEvidence"]["sdkVersion"] != release["sdkVersion"]:
            raise ValueError("Relocating the projects changed the measured result.")

        members = {path.relative_to(stage).as_posix(): path.read_bytes()
                   for path in evidence.rglob("*") if path.is_file()}
        for name, payload in members.items():
            assert_no_local_path(name, payload)

    members.update({f"examples/sdk/{name}": (SCRIPTS / name).read_bytes() for name in replay.SCRIPTS})
    members.update({
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
        "LICENSE-CODE": (ROOT / "LICENSE-CODE").read_bytes(),
        "sdk-release-receipt.json": release_bytes,
        f"wheels/{wheel_name}": wheel_bytes,
        "verified-result.json": json_bytes(expected),
    })
    members["README.md"] = """# OSTF DAW recovery acceptance

Extract this archive into an empty directory and open a terminal in
OSTF-DAW-Recovery-Acceptance. Run the offline replay with Python and pip.

    python -B examples/sdk/replay-daw-recovery-acceptance.py

To verify an independently reviewed ZIP, add --archive with the original
archive and --archive-sha256 with its reviewed digest. The replay checks the
inventory, installs the published SDK wheel temporarily and compares the
result with verified-result.json.

The test projects use relative media. The relocation record identifies the
REAPER project edits and the updated observation identities. Replay compares
the two recorded DAW renders with the bound Package C recovery evidence.
It runs without a DAW, plug-in or audio device.
""".encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(f"{sha256(data).hexdigest()}  {name}\n"
                                       for name, data in sorted(members.items())).encode("utf-8")
    write_verified_source_zip(output, replay.STEM, members, dict.fromkeys(members, 0o100644), sorted(members))
    return {"name": output.name, **replay.file_identity(output), "files": len(members),
            "sdkVersion": release["sdkVersion"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("capture", "capture_receipt", "recovery", "recovery_receipt", "preset", "native_report",
                 "reaper", "transit", "wheel", "release_receipt", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--native-report-sha256", required=True)
    args = parser.parse_args()
    if not re.fullmatch("[a-f0-9]{64}", args.native_report_sha256):
        parser.error("--native-report-sha256 requires a lowercase SHA-256.")
    inputs = (args.capture, args.capture_receipt, args.recovery, args.recovery_receipt, args.preset, args.native_report)
    try:
        result = package(inputs, (args.reaper, args.transit), args.native_report_sha256,
                         args.wheel, args.release_receipt, args.output.resolve())
    except (BadZipFile, KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Could not package DAW recovery evidence: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
