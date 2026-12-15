# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import plistlib
from dataclasses import replace
import struct
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import MagicMock, patch

from native_plugin_state_package import DeviceBinding, NativeState, build_package
from ostf_sdk import OstfpNativeSidechainPort, SdkError
from receive_ostfp_sidechain import (
    AU_LEAD, AU_REFERENCE_PLUGIN, REFERENCE_PLUGIN, VST3_REFERENCE_PLUGIN,
    audition_au, audition_vst3, identity, prepare, vst3_route_layout,
)


PORT = OstfpNativeSidechainPort("effect", "clap", REFERENCE_PLUGIN, "clap-port.2", 1)
STATE = NativeState("clap", REFERENCE_PLUGIN, struct.pack("<8sHH", b"PDSC\1\0\0\0", 102 * 256, 3 * 64))


def fixture(*, enabled=True, bound=True, mode="native", port=PORT, state=STATE):
    route = {"id": "detector", "sourceChannelId": "key", "targetDeviceId": port.device_id, "targetPortId": port.port_id,
             "tapPoint": "postFader", "followMute": False, "gainDb": 0, "enabled": enabled}
    region = {"playbackMode": mode, "startTick": 0, "durationTicks": 1, "sourceStartFrame": 0, "sourceFrameCount": 4}
    return build_package((state,), bindings=(DeviceBinding("program", port.device_id),), channel_widths={"program": 2},
                         sidechain=route, sidechain_region=region, bind_detector_source=bound,
                         source_pcm16=struct.pack("<4h", 8192, -16384, 0, 16384),
                         program_pcm16=struct.pack("<hh", 16384, -8192) * 4,
                         program_region={**region, "channelId": "program"})


class ReceiverTest(unittest.TestCase):
    def test_inputs_come_from_the_archive(self):
        archive = fixture()
        report, state, program, detector = prepare(archive, "detector", PORT, 2, 48000, 4)
        self.assertEqual(report["archive"], identity(archive))
        self.assertEqual(report["binding"], "matched")
        self.assertEqual(state, STATE)
        self.assertEqual(program, (0.5, -0.25) * 4)
        self.assertEqual(detector, (0.25, -0.5, 0.0, 0.5))
        self.assertEqual(report["detector"]["crops"][0]["timelineStartFrame"], 0)
        json.dumps(report, allow_nan=False)

    def test_missing_asset_is_only_silent_when_the_route_is_disabled(self):
        report, _, _, detector = prepare(fixture(enabled=False, bound=False), "detector", PORT, 2, 48000, 4)
        self.assertEqual((report["detector"]["mode"], detector), ("disabled", (0.0,) * 4))
        with self.assertRaises(SdkError) as refused:
            prepare(fixture(bound=False), "detector", PORT, 2, 48000, 4)
        self.assertEqual(refused.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        self.assertEqual(refused.exception.pointer, "/audioRegions")

    def test_preflight_refuses_fit_and_incompatible_port(self):
        with self.assertRaises(SdkError) as unsupported:
            prepare(fixture(mode="fit"), "detector", PORT, 2, 48000, 4)
        self.assertEqual(unsupported.exception.diagnostic.code, "RECEIVER.UNSUPPORTED_REGION")
        with self.assertRaises(SdkError) as wrong:
            prepare(fixture(), "detector", replace(PORT, port_id="clap-port.0"), 2, 48000, 4)
        self.assertEqual(wrong.exception.diagnostic.code, "RECEIVER.PORT_MISMATCH")

    def test_au_and_vst3_bindings_can_be_prepared_without_loading_a_module(self):
        for kind, plugin_id, detector in (
            ("au", "aufx/ossd/OSTF", "au-input.1"),
            ("vst3", "0123456789ABCDEF0123456789ABCDEF", "vst3-input.1"),
        ):
            with self.subTest(kind=kind):
                port = replace(PORT, format=kind, plugin_id=plugin_id, port_id=detector)
                state = NativeState(kind, plugin_id, b"opaque fixture state")
                report, recovered, _, _ = prepare(fixture(port=port, state=state), "detector", port, 2, 48000, 4)
                self.assertEqual((report["binding"], report["status"], recovered), ("matched", "prepared", state))

    def test_vst3_strict_readback_requires_the_active_auxiliary_bus(self):
        port = OstfpNativeSidechainPort("effect", "vst3", VST3_REFERENCE_PLUGIN, "vst3-input.1", 1)
        state = NativeState("vst3", port.plugin_id, struct.pack("<8sd", b"V3GP\1\0\0\0", .5))
        report = {"clock": {"sampleRateHz": 44100}, "program": {"channels": 2}}
        layout = vst3_route_layout(2, port.port_id)
        changed = {**layout, "inputs": [layout["inputs"][0], {**layout["inputs"][1], "channels": 2}]}
        pcm = struct.pack("<ff", .125, -.0625)

        def response(active):
            def probe(*options):
                readback = options[options.index("--capture-state") + 1]
                readback.write_bytes(state.data)
                trace = f"VST3 component state applied\nVST3 sidechain negotiated: 2 1 44100\nVST3 sidechain PCM: {pcm.hex()}\n"
                if active is not None:
                    trace += f"VST3 active sidechain layout: {json.dumps(active)}\nVST3 post-render state process: 123\n"
                return port.plugin_id, [(0, "main", 1), (1, "aux", 1)], trace
            return probe

        args = (report, state, (.5, -.25), (.5,), port, ("probe", "module"))
        with patch("receive_ostfp_sidechain.probe_inputs", side_effect=response(layout)):
            captured, blocks, live = audition_vst3(*args, require_route_readback=True)
            self.assertEqual((captured, blocks, live["activeBusLayout"], live["processId"]), (pcm, [1], layout, 123))
        for active in (changed, None):
            with self.subTest(active=active), patch("receive_ostfp_sidechain.probe_inputs", side_effect=response(active)):
                with self.assertRaises(SdkError) as refused:
                    audition_vst3(*args, require_route_readback=True)
                self.assertEqual(refused.exception.diagnostic.code, "RECEIVER.LIVE_PORT_MISMATCH")

    def test_au_adapter_verifies_layout_and_reads_state_before_rendering(self):
        port = OstfpNativeSidechainPort("effect", "au", AU_REFERENCE_PLUGIN, "au-input.1", 1)
        saved = {"type": 1635083896, "subtype": 1869837156, "manufacturer": 1330861126, "data": b"fixture"}
        state = NativeState("au", port.plugin_id, plistlib.dumps(saved, fmt=plistlib.FMT_BINARY, sort_keys=False))
        returned_state = plistlib.dumps(saved, fmt=plistlib.FMT_BINARY)
        self.assertNotEqual(state.data, returned_state)
        layout = {"status": "input-buses", **{name: saved[name] for name in ("type", "subtype", "manufacturer")},
                  "buses": [{"index": 0, "channels": 1}, {"index": 1, "channels": 1}],
                  "inputSampleRatesHz": [48000, 48000], "outputs": [{"channels": 1, "sampleRateHz": 48000}]}
        report = {"clock": {"sampleRateHz": 48000}, "program": {"channels": 1}}
        program, detector = (0.5,) * 513, (0.25,) * 513
        host = MagicMock()
        host.restore_state.return_value = True
        host.capture_state.return_value = returned_state
        host.snapshot.return_value = {"parameters": [{"id": AU_LEAD, "value": 50}]}
        host._send.side_effect = [layout, layout, {"status": "rendered", "samples": [0.1875] * 512},
                                  {"status": "rendered", "samples": [0.1875]}]
        with TemporaryDirectory() as directory:
            state_output = Path(directory) / "restored-state.plist"
            with patch("receive_ostfp_sidechain.running_instances") as running:
                running.return_value.__enter__.return_value = {"copy": host}
                pcm, blocks, live = audition_au(report, state, program, detector, port, "probe", state_output=state_output)
                running.assert_called_once_with("probe", sidechain=True)
            self.assertEqual(state_output.read_bytes(), returned_state)
        self.assertEqual((pcm, blocks), (struct.pack("<f", 0.1875) * 513, [512, 1]))
        self.assertTrue(live["stateRestoredSemantically"])
        self.assertFalse(live["stateRestoredExactly"])
        self.assertEqual(live["busLayout"], layout)
        self.assertEqual([call[0] for call in host.mock_calls],
                         ["_send", "restore_state", "capture_state", "_send", "snapshot", "_send", "_send"])
        self.assertEqual(host._send.call_args_list[-1].args, ("render-inputs-block", "1 0.5 0.25"))

        layout_44100 = {**layout, "inputSampleRatesHz": [44100, 44100],
                        "outputs": [{"channels": 1, "sampleRateHz": 44100}]}
        report_44100 = {**report, "clock": {"sampleRateHz": 44100}}
        host.reset_mock()
        host._send.side_effect = [layout_44100, layout_44100] + [
            {"status": "rendered", "samples": [0.1875] * frames} for frames in (257, 256)
        ]
        with patch("receive_ostfp_sidechain.running_instances") as running:
            running.return_value.__enter__.return_value = {"copy": host}
            alternative, blocks, live = audition_au(report_44100, state, program, detector, port, "probe", 257)
            running.assert_called_once_with("probe", sidechain=True, sample_rate=44100)
        self.assertEqual((alternative, blocks, live["requestedBlockFrames"]), (pcm, [257, 256], 257))
        with patch("receive_ostfp_sidechain.running_instances") as running:
            with self.assertRaises(SdkError) as oversized:
                audition_au(report_44100, state, program, detector, port, "probe", 513)
            self.assertEqual(oversized.exception.diagnostic.code, "RECEIVER.BLOCK_LIMIT")
            running.assert_not_called()

        for changed, code in (({**layout, "inputSampleRatesHz": [48000, 44100]}, "RECEIVER.LIVE_PORT_MISMATCH"),
                              (layout, "RECEIVER.STATE_MISMATCH")):
            with self.subTest(code=code), patch("receive_ostfp_sidechain.running_instances") as running:
                host.reset_mock()
                host._send.side_effect = [changed]
                host.capture_state.return_value = plistlib.dumps(saved | {"data": b"other"}, fmt=plistlib.FMT_BINARY)
                running.return_value.__enter__.return_value = {"copy": host}
                with self.assertRaises(SdkError) as refused:
                    audition_au(report, state, program, detector, port, "probe")
                self.assertEqual(refused.exception.diagnostic.code, code)
                host._send.assert_called_once_with("sidechain-layout")


if __name__ == "__main__":
    unittest.main()
