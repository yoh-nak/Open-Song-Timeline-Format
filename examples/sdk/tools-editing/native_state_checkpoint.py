"""Persist a reference host's prepared Undo alongside a conditional OSTFP save."""

from base64 import b64decode, b64encode
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python" / "src"))

from ostf_sdk import (
    ArtifactIdentity, ByteSequence, SqliteEfficientCheckpointStorage, replace_ostfp_plugin_state,
)
from native_plugin_state_package import LIMITS, fixture_binding

PROJECT = "project/native-gain"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def _store(database):
    return SqliteEfficientCheckpointStorage(database, LIMITS.max_archive_bytes)


def _undo_key(operation):
    return f"undo/native-gain/{operation}"


def _prepare(store, base, proposed, operation):
    """An Undo plan alone authorizes no write. It needs the active save receipt."""
    record = {
        "expectedRevision": base.revision,
        "before": b64encode(base.bytes.copy_bytes()).decode("ascii"),
        "after": proposed.identify().as_dict(),
    }
    data = ByteSequence.capture(json.dumps(record, separators=(",", ":")).encode(), LIMITS.max_archive_bytes)
    prepared = store.replace(_undo_key(operation), None, data, "prepare")
    require(prepared.state == "saved", "Undo plan could not be prepared")


def _undo(store, operation):
    key = _undo_key(operation)
    checkpoint = store.read(key)
    require(checkpoint is not None, "Undo plan not found")
    receipt = store.read_save_receipt(key, None, checkpoint.bytes, "prepare")
    require(receipt is not None and receipt.revision == checkpoint.revision, "Undo plan identity was replaced")
    plan = json.loads(checkpoint.bytes.copy_bytes())
    after = ArtifactIdentity(plan["after"]["sha256"], plan["after"]["byteLength"])
    committed = store.read_save_receipt(PROJECT, plan["expectedRevision"], after, operation)
    if committed is None:
        return {"state": "uncommitted"}
    expected = committed.revision
    previous = ByteSequence.capture(b64decode(plan["before"], validate=True), LIMITS.max_archive_bytes)
    undo_id = f"undo:{operation}"
    recorded = store.read_save_receipt(PROJECT, expected, previous, undo_id)
    if recorded is not None:
        return {"state": "already-saved", "revision": recorded.revision}
    active = store.read(PROJECT)
    if active is None or active.revision != expected or active.bytes.identify() != after:
        return {"state": "conflict"}
    written = store.replace(PROJECT, expected, previous, undo_id)
    return ({"state": "saved", "revision": written.revision} if written.state == "saved"
            else {"state": written.state})


def _restart_undo(database, operation):
    result = subprocess.run([sys.executable, str(Path(__file__).resolve()), str(database), operation],
                            stdout=subprocess.PIPE, check=True, timeout=15)
    return json.loads(result.stdout)


def _write_from_node(directory, database, revision, data, operation):
    file = directory / f"{operation}.ostfp"
    file.write_bytes(data.copy_bytes())
    result = subprocess.run(["node", str(HERE / "project-sync-writer.mjs"), str(database), PROJECT,
                             revision, str(file), operation], input=b"", stdout=subprocess.PIPE, check=True, timeout=15)
    ready, receipt = result.stdout.decode().splitlines()
    require(ready == "ready", "competing writer did not open the checkpoint")
    return json.loads(receipt)


def _stage(base, replacement, binding=None):
    fmt = replacement.format
    binding = fixture_binding(fmt) if binding is None else binding
    return replace_ostfp_plugin_state(base.bytes.copy_bytes(), base.bytes.identify(), LIMITS,
                                     binding.channel_id, binding.device_id, fmt, replacement.plugin_id, replacement.data)


def check_checkpoint(directory, base_package, vst_state, clap_state, original_clap, *, wal=False):
    """Return reopened archives and the checkpoints actually observed by the host."""
    stages = {}
    database = directory / "native-gain.sqlite"
    if wal:
        with closing(sqlite3.connect(database)) as connection:
            require(connection.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",),
                    "could not enable WAL for the reference checkpoint")
    original = ByteSequence.capture(base_package, LIMITS.max_archive_bytes)
    with closing(_store(database)) as store:
        require(store.replace(PROJECT, None, original, "seed").revision == "1", "seed revision differs")
        base = store.read(PROJECT)
        stages["open"] = base
        vst_edit = _stage(base, vst_state)
        _prepare(store, base, vst_edit, "vst-first")
        # Simulate losing the result after the transaction. The child must
        # recover the revision from the stored receipt.
        store.replace(PROJECT, base.revision, vst_edit, "vst-first")
        committed = store.read(PROJECT)
        require(committed.revision == "2" and committed.bytes.copy_bytes() == vst_edit.copy_bytes(),
                "first native edit was not committed")
        stages["apply"] = committed

    require(_restart_undo(database, "vst-first") == {"state": "saved", "revision": "3"},
            "fresh process did not reconcile the save and persist Undo")
    require(_restart_undo(database, "vst-first") == {"state": "already-saved", "revision": "3"},
            "retry advanced the Undo revision again")
    with closing(_store(database)) as store:
        restored = store.read(PROJECT)
        require(restored.revision == "3" and restored.bytes.copy_bytes() == base_package,
                "Undo did not restore the original ZIP exactly")
        stages["undo"] = restored
        _prepare(store, restored, vst_edit, "vst-lost-race")
        competing = _stage(restored, clap_state)
        require(_write_from_node(directory, database, restored.revision, competing, "clap-first") ==
                {"state": "saved", "revision": "4"}, "independent writer did not win the stale-save case")
        stages["external-clap"] = store.read(PROJECT)
        require(store.replace(PROJECT, restored.revision, vst_edit, "vst-lost-race").state == "conflict",
                "older candidate overwrote the competing writer")
        require(_restart_undo(database, "vst-lost-race") == {"state": "uncommitted"},
                "unsaved edit became eligible for Undo")
        won = store.read(PROJECT)
        require(won.revision == "4" and won.bytes.copy_bytes() == competing.copy_bytes(),
                "older write changed the winning checkpoint")
        stages["stale-save"] = won
        vst_rebased = _stage(won, vst_state)
        _prepare(store, won, vst_rebased, "vst-rebased")
        require(store.replace(PROJECT, won.revision, vst_rebased, "vst-rebased").revision == "5",
                "fresh VST3 save did not advance the checkpoint")
        saved = store.read(PROJECT)
        stages["rebased-vst3"] = saved
        latest = _stage(saved, original_clap)
        require(_write_from_node(directory, database, saved.revision, latest, "clap-second") ==
                {"state": "saved", "revision": "6"}, "independent writer did not advance the checkpoint")
        stages["later-clap"] = store.read(PROJECT)
    require(_restart_undo(database, "vst-rebased") == {"state": "conflict"},
            "stale Undo overwrote a later edit")
    require(_restart_undo(database, "vst-first") == {"state": "already-saved", "revision": "3"},
            "historical Undo receipt was lost after later saves")
    with closing(_store(database)) as store:
        reopened = store.read(PROJECT)
        require(reopened.revision == "6" and reopened.bytes.copy_bytes() == latest.copy_bytes(),
                "reopen did not recover the winning checkpoint byte for byte")
        stages["stale-undo"] = reopened
    return restored.bytes.copy_bytes(), reopened.bytes.copy_bytes(), stages


if __name__ == "__main__":
    database, operation = sys.argv[1:]
    with closing(_store(database)) as storage:
        print(json.dumps(_undo(storage, operation)))
