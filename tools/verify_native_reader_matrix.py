"""Verify downloaded C++ and Rust preview evidence from all three runners."""

import argparse
import json
from pathlib import Path
import re
import subprocess

from record_native_reader_evidence import bundled_paths, verify


ARTIFACT_PREFIX = "ostf-native-reader-evidence-"
RUNNERS = {"ubuntu-24.04": "Linux", "macos-15": "Darwin", "windows-2022": "Windows"}
COMPARABLE = ("sharedCasesPerReader", "rustUnitTests", "rustFixtureTests", "standaloneConsumers")


def verify_matrix(directory, commit):
    expected = {ARTIFACT_PREFIX + runner for runner in RUNNERS}
    actual = {child.name for child in directory.iterdir() if child.is_dir()}
    if expected != actual:
        raise ValueError(
            f"Unexpected native reader matrix directories. "
            f"Missing {sorted(expected - actual)}. Extra {sorted(actual - expected)}."
        )

    platforms = {}
    common = None
    for runner, system in RUNNERS.items():
        bundle = directory / (ARTIFACT_PREFIX + runner)
        report, receipt = verify(bundle, bundled_paths(bundle), commit, require_installed_consumer=True,
                                 require_rust_crate=True, require_standalone_consumers=True)
        if report["platform"]["system"] != system:
            raise ValueError(f"{runner}: expected recorded platform {system}.")
        comparable = {field: report[field] for field in COMPARABLE}
        if common is None:
            common = comparable
        elif comparable != common:
            differences = [field for field in COMPARABLE if comparable[field] != common[field]]
            raise ValueError(f"{runner}: native reader results differ for {', '.join(differences)}.")
        platforms[runner] = {"platform": report["platform"], "nativeReaderEvidence": receipt}

    return {"format": "OSTF-Native-Reader-Matrix-1", "sourceCommit": commit, **common, "platforms": platforms}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("commit")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", args.commit):
        parser.error("commit must be a full Git object ID")
    root = Path(__file__).resolve().parents[1]
    checkout = subprocess.check_output(["git", "rev-parse", "--verify", "HEAD"], cwd=root, text=True).strip()
    if checkout != args.commit:
        parser.error("verification checkout differs from the evidence commit")
    result = verify_matrix(args.directory, args.commit)
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        json.dump(result, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    main()
