"""Check AUv3 PCM and exact archives at the shared save and Undo boundary."""

from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory

from check_au_parameter_tree import BINDINGS, LEAD, SOURCE_PCM, running_instances
from check_native_parameter import make_typed_request
from native_plugin_state_package import LIMITS, NativeState, build_package, read_bound_states
from native_state_checkpoint import PROJECT, _store
from ostf_sdk import ByteSequence
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


def read_checkpoint(database, revision):
    with closing(_store(database)) as reader:
        checkpoint = reader.read(PROJECT)
        assert checkpoint.revision == str(revision)
        return checkpoint.bytes.copy_bytes()


def check_saved_instances(database, journal, instances):
    with closing(sqlite3.connect(database)) as connection:
        assert connection.execute(f"PRAGMA journal_mode={journal}").fetchone() == (journal,)

    states = {key: NativeState(native.format, native.plugin_id, native.capture_state())
              for key, native in instances.items()}
    original = build_package(tuple(states[key] for key in BINDINGS), bindings=tuple(BINDINGS.values()))

    def capture_views(_archive, gains):
        measured = {key: native.render() for key, native in instances.items()}
        expected = {key: [sample * (gains[key] / 100) for sample in SOURCE_PCM] for key in instances}
        assert measured == expected, (measured, expected)
        return {"audio": ByteSequence.capture(json.dumps(measured).encode(), 4096)}

    with closing(_store(database)) as store:
        first = ByteSequence.capture(original, LIMITS.max_archive_bytes)
        assert store.replace(PROJECT, None, first, "seed").revision == "1"
        session, sync = open_saved_plugin_session("auv3-saved", instances, store, capture_views,
                                                 lambda _: True, lambda *_: True, bindings=BINDINGS)
        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
        try:
            catalog = client.read_catalog("mix")
            lead, = [row for row in catalog["parameters"] if row["id"] == LEAD]
            request = make_typed_request({**catalog, "parameters": [lead]}, 25)
            assert client.preview_change("mix", request) == {"status": "checked"}
            assert read_checkpoint(database, 1) == original
            applied = {"status": "applied", "revision": 2, "value": 25}
            assert client.apply_change("mix", request, request_id="apply-au") == applied
            assert client.read_change_receipt("mix", "apply-au") == applied
            changed = read_bound_states(read_checkpoint(database, 2), BINDINGS)
            assert changed["mix"].data == instances["mix"].capture_state() != states["mix"].data
            assert changed["copy"] == states["copy"]
            assert sync.project_revision == 2
            assert client.undo_change("copy", request_id="wrong-undo", expected_revision=2) == {"status": "no-undo"}
            undone = {"status": "applied", "revision": 3, "value": 75}
            assert client.undo_change("mix", request_id="undo-au", expected_revision=2) == undone
            assert client.read_change_receipt("mix", "undo-au") == undone
            assert read_checkpoint(database, 3) == original
            assert sync.project_revision == 3
            assert all(native.capture_state() == states[key].data for key, native in instances.items())
        finally:
            client.close()
    print(f"AUv3 {journal} journal: revisions 1 to 3 preserved the other device and Undo restored exact OSTFP and PCM.")


def check(probe):
    with TemporaryDirectory(prefix="ostf-auv3-checkpoint-") as directory:
        for journal in ("delete", "wal"):
            with running_instances(probe) as instances:
                check_saved_instances(Path(directory) / f"{journal}.sqlite", journal, instances)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_saved_au_parameter_tree.py AU_PARAMETER_TREE_PROBE")
    check(Path(sys.argv[1]).resolve(strict=True))
