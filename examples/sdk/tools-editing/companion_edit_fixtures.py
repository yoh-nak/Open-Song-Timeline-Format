# SPDX-License-Identifier: MIT
"""Source fixtures for OSTFP companion edit acceptance."""

from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import wave
from zipfile import ZipFile, ZipInfo

from host import LIMITS, sdk


EXAMPLES = Path(__file__).resolve().parents[2]
PACKAGE = EXAMPLES / "6.0/a-path-into-the-chorus.ostfp"
LEGACY_EXPRESSION = EXAMPLES / "5.4/03-musical-expression.ostfp"
PACKAGE_NOTE_SELECTION = {
    "operation": "edit-note-velocity",
    "target": {"trackId": "lite.melody", "clipId": "lite.clip.1"},
    "noteIds": ["lite.note.1.1"],
}


def write_required_preset_package(destination, preset, *, package=PACKAGE):
    """Add a required preset to the published demo without changing its Score."""
    with ZipFile(package) as source, ZipFile(destination, "x") as archive:
        for member in source.infolist():
            data = source.read(member)
            if member.filename == "manifest.json":
                manifest = json.loads(data)
                manifest["externalAssets"] = [{
                    "id": "required-preset", "purpose": "pluginPreset",
                    "uri": "https://example.invalid/preset", "sha256": sha256(preset).hexdigest(),
                    "authorizationRequired": True, "onMissing": "fail",
                }]
                data = json.dumps(manifest).encode("utf8")
            archive.writestr(member, data)


def write_routing_package(destination, *, instrumental=False, title_suffix='', audio=None):
    """Bind a simple Production route and an untouched attachment to the demo score."""
    with ZipFile(PACKAGE) as archive:
        mime = archive.read("mimetype")
        manifest = json.loads(archive.read("manifest.json"))
        score = archive.read(manifest["score"]["path"])
    if instrumental or title_suffix:
        root = json.loads(score)
        if instrumental:
            root["song"].pop("primaryLyricDocumentId", None)
            root["lyrics"] = {name: [] for name in root["lyrics"]}
        root["song"]["title"] += title_suffix
        score = json.dumps(root, separators=(",", ":")).encode()
        manifest["score"]["sha256"] = sha256(score).hexdigest()
    attachment = b"OSTF reference attachment\n"
    media = "application/octet-stream"
    identity = {"sha256": sha256(attachment).hexdigest(), "mediaType": media}
    shape = {"audioChannels": 2, "gainDb": 0, "pan": 0, "mute": False,
             "solo": False, "soloSafe": False, "deviceIds": []}
    production = {
        "profile": "OSTF-Production-Session", "profileVersion": "0.8.0",
        "score": {"formatVersion": "6.0.0", "sha256": manifest["score"]["sha256"]},
        "channels": [{**shape, "id": "lead", "kind": "track", "trackId": "lite.melody", "outputChannelId": "master"},
                     {**shape, "id": "master", "kind": "master"}],
        "assets": [{"id": "attachment", "purpose": "other", "uri": "assets/attachment.bin", **identity}],
    }
    extra = []
    if audio is not None:
        source_start = 19
        duration = 480
        _, end = sdk.read_core_source_frame_positions(score, [0, duration], 48000, LIMITS.max_expanded_bytes, 64)
        with wave.open(BytesIO(audio)) as source:
            frame_count = source.getnframes()
            if (source.getframerate(), source.getnchannels(), source.getsampwidth()) != (48000, 1, 2):
                raise ValueError("Expected the 48 kHz mono PCM16 fixture WAV.")
        if end.denominator != "1" or source_start + end.sample_frame > frame_count:
            raise ValueError("The selected region does not fit the fixture WAV.")
        media_path = "assets/retained.wav"
        media_identity = {"sha256": sha256(audio).hexdigest(), "mediaType": "audio/wav", "purpose": "audioSource"}
        production["channels"].append({**shape, "audioChannels": 1, "id": "independent-audio", "kind": "audioTrack",
                                       "outputChannelId": "master"})
        production["assets"].append({"id": "retained-wave", "uri": media_path, "sampleRateHz": 48000,
                                     "frameCount": frame_count, "audioChannels": 1, "byteLength": len(audio),
                                     **media_identity})
        production["audioRegions"] = [{
            "id": "retained-region", "channelId": "independent-audio", "sourceAssetId": "retained-wave",
            "startTick": 0, "durationTicks": duration, "sourceStartFrame": source_start,
            "sourceFrameCount": end.sample_frame, "playbackMode": "native", "gainDb": 0, "mute": False,
        }]
        extra.append((media_path, audio))
    production = json.dumps(production).encode()
    manifest["documents"] = [{"id": "production", "role": "productionSession", "path": "production.json",
                              "family": "OSTF-Production-Session", "version": "0.8.0", "required": True,
                              "sha256": sha256(production).hexdigest()}]
    manifest["assets"] = [{"id": "attachment-member", "path": "assets/attachment.bin", "purpose": "other",
                           "sizeBytes": len(attachment), **identity}]
    manifest["bindings"] = [{"assetId": "attachment-member", "documentPath": "production.json",
                             "resourceKind": "productionAsset", "resourceId": "attachment"}]
    if extra:
        manifest["assets"].append({"id": "retained-wave-member", "path": media_path, "sizeBytes": len(audio),
                                   **media_identity})
        manifest["bindings"].append({"assetId": "retained-wave-member", "documentPath": "production.json",
                                     "resourceKind": "productionAsset", "resourceId": "retained-wave"})
    with ZipFile(destination, "x") as archive:
        for name, content in (("mimetype", mime), ("manifest.json", json.dumps(manifest)),
                              (manifest["score"]["path"], score), ("production.json", production),
                              ("assets/attachment.bin", attachment), *extra):
            member = ZipInfo(name)
            member.create_system = 0
            archive.writestr(member, content)


def write_expression_package(destination):
    """Migrate the published Expression example without changing its musical data."""
    legacy = sdk.migrate_ostfp_to_native_draft(LEGACY_EXPRESSION.read_bytes(), LIMITS)
    migrated = sdk.migrate_draft_ostfp_to_candidate(legacy.output.copy_bytes(), LIMITS)
    destination.write_bytes(migrated.output.copy_bytes())
