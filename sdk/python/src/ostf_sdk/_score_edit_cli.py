"""Preview a scoped score edit and commit it to a private, single-score SQLite workspace."""
import argparse
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from uuid import uuid4

from . import (
    ByteSequence, OstfpLimits, SdkError, inspect_native_core_candidate, inspect_native_ostfp_candidate,
    parse_draft_velocity_changes, write_draft_core_note_splits, write_draft_core_note_velocities,
    write_draft_core_scale_additions, write_ostfp_note_splits, write_ostfp_note_velocities,
    write_ostfp_scale_additions,
)
from ._json import parse_json
from . import _piano_roll_tool

_LIMIT = 4 * 1024 * 1024
_LIMITS = OstfpLimits(_LIMIT, 3, _LIMIT)
_OPERATIONS = ("edit-note-velocity", "split-notes", "edit-scale")


def _read(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the score edit limit.")
    return data


def _inspect(data, kind):
    if kind == ".ostf":
        inspect_native_core_candidate(data, _LIMIT)
    elif kind == ".ostfp":
        project = inspect_native_ostfp_candidate(data, _LIMITS)
        manifest = parse_json(project.read_member("manifest.json").copy_bytes())
        if (set(project.member_paths) != {"mimetype", "manifest.json", project.score_path}
                or any(manifest.get(key) for key in ("documents", "assets", "history"))):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a score-only OSTFP.")
    else:
        raise ValueError("Expected .ostf or .ostfp")


def _stage(args, source, kind, proposal):
    package = kind == ".ostfp"
    identity = ByteSequence.capture(source, _LIMIT).identify()
    if args.operation == "edit-scale":
        if not args.ticks or args.track or args.clip or args.note or args.new_id:
            raise ValueError("Scale edits require only --ticks START END")
        if package:
            return write_ostfp_scale_additions(source, identity, _LIMITS, *args.ticks, proposal,
                                               candidate=True).copy_bytes()
        return write_draft_core_scale_additions(source, identity, _LIMIT, *args.ticks, proposal).output.copy_bytes()
    if not args.track or not args.clip or not args.note or args.ticks or len(set(args.note)) != len(args.note):
        raise ValueError("Select distinct notes with --track, --clip and repeated --note")
    if args.operation == "split-notes":
        fields = (args.track, args.clip, args.note, proposal, args.new_id)
        if package:
            return write_ostfp_note_splits(source, identity, _LIMITS, *fields, candidate=True).copy_bytes()
        return write_draft_core_note_splits(source, identity, _LIMIT, *fields).output.copy_bytes()
    if args.new_id:
        raise ValueError("--new-id applies only to splits")
    changes = parse_draft_velocity_changes(proposal)
    fields = dict(track_id=args.track, clip_id=args.clip, selected_note_ids=args.note, changes=list(changes))
    if package:
        output = write_ostfp_note_velocities(source, identity, _LIMITS, candidate=True, **fields)
    else:
        output = write_draft_core_note_velocities(source, _LIMIT, **fields).output
    return source if all(c.before == c.after for c in changes) else output.copy_bytes()


def _state(session, revision, kind, data, can_undo):
    digest = sha256(data).hexdigest()
    return dict(base=f"{session}:{revision}:{digest}", revision=revision, sha256=digest,
                format=kind, canUndo=can_undo)


def _run(args):
    path = args.database.resolve()
    if args.action == "init":
        kind = args.source.suffix.lower()
        source = _read(args.source, _LIMIT)
        _inspect(source, kind)
        session = uuid4().hex
        # Reserve an entirely new workspace. Never attach tables to a user's existing database.
        with path.open("xb"):
            pass
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("CREATE TABLE score_v1 (id INTEGER PRIMARY KEY CHECK(id=1), session TEXT NOT NULL, "
                       "revision INTEGER NOT NULL, kind TEXT NOT NULL, current BLOB NOT NULL, previous BLOB)")
            db.execute("INSERT INTO score_v1 VALUES (1, ?, 1, ?, ?, NULL)", (session, kind, source))
        return dict(status="opened", **_state(session, 1, kind, source, False))

    writing = args.action in ("apply", "undo")
    mode = "rw" if writing else "ro"
    with closing(sqlite3.connect(path.as_uri() + "?mode=" + mode, uri=True)) as db, db:
        db.execute("BEGIN IMMEDIATE" if writing else "BEGIN")
        row = db.execute("SELECT session, revision, kind, current, previous FROM score_v1 WHERE id=1").fetchone()
        if row is None:
            raise ValueError("No active score")
        session, revision, kind, source, previous = row
        _inspect(source, kind)
        state = _state(session, revision, kind, source, previous is not None)
        if args.action == "status":
            return dict(status="current", **state)
        if args.base != state["base"]:
            raise SdkError("SDK.STALE_ARTIFACT", "Score changed. Read the current selection again.")
        if args.action == "tool-request" or (args.action in ("preview", "apply")
                                              and args.operation in _piano_roll_tool.EDITS):
            if not args.tool_description:
                raise SdkError("SDK.INVALID_ARGUMENT", "Provide a Tools descriptor with --tool-description.")
            wire, tool_selection = _piano_roll_tool.request(
                args, source, kind, state, _read(args.tool_description, 65536), _LIMIT)
            if args.action == "tool-request":
                return dict(status="tool-request", **state, request=wire.decode(),
                            requestSha256=sha256(wire).hexdigest())
        if args.action == "export":
            with args.output.open("xb") as stream:
                stream.write(source)
            return dict(status="exported", **state)
        if args.action == "undo":
            if previous is None:
                raise ValueError("No pending Undo")
            output, restore = previous, None
            _inspect(output, kind)
        else:
            proposal = _read(args.proposal, 65536)
            if args.operation in _piano_roll_tool.EDITS:
                selection = tool_selection
                output = _piano_roll_tool.stage(args.operation, source, state, wire, selection, proposal, _LIMIT)
            else:
                if args.tool_description or args.event:
                    raise SdkError("SDK.INVALID_ARGUMENT", "Unexpected Tools descriptor or MIDI event selection.")
                output = _stage(args, source, kind, proposal)
                selection = (dict(startTick=args.ticks[0], endTick=args.ticks[1]) if args.ticks else
                             dict(trackId=args.track, clipId=args.clip, noteIds=args.note, newNoteIds=args.new_id))
            _inspect(output, kind)
            if output == source:
                return dict(status="unchanged", **state)
            digest = sha256(output).hexdigest()
            binding = [state["base"], args.operation, selection, sha256(proposal).hexdigest(), digest]
            token = sha256(json.dumps(binding, separators=(",", ":")).encode()).hexdigest()
            if args.action == "preview":
                return dict(status="preview", **state, operation=args.operation, outputSha256=digest,
                            selection=selection, proposal=parse_json(proposal), approval=token)
            if args.approve != token:
                raise SdkError("SDK.STALE_ARTIFACT", "Preview does not match this edit.")
            restore = source
        db.execute("UPDATE score_v1 SET revision=revision+1, current=?, previous=? WHERE id=1", (output, restore))
        return dict(status="saved" if restore is not None else "undone",
                    **_state(session, revision + 1, kind, output, restore is not None))


def main():
    parser = argparse.ArgumentParser(prog="ostf-score-edit", description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("tool-describe", help="Describe the piano-roll Tools operations supported by this host")
    for action in ("init", "status", "tool-request", "preview", "apply", "undo", "export"):
        command = commands.add_parser(action)
        command.add_argument("database", type=Path)
        if action == "init":
            command.add_argument("source", type=Path)
        if action not in ("init", "status"):
            command.add_argument("--base", required=True)
        if action == "export":
            command.add_argument("output", type=Path)
        if action in ("tool-request", "preview", "apply"):
            operations = tuple(_piano_roll_tool.TARGETS) if action == "tool-request" else _OPERATIONS + _piano_roll_tool.EDITS
            command.add_argument("operation", choices=operations)
            if action != "tool-request":
                command.add_argument("proposal", type=Path)
            command.add_argument("--tool-description", type=Path)
            command.add_argument("--event", action="append", default=[])
            command.add_argument("--track")
            command.add_argument("--clip")
            command.add_argument("--note", action="append", default=[])
            command.add_argument("--new-id", action="append", default=[])
            command.add_argument("--ticks", type=int, nargs=2)
        if action == "apply":
            command.add_argument("--approve", required=True)
    try:
        args = parser.parse_args()
        result = _piano_roll_tool.HOST if args.action == "tool-describe" else _run(args)
    except SdkError as error:
        result = dict(status="rejected", diagnostic=error.diagnostic.code, message=str(error))
    except (OSError, sqlite3.Error, ValueError) as error:
        result = dict(status="rejected", diagnostic="workspace-error", message=str(error))
    print(json.dumps(result, ensure_ascii=True))
    return int(result.get("status") == "rejected")


if __name__ == "__main__":
    raise SystemExit(main())
