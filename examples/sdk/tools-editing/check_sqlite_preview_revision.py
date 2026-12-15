# SPDX-License-Identifier: MIT
"""Verify that a Tool preview expires even when another editor restores the original bytes."""

from argparse import ArgumentParser
import json
from pathlib import Path
import platform
import sys

from check import (
    FORMATS, OPERATIONS, check_project_outputs, check_sqlite_rows, fixture_selection,
    load_fixture_inputs, make_project, read_artifact, sha256, verify_saved,
)
from host import SqliteProject, run
from preflight_editing_profile import sdk


class CompetingHost(SqliteProject):
    """Inject two saves from an independent store connection just before the first Apply."""

    def __init__(self, output, original, competitor):
        super().__init__(output)
        self.output = output
        self.original = original
        self.competitor = competitor
        self.injected = False

    def write(self, namespace, revision, data):
        if namespace == "project" and revision is not None and not self.injected:
            peer = SqliteProject(self.output)
            assert peer.read().bytes.copy_bytes() == self.original
            self.retain("before.sqlite")
            changed = peer.write(namespace, revision, self.competitor)
            assert changed.state == "saved"
            self.retain("changed.sqlite")
            restored = peer.write(namespace, changed.revision, self.original)
            assert restored.state == "saved"
            self.injected = True
        return super().write(namespace, revision, data)

    def retain(self, filename):
        (self.output / filename).write_bytes(read_artifact(self.database))


def run_case(folder, extension, operation, original, competitor):
    folder.mkdir()
    working = folder / ("work" + extension)
    working.write_bytes(original)
    (folder / ("competitor" + extension)).write_bytes(competitor)
    selection = fixture_selection(operation, "preview-apply", False)
    selection["stdioToolCommand"] = [sys.executable, str(Path(__file__).with_name("tool.py"))]
    database = CompetingHost(folder, original, competitor)
    stale = {}
    stale["status"] = run(working, selection, folder, stale, database)
    assert database.injected
    database.retain("after-refusal.sqlite")
    fresh_dir = folder / "fresh"
    fresh_dir.mkdir()
    fresh = {}
    fresh["status"] = run(working, selection, fresh_dir, fresh, SqliteProject(folder), reopen=True)
    (folder / "host-observations.json").write_text(json.dumps({"stale": stale, "fresh": fresh}), encoding="utf-8")


def verify_case(folder, extension, operation, core, edited, demo):
    names = {
        "work" + extension, "competitor" + extension, "before.sqlite", "changed.sqlite", "after-refusal.sqlite",
        "host.sqlite", "host-observations.json", "preview" + extension, "preview-working" + extension,
        "request.json", "proposal.json",
    }
    assert {file.name for file in folder.iterdir()} == names | {"fresh"}, "Unexpected stale preview output"
    files = {name: read_artifact(folder / name) for name in sorted(names)}
    original, competitor = files["work" + extension], files["competitor" + extension]
    assert json.loads(verify_saved(original, demo, extension, bounded=True)) == core
    assert json.loads(verify_saved(competitor, demo, extension, bounded=True)) == edited
    assert original != competitor
    observations = json.loads(files["host-observations.json"])
    stale, fresh = observations["stale"], observations["fresh"]
    assert stale["status"] == "stale" and fresh["status"] == "committed-and-undone"
    assert (stale["expectedProjectRevision"], stale["currentProjectRevision"]) == ("1", "3")
    for name, revision, state in (("before.sqlite", 1, original), ("changed.sqlite", 2, competitor),
                                  ("after-refusal.sqlite", 3, original), ("host.sqlite", 5, original)):
        check_sqlite_rows(files[name], revision, state)
    check_project_outputs(files, original, stale, core, original, extension, operation, "py", "preview-stale", bounded=True)
    fresh_names = ("preview" + extension, "preview-working" + extension, "saved" + extension, "reopened.ostf",
                   "request.json", "proposal.json")
    assert {file.name for file in (folder / "fresh").iterdir()} == set(fresh_names)
    fresh_files = {name: read_artifact(folder / "fresh" / name) for name in fresh_names}
    check_project_outputs(fresh_files, original, fresh, core, original, extension, operation, "py", "preview-apply", bounded=True)
    for name in ("request.json", "proposal.json", "preview" + extension):
        assert files[name] == fresh_files[name], f"Tool bytes changed on fresh preview: {name}"
    evidence = {**files, **{f"fresh/{name}": payload for name, payload in fresh_files.items()}}
    return {"format": extension, "operation": operation, "expectedRevision": 1, "refusedAtRevision": 3,
            "freshUndoRevision": 5, "originalSha256": sha256(original), "sameProposal": True,
            "artifactSha256": {name: sha256(payload) for name, payload in evidence.items()}}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    core, edited, demo = load_fixture_inputs()
    output = args.output
    if not args.verify:
        output.mkdir()
    outcomes = []
    for extension in FORMATS:
        original, competitor = (json.dumps(row, ensure_ascii=False).encode("utf-8") for row in (core, edited))
        if extension == ".ostfp":
            original, competitor = (make_project(data, demo) for data in (original, competitor))
        for operation in OPERATIONS:
            folder = output / (operation + extension)
            if not args.verify:
                run_case(folder, extension, operation, original, competitor)
            outcomes.append(verify_case(folder, extension, operation, core, edited, demo))
    report = {"format": "OSTF-Tools-Sqlite-Preview-Revision-1", "scope": "reference-sqlite-host", "cases": outcomes}
    environment = {"os": platform.system(), "architecture": platform.machine(), "sdkVersion": sdk.SDK_VERSION}
    if args.verify:
        saved = json.loads(read_artifact(output / "report.json"))
        observed = saved.pop("environment", None)
        assert isinstance(observed, dict) and observed.keys() == environment.keys()
        assert all(isinstance(value, str) and value for value in observed.values())
        assert saved == report, "The retained revision report differs."
    else:
        report["environment"] = environment
        (output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(outcomes)} SQLite preview revision cases.")


if __name__ == "__main__":
    main()
