"""Run the same transport-neutral Tool against two independent SDK host samples."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import copy
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import sqlite3
import stat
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
FORMATS = (".ostf", ".ostfp")
STDIO_TOOLS = {"javascript": HERE / "tool.mjs", "python": HERE / "tool.py"}
EXTERNAL_TOOL = "external-script"
CAPABILITY_TOOLS = {
    "unsupported-revision": HERE / "tool-without-shared-revision.mjs",
    "wrong-target": HERE / "tool-without-matching-target.mjs",
}
INVALID_DESCRIPTOR = "invalid-descriptor"
ADVERTISED_EXPANSION = "advertised-expansion"
DISCOVERY_TOOLS = CAPABILITY_TOOLS | {
    INVALID_DESCRIPTOR: HERE / "tool-with-invalid-descriptor.mjs",
    ADVERTISED_EXPANSION: HERE / "tool-with-unadvertised-operation.mjs",
}
NO_REQUEST_CASES = {"unavailable", *DISCOVERY_TOOLS}
INVALID_DESCRIPTOR_CODE = "SDK.INVALID_STRUCTURE"
DESCRIPTION_FILE = "description.json"
ADVERTISED_FILE = "advertised-description.json"
ADVERTISED_FIXTURE = HERE / "preflight-tool.json"
ADVERTISED_CASES = {"unsupported-revision", ADVERTISED_EXPANSION}
ARTIFACT_LIMIT = 4 * 1024 * 1024
COMMIT_CASES = {"commit", "undo-conflict", "preview-apply"}
PREVIEW_CASES = {"preview", "preview-apply", "preview-stale"}
STALE_COMMIT_CASES = {"stale", "preview-stale"}
COMPETING_CASES = STALE_COMMIT_CASES | {"undo-conflict"}
CHECKPOINT_FILE = "host.sqlite"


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


def verify_saved(content, source, extension, *, bounded=False):
    if extension == ".ostf":
        return content
    with ZipFile(BytesIO(content)) as archive, ZipFile(BytesIO(source)) as before:
        assert sorted(archive.namelist()) == sorted(before.namelist())
        if bounded:
            assert all(sum(member.file_size for member in bundle.infolist()) <= ARTIFACT_LIMIT
                       for bundle in (archive, before)), "Expanded project exceeds the evidence limit"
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
    assert after_attempt == before + int(mode in COMMIT_CASES)
    assert after_undo == (before if mode in {"commit", "preview-apply"} else after_attempt)
    return depth


def case_matrix(native, preview=False, preview_apply=False, undo_conflict=False, capability_refusal=False,
                descriptor_rejection=False, advertised_expansion=False, *, preview_stale=False):
    for extension in FORMATS:
        for operation in OPERATIONS:
            cases = list(CASES)
            if operation != "edit-scale":
                cases.append(("noop", "noop"))
            cases.append(("conflict", "rejected"))
            if native:
                cases = [case for case in cases if case[0] in {"commit", "stale", "decline", "unavailable"}]
            if native or undo_conflict:
                cases.append(("undo-conflict", "undo-stale"))
            if preview:
                cases.append(("preview", "previewed"))
            if preview_apply:
                cases.append(("preview-apply", "committed-and-undone"))
            if preview_stale:
                cases.append(("preview-stale", "stale"))
            if capability_refusal and operation == "edit-note-velocity":
                cases.extend((mode, "unavailable") for mode in CAPABILITY_TOOLS)
            if descriptor_rejection and operation == "edit-note-velocity":
                cases.append((INVALID_DESCRIPTOR, "rejected"))
            if advertised_expansion and operation == "edit-note-velocity":
                cases.append((ADVERTISED_EXPANSION, "capability-mismatch"))
            for mode, status in cases:
                yield extension, operation, mode, status


def case_directory(root, host, extension, operation, mode):
    return root / (host + extension + "-" + operation + "-" + mode)


def fixture_selection(operation, mode, native):
    selection = {"operation": operation, "mode": mode, "target": TARGET,
                 "noteIds": ["lite.note.2.2", "lite.note.2.1"], "startTick": 480, "endTick": 960}
    if native and mode == "decline":
        selection.update(noteIds=["lite.note.2.2"], startTick=1920, endTick=2880)
    return selection


def expected_wire(core, operation, mode, native):
    if mode in NO_REQUEST_CASES:
        return ()
    selection = fixture_selection(operation, mode, native)
    target = "harmony-range" if operation == "edit-scale" else "note-selection"
    if operation == "edit-scale":
        start, end = selection["startTick"], selection["endTick"]
        relevant = {name: [row for row in core["harmony"][name]
                           if row["start"] < end and row["start"] + row["duration"] > start]
                    for name in ("chords", "scales")}
        data = {"ppq": core["ppq"], "startTick": start, "endTick": end, **relevant}
    else:
        track = next(row for row in core["tracks"] if row["id"] == selection["target"]["trackId"])
        clip = next(row for row in track["clips"] if row["id"] == selection["target"]["clipId"])
        data = []
        for note in clip["notes"]:
            if note["id"] not in selection["noteIds"]:
                continue
            start = clip["start"] + note["start"]
            detail = ({"before": note.get("velocity")} if operation == "edit-note-velocity"
                      else {"startTick": start, "endTick": start + note["duration"]})
            data.append({"noteId": note["id"], **detail})
    request = {"revision": 1, "operation": operation, "target": target, "input": data}
    if mode == "decline":
        return (request,)

    edit = expected_edit(core, operation, "expected")
    if operation == "edit-scale":
        scale = edit["harmony"]["scales"][-1]
        if mode == "invalid":
            scale["start"] -= 1
        proposal = [scale, {**scale, "id": "profile.overlap"}] if mode == "conflict" else [scale]
    else:
        first, second = data
        edited_notes = edit["tracks"][0]["clips"][1]["notes"]
        if operation == "edit-note-velocity":
            proposal = [{**first, "after": first["before"] if mode == "noop" else edited_notes[0]["velocity"]}]
            if mode == "invalid":
                proposal.append({"noteId": "unselected", "before": 88, "after": 40})
            elif mode == "conflict":
                proposal.append({**second, "before": second["before"] - 1, "after": 40})
        else:
            strokes = [{"startTick": clip["start"] + note["start"],
                        "endTick": clip["start"] + note["start"] + note["duration"], "velocity": note["velocity"]}
                       for note in edited_notes[:2]]
            if mode == "invalid":
                strokes[1]["endTick"] += 1
            elif mode == "conflict":
                strokes[1]["startTick"] = first["startTick"] + 240
            proposal = [{"noteId": first["noteId"], "strokes": [] if mode == "noop" else strokes}]
    return request, proposal


def read_wire(content):
    def unique_object(pairs):
        result = dict(pairs)
        assert len(result) == len(pairs), "Duplicate key in Editing Profile wire data"
        return result

    def reject_constant(value):
        raise ValueError(f"Unexpected number in Editing Profile wire data: {value}")

    return json.loads(content, object_pairs_hook=unique_object, parse_constant=reject_constant)


def check_description(content, operation, mode):
    assert len(content) <= 65536, "Tool description exceeds the byte limit"
    description = read_wire(content)
    revisions = description.get("revisions") if isinstance(description, dict) else None
    operations = description.get("operations") if isinstance(description, dict) else None
    valid = (
        isinstance(revisions, list)
        and all(type(value) in (int, float) and 0 < value <= 2**53 - 1 and value == int(value) for value in revisions)
        and isinstance(operations, list)
        and all(
            isinstance(row, dict)
            and all(isinstance(row.get(key), str) and row[key] for key in ("operation", "target"))
            and isinstance(row.get("requiredHostFeatures"), list)
            and all(isinstance(feature, str) and feature for feature in row["requiredHostFeatures"])
            for row in operations
        )
    )
    if mode == INVALID_DESCRIPTOR:
        assert not valid, "Expected a structurally invalid Tool description"
        return
    assert valid, "Expected a valid Tool description"
    target = "harmony-range" if operation == "edit-scale" else "note-selection"
    features = set() if mode == "unavailable" else {"edit-transaction"}
    offered = 1 in revisions and any(
        row["operation"] == operation and row["target"] == target
        and set(row["requiredHostFeatures"]) <= features
        for row in operations
    )
    assert offered == (mode not in NO_REQUEST_CASES or mode == ADVERTISED_EXPANSION), (
        "Tool description disagrees with the expected eligibility"
    )


def check_advertised_description(directory, operation, mode):
    advertised = read_artifact(directory / ADVERTISED_FILE)
    assert advertised == ADVERTISED_FIXTURE.read_bytes(), "Recorded prelaunch description differs from the fixture"
    check_description(advertised, operation, "commit")
    if mode == ADVERTISED_EXPANSION:
        from preflight_editing_profile import preflight

        report = preflight(
            HERE / "preflight-host.json", directory / ADVERTISED_FILE,
            operation=operation, target="note-selection", features={"edit-transaction"},
            runtime_description=directory / DESCRIPTION_FILE, check_runtime_subset=True,
        )
        assert report["runtime"]["status"] == "eligible" and not report["requestEligible"]
        assert report["runtimeSubset"]["addedOperations"] == [
            {"operation": "edit-scale", "target": "harmony-range"},
        ], "Expected the Tool to advertise an additional runtime operation"
    return advertised


def same_wire_value(observed, expected):
    if isinstance(expected, dict):
        return isinstance(observed, dict) and observed.keys() == expected.keys() and all(
            same_wire_value(observed[key], value) for key, value in expected.items())
    if isinstance(expected, list):
        return isinstance(observed, list) and len(observed) == len(expected) and all(
            same_wire_value(left, right) for left, right in zip(observed, expected))
    if type(expected) in {int, float}:
        return type(observed) in {int, float} and observed == expected
    return type(observed) is type(expected) and observed == expected


def check_wire(observed, expected, host, extension, operation, mode):
    assert len(observed) == len(expected), (host, extension, operation, mode, "wire message count")
    for label, actual, wanted in zip(("request", "proposal"), observed, expected):
        assert same_wire_value(actual, wanted), (host, extension, operation, mode, label)


def check_edited_score(score, core, extension, operation, host):
    new_id = split_id(score, core) if host == "adapter" and operation == "split-notes" else None
    assert score == expected_edit(core, operation, host, new_id), (extension, operation, host)


def check_committed_score(saved, reopened, core, source, extension, operation, host, *, bounded=False):
    score = json.loads(reopened)
    check_edited_score(score, core, extension, operation, host)
    committed = verify_saved(saved, source, extension, bounded=bounded)
    if host == "adapter":
        assert json.loads(committed) == score
    else:
        assert committed == reopened


def check_project_outputs(files, state, observation, core, source, extension, operation, host, mode, *, bounded=False):
    if mode in PREVIEW_CASES:
        candidate = files["preview" + extension]
        assert files["preview-working" + extension] == source, (extension, operation, host, "preview changed working project")
        before, _, _ = verify_undo_depth(observation, mode)
        score = verify_saved(candidate, source, extension, bounded=bounded)
        check_edited_score(json.loads(score), core, extension, operation, host)
        if mode == "preview":
            assert state == source, (extension, operation, host, "cancelling preview changed working project")
        else:
            depth = observation["previewUndoDepth"]
            assert type(depth) is int and depth == before, (extension, operation, host, "preview changed Undo depth")
            if mode == "preview-apply" and host != "adapter":
                assert candidate == files["saved" + extension], (extension, operation, host, "saved a different candidate")
            if mode == "preview-stale":
                assert observation["diagnostic"] == "SDK.STALE_ARTIFACT"
                expected_pointers = {"/project/revision", "/project/sha256"} if host == "adapter" else {"/project/sha256"}
                assert observation["pointer"] in ({"/project/revision"} if CHECKPOINT_FILE in files else expected_pointers)
    if mode in COMMIT_CASES:
        check_committed_score(files["saved" + extension], files["reopened.ostf"], core, source, extension, operation, host,
                              bounded=bounded)


def check_sqlite_checkpoint(content, mode, source, competitor, exported, *, prior_revision=None):
    expected = competitor if mode in COMPETING_CASES else source
    revision = 2 if mode in STALE_COMMIT_CASES else 3 if mode in COMMIT_CASES else 1
    if prior_revision is not None:
        revision += prior_revision - 1
    check_sqlite_rows(content, revision, expected)
    if exported is not None:
        assert exported == expected, "SQLite project differs from the working export"


def check_sqlite_rows(content, revision, expected):
    with TemporaryDirectory(prefix="ostf-editing-checkpoint-") as directory:
        snapshot = Path(directory) / CHECKPOINT_FILE
        snapshot.write_bytes(content)
        with closing(sqlite3.connect(snapshot.as_uri() + "?mode=ro&immutable=1", uri=True)) as connection:
            connection.execute("PRAGMA trusted_schema = OFF")
            definition = connection.execute(
                "SELECT sql FROM sqlite_schema WHERE type = 'table' AND name = 'ostf_checkpoints'"
            ).fetchone()
            assert definition and definition[0].upper().startswith("CREATE TABLE OSTF_CHECKPOINTS"), "Expected the checkpoint table"
            rows = connection.execute(
                "SELECT namespace, revision, data FROM ostf_checkpoints ORDER BY namespace LIMIT 3"
            ).fetchall()
    assert rows == [("project", revision, expected), ("unrelated", 1, b"unrelated project")], "Unexpected SQLite checkpoints"


def run_pair(root, source, competitor, core, extension, operation, mode, expected_status, native=None, adapter=None,
             sqlite_checkpoint=False, stdio_command=None, description_evidence=False, advertised_recheck=False):
    expected_messages = expected_wire(core, operation, mode, native)
    evidence = []
    hosts = {"js": HOSTS["js"], "adapter": adapter} if adapter else HOSTS
    for host, command in hosts.items():
        directory = case_directory(root, host, extension, operation, mode)
        directory.mkdir()
        working = directory / ("work" + extension)
        working.write_bytes(source)
        configuration = fixture_selection(operation, mode, native)
        if description_evidence:
            configuration["recordDescription"] = True
        if advertised_recheck and mode in ADVERTISED_CASES:
            configuration["advertisedDescription"] = str(ADVERTISED_FIXTURE)
        if native:
            configuration["native"] = [str(path) for path in native]
        elif stdio_command is not None and mode not in DISCOVERY_TOOLS:
            configuration["stdioToolCommand"] = [str(path) for path in stdio_command]
        else:
            configuration["stdioTool"] = str(DISCOVERY_TOOLS.get(mode, STDIO_TOOLS["javascript"]))
        if mode in COMPETING_CASES:
            competing = directory / "concurrent"
            competing.write_bytes(competitor)
            configuration["concurrent" if mode in STALE_COMMIT_CASES else "concurrentUndo"] = str(competing)
        case = directory / "case.json"
        case.write_text(json.dumps(configuration), encoding="utf-8")

        try:
            output = subprocess.check_output([*command, working, case, directory], timeout=35)
        except subprocess.TimeoutExpired as error:
            raise RuntimeError(f"Tool fixture {extension} {operation} {mode} timed out in the {host} host.") from error
        result = json.loads(output)
        assert result["status"] == expected_status, (extension, operation, mode, host, result)
        state = working.read_bytes()
        undo_depth = None
        if host == "adapter":
            undo_depth = verify_undo_depth(result, mode)
            expected_state = competitor if mode in COMPETING_CASES else source
            assert json.loads(verify_saved(state, expected_state, extension)) == json.loads(
                verify_saved(expected_state, expected_state, extension)), (extension, operation, mode, "final export")
        elif native and host == "py" and (mode in COMMIT_CASES or mode == "stale"):
            check_sqlite_checkpoint(read_artifact(directory / CHECKPOINT_FILE), mode, source, competitor, None)
            assert state == source
        else:
            assert state == (competitor if mode in COMPETING_CASES else source)
        if mode in DISCOVERY_TOOLS:
            assert state == source, "An unnegotiated operation changed the project bytes"
            undo_depth = verify_undo_depth(result, mode)

        saved = directory / ("saved" + extension)
        reopened_path = directory / "reopened.ostf"
        if mode not in COMMIT_CASES:
            assert not saved.exists() and not reopened_path.exists()

        request, proposal = (directory / name for name in ("request.json", "proposal.json"))
        assert request.is_file() == (mode not in NO_REQUEST_CASES)
        assert proposal.is_file() == (mode not in NO_REQUEST_CASES and mode != "decline")
        messages = tuple(read_wire(path.read_bytes()) for path in (request, proposal) if path.is_file())
        check_wire(messages, expected_messages, host, extension, operation, mode)
        wire, outputs = case_files(extension, mode)
        files = {name: (directory / name).read_bytes() for name in (*wire, *outputs)}
        if description_evidence:
            files[DESCRIPTION_FILE] = read_artifact(directory / DESCRIPTION_FILE)
            check_description(files[DESCRIPTION_FILE], operation, mode)
        if advertised_recheck and mode in ADVERTISED_CASES:
            files[ADVERTISED_FILE] = check_advertised_description(directory, operation, mode)
        if sqlite_checkpoint and host == "adapter":
            files[CHECKPOINT_FILE] = read_artifact(directory / CHECKPOINT_FILE)
            check_sqlite_checkpoint(files[CHECKPOINT_FILE], mode, source, competitor, state)
        check_project_outputs(files, state, result, core, source, extension, operation, host, mode)
        if mode in PREVIEW_CASES:
            undo_depth = result["undoDepth"]
        observed = {
            "host": host, "status": result["status"], "workingSha256": sha256(state),
            "files": {name: sha256(content) for name, content in files.items()},
        }
        if undo_depth is not None:
            observed["undoDepth"] = undo_depth
        if mode == INVALID_DESCRIPTOR:
            assert result.get("diagnostic") == INVALID_DESCRIPTOR_CODE, "Expected invalid descriptor diagnostic"
            observed["diagnostic"] = result["diagnostic"]
        if mode in {"preview-apply", "preview-stale"}:
            observed["previewUndoDepth"] = result["previewUndoDepth"]
        if mode == "preview-stale":
            observed.update(diagnostic=result["diagnostic"], pointer=result["pointer"])
        evidence.append(observed)
    return {"format": extension, "operation": operation, "case": mode, "outcomes": evidence}


def is_regular_evidence_file(path):
    absolute = path.absolute()
    if ".." in absolute.parts or not stat.S_ISREG(absolute.lstat().st_mode):
        return False
    for entry in (absolute, *absolute.parents):
        info = entry.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            return False
    return True


def read_artifact(path):
    assert is_regular_evidence_file(path), (path, "Expected a regular evidence file")
    with path.open("rb") as stream:
        content = stream.read(ARTIFACT_LIMIT + 1)
    assert len(content) <= ARTIFACT_LIMIT, (path, "Evidence file exceeds 4 MiB")
    return content


def case_files(extension, mode):
    wire = () if mode in NO_REQUEST_CASES else ("request.json",) if mode == "decline" else ("request.json", "proposal.json")
    outputs = ("preview" + extension, "preview-working" + extension) if mode in PREVIEW_CASES else ()
    if mode in COMMIT_CASES:
        outputs += ("saved" + extension, "reopened.ostf")
    return wire, outputs


def retain_artifacts(root, target, inputs, rows):
    target.mkdir()
    for extension, (source, competitor) in inputs.items():
        (target / ("original" + extension)).write_bytes(source)
        (target / ("competitor" + extension)).write_bytes(competitor)
    for row in rows:
        extension, operation, mode = (row[key] for key in ("format", "operation", "case"))
        for observation in row["outcomes"]:
            host = observation["host"]
            original = case_directory(root, host, extension, operation, mode)
            retained = case_directory(target, host, extension, operation, mode)
            retained.mkdir()
            for name in ("work" + extension, *observation["files"]):
                (retained / name).write_bytes(read_artifact(original / name))


def verify_evidence(report_path, root, core, edited, demo, require_preview=False, require_preview_apply=False,
                    require_undo_conflict=False, require_sqlite_checkpoint=False, *, source_commit=None,
                    adapter_script=None, require_capability_refusal=False, stdio_tool=None, require_preview_stale=False,
                    tool_script=None, tool_interpreter=None, require_descriptor_rejection=False,
                    require_description_evidence=False, require_advertised_recheck=False,
                    require_advertised_expansion=False):
    report = json.loads(read_artifact(report_path.resolve(strict=True)))
    root = root.resolve(strict=True)
    assert report["kind"] == "OSTF-Tools-Editing-Host-Evidence" and report["testRevision"] == 1
    if source_commit is not None:
        assert report.get("sourceCommit") == source_commit, "Recorded source commit differs from the expected commit"
        assert report.get("checkerSha256") == sha256(Path(__file__).read_bytes()), "Recorded checker differs from this checkout"
    preview = report.get("previewEvidence", False)
    assert type(preview) is bool and (preview or not require_preview), "The report needs preview evidence"
    preview_apply = report.get("previewApplyEvidence", False)
    assert type(preview_apply) is bool and (preview_apply or not require_preview_apply), "The report needs preview Apply evidence"
    preview_stale = report.get("previewStaleEvidence", False)
    assert type(preview_stale) is bool and (preview_stale or not require_preview_stale), "The report needs stale preview evidence"
    transport = report["transport"]
    assert transport in {"stdio", "vst3"}
    native = transport == "vst3"
    description_evidence = report.get("descriptionEvidence", False)
    assert type(description_evidence) is bool and (description_evidence or not require_description_evidence), (
        "The report needs Tool description evidence"
    )
    assert not description_evidence or not native, "Tool description evidence requires standard I/O"
    recorded_tool = report.get("stdioToolKind", "javascript")
    assert recorded_tool in (EXTERNAL_TOOL, *STDIO_TOOLS), "Unknown standard-I/O Tool fixture"
    if stdio_tool is not None:
        assert not native and recorded_tool == stdio_tool, "Recorded standard-I/O Tool kind differs"
    capability_refusal = report.get("capabilityRefusalEvidence", False)
    assert type(capability_refusal) is bool and (capability_refusal or not require_capability_refusal), (
        "The report needs capability refusal evidence"
    )
    if capability_refusal:
        assert not native, "Capability refusal fixtures use standard I/O"
        assert report.get("capabilityToolSha256") == capability_tool_hashes(), "Capability fixture digest mismatch"
    advertised_recheck = report.get("advertisedRecheckEvidence", False)
    assert type(advertised_recheck) is bool and (advertised_recheck or not require_advertised_recheck), (
        "The report needs prelaunch and runtime description evidence"
    )
    assert not advertised_recheck or (description_evidence and capability_refusal), "Incomplete prelaunch evidence"
    advertised_expansion = report.get("advertisedExpansionEvidence", False)
    assert type(advertised_expansion) is bool and (advertised_expansion or not require_advertised_expansion), (
        "The report needs runtime expansion evidence"
    )
    if advertised_expansion:
        assert advertised_recheck, "Runtime expansion evidence requires the prelaunch declaration"
        assert report.get("advertisedExpansionToolSha256") == advertised_expansion_tool_hash(), (
            "Runtime expansion Tool digest mismatch"
        )
    descriptor_rejection = report.get("descriptorRejectionEvidence", False)
    assert type(descriptor_rejection) is bool and (descriptor_rejection or not require_descriptor_rejection), (
        "The report needs invalid descriptor evidence"
    )
    if descriptor_rejection:
        assert not native, "Invalid descriptor fixtures use standard I/O"
        assert report.get("invalidDescriptorToolSha256") == invalid_descriptor_tool_hash(), "Invalid descriptor Tool digest mismatch"
    if tool_script is not None:
        assert not native and recorded_tool == EXTERNAL_TOOL, "The report does not use an external standard-I/O Tool"
        assert report.get("toolSha256") == sha256(tool_script.read_bytes()), "Recorded Tool differs from the supplied script"
    if tool_interpreter is not None:
        assert report.get("toolInterpreterSha256") == sha256(tool_interpreter.read_bytes()), (
            "Recorded Tool interpreter differs from the supplied executable"
        )
    if source_commit is not None and not native:
        if recorded_tool == EXTERNAL_TOOL:
            assert tool_script is not None, "Source-bound replay of an external Tool requires --tool-script"
        else:
            assert report.get("toolSha256") == sha256(STDIO_TOOLS[recorded_tool].read_bytes()), (
                "Recorded Tool differs from this checkout"
            )
    undo_conflict = report.get("undoConflictEvidence", False)
    assert type(undo_conflict) is bool and (native or undo_conflict or not require_undo_conflict), "The report needs stale Undo evidence"
    adapter = report["adapterExecutableSha256"] is not None
    assert not adapter or report["adapterBuild"]
    if adapter_script is not None:
        assert adapter, "The report needs an external host adapter"
        assert report.get("adapterScriptSha256") == sha256(adapter_script.read_bytes()), (
            "Recorded adapter script differs from the supplied file"
        )
    sqlite_checkpoint = report.get("sqliteCheckpointEvidence", False)
    assert type(sqlite_checkpoint) is bool and (sqlite_checkpoint or not require_sqlite_checkpoint), "The report needs SQLite checkpoint evidence"
    assert not sqlite_checkpoint or (adapter and not native), "Expected a standard-I/O SQLite adapter report"
    hosts = ("js", "adapter" if adapter else "py")
    inputs = {}
    for extension in FORMATS:
        source = read_artifact(root / ("original" + extension))
        competitor = read_artifact(root / ("competitor" + extension))
        assert report["inputs"][extension] == {"originalSha256": sha256(source), "competitorSha256": sha256(competitor)}
        assert json.loads(verify_saved(source, demo, extension, bounded=True)) == core
        assert json.loads(verify_saved(competitor, demo, extension, bounded=True)) == edited
        inputs[extension] = (source, competitor)
    matrix = case_matrix(native, preview, preview_apply, undo_conflict, capability_refusal, descriptor_rejection,
                         advertised_expansion, preview_stale=preview_stale)
    for row, (extension, operation, mode, status) in zip(report["cases"], matrix, strict=True):
        assert (row["format"], row["operation"], row["case"]) == (extension, operation, mode)
        wire, outputs = case_files(extension, mode)
        source, competitor = inputs[extension]
        expected_messages = expected_wire(core, operation, mode, native)
        for observation, host in zip(row["outcomes"], hosts, strict=True):
            assert observation["host"] == host and observation["status"] == status
            directory = case_directory(root, host, extension, operation, mode)
            state = read_artifact(directory / ("work" + extension))
            files = {name: read_artifact(directory / name) for name in (*wire, *outputs)}
            if description_evidence:
                files[DESCRIPTION_FILE] = read_artifact(directory / DESCRIPTION_FILE)
                check_description(files[DESCRIPTION_FILE], operation, mode)
            if advertised_recheck and mode in ADVERTISED_CASES:
                files[ADVERTISED_FILE] = check_advertised_description(directory, operation, mode)
            if sqlite_checkpoint and host == "adapter":
                files[CHECKPOINT_FILE] = read_artifact(directory / CHECKPOINT_FILE)
            if mode in DISCOVERY_TOOLS:
                assert {path.name for path in directory.iterdir()} == {"work" + extension, *files}, (
                    "An unnegotiated operation retained an unexpected file"
                )
                assert state == source, "An unnegotiated operation changed the project bytes"
                verify_undo_depth(observation, mode)
            if mode == "preview-stale":
                assert {path.name for path in directory.iterdir()} == {"work" + extension, *files}, (
                    "A refused preview retained an unexpected file"
                )
            if mode == INVALID_DESCRIPTOR:
                assert observation.get("diagnostic") == INVALID_DESCRIPTOR_CODE, "Expected invalid descriptor diagnostic"
            assert observation["workingSha256"] == sha256(state)
            assert observation["files"] == {name: sha256(content) for name, content in files.items()}
            if CHECKPOINT_FILE in files:
                check_sqlite_checkpoint(files[CHECKPOINT_FILE], mode, source, competitor, state)
            expected_state = competitor if mode in COMPETING_CASES else source
            if host == "adapter":
                verify_undo_depth(observation, mode)
                assert json.loads(verify_saved(state, expected_state, extension, bounded=True)) == json.loads(
                    verify_saved(expected_state, expected_state, extension, bounded=True))
            else:
                # The native Python host stores its final revision in SQLite. The live run checks that row.
                expected_disk = source if native and host == "py" else expected_state
                assert state == expected_disk
            check_project_outputs(files, state, observation, core, source, extension, operation, host, mode, bounded=True)
            check_wire(tuple(read_wire(files[name]) for name in wire), expected_messages, host, extension, operation, mode)
    return len(report["cases"])


def capability_tool_hashes():
    return {path.name: sha256(path.read_bytes()) for path in CAPABILITY_TOOLS.values()}


def invalid_descriptor_tool_hash():
    return sha256(DISCOVERY_TOOLS[INVALID_DESCRIPTOR].read_bytes())


def advertised_expansion_tool_hash():
    return sha256(DISCOVERY_TOOLS[ADVERTISED_EXPANSION].read_bytes())


def load_fixture_inputs():
    core = json.loads((DEMO / "a-path-into-the-chorus.ostf").read_bytes())
    # Use the demo's exact notes and chords, with lyric editing dependencies excluded.
    del core["song"]["primaryLyricDocumentId"]
    core["lyrics"] = {key: [] for key in core["lyrics"]}
    edited = copy.deepcopy(core)
    edited["song"]["title"] += " (concurrent edit)"
    return core, edited, (DEMO / "a-path-into-the-chorus.ostfp").read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vst3", nargs=2, type=Path, metavar=("LOADER", "MODULE"))
    parser.add_argument("--stdio-tool", choices=STDIO_TOOLS,
                        help="Choose the Tool fixture for a live run or require its kind during evidence replay")
    parser.add_argument("--tool-script", type=Path, help="Launch a local Tool script or verify its saved SHA-256")
    parser.add_argument("--tool-interpreter", type=Path,
                        help="Interpreter for --tool-script, or the executable to check during replay")
    parser.add_argument("--host-adapter", type=Path, metavar="EXECUTABLE")
    parser.add_argument("--adapter-script", type=Path, metavar="SCRIPT",
                        help="Run this script as the adapter's first argument and record its SHA-256, or check it on replay")
    parser.add_argument("--adapter-arg", action="append", default=[])
    parser.add_argument("--host-build", help="Name and version of the implementation under test")
    parser.add_argument("--evidence", type=Path, help="Write a new evidence JSON file after all cases pass")
    parser.add_argument("--artifacts", type=Path, help="Retain the case artifacts or locate them for offline verification")
    parser.add_argument("--verify-evidence", type=Path, help="Compare an existing report with its retained artifacts without starting a host")
    parser.add_argument("--require-preview", action="store_true", help="Run preview-only cases or require them in a saved report")
    parser.add_argument("--require-preview-apply", action="store_true", help="Run preview-to-Apply cases or require them in a saved report")
    parser.add_argument("--require-preview-stale", action="store_true",
                        help="Require refusal when the project changes after preview and before Apply")
    parser.add_argument("--require-undo-conflict", action="store_true", help="Run stale Undo cases or require them in a saved report")
    parser.add_argument("--require-sqlite-checkpoint", action="store_true", help="Verify the portable reference adapter's saved SQLite rows")
    parser.add_argument("--require-capability-refusal", action="store_true",
                        help="Exercise standard-I/O Tools with no shared revision or no matching operation target")
    parser.add_argument("--require-descriptor-rejection", action="store_true",
                        help="Require rejection of an invalid Tool capability descriptor over standard I/O")
    parser.add_argument("--require-description-evidence", action="store_true",
                        help="Capture Tool descriptions or recheck the retained descriptions offline")
    parser.add_argument("--require-advertised-recheck", action="store_true",
                        help="Record an eligible prelaunch description and a refused runtime description")
    parser.add_argument("--require-advertised-expansion", action="store_true",
                        help="Require refusal of an operation that was not advertised before launch")
    parser.add_argument("--source-commit", help="Record a full Git SHA, or require the recorded commit and checker on replay")
    parser.add_argument("--jobs", type=int, choices=(1, 2), default=1,
                        help="Run one or two isolated fixture cases concurrently")
    parser.add_argument("--progress", action="store_true", help="Report live case counts to standard error")
    args = parser.parse_args()
    if args.require_advertised_expansion:
        args.require_advertised_recheck = True
    if args.require_advertised_recheck:
        args.require_capability_refusal = True
        args.require_description_evidence = True
    if not __debug__:
        parser.error("Run the conformance checker without Python optimization.")
    if args.source_commit is not None:
        if not re.fullmatch("[0-9a-f]{40}", args.source_commit):
            parser.error("--source-commit requires a 40-digit lowercase Git SHA.")
        if not (args.evidence or args.verify_evidence):
            parser.error("--source-commit requires --evidence or --verify-evidence.")
    if args.verify_evidence and (not args.artifacts or args.evidence or args.host_adapter or args.vst3):
        parser.error("--verify-evidence requires --artifacts and excludes live-run options.")
    if args.artifacts and not args.verify_evidence and (not args.evidence or args.artifacts.exists()):
        parser.error("Live --artifacts requires --evidence and a new destination directory.")
    if args.host_adapter and not (args.host_build and args.evidence):
        parser.error("--host-adapter requires --host-build and --evidence.")
    if args.adapter_script is not None and not (args.host_adapter or args.verify_evidence):
        parser.error("--adapter-script requires --host-adapter or --verify-evidence.")
    if args.require_sqlite_checkpoint and not args.verify_evidence and (not args.host_adapter or args.vst3 or not args.artifacts):
        parser.error("Live --require-sqlite-checkpoint needs a standard-I/O host adapter and --artifacts.")
    if args.vst3 and (args.require_capability_refusal or args.require_descriptor_rejection or args.require_description_evidence
                      or args.stdio_tool is not None or args.tool_script or args.require_preview_stale):
        parser.error("Standard-I/O Tool options cannot be used with --vst3.")
    if args.tool_script and args.stdio_tool is not None:
        parser.error("--tool-script and --stdio-tool are mutually exclusive.")
    if args.tool_interpreter and not args.tool_script:
        parser.error("--tool-interpreter requires --tool-script.")
    if args.tool_script and not args.verify_evidence and not (args.tool_interpreter and args.evidence):
        parser.error("A live external Tool requires --tool-interpreter and --evidence.")
    if not args.host_adapter and (args.adapter_arg or args.host_build):
        parser.error("--adapter-arg and --host-build require --host-adapter.")
    if args.evidence and args.evidence.exists():
        parser.error("The evidence file must not already exist.")
    script = args.adapter_script.resolve(strict=True) if args.adapter_script is not None else None
    script_args = (script,) if script is not None else ()
    adapter = (args.host_adapter.resolve(strict=True), *script_args, *args.adapter_arg) if args.host_adapter else None
    native = tuple(path.resolve(strict=True) for path in args.vst3) if args.vst3 else None
    tool_script = args.tool_script.resolve(strict=True) if args.tool_script is not None else None
    tool_interpreter = args.tool_interpreter.resolve(strict=True) if args.tool_interpreter is not None else None
    core, edited, demo = load_fixture_inputs()
    original = json.dumps(core, ensure_ascii=False).encode("utf-8")
    competitor = json.dumps(edited, ensure_ascii=False).encode("utf-8")
    if args.verify_evidence:
        count = verify_evidence(args.verify_evidence, args.artifacts, core, edited, demo,
                                args.require_preview, args.require_preview_apply, args.require_undo_conflict,
                                args.require_sqlite_checkpoint, source_commit=args.source_commit, adapter_script=script,
                                require_capability_refusal=args.require_capability_refusal, stdio_tool=args.stdio_tool,
                                tool_script=tool_script, tool_interpreter=tool_interpreter,
                                require_descriptor_rejection=args.require_descriptor_rejection,
                                require_description_evidence=args.require_description_evidence,
                                require_advertised_recheck=args.require_advertised_recheck,
                                require_advertised_expansion=args.require_advertised_expansion,
                                require_preview_stale=args.require_preview_stale)
        print(f"Verified retained artifacts for {count} paired cases")
        return
    rows = []
    input_identities = {}
    inputs = {}
    adapter_digest = sha256(adapter[0].read_bytes()) if adapter else None
    script_digest = sha256(script.read_bytes()) if script is not None else None
    stdio_tool = args.stdio_tool or "javascript"
    stdio_command = None
    if tool_script is not None:
        stdio_tool = EXTERNAL_TOOL
        stdio_command = (tool_interpreter, tool_script)
    elif stdio_tool == "python":
        stdio_command = (sys.executable, STDIO_TOOLS[stdio_tool])
    tool_path = native[1] if native else tool_script or STDIO_TOOLS[stdio_tool]
    tool_sha256 = sha256(tool_path.read_bytes())
    tool_interpreter_digest = sha256(tool_interpreter.read_bytes()) if tool_interpreter is not None else None
    with TemporaryDirectory(prefix="ostf-tools-editing-") as directory:
        # The OS temporary path can have an alias, such as /var on macOS.
        root = Path(directory).resolve(strict=True)
        for extension in FORMATS:
            package = extension == ".ostfp"
            base = make_project(original, demo) if package else original
            concurrent = make_project(competitor, demo) if package else competitor
            input_identities[extension] = {"originalSha256": sha256(base), "competitorSha256": sha256(concurrent)}
            inputs[extension] = (base, concurrent)
        matrix = tuple(case_matrix(native, args.require_preview, args.require_preview_apply, args.require_undo_conflict,
                                   args.require_capability_refusal, args.require_descriptor_rejection,
                                   args.require_advertised_expansion, preview_stale=args.require_preview_stale))
        def run_case(case):
            extension, operation, mode, status = case
            base, concurrent = inputs[extension]
            return run_pair(root, base, concurrent, core, extension, operation, mode, status, native, adapter,
                            args.require_sqlite_checkpoint, stdio_command, args.require_description_evidence,
                            args.require_advertised_recheck)

        def collect(results):
            for row in results:
                rows.append(row)
                if args.progress and (len(rows) % 12 == 0 or len(rows) == len(matrix)):
                    print(f"Tools fixture pairs checked {len(rows)}/{len(matrix)}", file=sys.stderr, flush=True)

        if args.progress:
            print(f"Checking {len(matrix)} Tools fixture pairs with {args.jobs} worker(s)", file=sys.stderr, flush=True)
        if args.jobs == 1:
            collect(map(run_case, matrix))
        else:
            executor = ThreadPoolExecutor(max_workers=args.jobs)
            try:
                collect(executor.map(run_case, matrix))
            finally:
                executor.shutdown(cancel_futures=True)
        if sha256(tool_path.read_bytes()) != tool_sha256:
            raise ValueError("The Tool changed during the run.")
        if tool_interpreter is not None and sha256(tool_interpreter.read_bytes()) != tool_interpreter_digest:
            raise ValueError("The Tool interpreter changed during the run.")
        if adapter is not None and sha256(adapter[0].read_bytes()) != adapter_digest:
            raise ValueError("The adapter executable changed during the run.")
        if script is not None and sha256(script.read_bytes()) != script_digest:
            raise ValueError("The adapter script changed during the run.")
        if args.artifacts:
            retain_artifacts(root, args.artifacts, inputs, rows)
    if args.evidence:
        with args.evidence.open("x", encoding="utf-8") as output:
            json.dump({
                "kind": "OSTF-Tools-Editing-Host-Evidence",
                "testRevision": 1,
                "previewEvidence": args.require_preview,
                "previewApplyEvidence": args.require_preview_apply,
                **({"previewStaleEvidence": True} if args.require_preview_stale else {}),
                "undoConflictEvidence": args.require_undo_conflict,
                "sqliteCheckpointEvidence": args.require_sqlite_checkpoint,
                **({"capabilityRefusalEvidence": True, "capabilityToolSha256": capability_tool_hashes()}
                   if args.require_capability_refusal else {}),
                **({"descriptorRejectionEvidence": True, "invalidDescriptorToolSha256": invalid_descriptor_tool_hash()}
                   if args.require_descriptor_rejection else {}),
                **({"descriptionEvidence": True} if args.require_description_evidence else {}),
                **({"advertisedRecheckEvidence": True} if args.require_advertised_recheck else {}),
                **({"advertisedExpansionEvidence": True, "advertisedExpansionToolSha256": advertised_expansion_tool_hash()}
                   if args.require_advertised_expansion else {}),
                "transport": "vst3" if native else "stdio",
                "toolSha256": tool_sha256,
                **({"stdioToolKind": stdio_tool} if args.stdio_tool is not None or tool_script is not None else {}),
                **({"toolInterpreterSha256": tool_interpreter_digest} if tool_interpreter is not None else {}),
                "loaderSha256": sha256(native[0].read_bytes()) if native else None,
                "checkerSha256": sha256(Path(__file__).read_bytes()),
                "adapterBuild": args.host_build,
                "adapterExecutableSha256": adapter_digest,
                **({"adapterScriptSha256": script_digest} if script_digest is not None else {}),
                **({"sourceCommit": args.source_commit} if args.source_commit is not None else {}),
                "inputs": input_identities,
                "cases": rows,
            }, output, indent=2, ensure_ascii=False)
            output.write("\n")
    print(f"{len(rows)} paired cases; {2 * len(rows)} host outcomes; Tool SHA-256 {tool_sha256}")


if __name__ == "__main__":
    main()
