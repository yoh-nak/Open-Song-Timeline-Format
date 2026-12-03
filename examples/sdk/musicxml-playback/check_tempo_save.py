"""Exercise conditional Save, reload and Undo for a staged standalone Core tempo edit."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import subprocess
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


def checked_score(raw):
    assert inspect_native_core_candidate(raw, CORE_LIMIT).original.copy_bytes() == raw
    assert [note.id for note in read_core_note_window(raw, 0, 960, CORE_LIMIT, 2000)] == ["first-note"]
    return json.loads(raw)


def tempo_view(score, title):
    tempos = score["timeline"]["tempoChanges"]
    marks = score["notation"].get("marks", [])
    return {
        "title": title,
        "tempoChanges": tempos,
        "markIds": [mark["id"] for mark in marks],
    }


def tempo_projection(view):
    return {"tempo": capture(json.dumps(view, ensure_ascii=False).encode("utf-8"))}


def project_views(artifact):
    score = checked_score(artifact.copy_bytes())
    return tempo_projection(tempo_view(score, score["song"]["title"]))


def require_stale(action):
    try:
        action()
    except SdkError as error:
        assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
    else:
        raise AssertionError("The stale edit or Save was accepted.")


def fixture_inputs():
    original = json.loads((FOLDER / "tempo-placement.ostf").read_bytes())
    later = {"at": 480, "bpm": 120}
    original["timeline"]["tempoChanges"] = [later]
    del original["notation"]["marks"]
    seed = capture(json.dumps(original, ensure_ascii=False, indent=2).encode("utf-8"))
    xml = (FOLDER / "two-endings.musicxml").read_bytes().replace(b'tempo="135"', b'tempo="108.125"', 1)
    return seed, xml, later


def stage_against(xml, base):
    raw = base.copy_bytes()
    preview = plan_initial_tempo(xml, raw, measure_id=MEASURE, mark_id=MARK)
    return capture(stage_initial_tempo(
        xml, raw, expected_source_sha256=preview["sourceSha256"], expected_base_sha256=preview["baseSha256"],
        measure_id=MEASURE, mark_id=MARK,
    ))


def check_save(database):
    seed, xml, later = fixture_inputs()
    winner = replace_candidate_core_title(seed.copy_bytes(), seed.identify(), WINNING_TITLE, CORE_LIMIT)
    trace = exercise_save(database, seed, winner, lambda base: stage_against(xml, base), project_views)
    check_insert_trace(trace, later)
    return trace


def check_insert_trace(trace, later):
    _, imported, undone, redone = trace
    assert imported["tempoChanges"] == [{"at": 0, "bpm": 108.125}, later]
    assert imported["markIds"] == redone["markIds"] == [MARK]
    assert undone["tempoChanges"] == [later] and undone["markIds"] == []


def exercise_save(database, seed, winning, make_candidate, project, *, saved_title=WINNING_TITLE, export_checkpoint=None):
    """Run the same conditional Save and Undo exercise for Core and OSTFP."""
    observations = []

    with (closing(SqliteEfficientCheckpointStorage(database, CORE_LIMIT)) as writer,
          closing(SqliteEfficientCheckpointStorage(database, CORE_LIMIT)) as peer):
        initial = writer.replace(KEY, None, seed, "seed")
        assert initial.state == "saved"
        storage_revision = initial.revision
        if export_checkpoint is not None:
            stored_seed = peer.read(KEY)
            assert stored_seed.bytes == seed and stored_seed.revision == storage_revision
            export_checkpoint("seed", stored_seed.bytes, stored_seed.revision)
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
                raise SdkError("SDK.STALE_ARTIFACT", "The staged candidate belongs to a different artifact.")
            return candidate

        with closing(ExternalOstfSession(KEY, seed, project, compare_and_replace)) as session:
            editor = session.join("tempo", {OPERATION: apply_staged})
            reader = session.join("tempo")

            def stage_current():
                revision, base = session.export_snapshot()
                candidate = make_candidate(base)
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
                assert view == project(stored.bytes)["tempo"]
                observations.append({
                    "step": label, "projectRevision": session.revision, "storageRevision": storage_revision,
                    "sha256": stored.bytes.identify().sha256, **json.loads(view.copy_bytes()),
                })
                if export_checkpoint is not None:
                    export_checkpoint(label, stored.bytes, stored.revision)

            base_revision, first_payload, first_candidate = stage_current()
            apply(base_revision, "first-import", first_payload)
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
            if export_checkpoint is not None:
                export_checkpoint("peer", winner.bytes, winner.revision)

            reloaded_revision = session.discard_and_reload_saved(session.revision, winning)
            storage_revision = winner.revision
            require_stale(lambda: apply(base_revision, "old-revision", first_payload))
            require_stale(lambda: apply(reloaded_revision, "old-digest", first_payload))
            assert session.export_snapshot() == (reloaded_revision, winning)
            assert peer.read(KEY).bytes == winning and session.notice(reader.subscription_id, reloaded_revision) is None

            revision, payload, imported = stage_current()
            apply(revision, "fresh-import", payload)
            save("import", imported, reloaded_revision)
            assert observations[-1]["title"] == saved_title

            imported_revision = session.revision
            session.undo()
            save("undo", winning, imported_revision)
            # The base bytes match again after Undo, but the review revision is stale.
            require_stale(lambda: apply(revision, "old-after-undo", payload))
            assert session.notice(reader.subscription_id, session.revision) is None
            undone_revision = session.revision
            session.redo()
            save("redo", imported, undone_revision)
    with closing(SqliteEfficientCheckpointStorage(database, CORE_LIMIT)) as reopened:
        record = reopened.read(KEY)
        assert record.bytes == imported and record.revision == storage_revision
        project(record.bytes)
    return observations


def verify_javascript(directory, python_trace):
    seed, xml, _ = fixture_inputs()
    winner = replace_candidate_core_title(seed.copy_bytes(), seed.identify(), WINNING_TITLE, CORE_LIMIT)
    compare_javascript(directory, python_trace, seed, winner, lambda base: stage_against(xml, base))


def compare_javascript(directory, python_trace, seed, winner, make_candidate, *, mode="core"):
    stale_candidate = make_candidate(seed)
    fresh_candidate = make_candidate(winner)
    extension = ".ostf" if mode == "core" else ".ostfp"
    for name, artifact in [
        ("seed", seed), ("winner", winner), ("stale", stale_candidate), ("fresh", fresh_candidate),
    ]:
        (directory / f"{name}{extension}").write_bytes(artifact.copy_bytes())
    command = ["node", str(FOLDER / "check_tempo_save.mjs"), str(directory)]
    if mode != "core":
        command.append("--" + mode)
    result = subprocess.run(
        command, check=True, stdout=subprocess.PIPE, encoding="utf-8",
    )
    assert json.loads(result.stdout) == python_trace
    with closing(SqliteEfficientCheckpointStorage(directory / "javascript.sqlite", CORE_LIMIT)) as store:
        for label, previous_revision, revision, artifact in [
            ("peer-title", "1", "2", winner),
            ("import", "2", "3", fresh_candidate),
            ("undo", "3", "4", winner),
            ("redo", "4", "5", fresh_candidate),
        ]:
            receipt = store.read_save_receipt(KEY, previous_revision, artifact, label)
            assert receipt is not None and receipt.state == "saved" and receipt.revision == revision
        assert store.read_save_receipt(KEY, "1", stale_candidate, "losing-import") is None
        assert store.read(KEY).bytes == fresh_candidate


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare-javascript", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="ostf-tempo-save-") as directory:
        workspace = Path(directory)
        observations = check_save(workspace / "core.sqlite")
        if args.compare_javascript:
            verify_javascript(workspace, observations)
        print(json.dumps(observations, indent=2))
        if args.compare_javascript:
            print("JavaScript host trace and SQLite receipts match the Python reference.")
