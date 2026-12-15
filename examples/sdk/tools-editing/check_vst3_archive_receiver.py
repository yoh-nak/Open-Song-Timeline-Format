# SPDX-License-Identifier: MIT
"""Exercise archive-first VST3 playback using authored PCM and a live reference module."""

from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path
import struct
import subprocess
import sys

from check_shared_sidechain_hosts import BINDINGS, ROUTES
from check_vst3_sidechain_binding import probe_inputs
from native_plugin_state_package import LIMITS, NativeState, build_package
from ostf_sdk import OstfpNativeSidechainPort, inspect_edition_ostfp, replace_ostfp_sidechain_gain
from receive_ostfp_sidechain import VST3_REFERENCE_PLUGIN, audition_vst3, identity, prepare


FRAMES = 720
CHANNEL_GAIN_DB = -6.020599913279624


def author(state, width, rate):
    # Program starts at a fractional frame and ends before the audition ends.
    stereo = ((12288, -4096), (-8192, 16384), (24576, 2048), (4096, -12288))
    pattern = (sample for frame in stereo * 120 for sample in frame[:width])
    program = struct.pack(f"<{480 * width}h", *pattern)
    detector = struct.pack("<480h", *((0, 24576, -8192, 16384) * 120))
    return build_package((state,), bindings=(BINDINGS["vst3"],), channel_widths={"vst3": width},
                         sidechain=ROUTES["vst3"], sample_rate=rate, source_pcm16=detector,
                         sidechain_region={"playbackMode": "native", "durationTicks": 32,
                                           "sourceStartFrame": 0, "sourceFrameCount": 480},
                         program_pcm16=program, program_channels=width,
                         program_region={"channelId": "vst3", "playbackMode": "native", "startTick": 7,
                                         "durationTicks": 32, "sourceStartFrame": 0, "sourceFrameCount": 480})


def compare_routing_controls(archive, receipt, baseline, binaries):
    port = OstfpNativeSidechainPort(**receipt["port"])
    clock = receipt["clock"]
    source, state, program, detector = prepare(archive, receipt["connection"]["id"], port, 2,
                                               clock["sampleRateHz"], clock["frames"])
    stereo = tuple(zip(program[::2], program[1::2], strict=True))
    swapped = tuple(sample for left, right in stereo for sample in (right, left))
    results = {}
    for name, main, key in (("program-channels-swapped", swapped, detector),
                            ("detector-disconnected", program, (0.0,) * len(detector)),
                            ("detector-one-frame-late", program, (0.0, *detector[:-1]))):
        pcm, _, live = audition_vst3(source, state, main, key, port, binaries, require_route_readback=True)
        mismatch = next((index for index, ((actual,), (expected,)) in
                         enumerate(zip(struct.iter_unpack("<f", pcm), struct.iter_unpack("<f", baseline), strict=True))
                         if abs(actual - expected) > 1e-7), None)
        if mismatch is None:
            raise ValueError(f"The VST3 output cannot distinguish the {name} routing control.")
        results[name] = {"firstDifferingFrame": mismatch // 2, "channel": mismatch % 2 + 1,
                         "processId": live["processId"], "pcm": identity(pcm)}
    return results


def check(probe, module, output, *, reopen=False):
    output.mkdir()
    state_path = output / "saved-state.bin"
    plugin_id, buses, _ = probe_inputs(probe, module, "--class-id", VST3_REFERENCE_PLUGIN, "--capture-state", state_path)
    if plugin_id != VST3_REFERENCE_PLUGIN or buses != [(0, "main", 1), (1, "aux", 1)]:
        raise ValueError("The loaded VST3 module does not expose the reference fixture layout.")
    state = NativeState("vst3", plugin_id, state_path.read_bytes())
    receiver = Path(__file__).with_name("receive_ostfp_sidechain.py")
    results = []
    cases = []
    for width, rate in ((1, 48000), (2, 44100)):
        archive = author(state, width, rate)
        package = inspect_edition_ostfp(archive, LIMITS)
        edited = replace_ostfp_sidechain_gain(archive, package.original.identify(), LIMITS, "vst3-key", "vst3-effect",
                                              CHANNEL_GAIN_DB).copy_bytes()
        receipts = []
        for phase, source in (("original", archive), ("edited", edited)):
            folder = output / f"{width}ch-{rate}-{phase}"
            folder.mkdir()
            cases.append(folder.name)
            archive_path, capture_path = folder / "project.ostfp", folder / "output.f32le"
            archive_path.write_bytes(source)
            command = [sys.executable, "-B", str(receiver), str(archive_path), "vst3-key", "vst3-effect",
                       "vst3", plugin_id, "vst3-input.1", "--frames", str(FRAMES), "--rate", str(rate),
                       "--program-channels", str(width), "--expected-sha256", identity(source)["sha256"],
                       "--vst3", str(probe), str(module)]
            if reopen:
                command.append("--require-vst3-route-readback")
            run = subprocess.run([*command, "--output-pcm", str(capture_path)],
                                 capture_output=True, check=True, timeout=30)
            receipt = json.loads(run.stdout)
            pcm = capture_path.read_bytes()
            expected_start = str(Fraction(7 * rate * 60, 128 * 960))
            if (receipt["archive"] != identity(source) or archive_path.read_bytes() != source
                    or receipt["program"]["crops"][0]["exactStartFrame"] != expected_start
                    or receipt["output"] != identity(pcm) or len(pcm) != FRAMES * width * 4
                    or len(set(struct.iter_unpack("<f", pcm))) < 4 or not receipt["live"]["stateRestoredExactly"]):
                raise ValueError("The VST3 audition did not preserve the source clock, state or PCM.")
            receipts.append(receipt)
            (folder / "receipt.json").write_bytes(run.stdout)
            if reopen:
                reopened = subprocess.run([*command, "--output-pcm", str(folder / "reopened.f32le")],
                                          capture_output=True, check=True, timeout=30)
                (folder / "reopened.json").write_bytes(reopened.stdout)
                if width == 2 and phase == "original":
                    controls = compare_routing_controls(source, receipt, pcm, (probe, module))
                    (output / "routing-controls.json").write_text(json.dumps(controls, indent=2) + "\n", encoding="utf-8")
        original, edited_capture = receipts
        if (original["program"] != edited_capture["program"] or original["nativeState"] != edited_capture["nativeState"]
                or original["detector"]["float32le"] == edited_capture["detector"]["float32le"]
                or original["output"] == edited_capture["output"]):
            raise ValueError("The detector gain edit did not stay scoped to the detector and its output.")
        results.append({"programChannels": width, "sampleRateHz": rate, "cases": receipts})
    (output / "report.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    if reopen:
        (output / "cases.json").write_text(json.dumps({"format": "OSTF-Direct-Sidechain-Auditions-1",
                                                       "cases": cases}) + "\n", encoding="utf-8")
        replay = Path(__file__).resolve().parents[1] / "replay-direct-sidechain-auditions.py"
        with (output / "replay.json").open("wb") as stream:
            subprocess.run([sys.executable, "-B", replay, output, "--require-vst3-reopen"],
                           stdout=stream, check=True, timeout=30)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("module", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--reopen", action="store_true", help="Reopen each OSTFP in a fresh host and verify active routing.")
    args = parser.parse_args()
    check(args.probe, args.module, args.output, reopen=args.reopen)
