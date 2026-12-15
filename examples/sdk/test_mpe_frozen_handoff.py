# SPDX-License-Identifier: MIT
from importlib import import_module
from io import BytesIO
from pathlib import Path
import struct
import unittest
import wave
from zipfile import ZipFile


handoff = import_module("check-mpe-frozen-handoff")
transfer = import_module("check-instrument-preset-transfer")
planner = import_module("check-mpe-adoption")
PLUGIN = "org.ostf.portable-dsp.sine-mpe-reference"


class MpeFreezeHandoffTests(unittest.TestCase):
    def setUp(self):
        source = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
        audition = planner.fixture_score(source, {})
        self.score = handoff.linear_audition_score(audition)
        state = bytes.fromhex("50445350010000000000003f")
        self.live = transfer.package(self.score, state, PLUGIN)
        self.changed_state = transfer.package(self.score, state[:-1] + b"\x3e", PLUGIN)
        self.changed_score = transfer.package(self.score + b"\n", state, PLUGIN)
        self.wav = self.render(handoff.FRAMES)
        self.frozen = handoff.stage(self.live, self.wav)

    @staticmethod
    def render(frames):
        stream = BytesIO()
        with wave.open(stream, "wb") as writer:
            writer.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            writer.writeframes(b"\x00" * (frames * 4))
        return stream.getvalue()

    def test_receive_returns_exact_wav_and_keeps_native_state_member(self):
        self.assertEqual(handoff.receive(self.live, self.frozen, handoff.digest(self.frozen)), self.wav)
        with ZipFile(BytesIO(self.live)) as live, ZipFile(BytesIO(self.frozen)) as frozen:
            self.assertEqual(live.read("score.ostf"), frozen.read("score.ostf"))
            self.assertEqual(live.read(transfer.STATE_PATH), frozen.read(transfer.STATE_PATH))

    def test_receive_window_preserves_pcm_and_half_open_source_coordinates(self):
        start, end = 3120, 6144
        samples = b"".join(struct.pack("<hh", i, -i) for i in range(handoff.FRAMES))
        stream = BytesIO()
        with wave.open(stream, "wb") as writer:
            writer.setparams((2, 2, 48000, handoff.FRAMES, "NONE", "not compressed"))
            writer.writeframes(samples)
        source = stream.getvalue()
        frozen = handoff.stage(self.live, source)
        crop, receipt = handoff.receive_window(self.live, frozen, handoff.digest(frozen), start, end)
        with wave.open(BytesIO(crop), "rb") as reader:
            self.assertEqual(reader.getparams()[:4], (2, 2, 48000, end - start))
            self.assertEqual(reader.readframes(end - start + 1), samples[start * 4:end * 4])
        self.assertEqual(receipt["sourceStartFrame"], start)
        self.assertEqual(receipt["sourceEndFrameExclusive"], end)
        self.assertEqual(receipt["sourceWaveSha256"], handoff.digest(source))
        self.assertEqual(receipt["pcmSha256"], handoff.digest(samples[start * 4:end * 4]))

    def test_receive_window_refuses_invalid_bounds_and_stale_source(self):
        frozen_hash = handoff.digest(self.frozen)
        for interval in ((0, handoff.FRAMES + 1), (3, 3), (-1, 10)):
            with self.subTest(interval=interval), self.assertRaisesRegex(ValueError, "half-open"):
                handoff.receive_window(self.live, self.frozen, frozen_hash, *interval)
        with self.assertRaisesRegex(handoff.SdkError, "inputs differ"):
            handoff.receive_window(self.changed_state, self.frozen, frozen_hash, 3120, 6144)

    def test_compare_window_keeps_placement_and_cross_depth_fidelity_separate(self):
        def packed_wave(width, values):
            stream = BytesIO()
            with wave.open(stream, "wb") as writer:
                writer.setparams((2, width, 48000, 0, "NONE", "not compressed"))
                writer.writeframes(b"".join(value.to_bytes(width, "little", signed=True) for value in values))
            return stream.getvalue()

        window = packed_wave(3, [2560, -2560, 5120, -5120])
        exact = packed_wave(2, [0, 0, 10, -10, 20, -20, 0, 0])
        report = handoff.compare_window_render(window, exact, placement=1, max_error_lsb=0)
        self.assertEqual(report["status"], "matched")
        self.assertTrue(report["exactNormalizedPcm"])
        quantized = packed_wave(2, [0, 0, 11, -10, 20, -20, 0, 0])
        report = handoff.compare_window_render(window, quantized, placement=1, max_error_lsb=1)
        self.assertEqual(report["status"], "matched")
        self.assertFalse(report["exactNormalizedPcm"])
        self.assertEqual(report["peakErrorCaptureLsb"], 1)
        self.assertEqual(handoff.compare_window_render(window, quantized, 1, 0)["status"], "refused")
        shifted = handoff.compare_window_render(window, exact, placement=2, max_error_lsb=100)
        self.assertEqual(shifted["status"], "refused")
        self.assertEqual(shifted["firstAudioBeforeFrame"], 1)
        with self.assertRaisesRegex(ValueError, "does not cover"):
            handoff.compare_window_render(window, exact, placement=3, max_error_lsb=0)
        repeated = packed_wave(2, [0, 0, 10, -10, 20, -20, 20, -10, 20, -20])
        report = handoff.compare_window_render(window, repeated, 1, 0, repeat_count=2)
        self.assertEqual(report["placementFrameRange"], [1, 5])
        self.assertEqual(report["passes"], [
            {"pass": 1, "startFrame": 1, "peakErrorCaptureLsb": 0},
            {"pass": 2, "startFrame": 3, "peakErrorCaptureLsb": 10},
        ])
        self.assertEqual(report["diagnostics"][0]["passNumber"], 2)
        with self.assertRaisesRegex(ValueError, "adjacent repetitions"):
            handoff.compare_window_render(window, repeated, 1, 0, repeat_count=0)

    def test_float32_capture_reports_normalized_error_and_refuses_bad_samples(self):
        capture = struct.pack("<ffff", 0, 0, 2**-24, 0)
        reference = self.render(1)
        report = handoff.compare_window_render(reference, capture, 0, repeat_count=2,
                                               max_absolute_error=2**-24)
        self.assertEqual(report["status"], "matched")
        self.assertEqual(report["captureF32Sha256"], handoff.digest(capture))
        self.assertEqual(report["peakAbsoluteError"], 2**-24)
        require_first = handoff.compare_window_render(reference, capture, 0, repeat_count=2,
                                                      max_absolute_error=2**-24, exact_passes=[1])
        self.assertEqual(require_first["status"], "matched")
        self.assertEqual(require_first["requiredExactPasses"], [1])
        require_second = handoff.compare_window_render(reference, capture, 0, repeat_count=2,
                                                       max_absolute_error=2**-24, exact_passes=[2])
        self.assertEqual(require_second["status"], "refused")
        self.assertEqual(require_second["diagnostics"], [{
            "code": "mpe-window-exact-pass-mismatch", "peakAbsoluteError": 2**-24,
            "passNumber": 2, "startFrame": 1,
        }])
        with self.assertRaisesRegex(ValueError, "within the declared repetitions"):
            handoff.compare_window_render(reference, capture, 0, repeat_count=2,
                                          max_absolute_error=2**-24, exact_passes=[3])
        strict = handoff.compare_window_render(reference, capture, 0, repeat_count=2,
                                               max_absolute_error=0)
        self.assertEqual(strict["diagnostics"], [{
            "code": "mpe-window-pcm-error", "peakAbsoluteError": 2**-24,
            "passNumber": 2, "startFrame": 1,
        }])
        for malformed in (capture[:-1], struct.pack("<ff", float("nan"), 0)):
            with self.subTest(capture=malformed), self.assertRaises(ValueError):
                handoff.compare_window_render(reference, malformed, 0, max_absolute_error=0)

    def test_changed_live_state_or_score_refuses_original_render(self):
        for changed in (self.changed_state, self.changed_score):
            with self.subTest(changed=handoff.digest(changed)):
                with self.assertRaisesRegex(handoff.SdkError, "inputs differ"):
                    handoff.receive(changed, self.frozen, handoff.digest(self.frozen))

    def test_substituted_frozen_archive_refused_before_audio_use(self):
        replacement = handoff.stage(self.changed_state, self.wav)
        with self.assertRaisesRegex(handoff.SdkError, "authorized artifact"):
            handoff.receive(self.live, replacement, handoff.digest(self.frozen))

    def test_wrong_frame_count_refused(self):
        with self.assertRaisesRegex(handoff.SdkError, "frame count"):
            handoff.stage(self.live, self.render(handoff.FRAMES - 1))

    def test_unfreeze_exports_state_and_same_frame_midi_from_restored_score(self):
        archive, state, midi = handoff.unfreeze(self.live, self.frozen, handoff.digest(self.frozen), PLUGIN)
        self.assertFalse(handoff.inspect_draft_ostfp_track_freezes(archive, handoff.LIMITS).records)
        with ZipFile(BytesIO(self.frozen)) as frozen, ZipFile(BytesIO(archive)) as restored:
            for path in ("score.ostf", transfer.STATE_PATH, handoff.RENDER_PATH):
                self.assertEqual(frozen.read(path), restored.read(path))
            self.assertEqual(state, restored.read(transfer.STATE_PATH))
        source = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
        plan = planner.prepare(planner.fixture_score(source, {}), {
            "profile": "midi-ci-mpe", "manager": 1, "members": [2, 3],
        })
        player = import_module("check-mpe-player")
        expected = player.standard_midi(
            [(tick * handoff.STRETCH, note, data) for tick, note, _, data in plan["messages"]], stereo_pan=False)
        self.assertEqual(midi, expected)

    def test_unfreeze_refuses_wrong_instrument(self):
        with self.assertRaisesRegex(handoff.SdkError, "no matching MPE reference instrument"):
            handoff.unfreeze(self.live, self.frozen, handoff.digest(self.frozen), "example.other-instrument")
