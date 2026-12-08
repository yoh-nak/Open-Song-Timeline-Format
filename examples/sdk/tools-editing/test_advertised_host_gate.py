"""Check that both reference hosts validate the declared offer before launch and allow narrowing."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check import HERE, HOSTS, check_committed_score, fixture_selection, load_fixture_inputs


def check_rejected_before_launch(root, observed, projects):
    marker = root / "tool-started"
    valid = json.dumps(observed).encode("utf-8")
    duplicated = observed | {"operations": [*observed["operations"], observed["operations"][0]]}
    cases = (
        ("invalid", b'{"revisions":[]}', "rejected", "SDK.INVALID_STRUCTURE"),
        ("oversized", valid.ljust(65537), "rejected", "SDK.RESOURCE_LIMIT"),
        ("duplicate", json.dumps(duplicated).encode("utf-8"), "capability-mismatch", None),
    )
    probe = "from pathlib import Path; import sys; Path(sys.argv[1]).touch(); print('{}')"
    for label, offer, status, diagnostic in cases:
        for extension, source in projects.items():
            for host, command in HOSTS.items():
                directory = root / f"{label}-{host}{extension}"
                directory.mkdir()
                working = directory / ("work" + extension)
                working.write_bytes(source)
                advertised = directory / "offer.json"
                advertised.write_bytes(offer)
                selection = fixture_selection("edit-note-velocity", "commit", False) | {
                    "stdioToolCommand": [sys.executable, "-c", probe, str(marker)],
                    "advertisedDescription": str(advertised), "recordDescription": True,
                }
                case = directory / "case.json"
                case.write_text(json.dumps(selection), encoding="utf-8")
                result = json.loads(subprocess.check_output([*command, working, case, directory], timeout=35))
                assert result["status"] == status and result.get("diagnostic") == diagnostic, result
                assert result["undoDepth"] == [0, 0, 0] and working.read_bytes() == source
                assert not marker.exists() and set(directory.iterdir()) == {working, advertised, case}


def main():
    core, _, package = load_fixture_inputs()
    source = json.dumps(core, ensure_ascii=False).encode("utf-8")
    tool = HERE / "tool.mjs"
    observed = json.loads(subprocess.check_output(["node", tool, "describe"], timeout=15))
    advertised = observed | {"revisions": [*observed["revisions"], 3]}
    with TemporaryDirectory(prefix="ostf-advertised-guard-") as temporary:
        root = Path(temporary)
        offer = root / "advertised.json"
        offer.write_text(json.dumps(advertised), encoding="utf-8")
        selection = fixture_selection("edit-note-velocity", "commit", False) | {
            "stdioTool": str(tool), "advertisedDescription": str(offer), "recordDescription": True,
        }
        case = root / "case.json"
        case.write_text(json.dumps(selection), encoding="utf-8")
        for host, command in HOSTS.items():
            directory = root / host
            directory.mkdir()
            working = directory / "work.ostf"
            working.write_bytes(source)
            result = json.loads(subprocess.check_output([*command, working, case, directory], timeout=35))
            assert result["status"] == "committed-and-undone" and result["undoDepth"] == [0, 1, 0], result
            assert working.read_bytes() == source
            assert json.loads((directory / "description.json").read_bytes()) == observed
            check_committed_score((directory / "saved.ostf").read_bytes(), (directory / "reopened.ostf").read_bytes(),
                                  core, source, ".ostf", "edit-note-velocity", host)
        check_rejected_before_launch(root, observed, {".ostf": source, ".ostfp": package})
    print("Both reference hosts committed and undid a velocity edit after legitimate capability narrowing.")
    print("Twelve invalid prelaunch offers left the Tool unstarted and the project and Undo unchanged.")


if __name__ == "__main__":
    main()
