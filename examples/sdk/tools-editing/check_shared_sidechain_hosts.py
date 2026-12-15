"""Reopen a shared OSTFP detector with live VST3 and CLAP reference adapters."""

from argparse import ArgumentParser
from dataclasses import asdict, replace
import json
from math import log10
from pathlib import Path
import platform
import re
import struct
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, OstfpNativeSidechainPort, SdkError, inspect_edition_ostfp, replace_ostfp_sidechain_gain

from check_clap_sidechain_evidence import PROCESSOR, _check_stereo_output, identity, pack_stereo
from check_clap_sidechain_parameter import open_sidechain, read_detector_frames
from check_sidechain_daw_wave import float_wave
from check_vst3_sidechain_binding import probe_inputs
from native_plugin_state_package import DeviceBinding, LIMITS, NativeState, PRODUCTION, build_package, read_bound_states


FRAMES = 512
RATE = 48000
PROGRAMS = {"vst3": (.5,), "clap": (.5, -.25)}
BINDINGS = {kind: DeviceBinding(kind, kind + "-effect", kind + " sidechain fixture") for kind in ("vst3", "clap")}
PORTS = {"vst3": "vst3-input.1", "clap": "clap-port.2"}
MAIN_PORTS = {"vst3": "vst3-input.0", "clap": "clap-port.0"}
ROUTES = {kind: {
    "id": kind + "-key", "sourceChannelId": "shared-key", "targetDeviceId": binding.device_id,
    "targetPortId": PORTS[kind], "tapPoint": "preFader", "followMute": False, "gainDb": 0, "enabled": True,
} for kind, binding in BINDINGS.items()}


def render_vst3(probe, module, state, key, scratch):
    original = scratch / "restore.bin"
    original.write_bytes(state.data)
    signal = scratch / "vst3-input.f32le"
    level, = PROGRAMS["vst3"]
    signal.write_bytes(b"".join(struct.pack("<ff", level, sample) for sample in key))
    class_id, buses, trace = probe_inputs(probe, module, "--fixture", "--class-id", state.plugin_id,
                                         "--state", original, "--sidechain-render", signal)
    if (class_id != state.plugin_id or buses != [(0, "main", 1), (1, "aux", 1)]
            or "VST3 component state applied" not in trace):
        raise AssertionError(trace)
    captured, = re.findall(r"^VST3 sidechain PCM: ([A-Fa-f0-9]+)$", trace, re.MULTILINE)
    pcm = bytes.fromhex(captured)
    gain = struct.unpack_from("<d", state.data, 8)[0]
    expected = [level * gain * (1 - min(abs(sample), 1)) for sample in key]
    if any(abs(sample - value) > 3e-8 for (sample,), value in zip(struct.iter_unpack("<f", pcm), expected, strict=True)):
        raise AssertionError("VST3 detector did not control the expected mono samples.")
    return pcm


def replay(package_bytes, original_states, ports, vst3, clap_command, scratch):
    package = inspect_edition_ostfp(package_bytes, LIMITS)
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    states = read_bound_states(package_bytes, {binding.device_id: binding for binding in BINDINGS.values()})
    reports, captures = {}, {}
    for kind, binding in BINDINGS.items():
        state = states[binding.device_id]
        port = ports[kind]
        if state != original_states[kind]:
            raise AssertionError("The archive changed a plugin state.")
        connection, = package.inspect_production_sidechains(binding.device_id)
        route_id = ROUTES[kind]["id"]
        candidates = (port, replace(port, port_id=MAIN_PORTS[kind]), replace(port, channels=2),
                      replace(port, format="vst3" if kind == "clap" else "clap"))
        outcomes = [package.inspect_native_sidechain_binding(route_id, candidate) for candidate in candidates]
        if outcomes != ["matched", "port-mismatch", "width-mismatch", "device-mismatch"]:
            raise AssertionError(outcomes)
        key = read_detector_frames(package, production, binding, port, FRAMES)
        if kind == "vst3":
            pcm = render_vst3(*vst3, state, key, scratch)
        else:
            with open_sidechain(clap_command) as host:
                if host.detector_port(binding.device_id) != port:
                    raise AssertionError("The CLAP detector port changed between processes.")
                host.restore_state(state)
                program = [PROGRAMS["clap"]] * FRAMES
                frames = [(left, right, sample) for (left, right), sample in zip(program, key, strict=True)]
                pcm = pack_stereo(host.render_blocks([frames[:123], frames[123:]]))
            _check_stereo_output(pcm, program, key, PROCESSOR)
        captures[kind] = pcm
        reports[kind] = {"bindResults": outcomes, "port": asdict(port), "state": state.receipt(),
                         "connectionId": route_id, "sourceChannelId": connection.source_channel_id,
                         "detectorGainDb": connection.gain_db, "targetChannelId": connection.target_channel_id,
                         "detectorFloat32": identity(struct.pack(f"<{FRAMES}f", *key)), "pcm": identity(pcm)}
    if package.original.copy_bytes() != package_bytes:
        raise AssertionError("Reading the source project changed its bytes.")
    return reports, captures


def write_daw_wave_fixture(directory, source, ports, cases):
    package = inspect_edition_ostfp(source, LIMITS)
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    key = read_detector_frames(package, production, BINDINGS["vst3"], ports["vst3"], FRAMES)
    detector = struct.pack(f"<{FRAMES}f", *key)
    if any(device["detectorFloat32"] != identity(detector) for device in cases["original"]["devices"].values()):
        raise ValueError("The WAV inputs would differ from the detector used in the reference captures.")
    files = {"detector.wav": float_wave(detector, 1, RATE)}
    for kind, program in PROGRAMS.items():
        width = len(program)
        dry = struct.pack(f"<{width}f", *program) * FRAMES
        wet = (directory.parent / f"original-{kind}.f32le").read_bytes()
        if cases["original"]["devices"][kind]["pcm"] != identity(wet) or len(wet) != FRAMES * width * 4:
            raise ValueError("The wet reference or its channel layout changed.")
        files[f"{kind}-program.wav"] = float_wave(dry, width, RATE)
        files[f"{kind}-reference.wav"] = float_wave(wet, width, RATE)
    directory.mkdir()
    for name, payload in files.items():
        (directory / name).write_bytes(payload)
    (directory / "fixture.json").write_text(json.dumps({
        "format": "OSTF-Shared-Sidechain-DawWave-1", "sampleRateHz": RATE, "frames": FRAMES,
        "startFrame": 0, "detectorChannels": 1, "sourceArchive": identity(source),
        "devices": cases["original"]["devices"],
        "files": {name: identity(payload) for name, payload in files.items()},
    }, indent=2) + "\n", encoding="utf-8", newline="\n")


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("vst3_host", "vst3_module", "clap_host", "clap_module", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--daw-waves", action="store_true", help="Include shared detector and host WAV inputs and references.")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization.")
    vst3 = tuple(path.resolve(strict=True) for path in (args.vst3_host, args.vst3_module))
    clap = tuple(path.resolve(strict=True) for path in (args.clap_host, args.clap_module))
    clap_command = [*clap, "--sidechain-parameter-session"]
    with TemporaryDirectory() as temporary:
        scratch = Path(temporary)
        plugin_id, buses, _ = probe_inputs(*vst3, "--fixture", "--sidechain-audio")
        if buses != [(0, "main", 1), (1, "aux", 1)]:
            raise AssertionError(buses)
        captured = scratch / "vst3-capture.bin"
        probe_inputs(*vst3, "--class-id", plugin_id, "--capture-state", captured)
        with open_sidechain(clap_command) as host:
            states = {"vst3": NativeState("vst3", plugin_id, captured.read_bytes()), "clap": host.capture_state()}
            ports = {"vst3": OstfpNativeSidechainPort(BINDINGS["vst3"].device_id, "vst3", plugin_id, PORTS["vst3"], 1),
                     "clap": host.detector_port(BINDINGS["clap"].device_id)}
        # The key starts below threshold, then holds and releases across native block boundaries.
        detector = [0] * 41 + [24576] * 163 + [0] * (FRAMES - 204)
        source = build_package(tuple(states.values()), bindings=tuple(BINDINGS.values()),
                               project_id="shared-clap-vst3-detector", title="Shared mono detector",
                               sidechain=ROUTES["clap"], sidechain_peers=(ROUTES["vst3"],),
                               source_pcm16=struct.pack(f"<{FRAMES}h", *detector),
                               sidechain_region={"startTick": 0, "durationTicks": 96, "sourceStartFrame": 0,
                                                  "sourceFrameCount": FRAMES})
        base = inspect_edition_ostfp(source, LIMITS)
        expected = base.original.identify()
        route = ROUTES["vst3"]
        altered = replace_ostfp_sidechain_gain(source, expected, LIMITS, route["id"], route["targetDeviceId"],
                                              20 * log10(0.5)).copy_bytes()
        try:
            replace_ostfp_sidechain_gain(source, expected, LIMITS, route["id"], BINDINGS["clap"].device_id, 0)
        except SdkError as error:
            if error.diagnostic.code != "SDK.INVALID_ARGUMENT":
                raise
        else:
            raise AssertionError("A VST3 route accepted a CLAP device identity.")

        args.output.mkdir()
        rows = {}
        for tag, archive in (("original", source), ("edited", altered), ("restored", source)):
            saved = args.output / f"{tag}.ostfp"
            saved.write_bytes(archive)
            results, captures = replay(saved.read_bytes(), states, ports, vst3, clap_command, scratch)
            rows[tag] = {"archive": identity(archive), "devices": results}
            for kind, pcm in captures.items():
                (args.output / f"{tag}-{kind}.f32le").write_bytes(pcm)
        before, edited, restored = (rows[name]["devices"] for name in ("original", "edited", "restored"))
        if (before["vst3"]["detectorFloat32"] != before["clap"]["detectorFloat32"]
                or before["vst3"]["pcm"] == edited["vst3"]["pcm"] or before["clap"] != edited["clap"]
                or before != restored):
            raise AssertionError("The detector gain edit or restoration had the wrong scope.")
        if args.daw_waves:
            write_daw_wave_fixture(args.output / "daw-waves", source, ports, rows)
        report = {
            "format": "OSTF-Shared-Sidechain-Hosts-1", "frames": FRAMES, "sampleRateHz": RATE, "cases": rows,
            "environment": {"os": platform.system(), "osRelease": platform.release(),
                            "architecture": platform.machine(), "pythonSdkVersion": SDK_VERSION},
            "rejectedWrongTarget": "SDK.INVALID_ARGUMENT",
            "binaries": {f"{kind}{role}": identity(path.read_bytes()) for kind, binaries in (("vst3", vst3), ("clap", clap))
                         for role, path in zip(("Host", "Module"), binaries, strict=True)},
        }
        (args.output / "report.json").write_bytes((json.dumps(report, indent=2) + "\n").encode())
    print("Both native adapters used the shared detector; the saved gain edit changed only VST3.")


if __name__ == "__main__":
    main()
