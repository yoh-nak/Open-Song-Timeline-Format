"""Check an external host command against the draft framed Tool startup cases."""

from argparse import ArgumentParser
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check import HOSTS, fixture_selection, load_fixture_inputs, sha256
from check_discovered_tool_approval import identify_selected_tool
from draft_stdio import json_bytes
from resolve_approved_tool_startup import APPROVAL_BOUNDS
from scan_discovery_layout import scan_roots
from select_discovered_tool import select_tool
from test_draft_stdio import TARGET, TARGET_ARCH, TARGET_PLATFORM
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


def observe_startup(command, root, project_name, project_bytes, diagnostic):
    root.mkdir()
    manifest = install(root / "installed", "1.2.0",
                       target=entry("bin/tool.py", platform=TARGET_PLATFORM, arch=TARGET_ARCH))
    executable = manifest.parent / "bin" / "tool.py"
    executable.write_bytes(FIXTURE)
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
    mode = "preview-apply" if has_transaction else "unavailable"
    marker = root / "tool-started"
    framed = {"candidate": candidate, "reference": saved, "approval": approval,
              "interpreter": sys.executable, "fixtureArgs": [str(marker)]}
    case = root / "case.json"
    case.write_bytes(json_bytes(fixture_selection("edit-note-velocity", mode, False) | {"framedTool": framed}))
    project = root / project_name
    project.write_bytes(project_bytes)
    output = root / "output"
    output.mkdir()
    result = json.loads(subprocess.check_output([*command, project, case, output], timeout=35))
    if (result.get("status") != "connection-failed" or result.get("diagnostic") != diagnostic
            or result.get("undoDepth") != [0, 0, 0]):
        raise ValueError(f"{project_name} / {diagnostic}: unexpected host observation {result!r}")
    if project.read_bytes() != project_bytes or marker.exists() or any(output.iterdir()):
        raise ValueError(f"{project_name} / {diagnostic}: startup changed the project, launched the Tool or wrote output")
    return {"diagnostic": result["diagnostic"], "status": result["status"], "undoDepth": result["undoDepth"],
            "workingSha256": sha256(project_bytes), "toolLaunchMarker": False, "outputFiles": []}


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
            for diagnostic in DIAGNOSTICS:
                prefix = f"{extension}-{diagnostic}"
                project = f"working.{extension}"
                baseline = observe_startup(HOSTS["js"], root / (prefix + "-reference"), project, data, diagnostic)
                observed = observe_startup(adapter, root / (prefix + "-adapter"), project, data, diagnostic)
                results.append({"format": extension, "case": diagnostic,
                                "reference": baseline, "adapter": observed})
    report = {"reportVersion": 1, "suite": "draft-tools-startup", "hostBuild": args.host_build,
              "adapterSha256": sha256(adapter[0].read_bytes()), "cases": results}
    if script:
        report["adapterScriptSha256"] = sha256(script.read_bytes())
    with args.evidence.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(f"{len(results)} paired startup cases")


if __name__ == "__main__":
    main()
