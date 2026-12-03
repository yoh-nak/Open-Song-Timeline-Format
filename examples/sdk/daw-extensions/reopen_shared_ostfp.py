"""Verify the JavaScript checkpoint, then save an edit for a fresh manager."""

from contextlib import closing
import json
import os
from pathlib import Path
import subprocess
import sys
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
import ostf_sdk as sdk


LIMIT = 65536
LIMITS = sdk.OstfpLimits(LIMIT, 32, 1_000_000)
NAMESPACE = "shared-score"
JOURNAL_NAMESPACE = "pending-score-save"
PROPOSAL_NAMESPACE = "retained-ostfp-proposal"
INTERRUPTED_EXIT = 73
JOURNALED_TITLE = "Written by the editor"
PYTHON_TITLE = "Written by the Python manager"


def identity(artifact):
    value = artifact.identify()
    return {"sha256": value.sha256, "byteLength": value.byte_length}


def inspect(artifact):
    return sdk.inspect_native_ostfp_candidate(artifact.copy_bytes(), LIMITS)


def project(artifact):
    score = json.loads(inspect(artifact).score.original.copy_bytes())
    return {
        "song": encode({"title": score["song"]["title"]}),
        "timing": encode({"sections": score["timeline"]["sections"]}),
    }


def encode(value):
    return sdk.ByteSequence.capture(json.dumps(value).encode(), LIMIT)


def edit_title(artifact, payload):
    return sdk.replace_candidate_score_title(artifact.copy_bytes(), LIMITS, json.loads(payload.copy_bytes()))["output"]


def recover_journal(database):
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        record = storage.read(JOURNAL_NAMESPACE)
        journal = json.loads(record.bytes.copy_bytes())
        proposed = journal["identity"]
        expected = sdk.ArtifactIdentity(proposed["sha256"], proposed["byteLength"])
        checkpoint = storage.read(NAMESPACE)
        receipt = storage.read_save_receipt(NAMESPACE, journal["expectedRevision"], expected, journal["operationId"])
        current = checkpoint.bytes.identify()
        archive = inspect(checkpoint.bytes)
        audio = archive.resolve_resource("production.json", "productionAsset", "source-audio")
        session = sdk.ExternalOstfSession(str(uuid4()), checkpoint.bytes, project)
        try:
            song = session.join("song")
            assert song.project_revision == 1
            report = {
                "state": "saved" if receipt is not None else "unconfirmed",
                "proposalMatchesCurrent": current == expected,
                "title": json.loads(song.view.copy_bytes())["title"],
                "storageRevision": checkpoint.revision,
                "packageIdentity": current.as_dict(),
                "audioIdentity": identity(audio),
            }
            if receipt is not None:
                assert receipt.state == "saved"
                report["committedRevision"] = receipt.revision
        finally:
            session.close()
        assert storage.read(NAMESPACE) == checkpoint
        assert storage.read(JOURNAL_NAMESPACE) == record
        return report


def interrupted_save(database, step):
    assert step in ("before", "after", "matching-save")
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        if step != "matching-save":
            fixture = Path(__file__).resolve().parent.parent / "mixer-sends/two-sends.ostfp"
            original = sdk.ByteSequence.capture(fixture.read_bytes(), LIMIT)
            assert storage.replace(NAMESPACE, None, original).state == "saved"
        checkpoint = storage.read(NAMESPACE)

        def save(before, after):
            assert before == checkpoint.bytes
            operation = str(uuid4())
            if step != "matching-save":
                record = encode({
                    "operationId": operation,
                    "expectedRevision": checkpoint.revision,
                    "identity": identity(after),
                })
                assert storage.replace(JOURNAL_NAMESPACE, None, record).state == "saved"
            if step != "before":
                assert storage.replace(NAMESPACE, checkpoint.revision, after, operation).state == "saved"
            if step != "matching-save":
                # Exit inside the callback so the session cannot consume the result.
                os._exit(INTERRUPTED_EXIT)
            return True

        session = sdk.ExternalOstfSession(str(uuid4()), checkpoint.bytes, project, save)
        try:
            editor = session.join("song", {"title": edit_title})
            assert session.apply(editor.subscription_id, 1, str(uuid4()), "title", encode(JOURNALED_TITLE)) == 2
            assert session.save() == 2
            assert step == "matching-save"
        finally:
            session.close()


def replay_retained(database, key=None):
    journal_key = f"{JOURNAL_NAMESPACE}-{key}" if key else JOURNAL_NAMESPACE
    proposal_key = f"{PROPOSAL_NAMESPACE}-{key}" if key else PROPOSAL_NAMESPACE
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        journal = storage.read(journal_key)
        retained = storage.read(proposal_key)
        claim = json.loads(journal.bytes.copy_bytes())
        proposed = claim["identity"]
        expected = sdk.ArtifactIdentity(proposed["sha256"], proposed["byteLength"])
        revision, operation = claim["expectedRevision"], claim["operationId"]
        receipt_before = storage.read_save_receipt(NAMESPACE, revision, expected, operation)
        before = storage.read(NAMESPACE)
        state = "identity-mismatch" if retained is not None else "proposal-missing"
        after = before
        if retained is not None and retained.bytes.identify() == expected:
            replay = storage.replace(NAMESPACE, revision, retained.bytes, operation)
            state = replay.state
            after = storage.read(NAMESPACE)
            assert storage.replace(NAMESPACE, revision, retained.bytes, operation) == replay
        receipt_after = storage.read_save_receipt(NAMESPACE, revision, expected, operation)
        if state == "saved":
            assert receipt_after == replay
        elif state in ("identity-mismatch", "proposal-missing"):
            assert receipt_after == receipt_before
        else:
            assert state == "conflict" and receipt_after is None

        expected_bytes = before.bytes if after.revision == before.revision else retained.bytes
        assert after.bytes == expected_bytes
        assert storage.read(NAMESPACE) == after
        assert storage.read(journal_key) == journal
        assert storage.read(proposal_key) == retained
        origin = inspect(before.bytes).resolve_resource("production.json", "productionAsset", "source-audio")
        current = inspect(after.bytes).resolve_resource("production.json", "productionAsset", "source-audio")
        assert current == origin
        return {
            "state": state,
            "receiptBefore": receipt_before.revision if receipt_before is not None else None,
            "receiptAfter": receipt_after.revision if receipt_after is not None else None,
            "currentBefore": before.revision,
            "currentAfter": after.revision,
            "packageIdentity": identity(after.bytes),
            "audioIdentity": identity(current),
        }


def run(database, witness, node, manager_script):
    assert os.getpid() != witness["managerPid"]
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        checkpoint = storage.read(NAMESPACE)
        assert checkpoint.revision == witness["storageRevision"]
        assert identity(checkpoint.bytes) == witness["packageIdentity"]
        receipt = storage.read_save_receipt(
            NAMESPACE, witness["expectedStorageRevision"], checkpoint.bytes, witness["receiptOperation"],
        )
        assert receipt is not None and receipt.state == "saved" and receipt.revision == checkpoint.revision
        archive = inspect(checkpoint.bytes)
        audio = archive.resolve_resource("production.json", "productionAsset", "source-audio")
        assert identity(audio) == witness["audioIdentity"]
        operation = str(uuid4())
        storage_revision = checkpoint.revision

        def save(before, after):
            nonlocal storage_revision
            assert before.copy_bytes() == checkpoint.bytes.copy_bytes()
            result = storage.replace(NAMESPACE, storage_revision, after, operation)
            if result.state != "saved":
                return False
            storage_revision = result.revision
            return True

        session = sdk.ExternalOstfSession(str(uuid4()), checkpoint.bytes, project, save)
        try:
            editor = session.join("song", {"title": edit_title})
            effect = session.join("timing")
            for subscription, prior_id, expected in (
                (editor, witness["editorSubscription"], {"title": witness["title"]}),
                (effect, witness["effectSubscription"], witness["timing"]),
            ):
                assert subscription.project_revision == 1 and subscription.subscription_id != prior_id
                assert json.loads(subscription.view.copy_bytes()) == expected
                try:
                    session.read(prior_id, 1)
                except sdk.SdkError as error:
                    assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
                else:
                    raise AssertionError("The new manager accepted a former subscription")
            assert identity(session.export_snapshot()[1]) == witness["packageIdentity"]
            assert storage.read(NAMESPACE).revision == checkpoint.revision
            assert session.apply(editor.subscription_id, 1, str(uuid4()), "title", encode(PYTHON_TITLE)) == 2
            assert json.loads(session.read(editor.subscription_id, 2).view.copy_bytes()) == {"title": PYTHON_TITLE}
            assert session.notice(effect.subscription_id, 1)["projectRevision"] == 2
            assert json.loads(session.read(effect.subscription_id, 2).view.copy_bytes()) == witness["timing"]
            pending = session.export_snapshot()[1]
            rejected = {"operation": operation, "packageIdentity": identity(pending)}
            other_manager = subprocess.run(
                [node, manager_script, "manager", "ostfp-competing-save", str(database)],
                capture_output=True, text=True, timeout=20,
            )
            if other_manager.returncode != 0:
                raise RuntimeError(other_manager.stderr)
            competing = json.loads(other_manager.stdout)
            try:
                session.save()
            except sdk.SdkError as error:
                assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
            else:
                raise AssertionError("The Python save overwrote a newer JavaScript checkpoint")
            assert session.revision == 2 and session.saved_revision == 1
            assert session.export_snapshot()[1].copy_bytes() == pending.copy_bytes()
            assert storage.read_save_receipt(NAMESPACE, checkpoint.revision, pending, operation) is None
            newer = storage.read(NAMESPACE)
            assert newer.revision == competing["storageRevision"]
            assert identity(newer.bytes) == competing["packageIdentity"]
            assert session.notice(effect.subscription_id, 2) is None
            assert session.discard_and_reload_saved(2, newer.bytes) == 3
            checkpoint, storage_revision = newer, newer.revision
            assert json.loads(session.read(editor.subscription_id, 3).view.copy_bytes()) == {"title": competing["title"]}
            operation = str(uuid4())
            assert session.apply(editor.subscription_id, 3, str(uuid4()), "title", encode(PYTHON_TITLE)) == 4
            assert session.save() == 4
            assert session.notice(effect.subscription_id, 4) is None
            saved = storage.read(NAMESPACE)
            assert saved.revision == storage_revision and saved.revision != checkpoint.revision
            assert saved.bytes.copy_bytes() == session.export_snapshot()[1].copy_bytes()
            assert inspect(saved.bytes).resolve_resource(
                "production.json", "productionAsset", "source-audio",
            ).copy_bytes() == audio.copy_bytes()
            return {
                "managerPid": os.getpid(),
                "storageRevision": saved.revision,
                "packageIdentity": identity(saved.bytes),
                "audioIdentity": identity(audio),
                "receiptOperation": operation,
                "expectedStorageRevision": checkpoint.revision,
                "editorSubscription": editor.subscription_id,
                "effectSubscription": effect.subscription_id,
                "title": PYTHON_TITLE,
                "timing": witness["timing"],
                "competingSave": competing,
                "rejectedSave": rejected,
                "priorSave": {key: witness[key] for key in (
                    "storageRevision", "packageIdentity", "receiptOperation", "expectedStorageRevision",
                )},
            }
        finally:
            session.close()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the example without Python optimization.")
    if sys.argv[1] == "--interrupted-save":
        interrupted_save(Path(sys.argv[2]), sys.argv[3])
        sys.exit(0)
    if sys.argv[1] == "--recover-journal":
        result = recover_journal(Path(sys.argv[2]))
    elif sys.argv[1] == "--replay-retained":
        result = replay_retained(Path(sys.argv[2]), *sys.argv[3:])
    else:
        result = run(Path(sys.argv[1]), json.load(sys.stdin), sys.argv[2], sys.argv[3])
    print(json.dumps(result))
