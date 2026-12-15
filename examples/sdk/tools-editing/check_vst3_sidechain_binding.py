"""Compare a loaded VST3 auxiliary bus with the saved OSTFP connection."""

import argparse
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from uuid import UUID

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))

from ostf_sdk import OstfpNativeSidechainPort, inspect_edition_ostfp
from native_plugin_state_package import DeviceBinding, LIMITS, NativeState, build_package, read_bound_states


def probe_inputs(probe, module, *options):
    result = subprocess.run([probe, module, *options, "--audio-inputs"], check=True,
                            capture_output=True, encoding="utf-8", timeout=30)
    class_id, = re.findall(r"^Ordinary VST3 class ID: ([A-F0-9]{32})$", result.stdout, re.MULTILINE)
    buses = [(int(index), role, int(channels)) for index, role, channels in
             re.findall(r"^VST3 audio input: (\d+) (main|aux) (\d+)$", result.stdout, re.MULTILINE)]
    return class_id, buses, result.stdout


def windows_tuid_to_class_id(tuid):
    """Convert explicitly identified Windows COM byte order to canonical class ID text."""
    if not re.fullmatch(r"[0-9A-Fa-f]{32}", tuid):
        raise ValueError("The Windows TUID must contain exactly 32 hexadecimal digits.")
    return UUID(bytes_le=bytes.fromhex(tuid)).hex.upper()


def check(probe, module, ordinary, *, windows_tuid=None):
    _, standard_buses, standard_log = probe_inputs(probe, ordinary, "--fixture", "--parameter-audio")
    assert standard_buses == [(0, "main", 1)] and "35% -> 25.5% -> 35%" in standard_log
    plugin_id, buses, audio_log = probe_inputs(probe, module, "--fixture", "--sidechain-audio")
    if windows_tuid is not None and windows_tuid_to_class_id(windows_tuid) != plugin_id:
        raise ValueError("The Windows TUID and the loaded VST3 class identify different devices.")
    assert "VST3 auxiliary input matched four audio samples" in audio_log
    main_bus, aux_bus = buses
    assert main_bus == (0, "main", 1) and aux_bus == (1, "aux", 1)

    lead = DeviceBinding("vocal", "vocal-dynamics", "Auxiliary input fixture")
    peer = DeviceBinding("vocal", "double-dynamics", "Auxiliary input fixture")
    saved_route = {"id": "voice-key", "sourceChannelId": "key-track", "targetDeviceId": lead.device_id,
                   "targetPortId": "vst3-input.1", "tapPoint": "preFader", "followMute": False,
                   "gainDb": 0, "enabled": True}
    with TemporaryDirectory() as temporary:
        path = Path(temporary)
        captured = path / "device-state.bin"
        assert probe_inputs(probe, module, "--class-id", plugin_id, "--capture-state", captured)[:2] == (plugin_id, buses)
        state = NativeState("vst3", plugin_id, captured.read_bytes())
        for width, expected in ((1, "matched"), (2, "width-mismatch")):
            archive = build_package((state, state), bindings=(lead, peer), project_id="vst3-sidechain-reference",
                                    sidechain=saved_route, sidechain_source_channels=width)
            saved = path / f"source-{width}.ostfp"
            saved.write_bytes(archive)
            package = inspect_edition_ostfp(saved.read_bytes(), LIMITS)
            restored = path / "restored-state.bin"
            saved_state = read_bound_states(saved.read_bytes(), {lead.device_id: lead})[lead.device_id]
            restored.write_bytes(saved_state.data)
            observed_id, observed_buses, log = probe_inputs(probe, module, "--class-id", plugin_id, "--state", restored)
            assert "VST3 component state applied" in log and observed_buses == buses and observed_id == plugin_id
            index, _, channels = aux_bus
            port_id = f"vst3-input.{index}"
            port = OstfpNativeSidechainPort(lead.device_id, "vst3", observed_id, port_id, channels)
            assert package.inspect_native_sidechain_binding(saved_route["id"], port) == expected
            wrong_port = OstfpNativeSidechainPort(lead.device_id, "vst3", observed_id, "vst3-input.0", main_bus[2])
            assert package.inspect_native_sidechain_binding(saved_route["id"], wrong_port) == "port-mismatch"
            command = ["node", HERE / "check-native-sidechain-binding.mjs", saved, saved_route["id"], lead.device_id,
                       "vst3", observed_id, port_id, wrong_port.port_id, str(channels), expected]
            subprocess.run(command, check=True, timeout=30)
    print("Live VST3 auxiliary input matched the mono source and rejected stereo and main-bus bindings in both SDKs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("sidechain_fixture", type=Path)
    parser.add_argument("gain_fixture", type=Path)
    parser.add_argument("--windows-tuid", help="Optional raw Windows COM-order TUID reported by a receiving host.")
    args = parser.parse_args()
    try:
        check(args.probe.resolve(), args.sidechain_fixture.resolve(), args.gain_fixture.resolve(),
              windows_tuid=args.windows_tuid)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
