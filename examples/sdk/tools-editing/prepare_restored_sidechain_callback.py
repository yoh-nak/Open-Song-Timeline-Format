# SPDX-License-Identifier: MIT
"""Stage one second of OSTFP sidechain inputs and render a CLAP reference."""

from argparse import ArgumentParser
from dataclasses import replace
import json
from pathlib import Path
import struct

from native_plugin_state_package import DeviceBinding, build_package
from prepare_native_sidechain_host_inputs import prepare_host_inputs
from receive_ostfp_sidechain import audition_clap, identity, prepare
from test_receive_ostfp_sidechain import PORT, STATE, with_external_preset


RATE = 48000
FRAMES = 48000
SEGMENT = FRAMES // 4


def stage(host, module, output):
    state = replace(STATE, data=struct.pack("<8sHH", b"PDSC\1\0\0\0", 108 * 256, 2 * 64))
    detector = b"".join(struct.pack("<h", value) * SEGMENT for value in (0, 16384, 26624, 0))
    program = b"".join(
        struct.pack("<hh", left, right) * SEGMENT
        for left, right in ((12288, -8192), (-4096, 10000), (12288, 4096), (4200, -12288))
    )
    region = {"playbackMode": "native", "startTick": 0, "durationTicks": 1920,
              "sourceStartFrame": 0, "sourceFrameCount": FRAMES}
    route = {"id": "detector", "sourceChannelId": "key", "targetDeviceId": PORT.device_id,
             "targetPortId": PORT.port_id, "tapPoint": "postFader", "followMute": False,
             "gainDb": 0, "enabled": True}
    archive = with_external_preset(build_package(
        (state,), bindings=(DeviceBinding("program", PORT.device_id),),
        channel_widths={"program": 2}, sidechain=route, sidechain_region=region,
        source_pcm16=detector, program_pcm16=program, program_region={**region, "channelId": "program"},
    ), state.data)
    digest = identity(archive)["sha256"]
    preset_id = "reviewed-preset"
    receipt, files = prepare_host_inputs(
        archive, route["id"], PORT, 2, RATE, FRAMES, expected_sha256=digest,
        external_preset=(preset_id, state.data),
    )
    report, restored, main, key = prepare(
        archive, route["id"], PORT, 2, RATE, FRAMES, expected_sha256=digest,
        external_assets={preset_id: state.data}, preset_asset_id=preset_id,
    )
    reference, _, _ = audition_clap(report, restored, main, key, PORT, (host, module), 256)
    output.mkdir()
    for name, data in {**files, "source.ostfp": archive, "authorized-preset.bin": state.data,
                       "reference.f32le": reference}.items():
        (output / name).write_bytes(data)
    (output / "receipt.json").write_text(
        json.dumps({**receipt, "referencePcm": identity(reference)}, indent=2) + "\n", encoding="utf-8",
    )


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("host", "module", "output"):
        parser.add_argument(name, type=Path)
    stage(**vars(parser.parse_args()))


if __name__ == "__main__":
    main()
