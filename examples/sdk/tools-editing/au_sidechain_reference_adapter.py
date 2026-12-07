"""Reopen a saved AU sidechain through the reference probe, as a separate host process."""

import argparse
from base64 import b64encode
import json
from pathlib import Path
import struct

from check_au_sidechain_binding import identify_component, probe_session
from check_au_sidechain_evidence import describe_capture, read_capture_inputs
from native_plugin_state_package import LIMITS, PRODUCTION
from ostf_sdk import OstfpNativeSidechainPort, inspect_edition_ostfp


def reopen(probe, source, output_pcm, output_observation, channel_id, device_id):
    archive = source.read_bytes()
    package = inspect_edition_ostfp(archive, LIMITS)
    device, = [slot for slot in package.inspect_production_device_chain(channel_id) if slot.device_id == device_id]
    if not device.state_bytes:
        raise ValueError("The requested AU device has no saved state")
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    route, = [row for row in production["sidechainConnections"] if row["targetDeviceId"] == device_id]
    restore = f"restore-state copy {b64encode(device.state_bytes.copy_bytes()).decode('ascii')}"
    restored, observed = probe_session([probe], restore, "inputs copy")
    assert restored == {"status": "state-submitted"}
    main, key_bus = observed["buses"]
    assert main == {"index": 0, "channels": 1} and key_bus["index"] == 1
    port = OstfpNativeSidechainPort(device_id, "au", identify_component(observed), f"au-input.{key_bus['index']}", key_bus["channels"])
    _, _, _, program, detector = read_capture_inputs(package, route["id"], channel_id, port)
    samples = " ".join(str(sample / 32768) for sample in (*program, *detector))
    restored, rendering_ports, rendered = probe_session([probe], restore, "inputs copy", f"render-inputs copy {samples}")
    assert restored == {"status": "state-submitted"} and rendering_ports == observed and rendered["status"] == "rendered"
    pcm = struct.pack("<4f", *rendered["samples"])
    observation = describe_capture(archive, pcm, route["id"], channel_id, port)
    with output_pcm.open("xb") as output:
        output.write(pcm)
    with output_observation.open("x", encoding="utf-8") as output:
        json.dump(observation, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("operation", choices=["reopen"])
    parser.add_argument("source", type=Path)
    parser.add_argument("output_pcm", type=Path)
    parser.add_argument("output_observation", type=Path)
    parser.add_argument("channel_id")
    parser.add_argument("device_id")
    args = parser.parse_args()
    reopen(args.probe.resolve(strict=True), args.source, args.output_pcm, args.output_observation, args.channel_id, args.device_id)
