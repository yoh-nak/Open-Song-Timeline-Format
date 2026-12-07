"""Python reference host for the Editing Profile test fixture."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
import ostf_sdk as sdk


LIMIT = 1_000_000
LIMITS = sdk.OstfpLimits(LIMIT, 64, LIMIT)
FEATURE = "edit-transaction"
OPERATIONS = {
    "split-notes": "note-selection",
    "edit-scale": "harmony-range",
    "edit-note-velocity": "note-selection",
}
HOST = {"revisions": [1], "operations": [
    {"operation": name, "target": target, "requiredHostFeatures": []}
    for name, target in OPERATIONS.items()
]}


def tool(mode, selection, output, request=None):
    if "native" in selection:
        args = [Path(__file__).with_name("vst3-transport.mjs"), *selection["native"]]
        if request is not None:
            args.append(output / "request.json")
    else:
        args = [selection.get("stdioTool", Path(__file__).with_name("tool.mjs")), mode]
    result = subprocess.run(["node", *args], input=request, stdout=subprocess.PIPE,
                            check=True, timeout=15)
    if len(result.stdout) > 65536:
        raise ValueError("Fixture reply exceeds the proposal byte limit.")
    return result.stdout


def open_score(path, content):
    if path.suffix == ".ostfp":
        project = sdk.inspect_native_ostfp_candidate(content, LIMITS)
        return project.score.original.copy_bytes()
    return sdk.inspect_native_core_candidate(content, LIMIT).original.copy_bytes()


def capture_notes(core, selection):
    track = next(row for row in core["tracks"] if row["id"] == selection["target"]["trackId"])
    clip = next(row for row in track["clips"] if row["id"] == selection["target"]["clipId"])
    ids = set(selection["noteIds"])
    notes = [note for note in clip["notes"] if note["id"] in ids]
    if len(notes) != len(ids):
        raise ValueError("Incomplete note selection.")
    return clip["start"], notes


def stage(path, original, score, selection, selected, payload, reply):
    stamp = sdk.ByteSequence.capture(original, LIMIT).identify()
    packaged = path.suffix == ".ostfp"
    action = selection["operation"]
    if action == "edit-scale":
        start, end = selection["startTick"], selection["endTick"]
        if packaged:
            return sdk.write_ostfp_scale_additions(original, stamp, LIMITS, start, end, reply,
                                                   candidate=True).copy_bytes()
        return sdk.write_draft_core_scale_additions(score, stamp, LIMIT, start, end, reply).output.copy_bytes()

    target = selection["target"]
    track_id, clip_id = target["trackId"], target["clipId"]
    if action == "edit-note-velocity":
        changes = sdk.parse_draft_velocity_changes(reply)
        fields = dict(track_id=track_id, clip_id=clip_id, selected_note_ids=selected, changes=changes)
        if packaged:
            result = sdk.write_ostfp_note_velocities(original, stamp, LIMITS, **fields, candidate=True)
        else:
            result = sdk.write_draft_core_note_velocities(score, LIMIT, **fields).output
        if all(change.before == change.after for change in changes):
            return original
        return result.copy_bytes()

    split = sdk.parse_draft_note_splits(reply, json.loads(payload))
    count = sum(max(0, len(row["strokes"]) - 1) for row in split)
    ids = [f"py.split.{index + 1}" for index in range(count)]
    if packaged:
        return sdk.write_ostfp_note_splits(original, stamp, LIMITS, track_id, clip_id,
                                           selected, reply, ids, candidate=True).copy_bytes()
    return sdk.write_draft_core_note_splits(score, stamp, LIMIT, track_id, clip_id,
                                            selected, reply, ids).output.copy_bytes()


def replace(path, data):
    with NamedTemporaryFile(dir=path.parent, delete=False) as file:
        staged = Path(file.name)
        file.write(data)
    try:
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)


def publish_sqlite(path, original, edited, selection, output, undo_stack, observation):
    # Open a new connection for every stage to exercise durable commit and Undo.
    database = output / "host.sqlite"

    def storage():
        return sdk.SqliteEfficientCheckpointStorage(database, LIMIT)

    def write(namespace, revision, data):
        connection = storage()
        try:
            return connection.replace(namespace, revision, sdk.ByteSequence.capture(data, LIMIT))
        finally:
            connection.close()

    def read():
        connection = storage()
        try:
            return connection.read("project")
        finally:
            connection.close()

    assert write("project", None, original).state == "saved"
    assert write("unrelated", None, b"unrelated project").state == "saved"
    expected = read().revision
    if "concurrent" in selection:
        competitor = Path(selection["concurrent"]).read_bytes()
        assert write("project", expected, competitor).state == "saved"
    result = write("project", expected, edited)
    if result.state == "conflict":
        assert "concurrent" in selection
        assert read().bytes.copy_bytes() == competitor
        return "stale"

    assert result.state == "saved"
    undo_stack.append(original)
    observation["undoDepth"][1:] = [len(undo_stack)] * 2
    committed = read()
    saved = committed.bytes.copy_bytes()
    assert saved == edited and committed.revision == result.revision
    (output / "reopened.ostf").write_bytes(open_score(path, saved))
    (output / ("saved" + path.suffix)).write_bytes(saved)
    if "concurrentUndo" in selection:
        competitor = Path(selection["concurrentUndo"]).read_bytes()
        assert write("project", committed.revision, competitor).state == "saved"
    undo = write("project", committed.revision, undo_stack[-1])
    if undo.state == "conflict":
        assert "concurrentUndo" in selection
        assert read().bytes.copy_bytes() == competitor
        return "undo-stale"
    assert undo.state == "saved"
    undo_stack.pop()
    observation["undoDepth"][2] = len(undo_stack)
    restored = read().bytes.copy_bytes()
    assert restored == original
    open_score(path, restored)
    return "committed-and-undone"


def run(path, selection, output, observation):
    original = path.read_bytes()
    undo = []
    observation["undoDepth"] = [len(undo)] * 3
    score = open_score(path, original)
    operation, mode = selection["operation"], selection["mode"]
    kind = OPERATIONS[operation]
    descriptor = sdk.parse_draft_tool_description(tool("describe", selection, output))
    features = set() if mode == "unavailable" else {FEATURE}
    agreement = sdk.negotiate_draft_tool(HOST, descriptor, kind, features)
    if not agreement or operation not in agreement["operations"]:
        return "unavailable"

    ids = []
    if kind == "harmony-range":
        context = sdk.read_draft_scale_context(score, LIMIT, selection["startTick"], selection["endTick"])
        payload = sdk.encode_draft_scale_context(context)
    else:
        offset, notes = capture_notes(json.loads(score), selection)
        ids = [note["id"] for note in notes]
        if operation == "split-notes":
            rows = [{"noteId": row["id"], "startTick": offset + row["start"],
                     "endTick": offset + row["start"] + row["duration"]} for row in notes]
        else:
            rows = [{"noteId": row["id"], "before": row.get("velocity")} for row in notes]
        payload = json.dumps(rows, separators=(",", ":")).encode("utf-8")

    request = sdk.encode_draft_tool_proposal_request(HOST, descriptor, kind, features, operation, payload)
    (output / "request.json").write_bytes(request)
    proposal = tool(mode, selection, output, request)
    if not proposal:
        return "declined"
    (output / "proposal.json").write_bytes(proposal)
    edited = stage(path, original, score, selection, ids, payload, proposal)
    if open_score(path, edited) == score:
        return "noop"
    if mode in {"preview", "preview-apply"}:
        working_during_preview = path.read_bytes()
        assert working_during_preview == original
        (output / ("preview" + path.suffix)).write_bytes(edited)
        (output / ("preview-working" + path.suffix)).write_bytes(working_during_preview)
        if mode == "preview":
            observation["undoDepth"][1:] = [len(undo)] * 2
            return "previewed"
        observation["previewUndoDepth"] = len(undo)

    if "native" in selection:
        return publish_sqlite(path, original, edited, selection, output, undo, observation)

    if "concurrent" in selection:
        replace(path, Path(selection["concurrent"]).read_bytes())
    if path.read_bytes() != original:
        return "stale"
    replace(path, edited)
    undo.append(original)
    observation["undoDepth"][1:] = [len(undo)] * 2
    committed = path.read_bytes()
    (output / "reopened.ostf").write_bytes(open_score(path, committed))
    (output / ("saved" + path.suffix)).write_bytes(committed)
    if "concurrentUndo" in selection:
        replace(path, Path(selection["concurrentUndo"]).read_bytes())
    if path.read_bytes() != committed:
        return "undo-stale"
    replace(path, undo.pop())
    observation["undoDepth"][2] = len(undo)
    assert open_score(path, path.read_bytes()) == score
    assert path.read_bytes() == original
    return "committed-and-undone"


if __name__ == "__main__":
    working_file, case_file, output_dir = map(Path, sys.argv[1:])
    observation = {}
    try:
        observation["status"] = run(working_file, json.loads(case_file.read_bytes()), output_dir, observation)
    except sdk.SdkError as error:
        observation.update(status="rejected", diagnostic=error.diagnostic.code)
    print(json.dumps(observation))
