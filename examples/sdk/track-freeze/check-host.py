"""Compare conditional freeze/unfreeze saves and the chosen pre-fader sample in both SDK hosts."""

from contextlib import closing
import json
from pathlib import Path
from struct import pack_into, unpack
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import (ByteSequence, ExternalOstfSession, OstfpLimits, SdkError, SqliteEfficientCheckpointStorage,
                      inspect_draft_ostfp_track_freezes, stage_draft_track_freeze, stage_draft_track_unfreeze)
from ostf_sdk._generation_exchange import _inspect_pcm_wave
from ostf_sdk._package import _open_draft_track_freeze_archive
from ostf_sdk._zip import _write_stored_ostfp

HERE = Path(__file__).resolve().parent
LIMIT = 200_000
LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=16)
CHANNEL, KEY = "source", "project"


def encode(value):
    return ByteSequence.capture(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode(), LIMIT)


def edit_mixer(artifact, gain):
    project = _open_draft_track_freeze_archive(artifact.copy_bytes(), LIMITS)
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    document = next(item for item in manifest["documents"] if item["role"] == "productionSession")
    path = document["path"]
    production = json.loads(project.read_member(path).copy_bytes())
    next(row for row in production["channels"] if row["id"] == CHANNEL)["gainDb"] = gain
    updated = encode(production)
    document["sha256"] = updated.identify().sha256
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    return _write_stored_ostfp(project.score_path, project.read_member("mimetype"), encode(manifest),
                              project.score.original, trailing, LIMITS)


def run(database):
    original = ByteSequence.capture((HERE.parent / "mixer-sends/two-sends.ostfp").read_bytes(), LIMIT)
    project = _open_draft_track_freeze_archive(original.copy_bytes(), LIMITS)
    live = project.resolve_resource("production.json", "productionAsset", "source-audio")
    raw = bytearray(live.copy_bytes())
    frames, channels, rate, bits, data_offset = _inspect_pcm_wave(live)
    assert channels == 1 and bits == 16
    frame, live_sample = next((frame, sample) for frame in range(frames)
                              if (sample := unpack("<h", raw[data_offset + frame * 2:data_offset + frame * 2 + 2])[0]))
    render_sample = 12346 if live_sample == 12345 else 12345
    pack_into("<h", raw, data_offset + frame * 2, render_sample)
    observations = []

    def project_views(artifact):
        snapshot = _open_draft_track_freeze_archive(artifact.copy_bytes(), LIMITS)
        inspection = inspect_draft_ostfp_track_freezes(artifact.copy_bytes(), LIMITS)
        path = inspection.production_path
        production = json.loads(snapshot.read_member(path).copy_bytes())
        frozen = next((row for row in inspection.records if row.declaration.channel_id == CHANNEL), None)
        if frozen is not None:
            assert not frozen.issues and not frozen.declaration.issues
        region = next(row for row in production["audioRegions"] if row["channelId"] == CHANNEL)
        asset = frozen.declaration.render_asset_id if frozen is not None else region["sourceAssetId"]
        selected = snapshot.resolve_resource(path, "productionAsset", asset)
        selected_frames, selected_channels, selected_rate, selected_bits, offset = _inspect_pcm_wave(selected)
        assert selected_channels == 1 and selected_rate == rate and selected_bits == 16 and frame < selected_frames
        return {"track": encode({
            "asset": asset, "sample": unpack("<h", selected.copy_range(offset + frame * 2, 2, 2))[0],
            "gainDb": next(row["gainDb"] for row in production["channels"] if row["id"] == CHANNEL),
        })}

    with (closing(SqliteEfficientCheckpointStorage(database, LIMIT)) as writer,
          closing(SqliteEfficientCheckpointStorage(database, LIMIT)) as other):
        seeded = writer.replace(KEY, None, original)
        assert seeded.state == "saved"
        storage_revision = seeded.revision
        operation = None

        def compare_and_replace(_previous, next_):
            nonlocal storage_revision
            result = writer.replace(KEY, storage_revision, next_, operation)
            if result.state != "saved":
                return False
            storage_revision = result.revision
            return True

        with closing(ExternalOstfSession("freeze-reference", original, project_views, compare_and_replace)) as session:
            editor = session.join("track", {
                "freeze": lambda artifact, _: stage_draft_track_freeze(
                    artifact.copy_bytes(), LIMITS, bytes(raw), channel_id=CHANNEL, render_asset_id="source-freeze",
                    end_tick=3840, input_project_sha256=artifact.identify().sha256,
                ).output,
                "unfreeze": lambda artifact, _: stage_draft_track_unfreeze(
                    artifact.copy_bytes(), LIMITS, channel_id=CHANNEL, expected_project_sha256=artifact.identify().sha256,
                ).output,
                "mixer": lambda artifact, payload: edit_mixer(artifact, json.loads(payload.copy_bytes())),
            })

            def apply(name, proposal=None, payload=None):
                return session.apply(editor.subscription_id, session.revision, proposal or name, name, encode(payload))

            def save(name, frozen, gain):
                nonlocal operation
                operation = name
                previous = storage_revision
                assert session.save() == session.revision
                stored = other.read(KEY)
                _, working = session.export_snapshot()
                assert stored.revision == storage_revision and stored.bytes == working
                receipt = other.read_save_receipt(KEY, previous, working, name)
                assert receipt.state == "saved" and receipt.revision == storage_revision
                observed = json.loads(project_views(stored.bytes)["track"].copy_bytes())
                assert observed == {"asset": "source-freeze" if frozen else "source-audio",
                                    "sample": render_sample if frozen else live_sample, "gainDb": gain}
                assert json.loads(session.read(editor.subscription_id, session.revision).view.copy_bytes()) == observed
                observations.append({"name": name, "projectRevision": session.revision, "storageRevision": storage_revision,
                                     **observed, "sha256": working.identify().sha256})
                return working

            apply("freeze")
            frozen = save("freeze", True, 0)
            session.undo()
            assert save("undo-freeze", False, 0) == original
            session.redo()
            assert save("redo-freeze", True, 0) == frozen
            apply("mixer", "gain-down", -5)
            mixed = save("mixer", True, -5)

            apply("unfreeze", "before-conflict")
            working_revision, working = session.export_snapshot()
            winner = edit_mixer(mixed, -8)
            agreed = other.replace(KEY, storage_revision, winner, "other-mixer")
            assert agreed.state == "saved"
            operation = "conflicting-unfreeze"
            try:
                session.save()
            except SdkError as error:
                assert error.diagnostic.code == "SDK.STALE_ARTIFACT"
            else:
                raise AssertionError("A competing save was overwritten")
            assert other.read_save_receipt(KEY, storage_revision, working, operation) is None
            assert other.read(KEY).bytes == winner
            assert session.export_snapshot() == (working_revision, working)
            assert session.notice(editor.subscription_id, working_revision) is None
            session.discard_and_reload_saved(session.revision, winner)
            storage_revision = agreed.revision
            apply("unfreeze", "after-conflict")
            save("unfreeze", False, -8)
            session.undo()
            assert save("undo-unfreeze", True, -8) == winner
    return observations


if __name__ == "__main__":
    with TemporaryDirectory(prefix="ostf-freeze-host-") as directory:
        root = Path(directory)
        python = run(root / "python.sqlite")
        javascript = subprocess.run(["node", HERE / "check-host.mjs", root / "node.sqlite"],
                                    capture_output=True, text=True, check=True, timeout=45)
        assert json.loads(javascript.stdout) == python
    print(f"PASS: {len(python)} saved freeze host stages match across JavaScript and Python")
