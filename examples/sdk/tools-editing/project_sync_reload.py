"""Exercise SQLite revision rebinding after an external OSTFP reload."""

from contextlib import closing
from dataclasses import replace
import json
from os import getpid
from pathlib import Path
import sqlite3
from subprocess import run as run_process
import sys
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
import ostf_sdk as sdk


LIMIT = 1_000_000
LIMITS = sdk.OstfpLimits(LIMIT, 32, LIMIT)
NAMESPACE = "score"


def encode(value):
    return sdk.ByteSequence.capture(json.dumps(value, ensure_ascii=False).encode(), LIMIT)


def project(artifact):
    score = sdk.inspect_native_ostfp_candidate(artifact.copy_bytes(), LIMITS).score.original.copy_bytes()
    decoded = json.loads(score)
    return {"title": encode({"title": decoded["song"]["title"]})}


def title_edit(artifact, title):
    return sdk.replace_candidate_score_title(artifact.copy_bytes(), LIMITS, title)["output"]


def stale(action):
    expect_sdk_error("SDK.STALE_ARTIFACT", action)


def expect_sdk_error(code, action):
    try:
        action()
    except sdk.SdkError as error:
        assert error.diagnostic.code == code
    else:
        raise AssertionError(f"Expected {code}")


def write_checkpoint(database, key, expected_revision, source, operation_id):
    artifact = sdk.ByteSequence.capture(Path(source).read_bytes(), LIMIT)
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        print("ready", flush=True)
        sys.stdin.read()
        try:
            result = storage.replace(key, expected_revision, artifact, operation_id)
        except sdk.SdkError as error:
            if error.diagnostic.code != "SDK.IDEMPOTENCY_CONFLICT":
                raise
            print(json.dumps({"code": error.diagnostic.code}))
        else:
            assert result.state == "saved"
            print(json.dumps({"state": result.state, "revision": result.revision}))


def reopen_velocity(database, key, witness):
    assert getpid() != witness["previousPid"]
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        checkpoint = storage.read(key)
        assert checkpoint.revision == witness["storageRevision"]
        archive = sdk.inspect_native_ostfp_candidate(checkpoint.bytes.copy_bytes(), LIMITS)
        audio = archive.resolve_resource("production.json", "productionAsset", "source-audio")
        def project(item):
            score = json.loads(sdk.inspect_native_ostfp_candidate(item.copy_bytes(), LIMITS).score.original.copy_bytes())
            track = next(item for item in score["tracks"] if item["id"] == witness["trackId"])
            clip = next(item for item in track["clips"] if item["id"] == witness["clipId"])
            note = next(item for item in clip["notes"] if item["id"] == witness["noteId"])
            return {
                "title": encode({"title": score["song"]["title"]}),
                "notes": encode({"notes": [note]}),
                "note-pitch": encode({"pitch": note["pitch"]}),
            }

        title_edit_calls = 0
        reopened_velocity_calls = 0
        velocity_operation = "edit-note-velocity"

        def edit_reopened_velocity(item, payload):
            nonlocal reopened_velocity_calls
            reopened_velocity_calls += 1
            return sdk.write_ostfp_note_velocities(
                item.copy_bytes(), item.identify(), LIMITS, track_id=witness["trackId"], clip_id=witness["clipId"],
                selected_note_ids=[witness["noteId"]], changes=sdk.parse_draft_velocity_changes(payload.copy_bytes()),
                candidate=True,
            )

        def edit_title_locally(item, payload):
            nonlocal title_edit_calls
            title_edit_calls += 1
            output = title_edit(item, json.loads(payload.copy_bytes()))
            edited = sdk.inspect_native_ostfp_candidate(output.copy_bytes(), LIMITS)
            assert edited.resolve_resource("production.json", "productionAsset", "source-audio") == audio
            return output

        mode = witness.get("mode")
        persisted = checkpoint
        active_operation_id = witness.get("operationId")

        def save_reopened(before, after):
            nonlocal persisted
            assert before == persisted.bytes
            result = storage.replace(key, persisted.revision, after, active_operation_id)
            if result.state != "saved":
                return False
            persisted = replace(persisted, revision=result.revision, bytes=after)
            return True

        session = sdk.ExternalOstfSession(str(uuid4()), checkpoint.bytes, project, save_reopened if mode == "save" else None)
        try:
            subscriptions = {}
            clients = {}
            for scope, former in witness["notices"].items():
                operations = {"edit-title": edit_title_locally} if scope == "title" else None
                if scope == "notes" and witness.get("afterRedoVelocity"):
                    operations = {velocity_operation: edit_reopened_velocity}
                snapshot = session.join(scope, operations)
                assert snapshot.project_revision == 1 and snapshot.subscription_id != former["subscriptionId"]
                client = sdk.ProjectSyncClient(snapshot)
                clients[scope] = client
                assert not client.notify(former) and client.read_request() is None
                stale(lambda: session.read(former["subscriptionId"], 1))
                subscriptions[scope] = {
                    "id": snapshot.subscription_id,
                    "revision": snapshot.project_revision,
                    "value": json.loads(client.snapshot.view.copy_bytes()),
                }
            expect_sdk_error("SDK.INVALID_ARGUMENT", session.undo)
            expect_sdk_error("SDK.INVALID_ARGUMENT", session.redo)
            wal_trace = []

            def read_wal_stage(name, previous_revision, grants):
                revision = session.revision
                scopes = {}
                for scope, subscription in grants.items():
                    notice = session.notice(subscription["id"], previous_revision)
                    view = session.read(subscription["id"], revision)
                    assert view.project_revision == revision
                    scopes[scope] = {
                        "notice": notice["projectRevision"] if notice else 0,
                        "value": json.loads(view.view.copy_bytes()),
                    }
                return {"name": name, "revision": revision, "scopes": scopes}

            def capture_wal_stage(name, previous_revision):
                if witness.get("undoOperationId") or witness.get("testRetiredEdit"):
                    wal_trace.append(read_wal_stage(name, previous_revision, subscriptions))

            capture_wal_stage("open", 1)
            updated = {}
            proposed_identity = None
            if mode != "inspect":
                payload = encode(witness["titleAfterReopen"])

                def apply_title(subscription_id):
                    return session.apply(subscription_id, 1, "reopened-title", "edit-title", payload)

                if witness.get("testRetiredEdit"):
                    assert mode == "save"
                    stale(lambda: apply_title(witness["notices"]["title"]["subscriptionId"]))
                    assert title_edit_calls == 0 and session.saved_revision == 1
                    assert session.export_snapshot()[1] == checkpoint.bytes
                    assert storage.read(key) == checkpoint
                    identity = witness["expectedPackageIdentity"]
                    proposed = sdk.ArtifactIdentity(identity["sha256"], identity["byteLength"])
                    assert storage.read_save_receipt(
                        key, checkpoint.revision, proposed, witness["operationId"]) is None
                    capture_wal_stage("retired-edit-denied", 1)
                    assert wal_trace[1] == {**wal_trace[0], "name": "retired-edit-denied"}

                assert apply_title(subscriptions["title"]["id"]) == 2
                for scope, client in clients.items():
                    assert client.notify(session.notice(subscriptions[scope]["id"], 1))
                    assert not client.notify(witness["notices"][scope])
                    request = client.read_request()
                    assert request["projectRevision"] == 2
                    assert client.accept(session.read(request["subscriptionId"], request["projectRevision"]))
                    updated[scope] = {
                        "revision": client.snapshot.project_revision,
                        "value": json.loads(client.snapshot.view.copy_bytes()),
                    }
                assert updated["title"]["value"]["title"] == witness["titleAfterReopen"]
                for name, view in updated.items():
                    if name != "title":
                        assert view["value"] == subscriptions[name]["value"]
                proposed_identity = session.export_snapshot()[1].identify().as_dict()
                capture_wal_stage("edit", 1)
            saving = mode == "save"
            interrupted_before_write = saving and witness.get("interruptSave") == "before-write"
            if saving and "expectedPackageIdentity" in witness:
                assert proposed_identity == witness["expectedPackageIdentity"]
            if saving and not interrupted_before_write:
                assert session.save() == 2
                capture_wal_stage("edit-save", 2)
                assert all(session.notice(scope["id"], 2) is None for scope in subscriptions.values())
                after = storage.read(key)
                assert after.revision != checkpoint.revision and after.bytes == session.export_snapshot()[1]
                saved = {"revision": after.revision, "packageIdentity": after.bytes.identify().as_dict()}
            else:
                assert session.saved_revision == 1 and storage.read(key) == checkpoint
                saved = None
            earlier_save = None
            if "receiptQuery" in witness:
                query = witness["receiptQuery"]
                identity = query["packageIdentity"]
                expected = sdk.ArtifactIdentity(identity["sha256"], identity["byteLength"])
                receipt = storage.read_save_receipt(key, query["expectedRevision"], expected, query["operationId"])
                assert receipt is not None and receipt.state == "saved" and receipt.revision != checkpoint.revision
                expect_sdk_error("SDK.IDEMPOTENCY_CONFLICT", lambda: storage.read_save_receipt(
                    key, query["expectedRevision"], checkpoint.bytes, query["operationId"]))
                assert storage.read(key) == persisted
                earlier_save = {"state": receipt.state, "revision": receipt.revision}
            current_save = None
            if current_query := witness.get("currentReceiptQuery"):
                receipt = storage.read_save_receipt(
                    key, current_query["expectedRevision"], checkpoint.bytes, current_query["operationId"])
                assert receipt is not None and receipt.state == "saved" and receipt.revision == checkpoint.revision
                current_save = {"state": receipt.state, "revision": receipt.revision}

            def save_restored_snapshot(action, expected):
                revision, artifact = session.export_snapshot()
                assert artifact == expected.bytes
                views = project(expected.bytes)
                for name, scope in subscriptions.items():
                    assert session.notice(scope["id"], revision - 1)["projectRevision"] == revision
                    assert session.read(scope["id"], revision).view == views[name]
                capture_wal_stage(action, revision - 1)
                assert session.save() == revision
                capture_wal_stage(action + "-save", revision)
                written = storage.read(key)
                assert written.bytes == expected.bytes
                return {"revision": written.revision, "packageIdentity": written.bytes.identify().as_dict()}

            restored = None
            redone = None
            saved_native_velocity = None
            wal_narrowed = None
            if undo_operation_id := witness.get("undoOperationId"):
                assert saving and not witness.get("interruptSave")
                active_operation_id = undo_operation_id
                assert session.undo() == 3
                restored = save_restored_snapshot("undo", checkpoint)
                if redo_operation_id := witness.get("redoOperationId"):
                    stale_id = "stale-save-after-wal-undo"
                    assert storage.replace(key, checkpoint.revision, after.bytes, stale_id).state == "conflict"
                    assert storage.read_save_receipt(key, checkpoint.revision, after.bytes, stale_id) is None
                    active_operation_id = redo_operation_id
                    assert session.redo() == 4
                    redone = save_restored_snapshot("redo", after)
                    if native := witness.get("afterRedoVelocity"):
                        stale_id = "stale-title-write-after-velocity-reopen-redo"
                        assert storage.replace(key, after.revision, checkpoint.bytes, stale_id).state == "conflict"
                        assert storage.read_save_receipt(key, after.revision, checkpoint.bytes, stale_id) is None
                        active_operation_id = native["operationId"]
                        payload = sdk.ByteSequence.capture(native["proposal"].encode(), LIMIT)
                        identity = native["expectedIdentity"]
                        expected = sdk.ArtifactIdentity(identity["sha256"], identity["byteLength"])

                        def apply(scope):
                            return session.apply(subscriptions[scope]["id"], 4, active_operation_id, velocity_operation, payload)

                        expect_sdk_error("SDK.INVALID_ARGUMENT", lambda: apply("note-pitch"))
                        assert reopened_velocity_calls == 0 and session.revision == 4
                        assert session.export_snapshot()[1] == after.bytes
                        retained = storage.read(key)
                        assert retained.revision == redone["revision"] and retained.bytes == after.bytes
                        assert storage.read_save_receipt(key, redone["revision"], expected, active_operation_id) is None
                        capture_wal_stage("native-velocity-denied", 4)
                        assert apply("notes") == 5 and reopened_velocity_calls == 1
                        capture_wal_stage("native-velocity", 4)
                        assert session.save() == 5
                        capture_wal_stage("native-velocity-save", 5)
                        written = storage.read(key)
                        assert written.bytes.identify() == expected
                        saved_native_velocity = {"revision": written.revision, "packageIdentity": identity}
                if redo_operation_id and "note-pitch" not in subscriptions:
                    retired = subscriptions["notes"]["id"]
                    queued_notice = session.notice(retired, 3)
                    title_before = session.read(subscriptions["title"]["id"], 4)
                    replacement = session.replace_subscription(retired, "note-pitch")
                    assert replacement.subscription_id != retired and replacement.project_revision == 4
                    client = sdk.ProjectSyncClient(replacement)
                    assert not client.notify(queued_notice) and client.read_request() is None
                    stale(lambda: session.read(retired, 4))
                    assert session.read(subscriptions["title"]["id"], 4) == title_before
                    wal_narrowed = {
                        "revision": replacement.project_revision, "retiredNotice": queued_notice["projectRevision"],
                        "value": json.loads(replacement.view.copy_bytes()),
                    }
                    assert wal_narrowed["value"] == {"pitch": subscriptions["notes"]["value"]["notes"][0]["pitch"]}
                    if after_narrow := witness.get("afterNarrow"):
                        stale_id = "stale-save-after-wal-redo"
                        assert storage.replace(key, after.revision, checkpoint.bytes, stale_id).state == "conflict"
                        assert storage.read_save_receipt(key, after.revision, checkpoint.bytes, stale_id) is None
                        title = after_narrow["title"]
                        grants = {"title": subscriptions["title"], "note-pitch": {"id": replacement.subscription_id}}
                        payload = encode(title)

                        def apply_title(subscription_id, revision):
                            return session.apply(subscription_id, revision, "edit-after-note-narrowed", "edit-title", payload)

                        previous = storage.read(key)
                        previous_views = read_wal_stage("before-denials", 4, grants)["scopes"]
                        previous_calls = title_edit_calls
                        redo_receipt = storage.read_save_receipt(
                            key, restored["revision"], previous.bytes, witness["redoOperationId"])
                        assert redo_receipt is not None and redo_receipt.state == "saved"
                        assert redo_receipt.revision == previous.revision
                        identity = after_narrow["expectedIdentity"]
                        expected_identity = sdk.ArtifactIdentity(identity["sha256"], identity["byteLength"])
                        denials = (
                            ("narrowed-retired-edit-denied", retired, "SDK.STALE_ARTIFACT"),
                            ("narrowed-pitch-edit-denied", replacement.subscription_id, "SDK.INVALID_ARGUMENT"),
                        )
                        stages = []
                        for name, subscription_id, code in denials:
                            expect_sdk_error(code, lambda: apply_title(subscription_id, 4))
                            assert title_edit_calls == previous_calls
                            assert session.revision == session.saved_revision == 4
                            assert session.export_snapshot()[1] == previous.bytes
                            assert storage.read(key) == previous
                            assert storage.read_save_receipt(
                                key, restored["revision"], previous.bytes, witness["redoOperationId"]) == redo_receipt
                            assert storage.read_save_receipt(
                                key, previous.revision, expected_identity, after_narrow["operationId"]) is None
                            stage = read_wal_stage(name, 4, grants)
                            assert stage["scopes"] == previous_views
                            stages.append(stage)
                        assert apply_title(grants["title"]["id"], 4) == 5
                        assert title_edit_calls == previous_calls + 1
                        edited = read_wal_stage("narrowed-edit", 4, grants)
                        assert edited["scopes"]["title"]["value"] == {"title": title}
                        assert edited["scopes"]["note-pitch"]["value"] == wal_narrowed["value"]
                        active_operation_id = after_narrow["operationId"]
                        assert session.save() == 5
                        written = storage.read(key)
                        saved_stage = read_wal_stage("narrowed-edit-save", 5, grants)
                        expect_sdk_error("SDK.IDEMPOTENCY_CONFLICT", lambda: apply_title(grants["title"]["id"], 5))
                        assert title_edit_calls == previous_calls + 1 and session.saved_revision == 5
                        replay = read_wal_stage("narrowed-edit-replay-denied", 5, grants)
                        assert replay["revision"] == 5 and replay["scopes"] == saved_stage["scopes"]
                        assert session.export_snapshot()[1] == written.bytes
                        assert storage.read(key) == written
                        receipt = storage.read_save_receipt(
                            key, previous.revision, expected_identity, after_narrow["operationId"])
                        assert receipt is not None and receipt.state == "saved" and receipt.revision == written.revision
                        wal_narrowed["followup"] = {
                            "stages": [*stages, edited, saved_stage, replay],
                            "saved": {"revision": written.revision, "packageIdentity": written.bytes.identify().as_dict()},
                        }
                        if after_replay := witness.get("afterReplay"):
                            next_title = after_replay["title"]
                            assert session.apply(grants["title"]["id"], 5, "fresh-edit-after-replay",
                                                 "edit-title", encode(next_title)) == 6
                            assert title_edit_calls == previous_calls + 2
                            next_stage = read_wal_stage("narrowed-fresh-edit", 5, grants)
                            assert next_stage["scopes"]["title"]["value"] == {"title": next_title}
                            assert next_stage["scopes"]["note-pitch"]["value"] == wal_narrowed["value"]
                            active_operation_id = after_replay["operationId"]
                            assert session.save() == 6
                            next_saved = storage.read(key)
                            assert next_saved.bytes.identify().as_dict() == after_replay["expectedIdentity"]
                            assert storage.read_save_receipt(
                                key, previous.revision, expected_identity, after_narrow["operationId"]) == receipt
                            followup = wal_narrowed["followup"]
                            followup["stages"].extend([next_stage, read_wal_stage("narrowed-fresh-edit-save", 6, grants)])
                            followup["nextSaved"] = {
                                "revision": next_saved.revision, "packageIdentity": after_replay["expectedIdentity"],
                            }
                            followup["notices"] = {
                                scope: session.notice(grant["id"], 5) for scope, grant in grants.items()
                            }
                        stale(lambda: session.read(retired, session.revision))
            conflict_reload = None
            resumed_save = None
            resumed_conflict = None
            save_after_retry_conflict = None
            undo_after_retry_conflict = None
            redo_after_retry_conflict = None
            velocity_after_retry_conflict = None
            if competing := witness.get("competingSave"):
                assert saving and witness["testRetiredEdit"]
                assert session.apply(subscriptions["title"]["id"], 2, "edit-before-wal-conflict",
                                     "edit-title", encode(competing["title"])) == 3
                capture_wal_stage("conflict-local-edit", 2)
                local = session.export_snapshot()[1]
                identity = competing["localIdentity"]
                assert local.identify().as_dict() == identity
                def save_from_independent_writer(previous_revision, source, operation_id):
                    result = run_process(
                        [competing["node"], competing["writer"], str(database), key, previous_revision, source, operation_id],
                        input="", encoding="utf-8", capture_output=True, timeout=20, check=True,
                    )
                    _, receipt_json = result.stdout.strip().splitlines()
                    current = storage.read(key)
                    receipt = storage.read_save_receipt(key, previous_revision, current.bytes, operation_id)
                    assert receipt is not None and receipt.state == "saved" and receipt.revision == current.revision
                    assert json.loads(receipt_json) == {"state": receipt.state, "revision": receipt.revision}
                    return current

                winner = save_from_independent_writer(after.revision, competing["winnerPath"], competing["winnerOperationId"])
                active_operation_id = competing["operationId"]
                stale(session.save)
                assert session.saved_revision == 2 and session.export_snapshot()[1] == local
                assert storage.read(key) == winner
                expected = sdk.ArtifactIdentity(identity["sha256"], identity["byteLength"])
                assert storage.read_save_receipt(key, after.revision, expected, active_operation_id) is None
                stale(lambda: session.reload_saved(3, winner.bytes))
                capture_wal_stage("conflict-save-denied", 3)

                assert session.discard_and_reload_saved(3, winner.bytes) == 4
                persisted = winner
                assert session.saved_revision == 4 and session.export_snapshot()[1] == winner.bytes
                expect_sdk_error("SDK.INVALID_ARGUMENT", session.undo)
                capture_wal_stage("conflict-reloaded", 3)
                conflict_reload = {"revision": winner.revision, "packageIdentity": winner.bytes.identify().as_dict()}
                if after_reload := witness.get("afterReload"):
                    new_title = after_reload["title"]
                    assert session.apply(subscriptions["title"]["id"], 4, "edit-after-wal-reload",
                                         "edit-title", encode(new_title)) == 5
                    stage = read_wal_stage("conflict-resumed-edit", 4, subscriptions)
                    assert stage["scopes"]["title"]["value"] == {"title": new_title}
                    assert stage["scopes"]["note-pitch"]["value"] == subscriptions["note-pitch"]["value"]
                    wal_trace.append(stage)
                    active_operation_id = after_reload["operationId"]
                    if after_reload.get("failReceiptFirst"):
                        draft_bytes = session.export_snapshot()[1]
                        with closing(sqlite3.connect(database, isolation_level=None)) as fault:
                            fault.execute("""CREATE TRIGGER fail_resumed_receipt AFTER INSERT ON ostf_checkpoint_receipts
                                BEGIN SELECT RAISE(ABORT, 'injected resumed receipt failure'); END""")
                            try:
                                session.save()
                            except sqlite3.IntegrityError as error:
                                assert "injected resumed receipt failure" in str(error)
                            else:
                                raise AssertionError("Expected resumed Save to roll back")
                            finally:
                                fault.execute("DROP TRIGGER fail_resumed_receipt")
                        assert session.revision == 5 and session.saved_revision == 4
                        assert session.export_snapshot()[1] == draft_bytes
                        assert storage.read(key) == winner
                        earlier = storage.read_save_receipt(
                            key, after.revision, winner.bytes, competing["winnerOperationId"])
                        assert earlier is not None and earlier.state == "saved" and earlier.revision == winner.revision
                        assert storage.read_save_receipt(key, winner.revision, draft_bytes, active_operation_id) is None
                        capture_wal_stage("conflict-resumed-save-failed", 5)
                    if intervening := after_reload.get("intervening"):
                        replacement = save_from_independent_writer(
                            winner.revision, intervening["path"], intervening["operationId"])
                        working = session.export_snapshot()[1]
                        stale(session.save)
                        assert session.revision == 5 and session.saved_revision == 4
                        assert session.export_snapshot()[1] == working
                        assert storage.read(key) == replacement
                        assert storage.read_save_receipt(key, winner.revision, working, active_operation_id) is None
                        rejected = read_wal_stage("conflict-resumed-retry-denied", 5, subscriptions)
                        assert rejected["scopes"] == wal_trace[-1]["scopes"]
                        wal_trace.append(rejected)
                        resumed_conflict = {
                            "revision": replacement.revision, "packageIdentity": replacement.bytes.identify().as_dict(),
                        }
                        if followup := intervening.get("followup"):
                            stale(lambda: session.reload_saved(5, replacement.bytes))
                            assert session.discard_and_reload_saved(5, replacement.bytes) == 6
                            persisted = replacement
                            assert session.saved_revision == 6 and session.export_snapshot()[1] == replacement.bytes
                            expect_sdk_error("SDK.INVALID_ARGUMENT", session.undo)
                            capture_wal_stage("retry-conflict-reloaded", 5)
                            assert session.apply(subscriptions["title"]["id"], 6, "edit-after-retry-conflict",
                                                 "edit-title", encode(followup["title"])) == 7
                            edited = read_wal_stage("retry-conflict-edited", 6, subscriptions)
                            assert edited["scopes"]["title"]["value"] == {"title": followup["title"]}
                            assert edited["scopes"]["note-pitch"]["value"] == subscriptions["note-pitch"]["value"]
                            wal_trace.append(edited)
                            active_operation_id = followup["operationId"]
                            assert session.save() == 7
                            written = storage.read(key)
                            assert written.bytes.identify().as_dict() == followup["expectedIdentity"]
                            assert storage.read_save_receipt(key, winner.revision, working, after_reload["operationId"]) is None
                            receipt = storage.read_save_receipt(key, replacement.revision, written.bytes, active_operation_id)
                            assert receipt is not None and receipt.state == "saved" and receipt.revision == written.revision
                            capture_wal_stage("retry-conflict-saved", 7)
                            save_after_retry_conflict = {
                                "revision": written.revision, "packageIdentity": followup["expectedIdentity"],
                            }
                            if recovery_undo_id := followup.get("undoOperationId"):
                                active_operation_id = recovery_undo_id
                                assert session.undo() == 8
                                assert session.export_snapshot()[1] == replacement.bytes
                                capture_wal_stage("retry-conflict-undo", 7)
                                assert session.save() == 8
                                restored_undo = storage.read(key)
                                assert restored_undo.bytes == replacement.bytes
                                undo_receipt = storage.read_save_receipt(key, written.revision, restored_undo.bytes,
                                                                         recovery_undo_id)
                                earlier = storage.read_save_receipt(key, winner.revision, restored_undo.bytes,
                                                                    intervening["operationId"])
                                assert undo_receipt is not None and undo_receipt.revision == restored_undo.revision
                                assert earlier is not None and earlier.revision == replacement.revision
                                capture_wal_stage("retry-conflict-undo-save", 8)
                                undo_after_retry_conflict = {
                                    "revision": restored_undo.revision,
                                    "packageIdentity": restored_undo.bytes.identify().as_dict(),
                                }
                                if recovery_redo_id := followup.get("redoOperationId"):
                                    stale_id = "stale-retry-conflict-undo-overwrite"
                                    assert storage.replace(key, replacement.revision,
                                                           written.bytes, stale_id).state == "conflict"
                                    assert storage.read_save_receipt(key, replacement.revision, written.bytes, stale_id) is None
                                    active_operation_id = recovery_redo_id
                                    assert session.redo() == 9
                                    assert session.export_snapshot()[1] == written.bytes
                                    capture_wal_stage("retry-conflict-redo", 8)
                                    assert session.save() == 9
                                    restored_redo = storage.read(key)
                                    assert restored_redo.bytes == written.bytes
                                    redo_receipt = storage.read_save_receipt(
                                        key, restored_undo.revision, restored_redo.bytes, recovery_redo_id)
                                    earlier_edit = storage.read_save_receipt(
                                        key, replacement.revision, restored_redo.bytes, followup["operationId"])
                                    assert redo_receipt is not None and redo_receipt.revision == restored_redo.revision
                                    assert earlier_edit is not None and earlier_edit.revision == written.revision
                                    capture_wal_stage("retry-conflict-redo-save", 9)
                                    redo_after_retry_conflict = {
                                        "revision": restored_redo.revision,
                                        "packageIdentity": restored_redo.bytes.identify().as_dict(),
                                    }
                                    stale_redo_id = "stale-retry-conflict-redo-overwrite"
                                    assert storage.replace(key, written.revision, replacement.bytes, stale_redo_id).state == "conflict"
                                    assert storage.read_save_receipt(key, written.revision, replacement.bytes, stale_redo_id) is None
                                    velocity_edit = followup["velocityEdit"]
                                    change = velocity_edit["change"]
                                    velocity_operation = "edit-note-velocity"
                                    velocity_edit_calls = 0

                                    def edit_velocity(item, payload):
                                        nonlocal velocity_edit_calls
                                        velocity_edit_calls += 1
                                        return sdk.write_ostfp_note_velocities(
                                            item.copy_bytes(), item.identify(), LIMITS,
                                            track_id=witness["trackId"], clip_id=witness["clipId"],
                                            selected_note_ids=[witness["noteId"]],
                                            changes=sdk.parse_draft_velocity_changes(payload.copy_bytes()), candidate=True,
                                        )

                                    editor = session.join("notes", {velocity_operation: edit_velocity})

                                    def read_note(revision):
                                        return json.loads(session.read(editor.subscription_id, revision).view.copy_bytes())["notes"][0]

                                    before = read_note(9)
                                    active_operation_id = velocity_edit["operationId"]
                                    payload = encode([change])

                                    def apply_velocity(subscription_id):
                                        return session.apply(subscription_id, 9, active_operation_id, velocity_operation, payload)

                                    expect_sdk_error("SDK.INVALID_ARGUMENT",
                                                     lambda: apply_velocity(subscriptions["note-pitch"]["id"]))
                                    assert velocity_edit_calls == 0
                                    assert session.revision == session.saved_revision == 9
                                    assert session.export_snapshot()[1] == restored_redo.bytes
                                    assert read_note(9) == before
                                    assert storage.read(key) == restored_redo
                                    identity = velocity_edit["expectedIdentity"]
                                    expected_identity = sdk.ArtifactIdentity(identity["sha256"], identity["byteLength"])
                                    assert storage.read_save_receipt(
                                        key, restored_redo.revision, expected_identity, active_operation_id) is None
                                    capture_wal_stage("retry-conflict-velocity-denied", 9)
                                    assert apply_velocity(editor.subscription_id) == 10
                                    assert velocity_edit_calls == 1
                                    assert read_note(10) == {**before, "velocity": change["after"]}
                                    capture_wal_stage("retry-conflict-velocity", 9)
                                    assert session.save() == 10
                                    stored = storage.read(key)
                                    stored_archive = sdk.inspect_native_ostfp_candidate(stored.bytes.copy_bytes(), LIMITS)
                                    assert stored_archive.resolve_resource("production.json", "productionAsset", "source-audio") == audio
                                    receipt = storage.read_save_receipt(
                                        key, restored_redo.revision, stored.bytes, active_operation_id)
                                    assert receipt is not None and receipt.state == "saved" and receipt.revision == stored.revision
                                    capture_wal_stage("retry-conflict-velocity-save", 10)
                                    editor_notice = session.notice(editor.subscription_id, 9)
                                    assert editor_notice is not None
                                    velocity_after_retry_conflict = {
                                        "revision": stored.revision, "packageIdentity": stored.bytes.identify().as_dict(),
                                        "pid": getpid(),
                                        "noteView": {"notes": [read_note(10)]},
                                        "notices": {
                                            **{scope: session.notice(grant["id"], 9) for scope, grant in subscriptions.items()},
                                            "notes": editor_notice,
                                        },
                                    }
                    else:
                        assert session.save() == 5
                        resumed = storage.read(key)
                        resumed_archive = sdk.inspect_native_ostfp_candidate(resumed.bytes.copy_bytes(), LIMITS)
                        assert resumed_archive.resolve_resource("production.json", "productionAsset", "source-audio") == audio
                        identity = after_reload["expectedIdentity"]
                        assert resumed.bytes.identify().as_dict() == identity
                        receipt = storage.read_save_receipt(key, winner.revision, resumed.bytes, active_operation_id)
                        assert receipt is not None and receipt.state == "saved" and receipt.revision == resumed.revision
                        earlier = storage.read_save_receipt(key, after.revision, winner.bytes, competing["winnerOperationId"])
                        assert earlier is not None and earlier.state == "saved" and earlier.revision == winner.revision
                        assert storage.read_save_receipt(key, after.revision, local, competing["operationId"]) is None
                        capture_wal_stage("conflict-resumed-save", 5)
                        resumed_save = {"revision": resumed.revision, "packageIdentity": identity}
            if saving and witness.get("interruptSave"):
                return None
            return {
                "storageRevision": checkpoint.revision,
                "packageIdentity": checkpoint.bytes.identify().as_dict(),
                "audioIdentity": audio.identify().as_dict(),
                "subscriptions": subscriptions,
                "updated": updated,
                "proposedIdentity": proposed_identity,
                "saved": saved,
                **({"restored": restored} if restored is not None else {}),
                **({"redone": redone} if redone is not None else {}),
                **({"savedNativeVelocity": saved_native_velocity} if saved_native_velocity is not None else {}),
                **({"walTrace": wal_trace} if wal_trace else {}),
                **({"walNarrowed": wal_narrowed} if wal_narrowed is not None else {}),
                "earlierSave": earlier_save,
                **({"currentSave": current_save} if current_save is not None else {}),
                **({"conflictReload": conflict_reload} if conflict_reload is not None else {}),
                **({"resumedSave": resumed_save} if resumed_save is not None else {}),
                **({"resumedConflict": resumed_conflict} if resumed_conflict is not None else {}),
                **({"saveAfterRetryConflict": save_after_retry_conflict} if save_after_retry_conflict is not None else {}),
                **({"undoAfterRetryConflict": undo_after_retry_conflict} if undo_after_retry_conflict is not None else {}),
                **({"redoAfterRetryConflict": redo_after_retry_conflict} if redo_after_retry_conflict is not None else {}),
                **({"velocityAfterRetryConflict": velocity_after_retry_conflict} if velocity_after_retry_conflict is not None else {}),
            }
        finally:
            session.close()


def run(source, output):
    original = sdk.ByteSequence.capture(source.read_bytes(), LIMIT)
    database = output / "python-reload.sqlite"
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as competing:
            assert storage.replace(NAMESPACE, None, original).state == "saved"
            initial = storage.read(NAMESPACE)
            baseline_revision, baseline_bytes = initial.revision, initial.bytes
            attempts = []
            unconfirmed_operation = "unconfirmed-after-reload"
            competing_operation = "competing-after-reload"
            intervening = None
            unavailable_view = None
            resumed = False

            def project_view(artifact):
                if artifact is unavailable_view:
                    raise RuntimeError("View projection unavailable")
                return project(artifact)

            def replace(before, after):
                nonlocal baseline_revision, baseline_bytes, intervening
                expected = baseline_revision
                assert before.copy_bytes() == baseline_bytes.copy_bytes()
                attempts.append(expected)
                if resumed:
                    result = storage.replace(NAMESPACE, expected, after, "save-after-discard")
                    if result.state != "saved":
                        return False
                    baseline_revision, baseline_bytes = result.revision, after
                    return True
                if len(attempts) > 1:
                    # The second request is lost before SQLite receives it.
                    if len(attempts) > 2:
                        retry = storage.replace(NAMESPACE, expected, after, unconfirmed_operation)
                        assert retry.state == "conflict"
                    assert storage.read_save_receipt(NAMESPACE, expected, after, unconfirmed_operation) is None
                    return False
                operation = "first-save-after-reload"
                # An external commit lands before recovery of the discarded response.
                storage.replace(NAMESPACE, expected, after, operation)
                committed = competing.read(NAMESPACE)
                assert committed.bytes.copy_bytes() == after.copy_bytes()
                intervening = save_externally(title_edit(after, "Intervening external title"), committed.revision)
                result = competing.read_save_receipt(NAMESPACE, expected, after, operation)
                assert result is not None and result.state == "saved" and result.revision == committed.revision
                baseline_revision, baseline_bytes = result.revision, after
                return True

            session = sdk.ExternalOstfSession("python-reload-reference", baseline_bytes, project_view, replace)

            def reload(expected_revision, checkpoint):
                nonlocal baseline_revision, baseline_bytes
                revision = session.reload_saved(expected_revision, checkpoint.bytes)
                baseline_revision, baseline_bytes = checkpoint.revision, checkpoint.bytes
                return revision

            def save_externally(artifact, expected, operation=None):
                result = competing.replace(NAMESPACE, expected, artifact, operation)
                assert result.state == "saved"
                checkpoint = storage.read(NAMESPACE)
                assert checkpoint.revision == result.revision
                return checkpoint

            try:
                editor = session.join("title", {
                    "title": lambda artifact, payload: title_edit(artifact, json.loads(payload.copy_bytes())),
                }).subscription_id
                external = save_externally(title_edit(baseline_bytes, "Reloaded external title"), baseline_revision)
                before_reload = baseline_revision, baseline_bytes
                original_view = session.read(editor, 1).view.copy_bytes()
                unavailable_view = external.bytes
                try:
                    reload(1, external)
                except RuntimeError as error:
                    assert str(error) == "View projection unavailable"
                else:
                    raise AssertionError("Expected the failed view projection to abort the reload")
                assert (baseline_revision, baseline_bytes) == before_reload
                assert session.saved_revision == session.revision == 1
                assert session.notice(editor, 1) is None
                assert session.read(editor, 1).view.copy_bytes() == original_view
                still_external = storage.read(NAMESPACE)
                assert still_external.revision == external.revision
                assert still_external.bytes.copy_bytes() == external.bytes.copy_bytes()
                unavailable_view = None
                assert reload(1, external) == session.saved_revision == 2
                assert session.notice(editor, 1)["projectRevision"] == 2
                assert json.loads(session.read(editor, 2).view.copy_bytes()) == {"title": "Reloaded external title"}
                assert session.apply(editor, 2, "first-after-reload", "title", encode("First local save after reload")) == 3
                assert session.save() == 3
                assert attempts[-1] == external.revision
                saved = session.export_snapshot()[1]
                current = storage.read(NAMESPACE)
                assert baseline_revision != intervening.revision == current.revision
                assert current.bytes.copy_bytes() == intervening.bytes.copy_bytes()
                assert session.notice(editor, 3) is None
                assert reload(3, intervening) == 4
                assert json.loads(session.read(editor, 4).view.copy_bytes()) == {"title": "Intervening external title"}

                same_bytes = save_externally(baseline_bytes, baseline_revision)
                assert same_bytes.revision != baseline_revision
                assert reload(4, same_bytes) == 4
                assert session.notice(editor, 4) is None
                assert session.apply(editor, 4, "second-after-reload", "title", encode("Unsaved title after reload")) == 5
                revision, local = session.export_snapshot()
                assert revision == 5
                winner = save_externally(local, same_bytes.revision, competing_operation)
                receipt = storage.read_save_receipt(NAMESPACE, same_bytes.revision, local, competing_operation)
                assert receipt is not None and receipt.state == "saved" and receipt.revision == winner.revision
                stale(lambda: reload(5, winner))
                stale(session.save)
                assert session.saved_revision == 4
                stale(session.save)
                assert attempts == [external.revision, same_bytes.revision, same_bytes.revision]
                assert session.saved_revision == 4 and session.revision == 5
                assert session.notice(editor, 5) is None
                assert storage.read(NAMESPACE).revision == winner.revision
                assert storage.read(NAMESPACE).bytes.copy_bytes() == winner.bytes.copy_bytes()
                assert storage.read(NAMESPACE).bytes.copy_bytes() == local.copy_bytes()
                assert session.export_snapshot()[1].copy_bytes() == local.copy_bytes()
                assert session.undo() == 6
                assert session.notice(editor, 5)["projectRevision"] == 6
                assert session.export_snapshot()[1].copy_bytes() == same_bytes.bytes.copy_bytes()
                stale(lambda: reload(6, winner))
                assert session.saved_revision == 4
                stale(lambda: session.discard_and_reload_saved(5, winner.bytes))
                unavailable_view = winner.bytes
                try:
                    session.discard_and_reload_saved(6, winner.bytes)
                except RuntimeError as error:
                    assert str(error) == "View projection unavailable"
                else:
                    raise AssertionError("Expected a projection failure during discard and reload")
                assert session.revision == 6 and session.saved_revision == 4
                assert session.notice(editor, 6) is None
                assert baseline_revision == same_bytes.revision
                assert session.redo() == 7
                assert session.export_snapshot()[1].copy_bytes() == winner.bytes.copy_bytes()
                unavailable_view = None
                assert session.discard_and_reload_saved(7, winner.bytes) == session.saved_revision == 8
                baseline_revision, baseline_bytes = winner.revision, winner.bytes
                assert session.notice(editor, 7)["projectRevision"] == 8
                for action in (session.undo, session.redo):
                    try:
                        action()
                    except sdk.SdkError as error:
                        assert error.diagnostic.code == "SDK.INVALID_ARGUMENT"
                    else:
                        raise AssertionError("Expected the old history to be cleared")
                assert session.reload_saved(8, winner.bytes) == 8
                assert session.notice(editor, 8) is None
                assert storage.read(NAMESPACE).revision == winner.revision
                assert attempts == [external.revision, same_bytes.revision, same_bytes.revision]
                resumed = True
                assert session.apply(editor, 8, "edit-after-discard", "title", encode("Saved after explicit reload")) == 9
                assert session.save() == 9
                assert attempts[-1] == winner.revision
                resumed_save = storage.read(NAMESPACE).bytes
                assert resumed_save.copy_bytes() == session.export_snapshot()[1].copy_bytes()
                for name, artifact in (("python-reload-saved.ostfp", saved),
                                       ("python-reload-intervening.ostfp", intervening.bytes),
                                       ("python-reload-local.ostfp", local),
                                       ("python-reload-winner.ostfp", winner.bytes),
                                       ("python-reload-resumed.ostfp", resumed_save)):
                    with (output / name).open("xb") as stream:
                        stream.write(artifact.copy_bytes())
            finally:
                session.close()


def verify_reconnected_proposal(source, output, node):
    original = sdk.ByteSequence.capture(source.read_bytes(), LIMIT)
    retired_bytes = (output / "retired-scale-proposal.json").read_bytes()
    preview_bytes = (output / "preview-scale-proposal.json").read_bytes()
    replacement_bytes = (output / "replacement-scale-proposal.json").read_bytes()
    assert retired_bytes == preview_bytes == replacement_bytes
    fresh_bytes = (output / "fresh-scale-proposal.json").read_bytes()
    assert fresh_bytes == replacement_bytes
    recovery_bytes = (output / "redo-recovery-proposal.json").read_bytes()
    pending_proposal = (output / "redo-retired-proposal.json").read_bytes()
    retained_proposal = (output / "redo-retained-proposal.json").read_bytes()
    pre_undo_proposal = (output / "redo-held-across-undo.json").read_bytes()
    post_undo_proposal = (output / "redo-requested-after-undo.json").read_bytes()
    velocity_proposal = (output / "branch-velocity-proposal.json").read_bytes()
    assert pending_proposal == recovery_bytes
    scale_range = json.loads((output / "reconnected-scale-request.json").read_bytes())["input"]

    def harmony(artifact):
        score = sdk.inspect_native_ostfp_candidate(artifact.copy_bytes(), LIMITS).score.original
        decoded = json.loads(score.copy_bytes())
        note = decoded["tracks"][0]["clips"][1]["notes"][0]
        return {"harmony": encode({"scales": decoded["harmony"]["scales"]}),
                "notes": encode({"notes": [note]}),
                "title": encode({"title": decoded["song"]["title"]}),
                "sections": encode({"sections": decoded["timeline"]["sections"]})}

    omit_sections_from_projection = False

    def project_views(artifact):
        views = harmony(artifact)
        if omit_sections_from_projection:
            del views["sections"]
        return views

    def edit(artifact, payload):
        return sdk.write_ostfp_scale_additions(
            artifact.copy_bytes(), artifact.identify(), LIMITS, scale_range["startTick"],
            scale_range["endTick"], payload.copy_bytes(), candidate=True,
        )

    database = output / "python-native-proposal.sqlite"
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        assert storage.replace(NAMESPACE, None, original).state == "saved"
        initial = storage.read(NAMESPACE)
        revision = initial.revision
        persisted = initial.bytes

        def save(before, after):
            nonlocal revision, persisted
            assert before == persisted
            result = storage.replace(NAMESPACE, revision, after)
            if result.state != "saved":
                return False
            revision, persisted = result.revision, after
            return True

        retired = sdk.ExternalOstfSession("python-native-retired", original, harmony)
        replacement = sdk.ExternalOstfSession("python-native-replacement", original, project_views, save)
        try:
            handlers = {"edit-scale": edit}
            old = retired.join("harmony", handlers)
            preview = replacement.join("harmony")
            assert old.project_revision == preview.project_revision == 1
            assert old.subscription_id != preview.subscription_id
            retired.leave(old.subscription_id)

            def apply(grant, project_revision, proposal, proposal_id="scale-after-reconnect"):
                return replacement.apply(grant.subscription_id, project_revision, proposal_id, "edit-scale",
                                         sdk.ByteSequence.capture(proposal, LIMIT))

            stale(lambda: apply(old, 1, retired_bytes))
            expect_sdk_error("SDK.INVALID_ARGUMENT", lambda: apply(preview, 1, preview_bytes))
            assert replacement.export_snapshot() == (1, original)
            assert replacement.notice(preview.subscription_id, 1) is None
            assert storage.read(NAMESPACE) == initial

            new = replacement.replace_subscription(preview.subscription_id, "harmony", handlers)
            assert new.project_revision == 1 and new.subscription_id != preview.subscription_id
            stale(lambda: apply(preview, 1, preview_bytes))
            title = replacement.join("title", {"title": lambda item, payload: title_edit(item, json.loads(payload.copy_bytes()))})
            assert replacement.apply(title.subscription_id, 1, "host-title", "title", encode("Host title before approval")) == 2
            assert replacement.notice(new.subscription_id, 1)["projectRevision"] == 2
            assert replacement.save() == 2
            host_save = storage.read(NAMESPACE)
            fresh = replacement.read(new.subscription_id, 2)
            assert fresh.subscription_id == new.subscription_id and fresh.view == new.view
            stale(lambda: apply(new, 1, replacement_bytes, "pending-before-title"))
            assert replacement.export_snapshot() == (2, host_save.bytes)
            assert replacement.notice(new.subscription_id, 2) is None
            assert storage.read(NAMESPACE) == host_save
            assert apply(fresh, fresh.project_revision, fresh_bytes) == 3
            assert replacement.notice(new.subscription_id, 2)["projectRevision"] == 3
            assert replacement.save() == 3
            saved = storage.read(NAMESPACE)
            assert saved.bytes == replacement.export_snapshot()[1] and saved.revision != host_save.revision
            assert json.loads(project(saved.bytes)["title"].copy_bytes())["title"] == "Host title before approval"
            expect_sdk_error("SDK.IDEMPOTENCY_CONFLICT", lambda: apply(fresh, 3, fresh_bytes))
            assert replacement.export_snapshot() == (3, saved.bytes)
            assert replacement.notice(new.subscription_id, 3) is None
            assert storage.read(NAMESPACE) == saved

            assert replacement.undo() == 4
            assert replacement.notice(new.subscription_id, 3)["projectRevision"] == 4
            assert replacement.read(new.subscription_id, 4).view == new.view
            assert replacement.save() == 4
            assert storage.read(NAMESPACE).bytes == host_save.bytes
            assert replacement.undo() == 5
            assert replacement.save() == 5
            restored = storage.read(NAMESPACE)
            assert restored.bytes == original and restored.revision != saved.revision
            expect_sdk_error("SDK.IDEMPOTENCY_CONFLICT", lambda: apply(fresh, 5, fresh_bytes))
            assert replacement.notice(new.subscription_id, 5) is None
            assert storage.read(NAMESPACE) == restored
            stale(lambda: apply(new, 1, replacement_bytes, "pending-before-title"))
            assert replacement.notice(new.subscription_id, 5) is None
            assert storage.read(NAMESPACE) == restored

            for expected_revision, expected in ((6, host_save), (7, saved)):
                assert replacement.redo() == expected_revision
                assert replacement.notice(new.subscription_id, expected_revision - 1)["projectRevision"] == expected_revision
                expected_views = harmony(expected.bytes)
                for grant, scope in ((title, "title"), (new, "harmony")):
                    assert replacement.read(grant.subscription_id, expected_revision).view == expected_views[scope]
                assert replacement.save() == expected_revision
                assert storage.read(NAMESPACE).bytes == expected.bytes
                assert replacement.notice(new.subscription_id, expected_revision) is None

            assert replacement.undo() == 8
            assert replacement.save() == 8
            scopes = (title, new)
            trace = output / "redo-sync-python"
            trace.mkdir()

            def capture_stage(name, previous_revision, advances):
                current = replacement.revision
                for grant, scope in zip(scopes, ("title", "harmony")):
                    notice = replacement.notice(grant.subscription_id, previous_revision)
                    expected = {"subscriptionId": grant.subscription_id, "projectRevision": current} if advances else None
                    assert notice == expected
                    snapshot = replacement.read(grant.subscription_id, current)
                    assert snapshot.subscription_id == grant.subscription_id and snapshot.project_revision == current
                    (trace / f"{name}-{scope}.json").write_bytes(snapshot.view.copy_bytes())
                (trace / f"{name}-revision.txt").write_text(str(current), encoding="ascii")
                (trace / f"{name}-notice.txt").write_text(str(notice["projectRevision"] if notice else 0), encoding="ascii")

            capture_stage("initial", 8, False)
            assert replacement.redo() == 9
            capture_stage("redo", 8, True)
            pending = [replacement.read(grant.subscription_id, 9).view for grant in scopes]
            for grant in scopes:
                assert replacement.notice(grant.subscription_id, 8)["projectRevision"] == 9
            external = title_edit(host_save.bytes, "External title after Redo")
            external_path = output / "python-redo-winner.ostfp"
            with external_path.open("xb") as stream:
                stream.write(external.copy_bytes())
            writer = Path(__file__).with_name("project-sync-writer.mjs")
            external_revision = run_process(
                [node, str(writer), str(database), NAMESPACE, revision, str(external_path)],
                check=True, capture_output=True, text=True, timeout=20,
            ).stdout
            for stage in ("conflict", "retry"):
                stale(replacement.save)
                assert replacement.saved_revision == 8
                assert replacement.export_snapshot() == (9, saved.bytes)
                for grant, view in zip(scopes, pending):
                    assert replacement.notice(grant.subscription_id, 9) is None
                    assert replacement.read(grant.subscription_id, 9).view == view
                winner = storage.read(NAMESPACE)
                assert winner.revision == external_revision and winner.bytes == external
                capture_stage(stage, 9, False)
            stale(lambda: replacement.reload_saved(9, winner.bytes))
            stale(lambda: replacement.discard_and_reload_saved(8, winner.bytes))
            assert replacement.export_snapshot() == (9, saved.bytes) and replacement.saved_revision == 8
            capture_stage("rejected-reload", 9, False)
            assert replacement.discard_and_reload_saved(9, winner.bytes) == 10
            revision, persisted = winner.revision, winner.bytes
            assert replacement.saved_revision == 10
            capture_stage("reload", 9, True)
            for action in (replacement.undo, replacement.redo):
                expect_sdk_error("SDK.INVALID_ARGUMENT", action)
            reloaded_views = harmony(winner.bytes)
            for grant, scope in ((title, "title"), (new, "harmony")):
                assert replacement.notice(grant.subscription_id, 9)["projectRevision"] == 10
                assert replacement.read(grant.subscription_id, 10).view == reloaded_views[scope]
            reloaded = replacement.read(new.subscription_id, 10)
            expect_sdk_error("SDK.IDEMPOTENCY_CONFLICT", lambda: apply(reloaded, 10, fresh_bytes))
            assert replacement.notice(new.subscription_id, 10) is None
            tracked_edit_calls = 0
            inspect_pending_edit = None

            def counted_edit(item, payload):
                nonlocal tracked_edit_calls
                tracked_edit_calls += 1
                candidate = edit(item, payload)
                if inspect_pending_edit is not None:
                    inspect_pending_edit(candidate)
                return candidate

            editable = replacement.join("harmony", {"edit-scale": counted_edit})
            sections_only = replacement.replace_subscription(editable.subscription_id, "sections")
            assert sections_only.project_revision == editable.project_revision == 10
            assert sections_only.subscription_id != editable.subscription_id
            for grant, code in ((editable, "SDK.STALE_ARTIFACT"), (sections_only, "SDK.INVALID_ARGUMENT")):
                expect_sdk_error(code, lambda: apply(grant, grant.project_revision, pending_proposal, "pending-after-reload"))
                assert tracked_edit_calls == 0
                assert replacement.export_snapshot() == (10, winner.bytes) and replacement.saved_revision == 10
                assert replacement.notice(sections_only.subscription_id, 10) is None
                assert storage.read(NAMESPACE) == winner
            replacement.leave(sections_only.subscription_id)
            delayed = replacement.join("harmony")
            delayed_client = sdk.ProjectSyncClient(delayed)
            assert apply(reloaded, reloaded.project_revision, recovery_bytes, "scale-after-conflict-reload") == 11
            capture_stage("edit", 10, True)
            retired_notice = replacement.notice(delayed.subscription_id, 10)
            assert delayed_client.notify(retired_notice)
            retired_reply = replacement.read(delayed.subscription_id, 11)
            sections = replacement.replace_subscription(delayed.subscription_id, "sections")
            assert sections.project_revision == retired_reply.project_revision
            assert sections.subscription_id != delayed.subscription_id
            stale(lambda: replacement.read(delayed.subscription_id, 11))
            stale(lambda: replacement.notice(delayed.subscription_id, 10))
            delayed_client.disconnect()
            assert not delayed_client.accept(retired_reply)
            section_client = sdk.ProjectSyncClient(sections)
            assert not section_client.notify(retired_notice)
            assert not section_client.accept(retired_reply)
            (trace / "rebound-edit-sections.json").write_bytes(sections.view.copy_bytes())
            assert replacement.save() == 11
            capture_stage("save", 11, False)
            recovered = storage.read(NAMESPACE)
            assert recovered.revision != winner.revision
            recovered_views = harmony(recovered.bytes)
            assert json.loads(recovered_views["title"].copy_bytes())["title"] == "External title after Redo"
            assert recovered_views["harmony"] == pending[1]
            assert replacement.notice(new.subscription_id, 11) is None
            assert replacement.undo() == 12
            capture_stage("undo", 11, True)
            section_notice = replacement.notice(sections.subscription_id, 11)
            assert section_client.notify(section_notice)
            section_read = section_client.read_request()
            assert section_read == {"subscriptionId": sections.subscription_id, "projectRevision": 12}
            section_reply = replacement.read(section_read["subscriptionId"], section_read["projectRevision"])
            assert section_client.accept(section_reply)
            assert not section_client.notify(retired_notice)
            (trace / "rebound-undo-sections.json").write_bytes(section_reply.view.copy_bytes())
            assert replacement.save() == 12
            capture_stage("undo-save", 12, False)
            assert storage.read(NAMESPACE).bytes == winner.bytes
            restored_after_recovery = storage.read(NAMESPACE)

            def capture_after_switch(name, previous_revision, advances):
                capture_stage(name, previous_revision, advances)
                current = replacement.revision
                expected = {"subscriptionId": sections.subscription_id, "projectRevision": current} if advances else None
                assert replacement.notice(sections.subscription_id, previous_revision) == expected
                view = replacement.read(sections.subscription_id, current)
                (trace / f"{name}-sections.json").write_bytes(view.view.copy_bytes())

            retained = replacement.join("harmony", {"edit-scale": counted_edit})
            expect_sdk_error("SDK.INVALID_ARGUMENT", lambda: replacement.replace_subscription(
                retained.subscription_id, "unknown-scope"))
            assert replacement.read(retained.subscription_id, 12) == retained
            assert replacement.notice(retained.subscription_id, 12) is None
            assert replacement.saved_revision == 12 and storage.read(NAMESPACE) == restored_after_recovery
            capture_after_switch("rejected-switch", 12, False)
            initial_views = [replacement.read(grant.subscription_id, 12) for grant in (title, retained, sections)]
            clients_after_switch = [sdk.ProjectSyncClient(view) for view in initial_views]
            assert apply(retained, retained.project_revision, retained_proposal, "proposal-after-failed-switch") == 13
            assert tracked_edit_calls == 1
            capture_after_switch("retained-edit", 12, True)
            outstanding = []
            for initial, client in zip(initial_views, clients_after_switch):
                subscription = initial.subscription_id
                notice = replacement.notice(subscription, 12)
                assert client.notify(notice)
                assert client.read_request() == {"subscriptionId": subscription, "projectRevision": 13}
                outstanding.append((notice, replacement.read(subscription, 13)))
            assert replacement.save() == 13
            retained_save = storage.read(NAMESPACE)
            assert retained_save.revision != restored_after_recovery.revision and retained_save.bytes == recovered.bytes
            expect_sdk_error("SDK.IDEMPOTENCY_CONFLICT", lambda: apply(
                retained, 13, retained_proposal, "proposal-after-failed-switch"))
            assert tracked_edit_calls == 1 and replacement.notice(retained.subscription_id, 13) is None
            capture_after_switch("retained-save", 13, False)
            assert replacement.undo() == 14
            capture_after_switch("retained-undo", 13, True)
            assert outstanding[1][1].view != initial_views[1].view
            for index, (initial, client) in enumerate(zip(initial_views, clients_after_switch)):
                subscription = initial.subscription_id
                assert client.notify(replacement.notice(subscription, 13))
                request = {"subscriptionId": subscription, "projectRevision": 14}
                restored_reply = replacement.read(subscription, 14)
                assert restored_reply.view == initial.view
                other_grant = initial_views[(index + 1) % len(initial_views)]
                notice, delayed_reply = outstanding[index]
                for reply in (delayed_reply, replace(restored_reply, project_revision=13),
                              replacement.read(other_grant.subscription_id, 14)):
                    assert not client.accept(reply)
                    assert client.snapshot is None and client.read_request() == request
                assert not client.notify(notice)
                assert client.accept(restored_reply)
                assert client.snapshot == restored_reply and client.read_request() is None
            assert replacement.save() == 14
            capture_after_switch("retained-undo-save", 14, False)
            after_undo = storage.read(NAMESPACE)
            assert after_undo.bytes == restored_after_recovery.bytes
            stale(lambda: apply(retained, retained.project_revision, pre_undo_proposal, "held-across-undo"))
            assert tracked_edit_calls == 1
            assert replacement.export_snapshot() == (14, after_undo.bytes) and replacement.saved_revision == 14
            assert storage.read(NAMESPACE) == after_undo and replacement.notice(retained.subscription_id, 14) is None
            current_grant = replacement.read(retained.subscription_id, 14)
            assert current_grant.subscription_id == retained.subscription_id
            assert pre_undo_proposal == post_undo_proposal

            def apply_post_undo():
                return apply(current_grant, current_grant.project_revision, post_undo_proposal, "requested-after-undo")

            omit_sections_from_projection = True
            try:
                expect_sdk_error("SDK.INVALID_ARGUMENT", apply_post_undo)
            finally:
                omit_sections_from_projection = False
            assert tracked_edit_calls == 2
            assert replacement.export_snapshot() == (14, after_undo.bytes) and replacement.saved_revision == 14
            assert storage.read(NAMESPACE) == after_undo
            for client in clients_after_switch:
                snapshot = client.snapshot
                assert replacement.notice(snapshot.subscription_id, 14) is None
                assert replacement.read(snapshot.subscription_id, 14) == snapshot
            capture_after_switch("incomplete-projection", 14, False)
            inspected_pending = False

            def inspect_candidate(candidate):
                nonlocal inspected_pending
                inspected_pending = True
                assert candidate == retained_save.bytes and candidate != after_undo.bytes
                stale(lambda: apply(current_grant, current_grant.project_revision, post_undo_proposal, "concurrent-post-undo"))
                stale(replacement.save)
                stale(lambda: replacement.replace_subscription(retained.subscription_id, "sections"))
                stale(replacement.undo)
                assert replacement.revision == replacement.saved_revision == 14
                assert storage.read(NAMESPACE) == after_undo
                for client in clients_after_switch:
                    snapshot = client.snapshot
                    assert replacement.notice(snapshot.subscription_id, 14) is None
                    assert replacement.read(snapshot.subscription_id, 14) == snapshot

            inspect_pending_edit = inspect_candidate
            try:
                assert apply_post_undo() == 15
            finally:
                inspect_pending_edit = None
            assert inspected_pending
            assert tracked_edit_calls == 3
            capture_after_switch("projection-retry", 14, True)
            for client in clients_after_switch:
                subscription = client.snapshot.subscription_id
                assert client.notify(replacement.notice(subscription, 14))
                assert client.accept(replacement.read(subscription, 15))
                assert client.snapshot.project_revision == 15
            assert replacement.save() == 15
            post_undo_save = storage.read(NAMESPACE)
            assert post_undo_save.revision != after_undo.revision and post_undo_save.bytes == retained_save.bytes
            expect_sdk_error("SDK.IDEMPOTENCY_CONFLICT", lambda: apply(current_grant, 15, post_undo_proposal, "requested-after-undo"))
            assert tracked_edit_calls == 3 and replacement.notice(current_grant.subscription_id, 15) is None
            capture_after_switch("projection-save", 15, False)

            def restore_with_projection_retry(restore, current, failed_stage):
                nonlocal omit_sections_from_projection
                snapshot = replacement.export_snapshot()
                stored_before = storage.read(NAMESPACE)
                scopes = (title, retained, sections)
                before = [replacement.read(grant.subscription_id, current) for grant in scopes]
                omit_sections_from_projection = True
                try:
                    expect_sdk_error("SDK.INVALID_ARGUMENT", restore)
                finally:
                    omit_sections_from_projection = False
                assert replacement.revision == replacement.saved_revision == current
                assert replacement.export_snapshot() == snapshot
                assert storage.read(NAMESPACE) == stored_before
                for grant, view in zip(scopes, before):
                    assert replacement.notice(grant.subscription_id, current) is None
                    assert replacement.read(grant.subscription_id, current) == view
                capture_after_switch(failed_stage, current, False)
                assert restore() == current + 1
                for grant in scopes:
                    assert replacement.notice(grant.subscription_id, current)["projectRevision"] == current + 1

            restore_with_projection_retry(replacement.undo, 15, "undo-projection-failed")
            capture_after_switch("projection-undo", 15, True)
            assert replacement.save() == 16
            capture_after_switch("projection-undo-save", 16, False)
            assert storage.read(NAMESPACE).bytes == after_undo.bytes
            restore_with_projection_retry(replacement.redo, 16, "redo-projection-failed")
            capture_after_switch("projection-redo", 16, True)
            assert replacement.save() == 17
            capture_after_switch("projection-redo-save", 17, False)
            assert storage.read(NAMESPACE).bytes == post_undo_save.bytes
            assert replacement.undo() == 18
            capture_after_switch("restoration-undo", 17, True)
            assert replacement.save() == 18
            capture_after_switch("restoration-undo-save", 18, False)
            branch_point = storage.read(NAMESPACE)
            assert branch_point.bytes == after_undo.bytes
            score = json.loads(sdk.inspect_native_ostfp_candidate(branch_point.bytes.copy_bytes(), LIMITS).score.original.copy_bytes())
            track = score["tracks"][0]
            clip = track["clips"][1]
            note_ids = [note["id"] for note in clip["notes"][:2]]

            def change_velocity(item, payload):
                return sdk.write_ostfp_note_velocities(
                    item.copy_bytes(), item.identify(), LIMITS, track_id=track["id"], clip_id=clip["id"],
                    selected_note_ids=note_ids, changes=sdk.parse_draft_velocity_changes(payload.copy_bytes()),
                    candidate=True,
                )

            notes_grant = replacement.join("notes", {"edit-note-velocity": change_velocity})

            def capture_branch(name, previous_revision, advances):
                capture_stage(name, previous_revision, advances)
                current = replacement.revision
                expected = {"subscriptionId": notes_grant.subscription_id, "projectRevision": current} if advances else None
                assert replacement.notice(notes_grant.subscription_id, previous_revision) == expected
                view = replacement.read(notes_grant.subscription_id, current)
                (trace / f"{name}-notes.json").write_bytes(view.view.copy_bytes())

            def apply_velocity(project_revision, proposal_id):
                return replacement.apply(notes_grant.subscription_id, project_revision, proposal_id,
                                         "edit-note-velocity", sdk.ByteSequence.capture(velocity_proposal, LIMIT))

            capture_branch("branch-initial", 18, False)
            omit_sections_from_projection = True
            try:
                expect_sdk_error("SDK.INVALID_ARGUMENT", lambda: apply_velocity(18, "failed-velocity-branch"))
            finally:
                omit_sections_from_projection = False
            assert replacement.notice(notes_grant.subscription_id, 18) is None
            assert replacement.export_snapshot() == (18, branch_point.bytes)
            assert storage.read(NAMESPACE) == branch_point
            capture_branch("branch-edit-failed", 18, False)
            assert replacement.redo() == 19
            assert replacement.export_snapshot() == (19, post_undo_save.bytes)
            capture_branch("branch-scale-redo", 18, True)
            assert replacement.undo() == 20
            assert replacement.export_snapshot() == (20, branch_point.bytes)
            capture_branch("branch-scale-undo", 19, True)
            assert apply_velocity(20, "committed-velocity-branch") == 21
            capture_branch("branch-velocity-edit", 20, True)
            expect_sdk_error("SDK.INVALID_ARGUMENT", replacement.redo)
            assert replacement.notice(notes_grant.subscription_id, 21) is None
            capture_branch("branch-redo-rejected", 21, False)
            assert replacement.save() == 21
            capture_branch("branch-velocity-save", 21, False)
            branch_saved = storage.read(NAMESPACE)
            branch_score = json.loads(sdk.inspect_native_ostfp_candidate(branch_saved.bytes.copy_bytes(), LIMITS).score.original.copy_bytes())
            assert branch_score["tracks"][0]["clips"][1]["notes"][0]["velocity"] == 90
            assert branch_score["harmony"]["scales"] == score["harmony"]["scales"]
            archive = sdk.inspect_native_ostfp_candidate(branch_saved.bytes.copy_bytes(), LIMITS)
            audio = archive.resolve_resource("production.json", "productionAsset", "source-audio")
            notices = {
                "title": replacement.notice(title.subscription_id, 20),
                "notes": replacement.notice(notes_grant.subscription_id, 20),
            }
            witness = {
                "previousPid": getpid(), "storageRevision": branch_saved.revision,
                "trackId": track["id"], "clipId": clip["id"], "noteId": note_ids[0], "notices": notices,
                "titleAfterReopen": "Title edited in the reopened host",
            }
            reopener = Path(__file__).with_name("project-sync-reopen.mjs")

            def read_branch(report_witness):
                return json.loads(run_process(
                    [node, str(reopener), str(database), NAMESPACE],
                    input=json.dumps(report_witness), capture_output=True, encoding="utf-8", timeout=20, check=True,
                ).stdout)

            opened = read_branch(witness)
            assert opened["storageRevision"] == branch_saved.revision
            assert opened["packageIdentity"] == branch_saved.bytes.identify().as_dict()
            assert opened["audioIdentity"] == audio.identify().as_dict()
            for scope, notice in notices.items():
                observed = opened["subscriptions"][scope]
                assert observed["revision"] == 1 and observed["id"] != notice["subscriptionId"]
                assert observed["value"] == json.loads(replacement.read(notice["subscriptionId"], 21).view.copy_bytes())
                (trace / f"branch-reopen-{scope}.json").write_text(json.dumps(observed["value"]), encoding="utf-8")
                (trace / f"branch-reopen-{scope}-revision.txt").write_text(str(observed["revision"]), encoding="ascii")
                (trace / f"branch-reopen-{scope}-old-notice.txt").write_text(str(notice["projectRevision"]), encoding="ascii")
                updated = opened["updated"][scope]
                assert updated["revision"] == 2
                expected = {"title": witness["titleAfterReopen"]} if scope == "title" else observed["value"]
                assert updated["value"] == expected
                (trace / f"branch-reopen-{scope}-updated.json").write_text(json.dumps(updated["value"]), encoding="utf-8")
                (trace / f"branch-reopen-{scope}-updated-revision.txt").write_text(str(updated["revision"]), encoding="ascii")
            assert storage.read(NAMESPACE) == branch_saved
            assert replacement.undo() == 22
            capture_branch("branch-velocity-undo", 21, True)
            assert replacement.save() == 22
            capture_branch("branch-undo-save", 22, False)
            assert storage.read(NAMESPACE).bytes == branch_point.bytes
            assert replacement.redo() == 23
            capture_branch("handoff-redo", 22, True)
            assert replacement.save() == 23
            capture_branch("handoff-redo-save", 23, False)
            reopen_baseline = storage.read(NAMESPACE)
            assert reopen_baseline.bytes == branch_saved.bytes
            save_witness = {
                **witness, "mode": "save", "storageRevision": reopen_baseline.revision, "operationId": "reopened-title-save",
                "notices": {
                    "title": replacement.notice(title.subscription_id, 22),
                    "notes": replacement.notice(notes_grant.subscription_id, 22),
                },
            }
            prepared_save = read_branch({**save_witness, "mode": "prepare"})
            proposed_identity = prepared_save["proposedIdentity"]

            def interrupt_branch_save(when, key=NAMESPACE, request=save_witness):
                interrupted = run_process(
                    [node, str(reopener), str(database), key],
                    input=json.dumps({**request, "expectedPackageIdentity": proposed_identity, "interruptSave": when}),
                    capture_output=True, encoding="utf-8", timeout=20, check=False,
                )
                assert interrupted.returncode == 73, interrupted.stderr
                assert interrupted.stdout == ""

            expected_identity = sdk.ArtifactIdentity(proposed_identity["sha256"], proposed_identity["byteLength"])

            def lookup_handoff():
                return storage.read_save_receipt(
                    NAMESPACE, reopen_baseline.revision, expected_identity, save_witness["operationId"],
                )

            interrupt_branch_save("before-write")
            assert lookup_handoff() is None
            assert storage.read(NAMESPACE) == reopen_baseline
            assert all(replacement.notice(grant.subscription_id, 23) is None for grant in (title, notes_grant))
            interrupt_branch_save("after-commit")
            recovered_receipt = lookup_handoff()
            assert recovered_receipt is not None and recovered_receipt.state == "saved"
            winner_after_handoff = storage.read(NAMESPACE)
            assert winner_after_handoff.revision == recovered_receipt.revision
            assert winner_after_handoff.bytes.identify().as_dict() == proposed_identity

            competing_key = "identical-package-competing-save"
            seeded = storage.replace(competing_key, None, reopen_baseline.bytes)
            assert seeded.state == "saved"
            interrupted = {**save_witness, "storageRevision": seeded.revision}
            competing_save = {**interrupted, "operationId": "competing-identical-save"}

            def read_competing_receipt(operation_id):
                return storage.read_save_receipt(competing_key, seeded.revision, expected_identity, operation_id)

            interrupt_branch_save("before-write", competing_key, interrupted)
            assert read_competing_receipt(interrupted["operationId"]) is None
            interrupt_branch_save("after-commit", competing_key, competing_save)
            competing_checkpoint = storage.read(competing_key)
            assert competing_checkpoint.bytes == winner_after_handoff.bytes
            competing_receipt = read_competing_receipt(competing_save["operationId"])
            assert competing_receipt is not None and competing_receipt.state == "saved"
            assert competing_receipt.revision == competing_checkpoint.revision
            assert read_competing_receipt(interrupted["operationId"]) is None
            stale_retry = storage.replace(competing_key, seeded.revision, winner_after_handoff.bytes,
                                          interrupted["operationId"])
            assert stale_retry.state == "conflict"
            assert read_competing_receipt(interrupted["operationId"]) is None
            assert storage.read(competing_key) == competing_checkpoint

            capture_branch("handoff-external-save", 23, False)
            assert replacement.undo() == 24
            capture_branch("handoff-local-undo", 23, True)
            stale(replacement.save)
            assert replacement.saved_revision == 23 and replacement.export_snapshot() == (24, branch_point.bytes)
            assert all(replacement.notice(grant.subscription_id, 24) is None for grant in (title, notes_grant))
            capture_branch("handoff-save-conflict", 24, False)
            written = read_branch({**save_witness, "mode": "inspect", "storageRevision": winner_after_handoff.revision})
            assert written["packageIdentity"] == proposed_identity
            assert written["audioIdentity"] == audio.identify().as_dict()
            assert written["subscriptions"]["title"]["value"] == {"title": witness["titleAfterReopen"]}
            assert written["subscriptions"]["notes"]["value"] == opened["subscriptions"]["notes"]["value"]
            stale(lambda: replacement.reload_saved(24, winner_after_handoff.bytes))
            stale(lambda: replacement.discard_and_reload_saved(23, winner_after_handoff.bytes))
            assert replacement.export_snapshot() == (24, branch_point.bytes)
            assert storage.read(NAMESPACE) == winner_after_handoff
            capture_branch("handoff-rejected-reload", 24, False)
            assert replacement.discard_and_reload_saved(24, winner_after_handoff.bytes) == 25
            revision, persisted = winner_after_handoff.revision, winner_after_handoff.bytes
            assert replacement.saved_revision == 25
            capture_branch("handoff-confirmed-reload", 24, True)
            for scope, grant in (("title", title), ("notes", notes_grant)):
                assert replacement.notice(grant.subscription_id, 24)["projectRevision"] == 25
                value = json.loads(replacement.read(grant.subscription_id, 25).view.copy_bytes())
                assert value == written["subscriptions"][scope]["value"]
            expect_sdk_error("SDK.INVALID_ARGUMENT", replacement.undo)
            expect_sdk_error("SDK.INVALID_ARGUMENT", replacement.redo)
            resumed_title = "Title saved after conflict reload"
            assert replacement.apply(title.subscription_id, 25, "title-after-handoff-reload", "title",
                                     encode(resumed_title)) == 26
            capture_branch("handoff-resumed-edit", 25, True)
            assert replacement.save() == 26
            capture_branch("handoff-resumed-save", 26, False)
            resumed_branch = storage.read(NAMESPACE)
            assert resumed_branch.revision != winner_after_handoff.revision
            assert all(replacement.notice(grant.subscription_id, 26) is None for grant in (title, notes_grant))
            resume_witness = {
                **save_witness, "mode": "inspect", "storageRevision": resumed_branch.revision,
                "receiptQuery": {
                    "expectedRevision": reopen_baseline.revision, "operationId": save_witness["operationId"],
                    "packageIdentity": proposed_identity,
                },
            }
            resumed_read = read_branch(resume_witness)
            assert resumed_read["earlierSave"] == {"state": "saved", "revision": winner_after_handoff.revision}
            local_receipt = storage.read_save_receipt(NAMESPACE, reopen_baseline.revision, winner_after_handoff.bytes,
                                                      save_witness["operationId"])
            assert local_receipt is not None and local_receipt.revision == resumed_read["earlierSave"]["revision"]
            assert resumed_read["storageRevision"] != local_receipt.revision
            assert resumed_read["packageIdentity"] == resumed_branch.bytes.identify().as_dict()
            assert resumed_read["audioIdentity"] == audio.identify().as_dict()
            assert resumed_read["subscriptions"]["title"]["value"] == {"title": resumed_title}
            assert resumed_read["subscriptions"]["notes"]["value"] == written["subscriptions"]["notes"]["value"]
            for name, package in (("python-reconnected-saved.ostfp", saved.bytes),
                                  ("python-reconnected-undo.ostfp", restored.bytes),
                                  ("python-redo-recovered.ostfp", recovered.bytes),
                                  ("python-redo-retained.ostfp", retained_save.bytes),
                                  ("python-redo-post-undo.ostfp", post_undo_save.bytes),
                                  ("python-redo-velocity-branch.ostfp", branch_saved.bytes),
                                  ("python-redo-resumed-branch.ostfp", resumed_branch.bytes)):
                with (output / name).open("xb") as stream:
                    stream.write(package.copy_bytes())
        finally:
            retired.close()
            replacement.close()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the example without Python optimization.")
    if sys.argv[1] == "--reopen-velocity":
        result = reopen_velocity(Path(sys.argv[2]), sys.argv[3], json.load(sys.stdin))
        if result is None:
            raise SystemExit(73)
        print(json.dumps(result))
    elif sys.argv[1] == "--write-checkpoint":
        write_checkpoint(*sys.argv[2:])
    elif sys.argv[1] == "--native-proposal":
        verify_reconnected_proposal(Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4])
    else:
        run(Path(sys.argv[1]), Path(sys.argv[2]))
