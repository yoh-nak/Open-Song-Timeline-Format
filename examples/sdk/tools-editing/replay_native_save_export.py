# SPDX-License-Identifier: MIT
"""Replay a recorded standalone OSTFP export and its native-save controls."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re
from shutil import copyfile

from check import read_artifact, read_wire, sha256
from check_external_archive_velocity import NativeSaveMismatch, verify


PHASES = ("before", "preview-native", "applied", "reopened-applied", "undone", "reopened-undone")
REFUSALS = {"notes-changed": "/nativeSave/notes", "project-changed": "/nativeSave/projectSha256"}
FILES = (
    "source.ostfp", "candidate.ostfp", "exported.ostfp", "preflight.json", "native-save.json", "origin.json",
    "capture/selection.json", "capture/receipt.json", "capture/preview/proposal.json",
    "capture/preview/preview-working.ostf", "capture/preview/preview.ostf",
    *(f"capture/{phase}.csv" for phase in PHASES),
    *(f"{phase}/{name}" for phase in ("accepted", *REFUSALS) for name in ("project.bin", "notes.csv")),
    *(f"{phase}/refusal.json" for phase in REFUSALS),
)


def retained_file(directory, name):
    path = directory / name
    if path.resolve(strict=True) != path.absolute() or not path.is_file():
        raise ValueError(f"Expected an ordinary evidence file for {name}.")
    return path


def replay(directory):
    files = {name: retained_file(directory, name) for name in FILES}
    origin = read_wire(read_artifact(files["origin.json"]))
    labels = ("instanceId", "hostBuild", "os", "architecture", "hostExecutableSha256")
    if (not isinstance(origin, dict) or set(origin) != {"version", *labels}
            or type(origin["version"]) is not int or origin["version"] != 1
            or any(not isinstance(origin[key], str) or not origin[key].strip() or len(origin[key]) > 256 for key in labels)
            or not re.fullmatch(r"[0-9a-f]{64}", origin["hostExecutableSha256"])):
        raise ValueError("Expected recorded independent-host source identities.")
    preflight = read_wire(read_artifact(files["preflight.json"]))
    if not isinstance(preflight, dict) or preflight.get("mode") != "standalone-export":
        raise ValueError("Expected a standalone export preflight.")
    selection = read_wire(read_artifact(files["capture/selection.json"]))
    if not isinstance(selection, dict) or set(selection) != {"operation", "mode", "target", "noteIds", "startTick", "endTick"}:
        raise ValueError("Retain the edit selection fields only.")

    def check(phase):
        return verify(directory / "capture", files["source.ostfp"], files["candidate.ostfp"], origin["instanceId"],
                      archive_preflight=preflight, current_native_save=(
                          files["native-save.json"], files[f"{phase}/project.bin"], files[f"{phase}/notes.csv"],
                      ))

    verified = check("accepted")
    exported = read_artifact(files["exported.ostfp"])
    digest = sha256(exported)
    if digest != verified["candidate"]["packageSha256"] or exported != read_artifact(files["candidate.ostfp"]):
        raise ValueError("The retained export differs from the candidate OSTFP bytes.")
    refusals = {}
    for phase, pointer in REFUSALS.items():
        negative_output = directory / phase / "exported.ostfp"
        if negative_output.exists() or negative_output.is_symlink():
            raise ValueError(f"{phase}: a refused capture has an export output.")
        try:
            check(phase)
        except NativeSaveMismatch as error:
            diagnostic = error.diagnostic
        else:
            raise ValueError(f"{phase}: expected stale native data to be refused.")
        expected = {"status": "refused", "diagnostic": diagnostic}
        saved = read_wire(read_artifact(files[f"{phase}/refusal.json"]))
        if diagnostic["pointer"] != pointer or saved != expected:
            raise ValueError(f"{phase}: the refusal differs from the replayed diagnostic.")
        refusals[phase] = diagnostic
    return {"status": "evidence-matched", "scope": verified["scope"],
            "recordedOrigin": origin, "originScope": "recorded-independent-host-identities",
            "replayed": verified, "exportedArchiveSha256": digest, "refusals": refusals}, files


def compare_peers(primary, peer):
    left, left_files = replay(primary)
    right, right_files = replay(peer)
    if left["recordedOrigin"]["hostExecutableSha256"] == right["recordedOrigin"]["hostExecutableSha256"]:
        raise ValueError("The captures record the same host executable.")
    if any(read_artifact(left_files[name]) != read_artifact(right_files[name])
           for name in ("source.ostfp", "candidate.ostfp", "exported.ostfp")):
        raise ValueError("The source, candidate or standalone export differs between hosts.")
    for name in ("capture/selection.json", "capture/preview/proposal.json"):
        if read_wire(read_artifact(left_files[name])) != read_wire(read_artifact(right_files[name])):
            raise ValueError(f"The saved Tool edit differs between hosts at {name}.")
    for field in ("source", "candidate", "velocities"):
        if left["replayed"][field] != right["replayed"][field]:
            raise ValueError(f"The two hosts disagree on {field}.")
    return {
        "status": "evidence-matched", "scope": "same-standalone-ostfp-and-native-note-undo",
        "sourcePackageSha256": left["replayed"]["source"]["packageSha256"],
        "exportedArchiveSha256": left["exportedArchiveSha256"],
        "velocities": left["replayed"]["velocities"],
        "observations": [
            {"recordedOrigin": entry["recordedOrigin"], "nativeSave": entry["replayed"]["nativeSave"],
             "nativeUndoEvidence": entry["replayed"].get("nativeUndoEvidence", "recorded-native-undo-lists"),
             "refusals": entry["refusals"]}
            for entry in (left, right)
        ],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--retain", type=Path, help="Copy only the verified files to a new directory")
    mode.add_argument("--peer", type=Path, help="Compare standalone exports from two recorded hosts")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    try:
        if args.peer:
            result = compare_peers(args.evidence, args.peer)
        else:
            result, files = replay(args.evidence)
            if args.retain:
                args.retain.mkdir()
                for name, source in files.items():
                    destination = args.retain / name
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    copyfile(source, destination)
                result, _ = replay(args.retain)
    except (AssertionError, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay the native export: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
