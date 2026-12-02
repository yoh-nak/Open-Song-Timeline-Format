"""Exercise SQLite revision rebinding after an external OSTFP reload."""

from contextlib import closing
import json
from pathlib import Path
import sys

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
    try:
        action()
    except sdk.SdkError as error:
        assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
    else:
        raise AssertionError("Expected a stale revision to be rejected")


def run(source, output):
    original = sdk.ByteSequence.capture(source.read_bytes(), LIMIT)
    database = output / "python-reload.sqlite"
    with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as storage:
        with closing(sdk.SqliteEfficientCheckpointStorage(database, LIMIT)) as competing:
            assert storage.replace(NAMESPACE, None, original).state == "saved"
            baseline = storage.read(NAMESPACE)
            attempts = []

            def replace(before, after):
                nonlocal baseline
                assert before.copy_bytes() == baseline.bytes.copy_bytes()
                attempts.append(baseline.revision)
                result = storage.replace(NAMESPACE, baseline.revision, after)
                if result.state != "saved":
                    return False
                baseline = storage.read(NAMESPACE)
                assert baseline.revision == result.revision and baseline.bytes.copy_bytes() == after.copy_bytes()
                return True

            session = sdk.ExternalOstfSession("python-reload-reference", baseline.bytes, project, replace)

            def reload(expected_revision, checkpoint):
                nonlocal baseline
                revision = session.reload_saved(expected_revision, checkpoint.bytes)
                baseline = checkpoint
                return revision

            def save_externally(artifact):
                result = competing.replace(NAMESPACE, baseline.revision, artifact)
                assert result.state == "saved"
                checkpoint = storage.read(NAMESPACE)
                assert checkpoint.revision == result.revision
                return checkpoint

            try:
                editor = session.join("title", {
                    "title": lambda artifact, payload: title_edit(artifact, json.loads(payload.copy_bytes())),
                }).subscription_id
                external = save_externally(title_edit(baseline.bytes, "Reloaded external title"))
                assert reload(1, external) == session.saved_revision == 2
                assert session.notice(editor, 1)["projectRevision"] == 2
                assert json.loads(session.read(editor, 2).view.copy_bytes()) == {"title": "Reloaded external title"}
                assert session.apply(editor, 2, "first-after-reload", "title", encode("First local save after reload")) == 3
                assert session.save() == 3
                assert attempts[-1] == external.revision
                saved = storage.read(NAMESPACE).bytes

                same_bytes = save_externally(baseline.bytes)
                assert same_bytes.revision != baseline.revision
                assert reload(3, same_bytes) == 3
                assert session.notice(editor, 3) is None
                assert session.apply(editor, 3, "second-after-reload", "title", encode("Unsaved title after reload")) == 4
                winner = save_externally(title_edit(same_bytes.bytes, "Later external title"))
                stale(lambda: reload(4, winner))
                stale(session.save)
                assert attempts == [external.revision, same_bytes.revision]
                assert session.saved_revision == 3 and session.revision == 4
                assert session.notice(editor, 4) is None
                assert storage.read(NAMESPACE).revision == winner.revision
                assert storage.read(NAMESPACE).bytes.copy_bytes() == winner.bytes.copy_bytes()
                revision, local = session.export_snapshot()
                assert revision == 4
                for name, artifact in (("python-reload-saved.ostfp", saved),
                                       ("python-reload-local.ostfp", local),
                                       ("python-reload-winner.ostfp", winner.bytes)):
                    with (output / name).open("xb") as stream:
                        stream.write(artifact.copy_bytes())
            finally:
                session.close()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the example without Python optimization.")
    run(Path(sys.argv[1]), Path(sys.argv[2]))
