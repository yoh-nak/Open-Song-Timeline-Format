"""Independent consumer of the installed ostf-score-edit command."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from hashlib import sha256
from importlib.metadata import distributions
import json
import os
from pathlib import Path
import sqlite3
import subprocess
from tempfile import TemporaryDirectory

import check


def verify(directory, cli, core, demo, operation, extension):
    directory.mkdir()
    source = json.dumps(core, ensure_ascii=False, indent=1).encode() + b"\n"
    if extension == ".ostfp":
        source = check.make_project(source, demo)
    original = directory / ("original" + extension)
    original.write_bytes(source)
    db = directory / "workspace.sqlite"

    def run(action, *args):
        result = subprocess.run([*cli, action, db, *args], cwd=directory, capture_output=True, timeout=45)
        assert result.returncode in (0, 1) and result.stdout, (action, result.stderr)
        reply = json.loads(result.stdout)
        assert (reply["status"] == "rejected") == bool(result.returncode)
        return reply

    initial = run("init", original)
    assert initial["status"] == "opened" and initial["sha256"] == sha256(source).hexdigest(), initial
    request = directory / "proposal.json"
    _, proposal = check.expected_wire(core, operation, "commit", None)
    request.write_text(json.dumps(proposal), encoding="utf8")
    args = [operation, request, "--base", initial["base"]]
    if operation == "edit-scale":
        args.extend(["--ticks", "480", "960"])
    else:
        args.extend(["--track", check.TARGET["trackId"], "--clip", check.TARGET["clipId"],
                     "--note", proposal[0]["noteId"]])
        if operation == "split-notes":
            args.extend(["--new-id", "reserved.note"])
    preview = run("preview", *args)
    assert preview["status"] == "preview" and preview["proposal"] == proposal, preview
    apply = [*args, "--approve", preview["approval"]]
    if operation == "edit-note-velocity":
        assert preview["selection"]["noteIds"] == [proposal[0]["noteId"]]
        request.write_text(json.dumps([{**proposal[0], "after": proposal[0]["before"]}]), encoding="utf8")
        assert run("preview", *args)["status"] == "unchanged"
        request.write_text(json.dumps([{**proposal[0], "after": 91}]), encoding="utf8")
        assert run("apply", *apply)["diagnostic"] == "SDK.STALE_ARTIFACT"
        request.write_text(json.dumps(proposal), encoding="utf8")
        with closing(sqlite3.connect(db)) as conn:
            conn.execute("CREATE TRIGGER interrupt AFTER UPDATE ON score_v1 BEGIN SELECT RAISE(ABORT,'stop'); END")
        assert run("apply", *apply)["status"] == "rejected"
        with closing(sqlite3.connect(db)) as conn:
            conn.execute("DROP TRIGGER interrupt")
    assert run("status")["base"] == initial["base"]
    with ThreadPoolExecutor(max_workers=2) as pool:
        replies = list(pool.map(lambda _: run("apply", *apply), range(2)))
    saved, = [reply for reply in replies if reply["status"] == "saved"]
    stale, = [reply for reply in replies if reply["status"] == "rejected"]
    assert stale["diagnostic"] == "SDK.STALE_ARTIFACT"
    assert saved["revision"] == 2 and saved["canUndo"] and saved["sha256"] == preview["outputSha256"]
    target = directory / ("saved" + extension)
    assert run("export", target, "--base", saved["base"])["status"] == "exported"
    assert sha256(target.read_bytes()).hexdigest() == saved["sha256"]
    score = check.verify_saved(target.read_bytes(), source, extension)
    assert json.loads(score) == check.expected_edit(core, operation, "py", "reserved.note")
    assert run("undo", "--base", initial["base"])["diagnostic"] == "SDK.STALE_ARTIFACT"
    undone = run("undo", "--base", saved["base"])
    assert undone["revision"] == 3 and not undone["canUndo"] and undone["sha256"] == initial["sha256"]
    assert run("apply", *apply)["diagnostic"] == "SDK.STALE_ARTIFACT"
    restored = directory / ("restored" + extension)
    assert run("export", restored, "--base", undone["base"])["status"] == "exported"
    assert restored.read_bytes() == original.read_bytes() == source
    assert run("export", target, "--base", undone["base"])["status"] == "rejected"
    assert sha256(target.read_bytes()).hexdigest() == saved["sha256"]
    print(operation, extension, "preview, simultaneous save, reopen, stale rejection and exact Undo passed", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    site = Path(os.environ["OSTF_TEST_INSTALLED_PYTHON"])
    entry, = [e for package in distributions(path=[str(site)]) for e in package.entry_points
              if e.group == "console_scripts" and e.name == "ostf-score-edit"]
    assert entry.value == "ostf_sdk._score_edit_cli:main"
    # Run the generated console script with only the installed package on PYTHONPATH.
    launcher, = site.rglob("ostf-score-edit.exe" if os.name == "nt" else "ostf-score-edit")
    os.environ["PYTHONPATH"] = str(site)
    command = [launcher]
    core, _, demo = check.load_fixture_inputs()
    with TemporaryDirectory() as root:
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(verify, Path(root) / (action + ext), command, core, demo, action, ext)
                    for action in check.OPERATIONS for ext in check.FORMATS]
            for job in jobs:
                job.result()
