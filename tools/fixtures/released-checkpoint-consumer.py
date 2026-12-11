"""Run one public checkpoint operation against a receipt-verified SDK."""

from base64 import b64decode
from contextlib import closing
import json
import os
import sys

sys.path.insert(0, sys.argv[1])

from ostf_sdk import ByteSequence, OstfpLimits, SqliteEfficientCheckpointStorage, inspect_ostfp


def main():
    stage, path, namespace = sys.argv[2:]
    request = json.load(sys.stdin)
    original, edited, score = (b64decode(request[key], validate=True)
                               for key in ("originalArchive", "editedArchive", "editedScore"))
    max_bytes = 65536
    original_snapshot = ByteSequence.capture(original, max_bytes)
    edited_snapshot = ByteSequence.capture(edited, max_bytes)
    limits = OstfpLimits(max_archive_bytes=max_bytes, max_expanded_bytes=max_bytes, max_members=16)

    with closing(SqliteEfficientCheckpointStorage(path, max_bytes)) as store:
        if stage in ("publish", "publish-interrupted"):
            initial = store.replace(namespace, None, original_snapshot, "create")
            assert (initial.state, initial.revision) == ("saved", "1")
            receipt = store.replace(namespace, "1", edited_snapshot, "edit")
            assert (receipt.state, receipt.revision) == ("saved", "2")
            if stage == "publish-interrupted":
                os._exit(73)
        elif stage == "restore":
            row = store.read(namespace)
            assert row.revision == "2" and row.bytes.copy_bytes() == edited
            project = inspect_ostfp(row.bytes.copy_bytes(), limits)
            assert project.score.original.copy_bytes() == score
            receipt = store.read_save_receipt(namespace, "1", edited_snapshot.identify(), "edit")
            assert receipt is not None and (receipt.state, receipt.revision) == ("saved", "2"), "Missing edit receipt"
            assert store.replace(namespace, "1", original_snapshot, "stale").state == "conflict"
            restored = store.replace(namespace, row.revision, original_snapshot, "restore")
            assert (restored.state, restored.revision) == ("saved", "3")
        else:
            assert stage == "confirm"
            replayed = store.replace(namespace, "1", edited_snapshot, "edit")
            assert (replayed.state, replayed.revision) == ("saved", "2")
            row = store.read(namespace)
            assert row.revision == "3" and row.bytes.copy_bytes() == original


if __name__ == "__main__":
    main()
