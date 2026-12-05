"""Author and reopen one bounded OSTFP example with native plug-in state."""

from dataclasses import dataclass
import hashlib
from io import BytesIO
import json
from pathlib import Path
import wave
from zipfile import ZIP_STORED, ZipFile

from ostf_sdk import OstfpLimits, SdkError, inspect_edition_ostfp

TEMPLATE = Path(__file__).resolve().parents[2] / "6.0" / "a-path-into-the-chorus.ostfp"
LIMITS = OstfpLimits(1_000_000, 16, 1_000_000)
PRODUCTION = "production.json"
PROFILE = "OSTF-Production-Session"
VERSION = "0.8.0"
SOURCE_WAV = "assets/reference.wav"


@dataclass(frozen=True)
class NativeState:
    format: str
    plugin_id: str
    data: bytes

    def receipt(self):
        return {"format": self.format, "pluginId": self.plugin_id, "size": len(self.data),
                "sha256": hashlib.sha256(self.data).hexdigest()}


def _encode(value):
    return json.dumps(value, separators=(",", ":")).encode()


def _channel(channel_id, kind, lanes, devices, output=None):
    result = {"id": channel_id, "kind": kind, "audioChannels": lanes, "gainDb": 0, "pan": 0,
              "mute": False, "solo": False, "soloSafe": False, "deviceIds": devices, "sends": []}
    if output is not None:
        result["outputChannelId"] = output
    return result


def _zip(members):
    output = BytesIO()
    with ZipFile(output, "w", ZIP_STORED) as bundle:
        for path, data in members.items():
            bundle.writestr(path, data)
    return output.getvalue()


def build_package(states: tuple[NativeState, NativeState], *, score_override=None, automation=None) -> bytes:
    """Use the published score bytes and attach original native state bytes."""
    if tuple(state.format for state in states) != ("vst3", "clap"):
        raise ValueError("Expected the VST3 and CLAP fixture states in order")
    with ZipFile(TEMPLATE) as original:
        manifest = json.loads(original.read("manifest.json"))
        score_path = manifest["score"]["path"]
        score = original.read(score_path)
        members = {"mimetype": original.read("mimetype"), "manifest.json": b"", score_path: score}
    manifest.update(projectId="native-gain-state", title="Native gain state example")
    if score_override is not None:
        members[score_path] = score_override
        manifest["score"]["sha256"] = hashlib.sha256(score_override).hexdigest()

    production = {"profile": PROFILE, "profileVersion": VERSION,
                  "score": {"formatVersion": manifest["score"]["version"], "sha256": manifest["score"]["sha256"]},
                  "channels": [], "devices": [], "assets": []}
    if automation is not None:
        production["automation"] = automation
    for state, lanes in zip(states, (1, 2), strict=True):
        format_name = state.format
        device_id = f"{format_name}-gain"
        resource_id = f"{format_name}-state"
        asset_id = f"package-{resource_id}"
        member = f"assets/{resource_id}.bin"
        digest = state.receipt()["sha256"]

        production["channels"].append(_channel(format_name, "audioTrack", lanes, [device_id], "master"))
        production["devices"].append(
            {"id": device_id, "role": "effect", "enabled": True, "bypass": False,
             "plugin": {"format": format_name, "pluginId": state.plugin_id, "name": "Gain"},
             "stateAssetId": resource_id, "onUnavailable": "preserveAndBypass"})
        production["assets"].append(
            {"id": resource_id, "purpose": "pluginState", "uri": member, "sha256": digest,
             "mediaType": "application/octet-stream", "byteLength": len(state.data)})
        manifest["assets"].append(
            {"id": asset_id, "path": member, "purpose": "pluginState", "mediaType": "application/octet-stream",
             "sha256": digest, "sizeBytes": len(state.data)})
        manifest["bindings"].append(
            {"documentPath": PRODUCTION, "resourceKind": "productionAsset", "resourceId": resource_id,
             "assetId": asset_id})
        members[member] = state.data

    production["channels"].append(_channel("master", "master", 2, []))
    samples = BytesIO()
    with wave.open(samples, "wb") as pcm:
        pcm.setparams((1, 2, 48_000, 4, "NONE", "not compressed"))
        pcm.writeframes(b"\x00\x00\xff\x3f\x00\xc0\x00\x00")
    members[SOURCE_WAV] = samples.getvalue()
    digest = hashlib.sha256(members[SOURCE_WAV]).hexdigest()
    production["assets"].append(
        {"id": "reference-audio", "purpose": "audioSource", "uri": SOURCE_WAV, "sha256": digest,
         "mediaType": "audio/wav", "byteLength": len(members[SOURCE_WAV]), "sampleRateHz": 48_000,
         "frameCount": 4, "audioChannels": 1})
    manifest["assets"].append(
        {"id": "package-reference-audio", "path": SOURCE_WAV, "purpose": "audioSource", "mediaType": "audio/wav",
         "sha256": digest, "sizeBytes": len(members[SOURCE_WAV])})
    manifest["bindings"].append(
        {"documentPath": PRODUCTION, "resourceKind": "productionAsset", "resourceId": "reference-audio",
         "assetId": "package-reference-audio"})
    members[PRODUCTION] = _encode(production)
    manifest["documents"].append(
        {"id": "production", "role": "productionSession", "path": PRODUCTION, "family": PROFILE, "version": VERSION,
         "required": True, "sha256": hashlib.sha256(members[PRODUCTION]).hexdigest()})
    members["manifest.json"] = _encode(manifest)
    return _zip(members)


def read_states(source):
    package = inspect_edition_ostfp(source, LIMITS)
    states = []
    for format_name in ("vst3", "clap"):
        chain = package.inspect_production_device_chain(format_name)
        if len(chain) != 1:
            raise ValueError(f"Unexpected {format_name} device chain")
        slot = chain[0]
        if (slot.device_id != f"{format_name}-gain" or not slot.enabled or slot.bypass or slot.plugin is None
                or slot.plugin["format"] != format_name or slot.state is None or slot.state.status != "bound"
                or slot.state_bytes is None):
            raise ValueError(f"Missing or mismatched {format_name} state binding")
        bound = package.resolve_resource(PRODUCTION, "productionAsset", slot.state.asset_id).copy_bytes()
        if bound != slot.state_bytes.copy_bytes():
            raise ValueError("Device and resource lookups disagree")
        states.append(NativeState(format_name, slot.plugin["pluginId"], bound))
    return tuple(states)


def check_rejections(source):
    with ZipFile(BytesIO(source)) as archive:
        members = {name: archive.read(name) for name in archive.namelist()}
    manifest = json.loads(members["manifest.json"])
    bindings = manifest["bindings"]
    first, second, *untouched = bindings
    swapped_manifest = {**manifest, "bindings": [
        {**first, "assetId": second["assetId"]}, {**second, "assetId": first["assetId"]}, *untouched,
    ]}
    missing_manifest = {**manifest, "bindings": [second, *untouched]}
    damaged = bytearray(members[manifest["assets"][0]["path"]])
    damaged[-1] ^= 1
    for variant in (
        {**members, "manifest.json": _encode(swapped_manifest)},
        {**members, "manifest.json": _encode(missing_manifest)},
        {**members, manifest["assets"][0]["path"]: bytes(damaged)},
    ):
        try:
            read_states(_zip(variant))
        except (SdkError, ValueError):
            continue
        raise RuntimeError("Invalid package state reached the restore stage")


def with_shared_vst3_state(source):
    """Build a valid read-only witness in which two devices use one state."""
    with ZipFile(BytesIO(source)) as archive:
        members = {name: archive.read(name) for name in archive.namelist()}
    production = json.loads(members[PRODUCTION])
    production["devices"].append({**production["devices"][0], "id": "vst3-shared"})
    production["channels"][0]["deviceIds"].append("vst3-shared")
    members[PRODUCTION] = _encode(production)
    manifest = json.loads(members["manifest.json"])
    manifest["documents"][0]["sha256"] = hashlib.sha256(members[PRODUCTION]).hexdigest()
    members["manifest.json"] = _encode(manifest)
    return _zip(members)
