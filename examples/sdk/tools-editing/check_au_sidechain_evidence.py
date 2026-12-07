"""Verify an AU reference capture against its saved project, binding and PCM source crops."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "sdk/python/src"))

from ostf_sdk import OstfpNativeSidechainPort, inspect_edition_ostfp
from native_plugin_state_package import LIMITS, PRODUCTION, read_region_pcm16


FORMAT = "OSTF-AU-Sidechain-Capture-1"
FRAMES = 4


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def float32(value):
    return struct.unpack("<f", struct.pack("<f", value))[0]


def read_capture_inputs(package, connection_id, channel_id, port):
    if port.format != "au" or port.plugin_id != "aufx/ossd/OSTF" or port.channels != 1:
        raise ValueError("Expected the reference AU with a mono detector")
    if package.inspect_native_sidechain_binding(connection_id, port) != "matched":
        raise ValueError("Observed detector does not match the saved connection")
    device, = [slot for slot in package.inspect_production_device_chain(channel_id) if slot.device_id == port.device_id]
    if not device.state_bytes or not device.enabled or device.bypass:
        raise ValueError("The saved reference device requires bound state and an enabled slot")
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    route, = [row for row in production["sidechainConnections"] if row["id"] == connection_id]
    gain = route["gainDb"]
    if (route["tapPoint"] != "preFader" or route["followMute"]
            or type(gain) not in (int, float) or not -120 <= gain <= 24):
        raise ValueError("Expected a pre-fader detector feed with a valid saved gain")

    def read_input(owner):
        channel, = [row for row in production["channels"] if row["id"] == owner]
        if channel["audioChannels"] != 1:
            raise ValueError("Expected a saved mono source channel")
        region, = [row for row in production["audioRegions"] if row["channelId"] == owner]
        samples = read_region_pcm16(package, region, 1, FRAMES)
        return {"channelId": owner, "assetId": region["sourceAssetId"], "sourceStartFrame": region["sourceStartFrame"],
                "frames": FRAMES, "channels": 1, "pcm16le": identity(struct.pack(f"<{FRAMES}h", *samples))}, samples

    program, dry = read_input(channel_id)
    detector, key = read_input(route["sourceChannelId"])
    detector_gain = 10 ** (gain / 20)
    return device, program, detector, tuple(sample / 32768 for sample in dry), tuple(
        float32(sample / 32768 * detector_gain) for sample in key)


def describe_capture(archive, pcm, connection_id, channel_id, port):
    package = inspect_edition_ostfp(archive, LIMITS)
    device, program, detector, dry, key = read_capture_inputs(package, connection_id, channel_id, port)
    # The reference captures the fixture at 50% gain with the accepted detector input.
    expected = tuple(float32(sample * 0.5 * float32(1 - min(abs(detector_sample), 1.0)))
                     for sample, detector_sample in zip(dry, key, strict=True))
    if len(pcm) != FRAMES * 4 or struct.unpack(f"<{FRAMES}f", pcm) != expected:
        raise ValueError("Captured PCM differs from the reference AU output for the saved WAV crops")
    return {"format": FORMAT, "archive": identity(archive), "routeId": connection_id,
            "device": {"channelId": channel_id, "deviceId": port.device_id, "format": port.format,
                       "pluginId": port.plugin_id, "state": identity(device.state_bytes.copy_bytes())},
            "detectorPort": {"id": port.port_id, "channels": port.channels}, "program": program, "detector": detector,
            "capture": {"encoding": "float32le", "sampleRate": 48_000, "channels": 1, "frames": FRAMES, **identity(pcm)}}


def verify_capture(archive, pcm, observation):
    device = observation["device"]
    detector_port = observation["detectorPort"]
    port = OstfpNativeSidechainPort(device["deviceId"], device["format"], device["pluginId"],
                                   detector_port["id"], detector_port["channels"])
    checked = describe_capture(archive, pcm, observation["routeId"], device["channelId"], port)
    if json.dumps(checked, sort_keys=True, allow_nan=False) != json.dumps(observation, sort_keys=True, allow_nan=False):
        raise ValueError("Observation does not match the archive, input crops, state or capture identity")
    return checked


def verify_capture_files(directory):
    return verify_capture((directory / "project.ostfp").read_bytes(), (directory / "capture.f32le").read_bytes(),
                          json.loads((directory / "observation.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    result = verify_capture_files(args.directory)
    print(f"Verified the AU route observation, source crops and {result['capture']['frames']} mono Float32 frames.")
