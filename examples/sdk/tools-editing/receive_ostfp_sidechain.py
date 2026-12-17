# SPDX-License-Identifier: MIT
"""Resolve a saved native sidechain before starting a reference host audition."""

from argparse import ArgumentParser
from dataclasses import asdict
from itertools import chain
import json
from math import isfinite
from pathlib import Path
import platform
import plistlib
import re
import struct
from subprocess import SubprocessError
from tempfile import TemporaryDirectory
import wave

from check_au_parameter_tree import LEAD as AU_LEAD, running_instances
from check_au_sidechain_binding import identify_component
from check_au_sidechain_evidence import float32
from check_clap_sidechain_evidence import PROCESSOR, REFERENCE_PLUGIN, _check_stereo_output, identity, pack_stereo
from check_clap_sidechain_parameter import open_sidechain
from check_sidechain_callback_clock import bounded_file
from check_sidechain_daw_wave import host_artifact_identity
from check_vst3_sidechain_binding import probe_inputs
from native_plugin_state_package import LIMITS, PRODUCTION, NativeState, mix_native_regions
from ostf_sdk import SDK_VERSION, OstfpNativeSidechainPort, SdkError, inspect_edition_ostfp


FORMAT = "OSTF-Reference-Sidechain-Receive-1"
RATES = (44_100, 48_000)
MAX_BLOCK = 8192
VST3_BLOCK = 127
VST3_REFERENCE_PLUGIN = "3F5A9D4C9FDE4D8A933F64F63ECCD642"
AU_REFERENCE_PLUGIN = "aufx/ossd/OSTF"
AU_BLOCK = 512
AU_MAX_STATE = 65536


def refuse(code, message, pointer):
    raise SdkError(f"RECEIVER.{code}", message, pointer=pointer)


def pcm_on_score_clock(package, production, channel_id, width, rate, frames):
    for index, region in enumerate(production.get("audioRegions", [])):
        if (region["channelId"] == channel_id and not region["mute"]
                and (region["playbackMode"] != "native" or region.get("fadeInTicks") or region.get("fadeOutTicks"))):
            refuse("UNSUPPORTED_REGION", "The receiver requires native audio regions with zero fades.",
                   f"/audioRegions/{index}")
    try:
        samples, crops = mix_native_regions(package, production, channel_id, frames, width, sample_rate=rate)
    except SdkError as error:
        if error.pointer is not None:
            raise
        raise SdkError(error.diagnostic.code, error.diagnostic.message, pointer="/audioRegions") from error
    except (AssertionError, ValueError, wave.Error, EOFError, struct.error) as error:
        refuse("UNSUPPORTED_PCM", str(error) or "Expected bound PCM16 at the declared width and sample rate.",
               "/audioRegions")
    return tuple(sample / 32768 for sample in samples), crops


def check_archive_pin(archive, expected_sha256):
    if len(archive) > LIMITS.max_archive_bytes:
        refuse("ARCHIVE_LIMIT", "The selected OSTFP exceeds the archive limit.", "/archive")
    if expected_sha256 is not None and identity(archive)["sha256"] != expected_sha256:
        refuse("STALE_ARCHIVE", "The selected OSTFP differs from the expected identity.", "/archive")


def read_reviewed_preset(archive, expected_sha256, selection):
    if selection is None:
        return None
    check_archive_pin(archive, expected_sha256)
    asset_id, filename = selection
    try:
        return asset_id, bounded_file(Path(filename), LIMITS.max_expanded_bytes)
    except (OSError, ValueError):
        refuse("PRESET_INPUT", "Could not read the authorized preset within the size limit.", "/externalAssets")


def require_compatible_receipt_version(version):
    """Allow a receipt from an earlier SDK in the current major series."""
    numeric = r"(?:0|[1-9][0-9]{0,5})"
    pattern = rf"{numeric}\.{numeric}\.{numeric}"
    if version == SDK_VERSION:
        return
    if isinstance(version, str) and re.fullmatch(pattern, version) and re.fullmatch(pattern, SDK_VERSION):
        recorded = tuple(map(int, version.split(".")))
        current = tuple(map(int, SDK_VERSION.split(".")))
        if recorded[0] == current[0] and recorded <= current:
            return
    raise ValueError("The sidechain receipt uses an unsupported SDK version.")


def reviewed_preset_options(preset):
    if preset is None:
        return {}
    asset_id, data = preset
    return {"external_assets": {asset_id: data}, "preset_asset_id": asset_id}


def verify_external_preset(package, asset_id, slot):
    manifest = json.loads(package.read_member("manifest.json").copy_bytes())
    for index, declaration in enumerate(manifest.get("externalAssets", [])):
        if declaration["id"] != asset_id:
            continue
        pointer = f"/externalAssets/{index}"
        if declaration["purpose"] != "pluginPreset":
            refuse("PRESET_PURPOSE", "The selected asset must be declared as a plug-in preset.", f"{pointer}/purpose")
        try:
            preset = package.resolve_external_asset(asset_id)
        except SdkError as error:
            raise SdkError(error.diagnostic.code, error.diagnostic.message, pointer=pointer) from error
        if preset.identify() != slot.state_bytes.identify():
            refuse("PRESET_STATE_MISMATCH", "The verified preset differs from the selected device's saved state.",
                   pointer)
        return {"assetId": asset_id, "deviceId": slot.device_id, "memberPath": "manifest.json",
                "pointer": pointer, "identity": preset.identify().as_dict()}
    refuse("PRESET_UNDECLARED", "Choose a declared external plug-in preset.", "/externalAssets")


def prepare(archive, route_id, port, program_channels, rate, frames, *, expected_sha256=None,
            external_assets=None, preset_asset_id=None):
    if rate not in RATES or not 1 <= frames <= rate or program_channels not in (1, 2):
        refuse("UNSUPPORTED_LAYOUT", "Choose 44100 or 48000 Hz, one or two program channels and up to one second.",
               "/playback")
    check_archive_pin(archive, expected_sha256)
    package = inspect_edition_ostfp(archive, LIMITS, external_assets=external_assets)
    archive_id = package.original.identify().as_dict()
    route = package.inspect_production_sidechain(route_id)
    if route.target_device_id != port.device_id:
        refuse("DEVICE_MISMATCH", "The saved route names a different device.", "/sidechainConnections")
    binding = package.inspect_native_sidechain_binding(route_id, port)
    if binding not in ("matched", "disabled"):
        refuse(binding.replace("-", "_").upper(), f"The saved detector binding is {binding}.", "/sidechainConnections")
    if port.channels != 1:
        refuse("UNSUPPORTED_LAYOUT", "The reference receiver supports a mono detector.", "/sidechainConnections")
    if any(entry.id != route.id and entry.enabled for entry in package.inspect_production_sidechains(port.device_id)):
        refuse("UNSUPPORTED_CHAIN", "The selected device also requires a different detector route.", "/sidechainConnections")
    slots = package.inspect_production_device_chain(route.target_channel_id)
    index = next(i for i, entry in enumerate(slots) if entry.device_id == port.device_id)
    slot = slots[index]
    if not slot.enabled or slot.bypass or slot.state_bytes is None:
        refuse("UNAVAILABLE_DEVICE", "The selected device must be active and have bound state.", "/channels")
    verified_preset = None if preset_asset_id is None else verify_external_preset(package, preset_asset_id, slot)
    detector_silent = not route.enabled or (route.follow_mute and route.source_muted)
    source_slots = () if detector_silent else package.inspect_production_device_chain(route.source_channel_id)
    preceding = chain(slots[:index], source_slots)
    if any(entry.enabled and not entry.bypass for entry in preceding):
        refuse("UNSUPPORTED_CHAIN", "The input path requires an earlier device to run.", "/channels")
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    if production.get("audioTakeGroups") or production.get("audioModel") or production.get("automation"):
        refuse("UNSUPPORTED_PRODUCTION", "Take selection, Audio Model and automation need a different receiver.",
               "/production")
    program, program_crops = pcm_on_score_clock(package, production, route.target_channel_id, program_channels, rate, frames)
    if detector_silent:
        detector, detector_crops = (0.0,) * frames, []
        detector_mode = "disabled" if not route.enabled else "muted"
    else:
        detector, detector_crops = pcm_on_score_clock(package, production, route.source_channel_id, 1, rate, frames)
        gain_db = route.gain_db + (route.source_gain_db if route.tap_point == "postFader" else 0)
        if route.tap_point == "postFader" and route.source_pan not in (None, 0):
            refuse("UNSUPPORTED_PAN", "This receiver only handles centered post-fader detector inputs.",
                   "/sidechainConnections")
        gain = 10 ** (gain_db / 20)
        detector = tuple(sample * gain for sample in detector)
        detector_mode = "routed"
    if any(not isfinite(sample) or abs(sample) > 1 for sample in chain(program, detector)):
        refuse("INPUT_RANGE", "The summed input exceeds the reference receiver's Float32 range [-1, 1].", "/audioRegions")
    state = NativeState(port.format, port.plugin_id, slot.state_bytes.copy_bytes())
    report = {"format": FORMAT, "sdkVersion": SDK_VERSION, "status": "prepared", "archive": archive_id,
              "scope": "selected-device-audition", "clock": {"sampleRateHz": rate, "startFrame": 0, "frames": frames},
              "port": asdict(port), "connection": asdict(route), "binding": binding, "nativeState": identity(state.data),
              "program": {"channels": program_channels, "crops": program_crops,
                          "float32le": identity(struct.pack(f"<{len(program)}f", *program))},
              "detector": {"channels": 1, "crops": detector_crops, "mode": detector_mode,
                           "float32le": identity(struct.pack(f"<{frames}f", *detector))}}
    if verified_preset is not None:
        report["verifiedPreset"] = verified_preset
    return report, state, program, detector


def observe_clap_reset(host, state, blocks, detector, pcm):
    """Check that reset clears live processing history and preserves the restored preset."""
    strongest_frame = max(range(len(detector)), key=lambda frame: abs(detector[frame]))
    warm_frames = strongest_frame + 1
    block_size = len(blocks[0])
    whole, partial = divmod(warm_frames, block_size)
    warm_blocks = blocks[:whole]
    if partial:
        warm_blocks.append(blocks[whole][:partial])
    host.render_blocks(warm_blocks)
    carried = pack_stereo(host.render_blocks(blocks[:1], reset=False))
    expected = pcm[:len(carried)]
    carry_error = max(
        abs(actual - clean) for (actual,), (clean,) in
        zip(struct.iter_unpack("<f", carried), struct.iter_unpack("<f", expected), strict=True)
    )
    if not isfinite(carry_error) or carry_error <= 2 ** -22:
        refuse("RESET_CONTROL_NOT_OBSERVED", "The unreset processor showed no measurable carry-over.", "/playback")
    reset_pcm = pack_stereo(host.render_blocks(blocks))
    if reset_pcm != pcm or host.capture_state() != state:
        refuse("RESET_OUTPUT_MISMATCH", "Reset changed the clean-start PCM or the restored preset.", "/playback")
    return {"warmedFrames": warm_frames, "comparedUnresetFrames": block_size,
            "unresetMaxAbsoluteError": carry_error, "resetPcm": identity(reset_pcm),
            "preservedState": identity(state.data)}


def audition_clap(report, state, program, detector, port, binaries, block_frames, *, verify_reset=False):
    if port.format != "clap" or port.plugin_id != REFERENCE_PLUGIN or report["program"]["channels"] != 2:
        refuse("UNSUPPORTED_ADAPTER", "The audition requires the stereo CLAP reference compressor.", "/port")
    if not 1 <= block_frames <= MAX_BLOCK:
        refuse("BLOCK_LIMIT", f"Choose at most {MAX_BLOCK} frames per reference block.", "/playback")
    rate = report["clock"]["sampleRateHz"]
    command = [*binaries, "--sidechain-parameter-session"]
    if rate == 44_100:
        command.append("44100")
    stereo = tuple(zip(program[::2], program[1::2], strict=True))
    inputs = tuple((left, right, key) for (left, right), key in zip(stereo, detector, strict=True))
    blocks = [inputs[start:start + block_frames] for start in range(0, len(inputs), block_frames)]
    try:
        with open_sidechain(command) as host:
            if host.detector_port(port.device_id) != port:
                refuse("LIVE_PORT_MISMATCH", "The loaded module differs from the supplied detector observation.", "/port")
            host.restore_state(state)
            if host.capture_state() != state:
                refuse("STATE_MISMATCH", "State bytes changed when the module restored them.", "/channels")
            actual = host.snapshot()["parameters"]
            pcm = pack_stereo(host.render_blocks(blocks))
            reset = observe_clap_reset(host, state, blocks, detector, pcm) if verify_reset else None
    except (AssertionError, OSError, RuntimeError) as error:
        refuse("ADAPTER_FAILED", str(error) or "The CLAP reference adapter did not complete the audition.", "/port")
    processor = {**PROCESSOR, "thresholdDbFs": actual[0]["value"], "ratio": actual[1]["value"],
                 "releaseFrames": rate // 20}
    try:
        _check_stereo_output(pcm, stereo, detector, processor)
    except AssertionError:
        refuse("OUTPUT_MISMATCH", "The CLAP output differs from the sample reference.", "/playback")
    restoration = {"stateRestoredExactly": True, "detectorPort": asdict(port)}
    if reset is not None:
        restoration["explicitReset"] = reset
    return pcm, [len(block) for block in blocks], restoration


def vst3_route_layout(program_channels, detector_port):
    return {"inputs": [{"id": "vst3-input.0", "role": "main", "channels": program_channels},
                       {"id": detector_port, "role": "aux", "channels": 1}],
            "outputs": [{"id": "vst3-output.0", "role": "main", "channels": program_channels}]}


def audition_vst3(report, state, program, detector, port, binaries, *, require_route_readback=False):
    if port.format != "vst3" or port.plugin_id != VST3_REFERENCE_PLUGIN:
        refuse("UNSUPPORTED_ADAPTER", "The audition requires the VST3 reference sidechain fixture.", "/port")
    if port.port_id != "vst3-input.1" or port.channels != 1:
        refuse("LIVE_PORT_MISMATCH", "This VST3 adapter uses auxiliary bus 1 with a mono detector.", "/port")
    if len(detector) > MAX_BLOCK:
        refuse("ADAPTER_LIMIT", f"The VST3 reference fixture accepts up to {MAX_BLOCK} frames per audition.", "/playback")
    channels = report["program"]["channels"]
    rate = report["clock"]["sampleRateHz"]
    if len(state.data) != 16 or state.data[:8] != b"V3GP\x01\0\0\0":
        refuse("UNSUPPORTED_STATE", "Expected the VST3 reference fixture's saved gain state.", "/channels")
    gain, = struct.unpack_from("<d", state.data, 8)
    if not 0 <= gain <= 1:
        refuse("UNSUPPORTED_STATE", "Expected a finite VST3 reference gain between zero and one.", "/channels")
    frames = [(*program[index * channels:(index + 1) * channels], key) for index, key in enumerate(detector)]
    with TemporaryDirectory() as temporary:
        directory = Path(temporary)
        state_file, restored, samples = (directory / name for name in ("state.bin", "restored.bin", "input.f32le"))
        state_file.write_bytes(state.data)
        layout = f"<{channels + 1}f"
        samples.write_bytes(b"".join(struct.pack(layout, *frame) for frame in frames))
        flag = "--sidechain-render-stereo" if channels == 2 else "--sidechain-render"
        try:
            plugin_id, buses, trace = probe_inputs(*binaries, "--fixture", "--class-id", port.plugin_id,
                                                  "--state", state_file, "--capture-state", restored,
                                                  flag, samples, "--sidechain-rate", str(rate))
        except (OSError, ValueError, SubprocessError) as error:
            refuse("ADAPTER_FAILED", str(error), "/port")
        if (plugin_id != port.plugin_id or "VST3 component state applied" not in trace
                or (1, "aux", port.channels) not in buses
                or f"VST3 sidechain negotiated: {channels} {port.channels} {rate}\n" not in trace):
            refuse("LIVE_PORT_MISMATCH", "The loaded VST3 module differs from the prepared input layout.", "/port")
        readback = restored.read_bytes()
        if readback != state.data:
            refuse("STATE_MISMATCH", "State bytes changed when the module restored them.", "/channels")
        layouts = re.findall(r"^VST3 active sidechain layout: (\{[^\n]+\})$", trace, re.MULTILINE)
        active_route = {}
        if layouts or require_route_readback:
            processes = re.findall(r"^VST3 post-render state process: ([1-9][0-9]{0,9})$", trace, re.MULTILINE)
            if len(layouts) != 1 or len(processes) != 1:
                refuse("LIVE_PORT_MISMATCH", "Expected one active VST3 layout and its post-render state observation.", "/port")
            try:
                layout = json.loads(layouts[0])
            except ValueError:
                refuse("LIVE_PORT_MISMATCH", "The active VST3 layout observation is malformed.", "/port")
            if layout != vst3_route_layout(channels, port.port_id):
                refuse("LIVE_PORT_MISMATCH", "The active VST3 program and detector buses differ from the saved route.", "/port")
            active_route = {"activeBusLayout": layout, "postProcessStateHex": readback.hex(),
                            "processId": int(processes[0])}
        captures = re.findall(r"^VST3 sidechain PCM: ([A-Fa-f0-9]+)$", trace, re.MULTILINE)
        if len(captures) != 1 or len(captures[0]) != len(program) * 8:
            refuse("OUTPUT_MISMATCH", "The VST3 output differs in frame count or width.", "/playback")
        pcm = bytes.fromhex(captures[0])
    expected = (sample * gain * (1 - min(abs(key), 1)) for *dry, key in frames for sample in dry)
    if any(not isfinite(actual) or abs(actual - reference) > 1e-7
           for (actual,), reference in zip(struct.iter_unpack("<f", pcm), expected, strict=True)):
        refuse("OUTPUT_MISMATCH", "The VST3 output differs from the sample reference.", "/playback")
    blocks = [min(len(frames) - index, VST3_BLOCK) for index in range(0, len(frames), VST3_BLOCK)]
    return pcm, blocks, {"stateRestoredExactly": True, "detectorPort": asdict(port), "programChannels": channels,
                         "sampleRateHz": rate, **active_route}


def audition_au(report, state, program, detector, port, probe, block_frames=AU_BLOCK, *, state_output=None):
    rate = report["clock"]["sampleRateHz"]
    if (port.format != "au" or port.plugin_id != AU_REFERENCE_PLUGIN
            or report["program"]["channels"] != 1 or rate not in RATES):
        refuse("UNSUPPORTED_ADAPTER", "The AU fixture requires mono program input at 44.1 or 48 kHz.", "/port")
    if type(block_frames) is not int or not 1 <= block_frames <= AU_BLOCK:
        refuse("BLOCK_LIMIT", f"Choose at most {AU_BLOCK} frames per AU reference block.", "/playback")
    if port.port_id != "au-input.1" or port.channels != 1:
        refuse("LIVE_PORT_MISMATCH", "This AU adapter uses input bus 1 with a mono detector.", "/port")
    try:
        # Compare the binary property's data model because its dictionary encoding order can change on readback.
        if not state.data.startswith(b"bplist00") or len(state.data) > AU_MAX_STATE:
            raise ValueError("Expected the saved AU binary property list.")
        saved = plistlib.loads(state.data, fmt=plistlib.FMT_BINARY)
        if not isinstance(saved, dict):
            raise ValueError("Expected the saved AU state dictionary.")
    except (ValueError, plistlib.InvalidFileException) as error:
        refuse("UNSUPPORTED_STATE", str(error), "/channels")
    try:
        options = {"sample_rate": rate} if rate != 48_000 else {}
        with running_instances(probe, sidechain=True, **options) as instances:
            host = instances["copy"]
            layout = host._send("sidechain-layout")
            if (identify_component(layout) != port.plugin_id
                    or layout["buses"] != [{"index": 0, "channels": 1}, {"index": 1, "channels": 1}]
                    or layout["inputSampleRatesHz"] != [rate, rate]
                    or layout["outputs"] != [{"channels": 1, "sampleRateHz": rate}]):
                refuse("LIVE_PORT_MISMATCH", "The loaded AU layout differs from the prepared input.", "/port")
            if not host.restore_state(state.data):
                refuse("STATE_MISMATCH", "The loaded AU rejected the saved state.", "/channels")
            restored = host.capture_state()
            if len(restored) > AU_MAX_STATE or plistlib.loads(restored, fmt=plistlib.FMT_BINARY) != saved:
                refuse("STATE_MISMATCH", "The AU state readback differs from the saved property list.", "/channels")
            layout_after_restore = host._send("sidechain-layout")
            if layout_after_restore != layout:
                refuse("LIVE_PORT_MISMATCH", "Restoring the AU state changed the prepared layout.", "/port")
            gain, = [item["value"] for item in host.snapshot()["parameters"] if item["id"] == AU_LEAD]
            if not isfinite(gain) or not 0 <= gain <= 100:
                refuse("STATE_MISMATCH", "The AU fixture reported an invalid gain after restoration.", "/channels")
            pcm = []
            blocks = []
            for start in range(0, len(program), block_frames):
                dry, key = program[start:start + block_frames], detector[start:start + block_frames]
                arguments = " ".join([str(len(dry)), *(f"{sample:.17g}" for sample in chain(dry, key))])
                rendered = host._send("render-inputs-block", arguments)
                if rendered["status"] != "rendered" or len(rendered["samples"]) != len(dry):
                    refuse("OUTPUT_MISMATCH", "The AU output differs in frame count.", "/playback")
                pcm.extend(rendered["samples"])
                blocks.append(len(dry))
    except SdkError:
        raise
    except (AssertionError, KeyError, OSError, RuntimeError, SubprocessError, TypeError, ValueError,
            plistlib.InvalidFileException) as error:
        refuse("ADAPTER_FAILED", str(error) or "The AU reference adapter did not complete the audition.", "/port")
    level = float32(gain / 100)
    expected = (float32(float32(float32(sample) * level) * float32(1 - min(abs(float32(key)), 1)))
                for sample, key in zip(program, detector, strict=True))
    if any(not isfinite(value) or abs(value - reference) > 1e-7 for value, reference in zip(pcm, expected, strict=True)):
        refuse("OUTPUT_MISMATCH", "The AU output differs from the sample reference.", "/playback")
    if state_output is not None:
        try:
            with state_output.open("xb") as stream:
                stream.write(restored)
        except OSError as error:
            refuse("OUTPUT_IO", str(error), "/output")
    return struct.pack(f"<{len(pcm)}f", *pcm), blocks, {
        "stateRestoredSemantically": True, "stateRestoredExactly": restored == state.data,
        "restoredState": identity(restored), "detectorPort": asdict(port), "programChannels": 1, "sampleRateHz": rate,
        "leadGainPercent": gain,
        "busLayout": layout_after_restore,
        **({"requestedBlockFrames": block_frames} if block_frames != AU_BLOCK else {}),
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("route")
    parser.add_argument("device")
    parser.add_argument("format", choices=("clap", "vst3", "au"))
    parser.add_argument("plugin")
    parser.add_argument("port")
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--rate", type=int, default=48_000)
    parser.add_argument("--program-channels", type=int, default=2)
    parser.add_argument("--detector-channels", type=int, default=1)
    parser.add_argument("--expected-sha256")
    parser.add_argument("--external-preset", nargs=2, metavar=("ASSET_ID", "FILE"),
                        help="Authorize a local preset file and compare it with the selected device's saved state")
    adapters = parser.add_mutually_exclusive_group()
    adapters.add_argument("--clap", nargs=2, type=Path, metavar=("HOST", "MODULE"))
    adapters.add_argument("--vst3", nargs=2, type=Path, metavar=("HOST", "MODULE"))
    adapters.add_argument("--au", nargs=1, type=Path, metavar="HOST")
    parser.add_argument("--block-frames", type=int, help="Set the CLAP or AU reference block size (default: 128 or 512).")
    parser.add_argument("--output-pcm", type=Path)
    parser.add_argument("--output-au-state", type=Path, help="Keep the binary property list read back from the AU.")
    parser.add_argument("--require-vst3-route-readback", action="store_true",
                        help="Require active VST3 bus observation and post-render state readback.")
    args = parser.parse_args()
    if args.external_preset and not args.expected_sha256:
        parser.error("--external-preset requires --expected-sha256.")
    binaries = args.clap or args.vst3 or args.au
    if args.output_pcm is not None and not binaries:
        parser.error("--output-pcm requires --clap, --vst3 or --au.")
    if args.output_au_state is not None and (not args.au or args.output_pcm is None
            or args.output_au_state.resolve() == args.output_pcm.resolve()
            or args.output_au_state.exists() or args.output_pcm.exists()):
        parser.error("--output-au-state requires --au and distinct, new state and PCM output files.")
    if args.block_frames is not None and not (args.clap or args.au):
        parser.error("--block-frames applies to the CLAP and AU reference hosts.")
    if args.require_vst3_route_readback and not args.vst3:
        parser.error("--require-vst3-route-readback requires --vst3.")
    port = OstfpNativeSidechainPort(args.device, args.format, args.plugin, args.port, args.detector_channels)
    try:
        try:
            archive = bounded_file(args.archive, LIMITS.max_archive_bytes)
        except OSError as error:
            refuse("INPUT_IO", str(error), "/archive")
        except ValueError as error:
            refuse("ARCHIVE_LIMIT", str(error), "/archive")
        preset = read_reviewed_preset(archive, args.expected_sha256, args.external_preset)
        report, state, program, detector = prepare(
            archive, args.route, port, args.program_channels, args.rate, args.frames,
            expected_sha256=args.expected_sha256, **reviewed_preset_options(preset),
        )
        if binaries:
            if args.clap:
                block_frames = 128 if args.block_frames is None else args.block_frames
                pcm, blocks, live = audition_clap(report, state, program, detector, port, binaries, block_frames)
            elif args.vst3:
                pcm, blocks, live = audition_vst3(report, state, program, detector, port, binaries,
                                                  require_route_readback=args.require_vst3_route_readback)
            else:
                block_frames = AU_BLOCK if args.block_frames is None else args.block_frames
                pcm, blocks, live = audition_au(report, state, program, detector, port, binaries[0], block_frames,
                                                state_output=args.output_au_state)
            report.update(status="auditioned", output=identity(pcm), blockFrames=blocks, live=live,
                          environment={"os": platform.system(), "release": platform.release(),
                                       "architecture": platform.machine()},
                          binaries={name: host_artifact_identity(path) for name, path in
                                    zip(("host",) if args.au else ("host", "module"), binaries, strict=True)})
            if args.output_pcm is not None:
                try:
                    with args.output_pcm.open("xb") as output:
                        output.write(pcm)
                except OSError as error:
                    refuse("OUTPUT_IO", str(error), "/output")
        status = 0
    except SdkError as error:
        report = {"format": FORMAT, "status": "refused", "routeId": args.route, "deviceId": args.device,
                  "diagnostic": {**asdict(error.diagnostic), "pointer": error.pointer}}
        status = 2
    print(json.dumps(report, indent=2, allow_nan=False))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
