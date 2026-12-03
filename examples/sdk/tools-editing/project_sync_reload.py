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


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the example without Python optimization.")
    run(Path(sys.argv[1]), Path(sys.argv[2]))
