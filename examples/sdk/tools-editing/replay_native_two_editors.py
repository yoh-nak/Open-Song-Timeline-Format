# SPDX-License-Identifier: MIT
"""Retain the portable artifacts and audited native observations for two editors."""

from argparse import ArgumentParser
import json
from pathlib import Path
from re import fullmatch
from tempfile import TemporaryDirectory

from adapter_evidence import file_fingerprints
from check_project_sync import equal_observation, load_evidence_json, require, sha256
from native_project_two_editors import verify


ORIGIN = "native-origin.json"
FORMAT = "OSTF-Native-Two-Editors-Origin-1"
INPUTS = (
    "conflict.json", "two-editors.json", "editor-client.json", "native-observations.json",
    "competing.ostfp", "undone.ostfp", "redone.ostfp", "reopened.ostfp",
    *(f"{stage}/vst3-{part}.json" for stage in ("preview", "refresh") for part in ("descriptor", "request", "proposal")),
)


def read_member(directory, name):
    path = directory / name
    require(path.is_file() and path.resolve(strict=True) == path, f"Expected an ordinary evidence file for {name}.")
    limit = 1_000_000 if path.suffix == ".ostfp" else 65_536
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    require(len(data) <= limit, f"{name}: native editor evidence exceeds its size limit.")
    return data


def check_native_log(data, conflict):
    rows = load_evidence_json(data, "native observations")
    require(isinstance(rows, list) and 10 <= len(rows) <= 128, "Invalid native observation count.")
    steps = iter((
        ("seed", "ok", "open"), ("compete", "ok", "competing"), ("save", "ok", "competing"),
        ("commit", "stale", "competing"), ("commit", "ok", "refreshed"), ("undo", "ok", "undo"),
        ("save", "ok", "undo"), ("redo", "ok", "redo"), ("save", "ok", "redo"),
    ))
    state = "open"
    first_pid = rows[0]["processId"]
    second_pid = None
    sequence = 0
    history = {}
    for row in rows:
        pid = row["processId"]
        require(type(pid) is int and pid > 0 and type(row["nativeRevision"]) is int,
                "Native observations require integer process and revision values.")
        if pid != first_pid and second_pid is None:
            require(state == "redo" and row["operation"] == "read", "Unexpected native project reopen.")
            second_pid, sequence, state = pid, 0, "reopen"
        require(pid == (first_pid if second_pid is None else second_pid), "Unexpected native process change.")
        operation, status = row["operation"], row["status"]
        if operation == "read":
            require(status == "ok", "A native read did not succeed.")
        else:
            step = next(steps, None)
            require(second_pid is None and step is not None and (operation, status) == step[:2],
                    "Native edit, refusal or history sequence differs.")
            state = step[2]
        expected = conflict[state]
        sequence += 1
        require(row["request"] == f"{expected['instance']}-{sequence}" and
                str(row["nativeRevision"]) == expected["revision"] and
                row["archiveSha256"] == expected["sha256"] and equal_observation(row["notes"], expected["notes"]),
                f"{state}: the native observation differs from the checked project.")
        heads = [row["undo"], row["redo"]]
        require(all(isinstance(head, str) for head in heads), f"{state}: invalid native history heads.")
        require(history.setdefault(state, heads) == heads, f"{state}: the native history changed within a checkpoint.")
    require(second_pid is not None and next(steps, None) is None, "Native saves or fresh-process reopen are missing.")
    require(history["competing"] == conflict["stale"]["historyBefore"] == conflict["stale"]["historyAfter"],
            "The native refusal does not preserve the Undo and Redo heads.")
    competing, refreshed = history["competing"][0], history["refreshed"][0]
    require(bool(competing) and bool(refreshed) and competing != refreshed and
            history["refreshed"] == history["redo"] == [refreshed, ""] and
            history["undo"] == [competing, refreshed] and history["reopen"] == ["", ""],
            "The native Undo, Redo or reopened history differs.")
    return len(rows)


def replay(directory, *, retain=None, host=None, host_build=None):
    # Verify the same bounded bytes that will be retained, including nested wire inputs.
    inputs = {name: read_member(directory, name) for name in INPUTS}
    fingerprints = {name: sha256(data) for name, data in inputs.items()}
    if host is None:
        origin_bytes = read_member(directory, ORIGIN)
        origin = load_evidence_json(origin_bytes, ORIGIN)
        require(origin["format"] == FORMAT and origin["inputs"] == fingerprints,
                "The recorded origin differs from the two-editor artifacts.")
    else:
        origin = {"format": FORMAT, "hostBuild": host_build,
                  **file_fingerprints(hostExecutableSha256=host), "inputs": fingerprints}
        origin_bytes = (json.dumps(origin, indent=2) + "\n").encode()
    require(isinstance(origin["hostBuild"], str) and bool(origin["hostBuild"].strip()) and
            fullmatch(r"[0-9a-f]{64}", origin["hostExecutableSha256"]) is not None, "Invalid recorded host identity.")
    with TemporaryDirectory(prefix="ostf-native-two-editors-") as folder:
        staged = Path(folder)
        for name, content in inputs.items():
            path = staged / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        report = verify(staged)
    conflict = load_evidence_json(inputs["conflict.json"], "conflict.json")
    observations = check_native_log(inputs["native-observations.json"], conflict)
    messages = load_evidence_json(inputs["editor-client.json"], "editor-client.json")
    if retain is not None:
        retain.mkdir()
        for name, content in {**inputs, ORIGIN: origin_bytes}.items():
            path = retain / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    return {"evidenceScope": "recorded-two-editor-arbitration-and-native-history",
            "recordedHostBuild": origin["hostBuild"], "recordedHostExecutableSha256": origin["hostExecutableSha256"],
            "capturedSdkVersion": conflict["sdkVersion"], "events": len(report["events"]), "editorMessages": len(messages),
            "nativeObservations": observations, "originSha256": sha256(origin_bytes)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path, help="Write only the verified evidence and its origin to a new directory")
    parser.add_argument("--host-evidence", type=Path, help="Hash the original native host executable without copying it")
    parser.add_argument("--host-build", help="Recorded host build, OS and architecture")
    args = parser.parse_args()
    if (args.host_evidence is None) != (args.host_build is None) or (args.host_evidence and not args.retain):
        parser.error("Original host evidence requires --host-build and --retain.")
    try:
        summary = replay(args.directory.resolve(strict=True), retain=args.retain,
                         host=args.host_evidence, host_build=args.host_build)
        print(json.dumps(summary, ensure_ascii=True))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay two-editor evidence: {error}\n")


if __name__ == "__main__":
    main()
