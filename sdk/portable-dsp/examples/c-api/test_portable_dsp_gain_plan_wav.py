# SPDX-License-Identifier: MIT
"""Verify that frame gain plans render independently of OSTF."""

from argparse import ArgumentParser
from contextlib import contextmanager
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave
import xml.etree.ElementTree as ET

from portable_dsp_gain_plan_wav import preview_gain_plan_wav, process_gain_plan_wav
from pcm16_wav import PcmClippingError, _new_pcm_wav
from preview_gain_plan import gain_markers, preview_gain_plan


class GainPlanWavTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "source.wav"
        self.output = self.root / "output.wav"
        self.plan = {
            "sampleRateHz": 48000, "channels": 2, "frames": 10, "initialGain": 0.25,
            "events": [{"frame": 2, "linearGain": 0.5, "rampFrames": 0},
                       {"frame": 3, "linearGain": 1, "rampFrames": 4},
                       {"frame": 7, "linearGain": 0.25, "rampFrames": 0}],
        }

    def write_wav(self, width):
        scale = 1 << (width * 8 - 1)
        frame = b"".join(value.to_bytes(width, "little", signed=True) for value in (scale // 2, -scale // 4))
        with wave.open(str(self.source), "wb") as output:
            output.setparams((2, width, 48000, 10, "NONE", "not compressed"))
            output.writeframes(frame * 10)

    def test_steps_and_ramps_are_independent_of_pcm_depth_and_block_size(self):
        gains = (0.25, 0.25, 0.5, 0.625, 0.75, 0.875, 1, 0.25, 0.25, 0.25)
        for width in (2, 3):
            self.write_wav(width)
            original = self.source.read_bytes()
            scale = 1 << (width * 8 - 1)
            expected = b"".join(int(gain * amplitude).to_bytes(width, "little", signed=True)
                                for gain in gains for amplitude in (scale // 2, -scale // 4))
            for block_frames in (1, 3, 10):
                with self.subTest(width=width, block_frames=block_frames):
                    output = self.root / f"gain-{width}-{block_frames}.wav"
                    report = process_gain_plan_wav(library_path, self.source, output, plan=self.plan,
                                                   block_frames=block_frames)
                    self.assertEqual((report["eventCount"], report["tailFrames"], report["outputFrames"]), (3, 0, 10))
                    with wave.open(str(output), "rb") as audio:
                        self.assertEqual(audio.getparams()[:4], (2, width, 48000, 10))
                        self.assertEqual(audio.readframes(10), expected)
            self.assertEqual(self.source.read_bytes(), original)

    def test_incompatible_plan_or_incomplete_ramp_leaves_no_output(self):
        self.write_wav(2)
        for overrides, diagnostic in (
            ({"frames": 9}, "frame count"),
            ({"sampleRateHz": 44100}, "sample rate or channel count"),
            ({"channels": 1}, "sample rate or channel count"),
            ({"initialGain": float("nan")}, "finite Float32"),
            ({"events": [{"frame": 8, "linearGain": 0.5, "rampFrames": 3}]}, "finish inside"),
            ({"events": [{"frame": 10, "linearGain": 0.5, "rampFrames": 0}]}, "finish inside"),
            ({"events": [self.plan["events"][0]] * 2}, "strictly increasing"),
        ):
            with self.subTest(overrides=overrides):
                with self.assertRaisesRegex(ValueError, diagnostic):
                    process_gain_plan_wav(library_path, self.source, self.output, plan=self.plan | overrides)
                self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_preview_reports_quantized_levels_without_publishing_a_wav(self):
        plan = {"initialGain": 6, "events": [{"frame": 3, "linearGain": 0, "rampFrames": 1}]}
        for width in (2, 3):
            with self.subTest(width=width):
                self.write_wav(width)
                original = self.source.read_bytes()
                measured = preview_gain_plan_wav(library_path, self.source, plan=plan, block_frames=3,
                                                 frames_per_window=4, include_clipping=True)
                self.assertEqual(set(self.root.iterdir()), {self.source})
                self.assertEqual(self.source.read_bytes(), original)
                process_gain_plan_wav(library_path, self.source, self.output, plan=plan, block_frames=7)
                scale = 1 << (width * 8 - 1)
                with wave.open(str(self.output), "rb") as wav:
                    raw = wav.readframes(10)
                self.assertEqual([(row["startFrame"], row["frames"]) for row in measured["windows"]],
                                 [(0, 4), (4, 4), (8, 2)])
                for channel in range(2):
                    samples = [int.from_bytes(raw[offset:offset + width], "little", signed=True)
                               for offset in range(channel * width, len(raw), 2 * width)]
                    self.assertEqual(measured["afterPeakLinear"][channel], max(map(abs, samples)) / scale)
                    self.assertEqual(measured["afterRmsLinear"][channel],
                                     math.sqrt(sum(value ** 2 for value in samples) / 10) / scale)
                    for row in measured["windows"]:
                        start, count = row["startFrame"], row["frames"]
                        values = samples[start:start + count]
                        self.assertEqual(row["afterPeakLinear"][channel], max(map(abs, values)) / scale)
                        self.assertEqual(row["afterRmsLinear"][channel],
                                         math.sqrt(sum(value ** 2 for value in values) / count) / scale)
                self.assertEqual(measured["afterPeakLinear"], [(scale - 1) / scale, 1.0])
                self.assertEqual(measured["clippedSamples"], [3, 3])
                self.assertEqual([row["clippedSamples"] for row in measured["windows"]], [[3, 3], [0, 0], [0, 0]])
                self.output.unlink()
                with wave.open(str(self.source), "wb") as wav:
                    wav.setparams((2, width, 48000, 0, "NONE", "not compressed"))
                    wav.writeframes((scale - 1).to_bytes(width, "little", signed=True) +
                                    (-scale).to_bytes(width, "little", signed=True))
                full_scale = preview_gain_plan_wav(library_path, self.source, include_clipping=True,
                                                   plan={"initialGain": 1, "events": []})
                self.assertEqual(full_scale["afterPeakLinear"], [(scale - 1) / scale, 1.0])
                self.assertEqual(full_scale["clippedSamples"], [0, 0])
                process_gain_plan_wav(library_path, self.source, self.output, reject_clipping=True,
                                      plan={"initialGain": 1, "events": []})
                self.assertEqual(self.output.read_bytes(), self.source.read_bytes())
                self.output.unlink()

                self.write_wav(width)
                original = self.source.read_bytes()
                late_clip = {"initialGain": 1, "events": [{"frame": 7, "linearGain": 6, "rampFrames": 0}]}
                with self.assertRaisesRegex(PcmClippingError, "PCM sample range"):
                    process_gain_plan_wav(library_path, self.source, self.output, plan=late_clip,
                                          block_frames=3, reject_clipping=True)
                self.assertEqual(set(self.root.iterdir()), {self.source})
                self.assertEqual(self.source.read_bytes(), original)

        with wave.open(str(self.source), "wb") as wav:
            wav.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            wav.writeframes(b"\x00\x00" * 257)
        with self.assertRaisesRegex(ValueError, "at most 256 windows"):
            preview_gain_plan_wav(library_path, self.source, plan=plan, frames_per_window=1)
        self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_cli_can_apply_constant_gain_and_keeps_an_existing_output(self):
        self.write_wav(2)
        plan = self.root / "gain.json"
        plan.write_text(json.dumps({"initialGain": 1, "events": []}))
        script = Path(__file__).with_name("portable_dsp_gain_plan_wav.py")
        command = [sys.executable, script, library_path, self.source, self.output, "--gain-plan", plan]
        report = json.loads(subprocess.check_output(command))
        self.assertEqual(report["eventCount"], 0)
        self.assertEqual(self.output.read_bytes(), self.source.read_bytes())
        refused = subprocess.run(command, capture_output=True)
        self.assertEqual(refused.returncode, 1)
        self.assertIn(b"Destination already exists", refused.stderr)
        self.assertEqual(self.output.read_bytes(), self.source.read_bytes())

    def test_preview_range_preserves_ramps_started_before_it(self):
        self.write_wav(3)
        process_gain_plan_wav(library_path, self.source, self.output, plan=self.plan, block_frames=7)
        with wave.open(str(self.output), "rb") as wav:
            wav.setpos(4)
            raw = wav.readframes(3)
        actual = [int.from_bytes(raw[offset:offset + 3], "little", signed=True)
                  for offset in range(0, len(raw), 3)]
        for block_frames in (1, 3, 10):
            with self.subTest(block_frames=block_frames):
                measured = preview_gain_plan_wav(library_path, self.source, plan=self.plan, block_frames=block_frames,
                                                 start_frame=4, frame_count=3, frames_per_window=2)
                self.assertEqual((measured["sourceFrames"], measured["startFrame"], measured["frameCount"]), (10, 4, 3))
                self.assertEqual([(row["startFrame"], row["frames"]) for row in measured["windows"]], [(4, 2), (6, 1)])
                for channel in range(2):
                    samples = actual[channel::2]
                    self.assertEqual(measured["afterPeakLinear"][channel], max(map(abs, samples)) / 2**23)
                    self.assertEqual(measured["afterRmsLinear"][channel],
                                     math.sqrt(sum(value ** 2 for value in samples) / 3) / 2**23)
                excerpt = self.root / f"excerpt-{block_frames}.wav"
                rendered = process_gain_plan_wav(library_path, self.source, excerpt, plan=self.plan,
                                                  start_frame=4, frame_count=3, block_frames=block_frames)
                self.assertEqual((rendered["sourceFrames"], rendered["outputFrames"], rendered["startFrame"],
                                  rendered["frameCount"]), (10, 3, 4, 3))
                with wave.open(str(excerpt), "rb") as wav:
                    self.assertEqual(wav.getnframes(), 3)
                    self.assertEqual(wav.readframes(4), raw)
        with self.assertRaisesRegex(ValueError, "range must be inside"):
            preview_gain_plan_wav(library_path, self.source, plan=self.plan, start_frame=9, frame_count=2)
        invalid = self.root / "invalid.wav"
        with self.assertRaisesRegex(ValueError, "range must be inside"):
            process_gain_plan_wav(library_path, self.source, invalid, plan=self.plan, start_frame=9, frame_count=2)
        self.assertFalse(invalid.exists())
        original = self.source.read_bytes()
        clipped_prefix = {"initialGain": 6, "events": [{"frame": 2, "linearGain": 1, "rampFrames": 0}]}
        process_gain_plan_wav(library_path, self.source, self.root / "clean-selection.wav", plan=clipped_prefix,
                              start_frame=2, frame_count=1, reject_clipping=True)
        self.assertEqual(self.source.read_bytes(), original)
        self.source.write_bytes(original[:-3])
        with self.assertRaisesRegex(ValueError, "ends before its declared frame count"):
            process_gain_plan_wav(library_path, self.source, invalid, plan=self.plan, start_frame=4, frame_count=3)
        self.assertFalse(invalid.exists())

    def test_checked_render_rejects_input_changed_before_publication(self):
        self.write_wav(2)
        checked = preview_gain_plan_wav(library_path, self.source, plan=self.plan, include_input_identities=True,
                                        start_frame=4, frame_count=3)["inputIdentities"]

        @contextmanager
        def change_source(*args, **kwargs):
            with _new_pcm_wav(*args, **kwargs) as staged:
                yield staged
                with self.source.open("ab") as stream:
                    stream.write(b"changed")

        with patch("pcm16_wav._new_pcm_wav", change_source):
            with self.assertRaisesRegex(RuntimeError, "changed during the gain render"):
                process_gain_plan_wav(library_path, self.source, self.output, plan=self.plan, start_frame=4,
                                      frame_count=3, expected_input_identities=checked)
        self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_measured_preview_matches_the_gain_steps_and_ramp(self):
        if inspector_path is None:
            self.skipTest("The optional native WAV inspector is required.")
        self.write_wav(2)
        original = self.source.read_bytes()
        first, second = self.root / "first.svg", self.root / "second.svg"
        for destination, block_frames in ((first, 1), (second, 3)):
            preview_gain_plan(library_path, inspector_path, self.source, destination,
                              plan=self.plan, block_frames=block_frames, window_frames=1)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        self.assertEqual(self.source.read_bytes(), original)
        plot = ET.parse(first)
        ns = {"s": "http://www.w3.org/2000/svg"}
        marked = plot.findall(".//s:g[@data-markers='after']/s:line", ns)
        self.assertEqual([int(line.attrib["data-frame"]) for line in marked], [0, 2, 3, 6, 7])
        self.assertEqual([line.findtext("s:title", namespaces=ns) for line in marked],
                         ["Gain 0.25 · frame 0", "Gain 0.5 · frame 2", "Ramp toward 1 · frame 3",
                          "Gain 1 reached · frame 6", "Gain 0.25 · frame 7"])
        for side, gains in (("before", [1] * 10), ("after", [0.25, 0.25, 0.5, 0.625, 0.75, 0.875, 1, 0.25, 0.25, 0.25])):
            for channel, input_level in ((1, 0.5), (2, 0.25)):
                group = plot.find(f".//s:g[@data-series='{side}'][@data-channel='{channel}']", ns)
                for peak, rms, gain in zip(group.findall("s:rect", ns), group.findall("s:line", ns), gains, strict=True):
                    height = float(peak.attrib["height"])
                    baseline = float(peak.attrib["y"]) + height
                    self.assertAlmostEqual(height, input_level * gain * 56)
                    self.assertAlmostEqual(baseline - float(rms.attrib["y1"]), height)

    def test_interrupted_ramp_does_not_mark_an_unreached_target(self):
        self.assertEqual(gain_markers({"initialGain": 0.25, "events": [
            {"frame": 0, "linearGain": 1, "rampFrames": 8},
            {"frame": 4, "linearGain": 0.5, "rampFrames": 1},
        ]}, 10), [{"frame": 0, "label": "Ramp toward 1"}, {"frame": 4, "label": "Gain 0.5"}])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--inspector", type=Path)
    args = parser.parse_args()
    library_path = args.library.resolve(strict=True)
    inspector_path = args.inspector.resolve(strict=True) if args.inspector else None
    unittest.main(argv=[sys.argv[0]])
