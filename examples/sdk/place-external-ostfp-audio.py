# SPDX-License-Identifier: MIT
"""Prepare a bounded native audio placement for an independent receiving host."""

import argparse
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import plistlib
import struct
import wave

from ostf_sdk import SdkError, inspect_edition_ostfp, inspect_ostfp_host_inventory, inspect_supplied_ostfp_external_asset
from ostfp_handoff_preview import (
    LIMITS, PRESET_LIMIT, digest, encode_mono_pcm16, mono_pcm16, retained_source_clock, write_new_handoff_file,
)


GAIN_PLUGIN = "org.ostf.portable-dsp.gain-preview"
GAIN_HEADER = b"PDSG\x01\x00\x00\x00"
VST3_GAIN_PLUGIN = "3F5A9D4C9FDE4D8A933F64F63ECCD642"
VST3_GAIN_HEADER = b"V3GP\x01\x00\x00\x00"
AU_GAIN_PLUGIN = "aufx/osgp/OSTF"


def read_bounded(path, maximum):
    with path.open("rb") as stream:
        data = stream.read(maximum + 1)
    if len(data) > maximum:
        raise ValueError("The selected file exceeds the reference host limit.")
    return data


def placement(source, supplied, archive_hash, external_id, region_id, *, effect_format=None):
    if digest(source) != archive_hash:
        raise SdkError("SDK.STALE_ARTIFACT", "The selected OSTFP has changed.")
    project = inspect_edition_ostfp(source, LIMITS, external_assets=supplied)
    inventory = inspect_ostfp_host_inventory(project)
    document, = (row for row in inventory["documents"] if row["role"] == "productionSession")
    production = json.loads(project.read_member(document["path"]).copy_bytes())
    region, = (row for row in production["audioRegions"] if row["id"] == region_id)
    resource_id = region["sourceAssetId"]
    resource, = (row for row in production["assets"] if row["id"] == resource_id)
    declaration, = (row for row in inventory["externalAssets"] if row["id"] == external_id)
    wav = supplied[external_id]
    if ({key: resource[key] for key in ("uri", "sha256", "purpose")}
            != {key: declaration[key] for key in ("uri", "sha256", "purpose")}
            or resource["purpose"] != "audioSource"
            or {"documentPath": document["path"], "resourceKind": "productionAsset", "resourceId": resource_id}
            not in inventory["unboundResources"]):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The selected external asset does not match the unbound Production source.")
    frames, _ = mono_pcm16(wav)
    if (resource["mediaType"], resource["byteLength"], resource["frameCount"],
            resource["sampleRateHz"], resource["audioChannels"]) != ("audio/wav", len(wav), frames, 48000, 1):
        raise SdkError("SDK.INVALID_ARGUMENT", "The WAV layout differs from the saved Production declaration.")
    channel, = (row for row in production["channels"] if row["id"] == region["channelId"])
    master, = (row for row in production["channels"] if row["id"] == channel["outputChannelId"])
    if (region["playbackMode"] != "native" or region["mute"] or region["gainDb"]
            or region["fadeInTicks"] or region["fadeOutTicks"] or master["kind"] != "master"
            or any(row["mute"] or row["solo"] or row["gainDb"] or row["pan"]
                   or row["sends"] or row["audioChannels"] != (2 if effect_format in ("clap", "vst3") else 1)
                   for row in (channel, master))
            or master["deviceIds"] or (effect_format is None and channel["deviceIds"])
            or any(row["solo"] for row in production["channels"])
            or production.get("automation") or production.get("sidechains")):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The reference requires one selected native unity route.")
    clock = retained_source_clock(project, region)
    start, end = clock[0]["sampleFrame"], clock[-1]["sampleFrame"]
    offset = region["sourceStartFrame"]
    count = region["sourceFrameCount"]
    if (any(row["denominator"] != "1" for row in clock) or end - start != count
            or not 0 <= offset < offset + count <= frames):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "A selected region needs exact frame positions and no time stretching.")
    report = {
        "format": "OSTF-ExternalAudioPlacement-1", "archiveIdentity": inventory["identity"],
        "documentPath": document["path"], "regionId": region_id, "resourceId": resource_id,
        "externalAssetId": external_id, "waveSha256": resource["sha256"], "sampleRateHz": 48000,
        "targetFrameRange": [start, end], "sourceFrameRange": [offset, offset + count],
    }
    preset = supplied.get("required-preset")
    if preset is not None:
        report["presetSha256"] = digest(preset)
    if effect_format:
        if preset is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The reference effect requires its declared mandatory preset.")
        report["effect"] = inspect_effect(project, inventory, channel["id"], preset, effect_format)
    return report


def vst3_gain_state(preset):
    """Read the two same-sized chunks in this reference fixture's preset container."""
    if len(preset) != 128:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected the small two-chunk VST3 gain preset.")
    magic, version, class_id, directory = struct.unpack_from("<4sI32sQ", preset)
    if (magic, version, class_id, directory) != (b"VST3", 1, VST3_GAIN_PLUGIN.encode("ascii"), 80):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The VST3 gain preset header or class ID differs.")
    if struct.unpack_from("<4sI4sQQ4sQQ", preset, directory) != (b"List", 2, b"Comp", 48, 16, b"Cont", 64, 16):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The VST3 gain preset chunk locations differ.")
    if preset[48:64] != preset[64:80]:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The VST3 gain fixture expects matching component and controller chunks.")
    return preset[48:64]


def inspect_effect(project, inventory, channel_id, preset_bytes, effect_format):
    declaration, = (row for row in inventory["externalAssets"] if row["id"] == "required-preset")
    if (declaration["purpose"], declaration["onMissing"]) != ("pluginPreset", "fail"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The effect exercise requires a mandatory preset.")
    slot, = project.inspect_production_device_chain(channel_id)
    plugin_id = {"clap": GAIN_PLUGIN, "vst3": VST3_GAIN_PLUGIN, "au": AU_GAIN_PLUGIN}[effect_format]
    if (slot.role != "effect" or not slot.enabled or slot.bypass or not slot.plugin
            or (slot.plugin["format"], slot.plugin["pluginId"]) != (effect_format, plugin_id)
            or slot.state is None or slot.state.status != "bound" or slot.state_bytes is None):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The selected route needs the fixture effect and its bound native state.")
    preset = inspect_supplied_ostfp_external_asset(project, "required-preset", preset_bytes, PRESET_LIMIT)
    saved = slot.state_bytes.identify().as_dict()
    payload = preset["bytes"].copy_bytes()
    state = vst3_gain_state(payload) if effect_format == "vst3" else payload
    if state != slot.state_bytes.copy_bytes():
        raise SdkError("SDK.STALE_ARTIFACT", "The verified preset differs from the saved effect state.")
    report = {"deviceId": slot.device_id, "pluginId": plugin_id, "format": effect_format, "savedState": saved}
    if effect_format == "au":
        try:
            document = plistlib.loads(state, fmt=plistlib.FMT_BINARY)
        except plistlib.InvalidFileException as error:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "The AU fixture requires a binary property list.") from error
        if not isinstance(document, dict):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "The AU fixture requires a property list dictionary.")
        return report
    header, scalar = (GAIN_HEADER, "<f") if effect_format == "clap" else (VST3_GAIN_HEADER, "<d")
    if state not in (header + struct.pack(scalar, 0.5), header + struct.pack(scalar, 1.0)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected the supported example gain state.")
    return {**report, "expectedLinearGain": struct.unpack_from(scalar, state, len(header))[0]}


def authorized_clip_pcm(report, source_wave):
    if "effect" in report:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The selected-clip handoff requires an unprocessed unity route.")
    if digest(source_wave) != report["waveSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The authorized audio changed since placement inspection.",
                       pointer="/waveSha256")
    _, pcm = mono_pcm16(source_wave)
    offset, stop = report["sourceFrameRange"]
    return pcm[offset * 2:stop * 2]


def export_dawproject(report, source_wave, destination):
    crop = encode_mono_pcm16(authorized_clip_pcm(report, source_wave))
    start, end = report["targetFrameRange"]
    path = "audio/external.wav"
    writer = import_module("export-retained-dawproject")
    package = writer.audio_dawproject(
        [("external", "Authorized external audio", path, start, end - start, crop)],
        application="OSTF SDK external audio example", title="OSTF authorized audio placement",
        comment="Selected audio region at its saved timeline position. Keep the OSTFP for other tracks and settings.",
    )
    write_new_handoff_file(destination, package)
    return {"scope": "selected-unity-audio-region", "sha256": digest(package), "wavePath": path,
            "croppedWaveSha256": digest(crop)}


def inspect_native_media(report, source_wave, media):
    expected = authorized_clip_pcm(report, source_wave)
    expected_frames = len(expected) // 2
    encoding = "pcm16"
    try:
        frames, actual = mono_pcm16(media)
    except (ValueError, EOFError, wave.Error):
        reader = import_module("check-retained-dawproject-capture")
        frames, actual = reader.float32_wave(media, 1)
        encoding = "float32"
    if frames != expected_frames:
        raise SdkError("SDK.STALE_ARTIFACT", "The saved media frame count differs from the authorized clip.",
                       pointer="/nativeMedia/frameCount")
    if encoding == "pcm16":
        matches = actual == expected
    else:
        matches = reader.compare_float_render(actual, expected, 0, 0, frames, 0) == (None, 0.0)
    if not matches:
        raise SdkError("SDK.STALE_ARTIFACT", "The saved media samples differ from the authorized clip.",
                       pointer="/nativeMedia/pcm")
    return {"status": "exact-samples", "encoding": encoding, "sampleRateHz": 48000, "frameCount": frames,
            "sha256": digest(media), "authorizedPcm16Sha256": digest(expected)}


def verify_capture(report, source_wave, rendered_wave, *, stereo_left=False):
    if stereo_left:
        with wave.open(BytesIO(rendered_wave)) as reader:
            frames = reader.getnframes()
            if (reader.getframerate(), reader.getnchannels(), reader.getsampwidth()) != (48000, 2, 2):
                raise ValueError("Expected stereo 48 kHz PCM16 from the receiving host.")
            stereo = reader.readframes(frames)
        if len(stereo) != frames * 4:
            raise ValueError("The captured stereo PCM is incomplete.")
        rendered = bytearray()
        for index, (left, right) in enumerate(struct.iter_unpack("<hh", stereo)):
            if right:
                raise ValueError(f"The receiving right channel is not silent at absolute frame {index}.")
            rendered.extend(struct.pack("<h", left))
    else:
        frames, rendered = mono_pcm16(rendered_wave)
    _, source = mono_pcm16(source_wave)
    start, end = report["targetFrameRange"]
    offset, stop = report["sourceFrameRange"]
    if start < 1 or frames <= end:
        raise ValueError("The receiving render needs silence on both sides of the region.")
    cropped = source[offset * 2:stop * 2]
    if report.get("effect", {}).get("expectedLinearGain") == 0.5:
        samples = [sample for sample, in struct.iter_unpack("<h", cropped)]
        if any(sample % 2 for sample in samples):
            raise ValueError("The exact half-gain check requires even fixture samples.")
        cropped = b"".join(struct.pack("<h", sample // 2) for sample in samples)
    expected = bytes(start * 2) + cropped + bytes((frames - end) * 2)
    if expected != rendered:
        frame = next(index // 2 for index, (left, right) in enumerate(zip(expected, rendered)) if left != right)
        raise ValueError(f"The receiving render first differs at absolute frame {frame}.")
    result = {"status": "exact-pcm", "frames": frames, "pcmSha256": digest(rendered),
              "renderSha256": digest(rendered_wave)}
    if stereo_left:
        result["channelCheck"] = {"left": "exact-pcm", "right": "silent"}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("archive_sha256")
    parser.add_argument("wave", type=Path)
    parser.add_argument("preset", type=Path)
    parser.add_argument("--region", default="external-region")
    parser.add_argument("--dawproject", type=Path, help="New DAWproject with the selected authorized audio region")
    parser.add_argument("--native-media", type=Path, help="Check the native session's saved pre-mix WAV")
    parser.add_argument("--render", type=Path, help="Compare a receiving host's exported mono PCM16 timeline")
    parser.add_argument("--render-stereo-left", action="store_true", help="Compare left PCM16 and require a silent right channel")
    parser.add_argument("--preset-playback", action="store_true", help="Require the reference effect preset and state")
    parser.add_argument("--effect-format", choices=("clap", "vst3"), help="Preset representation, defaults to clap")
    parser.add_argument("--reopened-state", type=Path, help="Verify state bytes exported by the receiving host")
    args = parser.parse_args()
    if (args.dawproject or args.native_media) and args.preset_playback:
        parser.error("--dawproject and --native-media require the reference unity route.")
    if args.reopened_state and not args.preset_playback:
        parser.error("--reopened-state requires --preset-playback")
    if args.effect_format and not args.preset_playback:
        parser.error("--effect-format requires --preset-playback")
    if args.render_stereo_left and args.render is None:
        parser.error("--render-stereo-left requires --render")
    try:
        source = read_bounded(args.archive, LIMITS.max_archive_bytes)
        if digest(source) != args.archive_sha256:
            raise SdkError("SDK.STALE_ARTIFACT", "The selected OSTFP has changed.")
        supplied = {"required-audio": read_bounded(args.wave, LIMITS.max_expanded_bytes),
                    "required-preset": read_bounded(args.preset, PRESET_LIMIT)}
        effect_format = (args.effect_format or "clap") if args.preset_playback else None
        report = placement(source, supplied, args.archive_sha256, "required-audio", args.region, effect_format=effect_format)
        if args.reopened_state is not None:
            reopened = read_bounded(args.reopened_state, PRESET_LIMIT)
            if {"byteLength": len(reopened), "sha256": digest(reopened)} != report["effect"]["savedState"]:
                raise SdkError("SDK.STALE_ARTIFACT", "The receiving host exported different effect state.")
            report["reopenedStateSha256"] = digest(reopened)
        if args.render is not None:
            report["capture"] = verify_capture(report, supplied["required-audio"],
                                               read_bounded(args.render, LIMITS.max_expanded_bytes),
                                               stereo_left=args.render_stereo_left)
        if args.native_media is not None:
            try:
                media = read_bounded(args.native_media, LIMITS.max_expanded_bytes)
            except FileNotFoundError:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved native media is missing.",
                               pointer="/nativeMedia") from None
            report["nativeMedia"] = inspect_native_media(report, supplied["required-audio"], media)
        if args.dawproject is not None:
            report["dawproject"] = export_dawproject(report, supplied["required-audio"], args.dawproject)
        print(json.dumps(report, indent=2))
    except SdkError as error:
        parser.exit(1, json.dumps({"code": error.diagnostic.code, "cause": error.diagnostic.message,
                                   "pointer": error.pointer, "targetId": getattr(error, "asset_id", None)}) + "\n")
    except (OSError, KeyError, ValueError, EOFError, wave.Error) as error:
        parser.exit(1, json.dumps({"code": "reference-placement-refused", "cause": str(error)}) + "\n")


if __name__ == "__main__":
    main()
