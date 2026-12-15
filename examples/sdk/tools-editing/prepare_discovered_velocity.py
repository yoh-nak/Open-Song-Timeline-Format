# SPDX-License-Identifier: MIT
"""Connect a native note selection to the separately installed framed Tool fixture."""

from argparse import ArgumentParser
import json
from pathlib import Path
import subprocess
import sys

from archive_edit_profile import assess
from check import HERE, fixture_selection, load_fixture_inputs, read_artifact, read_wire, sha256
from check_draft_startup_adapter import check_initialize_trace, check_shutdown_trace
from check_native_velocity_edit import parse_snapshot, projected_notes, snapshot, verify as verify_native
from check_ostfp_reference import open_reference_package, select_package_reference
from preflight_editing_profile import ARCHIVE_EDIT_MODES, preflight_archive_edit
from select_discovered_tool import validate_saved_reference
from stage_ostfp_reference_velocity import stage_reference_note_edit, stage_reference_velocity
from verify_archive_edit_apply import bind_preview


OPERATION = "edit-note-velocity"
ARTIFACTS = ("description.json", "request.json", "proposal.json", "preview.ostf", "preview-working.ostf")


def prepare(folder, local_config, selected_notes, project_reference=None, ostfp_reference=None, *,
            archive_edit_mode=None, native_project_id=None, native_revision=None, profile_offer=None,
            require_native_revision_guard=False):
    """Stage a proposal with the reference adapter, without committing a project edit."""
    config = read_wire(read_artifact(local_config))
    bound_apply = native_project_id is not None or native_revision is not None
    if require_native_revision_guard and (not bound_apply or archive_edit_mode != "embedded-project"):
        raise ValueError("The native revision guard requires a bound embedded-project preview.")
    if bound_apply:
        if archive_edit_mode is None:
            raise ValueError("Native Apply binding requires an archive edit mode.")
        if not all(isinstance(value, str) and value.strip() for value in (native_project_id, native_revision)):
            raise ValueError("Supply both the native project ID and revision.")
    archive_check = None
    profile_report = None
    if profile_offer is not None and archive_edit_mode is None:
        raise ValueError("An Implementation Profile offer requires an archive edit mode.")
    if archive_edit_mode is not None:
        if ostfp_reference is None or project_reference is not None:
            raise ValueError("An archive edit mode requires a project-bound OSTFP reference.")
        archive_check = preflight_archive_edit(
            archive_edit_mode, config.get("archiveEditFeatures", []), ostfp_reference[1],
            require_native_revision_guard=require_native_revision_guard,
        )
        if archive_check["status"] != "eligible":
            return {**archive_check, "toolLaunched": False}
    package = None
    if project_reference is None and ostfp_reference is None:
        reference = config["reference"]
        reference_bytes = None
    else:
        if "reference" in config:
            raise ValueError("Use the reopened project reference with a separate local discovery configuration.")
        if ostfp_reference:
            package_path, instance_id = ostfp_reference
            package = read_artifact(package_path)
            if profile_offer is not None:
                profile_path, offer_id = profile_offer
                profile_bytes = read_artifact(profile_path)
                profile_report = assess(profile_bytes, offer_id, archive_edit_mode, len(package),
                                        require_native_revision_guard=require_native_revision_guard)
                if profile_report["status"] == "refused":
                    return {**profile_report, "toolLaunched": False}
            reference, score, binding = select_package_reference(package, instance_id)
            reference_bytes = json.dumps(reference, ensure_ascii=False, allow_nan=False).encode("utf-8")
        else:
            reference_bytes = read_artifact(project_reference)
            reference = read_wire(reference_bytes)
        if isinstance(reference, dict) and reference.keys() & {"approval", "toolDiscovery", "interpreter", "entryPoint"}:
            raise ValueError("Local launch configuration does not belong in the project reference.")
    validate_saved_reference(reference)
    if archive_check is not None:
        source = score
    else:
        core, _, _ = load_fixture_inputs()
        source = score if package is not None else json.dumps(core, ensure_ascii=False).encode("utf-8")
        if package is not None and read_wire(source) != core:
            raise ValueError("The packaged Score does not match the fixture.")
    selection = fixture_selection(OPERATION, "preview", False)
    selected_at = read_artifact(selected_notes)
    _, observed_notes = parse_snapshot(selected_at)
    if observed_notes != projected_notes(source, selection):
        raise ValueError("The captured notes do not match the fixture selection.")
    if any((folder / name).exists() or (folder / name).is_symlink() for name in ("source.ostf", *ARTIFACTS)):
        raise FileExistsError("Use a capture directory without a previous proposal.")
    work = folder / "tool-preview"
    work.mkdir()
    preview = work / "output"
    preview.mkdir()
    working = work / "source.ostf"
    working.write_bytes(source)
    (work / "selected-notes.csv").write_bytes(selected_at)
    if reference_bytes is not None:
        (work / "project-reference.json").write_bytes(reference_bytes)
    if package is not None:
        (work / "ostfp-binding.json").write_text(json.dumps(binding, indent=2), encoding="utf-8")
    selection.update(
        recordDescription=True,
        toolDiscovery=config["toolDiscovery"],
        framedTool={"reference": reference, "approval": config.get("approval"),
                    "interpreter": sys.executable, "fixtureArgs": ["ack-propose", str(work / "tool-started")]},
    )
    case = work / "selection.json"
    case.write_text(json.dumps(selection, indent=2), encoding="utf-8")
    command = [sys.executable, "-B", str(HERE / "host-framed-adapter.py"), working, case, preview]
    result = read_wire(subprocess.check_output(command, timeout=35))
    (work / "result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    assert result["undoDepth"] == [0, 0, 0] and read_artifact(working) == source
    if package is not None:
        assert read_artifact(package_path) == package, "The OSTFP changed during Tool discovery."
    if result["status"] != "previewed":
        return result
    assert (work / "tool-started").is_file()
    assert read_artifact(selected_notes) == selected_at
    observation = {**result, "selectedNotesSha256": sha256(selected_at),
                   "initializeSha256": check_initialize_trace(work / "initialize.json", "ack-propose"),
                   "shutdownSha256": check_shutdown_trace(work / "shutdown.json", "ack-propose")}
    projected = projected_notes(read_artifact(preview / "preview.ostf"), selection)
    velocity = observed_notes[0][4] - 10
    if projected != [[*observed_notes[0][:4], velocity], observed_notes[1]]:
        raise ValueError("Unexpected velocity projection.")
    if archive_check is not None:
        staged = stage_reference_velocity(
            package, binding["packageSha256"], selection, read_artifact(preview / "proposal.json"), instance_id,
        )
        _, staged_score, candidate = select_package_reference(staged, instance_id)
        if staged_score != read_artifact(preview / "preview.ostf"):
            raise ValueError("The staged archive differs from the Tool preview.")
        if read_artifact(package_path) != package or read_artifact(selected_notes) != selected_at:
            raise ValueError("The archive or native note snapshot changed during staging.")
        if profile_report is not None:
            if read_artifact(profile_path) != profile_bytes:
                raise ValueError("The Implementation Profile changed during staging.")
            profile_report = assess(profile_bytes, offer_id, archive_edit_mode, max(len(package), len(staged)),
                                    require_native_revision_guard=require_native_revision_guard)
            if profile_report["status"] != "requires-live-check":
                return {**profile_report, "toolLaunched": True}
            (work / "archive-profile-assessment.json").write_text(json.dumps(profile_report, indent=2), encoding="utf-8")
            observation["archiveProfileAssessment"] = profile_report
        (work / "staged.ostfp").write_bytes(staged)
        report = {**archive_check, "source": binding, "candidate": candidate}
        (work / "archive-edit-preflight.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        observation["archiveEditPreflight"] = report
        if bound_apply:
            apply = bind_preview(report, native_project_id, native_revision, selected_at)
            if profile_report is not None:
                apply["profileSha256"] = profile_report["profileSha256"]
            (work / "archive-apply-binding.json").write_text(json.dumps(apply, indent=2), encoding="utf-8")
    (work / "velocity.txt").write_text(f"{velocity}\n", encoding="ascii")
    for path in (working, *(preview / name for name in ARTIFACTS)):
        with (folder / path.name).open("xb") as output:
            output.write(read_artifact(path))
    return observation


def verify_staged(folder):
    work = folder / "tool-preview"
    settings = read_wire(read_artifact(work / "selection.json"))
    result = read_wire(read_artifact(work / "result.json"))
    selected = result["discoverySelection"]
    framed = settings["framedTool"]
    assert selected["toolId"] == framed["reference"]["toolId"] == framed["approval"]["toolId"]
    assert selected["version"] == framed["approval"]["version"]
    assert 0 <= selected["rootRank"] < len(settings["toolDiscovery"]["roots"]) and selected["candidateCount"] >= 1
    assert result["status"] == "previewed" and result["undoDepth"] == [0, 0, 0]
    assert read_artifact(work / "tool-started") == b""
    assert read_artifact(work / "selected-notes.csv") == read_artifact(folder / "before-apply.csv")
    assert read_artifact(work / "source.ostf") == read_artifact(folder / "source.ostf")
    assert read_artifact(folder / "after-preview.csv") == read_artifact(folder / "before-apply.csv")
    for name in ARTIFACTS:
        assert read_artifact(work / "output" / name) == read_artifact(folder / name), name
    return {
        "toolDiscovery": selected, "approvedTool": framed["approval"],
        "initializeSha256": check_initialize_trace(work / "initialize.json", "ack-propose"),
        "shutdownSha256": check_shutdown_trace(work / "shutdown.json", "ack-propose"),
    }


def verify(folder, host_executable):
    report = {**verify_native(folder, host_executable), **verify_staged(folder)}
    history = read_wire(read_artifact(folder / "native-history.json"))
    original = history["before"]
    assert history["preview"] == original, "Preview changed native Undo history."
    assert len(history["applied"]) == len(original) + 1 and history["applied"][:-1] == original
    assert history["undone"] == original, "One Undo did not remove the applied edit."
    refusal = read_wire(read_artifact(folder / "changed-package" / "result.json"))
    assert refusal["status"] == "connection-failed" and refusal["diagnostic"] == "approval-required"
    assert refusal["undoDepth"] == [0, 0, 0] and history["approvalAfter"] == history["approvalBefore"]
    assert read_artifact(folder / "approval-before.csv") == read_artifact(folder / "approval-after.csv")
    assert snapshot(folder / "approval-before.csv") == (report["take"], projected_notes(
        read_artifact(folder / "source.ostf"), fixture_selection(OPERATION, "preview", False)))
    denied = folder / "changed-package" / "tool-preview"
    assert not any((denied / name).exists() for name in ("tool-started", "initialize.json", "shutdown.json"))
    assert not any((denied / "output").iterdir())
    assert read_wire(read_artifact(denied / "result.json")) == refusal
    assert read_artifact(denied / "source.ostf") == read_artifact(folder / "source.ostf")
    changed = read_wire(read_artifact(folder / "changed-package" / "package.json"))
    approved = report["approvedTool"]
    assert changed.keys() == approved.keys()
    assert all(changed[key] == approved[key] for key in ("toolId", "version", "entryPoint"))
    assert changed["packageSha256"] != approved["packageSha256"], "The competing package did not change."
    return {**report, "nativeUndoEntry": history["applied"][-1],
            "approvalRefusal": refusal["diagnostic"], "changedTool": changed}


def verify_reopened_reference(folder, host_executable):
    report = {**verify_native(folder, host_executable), **verify_staged(folder)}
    work = folder / "tool-preview"
    reference = read_artifact(work / "project-reference.json")
    portable = read_wire(reference)
    validate_saved_reference(portable)
    config = read_wire(read_artifact(folder / "local-tool.json"))
    assert "reference" not in config and config["approval"] == report["approvedTool"]
    launched = read_wire(read_artifact(work / "selection.json"))
    assert launched["framedTool"]["reference"] == portable
    assert launched["toolDiscovery"] == config["toolDiscovery"]
    for phase in ("saved", "before-apply", "applied", "reopened", "undone", "approval-before", "approval-after"):
        assert read_artifact(folder / f"reference-{phase}.json") == reference, phase
    assert read_artifact(folder / "relocated.project") == read_artifact(folder / "before.project")
    denied = folder / "no-approval" / "tool-preview"
    refusal = read_wire(read_artifact(denied / "result.json"))
    assert refusal["status"] == "connection-failed" and refusal["diagnostic"] == "approval-required"
    assert refusal["undoDepth"] == [0, 0, 0]
    assert read_artifact(denied / "project-reference.json") == reference
    assert not any((denied / name).exists() for name in ("tool-started", "initialize.json", "shutdown.json"))
    assert not any((denied / "output").iterdir())
    refused_selection = read_wire(read_artifact(denied / "selection.json"))
    assert refused_selection["framedTool"]["approval"] is None
    assert refused_selection["toolDiscovery"] == launched["toolDiscovery"]
    assert refused_selection["framedTool"]["reference"] == portable
    for stem in ("approval-notes", "approval-undo"):
        assert read_artifact(folder / f"{stem}-before.txt") == read_artifact(folder / f"{stem}-after.txt"), stem
    assert read_artifact(folder / "approval-notes-before.txt") == read_artifact(work / "selected-notes.csv")
    for name, code in (("discovery-response.txt", 0), ("approval-response.txt", 1)):
        result_code, _, body = read_artifact(folder / name).decode("utf-8").partition("\n")
        assert result_code.strip() == str(code)
        response = read_wire(body)
        if code == 0:
            assert response["status"] == "previewed" and response["discoverySelection"] == report["toolDiscovery"]
        else:
            assert response == refusal
    return {**report, "projectReferenceSha256": sha256(reference), "relocatedProject": True,
            "approvalRefusal": refusal["diagnostic"]}


def verify_ostfp_handoff(folder, host_executable, package_path, instance_id):
    report = verify(folder, host_executable)
    reference, score, binding = select_package_reference(read_artifact(package_path), instance_id)
    available = folder / "tool-preview"
    unavailable = folder / "unavailable" / "tool-preview"
    changed_package = folder / "changed-package" / "tool-preview"
    for work in (available, unavailable, changed_package):
        assert read_wire(read_artifact(work / "ostfp-binding.json")) == binding
        assert read_wire(read_artifact(work / "project-reference.json")) == reference
        assert read_artifact(work / "source.ostf") == score
        assert read_wire(read_artifact(work / "selection.json"))["framedTool"]["reference"] == reference
    outcome = read_wire(read_artifact(unavailable / "result.json"))
    assert outcome["status"] == "connection-failed" and outcome["diagnostic"] == "unavailable"
    assert outcome["undoDepth"] == [0, 0, 0]
    resolution = outcome["discoveryResolution"]
    assert resolution["instanceId"] == instance_id and resolution["status"] == "unavailable"
    assert resolution["candidateCount"] >= 0
    assert not any((unavailable / name).exists() for name in ("tool-started", "initialize.json", "shutdown.json"))
    assert not any((unavailable / "output").iterdir())
    for stem in ("unavailable-notes", "unavailable-undo"):
        assert read_artifact(folder / f"{stem}-before.txt") == read_artifact(folder / f"{stem}-after.txt"), stem
    assert read_artifact(folder / "unavailable-notes-before.txt") == read_artifact(available / "selected-notes.csv")
    assert read_artifact(unavailable / "selected-notes.csv") == read_artifact(available / "selected-notes.csv")
    return {**report, "ostfpReference": binding, "unavailableTool": resolution}


def verify_portable_candidate(folder, source_path, instance_id, candidate_path, binding):
    """Compare a separately staged package with the verified native proposal capture."""
    return compare_portable_candidate(
        read_artifact(source_path), read_artifact(candidate_path), instance_id, binding,
        read_wire(read_artifact(folder / "tool-preview" / "selection.json")),
        read_artifact(folder / "proposal.json"), read_artifact(folder / "preview.ostf"),
    )


def compare_portable_candidate(source, candidate, instance_id, binding, selection, proposal, preview):
    """Compare the Score and package members independently of ZIP encoding."""
    _, score, candidate_binding = select_package_reference(candidate, instance_id)
    if score != preview:
        raise ValueError("The portable candidate Score differs from the verified native preview.")
    expected = stage_reference_note_edit(source, binding["packageSha256"], selection, proposal, instance_id)
    reference, expected_manifest = open_reference_package(expected)
    actual, actual_manifest = open_reference_package(candidate)
    if actual_manifest != expected_manifest or set(actual.member_paths) != set(reference.member_paths):
        raise ValueError("The portable candidate Manifest or member inventory differs from the reference write.")
    for name in reference.member_paths:
        if name != "manifest.json" and actual.read_member(name).copy_bytes() != reference.read_member(name).copy_bytes():
            raise ValueError(f"The portable candidate member differs from the reference write: {name}")
    return candidate_binding


def main():
    parser = ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    capture = commands.add_parser("prepare")
    capture.add_argument("folder", type=Path)
    capture.add_argument("local_config", type=Path)
    capture.add_argument("selected_notes", type=Path)
    attachment = capture.add_mutually_exclusive_group()
    attachment.add_argument("--project-reference", type=Path, help="Portable reference read from the reopened native project")
    attachment.add_argument("--ostfp-reference", nargs=2, metavar=("PACKAGE", "INSTANCE_ID"),
                            help="Read a bound draft reference and Score from an OSTFP")
    capture.add_argument("--archive-edit-mode", choices=ARCHIVE_EDIT_MODES,
                         help="Require the requested OSTFP save mode before preparing a proposal")
    capture.add_argument("--native-project-id", help="Host project identity scoped to the current host session")
    capture.add_argument("--native-revision", help="Host revision captured together with the note selection")
    capture.add_argument("--require-native-revision-guard", action="store_true")
    capture.add_argument("--archive-profile-offer", nargs=2, metavar=("PROFILE", "OFFER_ID"),
                         help="Read a bounded Implementation Profile offer before Tool launch")
    replay = commands.add_parser("verify")
    replay.add_argument("folder", type=Path)
    replay.add_argument("host_executable", type=Path)
    reference_check = replay.add_mutually_exclusive_group()
    reference_check.add_argument("--reopened-reference", action="store_true",
                                 help="Verify a relocated native project with its saved Tool reference")
    reference_check.add_argument("--ostfp-handoff", nargs=2, metavar=("PACKAGE", "INSTANCE_ID"),
                                 help="Verify a native capture with its read-only OSTFP attachment")
    replay.add_argument("--staged-candidate", type=Path,
                        help="Compare an independently staged OSTFP with the verified handoff preview")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    if args.mode == "prepare":
        package_reference = (Path(args.ostfp_reference[0]), args.ostfp_reference[1]) if args.ostfp_reference else None
        profile_offer = (Path(args.archive_profile_offer[0]), args.archive_profile_offer[1]) if args.archive_profile_offer else None
        result = prepare(args.folder.resolve(), args.local_config, args.selected_notes, args.project_reference,
                         package_reference, archive_edit_mode=args.archive_edit_mode,
                         native_project_id=args.native_project_id, native_revision=args.native_revision,
                         require_native_revision_guard=args.require_native_revision_guard,
                         profile_offer=profile_offer)
        print(json.dumps(result, indent=2))
        return int(result["status"] != "previewed")
    if args.ostfp_handoff:
        package, instance_id = args.ostfp_handoff
        report = verify_ostfp_handoff(args.folder, args.host_executable, Path(package), instance_id)
        if args.staged_candidate:
            report["portableCandidate"] = verify_portable_candidate(
                args.folder, Path(package), instance_id, args.staged_candidate, report["ostfpReference"],
            )
    elif args.staged_candidate:
        replay.error("--staged-candidate requires --ostfp-handoff.")
    elif args.reopened_reference:
        report = verify_reopened_reference(args.folder, args.host_executable)
    else:
        report = verify(args.folder, args.host_executable)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
