"""Exercise conditional Save, reload and Undo for a staged standalone Core tempo edit."""

from contextlib import closing
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk import (
    ByteSequence,
    ExternalOstfSession,
    SdkError,
    SqliteEfficientCheckpointStorage,
    inspect_native_core_candidate,
    read_core_note_window,
    replace_candidate_core_title,
)

from plan_initial_tempo import CORE_LIMIT, plan_initial_tempo
from stage_initial_tempo import stage_initial_tempo


FOLDER = Path(__file__).parent
KEY = "tempo-import"
MEASURE = "opening-measure"
MARK = "imported-tempo"
OPERATION = "import-opening-tempo"
WINNING_TITLE = "Title saved by the other editor"


def capture(data):
    return ByteSequence.capture(data, CORE_LIMIT)


def project_views(artifact):
    score = json.loads(artifact.copy_bytes())
    tempos = score["timeline"]["tempoChanges"]
    marks = score["notation"].get("marks", [])
    return {"tempo": capture(json.dumps({
        "title": score["song"]["title"],
        "tempoChanges": tempos,
        "markIds": [mark["id"] for mark in marks],
    }, ensure_ascii=False).encode("utf-8"))}


def require_stale(action):
    try:
        action()
    except SdkError as error:
        assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
    else:
        raise AssertionError("The stale edit or Save was accepted.")


def check_save(database):
    original = json.loads((FOLDER / "tempo-placement.ostf").read_bytes())
    later = {"at": 480, "bpm": 120}
    original["timeline"]["tempoChanges"] = [later]
    del original["notation"]["marks"]
    seed = capture(json.dumps(original, ensure_ascii=False, indent=2).encode("utf-8"))
    xml = (FOLDER / "two-endings.musicxml").read_bytes().replace(b'tempo="135"', b'tempo="108.125"', 1)
    observations = []

    with (closing(SqliteEfficientCheckpointStorage(database, CORE_LIMIT)) as writer,
          closing(SqliteEfficientCheckpointStorage(database, CORE_LIMIT)) as peer):
        initial = writer.replace(KEY, None, seed, "seed")
        assert initial.state == "saved"
        storage_revision = initial.revision
        save_id = None
        competing_edit = None

        def compare_and_replace(previous, candidate):
            nonlocal competing_edit
            current = writer.read(KEY)
            if current is None or current.revision != storage_revision or current.bytes.identify() != previous.identify():
                return False
            # Arrange the competing write between the preflight read and the atomic update.
            if competing_edit is not None:
                result = peer.replace(KEY, storage_revision, competing_edit, "peer-title")
                assert result.state == "saved"
                competing_edit = None
            return writer.replace(KEY, storage_revision, candidate, save_id).state == "saved"

        pending = {}

        def apply_staged(previous, payload):
            proposal = pending.get(payload.copy_bytes())
            if proposal is None:
                raise SdkError("SDK.INVALID_ARGUMENT", "Unknown staged candidate.")
            base_identity, candidate = proposal
            if previous.identify() != base_identity:
                raise SdkError("SDK.STALE_ARTIFACT", "The staged candidate belongs to a different Core.")
            return candidate

        with closing(ExternalOstfSession(KEY, seed, project_views, compare_and_replace)) as session:
            editor = session.join("tempo", {OPERATION: apply_staged})
            reader = session.join("tempo")

            def stage_current():
                revision, base = session.export_snapshot()
                raw = base.copy_bytes()
                preview = plan_initial_tempo(xml, raw, measure_id=MEASURE, mark_id=MARK)
                candidate = capture(stage_initial_tempo(
                    xml, raw, expected_source_sha256=preview["sourceSha256"], expected_base_sha256=preview["baseSha256"],
                    measure_id=MEASURE, mark_id=MARK,
                ))
                identity = candidate.identify().sha256.encode("ascii")
                pending[identity] = (base.identify(), candidate)
                return revision, capture(identity), candidate

            def apply(revision, label, payload):
                return session.apply(editor.subscription_id, revision, label, OPERATION, payload)

            def save(label, expected, previous_project_revision):
                nonlocal save_id, storage_revision
                save_id = label
                previous_storage = storage_revision
                working_revision = session.revision
                assert session.save() == working_revision == session.revision
                assert session.notice(reader.subscription_id, working_revision) is None
                stored = peer.read(KEY)
                assert stored.bytes == expected
                assert int(stored.revision) == int(previous_storage) + 1
                receipt = peer.read_save_receipt(KEY, previous_storage, expected, label)
                assert receipt is not None and receipt.state == "saved" and receipt.revision == stored.revision
                storage_revision = stored.revision
                notice = session.notice(reader.subscription_id, previous_project_revision)
                assert notice["projectRevision"] == session.revision
                view = session.read(reader.subscription_id, session.revision).view
                assert view == project_views(stored.bytes)["tempo"]
                raw = stored.bytes.copy_bytes()
                assert inspect_native_core_candidate(raw, CORE_LIMIT).original.copy_bytes() == raw
                assert [note.id for note in read_core_note_window(raw, 0, 960, CORE_LIMIT, 2000)] == ["first-note"]
                observations.append({
                    "step": label, "projectRevision": session.revision, "storageRevision": storage_revision,
                    "sha256": stored.bytes.identify().sha256, **json.loads(view.copy_bytes()),
                })

            base_revision, first_payload, first_candidate = stage_current()
            apply(base_revision, "first-import", first_payload)
            winning = replace_candidate_core_title(seed.copy_bytes(), seed.identify(), WINNING_TITLE, CORE_LIMIT)
            competing_edit = winning
            retry_base = session.export_snapshot()
            save_id = "losing-import"
            require_stale(session.save)
            winner = peer.read(KEY)
            assert int(winner.revision) == int(storage_revision) + 1
            assert peer.read_save_receipt(KEY, storage_revision, first_candidate, save_id) is None
            assert winner.bytes == winning and session.export_snapshot() == retry_base
            assert session.saved_revision == base_revision
            assert session.notice(reader.subscription_id, retry_base[0]) is None
            observations.append({"step": "competing-save", "result": "rejected", "storageRevision": winner.revision})

            reloaded_revision = session.discard_and_reload_saved(session.revision, winning)
            storage_revision = winner.revision
            require_stale(lambda: apply(base_revision, "old-revision", first_payload))
            require_stale(lambda: apply(reloaded_revision, "old-digest", first_payload))
            assert session.export_snapshot() == (reloaded_revision, winning)
            assert peer.read(KEY).bytes == winning and session.notice(reader.subscription_id, reloaded_revision) is None

            revision, payload, imported = stage_current()
            apply(revision, "fresh-import", payload)
            save("import", imported, reloaded_revision)
            assert observations[-1]["title"] == WINNING_TITLE
            assert observations[-1]["tempoChanges"] == [{"at": 0, "bpm": 108.125}, later]
            assert observations[-1]["markIds"] == [MARK]

            imported_revision = session.revision
            session.undo()
            save("undo", winning, imported_revision)
            assert observations[-1]["tempoChanges"] == [later] and observations[-1]["markIds"] == []
            # The base bytes match again after Undo, but the review revision is stale.
            require_stale(lambda: apply(revision, "old-after-undo", payload))
            assert session.notice(reader.subscription_id, session.revision) is None
            undone_revision = session.revision
            session.redo()
            save("redo", imported, undone_revision)
    with closing(SqliteEfficientCheckpointStorage(database, CORE_LIMIT)) as reopened:
        record = reopened.read(KEY)
        assert record.bytes == imported and record.revision == storage_revision
    return observations


if __name__ == "__main__":
    with TemporaryDirectory(prefix="ostf-tempo-save-") as directory:
        print(json.dumps(check_save(Path(directory) / "core.sqlite"), indent=2))
