"""Author and reopen one bounded OSTFP example with native plug-in state."""

from dataclasses import dataclass
from fractions import Fraction
import hashlib
from io import BytesIO
import json
from math import ceil
from pathlib import Path
import struct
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


@dataclass(frozen=True)
class DeviceBinding:
    channel_id: str
    device_id: str
    plugin_name: str = "Gain"
    on_unavailable: str = "preserveAndBypass"


def fixture_binding(format_name):
    return DeviceBinding(format_name, f"{format_name}-gain")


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


def rebind_fixture_detector_source(source, expected, wav_bytes):
    """Stage the explicitly supplied original WAV in the unbound detector fixture."""
    project = inspect_edition_ostfp(source, LIMITS)
    if project.original.identify() != expected:
        raise ValueError("Saved project changed before detector rebind")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    if ([(row["path"], row["role"]) for row in manifest["documents"]] != [(PRODUCTION, "productionSession")]
            or "history" in manifest):
        raise ValueError("Detector rebind requires the single-Production reference package")
    asset_id, package_id = "reference-audio", "package-reference-audio"
    if not any(row.document_path == PRODUCTION and row.resource_kind == "productionAsset" and row.resource_id == asset_id
               for row in project.unbound_resources):
        raise ValueError("Detector source is not unbound")
    if SOURCE_WAV in project.member_paths or any(row["id"] == package_id for row in manifest["assets"]):
        raise ValueError("Detector rebind member or asset ID already exists")
    production = json.loads(project.read_member(PRODUCTION).copy_bytes())
    asset, = (row for row in production["assets"] if row["id"] == asset_id)
    if (asset["purpose"], asset["mediaType"], asset["uri"]) != ("audioSource", "audio/wav", SOURCE_WAV):
        raise ValueError("Expected the saved detector WAV declaration")
    if len(wav_bytes) != asset["byteLength"] or hashlib.sha256(wav_bytes).hexdigest() != asset["sha256"]:
        raise ValueError("Supplied detector WAV differs from the saved source identity")
    with wave.open(BytesIO(wav_bytes), "rb") as wav:
        if (wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()) != (
                asset["audioChannels"], 2, asset["sampleRateHz"], asset["frameCount"]):
            raise ValueError("Supplied detector WAV differs from the saved source layout")
    manifest["assets"].append({"id": package_id, "path": SOURCE_WAV, "purpose": "audioSource", "mediaType": "audio/wav",
                               "sha256": asset["sha256"], "sizeBytes": asset["byteLength"]})
    manifest["bindings"].append({"documentPath": PRODUCTION, "resourceKind": "productionAsset", "resourceId": asset_id,
                                 "assetId": package_id})
    members = {name: project.read_member(name).copy_bytes() for name in project.member_paths}
    members["manifest.json"] = _encode(manifest)
    members[SOURCE_WAV] = wav_bytes
    candidate = inspect_edition_ostfp(_zip(members), LIMITS)
    assert candidate.resolve_resource(PRODUCTION, "productionAsset", asset_id).copy_bytes() == wav_bytes
    return candidate.original


def _attach_pcm16(production, manifest, members, asset_id, member, data, channels, sample_rate, *, bind=True):
    if len(data) % (channels * 2):
        raise ValueError("WAV fixture ends in a partial frame")
    frame_count = len(data) // (channels * 2)
    samples = BytesIO()
    with wave.open(samples, "wb") as pcm:
        pcm.setparams((channels, 2, sample_rate, frame_count, "NONE", "not compressed"))
        pcm.writeframes(data)
    wave_bytes = samples.getvalue()
    digest = hashlib.sha256(wave_bytes).hexdigest()
    package_id = f"package-{asset_id}"
    production["assets"].append(
        {"id": asset_id, "purpose": "audioSource", "uri": member, "sha256": digest,
         "mediaType": "audio/wav", "byteLength": len(wave_bytes), "sampleRateHz": sample_rate,
         "frameCount": frame_count, "audioChannels": channels})
    if not bind:
        return
    members[member] = wave_bytes
    manifest["assets"].append(
        {"id": package_id, "path": member, "purpose": "audioSource", "mediaType": "audio/wav",
         "sha256": digest, "sizeBytes": len(members[member])})
    manifest["bindings"].append(
        {"documentPath": PRODUCTION, "resourceKind": "productionAsset", "resourceId": asset_id, "assetId": package_id})


def read_region_pcm16(package, region, channels, count):
    """Read the saved source crop for a reference region with unity gain and no mute."""
    assert (region["startTick"], region["sourceFrameCount"], region["gainDb"], region["mute"]) == (0, count, 0, False)
    return _read_pcm16_crop(package, region["sourceAssetId"], region["sourceStartFrame"], channels, count)


def _read_pcm16_crop(package, asset_id, start, channels, count, sample_rate=48_000):
    asset = package.resolve_resource(PRODUCTION, "productionAsset", asset_id)
    with wave.open(BytesIO(asset.copy_bytes()), "rb") as pcm:
        assert (pcm.getnchannels(), pcm.getsampwidth(), pcm.getframerate()) == (channels, 2, sample_rate)
        pcm.setpos(start)
        return struct.unpack(f"<{count * channels}h", pcm.readframes(count))


def mix_native_regions(package, production, channel_id, count, channels, *, sample_rate=48_000):
    """Render ordinary PCM16 native regions into an interleaved block from Score tick zero."""
    if production.get("audioTakeGroups") or production.get("audioModel") or production.get("automation"):
        raise ValueError("The native fixture cannot resolve take selection, Audio Model or automation")
    owner, = (row for row in production["channels"] if row["id"] == channel_id)
    if owner["audioChannels"] != channels:
        raise ValueError("The native fixture requires the declared channel width")
    regions = [row for row in production["audioRegions"] if row["channelId"] == channel_id and not row["mute"]]
    for region in regions:
        gain_db = region["gainDb"]
        if type(gain_db) not in (int, float) or not -120 <= gain_db <= 24:
            raise ValueError("The native fixture requires a valid Region gain in dB")
        if (region["playbackMode"] != "native" or "pitchPolicy" in region
                or region.get("fadeInTicks", 0) or region.get("fadeOutTicks", 0)):
            raise ValueError("The native fixture requires native playback and zero fades")
    mixed = [0] * (count * channels)
    crops = []
    placements = package.inspect_native_audio_region_placements([region["id"] for region in regions], 1024)
    for region, placement in zip(regions, placements, strict=True):
        if placement.sample_rate_hz != sample_rate:
            raise ValueError("The native fixture requires source and processing sample rates to match")
        exact_start = Fraction(int(placement.start.numerator), int(placement.start.denominator))
        exact_end = Fraction(int(placement.end.numerator), int(placement.end.denominator))
        if max(exact_start.denominator, exact_end.denominator) > 2**53 - 1:
            raise ValueError("The native fixture requires a safe interpolation phase denominator")
        start, end = ceil(exact_start), ceil(exact_end)
        length = min(end, count) - start
        length = min(length, placement.source_frame_count)
        if length > 0:
            asset_id, source_start = placement.source_asset_id, placement.source_start_frame
            phase = start - exact_start
            read_count = min(length + bool(phase), placement.source_frame_count)
            samples = _read_pcm16_crop(package, asset_id, source_start, channels, read_count, sample_rate)
            crop = {"regionId": placement.region_id, "timelineStartFrame": start, "timelineEndFrame": end,
                    "assetId": asset_id, "start": source_start, "frames": read_count, "channels": channels,
                    "sha256": hashlib.sha256(struct.pack(f"<{len(samples)}h", *samples)).hexdigest()}
            if phase or exact_end.denominator != 1:
                crop.update(exactStartFrame=str(exact_start), exactEndFrame=str(exact_end), renderedFrames=length)
            gain_db = region["gainDb"]
            if gain_db != 0:
                crop["gainDb"] = gain_db
            crops.append(crop)
            gain = 10 ** (gain_db / 20)
            weight = phase.numerator / phase.denominator
            for offset in range(length):
                current = offset * channels
                following = min(offset + 1, read_count - 1) * channels
                output = (start + offset) * channels
                for channel in range(channels):
                    sample = samples[current + channel]
                    mixed[output + channel] += (sample + (samples[following + channel] - sample) * weight) * gain
    return mixed, crops


def build_package(states: tuple[NativeState, NativeState], *, score_override=None, automation=None, bindings=None, channel_widths=None,
                  project_id="native-gain-state", title="Native gain state example", sidechain=None, sidechain_peers=(),
                  sidechain_source_gain_db=0, sidechain_source_muted=False, sidechain_source_channels=1, sidechain_region=None,
                  source_pcm16=b"\x00\x00\xff\x3f\x00\xc0\x00\x00", program_pcm16=None,
                  program_region=None, program_channels=2, additional_sidechain_regions=(), sample_rate=48_000,
                  bind_detector_source=True) -> bytes:
    """Use the published score bytes and attach original native state bytes."""
    if (program_pcm16 is None) != (program_region is None):
        raise ValueError("Program audio requires both PCM and a fixture region")
    default_bindings = bindings is None
    if default_bindings:
        if tuple(state.format for state in states) != ("vst3", "clap"):
            raise ValueError("Expected the VST3 and CLAP fixture states in order")
        bindings = tuple(fixture_binding(state.format) for state in states)
    if len(bindings) != len(states) or len({binding.device_id for binding in bindings}) != len(states):
        raise ValueError("Each fixture state needs its own device binding")
    with ZipFile(TEMPLATE) as original:
        manifest = json.loads(original.read("manifest.json"))
        score_path = manifest["score"]["path"]
        score = original.read(score_path)
        members = {"mimetype": original.read("mimetype"), "manifest.json": b"", score_path: score}
    manifest.update(projectId=project_id, title=title)
    if score_override is not None:
        members[score_path] = score_override
        manifest["score"]["sha256"] = hashlib.sha256(score_override).hexdigest()

    production = {"profile": PROFILE, "profileVersion": VERSION,
                  "score": {"formatVersion": manifest["score"]["version"], "sha256": manifest["score"]["sha256"]},
                  "channels": [], "devices": [], "assets": []}
    if automation is not None:
        production["automation"] = automation
    channels = {}
    for state, binding in zip(states, bindings, strict=True):
        format_name = state.format
        channel_id, device_id = binding.channel_id, binding.device_id
        resource_id = f"{format_name}-state" if default_bindings else f"{device_id}-state"
        asset_id = f"package-{resource_id}"
        member = f"assets/{resource_id}.bin"
        digest = state.receipt()["sha256"]

        if channel_id not in channels:
            width = (channel_widths or {}).get(channel_id, 1 if format_name == "vst3" else 2)
            channels[channel_id] = _channel(channel_id, "audioTrack", width, [], "master")
            production["channels"].append(channels[channel_id])
        channels[channel_id]["deviceIds"].append(device_id)
        production["devices"].append(
            {"id": device_id, "role": "effect", "enabled": True, "bypass": False,
             "plugin": {"format": format_name, "pluginId": state.plugin_id, "name": binding.plugin_name},
             "stateAssetId": resource_id, "onUnavailable": binding.on_unavailable})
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
    _attach_pcm16(production, manifest, members, "reference-audio", SOURCE_WAV, source_pcm16, 1, sample_rate,
                  bind=bind_detector_source)
    if sidechain is not None:
        key = sidechain["sourceChannelId"]
        if key in channels or key == "master":
            raise ValueError("Detector must have its own fixture channel")
        channel = _channel(key, "audioTrack", sidechain_source_channels, [], "master")
        channel.update(gainDb=sidechain_source_gain_db, mute=sidechain_source_muted)
        production["channels"].append(channel)
        region = {"id": "detector-region", "channelId": key, "sourceAssetId": "reference-audio",
                  "startTick": 0, "durationTicks": 1, "sourceStartFrame": 2, "sourceFrameCount": 1,
                  "playbackMode": "fit", "pitchPolicy": "followRate", "gainDb": 0, "mute": False}
        if sidechain_region is not None:
            region.update(sidechain_region)
        if region["playbackMode"] == "native":
            del region["pitchPolicy"]
        production["audioRegions"] = [region, *additional_sidechain_regions]
        production["sidechainConnections"] = [*sidechain_peers, sidechain]
    if program_pcm16 is not None and program_region is not None:
        _attach_pcm16(production, manifest, members, "program-audio", "assets/program.wav", program_pcm16, program_channels, sample_rate)
        region = {"id": "program-region", "sourceAssetId": "program-audio", "startTick": 0,
                  "playbackMode": "fit", "pitchPolicy": "followRate", "gainDb": 0, "mute": False, **program_region}
        if region["playbackMode"] == "native":
            del region["pitchPolicy"]
        production.setdefault("audioRegions", []).append(region)
    members[PRODUCTION] = _encode(production)
    manifest["documents"].append(
        {"id": "production", "role": "productionSession", "path": PRODUCTION, "family": PROFILE, "version": VERSION,
         "required": True, "sha256": hashlib.sha256(members[PRODUCTION]).hexdigest()})
    members["manifest.json"] = _encode(manifest)
    return _zip(members)


def _read_device_state(package, binding):
    slot = next((item for item in package.inspect_production_device_chain(binding.channel_id)
                 if item.device_id == binding.device_id), None)
    if (slot is None or not slot.enabled or slot.bypass or slot.plugin is None or slot.state is None
            or slot.state.status != "bound" or slot.state_bytes is None):
        raise ValueError(f"Missing or inactive state binding for {binding.channel_id}/{binding.device_id}")
    bound = package.resolve_resource(PRODUCTION, "productionAsset", slot.state.asset_id).copy_bytes()
    if bound != slot.state_bytes.copy_bytes():
        raise ValueError("Device and resource lookups disagree")
    return NativeState(slot.plugin["format"], slot.plugin["pluginId"], bound)


def read_bound_states(source, bindings):
    package = inspect_edition_ostfp(source, LIMITS)
    return {key: _read_device_state(package, binding) for key, binding in bindings.items()}


def read_states(source):
    package = inspect_edition_ostfp(source, LIMITS)
    states = []
    for format_name in ("vst3", "clap"):
        if len(package.inspect_production_device_chain(format_name)) != 1:
            raise ValueError(f"Unexpected {format_name} device chain")
        state = _read_device_state(package, fixture_binding(format_name))
        if state.format != format_name:
            raise ValueError(f"Missing or mismatched {format_name} state binding")
        states.append(state)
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
