# SPDX-License-Identifier: MIT
"""Format-independent, guarded OSTFP edit and history for the two-note fixture."""

from argparse import ArgumentParser
from base64 import b64decode, b64encode
from contextlib import closing
from pathlib import Path
from uuid import uuid4

from check_project_sync import CLIP_ID, NOTE_IDS, TRACK_ID, load_evidence_json, sha256
from native_project_sync import encode, notes_from_archive, stage_velocities
from preflight_editing_profile import ARCHIVE_EDIT_MODES, NATIVE_REVISION_GUARD, SdkError, sdk


TARGET = {"trackId": TRACK_ID, "clipId": CLIP_ID}
MAX_CHECKPOINT_BYTES = 4_000_000
ARCHIVE_EDIT_FEATURES = (*ARCHIVE_EDIT_MODES["embedded-project"], NATIVE_REVISION_GUARD)


def checkpoint(archive, notes):
    return {"archive": b64encode(archive).decode("ascii"), "notes": notes}


class ReferenceHost:
    """The SDK's SQLite compare-and-swap also guards the project's Undo and Redo stacks."""

    def __init__(self, database):
        self.database = Path(database).resolve()
        self._location = sha256(self.database.as_uri().encode("utf-8"))

    def _token(self, raw_revision, state):
        # Legacy checkpoints can be read. The first successful write assigns their project ID.
        return f"{self._location}:{state.get('projectId', '')}:{raw_revision}"

    def _write(self, expected_revision, state):
        if "projectId" not in state:
            state["projectId"] = uuid4().hex
        payload = sdk.ByteSequence.capture(encode(state), MAX_CHECKPOINT_BYTES)
        with closing(sdk.SqliteEfficientCheckpointStorage(self.database, MAX_CHECKPOINT_BYTES)) as store:
            result = store.replace("project", expected_revision, payload)
        if result.state != "saved":
            raise SdkError("SDK.STALE_ARTIFACT", "The project changed before the transaction committed.",
                           pointer="/project/revision")
        return self._token(result.revision, state)

    def _read(self):
        with closing(sdk.SqliteEfficientCheckpointStorage(self.database, MAX_CHECKPOINT_BYTES)) as store:
            record = store.read("project")
        if record is None:
            raise SdkError("SDK.INVALID_ARGUMENT", "Open a project before editing.", pointer="/project")
        return record.revision, load_evidence_json(record.bytes.copy_bytes(), "guarded reference project")

    def open(self, archive):
        notes = notes_from_archive(archive, NOTE_IDS)
        return self._write(None, {"current": checkpoint(archive, notes), "undo": [], "redo": []})

    def read(self):
        revision, state = self._read()
        current = state["current"]
        archive = b64decode(current["archive"], validate=True)
        if current["notes"] != notes_from_archive(archive, NOTE_IDS):
            raise SdkError("SDK.INVALID_STRUCTURE", "The stored Score and host notes differ.", pointer="/project/notes")
        return {"revision": self._token(revision, state), "archiveSha256": sha256(archive), "notes": current["notes"],
                "undoDepth": len(state["undo"]), "redoDepth": len(state["redo"])}

    def apply(self, expected_revision, candidate, proposal_wire):
        revision, state = self._read()
        if self._token(revision, state) != expected_revision:
            raise SdkError("SDK.STALE_ARTIFACT", "The preview belongs to a different project or obsolete revision.",
                           pointer="/project/revision")
        previous = state["current"]
        archive = b64decode(previous["archive"], validate=True)
        changes = sdk.parse_draft_velocity_changes(proposal_wire)
        if not changes:
            raise SdkError("SDK.INVALID_ARGUMENT", "The proposal contains no changes.", pointer="/proposal")
        if stage_velocities(archive, TARGET, list(NOTE_IDS), changes) != candidate:
            raise SdkError("SDK.STALE_ARTIFACT", "The candidate differs from the scoped proposal.",
                           pointer="/project/candidate")
        if all(change.before == change.after for change in changes):
            raise SdkError("SDK.INVALID_ARGUMENT", "The proposal leaves all selected notes unchanged.",
                           pointer="/proposal")
        notes = previous["notes"]
        velocities = {change.note_id: change.after for change in changes}
        edited = [{**note, "velocity": velocities[note["id"]]} if note["id"] in velocities else note for note in notes]
        state.update(current=checkpoint(candidate, edited), undo=[*state["undo"], previous], redo=[])
        return self._write(revision, state)

    def _move(self, revision, source, destination):
        current, state = self._read()
        if self._token(current, state) != revision:
            raise SdkError("SDK.STALE_ARTIFACT", "The history request is obsolete.", pointer="/project/revision")
        if not state[source]:
            raise SdkError("SDK.INVALID_ARGUMENT", "There is no history entry in this direction.",
                           pointer=f"/project/{source}")
        previous = state["current"]
        state["current"] = state[source].pop()
        state[destination].append(previous)
        return self._write(current, state)

    def undo(self, revision):
        return self._move(revision, "undo", "redo")

    def redo(self, revision):
        return self._move(revision, "redo", "undo")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    args = parser.parse_args()
    try:
        print(encode(ReferenceHost(args.database).read()).decode("utf-8"))
    except (OSError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not reopen the reference project: {error}\n")
