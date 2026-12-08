"""Check that both reference hosts validate the declared offer before launch and allow narrowing."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check import HERE, HOSTS, check_committed_score, fixture_selection, load_fixture_inputs


def check_refused_offers(root, observed, projects):
    valid = json.dumps(observed).encode("utf-8")
    velocity = next(row for row in observed["operations"] if row["operation"] == "edit-note-velocity")
    duplicated = observed | {"operations": [*observed["operations"], velocity]}
    ineligible = {
        "no-shared-revision": observed | {"revisions": [2]},
        "no-selected-operation": observed | {"operations": [row for row in observed["operations"] if row != velocity]},
        "wrong-target": observed | {"operations": [velocity | {"target": "harmony-range"}]},
        "missing-host-feature": observed | {
            "operations": [velocity | {"requiredHostFeatures": ["edit-transaction", "automation"]}],
        },
    }
    runtime_offers = (
        ("removed-host-feature", {"operations": [velocity | {"requiredHostFeatures": []}]},
         "capability-mismatch"),
        ("added-revision", {"revisions": [*observed["revisions"], 99]}, "capability-mismatch"),
        ("added-host-requirement", ineligible["missing-host-feature"], "unavailable"),
    )
    cases = (
        ("invalid", b'{"revisions":[]}', "rejected", "SDK.INVALID_STRUCTURE", None),
        ("oversized", valid.ljust(65537), "rejected", "SDK.RESOURCE_LIMIT", None),
        ("duplicate", json.dumps(duplicated).encode("utf-8"), "capability-mismatch", None, None),
        *((label, json.dumps(offer).encode("utf-8"), "prelaunch-unavailable", None, None)
          for label, offer in ineligible.items()),
        *((label, valid, status, None, json.dumps(observed | change))
          for label, change, status in runtime_offers),
    )
    probe = (
        "from pathlib import Path; import sys; assert sys.argv[3:] == ['describe']; "
        "Path(sys.argv[1]).open('xb').close(); sys.stdout.buffer.write(sys.argv[2].encode('utf-8'))"
    )
    for label, offer, status, diagnostic, live in cases:
        for extension, source in projects.items():
            for host, command in HOSTS.items():
                directory = root / f"{label}-{host}{extension}"
                directory.mkdir()
                marker = directory / "tool-started"
                working = directory / ("work" + extension)
                working.write_bytes(source)
                advertised = directory / "offer.json"
                advertised.write_bytes(offer)
                selection = fixture_selection("edit-note-velocity", "commit", False) | {
                    "stdioToolCommand": [sys.executable, "-c", probe, str(marker), live or "{}"],
                    "advertisedDescription": str(advertised), "recordDescription": True,
                }
                case = directory / "case.json"
                case.write_text(json.dumps(selection), encoding="utf-8")
                result = json.loads(subprocess.check_output([*command, working, case, directory], timeout=35))
                assert result["status"] == status and result.get("diagnostic") == diagnostic, result
                assert result["undoDepth"] == [0, 0, 0] and working.read_bytes() == source
                expected = {working, advertised, case}
                if status == "prelaunch-unavailable" or live is not None:
                    recorded_offer = directory / "advertised-description.json"
                    assert recorded_offer.read_bytes() == offer
                    expected.add(recorded_offer)
                if live is not None:
                    recorded_live = directory / "description.json"
                    assert recorded_live.read_bytes() == live.encode("utf-8")
                    expected.update({marker, recorded_live})
                assert set(directory.iterdir()) == expected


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
        check_refused_offers(root, observed, {".ostf": source, ".ostfp": package})
    print("Both reference hosts committed and undid a velocity edit after legitimate capability narrowing.")
    print("Twelve invalid and sixteen incompatible prelaunch offers left the Tool unstarted and the project and Undo unchanged.")
    print("Twelve live offers stopped before a proposal and retained the advertised and actual capability bytes.")


if __name__ == "__main__":
    main()
