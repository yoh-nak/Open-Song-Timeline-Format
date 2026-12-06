"""Replay host-thread MCP edits at the SQLite OSTFP commit boundary."""

import asyncio
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing
from io import BytesIO
import json
from pathlib import Path
from shutil import copytree
import sqlite3
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from unittest.mock import patch
from zipfile import ZipFile

from jsonschema import Draft202012Validator

from check_native_parameter import check_reopen, make_typed_request, open_native
from check_parameter_mcp import exchange, receive, send
from check_project_reopen_gate import (
    CLOSED_KIND, INTERRUPTED_KIND, KIND as REOPEN_GATE_KIND, verify_evidence as verify_reopen_gate,
)
from native_plugin_state_package import LIMITS, SOURCE_WAV, NativeState, build_package, fixture_binding, read_states
from native_state_checkpoint import PROJECT, _store, _undo, _undo_key
from ostf_sdk import ArtifactIdentity, ByteSequence
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


RECOVERY_MODES = {
    "--interrupt-server": "apply", "--interrupt-undo-server": "undo",
    "--superseded-server": "supersede", "--superseded-restored-server": "supersede-restored",
    "--reopen-server": "reopen",
}


def setup_recovery(stack, directory, store, backends, mode):
    session, sync = open_saved_plugin_session(
        "reopened-write" if mode == "reopen" else "interrupted-write", backends, store,
        lambda _, gains: {"gain": ByteSequence.capture(json.dumps(gains).encode(), 4096)},
        lambda _: True, lambda *_: True,
    )
    stack.callback(sync.close)
    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
    if mode != "reopen":
        replace = store.replace

        def fail_save(namespace, expected, candidate, operation):
            if namespace == PROJECT and operation.startswith("undo:") == (mode == "undo"):
                checkpoint = store.read(PROJECT)
                previous = read_states(checkpoint.bytes.copy_bytes())[1].data
                assert expected == checkpoint.revision and backends["bass"].capture_state() != previous
                witness = {"operation": operation, "expected": expected, "candidate": candidate.identify().as_dict()}
                (directory / f"interrupted-{mode}.json").write_text(json.dumps(witness), encoding="utf-8")
                if mode.startswith("supersede"):
                    saved = replace(namespace, expected, candidate, operation)
                    assert saved.state == "saved" and int(saved.revision) == int(expected) + 1
                    winning = ByteSequence.capture((directory / "overtaking.ostfp").read_bytes(), LIMITS.max_archive_bytes)
                    with closing(_store(directory / "session.sqlite")) as competitor:
                        successor = competitor.replace(PROJECT, saved.revision, winning, mode)
                        assert successor.state == "saved" and int(successor.revision) == int(expected) + 2
                    raise TimeoutError("simulated lost response after a newer commit")
                raise TimeoutError("simulated interruption before project commit")
            return replace(namespace, expected, candidate, operation)

        stack.enter_context(patch.object(store, "replace", side_effect=fail_save))
        if mode != "supersede-restored":
            stack.enter_context(patch.object(backends["bass"], "restore_state", return_value=False))
    return client, lambda: None


async def serve_fixture(directory, journal, paths, *, recovery=None):
    with ThreadPoolExecutor(max_workers=1) as owner:
        stack = ExitStack()
        cancelled = None

        def run_on_host(operation, is_cancelled):
            def run():
                nonlocal cancelled
                cancelled = is_cancelled
                try:
                    return operation()
                finally:
                    cancelled = None
            return owner.submit(run).result()

        def pause_for_cancel(phase):
            (directory / phase).touch()
            deadline = monotonic() + 10
            while not cancelled():
                assert monotonic() < deadline, f"No cancellation at {phase}"
                sleep(0.01)

        def setup():
            database = directory / "session.sqlite"
            with closing(sqlite3.connect(database)) as connection:
                assert connection.execute(f"PRAGMA journal_mode={journal}").fetchone() == (journal,)
            store = stack.enter_context(closing(_store(database)))
            vst = stack.enter_context(open_native(paths[:2], clap=False))
            clap = stack.enter_context(open_native(paths[2:], clap=True))
            backends = {"vocal": vst, "bass": clap}
            if recovery is not None:
                return setup_recovery(stack, directory, store, backends, recovery)
            seed_path = directory.parent / "seed.ostfp"
            if not seed_path.exists():
                states = tuple(NativeState(native.format, native.plugin_id, native.capture_state())
                               for native in backends.values())
                seed_path.write_bytes(build_package(states))
            original = seed_path.read_bytes()
            assert store.replace(PROJECT, None, ByteSequence.capture(original, LIMITS.max_archive_bytes), "seed").revision == "1"

            def capture_views(_data, gains):
                revision = store.read(PROJECT).revision
                if (directory / "revoke-at-staging").exists():
                    (directory / "revoke-bass").touch()
                elif (revision == "1" and gains["vocal"] == 25
                      and not (directory / "before-save").exists()
                      and not (directory / "revoke-after-prepare").exists()):
                    pause_for_cancel("before-save")
                elif revision == "3" and gains["bass"] == 100 and not (directory / "before-undo").exists():
                    pause_for_cancel("before-undo")
                return {"gain": ByteSequence.capture(json.dumps(gains).encode(), 4096)}

            replace = store.replace

            def observe_save(key, expected, value, operation):
                result = replace(key, expected, value, operation)
                if key.startswith(_undo_key("")) and (directory / "revoke-after-prepare").exists():
                    assert operation == "prepare" and result.state == "saved"
                    (directory / "revoke-vocal").write_text(key.removeprefix(_undo_key("")), encoding="utf-8")
                elif key == PROJECT and expected == "2":
                    assert result.state == "saved" and result.revision == "3"
                    pause_for_cancel("after-save")
                if key == PROJECT and expected == "3":
                    assert operation.startswith("undo:") and result.state == "saved" and result.revision == "4"
                    pause_for_cancel("after-undo")
                return result

            store.replace = observe_save
            session, _sync = open_saved_plugin_session("mix", backends, store, capture_views,
                                                       lambda _: True, lambda *_: True)
            def allows_parameter(key, access, _parameter):
                return access == "read" or not (directory / f"revoke-{key}").exists()

            peer = ReferenceParameterClient(session, lambda key: key == "bass", lambda *_: True, lambda *_: True)
            peer_receipt = {"status": "applied", "revision": 6, "value": 12.5}
            before_peer_save = None

            def confirm(action, instance, _details):
                nonlocal before_peer_save
                if action == "apply" and instance == "vocal" and (directory / "compete-on-vocal").exists():
                    bass_catalog = peer.read_catalog("bass")
                    assert bass_catalog["projectRevision"] == 5
                    before_peer_save = store.read(PROJECT).bytes.copy_bytes()
                    proposal = make_typed_request(bass_catalog, 12.5)
                    assert peer.apply_change("bass", proposal, request_id="peer-bass") == peer_receipt
                return True

            client = ReferenceParameterClient(session, lambda _: True, allows_parameter, confirm)

            def verify():
                assert store.read(PROJECT).revision == "6"
                assert vst.applications == [25, 25, 25] and clap.applications == [25, 25, 100, 100, 100, 50, 12.5]
                assert peer.read_change_receipt("bass", "peer-bass") == peer_receipt
                assert peer.undo_change("bass", request_id="peer-undo", expected_revision=6) == {
                    "status": "applied", "revision": 7, "value": 50,
                }
                restored = store.read(PROJECT)
                assert restored.revision == "7" and restored.bytes.copy_bytes() == before_peer_save
                assert peer.read_catalog("bass")["parameters"][0]["value"] == 50
                peer.close()
                assert client.list_instances() == [] and client.read_change_receipt("bass", "undo-bass") == {
                    "status": "denied",
                }

            return client, verify

        try:
            client, verify = owner.submit(setup).result()
            await serve_parameter_mcp(client, run_on_host=run_on_host)
            owner.submit(verify).result()
        finally:
            owner.submit(stack.close).result()


def saved_archive(directory, revision):
    with closing(_store(directory / "session.sqlite")) as store:
        checkpoint = store.read(PROJECT)
        assert checkpoint.revision == str(revision)
        return checkpoint.bytes.copy_bytes()


def preserved_members(source):
    with ZipFile(BytesIO(source)) as archive:
        manifest = json.loads(archive.read("manifest.json"))
        return archive.read(manifest["score"]["path"]), archive.read(SOURCE_WAV)


async def connect(process, directory, *, calls=None):
    await exchange(process, "initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "ostf-saved", "version": "1"},
    }, 1)
    await send(process, "notifications/initialized", {})
    tools = (await exchange(process, "tools/list", {}, 2))["tools"]
    reply_schemas = {tool["name"]: Draft202012Validator(tool["outputSchema"]) for tool in tools if "outputSchema" in tool}
    request = 2

    def call_args(name, arguments):
        return {"name": "ostf_" + name, "arguments": arguments}

    async def call(name, **arguments):
        nonlocal request
        request += 1
        params = call_args(name, arguments)
        result = await exchange(process, "tools/call", params, request)
        reply_schemas[params["name"]].validate(result["structuredContent"])
        reply = result["structuredContent"]
        if calls is not None:
            calls.append({"tool": name, "arguments": arguments, "reply": reply})
        return reply

    async def interrupt(phase, name, **arguments):
        nonlocal request
        request += 1
        await send(process, "tools/call", call_args(name, arguments), request)
        deadline = monotonic() + 8
        while not (directory / phase).exists():
            assert monotonic() < deadline, f"Host did not reach {phase}"
            await asyncio.sleep(0.01)
        await send(process, "notifications/cancelled", {"requestId": request})
        cancelled = await receive(process)
        assert cancelled["id"] == request and "error" in cancelled, cancelled

    return call, interrupt


async def check_client(process, directory, paths):
    call, interrupt = await connect(process, directory)
    vocal_catalog = (await call("read_catalog", instanceId="vocal"))["catalog"]
    original = saved_archive(directory, 1)
    initial_bass = (await call("read_catalog", instanceId="bass"))["catalog"]
    denied_apply = {"instanceId": "bass", "requestId": "staged-denied-apply"}
    (directory / "revoke-at-staging").touch()
    assert await call("apply_change", **denied_apply, proposal=make_typed_request(initial_bass, 25).decode()) == {
        "status": "denied",
    }
    assert (directory / "revoke-bass").exists()
    assert await call("read_change_receipt", **denied_apply) == {"status": "not-found"}
    assert await call("undo_change", instanceId="bass", requestId="no-undo-after-denial",
                      projectRevision=1) == {"status": "no-undo"}
    assert saved_archive(directory, 1) == original
    (directory / "revoke-at-staging").unlink()
    (directory / "revoke-bass").unlink()
    assert (await call("read_catalog", instanceId="bass"))["catalog"] == initial_bass

    vocal = {"instanceId": "vocal", "requestId": "vocal-gain"}
    vocal_proposal = make_typed_request(vocal_catalog, 25).decode()
    (directory / "revoke-after-prepare").touch()
    assert await call("apply_change", **vocal, proposal=vocal_proposal) == {"status": "denied"}
    prepared_only = (directory / "revoke-vocal").read_text(encoding="utf-8")
    assert await call("read_change_receipt", **vocal) == {"status": "not-found"}
    assert await call("undo_change", instanceId="vocal", requestId="uncommitted-undo",
                      projectRevision=1) == {"status": "no-undo"}
    with closing(_store(directory / "session.sqlite")) as observer:
        assert _undo(observer, prepared_only) == {"state": "uncommitted"}
    assert saved_archive(directory, 1) == original
    (directory / "revoke-after-prepare").unlink()
    (directory / "revoke-vocal").unlink()
    assert (await call("read_catalog", instanceId="vocal"))["catalog"] == vocal_catalog

    await interrupt("before-save", "apply_change", **vocal, proposal=vocal_proposal)
    assert await call("read_change_receipt", **vocal) == {"status": "not-found"}
    assert (await call("read_catalog", instanceId="vocal"))["catalog"] == vocal_catalog
    assert saved_archive(directory, 1) == original

    assert await call("apply_change", **vocal, proposal=vocal_proposal) == {
        "status": "applied", "revision": 2, "value": 25,
    }
    vocal_saved = saved_archive(directory, 2)
    with closing(_store(directory / "session.sqlite")) as observer:
        candidate = ByteSequence.capture(vocal_saved, LIMITS.max_archive_bytes)
        receipt = observer.read_save_receipt(PROJECT, "1", candidate, prepared_only)
        assert receipt is not None and receipt.revision == "2"
    bass_catalog = (await call("read_catalog", instanceId="bass"))["catalog"]
    bass = {"instanceId": "bass", "requestId": "bass-gain"}
    proposal = make_typed_request(bass_catalog, 25).decode()
    await interrupt("after-save", "apply_change", **bass, proposal=proposal)
    receipt = {"status": "applied", "revision": 3, "value": 25}
    assert await call("read_change_receipt", **bass) == receipt
    assert await call("apply_change", **bass, proposal=proposal) == receipt
    saved = saved_archive(directory, 3)
    assert preserved_members(saved) == preserved_members(vocal_saved) == preserved_members(original)
    vst, clap = read_states(saved)
    check_reopen(paths[:2], vst, 25, clap.data)
    check_reopen(paths[2:], clap, 25, vst.data, clap=True)

    undo_lookup = {"instanceId": "bass", "requestId": "undo-bass"}
    undo = {**undo_lookup, "projectRevision": 3}
    (directory / "revoke-at-staging").touch()
    assert await call("undo_change", **undo) == {"status": "denied"}
    assert (directory / "revoke-bass").exists()
    assert await call("read_change_receipt", **undo_lookup) == {"status": "not-found"}
    assert (await call("read_catalog", instanceId="bass"))["catalog"]["parameters"][0]["value"] == 25
    assert saved_archive(directory, 3) == saved
    (directory / "revoke-at-staging").unlink()
    (directory / "revoke-bass").unlink()
    await interrupt("before-undo", "undo_change", **undo)
    assert await call("read_change_receipt", **bass) == receipt
    assert await call("read_change_receipt", **undo_lookup) == {"status": "not-found"}
    assert (await call("read_catalog", instanceId="bass"))["catalog"]["parameters"][0]["value"] == 25
    assert saved_archive(directory, 3) == saved
    await interrupt("after-undo", "undo_change", **undo)
    undone = {"status": "applied", "revision": 4, "value": 100}
    assert await call("read_change_receipt", **undo_lookup) == undone
    assert await call("read_change_receipt", **bass) == receipt and saved_archive(directory, 4) == vocal_saved

    fresh_catalog = (await call("read_catalog", instanceId="bass"))["catalog"]
    assert await call("apply_change", instanceId="bass", requestId="new-bass",
                      proposal=make_typed_request(fresh_catalog, 50).decode()) == {
        "status": "applied", "revision": 5, "value": 50,
    }
    later = saved_archive(directory, 5)
    assert await call("undo_change", **undo) == undone
    assert await call("undo_change", **{**undo, "projectRevision": 5}) == {"status": "request-id-conflict"}
    assert await call("undo_change", instanceId="bass", requestId="fresh-undo", projectRevision=3) == {"status": "stale"}
    assert await call("apply_change", **undo_lookup, proposal=proposal) == {"status": "request-id-conflict"}
    assert saved_archive(directory, 5) == later

    vocal_catalog = (await call("read_catalog", instanceId="vocal"))["catalog"]
    racing = {"instanceId": "vocal", "requestId": "race-vocal"}
    assert vocal_catalog["projectRevision"] == 5 and vocal_catalog["parameters"][0]["value"] == 25
    (directory / "compete-on-vocal").touch()
    assert await call("apply_change", **racing, proposal=make_typed_request(vocal_catalog, 62.5).decode()) == {
        "status": "stale",
    }
    assert await call("read_change_receipt", **racing) == {"status": "not-found"}
    assert await call("read_change_receipt", instanceId="bass", requestId="peer-bass") == {"status": "not-found"}
    assert (await call("read_catalog", instanceId="vocal"))["catalog"] == {**vocal_catalog, "projectRevision": 6}
    bass_catalog = (await call("read_catalog", instanceId="bass"))["catalog"]
    assert bass_catalog["projectRevision"] == 6 and bass_catalog["parameters"][0]["value"] == 12.5
    winner = saved_archive(directory, 6)
    assert preserved_members(winner) == preserved_members(original)
    vst, clap = read_states(winner)
    assert vst == read_states(later)[0]
    check_reopen(paths[2:], clap, 12.5, vst.data, clap=True)
    (directory / "revoke-bass").touch()
    assert await call("read_change_receipt", **undo_lookup) == {"status": "denied"}
    assert await call("undo_change", **undo) == {"status": "denied"}
    return original, vocal_saved, saved, later, winner


async def check_closed_access(call, lookup, vocal, revision):
    assert await call("read_change_receipt", **lookup) == {"status": "denied"}
    assert await call("list_instances") == {"instances": []}
    for instance in ("bass", "vocal"):
        assert await call("read_catalog", instanceId=instance) == {"catalog": None}
    peer_edit = {"instanceId": "vocal", "proposal": make_typed_request(vocal, 75).decode()}
    assert await call("preview_change", **peer_edit) == {"status": "denied"}
    assert await call("apply_change", **peer_edit, requestId="peer-session-closed") == {"status": "denied"}
    assert await call("undo_change", instanceId="bass", projectRevision=revision, requestId="closed-undo") == {"status": "denied"}


def record_evidence_phase(directory, evidence, calls, archive, *, prefix, reopen):
    phase = "reopened" if reopen else "blocked"
    (directory / f"{prefix}-{phase}.ostfp").write_bytes(archive)
    evidence[phase] = {"calls": list(calls), "ostfp": ByteSequence.capture(archive, LIMITS.max_archive_bytes).identify().as_dict()}


async def check_recovery_client(process, directory, *, reopen, saved, evidence):
    calls = []
    call, _ = await connect(process, directory, calls=calls)
    lookup = {"instanceId": "bass", "requestId": "interrupted-bass"}
    catalog = (await call("read_catalog", instanceId="bass"))["catalog"]
    assert catalog["parameters"][0]["value"] == 50 and catalog["projectRevision"] == 1
    proposal = make_typed_request(catalog, 37.5).decode()
    if not reopen:
        vocal = (await call("read_catalog", instanceId="vocal"))["catalog"]
        assert await call("apply_change", **lookup, proposal=proposal) == {"status": "reopen-required"}
        await check_closed_access(call, lookup, vocal, catalog["projectRevision"])
        latest = saved_archive(directory, 7)
        assert latest == saved
        record_evidence_phase(directory, evidence, calls, latest, prefix="interrupted", reopen=False)
        assert await call("apply_change", **lookup, proposal=proposal) == {"status": "denied"}
        assert saved_archive(directory, 7) == saved
        return

    witness = json.loads((directory / "interrupted-apply.json").read_text(encoding="utf-8"))
    candidate = ArtifactIdentity(witness["candidate"]["sha256"], witness["candidate"]["byteLength"])
    with closing(_store(directory / "session.sqlite")) as store:
        assert store.read_save_receipt(PROJECT, witness["expected"], candidate, witness["operation"]) is None
        assert _undo(store, witness["operation"]) == {"state": "uncommitted"}
    assert await call("read_change_receipt", **lookup) == {"status": "not-found"}
    assert await call("undo_change", **lookup, projectRevision=1) == {"status": "no-undo"}
    await call("read_catalog", instanceId="vocal")
    latest = saved_archive(directory, 7)
    assert latest == saved
    record_evidence_phase(directory, evidence, calls, latest, prefix="interrupted", reopen=True)
    stale_proposal = make_typed_request({**catalog, "projectId": "interrupted-write"}, 37.5).decode()
    assert await call("apply_change", **lookup, proposal=stale_proposal) == {"status": "wrong-target"}
    retry_start = len(calls)
    applied = {"status": "applied", "revision": 2, "value": 37.5}
    assert await call("apply_change", **lookup, proposal=proposal) == applied
    assert await call("read_change_receipt", **lookup) == applied
    await call("read_catalog", instanceId="bass")
    await call("read_catalog", instanceId="vocal")
    changed = saved_archive(directory, 8)
    assert preserved_members(changed) == preserved_members(saved)
    assert read_states(changed)[0] == read_states(saved)[0]
    with closing(_store(directory / "session.sqlite")) as store:
        receipt = store.read_save_receipt(PROJECT, witness["expected"], candidate, witness["operation"])
        assert receipt is not None and receipt.revision == "8"
    undo_lookup = {"instanceId": "bass", "requestId": "retry-undo"}
    undone = {"status": "applied", "revision": 3, "value": 50}
    assert await call("undo_change", **undo_lookup, projectRevision=2) == undone
    assert await call("read_change_receipt", **undo_lookup) == undone
    await call("read_catalog", instanceId="bass")
    await call("read_catalog", instanceId="vocal")
    restored = saved_archive(directory, 9)
    assert restored == saved
    (directory / "interrupted-applied.ostfp").write_bytes(changed)
    (directory / "interrupted-undone.ostfp").write_bytes(restored)
    evidence["retry"] = {
        "calls": calls[retry_start:],
        "appliedOstfp": ByteSequence.capture(changed, LIMITS.max_archive_bytes).identify().as_dict(),
        "undoneOstfp": ByteSequence.capture(restored, LIMITS.max_archive_bytes).identify().as_dict(),
    }


async def check_undo_recovery_client(process, directory, *, reopen, before_apply):
    call, _ = await connect(process, directory)
    lookup = {"instanceId": "bass", "requestId": "interrupted-undo"}
    apply_lookup = {"instanceId": "bass", "requestId": "before-interrupted-undo"}
    catalog = (await call("read_catalog", instanceId="bass"))["catalog"]
    assert catalog["projectRevision"] == 1
    if not reopen:
        assert catalog["parameters"][0]["value"] == 50
        applied = {"status": "applied", "revision": 2, "value": 37.5}
        assert await call("apply_change", **apply_lookup, proposal=make_typed_request(catalog, 37.5).decode()) == applied
        assert await call("read_change_receipt", **apply_lookup) == applied
        saved = saved_archive(directory, 10)
        assert await call("undo_change", **lookup, projectRevision=2) == {"status": "reopen-required"}
        assert await call("read_change_receipt", **lookup) == {"status": "denied"}
        assert await call("read_catalog", instanceId="bass") == {"catalog": None}
        assert saved_archive(directory, 10) == saved
        return saved

    assert catalog["parameters"][0]["value"] == 37.5
    active = saved_archive(directory, 10)
    witness = json.loads((directory / "interrupted-undo.json").read_text(encoding="utf-8"))
    assert witness["expected"] == "10" and witness["operation"].startswith("undo:")
    target = ByteSequence.capture(before_apply, LIMITS.max_archive_bytes)
    assert witness["candidate"] == target.identify().as_dict()
    with closing(_store(directory / "session.sqlite")) as store:
        assert store.read_save_receipt(PROJECT, "10", target, witness["operation"]) is None
        receipt = store.read_save_receipt(
            PROJECT, "9", ByteSequence.capture(active, LIMITS.max_archive_bytes), witness["operation"].removeprefix("undo:"),
        )
        assert receipt is not None and receipt.revision == "10"
    assert await call("read_change_receipt", **lookup) == {"status": "not-found"}
    assert await call("read_change_receipt", **apply_lookup) == {"status": "not-found"}
    assert await call("undo_change", **lookup, projectRevision=1) == {"status": "no-undo"}
    return saved_archive(directory, 10)


async def check_superseded_client(process, directory, *, reopen, winner, rollback_fails, evidence=None):
    calls = [] if evidence is not None else None
    call, _ = await connect(process, directory, calls=calls)
    lookup = {"instanceId": "bass", "requestId": "overtaken-apply"}
    catalog = (await call("read_catalog", instanceId="bass"))["catalog"]
    assert catalog["projectRevision"] == 1
    mode = "supersede" if rollback_fails else "supersede-restored"
    base, before, after = (10, 37.5, 50) if rollback_fails else (12, 50, 37.5)
    if not reopen:
        if rollback_fails:
            vocal = (await call("read_catalog", instanceId="vocal"))["catalog"]
        assert catalog["parameters"][0]["value"] == before
        proposal = make_typed_request(catalog, 62.5).decode()
        assert await call("apply_change", **lookup, proposal=proposal) == {"status": "reopen-required"}
        if rollback_fails:
            await check_closed_access(call, lookup, vocal, catalog["projectRevision"])
        else:
            assert await call("read_change_receipt", **lookup) == {"status": "not-found"}
            assert (await call("read_catalog", instanceId="bass"))["catalog"] == catalog
            vocal = (await call("read_catalog", instanceId="vocal"))["catalog"]
            peer_edit = {"instanceId": "vocal", "proposal": make_typed_request(vocal, 75).decode()}
            assert await call("preview_change", **peer_edit) == {"status": "reopen-required"}
            assert await call("apply_change", **peer_edit, requestId="peer-needs-reopen") == {"status": "reopen-required"}
    else:
        assert catalog["parameters"][0]["value"] == after
        assert await call("read_change_receipt", **lookup) == {"status": "not-found"}
        assert await call("undo_change", **lookup, projectRevision=1) == {"status": "no-undo"}
        if evidence is not None:
            await call("read_catalog", instanceId="vocal")
        witness = json.loads((directory / f"interrupted-{mode}.json").read_text(encoding="utf-8"))
        prior = ArtifactIdentity(witness["candidate"]["sha256"], witness["candidate"]["byteLength"])
        latest = ByteSequence.capture(winner, LIMITS.max_archive_bytes).identify()
        assert witness["expected"] == str(base) and latest != prior
        with closing(_store(directory / "session.sqlite")) as store:
            first = store.read_save_receipt(PROJECT, str(base), prior, witness["operation"])
            second = store.read_save_receipt(PROJECT, str(base + 1), latest, mode)
            assert first is not None and first.revision == str(base + 1)
            assert second is not None and second.revision == str(base + 2)
            assert _undo(store, witness["operation"]) == {"state": "conflict"}
    latest = saved_archive(directory, base + 2)
    assert latest == winner
    if evidence is not None:
        record_evidence_phase(directory, evidence, calls, latest, prefix=mode, reopen=reopen)


async def run_server(mode, directory, journal, paths, check_client):
    process = await asyncio.create_subprocess_exec(
        sys.executable, str(Path(__file__).resolve()), mode, str(directory), journal, *paths,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    try:
        result = await check_client(process)
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        return result
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()


def new_evidence(kind):
    bindings = {key: fixture_binding(fmt) for key, fmt in (("vocal", "vst3"), ("bass", "clap"))}
    return {
        "kind": kind, "version": 1, "hostBuild": "OSTF Tools Windows VST3/CLAP MCP reference fixture",
        "deviceBindings": {key: {"channelId": binding.channel_id, "deviceId": binding.device_id}
                           for key, binding in bindings.items()},
    }


def check_and_export_evidence(directory, evidence, *, prefix, destination, original=None):
    blocked, reopened = (directory / f"{prefix}-{phase}.ostfp" for phase in ("blocked", "reopened"))
    retry = tuple(directory / f"{prefix}-{phase}.ostfp" for phase in ("applied", "undone")) if "retry" in evidence else None
    verify_reopen_gate(evidence, blocked, reopened, original_ostfp=original, retry_ostfp=retry)
    if destination is not None:
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "blocked.ostfp").write_bytes(blocked.read_bytes())
        (destination / "reopened.ostfp").write_bytes(reopened.read_bytes())
        if original is not None:
            (destination / "original.ostfp").write_bytes(original.read_bytes())
        if retry is not None:
            for phase, source in zip(("applied", "undone"), retry, strict=True):
                (destination / f"{phase}.ostfp").write_bytes(source.read_bytes())
        (destination / "trace.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")


async def check(paths, evidence_output=None):
    rollback_archives = None
    with TemporaryDirectory(prefix="ostf-saved-mcp-") as workspace:
        for journal in ("delete", "wal"):
            directory = Path(workspace) / journal
            directory.mkdir()
            archives = await run_server(
                "--server", directory, journal, paths, lambda process: check_client(process, directory, paths),
            )
            saved = saved_archive(directory, 7)
            exported = Path(workspace) / "evidence" / journal if evidence_output is not None else None
            interrupted = new_evidence(INTERRUPTED_KIND)
            original = directory / "interrupted-original.ostfp"
            original.write_bytes(saved)
            interrupted["originalOstfp"] = ByteSequence.capture(saved, LIMITS.max_archive_bytes).identify().as_dict()
            for mode, reopen in (("--interrupt-server", False), ("--reopen-server", True)):
                await run_server(mode, directory, journal, paths, lambda process: check_recovery_client(
                    process, directory, reopen=reopen, saved=saved, evidence=interrupted,
                ))
            check_and_export_evidence(directory, interrupted, prefix="interrupted", original=original,
                                      destination=exported / "interrupted" if exported is not None else None)
            undo_archives = []
            for mode, reopen in (("--interrupt-undo-server", False), ("--reopen-server", True)):
                undo_archives.append(await run_server(mode, directory, journal, paths, lambda process: check_undo_recovery_client(
                    process, directory, reopen=reopen, before_apply=saved,
                )))
            assert undo_archives[0] == undo_archives[1], "a failed Undo changed the committed archive across restart"
            for interrupt_mode, winner, kind in (
                ("--superseded-server", saved, CLOSED_KIND),
                ("--superseded-restored-server", undo_archives[0], REOPEN_GATE_KIND),
            ):
                evidence = new_evidence(kind)
                (directory / "overtaking.ostfp").write_bytes(winner)
                for mode, reopen in ((interrupt_mode, False), ("--reopen-server", True)):
                    await run_server(mode, directory, journal, paths, lambda process: check_superseded_client(
                        process, directory, reopen=reopen, winner=winner, rollback_fails=kind == CLOSED_KIND,
                        evidence=evidence,
                    ))
                destination = exported / "closed" if exported is not None and kind == CLOSED_KIND else exported
                check_and_export_evidence(directory, evidence, prefix=RECOVERY_MODES[interrupt_mode], destination=destination)
            if rollback_archives is None:
                rollback_archives = archives
            else:
                assert archives == rollback_archives, "journal modes produced different OSTFP bytes"
            print(f"{journal}: revocation after staging rolled back native Apply and Undo without changing the saved OSTFP.")
            print(f"{journal}: revocation after durable Undo preparation left the plan inactive; a fresh grant allowed the same Apply.")
            print(f"{journal}: recovered committed Apply and Undo, restored exact OSTFP bytes, and preserved a later edit.")
            print(f"{journal}: the competing client saved during approval and its Undo restored the exact prior OSTFP.")
            print(f"{journal}: closed-session Apply had no durable receipt; reopening allowed a fresh edit and exact Undo.")
            print(f"{journal}: closed-session Undo had no durable receipt; reopening preserved the committed Apply.")
            print(f"{journal}: an overtaken Apply retained its durable receipt and could not Undo the newer project.")
        if evidence_output is not None:
            copytree(Path(workspace) / "evidence", evidence_output)


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 7 and (args[0] == "--server" or args[0] in RECOVERY_MODES) and args[2] in {"delete", "wal"}:
        asyncio.run(serve_fixture(Path(args[1]), args[2], args[3:], recovery=RECOVERY_MODES.get(args[0])))
    else:
        parser = ArgumentParser(description=__doc__)
        parser.add_argument("paths", nargs=4, metavar="FIXTURE")
        parser.add_argument("--reopen-evidence", type=Path, help="Write MCP reopen evidence to a new directory")
        options = parser.parse_args()
        asyncio.run(check(options.paths, options.reopen_evidence))
