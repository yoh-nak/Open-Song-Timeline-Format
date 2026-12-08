"""Check an external host command against the draft framed Tool startup cases."""

from argparse import ArgumentParser
import json
from pathlib import Path
import re
from shutil import copytree
import subprocess
import sys
from tempfile import TemporaryDirectory

from check import (
    CHECKPOINT_FILE, HOSTS, case_files, check_project_outputs, check_sqlite_checkpoint, check_wire, expected_wire, fixture_selection,
    load_fixture_inputs, read_artifact, read_wire, sha256, verify_saved, verify_undo_depth,
)
from check_discovered_tool_approval import identify_selected_tool
from draft_stdio import json_bytes
from host import LIMITS, sdk
from resolve_approved_tool_startup import APPROVAL_BOUNDS
from scan_discovery_layout import scan_roots
from select_discovered_tool import select_tool
from test_draft_stdio import FIXTURE as FRAMED_FIXTURE, TARGET, TARGET_ARCH, TARGET_PLATFORM
from test_scan_discovery_layout import entry
from test_select_discovered_tool import FEATURES, HOST, install, reference


DIAGNOSTICS = (
    "host-feature-unavailable",
    "reference-incompatible",
    "rescan-required",
    "approval-required",
    "package-unavailable",
)
FIXTURE = b"from pathlib import Path\nimport sys\nPath(sys.argv[-1]).touch()\n"
OPERATION = "edit-note-velocity"
APPLY = "preview-apply"
DISCOVER = "discover-and-apply"
IDENTICAL_COPIES = "discover-identical-copies"
CHANGED_COPY = "discover-changed-copy"
DISCOVERY_REFUSALS = {
    "discover-unavailable": ("unavailable", 0),
    "discover-conflict": ("conflict", 2),
    CHANGED_COPY: ("conflict", 2),
}
DISCOVERY_SELECTIONS = {DISCOVER: 4, IDENTICAL_COPIES: 2}
SCENARIOS = (*DIAGNOSTICS, APPLY)
CONFLICTS = {"stale": "stale", "undo-conflict": "undo-stale"}
CONFLICT_REVISIONS = {"stale": 2, "undo-conflict": 3}
SIDES = {"reference": "js", "adapter": "adapter"}


def source_fingerprints():
    directory = Path(__file__).resolve().parent
    files = (Path(__file__).resolve(), directory / "check.py", directory / "host.mjs",
             directory / "draft-stdio.mjs", directory / "resolve_approved_tool_startup.py",
             directory / "scan_discovery_layout.py", directory / "select_discovered_tool.py", FRAMED_FIXTURE)
    return {path.name: sha256(path.read_bytes().replace(b"\r\n", b"\n")) for path in files}


def adapter_fingerprints(executable, script):
    files = {"adapterSha256": executable, "adapterScriptSha256": script}
    return {field: sha256(path.read_bytes()) for field, path in files.items() if path is not None}


def observe_case(command, root, project_name, project_bytes, scenario, host, retained=None, *,
                 sqlite=False, competitor=None, restart=False, explicit_choice=False, renew_choice=False):
    if scenario in DISCOVERY_REFUSALS:
        return observe_discovery_refusal(command, root, project_name, project_bytes, scenario, retained,
                                         sqlite=sqlite, explicit_choice=explicit_choice, renew_choice=renew_choice)
    diagnostic = scenario if scenario in DIAGNOSTICS else None
    accepted = diagnostic is None
    root.mkdir()
    manifest = install(root / "installed", "1.2.0",
                       target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
    executable = manifest.parent / "bin" / "tool.py"
    executable.write_bytes(FRAMED_FIXTURE.read_bytes() if accepted else FIXTURE)
    saved = reference()
    candidates = scan_roots([root / "installed"], target=TARGET)["candidates"]
    candidate = select_tool(candidates, saved, HOST, FEATURES)["candidate"]
    approval = identify_selected_tool(candidate, **APPROVAL_BOUNDS)
    if diagnostic == "reference-incompatible":
        saved = reference({"exact": "1.3.0"})
    elif diagnostic == "rescan-required":
        manifest.write_bytes(manifest.read_bytes() + b"\n")
    elif diagnostic == "approval-required":
        executable.write_bytes(FIXTURE + b"\n")
    elif diagnostic == "package-unavailable":
        executable.unlink()
    has_transaction = diagnostic != "host-feature-unavailable"
    mode = (APPLY if scenario in DISCOVERY_SELECTIONS else scenario) if accepted else APPLY if has_transaction else "unavailable"
    marker = root / "tool-started"
    framed = {"candidate": candidate, "reference": saved, "approval": approval,
              "interpreter": sys.executable, "fixtureArgs": ["propose", str(marker)] if accepted else [str(marker)]}
    selection = fixture_selection(OPERATION, mode, False) | {"framedTool": framed}
    if scenario in DISCOVERY_SELECTIONS and host == "adapter":
        if scenario == IDENTICAL_COPIES:
            copytree(root / "installed", root / "shared")
        else:
            for location, version in (("installed", "1.1.0"), ("installed", "2.0.0"), ("shared", "1.3.0")):
                install(root / location, version, target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
        selection["toolDiscovery"] = {"roots": [str(root / "installed"), str(root / "shared")], "target": TARGET}
        del framed["candidate"]
    if scenario in CONFLICTS:
        concurrent = root / "competitor"
        concurrent.write_bytes(competitor)
        selection["concurrent" if scenario == "stale" else "concurrentUndo"] = str(concurrent)
    case = root / "case.json"
    case.write_bytes(json_bytes(selection))
    project = root / project_name
    project.write_bytes(project_bytes)
    output = root / "output"
    output.mkdir()
    result = run_host(command, project, case, output)
    observed = check_case(project, project_bytes, output, marker, result, scenario, host,
                          sqlite=sqlite, competitor=competitor)
    if retained is not None:
        retain_case(retained, project, output, marker, result)
    if restart and scenario in CONFLICTS:
        if retained is not None:
            (retained / "tool-reference.json").write_bytes(json_bytes(saved))
        observed["afterRestart"] = observe_restart(command, root / "restart", project, case, host,
                                                    scenario, sqlite=sqlite, retained=retained)
    return observed


def run_host(command, project, case, output):
    result = json.loads(subprocess.check_output([*command, project, case, output], timeout=35))
    fields = ("status", "diagnostic", "undoDepth", "previewUndoDepth", "discoverySelection", "discoveryResolution")
    return {key: result[key] for key in fields if key in result}


def observe_discovery_refusal(command, root, project_name, project_bytes, scenario, retained, *,
                              sqlite=False, explicit_choice=False, renew_choice=False):
    root.mkdir()
    discovery = root / "installed"
    discovery.mkdir()
    roots = [discovery]
    chosen = None
    if scenario == CHANGED_COPY:
        manifest = install(discovery, "1.2.0", target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
        (manifest.parent / "bin" / "tool.py").write_bytes(FIXTURE)
        shared = root / "shared"
        copytree(discovery, shared)
        (shared / manifest.relative_to(discovery).parent / "settings.json").write_bytes(b'{"gain":2}')
        roots.append(shared)
    elif scenario == "discover-conflict" and explicit_choice:
        for location, payload in (("installed", FIXTURE), ("shared", FRAMED_FIXTURE.read_bytes())):
            manifest = install(root / location, "1.2.0",
                               target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
            (manifest.parent / "bin" / "tool.py").write_bytes(payload)
        chosen = str(manifest)
        roots.append(root / "shared")
    elif scenario == "discover-conflict":
        for version in ("1.2.0+one", "1.2.0+two"):
            manifest = install(discovery, version, target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
            (manifest.parent / "bin" / "tool.py").write_bytes(FIXTURE)
    marker = root / "tool-started"
    saved = reference()
    selection = fixture_selection(OPERATION, APPLY, False) | {
        "framedTool": {"reference": saved, "interpreter": sys.executable, "fixtureArgs": [str(marker)]},
        "toolDiscovery": {"roots": [str(path) for path in roots], "target": TARGET},
    }
    case = root / "case.json"
    case_bytes = json_bytes(selection)
    case.write_bytes(case_bytes)
    project = root / project_name
    project.write_bytes(project_bytes)
    output = root / "output"
    output.mkdir()
    result = run_host(command, project, case, output)
    if read_artifact(case) != case_bytes:
        raise ValueError("discovery changed the case or saved Tool reference")
    observed = check_case(project, project_bytes, output, marker, result, scenario, "adapter")
    if retained is not None:
        retain_case(retained, project, output, marker, result)
        (retained / "tool-reference.json").write_bytes(json_bytes(saved))
    if chosen is not None:
        observed["afterChoice"] = observe_explicit_choice(
            command, root, project, project_bytes, selection, chosen, roots, retained,
            sqlite=sqlite, renew_choice=renew_choice,
        )
    return observed


def observe_explicit_choice(command, root, project, source, selection, chosen, roots, retained, *,
                            sqlite=False, renew_choice=False):
    candidates = scan_roots(roots, target=TARGET)["candidates"]
    candidate = next(item for item in candidates if item["descriptor"] == chosen)
    approval = identify_selected_tool(candidate, **APPROVAL_BOUNDS)
    preferred = selection | {"toolDiscovery": selection["toolDiscovery"] | {"preferredDescriptor": chosen}}
    def attempt(label, approved, *, rejected=False):
        destination = retained / label if retained is not None else None
        return observe_choice_attempt(
            command, root / label, project, source, preferred, approved, destination,
            sqlite=sqlite, rejected=rejected,
        )

    observed = attempt("choice", approval)
    if renew_choice:
        executable = Path(chosen).parent / candidate["entryPoint"]
        executable.write_bytes(executable.read_bytes() + b"\n")
        observed["outdatedApproval"] = attempt("outdated-approval", approval, rejected=True)
        renewed = identify_selected_tool(candidate, **APPROVAL_BOUNDS)
        if renewed == approval:
            raise ValueError("expected the changed package to need new approval")
        observed["renewedApproval"] = attempt("renewed-approval", renewed)
    return observed


def observe_choice_attempt(command, root, project, source, selection, approval, retained, *, sqlite=False, rejected=False):
    root.mkdir()
    previous = selection["framedTool"]
    marker = root / "tool-started"
    case_bytes = json_bytes(selection | {
        "framedTool": previous | {"approval": approval, "fixtureArgs": ["propose", str(marker)]},
    })
    case = root / "case.json"
    case.write_bytes(case_bytes)
    output = root / "output"
    output.mkdir()
    result = run_host(command, project, case, output)
    if read_artifact(case) != case_bytes:
        raise ValueError("explicit selection changed the saved Tool reference")
    observed = check_explicit_choice(project, source, output, marker, result, sqlite=sqlite, rejected=rejected)
    if retained is not None:
        retain_case(retained, project, output, marker, result)
        (retained / "tool-reference.json").write_bytes(json_bytes(previous["reference"]))
    return observed


def check_explicit_choice(project, source, output, marker, result, *, sqlite=False, rejected=False):
    selection = result.get("discoverySelection")
    expected = {"toolId": reference()["toolId"], "version": "1.2.0", "rootRank": 1, "candidateCount": 2}
    if selection != expected:
        raise ValueError(f"{project.name}: unexpected explicit Tool choice {selection!r}")
    scenario = "approval-required" if rejected else APPLY
    return check_case(project, source, output, marker, result, scenario, "adapter", sqlite=sqlite) | {
        "discoverySelection": selection,
    }


def observe_restart(command, root, project, prior_case, host, conflict, *, sqlite=False, retained=None):
    root.mkdir()
    reopened_source = read_artifact(project)
    saved_case = json.loads(read_artifact(prior_case))
    marker = root / "tool-started"
    framed = saved_case["framedTool"] | {"fixtureArgs": ["propose", str(marker)]}
    case = root / "case.json"
    selection = fixture_selection(OPERATION, APPLY, False) | {"framedTool": framed}
    prior_revision = None
    if sqlite:
        selection["reopenSqlite"] = str(root.parent / "output" / CHECKPOINT_FILE)
        prior_revision = CONFLICT_REVISIONS[conflict]
    case.write_bytes(json_bytes(selection))
    output = root / "output"
    output.mkdir()
    result = run_host(command, project, case, output)
    observed = check_case(project, reopened_source, output, marker, result, APPLY, host,
                          sqlite=sqlite, prior_revision=prior_revision)
    if retained is not None:
        restarted = retained / "restart"
        retain_case(restarted, project, output, marker, result)
        (restarted / "tool-reference.json").write_bytes(json_bytes(framed["reference"]))
    return observed


def check_case(project, project_bytes, output, marker, result, scenario, host, *,
               sqlite=False, competitor=None, prior_revision=None):
    if output.resolve(strict=True) != output.absolute() or not output.is_dir():
        raise ValueError("expected a local case output directory")
    if scenario in DISCOVERY_SELECTIONS:
        observed = check_accepted_case(project, project_bytes, output, marker, result, APPLY, host, sqlite=sqlite)
        if host == "adapter":
            selection = result.get("discoverySelection")
            expected = {"toolId": reference()["toolId"], "version": "1.2.0", "rootRank": 0,
                        "candidateCount": DISCOVERY_SELECTIONS[scenario]}
            if selection != expected:
                raise ValueError(f"{project.name}: unexpected Tool discovery selection {selection!r}")
            observed["discoverySelection"] = selection
        return observed
    if scenario not in DIAGNOSTICS and scenario not in DISCOVERY_REFUSALS:
        return check_accepted_case(project, project_bytes, output, marker, result, scenario, host,
                                   sqlite=sqlite, competitor=competitor, prior_revision=prior_revision)
    diagnostic, count = DISCOVERY_REFUSALS.get(scenario, (scenario, None))
    if (result.get("status") != "connection-failed" or result.get("diagnostic") != diagnostic
            or result.get("undoDepth") != [0, 0, 0]):
        raise ValueError(f"{project.name} / {diagnostic}: unexpected host observation {result!r}")
    if read_artifact(project) != project_bytes or marker.exists() or any(output.iterdir()):
        raise ValueError(f"{project.name} / {diagnostic}: startup changed the project, launched the Tool or wrote output")
    observed = {"diagnostic": result["diagnostic"], "status": result["status"], "undoDepth": result["undoDepth"],
                "workingSha256": sha256(project_bytes), "toolLaunchMarker": False, "outputFiles": []}
    if count is not None:
        expected = {"instanceId": reference()["instanceId"], "status": diagnostic, "candidateCount": count}
        if result.get("discoveryResolution") != expected:
            raise ValueError(f"{project.name}: unexpected unresolved Tool details {result!r}")
        observed["discoveryResolution"] = result["discoveryResolution"]
    return observed


def check_accepted_case(project, source, output, marker, result, mode, host, *,
                        sqlite=False, competitor=None, prior_revision=None):
    state = read_artifact(project)
    expected_state = competitor if mode in CONFLICTS else source
    expected_status = CONFLICTS.get(mode, "committed-and-undone")
    if result.get("status") != expected_status or state != expected_state or read_artifact(marker) != b"":
        raise ValueError(f"{project.name} / {host} / {mode}: unexpected transaction outcome {result!r}")
    extension = project.suffix
    core = json.loads(verify_saved(source, source, extension, bounded=True))
    wire, outputs = case_files(extension, mode)
    if sqlite:
        outputs += (CHECKPOINT_FILE,)
    if {item.name for item in output.iterdir()} != set((*wire, *outputs)):
        raise ValueError(f"{project.name} / {host}: unexpected edit artifacts")
    files = {name: read_artifact(output / name) for name in (*wire, *outputs)}
    check_wire(tuple(read_wire(files[name]) for name in wire), expected_wire(core, OPERATION, mode, False),
               host, extension, OPERATION, mode)
    check_project_outputs(files, state, result, core, source, extension, OPERATION, host, mode, bounded=True)
    if sqlite:
        check_sqlite_checkpoint(files[CHECKPOINT_FILE], mode, source, competitor, state, prior_revision=prior_revision)
    observed = {"status": result["status"], "undoDepth": verify_undo_depth(result, mode),
                "workingSha256": sha256(state), "toolLaunchMarker": True,
                "outputFiles": {name: sha256(content) for name, content in files.items()}}
    if mode == APPLY:
        observed["previewUndoDepth"] = result["previewUndoDepth"]
    if prior_revision is not None:
        observed["sqliteBeforeRestart"] = prior_revision
        observed["sqliteAfterUndo"] = prior_revision + 2
    return observed


def retain_case(target, project, output, marker, result):
    target.mkdir()
    (target / project.name).write_bytes(read_artifact(project))
    (target / "observation.json").write_bytes(json_bytes(result))
    if marker.exists():
        (target / marker.name).write_bytes(read_artifact(marker))
    target_output = target / "output"
    target_output.mkdir()
    for item in output.iterdir():
        (target_output / item.name).write_bytes(read_artifact(item))


def fixture_projects(conflicts):
    core, edited, ostfp = load_fixture_inputs()
    competitors = {}
    if conflicts:
        packaged = sdk.replace_candidate_score_title(ostfp, LIMITS, edited["song"]["title"])
        competitors = {"ostf": json_bytes(edited), "ostfp": packaged["output"].copy_bytes()}
    return {"ostf": json_bytes(core), "ostfp": ostfp}, competitors


def case_scenarios(*, conflicts, discovery, discovery_refusals, copies):
    return (SCENARIOS + (tuple(CONFLICTS) if conflicts else ()) + ((DISCOVER,) if discovery else ())
            + (("discover-unavailable", "discover-conflict") if discovery_refusals else ())
            + ((IDENTICAL_COPIES, CHANGED_COPY) if copies else ()))


def case_sides(scenario):
    return {"adapter": SIDES["adapter"]} if scenario in DISCOVERY_REFUSALS else SIDES


def verify_retained(report, root, *, sqlite=False, restart=False):
    if report.get("reportVersion") != 1 or report.get("suite") != "draft-tools-startup":
        raise ValueError("unsupported startup report")
    projects, competitors = fixture_projects(report.get("conflictCases") is True)
    scenarios = case_scenarios(conflicts=bool(competitors), discovery=report.get("discoveryCases") is True,
                               discovery_refusals=report.get("discoveryRefusals") is True,
                               copies=report.get("identicalCopyCases") is True)
    matrix = [(extension, scenario) for extension in projects for scenario in scenarios]
    for row, (extension, scenario) in zip(report["cases"], matrix, strict=True):
        if (row["format"], row["case"]) != (extension, scenario):
            raise ValueError("startup report case order or identity does not match the fixture")
        original = read_artifact(root / f"original.{extension}")
        if original != projects[extension]:
            raise ValueError(f"retained {extension} input differs from the fixture")
        competitor = None
        if scenario in CONFLICTS:
            competitor = read_artifact(root / f"competitor.{extension}")
            if competitor != competitors[extension]:
                raise ValueError(f"retained {extension} competing input differs from the fixture")
        for side, host in case_sides(scenario).items():
            directory = root / f"{extension}-{scenario}-{side}"
            result = json.loads(read_artifact(directory / "observation.json"))
            if scenario in DISCOVERY_REFUSALS and read_artifact(directory / "tool-reference.json") != json_bytes(reference()):
                raise ValueError("retained unresolved Tool reference differs from the fixture")
            observed = check_case(directory / f"working.{extension}", original, directory / "output",
                                  directory / "tool-started", result, scenario, host,
                                  sqlite=sqlite and side == "adapter", competitor=competitor)
            if scenario == "discover-conflict" and report.get("explicitDiscoveryChoice") is True:
                observed["afterChoice"] = verify_explicit_choice(directory / "choice", extension, original, sqlite=sqlite)
                if report.get("renewedDiscoveryApproval") is True:
                    for label, field in (("outdated-approval", "outdatedApproval"), ("renewed-approval", "renewedApproval")):
                        observed["afterChoice"][field] = verify_explicit_choice(
                            directory / label, extension, original, sqlite=sqlite, rejected=label == "outdated-approval",
                        )
            if restart and scenario in CONFLICTS:
                reopened = directory / "restart"
                saved = read_artifact(directory / "tool-reference.json")
                if saved != json_bytes(reference()) or saved != read_artifact(reopened / "tool-reference.json"):
                    raise ValueError(f"{extension} / {scenario} / {side}: saved Tool reference differs after restart")
                followup = json.loads(read_artifact(reopened / "observation.json"))
                observed["afterRestart"] = check_case(
                    reopened / f"working.{extension}", competitor, reopened / "output",
                    reopened / "tool-started", followup, APPLY, host, sqlite=sqlite and side == "adapter",
                    prior_revision=(CONFLICT_REVISIONS[scenario]
                                    if side == "adapter" and report.get("persistentSqliteRestart") is True else None),
                )
            if observed != row[side]:
                raise ValueError(f"{extension} / {scenario} / {side}: retained evidence differs from the report")
    return len(matrix)


def verify_explicit_choice(directory, extension, source, *, sqlite=False, rejected=False):
    if read_artifact(directory / "tool-reference.json") != json_bytes(reference()):
        raise ValueError("retained Tool reference after explicit choice differs from the fixture")
    return check_explicit_choice(
        directory / f"working.{extension}", source, directory / "output", directory / "tool-started",
        json.loads(read_artifact(directory / "observation.json")), sqlite=sqlite, rejected=rejected,
    )


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--host-adapter", type=Path)
    parser.add_argument("--adapter-script", type=Path, help="Script passed to the adapter or checked during offline replay")
    parser.add_argument("--verify-adapter-executable", type=Path, help="Compare a local executable with the recorded SHA-256")
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build")
    reports = parser.add_mutually_exclusive_group(required=True)
    reports.add_argument("--evidence", type=Path)
    reports.add_argument("--verify-evidence", type=Path)
    parser.add_argument("--artifacts", type=Path)
    parser.add_argument("--require-sqlite-checkpoint", action="store_true")
    parser.add_argument("--require-conflicts", action="store_true")
    parser.add_argument("--require-restart", action="store_true")
    parser.add_argument("--require-discovery", action="store_true")
    parser.add_argument("--require-discovery-refusals", action="store_true")
    parser.add_argument("--require-explicit-choice", action="store_true")
    parser.add_argument("--require-renewed-approval", action="store_true")
    parser.add_argument("--require-identical-copies", action="store_true")
    parser.add_argument("--source-commit", help="Record or require the full source commit for the reference test")
    args = parser.parse_args()
    if args.source_commit is not None and not re.fullmatch(r"[0-9a-f]{40}", args.source_commit):
        parser.error("--source-commit requires a full lowercase Git commit ID")
    if args.verify_evidence:
        if not args.artifacts or args.host_adapter or args.adapter_arg or args.host_build:
            parser.error("--verify-evidence requires --artifacts and accepts no adapter launch options")
        report = json.loads(read_artifact(args.verify_evidence.resolve(strict=True)))
        fingerprints = adapter_fingerprints(args.verify_adapter_executable, args.adapter_script)
        if any(report.get(field) != digest for field, digest in fingerprints.items()):
            parser.error("The supplied adapter executable or script differs from the recorded SHA-256.")
        if args.source_commit is not None:
            if report.get("sourceCommit") != args.source_commit:
                parser.error("recorded source commit differs from the expected commit")
            if report.get("referenceSourceSha256") != source_fingerprints():
                parser.error("recorded reference sources differ from this checkout")
        if args.require_sqlite_checkpoint and report.get("adapterStorage") != "sqlite":
            parser.error("the report does not cover a SQLite adapter")
        if args.require_conflicts and report.get("conflictCases") is not True:
            parser.error("the report does not cover conflicting saves")
        if args.require_restart and report.get("restartAfterConflict") is not True:
            parser.error("the report does not cover restarting after conflicting saves")
        if args.require_discovery and report.get("discoveryCases") is not True:
            parser.error("the report does not cover discovery by the adapter")
        if args.require_discovery_refusals and report.get("discoveryRefusals") is not True:
            parser.error("the report does not cover unresolved discovery by the adapter")
        if args.require_explicit_choice and report.get("explicitDiscoveryChoice") is not True:
            parser.error("the report does not cover an explicit choice after a discovery conflict")
        if args.require_renewed_approval and report.get("renewedDiscoveryApproval") is not True:
            parser.error("the report does not cover renewed approval after an explicit choice")
        if args.require_identical_copies and report.get("identicalCopyCases") is not True:
            parser.error("the report does not cover identical and changed copies")
        if report.get("renewedDiscoveryApproval") is True and report.get("explicitDiscoveryChoice") is not True:
            parser.error("renewed approval evidence requires explicit choice in the report")
        if report.get("explicitDiscoveryChoice") is True and report.get("discoveryRefusals") is not True:
            parser.error("explicit choice evidence requires discovery refusals in the report")
        restart = report.get("restartAfterConflict") is True
        if restart and report.get("conflictCases") is not True:
            parser.error("restart evidence requires conflict cases in the report")
        count = verify_retained(report, args.artifacts.resolve(strict=True),
                                sqlite=report.get("adapterStorage") == "sqlite", restart=restart)
        print(f"Verified retained artifacts for {count} startup and editing cases")
        return
    if not args.host_adapter or not args.host_build:
        parser.error("--evidence requires --host-adapter and --host-build")
    if args.verify_adapter_executable is not None:
        parser.error("--verify-adapter-executable requires --verify-evidence")
    if args.require_restart and not args.require_conflicts:
        parser.error("--require-restart requires --require-conflicts when generating evidence")
    if args.require_explicit_choice and not args.require_discovery_refusals:
        parser.error("--require-explicit-choice requires --require-discovery-refusals")
    if args.require_renewed_approval and not args.require_explicit_choice:
        parser.error("--require-renewed-approval requires --require-explicit-choice")
    projects, competitors = fixture_projects(args.require_conflicts)
    scenarios = case_scenarios(conflicts=bool(competitors), discovery=args.require_discovery,
                               discovery_refusals=args.require_discovery_refusals, copies=args.require_identical_copies)
    if args.artifacts:
        args.artifacts.mkdir()
        args.artifacts = args.artifacts.resolve(strict=True)
        for extension, data in projects.items():
            (args.artifacts / f"original.{extension}").write_bytes(data)
        for extension, data in competitors.items():
            (args.artifacts / f"competitor.{extension}").write_bytes(data)
    script = args.adapter_script.resolve(strict=True) if args.adapter_script else None
    executable = args.host_adapter.resolve(strict=True)
    fingerprints = adapter_fingerprints(executable, script)
    adapter = [executable, *([script] if script else []), *args.adapter_arg]
    results = []
    with TemporaryDirectory() as folder:
        root = Path(folder).resolve(strict=True)
        for extension, data in projects.items():
            for scenario in scenarios:
                prefix = f"{extension}-{scenario}"
                project = f"working.{extension}"
                row = {"format": extension, "case": scenario}
                for side, host in case_sides(scenario).items():
                    folder_name = f"{prefix}-{side}"
                    command = HOSTS["js"] if side == "reference" else adapter
                    retained = args.artifacts / folder_name if args.artifacts else None
                    row[side] = observe_case(command, root / folder_name, project, data, scenario, host, retained,
                                             sqlite=args.require_sqlite_checkpoint and side == "adapter",
                                             competitor=competitors.get(extension), restart=args.require_restart,
                                             explicit_choice=args.require_explicit_choice,
                                             renew_choice=args.require_renewed_approval)
                results.append(row)
    if adapter_fingerprints(executable, script) != fingerprints:
        raise ValueError("The adapter executable or script changed during startup and editing verification.")
    report = {"reportVersion": 1, "suite": "draft-tools-startup", "hostBuild": args.host_build,
              **fingerprints, "cases": results}
    if args.source_commit is not None:
        report["sourceCommit"] = args.source_commit
        report["referenceSourceSha256"] = source_fingerprints()
    if args.require_sqlite_checkpoint:
        report["adapterStorage"] = "sqlite"
    if args.require_conflicts:
        report["conflictCases"] = True
    if args.require_discovery:
        report["discoveryCases"] = True
    if args.require_discovery_refusals:
        report["discoveryRefusals"] = True
    if args.require_explicit_choice:
        report["explicitDiscoveryChoice"] = True
    if args.require_renewed_approval:
        report["renewedDiscoveryApproval"] = True
    if args.require_identical_copies:
        report["identicalCopyCases"] = True
    if args.require_restart:
        report["restartAfterConflict"] = True
        if args.require_sqlite_checkpoint:
            report["persistentSqliteRestart"] = True
    with args.evidence.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(f"{len(results)} startup and editing cases")


if __name__ == "__main__":
    main()
