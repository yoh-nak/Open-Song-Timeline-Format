"""Check an external host command against the draft framed Tool startup cases."""

from argparse import ArgumentParser
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check import (
    CHECKPOINT_FILE, HOSTS, case_files, check_project_outputs, check_sqlite_checkpoint, check_wire, expected_wire, fixture_selection,
    load_fixture_inputs, read_artifact, read_wire, sha256, verify_saved, verify_undo_depth,
)
from check_discovered_tool_approval import identify_selected_tool
from draft_stdio import json_bytes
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
FIXTURE = b"from pathlib import Path\nimport sys\nPath(sys.argv[1]).touch()\n"
OPERATION = "edit-note-velocity"
APPLY = "preview-apply"
SCENARIOS = (*DIAGNOSTICS, APPLY)
SIDES = {"reference": "js", "adapter": "adapter"}


def observe_case(command, root, project_name, project_bytes, diagnostic, host, retained=None, *, sqlite=False):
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
    mode = APPLY if has_transaction else "unavailable"
    marker = root / "tool-started"
    framed = {"candidate": candidate, "reference": saved, "approval": approval,
              "interpreter": sys.executable, "fixtureArgs": ["propose", str(marker)] if accepted else [str(marker)]}
    case = root / "case.json"
    case.write_bytes(json_bytes(fixture_selection(OPERATION, mode, False) | {"framedTool": framed}))
    project = root / project_name
    project.write_bytes(project_bytes)
    output = root / "output"
    output.mkdir()
    result = json.loads(subprocess.check_output([*command, project, case, output], timeout=35))
    result = {key: result[key] for key in ("status", "diagnostic", "undoDepth", "previewUndoDepth") if key in result}
    observed = check_case(project, project_bytes, output, marker, result, diagnostic, host, sqlite=sqlite)
    if retained is not None:
        retain_case(retained, project, output, marker, result)
    return observed


def check_case(project, project_bytes, output, marker, result, diagnostic, host, *, sqlite=False):
    if output.resolve(strict=True) != output.absolute() or not output.is_dir():
        raise ValueError("expected a local case output directory")
    if diagnostic is None:
        return check_accepted_case(project, project_bytes, output, marker, result, host, sqlite=sqlite)
    if (result.get("status") != "connection-failed" or result.get("diagnostic") != diagnostic
            or result.get("undoDepth") != [0, 0, 0]):
        raise ValueError(f"{project.name} / {diagnostic}: unexpected host observation {result!r}")
    if read_artifact(project) != project_bytes or marker.exists() or any(output.iterdir()):
        raise ValueError(f"{project.name} / {diagnostic}: startup changed the project, launched the Tool or wrote output")
    return {"diagnostic": result["diagnostic"], "status": result["status"], "undoDepth": result["undoDepth"],
            "workingSha256": sha256(project_bytes), "toolLaunchMarker": False, "outputFiles": []}


def check_accepted_case(project, source, output, marker, result, host, *, sqlite=False):
    state = read_artifact(project)
    if result.get("status") != "committed-and-undone" or state != source or read_artifact(marker) != b"":
        raise ValueError(f"{project.name} / {host}: expected Tool launch, commit and exact Undo")
    extension = project.suffix
    core = json.loads(verify_saved(source, source, extension, bounded=True))
    wire, outputs = case_files(extension, APPLY)
    if sqlite:
        outputs += (CHECKPOINT_FILE,)
    if {item.name for item in output.iterdir()} != set((*wire, *outputs)):
        raise ValueError(f"{project.name} / {host}: unexpected edit artifacts")
    files = {name: read_artifact(output / name) for name in (*wire, *outputs)}
    check_wire(tuple(read_wire(files[name]) for name in wire), expected_wire(core, OPERATION, APPLY, False),
               host, extension, OPERATION, APPLY)
    check_project_outputs(files, state, result, core, source, extension, OPERATION, host, APPLY, bounded=True)
    if sqlite:
        check_sqlite_checkpoint(files[CHECKPOINT_FILE], APPLY, source, None, state)
    return {"status": result["status"], "undoDepth": verify_undo_depth(result, APPLY),
            "previewUndoDepth": result["previewUndoDepth"], "workingSha256": sha256(state),
            "toolLaunchMarker": True, "outputFiles": {name: sha256(content) for name, content in files.items()}}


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


def fixture_projects():
    core, _, ostfp = load_fixture_inputs()
    return {"ostf": json_bytes(core), "ostfp": ostfp}


def verify_retained(report, root, projects, *, sqlite=False):
    if report.get("reportVersion") != 1 or report.get("suite") != "draft-tools-startup":
        raise ValueError("unsupported startup report")
    matrix = [(extension, scenario) for extension in projects for scenario in SCENARIOS]
    for row, (extension, scenario) in zip(report["cases"], matrix, strict=True):
        if (row["format"], row["case"]) != (extension, scenario):
            raise ValueError("startup report case order or identity does not match the fixture")
        original = read_artifact(root / f"original.{extension}")
        if original != projects[extension]:
            raise ValueError(f"retained {extension} input differs from the fixture")
        for side, host in SIDES.items():
            directory = root / f"{extension}-{scenario}-{side}"
            result = json.loads(read_artifact(directory / "observation.json"))
            observed = check_case(directory / f"working.{extension}", original, directory / "output",
                                  directory / "tool-started", result, None if scenario == APPLY else scenario, host,
                                  sqlite=sqlite and side == "adapter")
            if observed != row[side]:
                raise ValueError(f"{extension} / {scenario} / {side}: retained evidence differs from the report")
    return len(matrix)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--host-adapter", type=Path)
    parser.add_argument("--adapter-script", type=Path, help="Script passed as the first argument to the adapter")
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build")
    reports = parser.add_mutually_exclusive_group(required=True)
    reports.add_argument("--evidence", type=Path)
    reports.add_argument("--verify-evidence", type=Path)
    parser.add_argument("--artifacts", type=Path)
    parser.add_argument("--require-sqlite-checkpoint", action="store_true")
    args = parser.parse_args()
    projects = fixture_projects()
    if args.verify_evidence:
        if not args.artifacts or args.host_adapter or args.adapter_script or args.adapter_arg or args.host_build:
            parser.error("--verify-evidence requires --artifacts and accepts no adapter options")
        report = json.loads(read_artifact(args.verify_evidence.resolve(strict=True)))
        if args.require_sqlite_checkpoint and report.get("adapterStorage") != "sqlite":
            parser.error("the report does not cover a SQLite adapter")
        count = verify_retained(report, args.artifacts.resolve(strict=True), projects,
                                sqlite=report.get("adapterStorage") == "sqlite")
        print(f"Verified retained artifacts for {count} paired startup and editing cases")
        return
    if not args.host_adapter or not args.host_build:
        parser.error("--evidence requires --host-adapter and --host-build")
    if args.artifacts:
        args.artifacts.mkdir()
        args.artifacts = args.artifacts.resolve(strict=True)
        for extension, data in projects.items():
            (args.artifacts / f"original.{extension}").write_bytes(data)
    script = args.adapter_script.resolve(strict=True) if args.adapter_script else None
    adapter = [args.host_adapter.resolve(strict=True), *([script] if script else []), *args.adapter_arg]
    results = []
    with TemporaryDirectory() as folder:
        root = Path(folder).resolve(strict=True)
        for extension, data in projects.items():
            for scenario in SCENARIOS:
                diagnostic = None if scenario == APPLY else scenario
                prefix = f"{extension}-{scenario}"
                project = f"working.{extension}"
                row = {"format": extension, "case": scenario}
                for side, host in SIDES.items():
                    folder_name = f"{prefix}-{side}"
                    command = HOSTS["js"] if side == "reference" else adapter
                    retained = args.artifacts / folder_name if args.artifacts else None
                    row[side] = observe_case(command, root / folder_name, project, data, diagnostic, host, retained,
                                             sqlite=args.require_sqlite_checkpoint and side == "adapter")
                results.append(row)
    report = {"reportVersion": 1, "suite": "draft-tools-startup", "hostBuild": args.host_build,
              "adapterSha256": sha256(adapter[0].read_bytes()), "cases": results}
    if script:
        report["adapterScriptSha256"] = sha256(script.read_bytes())
    if args.require_sqlite_checkpoint:
        report["adapterStorage"] = "sqlite"
    with args.evidence.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(f"{len(results)} paired startup and editing cases")


if __name__ == "__main__":
    main()
