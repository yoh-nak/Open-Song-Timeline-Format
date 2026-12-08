"""Check an external host command against the draft framed Tool startup cases."""

from argparse import ArgumentParser
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check import (
    HOSTS, case_files, check_project_outputs, check_wire, expected_wire, fixture_selection,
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


def observe_case(command, root, project_name, project_bytes, diagnostic, host):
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
    if accepted:
        return check_accepted_case(project, project_bytes, output, marker, result, host)
    if (result.get("status") != "connection-failed" or result.get("diagnostic") != diagnostic
            or result.get("undoDepth") != [0, 0, 0]):
        raise ValueError(f"{project_name} / {diagnostic}: unexpected host observation {result!r}")
    if project.read_bytes() != project_bytes or marker.exists() or any(output.iterdir()):
        raise ValueError(f"{project_name} / {diagnostic}: startup changed the project, launched the Tool or wrote output")
    return {"diagnostic": result["diagnostic"], "status": result["status"], "undoDepth": result["undoDepth"],
            "workingSha256": sha256(project_bytes), "toolLaunchMarker": False, "outputFiles": []}


def check_accepted_case(project, source, output, marker, result, host):
    state = project.read_bytes()
    if result.get("status") != "committed-and-undone" or state != source or not marker.is_file():
        raise ValueError(f"{project.name} / {host}: expected Tool launch, commit and exact Undo")
    extension = project.suffix
    core = json.loads(verify_saved(source, source, extension, bounded=True))
    wire, outputs = case_files(extension, APPLY)
    files = {name: read_artifact(output / name) for name in (*wire, *outputs)}
    check_wire(tuple(read_wire(files[name]) for name in wire), expected_wire(core, OPERATION, APPLY, False),
               host, extension, OPERATION, APPLY)
    check_project_outputs(files, state, result, core, source, extension, OPERATION, host, APPLY, bounded=True)
    return {"status": result["status"], "undoDepth": verify_undo_depth(result, APPLY),
            "previewUndoDepth": result["previewUndoDepth"], "workingSha256": sha256(state),
            "toolLaunchMarker": True, "outputFiles": {name: sha256(content) for name, content in files.items()}}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--host-adapter", type=Path, required=True)
    parser.add_argument("--adapter-script", type=Path, help="Script passed as the first argument to the adapter")
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build", required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    args = parser.parse_args()
    script = args.adapter_script.resolve(strict=True) if args.adapter_script else None
    adapter = [args.host_adapter.resolve(strict=True), *([script] if script else []), *args.adapter_arg]
    core, _, ostfp = load_fixture_inputs()
    results = []
    with TemporaryDirectory() as folder:
        root = Path(folder)
        for extension, data in (("ostf", json_bytes(core)), ("ostfp", ostfp)):
            for diagnostic in (*DIAGNOSTICS, None):
                scenario = diagnostic or APPLY
                prefix = f"{extension}-{scenario}"
                project = f"working.{extension}"
                baseline = observe_case(HOSTS["js"], root / (prefix + "-reference"), project, data, diagnostic, "js")
                observed = observe_case(adapter, root / (prefix + "-adapter"), project, data, diagnostic, "adapter")
                results.append({"format": extension, "case": scenario,
                                "reference": baseline, "adapter": observed})
    report = {"reportVersion": 1, "suite": "draft-tools-startup", "hostBuild": args.host_build,
              "adapterSha256": sha256(adapter[0].read_bytes()), "cases": results}
    if script:
        report["adapterScriptSha256"] = sha256(script.read_bytes())
    with args.evidence.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(f"{len(results)} paired startup and editing cases")


if __name__ == "__main__":
    main()
