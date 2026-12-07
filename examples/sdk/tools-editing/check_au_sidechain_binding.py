"""Compare a registered AUv3 instance's observed inputs with saved OSTFP routing."""

import argparse
from base64 import b64decode, b64encode
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))

from ostf_sdk import OstfpNativeSidechainPort, inspect_edition_ostfp
from check_au_sidechain_evidence import describe_capture, verify_capture, verify_capture_files
from native_plugin_state_package import PRODUCTION, DeviceBinding, LIMITS, NativeState, build_package, read_bound_states, read_region_pcm16


def probe_session(command, *operations, sidechain=True):
    arguments = [*command, "--sidechain"] if sidechain else command
    result = subprocess.run(arguments, input="\n".join((*operations, "quit", "")), check=True,
                            stdout=subprocess.PIPE, encoding="utf-8", timeout=30)
    ready, *results = map(json.loads, result.stdout.splitlines())
    assert ready == {"status": "ready"} and len(results) == len(operations), results
    return results


def identify_component(observation):
    assert observation["status"] == "input-buses"
    return "/".join(observation[field].to_bytes(4, "big").decode("ascii")
                    for field in ("type", "subtype", "manufacturer"))


def check(command, evidence_directory=None):
    normal, = probe_session(command, "inputs mix", sidechain=False)
    assert identify_component(normal) == "aufx/osgp/OSTF" and normal["buses"] == [{"index": 0, "channels": 1}]
    changed, captured, observed = probe_session(command, "set mix 9007199254740993 75 50", "capture-state mix", "inputs mix")
    assert changed == {"status": "applied", "value": 50} and captured["status"] == "captured"
    plugin_id = identify_component(observed)
    assert plugin_id == "aufx/ossd/OSTF" and observed["buses"] == [{"index": 0, "channels": 1}, {"index": 1, "channels": 1}]
    state = NativeState("au", plugin_id, b64decode(captured["data"], validate=True))
    lead = DeviceBinding("vocal", "vocal-dynamics", "AU auxiliary input fixture")
    peer = DeviceBinding("vocal", "double-dynamics", "AU auxiliary input fixture")
    saved_route = {"id": "voice-key", "sourceChannelId": "key-track", "targetDeviceId": lead.device_id,
                   "targetPortId": "au-input.1", "tapPoint": "preFader", "followMute": False,
                   "gainDb": 0, "enabled": True}
    program_samples = (8192, -8192, 16384, -16384)
    detector_samples = (16384, -32768, 0, 8192)

    with TemporaryDirectory() as temporary:
        for width, expected in ((1, "matched"), (2, "width-mismatch")):
            archive = build_package((state, state), bindings=(lead, peer), project_id="au-sidechain-reference",
                                    channel_widths={lead.channel_id: observed["buses"][0]["channels"]},
                                    sidechain=saved_route, sidechain_source_channels=width,
                                    source_pcm16=struct.pack("<6h", 31744, *detector_samples, 2048),
                                    sidechain_region={"sourceStartFrame": 1, "sourceFrameCount": 4},
                                    program_pcm16=struct.pack("<7h", 4096, 6144, *program_samples, 24576), program_channels=1,
                                    program_region={"channelId": lead.channel_id, "durationTicks": 1,
                                                    "sourceStartFrame": 2, "sourceFrameCount": 4})
            saved = Path(temporary) / f"source-{width}.ostfp"
            saved.write_bytes(archive)
            reopened = saved.read_bytes()
            package = inspect_edition_ostfp(reopened, LIMITS)
            saved_state = read_bound_states(reopened, {lead.device_id: lead})[lead.device_id]
            restore = f"restore-state copy {b64encode(saved_state.data).decode('ascii')}"
            restored, live = probe_session(command, restore, "inputs copy")
            assert restored == {"status": "state-submitted"} and live == observed
            main, detector = live["buses"]
            observed_id = identify_component(live)
            port = OstfpNativeSidechainPort(lead.device_id, "au", observed_id,
                                          f"au-input.{detector['index']}", detector["channels"])
            wrong_port = OstfpNativeSidechainPort(lead.device_id, "au", observed_id,
                                                f"au-input.{main['index']}", main["channels"])
            assert package.inspect_native_sidechain_binding(saved_route["id"], port) == expected
            assert package.inspect_native_sidechain_binding(saved_route["id"], wrong_port) == "port-mismatch"
            subprocess.run(["node", HERE / "check-native-sidechain-binding.mjs", saved, saved_route["id"],
                            lead.device_id, "au", observed_id, port.port_id, wrong_port.port_id, str(port.channels), expected],
                           check=True, timeout=30)
            if expected == "matched":
                production = json.loads(package.read_member(PRODUCTION).copy_bytes())
                route, = [row for row in production["sidechainConnections"] if row["id"] == saved_route["id"]]
                program_region, = [row for row in production["audioRegions"] if row["channelId"] == lead.channel_id]
                key_region, = [row for row in production["audioRegions"] if row["channelId"] == route["sourceChannelId"]]
                program = read_region_pcm16(package, program_region, main["channels"], 4)
                key = read_region_pcm16(package, key_region, port.channels, 4)
                assert program == program_samples and key == detector_samples
                samples = " ".join(str(sample / 32768) for sample in (*program, *key))
                restored, rendering_ports, rendered = probe_session(command, restore, "inputs copy", f"render-inputs copy {samples}")
                assert restored == {"status": "state-submitted"} and rendering_ports == live
                assert rendered == {"status": "rendered", "samples": [0.0625, 0.0, 0.25, -0.1875]}, rendered
                pcm = struct.pack("<4f", *rendered["samples"])
                observation = describe_capture(reopened, pcm, route["id"], lead.channel_id, port)
                assert verify_capture(reopened, pcm, observation) == observation
                changed_crop = {**observation, "detector": {**observation["detector"], "sourceStartFrame": 0}}
                changed_port = {**observation, "detectorPort": {"id": wrong_port.port_id, "channels": wrong_port.channels}}
                changed_state = {**observation, "device": {**observation["device"], "state": {"byteLength": 0, "sha256": "0" * 64}}}
                for samples, report in ((pcm, changed_crop), (pcm, changed_port), (pcm, changed_state), (bytes(len(pcm)), observation)):
                    try:
                        verify_capture(reopened, samples, report)
                    except ValueError:
                        pass
                    else:
                        raise AssertionError("AU capture verifier accepted a changed observation or different audio")
                if evidence_directory is not None:
                    evidence_directory.mkdir()
                    (evidence_directory / "project.ostfp").write_bytes(reopened)
                    (evidence_directory / "capture.f32le").write_bytes(pcm)
                    (evidence_directory / "observation.json").write_text(json.dumps(observation, indent=2) + "\n", encoding="utf-8")
                    assert verify_capture_files(evidence_directory) == observation
    print("Live AU auxiliary input matched the mono source and rejected stereo and main-input bindings in both SDKs.")
    print("AU rendered four expected samples from separately cropped, saved program and detector WAVs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("--evidence-directory", type=Path, help="write the captured project, PCM and observation to a new directory")
    args = parser.parse_args()
    check([args.probe.resolve()], args.evidence_directory)
