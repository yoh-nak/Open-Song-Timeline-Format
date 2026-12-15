# SPDX-License-Identifier: MIT
"""Compare retained draft archive-edit acceptance captures across platforms."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re

from check import read_artifact, read_wire, sha256
from check_archive_edit_acceptance import VECTOR, read_capture_environment, verify_capture
from check_ostfp_reference import open_reference_package


def archive_content(path):
    archive, manifest = open_reference_package(read_artifact(path))
    return {"manifest": manifest, "members": {
        name: archive.read_member(name).identify().sha256
        for name in archive.member_paths if name != "manifest.json"
    }}


def compare_captures(captures, source_commit):
    vector = read_wire(VECTOR.read_bytes())
    if len(captures) < 2:
        raise ValueError("Comparison requires two or more distinct operating systems.")
    platforms = {}
    expected = None
    for operating_system, directory in captures:
        if operating_system in platforms:
            raise ValueError(f"Duplicate archive-edit capture for {operating_system}.")
        source = read_artifact(directory / "report.json")
        report = read_wire(source)
        receipt = read_capture_environment(directory, source, source_commit)
        if receipt["os"] != operating_system or not receipt["architecture"]:
            raise ValueError(f"Archive-edit capture environment does not match {operating_system}.")
        if not report["sdkVersion"] or report["sdkVersion"] != receipt["pythonSdkVersion"] or (
            report["sdkVersion"] != receipt["javascriptSdkVersion"]
        ):
            raise ValueError(f"Archive-edit SDK versions differ on {operating_system}.")
        if (report["scope"] != "reference-hosts-without-daw" or report["version"] != vector["version"]
                or set(report["modes"]) != set(vector["modes"])):
            raise ValueError(f"Incomplete archive-edit acceptance cases on {operating_system}.")
        for mode in report["modes"].values():
            if (mode["velocities"] != vector["afterVelocities"]
                    or set(mode["retainedMembers"]) != set(vector["retainedMembers"])
                    or mode["refusals"] != [vector["refusals"]["staleProfile"], vector["refusals"]["staleRevision"]]):
                raise ValueError(f"Incomplete archive-edit observations on {operating_system}.")
        if report["prelaunchRefusals"] != [vector["refusals"]["wrongOffer"], vector["refusals"]["missingHostFeature"]]:
            raise ValueError(f"Archive-edit prelaunch refusals differ on {operating_system}.")
        verify_capture(directory, report)
        current = {
            "sdkVersion": report["sdkVersion"], "modes": report["modes"],
            "source": archive_content(directory / "source.ostfp"),
            "edited": {mode: archive_content(directory / mode / "reopened.ostfp") for mode in vector["modes"]},
        }
        if expected is None:
            expected = current
        else:
            for field in ("sdkVersion", "modes", "source", "edited"):
                if current[field] != expected[field]:
                    raise ValueError(f"Archive-edit {field} differs on {operating_system}.")
        platforms[operating_system] = {
            "receipt": receipt, "sourceSha256": report["sourceSha256"],
            "receiptSha256": sha256(read_artifact(directory / "environment.json")),
        }
    return {
        "version": 1, "scope": "reference-hosts-without-daw", "sourceCommit": source_commit,
        "sdkVersion": expected["sdkVersion"], "modes": expected["modes"],
        "comparison": {"parsedManifests": "equal", "otherMemberBytes": "equal"},
        "captures": platforms,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--capture", action="append", nargs=2, required=True, metavar=("OS", "DIRECTORY"))
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    if not re.fullmatch("[a-f0-9]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    try:
        result = compare_captures([(name, Path(directory)) for name, directory in args.capture], args.source_commit)
    except (AssertionError, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error or 'Retained archive-edit bytes differ.'}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
