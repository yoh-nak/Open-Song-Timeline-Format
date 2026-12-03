"""Reopen the audio-bearing checkpoint saved by the independent Node.js manager."""

from contextlib import closing
import json
import os
from pathlib import Path
import sys
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))
import ostf_sdk as sdk


LIMIT = 65536
NAMESPACE = "shared-score"


def identity(artifact):
    value = artifact.identify()
    return {"sha256": value.sha256, "byteLength": value.byte_length}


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
        archive = sdk.inspect_native_ostfp_candidate(checkpoint.bytes.copy_bytes(), sdk.OstfpLimits(LIMIT, 32, 1_000_000))
        audio = archive.resolve_resource("production.json", "productionAsset", "source-audio")
        assert identity(audio) == witness["audioIdentity"]
        score = json.loads(archive.score.original.copy_bytes())
        views = {
            "song": {"title": score["song"]["title"]},
            "timing": {"sections": score["timeline"]["sections"]},
        }
        session = sdk.ExternalOstfSession(str(uuid4()), checkpoint.bytes, lambda _: {
            scope: sdk.ByteSequence.capture(json.dumps(view).encode(), LIMIT) for scope, view in views.items()
        })
        try:
            for scope, prior_id, expected in (
                ("song", witness["editorSubscription"], {"title": witness["title"]}),
                ("timing", witness["effectSubscription"], witness["timing"]),
            ):
                subscription = session.join(scope)
                assert subscription.project_revision == 1 and subscription.subscription_id != prior_id
                assert json.loads(subscription.view.copy_bytes()) == expected
                try:
                    session.read(prior_id, 1)
                except sdk.SdkError as error:
                    assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
                else:
                    raise AssertionError("The new manager accepted a former subscription")
            assert identity(session.export_snapshot()[1]) == witness["packageIdentity"]
        finally:
            session.close()
        assert storage.read(NAMESPACE).revision == checkpoint.revision


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the example without Python optimization.")
    run(Path(sys.argv[1]), json.load(sys.stdin))
    print("PASS: Python reopened the Node.js OSTFP checkpoint, resolved its WAV and read the original save receipt")
