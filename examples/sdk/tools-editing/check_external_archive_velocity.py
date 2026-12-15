# SPDX-License-Identifier: MIT
"""Match a standalone OSTFP candidate to a separately saved native edit."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re
import sys

from check import read_artifact, read_wire, sha256
from check_embedded_archive_velocity import export_archive
from check_native_velocity_edit import parse_snapshot, projected_notes, snapshot
from check_ostfp_reference import select_package_reference
from check_sidechain_daw_wave import host_artifact_identity
from prepare_discovered_velocity import compare_portable_candidate


class NativeSaveMismatch(ValueError):
    def __init__(self, target, pointer, cause):
        super().__init__(cause)
        self.diagnostic = {"code": "SDK.STALE_ARTIFACT", "targetId": target, "pointer": pointer, "cause": cause}


def native_save_receipt(report, native_project, reopened_notes):
    return {"version": 1, "scope": "host-supplied-native-save",
            "nativeTake": report["nativeTake"],
            "sourcePackageSha256": report["source"]["packageSha256"],
            "candidatePackageSha256": report["candidate"]["packageSha256"],
            "nativeProjectSha256": host_artifact_identity(native_project)["sha256"],
            "reopenedNotesSha256": sha256(reopened_notes)}


def check_native_save(report, receipt, current_project, current_notes, reopened_notes):
    instance = report["source"]["instanceId"]
    if not isinstance(receipt, dict) or type(receipt.get("version")) is not int or receipt["version"] != 1:
        raise ValueError("Expected a version 1 native save receipt.")
    digest = receipt.get("nativeProjectSha256")
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ValueError("Expected a SHA-256 native project identity.")
    actual = native_save_receipt(report, current_project, reopened_notes)
    if {**receipt, "nativeProjectSha256": actual["nativeProjectSha256"]} != actual:
        raise NativeSaveMismatch(instance, "/nativeSaveReceipt",
                                 "The native save receipt names a different export or reopen observation.")
    if snapshot(current_notes) != parse_snapshot(reopened_notes):
        raise NativeSaveMismatch(instance, "/nativeSave/notes",
                                 "The observed native notes differ from the verified reopened candidate.")
    if digest != actual["nativeProjectSha256"]:
        raise NativeSaveMismatch(instance, "/nativeSave/projectSha256",
                                 "The current saved native project differs from the recorded save.")
    return {"status": "matched-native-save", **actual}


def verify(capture, source, candidate, instance, *, export_reopened=None, archive_preflight=None,
           record_native_save=None, current_native_save=None):
    original = read_artifact(source)
    edited = read_artifact(candidate)
    _, original_score, source_binding = select_package_reference(original, instance)
    preview = capture / "preview"
    preview_score = read_artifact(preview / "preview.ostf")
    if read_artifact(preview / "preview-working.ostf") != original_score:
        raise ValueError("The Tool preview was captured against a different source Score.")
    selection = read_wire(read_artifact(capture / "selection.json"))
    proposal = read_artifact(preview / "proposal.json")
    candidate_binding = compare_portable_candidate(
        original, edited, instance, source_binding, selection, proposal, preview_score,
    )
    if archive_preflight is not None and archive_preflight != {
        "mode": "standalone-export", "status": "eligible", "source": source_binding, "candidate": candidate_binding,
    }:
        raise ValueError("The preflight must select standalone export for the exact source and candidate.")
    receipt = read_wire(read_artifact(capture / "receipt.json"))
    if not isinstance(receipt, dict) or receipt.get("source") != source_binding or receipt.get("staged") != candidate_binding:
        raise ValueError("The host receipt names a different source or candidate archive.")
    history = receipt.get("before")
    applied = receipt.get("applied")
    if not isinstance(history, list) or not isinstance(applied, list) or len(applied) != len(history) + 1 or (
        applied[:-1] != history or receipt.get("undone") != history
    ):
        raise ValueError("Expected exactly one native Undo entry and the original history after Undo.")

    before = projected_notes(original_score, selection)
    after = projected_notes(preview_score, selection)
    if before == after:
        raise ValueError("Expected a native velocity change.")
    take, _ = snapshot(capture / "before.csv")
    velocities = {}
    for name, expected in (
        ("before", before), ("preview-native", before), ("applied", after), ("reopened-applied", after),
        ("undone", before), ("reopened-undone", before),
    ):
        if snapshot(capture / f"{name}.csv") != (take, expected):
            raise ValueError(f"{name}: native take or notes differ from the proposal evidence.")
        velocities[name] = [row[4] for row in expected]
    report = {"scope": "native-note-undo-and-separate-ostfp", "source": source_binding,
              "candidate": candidate_binding, "nativeTake": take, "velocities": velocities}
    if "historyScope" in receipt:
        if (receipt["historyScope"] != "observed-native-undo-head-and-redo"
                or len(history) > 1 or receipt.get("redoTop") != applied[-1]):
            raise ValueError("Expected matching observed native Undo and Redo heads.")
        report["nativeUndoEvidence"] = receipt["historyScope"]
    if record_native_save is not None or current_native_save is not None:
        reopened = read_artifact(capture / "reopened-applied.csv")
        if parse_snapshot(reopened) != (take, after):
            raise ValueError("The reopened notes changed during verification.")
        if record_native_save is not None:
            report["nativeSave"] = native_save_receipt(report, record_native_save, reopened)
        else:
            receipt_file, native_project, notes = current_native_save
            report["nativeSave"] = check_native_save(
                report, read_wire(read_artifact(receipt_file)), native_project, notes, reopened,
            )
    if export_reopened is not None:
        if sha256(read_artifact(source)) != source_binding["packageSha256"]:
            raise ValueError("The source archive changed during verification.")
        export_archive(export_reopened, edited)
        report["published"] = candidate_binding["packageSha256"]
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("capture", "source", "candidate"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--instance-id", required=True)
    parser.add_argument("--archive-preflight", type=Path, help="Require a standalone-export preflight for these exact bytes")
    parser.add_argument("--export-reopened", type=Path, help="Publish the verified standalone candidate to a new path")
    save = parser.add_mutually_exclusive_group()
    save.add_argument("--record-native-save", type=Path,
                      help="Record the host-supplied native project bytes used for the reopen observation")
    save.add_argument("--require-native-save", nargs=3, type=Path, metavar=("RECEIPT", "PROJECT", "NOTES"),
                      help="Check the saved project and a current native note observation against the receipt")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    if args.record_native_save is not None and args.export_reopened is not None:
        parser.error("Record the native save separately before requiring it during export.")
    try:
        recorded = read_wire(read_artifact(args.archive_preflight)) if args.archive_preflight else None
        if args.archive_preflight and not isinstance(recorded, dict):
            raise ValueError("Expected a recorded archive preflight object.")
        report = verify(args.capture, args.source, args.candidate, args.instance_id,
                        export_reopened=args.export_reopened, archive_preflight=recorded,
                        record_native_save=args.record_native_save, current_native_save=args.require_native_save)
    except NativeSaveMismatch as error:
        print(json.dumps({"status": "refused", "diagnostic": error.diagnostic}), file=sys.stderr)
        return 1
    except (AssertionError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report["nativeSave"] if args.record_native_save is not None else report, indent=2))


if __name__ == "__main__":
    raise SystemExit(main())
