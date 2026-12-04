"""Export versioned synthetic cases for DAW capture diagnostic consumers."""

import argparse
import json
from pathlib import Path
from shutil import copyfile, copytree
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_daw_tempo_capture import (
    ARCHIVES, CAPTURE_FRAMES, PROFILES, RATE, STEMS, pcm_wave, read_capture_json, read_pcm,
    stage_reference_capture, write_reference_capture,
)


EXPECTATIONS = Path(__file__).with_name("daw-tempo-diagnostics-v1.json")


def omit_stem(folder):
    (folder / STEMS["redo"]["overdub"]).unlink()


def swap_checkpoint(folder):
    copyfile(folder / ARCHIVES["peer"], folder / ARCHIVES["saved"])


def stale_undo(folder):
    path = folder / "save-trace.json"
    trace = json.loads(path.read_bytes())
    steps = {row["step"]: row for row in trace["steps"]}
    steps["undo"]["expectedStorageRevision"] = steps["peer"]["storageRevision"]
    path.write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")


def reuse_acceptance(folder):
    path = folder / "review-proof.json"
    proof = json.loads(path.read_bytes())
    proof["afterConflict"] = proof["beforeConflict"]
    path.write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")


def break_json(folder):
    (folder / "save-trace.json").write_bytes(b"{\n  ]}")


VARIANTS = {
    "missing-stem": omit_stem,
    "wrong-checkpoint": swap_checkpoint,
    "stale-undo": stale_undo,
    "stale-acceptance": reuse_acceptance,
    "malformed-trace": break_json,
}


def fixture_expectations(rate):
    if type(rate) is not int or rate not in PROFILES:
        raise ValueError("Unsupported sample rate in diagnostic fixture expectations.")
    expected = json.loads(EXPECTATIONS.read_bytes())
    if expected["cases"].keys() != VARIANTS.keys() | {"wrong-wav-rate"}:
        raise ValueError("Fixture expectations and mutations list different cases.")
    if rate != expected["sampleRateHz"]:
        wrong_rate = expected["sampleRateHz"]
        expected["sampleRateHz"] = rate
        diagnostic = expected["cases"]["wrong-wav-rate"]["diagnostic"]
        diagnostic["expected"]["sampleRateHz"] = rate
        diagnostic["observed"]["sampleRateHz"] = wrong_rate
    return expected


def export_fixture(output, rate=RATE):
    expected = fixture_expectations(rate)
    with TemporaryDirectory(prefix="ostf-tempo-diagnostic-") as directory:
        reference = Path(directory)
        write_reference_capture(reference, rate)
        stage_reference_capture(reference)
        output.mkdir()
        destination = output / "expectations.json"
        if rate == RATE:
            copyfile(EXPECTATIONS, destination)
        else:
            destination.write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
        for case, contract in expected["cases"].items():
            folder = output / case
            copytree(reference, folder)
            if case == "wrong-wav-rate":
                path = folder / STEMS["seed"]["recording"]
                frames = CAPTURE_FRAMES * (rate // RATE)
                samples = read_pcm(path.read_bytes(), path.name, frames, rate)
                wrong_rate = contract["diagnostic"]["observed"]["sampleRateHz"]
                path.write_bytes(pcm_wave(samples, rate=wrong_rate))
            else:
                VARIANTS[case](folder)
    return len(expected["cases"])


def matches_fields(observed, expected):
    if isinstance(expected, dict):
        return isinstance(observed, dict) and all(
            key in observed and matches_fields(observed[key], value) for key, value in expected.items()
        )
    if isinstance(expected, list):
        return isinstance(observed, list) and len(observed) == len(expected) and all(
            matches_fields(actual, target) for actual, target in zip(observed, expected, strict=True)
        )
    return type(observed) is type(expected) and observed == expected


def check_fixture(root):
    exported = read_capture_json(root / "expectations.json", 16384)
    expected = fixture_expectations(exported.get("sampleRateHz") if isinstance(exported, dict) else None)
    if not matches_fields(exported, expected) or exported != expected:
        raise ValueError("The exported expectations differ from the version-1 fixture.")
    results = {}
    verifier = Path(__file__).with_name("check_daw_tempo_capture.py")
    for case, contract in expected["cases"].items():
        folder = root / case
        command = [sys.executable, str(verifier), "verify", str(folder), "--diagnostics-json"]
        if contract.get("saveTrace"):
            command.extend(("--save-trace", str(folder / "save-trace.json")))
        if contract.get("reviewProof"):
            command.extend(("--review-proof", str(folder / "review-proof.json")))
        completed = subprocess.run(command, capture_output=True)
        diagnostic = None
        problems = []
        if completed.returncode != contract["exitStatus"]:
            problems.append(f"expected exit status {contract['exitStatus']}, observed {completed.returncode}")
        if completed.stdout:
            problems.append("expected no stdout")
        try:
            diagnostic = json.loads(completed.stderr)
        except (UnicodeDecodeError, json.JSONDecodeError):
            problems.append("expected one JSON diagnostic on stderr")
        else:
            if not matches_fields(diagnostic, contract["diagnostic"]):
                problems.append("diagnostic fields differ from expectations")
        result = {"passed": not problems, "exitStatus": completed.returncode}
        if isinstance(diagnostic, dict):
            result["code"] = diagnostic.get("code")
        if problems:
            result.update(problems=problems, expected=contract["diagnostic"], observed=diagnostic)
        results[case] = result
    return {"fixtureKind": expected["kind"], "fixtureVersion": expected["version"],
            "sampleRateHz": expected["sampleRateHz"], "passed": all(result["passed"] for result in results.values()),
            "cases": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Directory for the six diagnostic cases.")
    parser.add_argument("--sample-rate", type=int, choices=PROFILES, help="Sample rate when exporting a fixture (default: 12000).")
    parser.add_argument("--check", action="store_true", help="Check an exported fixture and print a JSON report.")
    args = parser.parse_args()
    try:
        if args.check:
            if args.sample_rate is not None:
                parser.error("--sample-rate is for export; --check reads the exported sample rate.")
            report = check_fixture(args.output)
            print(json.dumps(report, indent=2))
            if not report["passed"]:
                parser.exit(1)
            return
        count = export_fixture(args.output, args.sample_rate or RATE)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(f"Exported {count} diagnostic cases to {args.output}")


if __name__ == "__main__":
    main()
