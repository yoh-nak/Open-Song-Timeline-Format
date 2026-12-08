"""Verify one OSTFP checkpoint for the native states of a confirmed mix batch."""

from contextlib import closing
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory

from check_global_mix_batch_transport import make_proposal
from check_native_parameter import check_reopen, open_native
from check_parameter_mcp_saved import preserved_members
from check_parameter_pipe import prepare_native_inventory_capture
from native_plugin_state_package import LIMITS, NativeState, build_package, fixture_binding, read_states
from native_state_checkpoint import PROJECT, _prepare, _restart_undo, _store, _undo
from ostf_sdk import ByteSequence, replace_ostfp_plugin_state
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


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


def check(paths):
    base_package, changes = confirmed_batch(paths)
    with TemporaryDirectory() as temporary:
        for journal in ("delete", "wal"):
            check_save(Path(temporary), journal, paths, base_package, changes)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("Usage: check_global_mix_batch_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
    check(sys.argv[1:])
