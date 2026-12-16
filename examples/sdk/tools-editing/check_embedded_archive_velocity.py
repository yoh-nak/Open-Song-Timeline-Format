# SPDX-License-Identifier: MIT
"""Verify a host capture of note velocity and a project-embedded OSTFP."""

from argparse import ArgumentParser
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from check import read_artifact, read_wire, sha256
from check_native_velocity_edit import projected_notes, snapshot
from check_ostfp_reference import select_package_reference
from prepare_discovered_velocity import compare_portable_candidate


def export_archive(destination, payload):
    """Publish verified bytes without replacing an existing artifact."""
    with TemporaryDirectory(prefix=".ostf-output-", dir=destination.parent) as directory:
        staged = Path(directory) / "archive.ostfp"
        staged.write_bytes(payload)
        if os.name == "nt":
            # Windows rename refuses an existing destination on the same volume.
            os.rename(staged, destination)
        else:
            os.link(staged, destination)


def verify(capture, handoff, source, instance_id, candidate, competing, *, export_reopened=None):
    original = read_artifact(source)
    _, original_score, binding = select_package_reference(original, instance_id)
    edited = read_artifact(candidate)
    selection = read_wire(read_artifact(handoff / "tool-preview" / "selection.json"))
    preview = read_artifact(handoff / "preview.ostf")
    expected_binding = compare_portable_candidate(
        original, edited, instance_id, binding, selection, read_artifact(handoff / "proposal.json"), preview,
    )
    if expected_binding["packageSha256"] == binding["packageSha256"]:
        raise ValueError("Expected a changed portable candidate.")
    competing_archive = read_artifact(competing)
    _, competing_score, competing_binding = select_package_reference(competing_archive, instance_id)
    if any(competing_binding[key] != binding[key] for key in ("projectId", "memberPath", "memberSha256")):
        raise ValueError("Expected a competing archive with the same project and Tool reference.")

    before = projected_notes(original_score, selection)
    after = projected_notes(preview, selection)
    if before == after or projected_notes(competing_score, selection) in (before, after):
        raise ValueError("Expected distinct note states for source, candidate and competitor.")
    take, _ = snapshot(capture / "before.csv")
    expected = {
        "before": (original, before),
        "applied": (edited, after),
        "reopened-applied": (edited, after),
        "undone": (original, before),
        "reopened-undone": (original, before),
        "stale": (competing_archive, before),
    }
    observations = {}
    for phase, (archive, notes) in expected.items():
        actual_archive = read_artifact(capture / f"{phase}.ostfp")
        if actual_archive != archive:
            raise ValueError(f"{phase}: embedded OSTFP bytes differ from the expected archive.")
        if snapshot(capture / f"{phase}.csv") != (take, notes):
            raise ValueError(f"{phase}: native take or notes differ from the expected state.")
        observations[phase] = {"archiveSha256": sha256(archive), "nativeVelocities": [row[4] for row in notes]}
    report = {"scope": "embedded-ostfp-and-native-note-capture", "instanceId": instance_id,
              "nativeTake": take, "observations": observations}
    if export_reopened is not None:
        # The checked reopened archive is byte-identical to the pinned candidate.
        export_archive(export_reopened, edited)
        report["exportedArchiveSha256"] = sha256(edited)
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("capture", "handoff", "source", "candidate", "competing"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--instance-id", required=True)
    parser.add_argument("--export-reopened", type=Path, help="Publish the verified reopened archive to a new path")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    try:
        report = verify(args.capture, args.handoff, args.source, args.instance_id, args.candidate,
                        args.competing, export_reopened=args.export_reopened)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
