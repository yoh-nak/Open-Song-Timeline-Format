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


def expected_edit(core, operation, host, allocated_id=None):
    expected = copy.deepcopy(core)
    notes = expected["tracks"][0]["clips"][1]["notes"]
    if operation == "edit-note-velocity":
        notes[0]["velocity"] = 90
    elif operation == "split-notes":
        original = notes[0]
        notes[:1] = [
            {**original, "start": 0, "duration": 480, "velocity": 72},
            {**original, "id": allocated_id or f"{host}.split.1", "start": 960, "duration": 960, "velocity": 88},
        ]
    else:
        expected["harmony"]["scales"].append({
            "id": "profile.scale", "start": 480, "duration": 480,
            "tonic": {"step": "A", "alter": 0}, "intervals": [0, 2, 3, 5, 7, 8, 10],
        })
    return expected


def sha256(content):
    return hashlib.sha256(content).hexdigest()


def verify_saved(content, source, extension):
    if extension == ".ostf":
        return content
    with ZipFile(BytesIO(content)) as archive, ZipFile(BytesIO(source)) as before:
        assert sorted(archive.namelist()) == sorted(before.namelist())
        original = json.loads(before.read("manifest.json"))
        score_path = original["score"]["path"]
        for path in set(before.namelist()) - {"manifest.json", score_path}:
            assert archive.read(path) == before.read(path), path
        score = archive.read(score_path)
        original["score"]["sha256"] = sha256(score)
        assert json.loads(archive.read("manifest.json")) == original
        return score


def split_id(reopened, original):
    old_ids = {note["id"] for track in original["tracks"] for clip in track["clips"] for note in clip["notes"]}
    ids = [note["id"] for track in reopened["tracks"] for clip in track["clips"] for note in clip["notes"]]
    assert all(isinstance(identifier, str) and identifier for identifier in ids)
    assert len(ids) == len(set(ids)) and old_ids <= set(ids)
    added = set(ids) - old_ids
    assert len(added) == 1
    return added.pop()


def verify_undo_depth(observation, mode):
    depth = observation["undoDepth"]
    assert isinstance(depth, list) and len(depth) == 3
    assert all(type(value) is int and value >= 0 for value in depth)
    before, after_attempt, after_undo = depth
    assert after_attempt == before + int(mode in {"commit", "undo-conflict"})
    assert after_undo == (before if mode == "commit" else after_attempt)
    return depth


def run_pair(root, source, competitor, core, extension, operation, mode, expected_status, native=None, adapter=None):
    wire = []
    evidence = []
    hosts = {"js": HOSTS["js"], "adapter": adapter} if adapter else HOSTS
    for host, command in hosts.items():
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
        state = working.read_bytes()
        undo_depth = None
        if host == "adapter":
            undo_depth = verify_undo_depth(result, mode)
            expected_state = competitor if mode in {"stale", "undo-conflict"} else source
            assert json.loads(verify_saved(state, expected_state, extension)) == json.loads(
                verify_saved(expected_state, expected_state, extension)), (extension, operation, mode, "final export")
        elif native and host == "py" and mode in {"commit", "stale", "undo-conflict"}:
            with closing(sqlite3.connect(directory / "host.sqlite")) as connection:
                rows = {name: (revision, data) for name, revision, data in connection.execute(
                    "SELECT namespace, revision, data FROM ostf_checkpoints"
                )}
            assert rows == {
                "unrelated": (1, b"unrelated project"),
                "project": {"stale": (2, competitor), "undo-conflict": (3, competitor), "commit": (3, source)}[mode],
            }
            assert state == source
        else:
            assert state == (competitor if mode in {"stale", "undo-conflict"} else source)

        saved = directory / ("saved" + extension)
        reopened_path = directory / "reopened.ostf"
        if mode in {"commit", "undo-conflict"}:
            score = reopened_path.read_bytes()
            reopened = json.loads(score)
            new_id = split_id(reopened, core) if host == "adapter" and operation == "split-notes" else None
            assert reopened == expected_edit(core, operation, host, new_id), (extension, operation, host)
            committed = verify_saved(saved.read_bytes(), source, extension)
            if host == "adapter":
                assert json.loads(committed) == reopened
            else:
                assert committed == score
        else:
            assert not saved.exists() and not reopened_path.exists()

        request, proposal = (directory / name for name in ("request.json", "proposal.json"))
        assert request.is_file() == (mode != "unavailable")
        assert proposal.is_file() == (mode not in {"unavailable", "decline"})
        wire.append(tuple(json.loads(path.read_bytes()) for path in (request, proposal) if path.is_file()))
        observed = {
            "host": host, "status": result["status"], "workingSha256": sha256(state),
            "files": {path.name: sha256(path.read_bytes())
                      for path in (request, proposal, saved, reopened_path) if path.is_file()},
        }
        if undo_depth is not None:
            observed["undoDepth"] = undo_depth
        evidence.append(observed)
    assert wire[0] == wire[1], (extension, operation, mode)
    return {"format": extension, "operation": operation, "case": mode, "outcomes": evidence}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vst3", nargs=2, type=Path, metavar=("LOADER", "MODULE"))
    parser.add_argument("--host-adapter", type=Path, metavar="EXECUTABLE")
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build", help="Name and version of the implementation under test")
    parser.add_argument("--evidence", type=Path, help="Write a new evidence JSON file after all cases pass")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run the conformance checker without Python optimization.")
    if args.host_adapter and not (args.vst3 and args.host_build and args.evidence):
        parser.error("--host-adapter requires --vst3, --host-build and --evidence.")
    if not args.host_adapter and (args.adapter_arg or args.host_build):
        parser.error("--adapter-arg and --host-build require --host-adapter.")
    if args.evidence and args.evidence.exists():
        parser.error("The evidence file must not already exist.")
    adapter = (args.host_adapter.resolve(strict=True), *args.adapter_arg) if args.host_adapter else None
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
    rows = []
    input_identities = {}
    with TemporaryDirectory(prefix="ostf-tools-editing-") as directory:
        root = Path(directory)
        for extension in (".ostf", ".ostfp"):
            package = extension == ".ostfp"
            base = make_project(original, demo) if package else original
            concurrent = make_project(competitor, demo) if package else competitor
            input_identities[extension] = {"originalSha256": sha256(base), "competitorSha256": sha256(concurrent)}
            for operation in OPERATIONS:
                cases = list(CASES)
                if operation != "edit-scale":
                    cases.append(("noop", "noop"))
                cases.append(("conflict", "rejected"))
                if native:
                    cases = [case for case in cases if case[0] in {"commit", "stale", "decline", "unavailable"}]
                    cases.append(("undo-conflict", "undo-stale"))
                for mode, status in cases:
                    rows.append(run_pair(root, base, concurrent, core, extension, operation, mode, status,
                                         native, adapter))
    tool_sha256 = sha256((native[1] if native else HERE / "tool.mjs").read_bytes())
    if args.evidence:
        with args.evidence.open("x", encoding="utf-8") as output:
            json.dump({
                "kind": "OSTF-Tools-Editing-Host-Evidence",
                "testRevision": 1,
                "transport": "vst3" if native else "stdio",
                "toolSha256": tool_sha256,
                "loaderSha256": sha256(native[0].read_bytes()) if native else None,
                "checkerSha256": sha256(Path(__file__).read_bytes()),
                "adapterBuild": args.host_build,
                "adapterExecutableSha256": sha256(adapter[0].read_bytes()) if adapter else None,
                "inputs": input_identities,
                "cases": rows,
            }, output, indent=2, ensure_ascii=False)
            output.write("\n")
    print(f"{len(rows)} paired cases; {2 * len(rows)} host outcomes; Tool SHA-256 {tool_sha256}")


if __name__ == "__main__":
    main()
