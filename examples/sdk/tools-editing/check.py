"""Run the same transport-neutral Tool against two independent SDK host samples."""

import argparse
from contextlib import closing
import copy
import hashlib
from io import BytesIO
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
DEMO = HERE.parents[1] / "6.0"
OPERATIONS = ("edit-note-velocity", "split-notes", "edit-scale")
HOSTS = {
    "js": ("node", HERE / "host.mjs"),
    "py": (sys.executable, HERE / "host.py"),
}
CASES = (
    ("commit", "committed-and-undone"),
    ("invalid", "rejected"),
    ("stale", "stale"),
    ("decline", "declined"),
    ("unavailable", "unavailable"),
)
TARGET = {"trackId": "lite.melody", "clipId": "lite.clip.2"}


def make_project(core, original_project):
    buffer = BytesIO()
    with ZipFile(BytesIO(original_project)) as demo, ZipFile(buffer, "w") as output:
        manifest = json.loads(demo.read("manifest.json"))
        manifest["score"]["sha256"] = hashlib.sha256(core).hexdigest()
        output.writestr("mimetype", demo.read("mimetype"))
        output.writestr("manifest.json", json.dumps(manifest).encode())
        output.writestr(manifest["score"]["path"], core)
    return buffer.getvalue()


def expected_edit(core, operation, host):
    expected = copy.deepcopy(core)
    notes = expected["tracks"][0]["clips"][1]["notes"]
    if operation == "edit-note-velocity":
        notes[0]["velocity"] = 90
    elif operation == "split-notes":
        original = notes[0]
        notes[:1] = [
            {**original, "start": 0, "duration": 480, "velocity": 72},
            {**original, "id": f"{host}.split.1", "start": 960, "duration": 960, "velocity": 88},
        ]
    else:
        expected["harmony"]["scales"].append({
            "id": "profile.scale", "start": 480, "duration": 480,
            "tonic": {"step": "A", "alter": 0}, "intervals": [0, 2, 3, 5, 7, 8, 10],
        })
    return expected


def run_pair(root, source, competitor, core, extension, operation, mode, expected_status, native=None):
    wire = []
    for host, command in HOSTS.items():
        directory = root / (host + extension + "-" + operation + "-" + mode)
        directory.mkdir()
        working = directory / ("work" + extension)
        working.write_bytes(source)
        configuration = {
            "operation": operation, "mode": mode, "target": TARGET,
            "noteIds": ["lite.note.2.2", "lite.note.2.1"],
            "startTick": 480, "endTick": 960,
        }
        if native:
            configuration["native"] = [str(path) for path in native]
            if mode == "decline":
                configuration["noteIds"] = ["lite.note.2.2"]
                configuration["startTick"], configuration["endTick"] = 1920, 2880
        if mode in {"stale", "undo-conflict"}:
            competing = directory / "concurrent"
            competing.write_bytes(competitor)
            configuration["concurrent" if mode == "stale" else "concurrentUndo"] = str(competing)
        case = directory / "case.json"
        case.write_text(json.dumps(configuration), encoding="utf-8")

        output = subprocess.check_output([*command, working, case, directory], timeout=35)
        result = json.loads(output)
        assert result["status"] == expected_status, (extension, operation, mode, host, result)
        if native and host == "py" and mode in {"commit", "stale", "undo-conflict"}:
            with closing(sqlite3.connect(directory / "host.sqlite")) as connection:
                rows = {name: (revision, data) for name, revision, data in connection.execute(
                    "SELECT namespace, revision, data FROM ostf_checkpoints"
                )}
            assert rows == {
                "unrelated": (1, b"unrelated project"),
                "project": {"stale": (2, competitor), "undo-conflict": (3, competitor), "commit": (3, source)}[mode],
            }
            assert working.read_bytes() == source
        else:
            assert working.read_bytes() == (competitor if mode in {"stale", "undo-conflict"} else source)
        if mode in {"commit", "undo-conflict"}:
            score = (directory / "reopened.ostf").read_bytes()
            assert json.loads(score) == expected_edit(core, operation, host), (extension, operation, host)
            saved = directory / ("saved" + extension)
            if extension == ".ostfp":
                with ZipFile(saved) as archive, ZipFile(BytesIO(source)) as before:
                    assert set(archive.namelist()) == set(before.namelist())
                    assert archive.read("mimetype") == before.read("mimetype")
                    manifest = json.loads(archive.read("manifest.json"))
                    assert archive.read(manifest["score"]["path"]) == score
                    original_manifest = json.loads(before.read("manifest.json"))
                    original_manifest["score"]["sha256"] = hashlib.sha256(score).hexdigest()
                    assert manifest == original_manifest
            else:
                assert saved.read_bytes() == score
        else:
            assert not (directory / ("saved" + extension)).exists()

        request, proposal = (directory / name for name in ("request.json", "proposal.json"))
        assert request.is_file() == (mode != "unavailable")
        assert proposal.is_file() == (mode not in {"unavailable", "decline"})
        wire.append(tuple(json.loads(path.read_bytes()) for path in (request, proposal) if path.is_file()))
    assert wire[0] == wire[1], (extension, operation, mode)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vst3", nargs=2, type=Path, metavar=("LOADER", "MODULE"))
    args = parser.parse_args()
    native = tuple(path.resolve(strict=True) for path in args.vst3) if args.vst3 else None
    core = json.loads((DEMO / "a-path-into-the-chorus.ostf").read_bytes())
    # Use the demo's exact notes and chords, with lyric editing dependencies excluded.
    del core["song"]["primaryLyricDocumentId"]
    core["lyrics"] = {key: [] for key in core["lyrics"]}
    original = json.dumps(core, ensure_ascii=False).encode("utf-8")
    edited = copy.deepcopy(core)
    edited["song"]["title"] += " (concurrent edit)"
    competitor = json.dumps(edited, ensure_ascii=False).encode("utf-8")
    demo = (DEMO / "a-path-into-the-chorus.ostfp").read_bytes()
    rows = 0
    with TemporaryDirectory(prefix="ostf-tools-editing-") as directory:
        root = Path(directory)
        for extension in (".ostf", ".ostfp"):
            package = extension == ".ostfp"
            base = make_project(original, demo) if package else original
            concurrent = make_project(competitor, demo) if package else competitor
            for operation in OPERATIONS:
                cases = list(CASES)
                if operation != "edit-scale":
                    cases.append(("noop", "noop"))
                cases.append(("conflict", "rejected"))
                if native:
                    cases = [case for case in cases if case[0] in {"commit", "stale", "decline", "unavailable"}]
                    cases.append(("undo-conflict", "undo-stale"))
                for mode, status in cases:
                    run_pair(root, base, concurrent, core, extension, operation, mode, status, native)
                    rows += 1
    tool_sha256 = hashlib.sha256((native[1] if native else HERE / "tool.mjs").read_bytes()).hexdigest()
    print(f"{rows} paired cases; {2 * rows} host outcomes; Tool SHA-256 {tool_sha256}")


if __name__ == "__main__":
    main()
