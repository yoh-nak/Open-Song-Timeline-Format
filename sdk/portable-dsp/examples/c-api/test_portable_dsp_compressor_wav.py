# SPDX-License-Identifier: MIT
import argparse
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import wave

from pcm16_wav import _new_pcm_wav
from portable_dsp_compressor_wav import check_sidechain_curve_wav, inspect_pcm16_or_pcm24_wav, process_compressor_wav
from portable_dsp_wav_identity import replay_sidechain_output, verify_sidechain_wavs, wav_snapshot


THRESHOLD = -12.041199826559248
INPUT = (16384, -8192, 4096, 2048, -24576, 8192, 0, 0)
EXPECTED = (11585, -5793, 3264, 1632, -14189, 4730, 0, 0)


def pcm24_bytes(samples):
    return b"".join(value.to_bytes(3, "little", signed=True) for value in samples)


class CompressorWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "dry.wav"
        self.destination = self.root / "compressed.wav"
        self.script = Path(__file__).with_name("portable_dsp_compressor_wav.py").resolve()

    def write_source(self, values, channels=2, width=2, *, path=None, rate=48000):
        with wave.open(str(path or self.source), "wb") as audio:
            audio.setparams((channels, width, rate, 0, "NONE", "not compressed"))
            raw = struct.pack(f"<{len(values)}h", *values) if width == 2 else bytes(values)
            audio.writeframes(raw)

    def read_output(self, path, values, channels=2):
        with wave.open(str(path), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (channels, 2, 48000, len(values) // channels))
            pcm = audio.readframes(audio.getnframes() + 1)
        self.assertEqual(struct.unpack(f"<{len(values)}h", pcm), values)

    def process(self, **options):
        return process_compressor_wav(library_path, self.source, self.destination, threshold_db=THRESHOLD,
                                      ratio=2, release_frames=3, **options)

    def test_pcm_matches_reference_across_blocks(self):
        self.write_source(INPUT)
        original = self.source.read_bytes()
        for capacity in (1, 2, 4, 10):
            with self.subTest(capacity=capacity):
                self.destination = self.root / f"compressed-{capacity}.wav"
                result = self.process(block_frames=capacity)
                self.assertEqual(result, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 4,
                                          "outputFrames": 4, "tailFrames": 0, "thresholdDb": THRESHOLD,
                                          "ratio": 2.0, "kneeDb": 0.0, "attackFrames": 0,
                                          "releaseFrames": 3, "makeupDb": 0.0})
                self.read_output(self.destination, EXPECTED)
                self.assertEqual(self.source.read_bytes(), original)

    def test_truncated_input_never_publishes_previous_good_blocks(self):
        self.write_source(INPUT)
        original = self.source.read_bytes()[:-1]
        self.source.write_bytes(original)
        with self.assertRaises(ValueError):
            self.process(block_frames=1)
        self.assertEqual(set(self.root.iterdir()), {self.source})
        self.assertEqual(self.source.read_bytes(), original)

    def test_pcm24_release_preserves_sub_pcm16_samples_across_blocks(self):
        values = (4194304, -2097152, 1048576, 128)
        expected = (2965821, -1482910, 835579, 102)
        pcm = pcm24_bytes(values)
        self.write_source(pcm, width=3)
        original = self.source.read_bytes()
        for block_frames in (1, 2, 4):
            with self.subTest(block_frames=block_frames):
                self.destination = self.root / f"compressed-pcm24-{block_frames}.wav"
                result = self.process(block_frames=block_frames)
                self.assertEqual((result["sampleBits"], result["sourceFrames"], result["outputFrames"],
                                  result["tailFrames"]), (24, 2, 2, 0))
                with wave.open(str(self.destination), "rb") as audio:
                    self.assertEqual(audio.getparams()[:4], (2, 3, 48000, 2))
                    self.assertEqual(audio.readframes(2), pcm24_bytes(expected))
        self.assertEqual(self.source.read_bytes(), original)

    @unittest.skipUnless(sys.version_info >= (3, 12), "Python wave needs WAVE_FORMAT_EXTENSIBLE support.")
    def test_pcm24_in_32_writes_packed_compressed_output(self):
        pcm_guid = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 2, 48000, 384000, 8, 32, 22, 24, 3) + pcm_guid
        samples = struct.pack("<4i", 4194304 << 8, -2097152 << 8, 1048576 << 8, 128 << 8)
        chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(samples)) + samples
        self.source.write_bytes(b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks)
        result = self.process(block_frames=1)
        self.assertEqual((result["sampleBits"], result["sourceContainerBits"], result["outputFrames"]), (24, 32, 2))
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (2, 3, 48000, 2))
            self.assertEqual(audio.readframes(2), b"".join(
                value.to_bytes(3, "little", signed=True) for value in (2965821, -1482910, 835579, 102)
            ))

    def test_rejects_wrong_encoding_occupied_target_and_invalid_settings(self):
        self.write_source((128, 255), channels=1, width=1)
        with self.assertRaises(ValueError):
            self.process()
        self.assertFalse(self.destination.exists())
        self.write_source(INPUT)
        self.destination.write_bytes(b"external bytes")
        with self.assertRaises(FileExistsError):
            self.process()
        self.assertEqual(self.destination.read_bytes(), b"external bytes")
        self.destination.unlink()
        with self.assertRaises(ValueError):
            self.process(attack_frames=-1)
        self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_empty_mono_and_pcm16_makeup_saturation(self):
        self.write_source((), channels=1)
        result = self.process()
        self.assertEqual((result["sourceFrames"], result["outputFrames"], result["tailFrames"]), (0, 0, 0))
        self.read_output(self.destination, (), channels=1)
        self.destination.unlink()
        self.write_source((16384, -16384), channels=1)
        process_compressor_wav(library_path, self.source, self.destination, threshold_db=0, ratio=1, makeup_db=12)
        self.read_output(self.destination, (32767, -32768), channels=1)

    def test_cli_descriptor_and_output_agree(self):
        descriptor = json.loads(subprocess.check_output([sys.executable, "-B", self.script, "--describe"], cwd=self.root))
        self.assertEqual(set(self.root.iterdir()), set())
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "internal-detector-compressor"})
        self.assertIn("pcm24", descriptor["audio"]["sampleFormats"])
        self.assertEqual(descriptor["outputSchema"]["properties"]["tailFrames"], {"const": 0})
        self.assertEqual(descriptor["inputSchema"]["properties"]["releaseFrames"]["maximum"], 16777216)
        self.write_source(INPUT)
        args = [sys.executable, "-B", self.script, library_path, self.source, self.destination]
        invalid = subprocess.run([*args, "--threshold-db", "nan", "--ratio", "2"], cwd=self.root, capture_output=True)
        self.assertEqual(invalid.returncode, 1)
        self.assertEqual(invalid.stdout, b"")
        self.assertNotIn(b"Traceback", invalid.stderr)
        self.assertFalse(self.destination.exists())
        output = subprocess.check_output([*args, f"--threshold-db={THRESHOLD}", "--ratio", "2",
                                          "--release-frames", "3", "--block-frames", "1"], cwd=self.root)
        self.assertEqual(set(json.loads(output)), set(descriptor["outputSchema"]["required"]))
        self.read_output(self.destination, EXPECTED)

    def test_sidechain_cli_and_mixed_pcm_widths(self):
        key = self.root / "key.wav"
        self.write_source((16384, -8192) * 3)
        # The negative pulse has amplitude 0.5, 6.02 dB above the threshold.
        self.write_source(pcm24_bytes((0, 0, -4194304, 0, 0, 0)), path=key, width=3)
        original_inputs = self.source.read_bytes(), key.read_bytes()
        descriptor = json.loads(subprocess.check_output([sys.executable, "-B", self.script, "--describe-sidechain"],
                                                        cwd=self.root))
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "compressor-sidechain"})
        self.assertIn("sidechain", descriptor["inputSchema"]["required"])
        output = subprocess.check_output([sys.executable, "-B", self.script, library_path, self.source,
                                          self.destination, f"--threshold-db={THRESHOLD}", "--ratio", "2",
                                          "--sidechain", key, "--block-frames", "1"], cwd=self.root)
        fields = json.loads(output)
        self.assertEqual(set(fields), set(descriptor["outputSchema"]["required"]))
        self.assertEqual((fields["detectorChannels"], fields["detectorSampleBits"], fields["tailFrames"]), (2, 24, 0))
        self.read_output(self.destination, (16384, -8192, 11585, -5793, 16384, -8192))
        self.assertEqual((self.source.read_bytes(), key.read_bytes()), original_inputs)

        self.write_source(pcm24_bytes((4194304, -2097152) * 3), width=3)
        self.write_source((0, -16384, 0), path=key, channels=1)
        outputs = []
        for capacity in (1, 2, 7):
            self.destination = self.root / f"sidechain-pcm24-{capacity}.wav"
            result = self.process(sidechain=key, block_frames=capacity)
            self.assertEqual((result["sampleBits"], result["detectorSampleBits"], result["outputFrames"]), (24, 16, 3))
            outputs.append(self.destination.read_bytes())
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0], outputs[2])
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (2, 3, 48000, 3))
            self.assertEqual(audio.readframes(2), pcm24_bytes((4194304, -2097152, 2965821, -1482910)))

    def test_sidechain_curve_is_partition_invariant_and_discoverable(self):
        key = self.root / "key.wav"
        self.write_source((16384, -8192) * 6)
        self.write_source((-32768,) * 6, channels=1, path=key)
        originals = self.source.read_bytes(), key.read_bytes()
        plan = {"events": [{"frame": 2, "thresholdDb": -24.082399653118497, "ratio": 4},
                           {"frame": 4, "thresholdDb": 0, "ratio": 1}]}
        expected = (8192, -4096) * 2 + (2048, -1024) * 2 + (16384, -8192) * 2
        outputs = []
        for capacity in (1, 2, 3, 9):
            self.destination = self.root / f"curve-{capacity}.wav"
            report = self.process(sidechain=key, curve_plan=plan, block_frames=capacity)
            self.assertEqual(report["eventCount"], 2)
            self.read_output(self.destination, expected)
            outputs.append(self.destination.read_bytes())
        self.assertEqual(len(set(outputs)), 1)
        self.assertEqual((self.source.read_bytes(), key.read_bytes()), originals)

        plan_file = self.root / "curve.json"
        plan_file.write_text(json.dumps(plan), encoding="utf-8")
        destination = self.root / "curve-cli.wav"
        descriptor = json.loads(subprocess.check_output(
            [sys.executable, "-B", self.script, "--describe-sidechain-curve"], cwd=self.root))
        self.assertEqual(descriptor["backend"]["requires"], "compressor-sidechain-curve-planar")
        self.assertIn("curvePlan", descriptor["inputSchema"]["required"])
        report = json.loads(subprocess.check_output(
            [sys.executable, "-B", self.script, library_path, self.source, destination, f"--threshold-db={THRESHOLD}",
             "--ratio", "2", "--sidechain", key, "--curve-plan", plan_file, "--block-frames", "3"], cwd=self.root))
        self.assertEqual(set(report), set(descriptor["outputSchema"]["required"]))
        self.assertEqual(destination.read_bytes(), outputs[0])

    def test_sidechain_curve_preserves_pcm24_and_rejects_unreached_events(self):
        key = self.root / "key.wav"
        self.write_source(pcm24_bytes((4194304, 128) * 3), width=3)
        self.write_source((-32768,) * 3, channels=1, path=key)
        event = {"frame": 1, "thresholdDb": -24.082399653118497, "ratio": 4}
        originals = self.source.read_bytes(), key.read_bytes()
        for events in ([], [event, event], [event | {"frame": True}], [event | {"ratio": 0}], [{"frame": 0}],
                       [event, {"frame": 0, "ratio": 2}],
                       [{"frame": 1, "detectorGainDb": 0}, {"frame": 1, "detectorGainDb": 0}],
                       [{"frame": 0, "thresholdDb": None}], [{"frame": 0, "ratio": None}],
                       [event | {"detectorGainDb": None}], [event | {"detectorGainDb": True}],
                       [event | {"detectorGainDb": 25}],
                       [event, event | {"frame": 3}]):
            with self.subTest(events=events), self.assertRaises(ValueError):
                self.process(sidechain=key, curve_plan={"events": events}, block_frames=1)
            self.assertEqual(set(self.root.iterdir()), {self.source, key})
        with self.assertRaisesRegex(ValueError, "requires a separate sidechain"):
            self.process(curve_plan={"events": [event]})
        self.process(sidechain=key, curve_plan={"events": [event]}, block_frames=2)
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.getparams()[:4], (2, 3, 48000, 3))
            self.assertEqual(audio.readframes(3), pcm24_bytes((2097152, 64, 524288, 16, 524288, 16)))
        self.assertEqual((self.source.read_bytes(), key.read_bytes()), originals)

    def test_detector_gain_curve_replaces_holds_and_resets_gain_across_blocks(self):
        key = self.root / "key.wav"
        self.write_source((16384, -8192) * 5)
        self.write_source(pcm24_bytes((0, -8388608) * 5), width=3, path=key)
        originals = self.source.read_bytes(), key.read_bytes()
        event = {"thresholdDb": THRESHOLD, "ratio": 2}
        plan = {"events": [event | {"frame": 0, "detectorGainDb": -6.020599913279624},
                           event | {"frame": 1, "thresholdDb": -18.06179973983887},
                           event | {"frame": 3, "detectorGainDb": 6.020599913279624},
                           event | {"frame": 4, "detectorGainDb": 0}]}
        expected = (11585, -5793, 8192, -4096, 8192, -4096, 5793, -2896, 8192, -4096)
        for block_frames in (1, 2, 3, 5):
            self.destination = self.root / f"detector-curve-{block_frames}.wav"
            report = process_compressor_wav(library_path, self.source, self.destination, threshold_db=THRESHOLD,
                                            ratio=2, sidechain=key, curve_plan=plan, detector_gain_db=6.020599913279624,
                                            block_frames=block_frames)
            self.assertEqual(report["eventCount"], 4)
            self.assertEqual(report["detectorGainDb"], 6.020599913279624)
            self.read_output(self.destination, expected)
        self.assertEqual((self.source.read_bytes(), key.read_bytes()), originals)

    def test_sparse_sidechain_events_match_explicit_held_controls(self):
        key = self.root / "key.wav"
        self.write_source((16384, -8192) * 5)
        self.write_source(pcm24_bytes((0, -8388608) * 5), width=3, path=key)
        sparse = {"events": [
            {"frame": 0, "detectorGainDb": -6.020599913279624},
            {"frame": 1, "thresholdDb": -18.06179973983887},
            {"frame": 2, "ratio": 4},
            {"frame": 3, "detectorGainDb": 6.020599913279624},
            {"frame": 4, "detectorGainDb": 0, "thresholdDb": THRESHOLD, "ratio": 2},
        ]}
        explicit = {"events": [
            sparse["events"][0] | {"thresholdDb": THRESHOLD, "ratio": 2},
            sparse["events"][1] | {"ratio": 2},
            sparse["events"][2] | {"thresholdDb": -18.06179973983887},
            sparse["events"][3] | {"thresholdDb": -18.06179973983887, "ratio": 4},
            sparse["events"][4],
        ]}
        expected = (11585, -5793, 8192, -4096, 5793, -2896, 2048, -1024, 8192, -4096)
        lanes = sparse["events"][:4] + [{"frame": 4, "ratio": 2}, {"frame": 4, "detectorGainDb": 0},
                                         {"frame": 4, "thresholdDb": THRESHOLD}]
        reversed_lanes = [*lanes[:4], *reversed(lanes[4:])]
        plans = (("explicit", explicit), ("sparse", sparse), ("lanes", {"events": lanes}),
                 ("reversed-lanes", {"events": reversed_lanes}))
        for name, plan in plans:
            for block_frames in (1, 2, 5):
                self.destination = self.root / f"{name}-{block_frames}.wav"
                report = process_compressor_wav(library_path, self.source, self.destination, threshold_db=THRESHOLD,
                                                ratio=2, sidechain=key, curve_plan=plan, block_frames=block_frames)
                self.assertEqual(report["eventCount"], len(plan["events"]))
                self.read_output(self.destination, expected)

    def test_sidechain_refuses_different_clock_truncation_and_existing_output(self):
        key = self.root / "key.wav"
        self.write_source(INPUT)
        self.write_source((0, 0, 0, 0), 1, path=key, rate=44100)
        with self.assertRaisesRegex(ValueError, "same sample rate and frame count"):
            self.process(sidechain=key)
        self.write_source((0, 0, 0), 1, path=key)
        with self.assertRaisesRegex(ValueError, "same sample rate and frame count"):
            self.process(sidechain=key)
        self.write_source((0, 0, -16384, 0), 1, path=key)
        correct = key.read_bytes()
        key.write_bytes(correct[:-1])
        with self.assertRaises(ValueError):
            self.process(sidechain=key, block_frames=1)
        self.assertEqual(set(self.root.iterdir()), {self.source, key})
        key.write_bytes(correct)
        self.destination.write_bytes(b"existing output")
        with self.assertRaises(FileExistsError):
            self.process(sidechain=key)
        self.assertEqual(self.destination.read_bytes(), b"existing output")

    def test_curve_check_cli_needs_no_library_and_writes_no_audio(self):
        key = self.root / "key.wav"
        plan = self.root / "plan.json"
        self.write_source(INPUT)
        self.write_source((-32768,) * 4, 1, path=key)
        curve = {"events": [{"frame": 3, "ratio": 4}, {"frame": 3, "detectorGainDb": -6}]}
        plan.write_text(json.dumps(curve), encoding="utf-8")
        command = [sys.executable, "-B", self.script, "--check-sidechain-curve", self.source, key, plan]
        report = json.loads(subprocess.check_output(command))
        self.assertEqual(report, {"sampleRateHz": 48000, "sourceFrames": 4, "eventCount": 2,
                                  "changeFrameCount": 1, "firstChangeFrame": 3, "lastChangeFrame": 3})
        preview = json.loads(subprocess.check_output([*command, "--include-merged-events"]))
        self.assertEqual(preview, report | {"mergedCurvePlan": {"events": [{"frame": 3, "ratio": 4, "detectorGainDb": -6}]}})
        with_identities = [*command, "--include-input-identities"]
        checked = json.loads(subprocess.check_output(with_identities))
        expected = {}
        for role, path in (("program", self.source), ("detector", key)):
            data = path.read_bytes()
            expected[role] = {"name": path.name, "byteLength": len(data), "sha256": sha256(data).hexdigest()}
        expected["curvePlanSha256"] = sha256(json.dumps(curve, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        self.assertEqual(checked, report | {"inputIdentities": expected})
        plan.write_text(json.dumps(curve, sort_keys=True, indent=2), encoding="utf-8")
        self.assertEqual(json.loads(subprocess.check_output(with_identities)), checked)
        curve["events"][1]["detectorGainDb"] = 0
        plan.write_text(json.dumps(curve), encoding="utf-8")
        changed = json.loads(subprocess.check_output(with_identities))["inputIdentities"]
        self.assertNotEqual(changed["curvePlanSha256"], expected["curvePlanSha256"])
        self.assertEqual(changed["detector"], expected["detector"])
        self.write_source((-16384,) * 4, 1, path=key)
        changed_wav = json.loads(subprocess.check_output(with_identities))["inputIdentities"]
        self.assertNotEqual(changed_wav["detector"]["sha256"], changed["detector"]["sha256"])
        self.assertEqual(changed_wav["curvePlanSha256"], changed["curvePlanSha256"])
        plan.write_text(json.dumps({"events": [{"frame": 4, "ratio": 4}]}), encoding="utf-8")
        rejected = subprocess.run(command, capture_output=True, check=False)
        self.assertEqual(rejected.returncode, 1)
        self.assertIn(b"inside the input WAV", rejected.stderr)
        with self.assertRaisesRegex(ValueError, "inside the input WAV"):
            process_compressor_wav(self.root / "missing.dll", self.source, self.destination, threshold_db=THRESHOLD,
                                   ratio=2, sidechain=key, curve_plan={"events": [{"frame": 4, "ratio": 4}]})
        plan.write_text(json.dumps({"events": [{"frame": 3, "ratio": 4}]}), encoding="utf-8")
        self.write_source((-32768,) * 4, 1, path=key, rate=44100)
        mismatch = subprocess.run(command, capture_output=True, check=False)
        self.assertEqual(mismatch.returncode, 1)
        self.assertIn(b"same sample rate and frame count", mismatch.stderr)
        self.assertEqual(set(self.root.iterdir()), {self.source, key, plan})

    def test_curve_check_rejects_an_input_changed_during_inspection(self):
        key = self.root / "key.wav"
        self.write_source(INPUT)
        self.write_source((-32768,) * 4, 1, path=key)

        def inspect_then_change(path):
            inspected = inspect_pcm16_or_pcm24_wav(path)
            if path == self.source:
                with path.open("ab") as stream:
                    stream.write(b"changed")
            return inspected

        with patch("portable_dsp_compressor_wav.inspect_pcm16_or_pcm24_wav", side_effect=inspect_then_change):
            with self.assertRaisesRegex(RuntimeError, "changed during the sidechain measurement"):
                check_sidechain_curve_wav(self.source, sidechain=key,
                                          curve_plan={"events": [{"frame": 1, "ratio": 2}]},
                                          include_input_identities=True)

    def test_curve_cli_renders_only_the_checked_inputs(self):
        key = self.root / "key.wav"
        self.write_source(INPUT)
        self.write_source((-32768,) * 4, 1, path=key)
        curve = {"events": [{"frame": 1, "ratio": 4}]}
        plan = self.root / "curve.json"
        plan.write_text(json.dumps(curve), encoding="utf-8")
        checker = [sys.executable, "-B", self.script, "--check-sidechain-curve", self.source, key, plan,
                   "--include-input-identities"]
        identities = json.loads(subprocess.check_output(checker))["inputIdentities"]
        identity_path = self.root / "identities.json"
        identity_path.write_text(json.dumps(identities), encoding="utf-8")
        render = [sys.executable, "-B", self.script, library_path, self.source, self.destination,
                  f"--threshold-db={THRESHOLD}", "--ratio", "2", "--sidechain", key, "--curve-plan", plan,
                  "--expected-input-identities", identity_path]
        plan.write_text(json.dumps(curve, sort_keys=True, indent=2), encoding="utf-8")
        subprocess.check_output(render)
        self.assertTrue(self.destination.is_file())
        self.destination.unlink()
        plan.write_text(json.dumps({"events": [{"frame": 1, "ratio": 3}]}), encoding="utf-8")
        stale = subprocess.run(render, capture_output=True)
        self.assertEqual(stale.returncode, 1)
        self.assertIn(b"curve does not match", stale.stderr)
        plan.write_text(json.dumps(curve), encoding="utf-8")
        self.write_source((-16384,) * 4, 1, path=key)
        stale = subprocess.run(render, capture_output=True)
        self.assertEqual(stale.returncode, 1)
        self.assertIn(b"detector WAV does not match", stale.stderr)
        self.assertFalse(self.destination.exists())

    def test_guarded_curve_discards_output_if_detector_changes_before_publication(self):
        key = self.root / "key.wav"
        self.write_source(INPUT)
        self.write_source((-32768,) * 4, 1, path=key)
        curve = {"events": [{"frame": 1, "ratio": 4}]}
        checked = check_sidechain_curve_wav(self.source, sidechain=key, curve_plan=curve,
                                           include_input_identities=True)["inputIdentities"]

        @contextmanager
        def change_detector_after_processing(*args, **kwargs):
            with _new_pcm_wav(*args, **kwargs) as staged:
                yield staged
                with key.open("ab") as stream:
                    stream.write(b"changed")

        with patch("pcm16_wav._new_pcm_wav", change_detector_after_processing):
            with self.assertRaisesRegex(RuntimeError, "changed during the sidechain measurement"):
                self.process(sidechain=key, curve_plan=curve, expected_input_identities=checked)
        self.assertEqual(set(self.root.iterdir()), {self.source, key})

    def assert_saved_replay_rejects_detector_changed_after_verification(self, curve):
        key = self.root / "key.wav"
        self.write_source(INPUT)
        self.write_source((-32768,) * 4, 1, path=key)
        audio = self.process(sidechain=key, curve_plan=curve)
        report = {
            "audioResult": audio,
            "sidechain": {"detector": key.name} | ({"curvePlan": curve} if curve is not None else {}),
            "artifact": {"name": self.destination.name},
            "fileIdentities": {role: wav_snapshot(path)[1] for role, path in
                               (("program", self.source), ("detector", key), ("output", self.destination))},
        }
        identities = verify_sidechain_wavs(report, self.root)
        self.assertEqual(replay_sidechain_output(report, self.root, identities, library_path), identities["output"])
        original_output = self.destination.read_bytes()
        self.write_source((-16384,) * 4, 1, path=key)
        with self.assertRaisesRegex(ValueError, "detector WAV does not match the expected input identity"):
            replay_sidechain_output(report, self.root, identities, library_path)
        self.assertEqual(self.destination.read_bytes(), original_output)

    def test_saved_fixed_replay_rejects_detector_changed_after_verification(self):
        self.assert_saved_replay_rejects_detector_changed_after_verification(None)

    def test_saved_curve_replay_rejects_detector_changed_after_verification(self):
        self.assert_saved_replay_rejects_detector_changed_after_verification({"events": [{"frame": 1, "ratio": 4}]})

    def test_detector_gain_keeps_pcm24_input_and_does_not_clip_before_detection(self):
        key = self.root / "key.wav"
        self.write_source((16384, -8192) * 2)
        self.write_source(pcm24_bytes((-8388608, -8388608)), 1, 3, path=key)
        originals = self.source.read_bytes(), key.read_bytes()
        for bad in (True, float("nan"), 25, -121):
            with self.subTest(gain=bad), self.assertRaisesRegex(ValueError, "Detector gain must be"):
                self.process(sidechain=key, detector_gain_db=bad)
        with self.assertRaisesRegex(ValueError, "requires a separate sidechain"):
            self.process(detector_gain_db=0)
        self.assertEqual(set(self.root.iterdir()), {self.source, key})
        result = self.process(sidechain=key, detector_gain_db=6.020599913279624, block_frames=1)
        self.assertEqual(result["detectorSampleBits"], 24)
        self.assertEqual(result["detectorGainDb"], 6.020599913279624)
        self.read_output(self.destination, (5793, -2896) * 2)
        self.assertEqual((self.source.read_bytes(), key.read_bytes()), originals)

    @unittest.skipUnless(sys.version_info >= (3, 12), "Python wave needs WAVE_FORMAT_EXTENSIBLE support.")
    def test_extensible_detector_and_atomic_rejection_of_bad_padding(self):
        key = self.root / "key.wav"
        self.write_source((16384, -8192) * 2)
        pcm_guid = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 1, 48000, 192000, 4, 32, 22, 24, 4) + pcm_guid
        samples = struct.pack("<2i", 0, -4194304 << 8)
        chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(samples)) + samples
        data = b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks
        key.write_bytes(data)
        result = self.process(sidechain=key, block_frames=1)
        self.assertEqual((result["detectorChannels"], result["detectorSampleBits"], result["detectorContainerBits"]),
                         (1, 24, 32))
        self.read_output(self.destination, (16384, -8192, 11585, -5793))
        self.destination.unlink()
        key.write_bytes(data[:-4] + b"\x01" + data[-3:])
        with self.assertRaisesRegex(ValueError, "padding bits"):
            self.process(sidechain=key, block_frames=1)
        self.assertEqual(set(self.root.iterdir()), {self.source, key})

    def test_sidechain_does_not_fall_back_on_an_older_library(self):
        if legacy_library is None:
            self.skipTest("Pass an ABI 1 library predating external sidechains.")
        key = self.root / "key.wav"
        self.write_source(INPUT)
        self.write_source((0, 0, 0, 0), 1, path=key)
        with self.assertRaisesRegex(RuntimeError, "does not expose interleaved compressor sidechain"):
            process_compressor_wav(legacy_library, self.source, self.destination, threshold_db=THRESHOLD,
                                   ratio=2, sidechain=key)
        with self.assertRaisesRegex(RuntimeError, "does not expose the compressor sidechain curve API"):
            process_compressor_wav(legacy_library, self.source, self.destination, threshold_db=THRESHOLD,
                                   ratio=2, sidechain=key,
                                   curve_plan={"events": [{"frame": 1, "thresholdDb": -24, "ratio": 4}]})
        self.assertFalse(self.destination.exists())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check the standalone compressor WAV paths.")
    parser.add_argument("library", type=Path)
    parser.add_argument("--without-sidechain", type=Path)
    args = parser.parse_args()
    library_path = args.library.resolve(strict=True)
    legacy_library = args.without_sidechain
    unittest.main(argv=[sys.argv[0]])
