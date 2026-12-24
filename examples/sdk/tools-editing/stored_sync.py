"""Exercise conditional Save, explicit reload and lost responses across SQLite connections."""

from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import SqliteEfficientCheckpointStorage
from ostf_sdk.project_sync import StoredProjectSession


class LostReply(SqliteEfficientCheckpointStorage):
    def replace(self, namespace, expected_revision, data, operation_id=None):
        result = super().replace(namespace, expected_revision, data, operation_id)
        if operation_id == self.drop:
            self.drop = None
            raise TimeoutError("Response lost after SQLite commit")
        return result


def check_storage(original, edited, views, note, expect_error):
    stale = "SDK.STALE_ARTIFACT"
    with TemporaryDirectory() as folder:
        path = Path(folder) / "projects.db"
        db = LostReply(path, 1_000_000)
        other = SqliteEfficientCheckpointStorage(path, 1_000_000)
        try:
            assert other.replace("song", None, original, "create").revision == "1"
            host = StoredProjectSession("open-A", db, "song", views)
            writer = host.subscribe("score")
            reader = host.subscribe("notes", (note,))
            assert host.commit(writer, writer.snapshot, edited) == 2
            local = writer.snapshot
            db.drop = None
            expect_error(lambda: host.save(writer, local, None), "SDK.INVALID_ARGUMENT")
            # Even identical external bytes advance the write base.
            assert other.replace("song", "1", original, "external").revision == "2"
            reviewed = other.read("song")
            expect_error(lambda: host.save(writer, local, "loser"), stale)
            assert other.read_save_receipt("song", "1", edited, "loser") is None
            assert host.project == edited and host.saved_revision == 1 and host.storage_revision == "1"
            assert writer.snapshot is local and host.notice(reader, 2) is None
            expect_error(lambda: host.reload(writer, local, reviewed), stale)
            assert other.replace("song", "2", original, "advance").revision == "3"
            expect_error(lambda: host.reload(writer, local, reviewed, discard_unsaved=True), stale)
            assert writer.snapshot is local and host.project == edited
            latest = other.read("song")
            assert host.reload(writer, local, latest, discard_unsaved=True) == 3
            assert reader.selection == (note,) and reader.snapshot.project_revision == 3
            assert host.project == original and host.storage_revision == "3"
            expect_error(lambda: host.undo(writer, writer.snapshot), "SDK.INVALID_ARGUMENT")
            expect_error(lambda: host.save(writer, local, "stale"), stale)
            assert host.reload(writer, writer.snapshot, latest) == 3
            assert host.commit(writer, writer.snapshot, edited) == 4

            def lose(operation):
                db.drop = operation
                try:
                    host.save(writer, writer.snapshot, operation)
                except TimeoutError:
                    return
                raise AssertionError("Expected a lost save response")

            lose("lost")
            assert host.saved_revision == 3
            assert host.save(writer, writer.snapshot, "lost") == "4"
            assert host.saved_revision == 4 and host.notice(reader, 4) is None
            assert other.read("song").revision == "4"
            assert host.undo(writer, writer.snapshot) == 5
            lose("historical")
            assert other.replace("song", "5", edited, "winner").revision == "6"
            expect_error(lambda: host.save(writer, writer.snapshot, "historical"), stale)
            assert host.storage_revision == "4" and host.project == original
            assert host.saved_revision == 4 and other.read("song").bytes == edited
            host.close()
        finally:
            other.close()
            db.close()

        fresh = SqliteEfficientCheckpointStorage(path, 1_000_000)
        try:
            assert fresh.read_save_receipt("song", "4", original.identify(), "historical").revision == "5"
            expect_error(lambda: fresh.read_save_receipt("song", "4", edited, "historical"),
                         "SDK.IDEMPOTENCY_CONFLICT")
            reopened = StoredProjectSession("open-B", fresh, "song", views)
            assert reopened.storage_revision == "6" and reopened.saved_revision == 1
            assert reopened.project == edited
            expect_error(lambda: reopened.save(writer, local, "foreign"), stale)
            sub = reopened.subscribe("score")
            assert reopened.commit(sub, sub.snapshot, original) == 2
            assert reopened.save(sub, sub.snapshot, "after-reopen") == "7"
            assert fresh.read("song").bytes == original
            reopened.close()
        finally:
            fresh.close()
