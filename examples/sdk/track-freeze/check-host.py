"""Compare conditional freeze, rerender and unfreeze saves in both SDK hosts."""

from contextlib import closing
import json
from pathlib import Path
from struct import pack_into, unpack
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import (ByteSequence, ExternalOstfSession, OstfpLimits, SdkError, SqliteEfficientCheckpointStorage,
                      inspect_draft_ostfp_track_freezes, open_project, stage_draft_track_freeze,
                      stage_draft_track_rerender, stage_draft_track_unfreeze, stage_draft_track_unfreeze_all)
from ostf_sdk._generation_exchange import _inspect_pcm_wave
from ostf_sdk._package import _open_draft_track_freeze_archive
from ostf_sdk._zip import _write_stored_ostfp

HERE = Path(__file__).resolve().parent
LIMIT = 2_000_000
LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=16)
CHANNEL, KEY = "source", "project"
DEVICE = "fixture-polarity"
SOURCE_ASSET, FREEZE_ASSET, RERENDER_ASSET = "source-audio", "source-freeze", "source-rerender"
MELODY, MELODY_ASSET = "melody", "melody-freeze"


def encode(value):
    return ByteSequence.capture(json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode(), LIMIT)


def edit_production(artifact, edit):
    project = _open_draft_track_freeze_archive(artifact.copy_bytes(), LIMITS)
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    document = next(item for item in manifest["documents"] if item["role"] == "productionSession")
    path = document["path"]
    production = json.loads(project.read_member(path).copy_bytes())
    edit(production)
    updated = encode(production)
    document["sha256"] = updated.identify().sha256
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    return _write_stored_ostfp(project.score_path, project.read_member("mimetype"), encode(manifest),
                              project.score.original, trailing, LIMITS)


def edit_mixer(artifact, gain):
    def edit(production):
        next(row for row in production["channels"] if row["id"] == CHANNEL)["gainDb"] = gain

    return edit_production(artifact, edit)


def setup_device(production):
    next(row for row in production["channels"] if row["id"] == CHANNEL)["deviceIds"] = [DEVICE]
    production["devices"] = [
        {"id": DEVICE, "role": "effect", "enabled": False, "bypass": False,
         "plugin": {"format": "builtin", "pluginId": DEVICE, "name": "Fixture polarity"}}
    ]
    production["automation"] = [
        {"id": "effect-enabled", "target": {"kind": "deviceControl", "deviceId": DEVICE, "parameter": "enabled"},
         "valueType": "boolean", "interpolation": "step", "points": [{"atTick": 0, "value": False}]}
    ]


def edit_device_control(artifact, enabled):
    if type(enabled) is not bool:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean device flag.")

    def edit(production):
        if any(row["channelId"] == CHANNEL for row in production.get("trackFreezes", [])):
            raise SdkError("SDK.INVALID_ARGUMENT", "Unfreeze the source before changing its device automation.")
        lane, = production["automation"]
        lane["points"][0]["value"] = enabled

    return edit_production(artifact, edit)


def unfreeze(artifact):
    return stage_draft_track_unfreeze(
        artifact.copy_bytes(), LIMITS, channel_id=CHANNEL, expected_project_sha256=artifact.identify().sha256,
    ).output


def run(database):
    fixture = ByteSequence.capture((HERE.parent / "mixer-sends/two-sends.ostfp").read_bytes(), LIMIT)
    original = edit_production(fixture, setup_device)
    project = _open_draft_track_freeze_archive(original.copy_bytes(), LIMITS)
    live = project.resolve_resource("production.json", "productionAsset", SOURCE_ASSET)
    raw = bytearray(live.copy_bytes())
    frames, channels, rate, bits, data_offset = _inspect_pcm_wave(live)
    assert channels == 1 and bits == 16
    frame, live_sample = next((frame, sample) for frame in range(frames)
                              if (sample := unpack("<h", raw[data_offset + frame * 2:data_offset + frame * 2 + 2])[0]))
    render_sample = 12346 if live_sample == 12345 else 12345
    pack_into("<h", raw, data_offset + frame * 2, render_sample)
    replacement = bytearray(raw)
    replacement_sample = -render_sample
    pack_into("<h", replacement, data_offset + frame * 2, replacement_sample)
    samples = {SOURCE_ASSET: live_sample, FREEZE_ASSET: render_sample, RERENDER_ASSET: replacement_sample}
    # The fixture Score lasts 61,440 ticks at 128 BPM and 960 PPQ. The MIDI render tests storage only.
    assert data_offset == 44 and rate == 12000
    melody_wav = raw[:data_offset] + bytes(360_000 * 2)
    pack_into("<I", melody_wav, 4, len(melody_wav) - 8)
    pack_into("<I", melody_wav, 40, len(melody_wav) - data_offset)
    observations = []

    def project_views(artifact):
        snapshot = _open_draft_track_freeze_archive(artifact.copy_bytes(), LIMITS)
        inspection = inspect_draft_ostfp_track_freezes(artifact.copy_bytes(), LIMITS)
        path = inspection.production_path
        production = json.loads(snapshot.read_member(path).copy_bytes())
        frozen = next((row for row in inspection.records if row.declaration.channel_id == CHANNEL), None)
        assert all(not row.issues and not row.declaration.issues for row in inspection.records)
        region = next(row for row in production["audioRegions"] if row["channelId"] == CHANNEL)
        asset = frozen.declaration.render_asset_id if frozen is not None else region["sourceAssetId"]
        selected = snapshot.resolve_resource(path, "productionAsset", asset)
        selected_frames, selected_channels, selected_rate, selected_bits, offset = _inspect_pcm_wave(selected)
        assert selected_channels == 1 and selected_rate == rate and selected_bits == 16 and frame < selected_frames
        device, = snapshot.inspect_playback_at(0).device_states
        assert device.device_id == DEVICE and not device.bypass
        sample = unpack("<h", selected.copy_range(offset + frame * 2, 2, 2))[0]
        return {"track": encode({
            "asset": asset, "sample": -sample if device.enabled and frozen is None else sample,
            "deviceEnabled": device.enabled,
            "gainDb": next(row["gainDb"] for row in production["channels"] if row["id"] == CHANNEL),
            "frozenChannels": [row.declaration.channel_id for row in inspection.records],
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
            def unfreeze_all(artifact, payload):
                staged = stage_draft_track_unfreeze_all(
                    artifact.copy_bytes(), LIMITS, expected_project_sha256=json.loads(payload.copy_bytes()),
                )
                assert [row.channel_id for row in staged.removed] == [CHANNEL, MELODY]
                return staged.output

            editor = session.join("track", {
                "freeze": lambda artifact, _: stage_draft_track_freeze(
                    artifact.copy_bytes(), LIMITS, bytes(raw), channel_id=CHANNEL, render_asset_id=FREEZE_ASSET,
                    end_tick=3840, input_project_sha256=artifact.identify().sha256,
                ).output,
                "freeze-melody": lambda artifact, _: stage_draft_track_freeze(
                    artifact.copy_bytes(), LIMITS, bytes(melody_wav), channel_id=MELODY, render_asset_id=MELODY_ASSET,
                    end_tick=61440, input_project_sha256=artifact.identify().sha256,
                ).output,
                "rerender": lambda artifact, payload: stage_draft_track_rerender(
                    artifact.copy_bytes(), LIMITS, bytes(replacement), channel_id=CHANNEL, render_asset_id=RERENDER_ASSET,
                    end_tick=3840, input_project_sha256=json.loads(payload.copy_bytes()),
                ).output,
                "unfreeze": lambda artifact, _: unfreeze(artifact),
                "unfreeze-all": unfreeze_all,
                "mixer": lambda artifact, payload: edit_mixer(artifact, json.loads(payload.copy_bytes())),
                "edit-device-control": lambda artifact, payload: edit_device_control(
                    artifact, json.loads(payload.copy_bytes())),
                "unfreeze-and-edit-device": lambda artifact, payload: edit_device_control(
                    unfreeze(artifact), json.loads(payload.copy_bytes())),
            })

            def apply(name, proposal=None, payload=None):
                return session.apply(editor.subscription_id, session.revision, proposal or name, name, encode(payload))

            def save(name, asset, gain, device_enabled=False, *, melody_frozen=False):
                nonlocal operation
                operation = name
                previous = storage_revision
                assert session.save() == session.revision
                stored = other.read(KEY)
                _, working = session.export_snapshot()
                assert stored.revision == storage_revision and int(storage_revision) == int(previous) + 1
                assert stored.bytes == working
                receipt = other.read_save_receipt(KEY, previous, working, name)
                assert receipt.state == "saved" and receipt.revision == storage_revision
                observed = json.loads(project_views(stored.bytes)["track"].copy_bytes())
                sample = -live_sample if asset == SOURCE_ASSET and device_enabled else samples[asset]
                frozen_channels = [] if asset == SOURCE_ASSET else [CHANNEL]
                if melody_frozen:
                    frozen_channels.append(MELODY)
                assert observed == {"asset": asset, "sample": sample, "gainDb": gain, "deviceEnabled": device_enabled,
                                    "frozenChannels": frozen_channels}
                assert json.loads(session.read(editor.subscription_id, session.revision).view.copy_bytes()) == observed
                observations.append({"name": name, "projectRevision": session.revision, "storageRevision": storage_revision,
                                     **observed, "sha256": working.identify().sha256})
                return working

            def reject_apply(name, proposal, payload, code, message):
                revision, artifact = session.export_snapshot()
                try:
                    apply(name, proposal, payload)
                except SdkError as error:
                    assert error.diagnostic.code == code
                    assert error.diagnostic.message == message
                else:
                    raise AssertionError("An invalid edit was published")
                assert session.export_snapshot() == (revision, artifact)
                saved = other.read(KEY)
                assert saved.revision == storage_revision and saved.bytes == artifact
                assert session.notice(editor.subscription_id, revision) is None

            def lose_save(name, base, competing_gain):
                nonlocal operation, storage_revision
                working_revision, working = session.export_snapshot()
                winner = edit_mixer(base, competing_gain)
                agreed = other.replace(KEY, storage_revision, winner, "other-" + name)
                assert agreed.state == "saved"
                operation = name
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
                return winner

            apply("freeze")
            frozen = save("freeze", FREEZE_ASSET, 0)
            reject_apply("edit-device-control", "device-automation", True, "SDK.INVALID_ARGUMENT",
                         "Unfreeze the source before changing its device automation.")
            session.undo()
            assert save("undo-freeze", SOURCE_ASSET, 0) == original
            session.redo()
            assert save("redo-freeze", FREEZE_ASSET, 0) == frozen
            apply("mixer", "gain-down", -5)
            mixed = save("mixer", FREEZE_ASSET, -5)

            stale_digest = mixed.identify().sha256
            apply("rerender", "rerender-before-conflict", stale_digest)
            reloaded = lose_save("conflicting-rerender", mixed, -6)
            reject_apply("rerender", "rerender-after-conflict", stale_digest, "SDK.STALE_ARTIFACT",
                         "The input ZIP differs from the render source.")
            input_digest = reloaded.identify().sha256
            previous = session.revision
            apply("rerender", "rerender-after-conflict", input_digest)
            assert session.revision == previous + 1
            assert other.read(KEY).bytes == reloaded
            replaced = save("rerender", RERENDER_ASSET, -6)
            reopened = _open_draft_track_freeze_archive(other.read(KEY).bytes.copy_bytes(), LIMITS)
            assert reopened.resolve_resource("production.json", "productionAsset", FREEZE_ASSET).copy_bytes() == bytes(raw)
            assert reopened.resolve_resource("production.json", "productionAsset", RERENDER_ASSET).copy_bytes() == bytes(replacement)
            inspected = inspect_draft_ostfp_track_freezes(replaced.copy_bytes(), LIMITS)
            row, = inspected.records
            assert row.declaration.input_project_sha256 == input_digest
            session.undo()
            assert save("undo-rerender", FREEZE_ASSET, -6) == reloaded
            session.redo()
            assert save("redo-rerender", RERENDER_ASSET, -6) == replaced

            apply("unfreeze", "before-conflict")
            winner = lose_save("conflicting-unfreeze", replaced, -8)
            apply("unfreeze", "after-conflict")
            save("unfreeze", SOURCE_ASSET, -8)
            session.undo()
            assert save("undo-unfreeze", RERENDER_ASSET, -8) == winner
            reject_apply("unfreeze-and-edit-device", "device-automation", "true", "SDK.INVALID_ARGUMENT",
                         "Expected a boolean device flag.")
            previous = session.revision
            apply("unfreeze-and-edit-device", "device-automation", True)
            assert session.revision == previous + 1
            assert other.read(KEY).bytes == winner
            edited = save("unfreeze-and-enable", SOURCE_ASSET, -8, True)
            session.undo()
            assert save("undo-unfreeze-and-enable", RERENDER_ASSET, -8) == winner
            session.redo()
            assert save("redo-unfreeze-and-enable", SOURCE_ASSET, -8, True) == edited

            session.undo()
            apply("freeze-melody")
            both = save("both-frozen", RERENDER_ASSET, -8, melody_frozen=True)
            old_batch_digest = both.identify().sha256
            previous = session.revision
            apply("unfreeze-all", "all-before-conflict", old_batch_digest)
            assert session.revision == previous + 1
            assert json.loads(session.read(editor.subscription_id, session.revision).view.copy_bytes())["frozenChannels"] == []
            assert other.read(KEY).bytes == both
            winner = lose_save("conflicting-unfreeze-all", both, -10)
            reject_apply("unfreeze-all", "all-after-conflict", old_batch_digest, "SDK.STALE_ARTIFACT",
                         "The current ZIP differs from the reviewed unfreeze input.")
            previous = session.revision
            apply("unfreeze-all", "all-after-conflict", winner.identify().sha256)
            assert session.revision == previous + 1 and other.read(KEY).bytes == winner
            all_live = save("unfreeze-all", SOURCE_ASSET, -10)
            saved = open_project(other.read(KEY).bytes.copy_bytes(), LIMITS)
            assert saved.resolve_resource("production.json", "productionAsset", RERENDER_ASSET).copy_bytes() == bytes(replacement)
            assert saved.resolve_resource("production.json", "productionAsset", MELODY_ASSET).copy_bytes() == bytes(melody_wav)
            session.undo()
            assert save("undo-unfreeze-all", RERENDER_ASSET, -10, melody_frozen=True) == winner
            session.redo()
            assert save("redo-unfreeze-all", SOURCE_ASSET, -10) == all_live
    return observations


if __name__ == "__main__":
    with TemporaryDirectory(prefix="ostf-freeze-host-") as directory:
        root = Path(directory)
        python = run(root / "python.sqlite")
        javascript = subprocess.run(["node", HERE / "check-host.mjs", root / "node.sqlite"],
                                    capture_output=True, text=True, check=True, timeout=45)
        assert json.loads(javascript.stdout) == python
    print(f"PASS: {len(python)} saved stages and three competing saves match across hosts, including all-track Undo and Redo")
