"""Read, edit and save an external OSTF session without DAW integration."""

import json
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import ByteSequence, ExternalOstfSession, ProjectSyncClient, SdkError, replace_candidate_core_title

LIMIT = 65536
SOURCE = Path(__file__).resolve().parent.parent / "lyric-window" / "chorus.ostf"


def capture(data):
    return ByteSequence.capture(data, LIMIT)


def encode(value):
    return capture(json.dumps(value).encode())


def decode(artifact):
    return json.loads(artifact.copy_bytes())


def edit_title(artifact, payload):
    return replace_candidate_core_title(artifact.copy_bytes(), artifact.identify(), decode(payload), LIMIT)


def project(artifact):
    score = decode(artifact)
    return {
        "song": encode({"title": score["song"]["title"]}),
        "timing": encode({"sections": score["timeline"]["sections"]}),
    }


def rejected(code, action, *args):
    try:
        action(*args)
    except SdkError as error:
        assert error.diagnostic.code == code, error
    else:
        raise AssertionError(f"Expected {code}")


def check(workspace):
    original = capture(SOURCE.read_bytes())
    database = workspace / "source.sqlite"
    with closing(sqlite3.connect(database)) as db, closing(sqlite3.connect(database)) as external:
        with db:
            db.execute("CREATE TABLE score (id INTEGER PRIMARY KEY, bytes BLOB NOT NULL)")
            db.execute("INSERT INTO score VALUES (1, ?)", (original.copy_bytes(),))

        def replace(before, after):
            with db:
                updated = db.execute("UPDATE score SET bytes = ? WHERE id = 1 AND bytes = ?",
                                     (after.copy_bytes(), before.copy_bytes()))
            return updated.rowcount == 1

        session = ExternalOstfSession("shared", original, project, replace)
        separate = ExternalOstfSession("other-open-song", original, project)
        other = separate.join("song")
        editor = session.join("song", {"title": edit_title}).subscription_id
        reader = session.join("song", {"title": edit_title})
        effect = session.join("timing").subscription_id
        client = ProjectSyncClient(reader)
        title = encode("A shared revision")
        assert session.apply(editor, 1, "edit-1", "title", title) == 2
        assert session.saved_revision == 1
        assert client.notify(session.notice(reader.subscription_id, 1))
        reply = session.read(reader.subscription_id, 2)
        assert client.accept(reply)
        assert decode(client.snapshot.view)["title"] == "A shared revision"
        assert set(decode(session.read(effect, 2).view)) == {"sections"}
        assert separate.notice(other.subscription_id, 1) is None
        rejected("SDK.STALE_ARTIFACT", session.apply, reader.subscription_id, 1, "edit-2", "title", title)
        rejected("SDK.INVALID_ARGUMENT", session.apply, effect, 2, "edit-2", "title", title)
        rejected("SDK.IDEMPOTENCY_CONFLICT", session.apply, editor, 2, "edit-1", "title", title)
        assert session.save() == 2

        saved = capture(external.execute("SELECT bytes FROM score WHERE id = 1").fetchone()[0])
        reopened = ExternalOstfSession("reopened", saved, project)
        assert decode(reopened.join("song").view)["title"] == "A shared revision"
        reopened.close()

        rejected("SDK.INVALID_ARGUMENT", session.replace_subscription, editor, "unknown")
        assert decode(session.read(editor, 2).view)["title"] == "A shared revision"
        queued_reply = session.read(editor, 2)
        narrowed = session.replace_subscription(editor, "timing")
        assert narrowed.subscription_id != editor
        assert narrowed.project_revision == session.saved_revision == 2
        assert set(decode(narrowed.view)) == {"sections"}
        rejected("SDK.STALE_ARTIFACT", session.notice, editor, 2)
        rejected("SDK.STALE_ARTIFACT", session.read, editor, 2)
        rejected("SDK.STALE_ARTIFACT", session.replace_subscription, editor, "song")
        rejected("SDK.STALE_ARTIFACT", session.apply, editor, 2, "old-edit", "title", title)
        rejected("SDK.INVALID_ARGUMENT", session.apply, narrowed.subscription_id, 2, "new-edit", "title", title)
        narrow_client = ProjectSyncClient(narrowed)

        assert session.undo() == 3
        assert narrow_client.notify(session.notice(narrowed.subscription_id, 2))
        assert not narrow_client.accept(queued_reply)
        assert narrow_client.snapshot is None
        assert narrow_client.accept(session.read(narrowed.subscription_id, 3))
        assert set(decode(narrow_client.snapshot.view)) == {"sections"}
        assert client.notify(session.notice(reader.subscription_id, 2))
        assert not client.accept(reply)
        assert client.accept(session.read(reader.subscription_id, 3))
        assert decode(client.snapshot.view)["title"] == decode(original)["song"]["title"]

        outside = edit_title(original, encode("External writer"))
        with external:
            external.execute("UPDATE score SET bytes = ? WHERE id = 1", (outside.copy_bytes(),))
        rejected("SDK.STALE_ARTIFACT", session.reload_saved, 3, outside)
        rejected("SDK.STALE_ARTIFACT", session.save)
        assert session.saved_revision == 2
        assert db.execute("SELECT bytes FROM score WHERE id = 1").fetchone()[0] == outside.copy_bytes()
        revision, exported = session.export_snapshot()
        assert revision == 3
        target = workspace / "restored.ostf"
        with target.open("xb") as output:
            output.write(exported.copy_bytes())
        assert capture(target.read_bytes()) == original
        assert capture(SOURCE.read_bytes()) == original
        assert session.redo() == 4
        assert decode(session.read(reader.subscription_id, 4).view)["title"] == "A shared revision"
        rejected("SDK.UNSUPPORTED_FORMAT", separate.save)
        session.leave(narrowed.subscription_id)
        rejected("SDK.STALE_ARTIFACT", session.read, narrowed.subscription_id, 4)
        session.close()
        rejected("SDK.STALE_ARTIFACT", session.read, reader.subscription_id, 4)
        client.disconnect()
        assert not client.accept(reply)

        def read_stored():
            return capture(db.execute("SELECT bytes FROM score WHERE id = 1").fetchone()[0])

        reject_projection = False

        def reload_project(artifact):
            if reject_projection:
                raise SdkError("SDK.INVALID_ARGUMENT", "Projection unavailable.")
            return project(artifact)

        reloading = ExternalOstfSession("reload", read_stored(), reload_project, replace)
        grant = reloading.join("song", {"title": edit_title}).subscription_id
        assert reloading.apply(grant, 1, "reload-title", "title", title) == 2
        assert reloading.save() == 2
        assert reloading.reload_saved(2, read_stored()) == 2
        assert reloading.notice(grant, 2) is None
        with external:
            external.execute("UPDATE score SET bytes = ? WHERE id = 1", (outside.copy_bytes(),))
        rejected("SDK.STALE_ARTIFACT", reloading.reload_saved, 1, read_stored())
        reject_projection = True
        rejected("SDK.INVALID_ARGUMENT", reloading.reload_saved, 2, read_stored())
        assert reloading.saved_revision == 2
        assert reloading.notice(grant, 2) is None
        assert decode(reloading.read(grant, 2).view)["title"] == "A shared revision"
        reject_projection = False
        assert reloading.reload_saved(2, read_stored()) == 3
        assert reloading.saved_revision == 3
        assert reloading.notice(grant, 2)["projectRevision"] == 3
        assert decode(reloading.read(grant, 3).view) == {"title": "External writer"}
        rejected("SDK.INVALID_ARGUMENT", reloading.undo)
        rejected("SDK.IDEMPOTENCY_CONFLICT", reloading.apply, grant, 3, "reload-title", "title", title)
        assert read_stored().copy_bytes() == outside.copy_bytes()
        assert reloading.apply(grant, 3, "after-reload", "title", title) == 4
        assert reloading.save() == 4
        assert decode(read_stored())["song"]["title"] == "A shared revision"
        reloading.close()

if __name__ == "__main__":
    with TemporaryDirectory(prefix="ostf-extension-session-") as directory:
        check(Path(directory))
    print("PASS: scoped sync, guarded reload, new save baseline and SQLite conflicts")
