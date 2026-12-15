# SPDX-License-Identifier: MIT
"""Replay an embedded OSTFP edit, Undo, Redo and a competing native history branch."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re
from shutil import copyfile

from check import read_artifact, read_wire, sha256
from check_native_velocity_edit import projected_notes, snapshot
from check_ostfp_reference import open_reference_package, select_package_reference
from prepare_discovered_velocity import compare_portable_candidate
from replay_native_save_export import retained_file
from verify_archive_edit_apply import verify_apply


SCOPE = "native-embedded-ostfp-undo-redo-and-branch"
PHASES = ("before", "applied", "reopened-applied", "undone", "reopened-undone", "redone", "reopened-redone",
          "branched", "reopened-branched")
PROJECT_PHASES = ("before", "applied", "undone", "redone", "branched")
HISTORY_PHASES = ("before", "applied", "undone", "redone", "before-branch", "after-branch")
FILES = (
    "source.ostfp", "candidate.ostfp", "origin.json", "selection.json", "proposal.json",
    "preview.ostf", "apply-binding.json", "apply-result.json", "profile.json", "host-features.json",
    *(f"{phase}.bin" for phase in PROJECT_PHASES),
    *(f"{phase}.{suffix}" for phase in PHASES for suffix in ("ostfp", "csv")),
)


def verify_history(raw):
    rows = [line.split("\t") for line in raw.decode("utf-8").splitlines()]
    if any(len(row) != 3 for row in rows) or [row[0] for row in rows] != list(HISTORY_PHASES):
        raise ValueError("Expected all six ordered native Undo and Redo observations.")
    heads = {phase: (undo, redo) for phase, undo, redo in rows}
    original, original_redo = heads["before"]
    applied, applied_redo = heads["applied"]
    branch, branch_redo = heads["after-branch"]
    if (not applied or not branch or applied == original or branch in (original, applied)
            or original_redo or applied_redo or branch_redo
            or heads["undone"] != (original, applied) or heads["redone"] != (applied, "")
            or heads["before-branch"] != heads["undone"]):
        raise ValueError("The Undo and Redo heads do not show one edit and an invalidated Redo branch.")
    return {phase: {"undo": undo or None, "redo": redo or None} for phase, (undo, redo) in heads.items()}


def verify_history_stacks(raw):
    history = read_wire(raw)
    if (not isinstance(history, dict) or set(history) != {"version", "observations"}
            or type(history["version"]) is not int or history["version"] != 1):
        raise ValueError("Expected a version 1 native Undo stack observation.")
    observed = history["observations"]
    if not isinstance(observed, dict) or set(observed) != set(HISTORY_PHASES):
        raise ValueError("Expected all six native Undo stack observations.")
    for row in observed.values():
        if (not isinstance(row, dict) or set(row) != {"undo", "canRedo"}
                or type(row["canRedo"]) is not bool or not isinstance(row["undo"], list)
                or any(not isinstance(label, str) or not label.strip() for label in row["undo"])):
            raise ValueError("Expected the observed Undo labels and Redo availability.")
    original, applied, undone, redone, before_branch, after_branch = (observed[phase] for phase in HISTORY_PHASES)
    base = original["undo"]
    edit, branch = applied["undo"], after_branch["undo"]
    if (len(edit) != len(base) + 1 or edit[:-1] != base
            or len(branch) != len(base) + 1 or branch[:-1] != base or branch[-1] == edit[-1]
            or undone != {"undo": base, "canRedo": True} or before_branch != undone
            or redone != applied or any(row["canRedo"] for row in (original, applied, after_branch))):
        raise ValueError("The Undo stacks do not show one edit and an invalidated Redo branch.")
    return {phase: observed[phase] for phase in HISTORY_PHASES}


def replay(directory):
    histories = [name for name in ("history.tsv", "history.json") if (directory / name).exists()]
    if len(histories) != 1:
        raise ValueError("Expected exactly one native history observation file.")
    history_name, = histories
    files = {name: retained_file(directory, name) for name in (*FILES, history_name)}

    def read(name):
        return read_artifact(files[name])

    origin = read_wire(read("origin.json"))
    labels = ("instanceId", "hostBuild", "os", "architecture", "hostExecutableSha256")
    if (not isinstance(origin, dict) or type(origin.get("version")) is not int or origin["version"] != 1
            or set(origin) != {"version", "projectSha256", *labels}
            or any(not isinstance(origin[key], str) or not origin[key].strip() for key in labels)
            or not re.fullmatch(r"[0-9a-f]{64}", origin["hostExecutableSha256"])):
        raise ValueError("Expected recorded host identities and native project hashes.")
    saved = {phase: read(f"{phase}.bin") for phase in PROJECT_PHASES}
    if not all(saved.values()):
        raise ValueError("Expected nonempty native project snapshots.")
    identities = {phase: sha256(data) for phase, data in saved.items()}
    if identities != origin["projectSha256"]:
        raise ValueError("The saved native project bytes differ from the recorded identities.")
    if any(identities[phase] == identities["before"] for phase in ("applied", "redone", "branched")):
        raise ValueError("The edited and branched observations need changed native project bytes.")

    source, candidate = read("source.ostfp"), read("candidate.ostfp")
    instance = origin["instanceId"]
    _, score, before_binding = select_package_reference(source, instance)
    selection, preview = read_wire(read("selection.json")), read("preview.ostf")
    after_binding = compare_portable_candidate(source, candidate, instance, before_binding, selection,
                                                read("proposal.json"), preview)
    binding = read_wire(read("apply-binding.json"))
    expected_preflight = {"status": "eligible", "mode": "embedded-project", "source": before_binding,
                          "candidate": after_binding}
    if binding["preflight"] != expected_preflight:
        raise ValueError("The Apply binding must name the exact embedded source and candidate.")
    applied = verify_apply(binding, "embedded-project", read_wire(read("host-features.json")),
                           binding["nativeProjectId"], binding["nativeRevision"], read("before.csv"),
                           source, candidate, profile=read("profile.json"))
    if applied["status"] != "eligible" or applied != read_wire(read("apply-result.json")):
        raise ValueError("The embedded Apply result differs from the replayed identity and capability checks.")
    before, after = projected_notes(score, selection), projected_notes(preview, selection)
    if before == after:
        raise ValueError("Expected an observable native note edit.")
    take, _ = snapshot(files["before.csv"], len(before))
    observations = {}
    for phase in PHASES:
        changed = phase in ("applied", "reopened-applied", "redone", "reopened-redone")
        archive, notes = (candidate, after) if changed else (source, before)
        if read(f"{phase}.ostfp") != archive or snapshot(files[f"{phase}.csv"], len(notes)) != (take, notes):
            raise ValueError(f"{phase}: the embedded archive and native notes do not match the expected state.")
        native_phase = phase.removeprefix("reopened-")
        observations[phase] = {"archiveSha256": sha256(archive), "nativeVelocities": [row[4] for row in notes],
                               "nativeProjectSha256": identities[native_phase]}
        if selection["operation"] == "split-notes":
            observations[phase]["nativeNotes"] = notes
    history_checker = verify_history if history_name == "history.tsv" else verify_history_stacks
    return {"status": "evidence-matched", "scope": SCOPE, "recordedOrigin": origin,
            "nativeTake": take, "apply": applied, "observations": observations,
            "observedHistory": history_checker(read(history_name))}, files


def compare_peers(primary, peer):
    """Compare two complete recorded histories for one edit and two native containers."""
    left, left_files = replay(primary)
    right, right_files = replay(peer)
    first, second = (entry["recordedOrigin"] for entry in (left, right))
    if first["hostExecutableSha256"] == second["hostExecutableSha256"]:
        raise ValueError("The captures record the same host executable.")
    if first["projectSha256"]["applied"] == second["projectSha256"]["applied"]:
        raise ValueError("The captures reuse the same applied native project bytes.")
    if first["instanceId"] != second["instanceId"]:
        raise ValueError("The captures name different Tool instances.")
    source = read_artifact(left_files["source.ostfp"])
    if source != read_artifact(right_files["source.ostfp"]):
        raise ValueError("The source OSTFP bytes differ between hosts.")

    left_selection, right_selection = (read_wire(read_artifact(files["selection.json"]))
                                       for files in (left_files, right_files))
    fields = ("operation", "mode", "target", "noteIds", "startTick", "endTick")
    if any(left_selection[field] != right_selection[field] for field in fields):
        raise ValueError("The saved Tool selections differ between hosts.")
    proposals = [read_wire(read_artifact(files["proposal.json"])) for files in (left_files, right_files)]
    if proposals[0] != proposals[1]:
        raise ValueError("The saved Tool proposals differ between hosts.")

    candidates = [read_artifact(files["candidate.ostfp"]) for files in (left_files, right_files)]
    (left_project, left_manifest), (right_project, right_manifest) = map(open_reference_package, candidates)
    if left_manifest != right_manifest or set(left_project.member_paths) != set(right_project.member_paths):
        raise ValueError("The candidate OSTFP Manifests or member inventories differ between hosts.")
    for path in left_project.member_paths:
        if path == "manifest.json":
            continue
        if left_project.read_member(path).copy_bytes() != right_project.read_member(path).copy_bytes():
            raise ValueError(f"The candidate OSTFP member differs between hosts: {path}")

    native_notes = {}
    for phase in PHASES:
        _, notes = snapshot(left_files[f"{phase}.csv"], len(left["observations"][phase]["nativeVelocities"]))
        _, peer_notes = snapshot(right_files[f"{phase}.csv"], len(right["observations"][phase]["nativeVelocities"]))
        if notes != peer_notes:
            raise ValueError(f"{phase}: the native note observations differ between hosts.")
        native_notes[phase] = notes
    return {"status": "evidence-matched", "scope": "same-embedded-ostfp-note-edit-and-native-history",
            "originScope": "recorded-distinct-host-executables", "operation": left_selection["operation"],
            "sourcePackageSha256": sha256(source), "candidateZipBytesMatch": candidates[0] == candidates[1],
            "nativeNotes": native_notes, "observations": [left, right]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--retain", type=Path, help="Copy the verified input evidence to a new directory")
    mode.add_argument("--peer", type=Path, help="Compare two recorded embedded-project histories")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    try:
        if args.peer:
            report = compare_peers(args.evidence, args.peer)
        else:
            report, files = replay(args.evidence)
            if args.retain:
                args.retain.mkdir()
                for name, path in files.items():
                    copyfile(path, args.retain / name)
                report, _ = replay(args.retain)
    except (AssertionError, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay the embedded archive history: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
