"""Check that both reference hosts allow a legitimately narrowed Tool offer."""

import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from check import HERE, HOSTS, check_committed_score, fixture_selection, load_fixture_inputs


def main():
    core, _, _ = load_fixture_inputs()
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
    print("Both reference hosts committed and undid a velocity edit after legitimate capability narrowing.")


if __name__ == "__main__":
    main()
