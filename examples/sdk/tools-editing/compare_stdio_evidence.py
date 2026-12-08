"""Compare the musical and wire results of two retained Editing Profile runs."""

import argparse
import json
from pathlib import Path
import re
from zipfile import BadZipFile

from check import (
    case_directory, case_files, load_fixture_inputs, read_artifact, read_wire, same_wire_value,
    split_id, verify_evidence, verify_saved,
)


def _load_capture(directory, fixture, *, source_commit, script):
    report_path = directory.resolve(strict=True) / "report.json"
    root = report_path.with_name("exports")
    report = json.loads(read_artifact(report_path))
    if report["transport"] != "stdio":
        raise ValueError("Both captures must use standard I/O.")
    verify_evidence(report_path, root, *fixture, source_commit=source_commit, tool_script=script)
    return report, root


def _score(path, original, core, *, split):
    score = read_wire(verify_saved(read_artifact(path), original, path.suffix, bounded=True))
    if split:
        # The host allocates a fresh ID; compare its location and note data independently of its spelling.
        candidate = split_id(score, core)
        note = next(note for note in score["tracks"][0]["clips"][1]["notes"] if note["id"] == candidate)
        note["id"] = ""
    return score


def _case_key(row):
    return row["format"], row["operation"], row["case"]


def compare_captures(left, right, *, source_commit=None, left_script=None, right_script=None):
    fixture = load_fixture_inputs()
    core, _, _ = fixture
    left_report, left_root = _load_capture(left, fixture, source_commit=source_commit, script=left_script)
    right_report, right_root = _load_capture(right, fixture, source_commit=source_commit, script=right_script)
    if [_case_key(row) for row in left_report["cases"]] != [_case_key(row) for row in right_report["cases"]]:
        raise ValueError("The two captures must contain the same ordered test cases.")
    messages = scores = outcomes = 0
    for first, second in zip(left_report["cases"], right_report["cases"], strict=True):
        extension, operation, mode = _case_key(first)
        if len(first["outcomes"]) != len(second["outcomes"]):
            raise ValueError("The two captures must include the same host roles.")
        source_name = "original" + extension
        left_source = read_artifact(left_root / source_name)
        right_source = read_artifact(right_root / source_name)
        wire_files, project_outputs = case_files(extension, mode)
        for a, b in zip(first["outcomes"], second["outcomes"], strict=True):
            fields = ("host", "status", "diagnostic", "undoDepth", "previewUndoDepth")
            detail = f"{extension} {operation} {mode} {a['host']}"
            if any(not same_wire_value(a.get(field), b.get(field)) for field in fields):
                raise ValueError(f"{detail}: host outcome or Undo differs.")
            a_dir = case_directory(left_root, a["host"], extension, operation, mode)
            b_dir = case_directory(right_root, b["host"], extension, operation, mode)
            for name in wire_files:
                if not same_wire_value(read_wire(read_artifact(a_dir / name)), read_wire(read_artifact(b_dir / name))):
                    raise ValueError(f"{detail}: {name} differs.")
                messages += 1
            for name in ("work" + extension, *project_outputs):
                split = operation == "split-notes" and name.startswith(("preview.", "saved.", "reopened."))
                a_score = _score(a_dir / name, left_source, core, split=split)
                b_score = _score(b_dir / name, right_source, core, split=split)
                if not same_wire_value(a_score, b_score):
                    raise ValueError(f"{detail}: the score in {name} differs.")
                scores += 1
            outcomes += 1
    return {"cases": len(left_report["cases"]), "hostOutcomes": outcomes, "wireMessages": messages, "scores": scores}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=Path)
    parser.add_argument("right", type=Path)
    parser.add_argument("--source-commit", help="Require the same Git commit and checker for both captures")
    parser.add_argument("--left-tool-script", type=Path, help="External Tool used for the first capture")
    parser.add_argument("--right-tool-script", type=Path, help="External Tool used for the second capture")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run the comparison without Python optimization.")
    if args.source_commit is not None and not re.fullmatch("[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
    try:
        report = compare_captures(args.left, args.right, source_commit=args.source_commit,
                                  left_script=args.left_tool_script, right_script=args.right_tool_script)
    except (AssertionError, BadZipFile, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error or 'The retained Editing Profile evidence failed verification.'}\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
