"""Verify one OSTFP checkpoint for the native states of a confirmed mix batch."""

from contextlib import closing
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_global_mix_batch_transport import make_proposal
from check_native_parameter import check_reopen, open_native
from check_parameter_mcp_saved import preserved_members
from check_parameter_pipe import prepare_native_inventory_capture
from native_plugin_state_package import LIMITS, NativeState, build_package, fixture_binding, read_states
from native_state_checkpoint import PROJECT, _prepare, _restart_undo, _store, _undo
from ostf_sdk import ByteSequence, ProjectSyncClient, replace_ostfp_plugin_state
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from saved_global_mix import SavedGlobalMix


def capture_states(backends):
    return tuple(NativeState(device.format, device.plugin_id, device.capture_state()) for device in backends.values())


def confirmed_batch(paths):
    with open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass:
        devices = {"vocal": vocal, "bass": bass}
        base_package = build_package(capture_states(devices))
        session = ReferencePluginSession(
            PROJECT, devices, lambda _: True, lambda *_: True,
            capture_inventory_layout=prepare_native_inventory_capture(devices), enable_global_mix_transactions=True,
        )
        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, lambda *_: True,
            allows_inventory_track=lambda _: True, allows_inventory_endpoint=lambda _: True,
        )
        try:
            proposal = make_proposal(client.read_global_inventory()["inventory"]).encode("utf-8")
            assert client.apply_global_mix_batch(proposal, request_id="apply") == {
                "status": "applied", "revision": 2, "changed": 2,
            }
            return base_package, capture_states(devices)
        finally:
            client.close()


def stage_states(source, changes):
    for state in changes:
        binding = fixture_binding(state.format)
        source = replace_ostfp_plugin_state(
            source.copy_bytes(), source.identify(), LIMITS, binding.channel_id, binding.device_id,
            state.format, state.plugin_id, state.data,
        )
    return source


def check_save(directory, journal, paths, base_package, changes):
    database = directory / f"global-mix-{journal}.sqlite"
    original = ByteSequence.capture(base_package, LIMITS.max_archive_bytes)
    operation = "confirmed-batch"
    with closing(sqlite3.connect(database)) as connection:
        assert connection.execute(f"PRAGMA journal_mode={journal}").fetchone() == (journal,)
    with closing(_store(database)) as store:
        assert store.replace(PROJECT, None, original, "seed").revision == "1"
        base = store.read(PROJECT)
        staged = stage_states(base.bytes, changes)
        _prepare(store, base, staged, operation)
        assert _undo(store, operation) == {"state": "uncommitted"}
        active = store.read(PROJECT)
        assert active.revision == "1" and active.bytes.copy_bytes() == base_package
        assert store.replace(PROJECT, base.revision, staged, operation).revision == "2"

    with closing(_store(database)) as store:
        applied = store.read(PROJECT)
    assert applied.revision == "2"
    reopened = applied.bytes.copy_bytes()
    assert read_states(reopened) == changes
    assert preserved_members(reopened) == preserved_members(base_package)
    vst, clap = read_states(reopened)
    check_reopen(paths[:2], vst, 25, wrong_format=clap.data)
    check_reopen(paths[2:], clap, 75, wrong_format=vst.data, clap=True)

    assert _restart_undo(database, operation) == {"state": "saved", "revision": "3"}
    assert _restart_undo(database, operation) == {"state": "already-saved", "revision": "3"}
    with closing(_store(database)) as store:
        undone = store.read(PROJECT)
    assert undone.revision == "3" and undone.bytes.copy_bytes() == base_package
    print(f"{journal}: both native states reopened from one saved OSTFP revision; Undo restored the exact original ZIP")


class SaveFaults:
    def __init__(self, store):
        self.store = store
        self.fault = None

    def read(self, project):
        return self.store.read(project)

    def read_save_receipt(self, *arguments):
        if self.fault == "unresolved":
            raise OSError("receipt unavailable")
        return self.store.read_save_receipt(*arguments)

    def replace(self, *arguments):
        if self.fault == "before":
            raise OSError("save interrupted before commit")
        saved = self.store.replace(*arguments)
        if self.fault in {"after", "unresolved"}:
            raise OSError("save reply unavailable")
        return saved


def check_host_save(directory, journal, paths):
    database = directory / f"global-mix-host-{journal}.sqlite"
    with closing(sqlite3.connect(database)) as connection:
        assert connection.execute(f"PRAGMA journal_mode={journal}").fetchone() == (journal,)
    with (open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass,
          closing(_store(database)) as store):
        devices = {"vocal": vocal, "bass": bass}
        original = capture_states(devices)
        original_zip = build_package(original)
        assert store.replace(PROJECT, None, ByteSequence.capture(original_zip, LIMITS.max_archive_bytes),
                             "seed").revision == "1"
        faults = SaveFaults(store)
        commit = SavedGlobalMix(faults, PROJECT, devices,
                                {key: fixture_binding(device.format) for key, device in devices.items()})
        session = ReferencePluginSession(
            PROJECT, devices, lambda _: True, lambda *_: True,
            capture_inventory_layout=prepare_native_inventory_capture(devices),
            enable_global_mix_transactions=True, commit_global_mix=commit,
        )
        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, lambda *_: True,
            allows_inventory_track=lambda _: True, allows_inventory_endpoint=lambda _: True,
        )
        try:
            inventory = client.read_global_inventory()["inventory"]
            proposal = make_proposal(inventory).encode("utf-8")
            rejected = {"status": "rolled-back", "cause": "save-rejected"}
            faults.fault = "before"
            assert client.apply_global_mix_batch(proposal, request_id="apply") == rejected
            assert client.read_global_mix_batch_receipt("apply") == {"status": "not-found"}
            assert client.read_global_inventory()["inventory"] == inventory
            assert capture_states(devices) == original
            assert store.read(PROJECT).bytes.copy_bytes() == original_zip

            faults.fault = "after"
            assert client.apply_global_mix_batch(proposal, request_id="apply") == {
                "status": "applied", "revision": 2, "changed": 2,
            }
            applied = store.read(PROJECT)
            assert client.apply_global_mix_batch(proposal, request_id="apply") == {
                "status": "applied", "revision": 2, "changed": 2,
            }
            changed = capture_states(devices)
            assert applied.revision == store.read(PROJECT).revision == "2"
            assert read_states(applied.bytes.copy_bytes()) == changed
            assert preserved_members(applied.bytes.copy_bytes()) == preserved_members(original_zip)

            faults.fault = "before"
            assert client.undo_global_mix_batch(2, request_id="undo") == rejected
            assert client.read_global_mix_batch_receipt("undo") == {"status": "not-found"}
            assert capture_states(devices) == changed and store.read(PROJECT).revision == "2"

            faults.fault = "after"
            undone = {"status": "applied", "revision": 3, "changed": 2}
            assert client.undo_global_mix_batch(2, request_id="undo") == undone
            assert client.undo_global_mix_batch(2, request_id="undo") == undone
            assert client.read_global_mix_batch_receipt("undo") == undone
            assert capture_states(devices) == original
            current = store.read(PROJECT)
            assert current.revision == "3" and current.bytes.copy_bytes() == original_zip

            faults.fault = "unresolved"
            next_proposal = make_proposal(client.read_global_inventory()["inventory"]).encode("utf-8")
            assert client.apply_global_mix_batch(next_proposal, request_id="uncertain") == {
                "status": "rolled-back", "cause": "save-unresolved",
            }
            assert client.read_global_mix_batch_receipt("uncertain") == {"status": "denied"}
            assert client.list_instances() == [] and capture_states(devices) == original
            assert store.read(PROJECT).revision == "4"
        finally:
            client.close()
    print(f"{journal}: the batch host restored native state on failed saves and reconciled lost Apply and Undo replies")


def check_host_reload(directory, paths, *, superseded=False):
    name = "global-mix-reload-race" if superseded else "global-mix-reload"
    database = directory / f"{name}.sqlite"
    with (open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass,
          closing(_store(database)) as store, closing(_store(database)) as peer):
        devices = {"vocal": vocal, "bass": bass}
        initial = capture_states(devices)
        source = ByteSequence.capture(build_package(initial), LIMITS.max_archive_bytes)
        assert store.replace(PROJECT, None, source, "seed").revision == "1"
        commit = SavedGlobalMix(store, PROJECT, devices,
                                {key: fixture_binding(device.format) for key, device in devices.items()})
        session = ReferencePluginSession(
            PROJECT, devices, lambda _: True, lambda *_: True,
            capture_inventory_layout=prepare_native_inventory_capture(devices), enable_global_mix_transactions=True,
            commit_global_mix=commit, reconcile_checkpoint=commit.reconcile_checkpoint,
        )
        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, lambda *_: True,
            allows_inventory_track=lambda _: True, allows_inventory_endpoint=lambda _: True,
        )
        can_publish = True

        def capture_views():
            if not can_publish:
                raise OSError("view temporarily unavailable")
            return {key: ByteSequence.capture(device.capture_state(), LIMITS.max_archive_bytes)
                    for key, device in devices.items()}

        sync = session.enable_project_sync(capture_views)
        watchers = {key: ProjectSyncClient(sync.subscribe(key)) for key in devices}

        def refresh(revision, expected):
            for watcher, state in zip(watchers.values(), expected, strict=True):
                previous = watcher.snapshot
                notice = sync.notice(previous.subscription_id, previous.project_revision)
                assert notice["projectRevision"] == revision and watcher.notify(notice)
                assert watcher.snapshot is None
                request = watcher.read_request()
                assert watcher.accept(sync.read(request["subscriptionId"], request["projectRevision"]))
                assert watcher.snapshot.view.copy_bytes() == state.data

        try:
            proposal = make_proposal(client.read_global_inventory()["inventory"]).encode("utf-8")
            assert client.apply_global_mix_batch(proposal, request_id="apply")["revision"] == 2
            changed = capture_states(devices)
            refresh(2, changed)
            edited = store.read(PROJECT).bytes
            assert peer.replace(PROJECT, "2", source, "other-host").revision == "3"
            restore_bass = bass.restore_state
            if superseded:
                def publish_newer_during_restore(data):
                    if data == initial[1].data:
                        assert peer.replace(PROJECT, "3", edited, "newer-during-reload").revision == "4"
                    return restore_bass(data)

                with patch.object(bass, "restore_state", side_effect=publish_newer_during_restore):
                    assert session.reconcile_saved_checkpoint() == {"status": "rolled-back", "cause": "stale"}
                assert capture_states(devices) == changed and sync.project_revision == 2
                for watcher in watchers.values():
                    snapshot = watcher.snapshot
                    assert sync.notice(snapshot.subscription_id, snapshot.project_revision) is None
                latest = store.read(PROJECT)
                assert latest.revision == "4" and latest.bytes.copy_bytes() == edited.copy_bytes()
                assert session.reconcile_saved_checkpoint() == {"status": "reopen-required", "sessionClosed": True}
                assert client.list_instances() == []
                print("Reload race: a newer save won during native restore; stale views were never published")
                return
            with patch.object(bass, "restore_state", side_effect=lambda data: (
                False if data == initial[1].data else restore_bass(data)
            )):
                assert session.reconcile_saved_checkpoint() == {
                    "status": "rolled-back", "cause": "device-write-failed", "instanceId": "bass",
                }
            assert capture_states(devices) == changed and sync.project_revision == 2
            can_publish = False
            assert session.reconcile_saved_checkpoint() == {
                "status": "reconciled", "revision": 3, "sync": "pending",
            }
            assert capture_states(devices) == initial
            assert sync.project_revision == 2
            assert session.reconcile_saved_checkpoint() == {"status": "sync-pending", "revision": 3}
            can_publish = True
            assert session.flush_project_sync()
            refresh(3, initial)
            assert session.reconcile_saved_checkpoint() == {"status": "unchanged", "revision": 3}
            assert client.undo_global_mix_batch(3, request_id="old-undo") == {"status": "no-undo"}
            new_proposal = make_proposal(client.read_global_inventory()["inventory"]).encode("utf-8")
            assert client.apply_global_mix_batch(new_proposal, request_id="rebased")["revision"] == 4
            refresh(4, changed)
            assert peer.replace(PROJECT, "4", source, "other-host-again").revision == "5"
            with patch.object(bass, "restore_state", return_value=False):
                assert session.reconcile_saved_checkpoint() == {
                    "status": "rollback-incomplete", "unrestoredInstances": ["bass"], "sessionClosed": True,
                }
            assert client.list_instances() == []
            assert store.read(PROJECT).revision == "5" and sync.project_revision == 4
        finally:
            client.close()
    print("Reload: one Project Sync revision for both native states; failed restoration rolled back or closed the session")


def check(paths):
    base_package, changes = confirmed_batch(paths)
    with TemporaryDirectory() as temporary:
        for journal in ("delete", "wal"):
            check_save(Path(temporary), journal, paths, base_package, changes)
            check_host_save(Path(temporary), journal, paths)
        check_host_reload(Path(temporary), paths)
        check_host_reload(Path(temporary), paths, superseded=True)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("Usage: check_global_mix_batch_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
    check(sys.argv[1:])
