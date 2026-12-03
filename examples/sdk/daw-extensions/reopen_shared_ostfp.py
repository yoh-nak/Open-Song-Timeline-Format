"""Verify the JavaScript checkpoint, then save an edit for a fresh manager."""

from contextlib import closing
import json
import os
from pathlib import Path
import sys
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
import ostf_sdk as sdk


LIMIT = 65536
LIMITS = sdk.OstfpLimits(LIMIT, 32, 1_000_000)
NAMESPACE = "shared-score"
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


def run(database, witness):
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
            assert session.save() == 2
            assert session.notice(effect.subscription_id, 2) is None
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
                "priorSave": {key: witness[key] for key in (
                    "storageRevision", "packageIdentity", "receiptOperation", "expectedStorageRevision",
                )},
            }
        finally:
            session.close()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the example without Python optimization.")
    print(json.dumps(run(Path(sys.argv[1]), json.load(sys.stdin))))
