"""Exercise the offline verifier against synthetic captures and specific defects."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from ostf_sdk import open_project

from check_daw_tempo_capture import (
    CAPTURE_FRAMES, PROFILE, PROFILES, SOURCE_XML, compare_native_timing, pcm_wave, read_pcm, verify_capture,
    write_reference_capture,
)
from review_native_region_tempo import accept_native_region_tempo, review_native_region_tempo
from stage_ostfp_initial_tempo import LIMITS
from stage_reviewed_native_region_tempo import stage_reviewed_native_region_tempo


class DawTempoCaptureTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        write_reference_capture(self.folder)

    def test_accepts_actual_staged_candidate_with_reference_wavs(self):
        peer = (self.folder / "peer.ostfp").read_bytes()
        review = review_native_region_tempo(SOURCE_XML, peer, multiple=True)
        receipt = accept_native_region_tempo(SOURCE_XML, peer, review["reviewSha256"], multiple=True)
        candidate = stage_reviewed_native_region_tempo(SOURCE_XML, peer, receipt, multiple=True)
        (self.folder / "saved.ostfp").write_bytes(candidate)
        observed = verify_capture(self.folder)
        self.assertEqual(observed["source"], "reference")
        self.assertEqual(len(observed["stages"]), 5)
        self.assertEqual(observed["stages"]["saved"]["channels"]["overdub"]["peakPcmError"], 0)
        compare_native_timing(self.folder, compare_javascript=False)

    def test_rejects_restoring_older_placement_on_undo(self):
        (self.folder / "undo.ostfp").write_bytes((self.folder / "seed.ostfp").read_bytes())
        with self.assertRaisesRegex(ValueError, "undo: Production state differs"):
            verify_capture(self.folder)

    def test_rejects_one_frame_slip_or_audio_in_silent_tail(self):
        path = self.folder / "saved-overdub.wav"
        samples = read_pcm(path.read_bytes(), path.name, CAPTURE_FRAMES)
        self.assertEqual(samples[10799:10802], (0, -6860, -6920))
        self.assertEqual(samples[14800], 0)
        defects = (
            ((0,) + samples[:-1], r"first mismatch at frame 10800 \(source audio\), observed 0, expected -6860"),
            (samples[:15000] + (500,) + samples[15001:], r"first mismatch at frame 15000 \(silent tail\)"),
        )
        for faulty, diagnostic in defects:
            with self.subTest(), self.assertRaisesRegex(ValueError, diagnostic):
                path.write_bytes(pcm_wave(faulty))
                verify_capture(self.folder)

    def test_regions_exhaust_before_the_end_of_the_audio_window(self):
        archive = open_project((self.folder / "saved.ostfp").read_bytes(), LIMITS)
        self.assertEqual(archive.score.ppq, 480)
        path = self.folder / "saved-recording.wav"
        samples = read_pcm(path.read_bytes(), path.name, CAPTURE_FRAMES)
        self.assertEqual(samples[7200], 3000)
        self.assertNotEqual(samples[15599], 0)
        self.assertFalse(any(samples[15600:]))

    def test_48_khz_preserves_the_seconds_and_scales_source_frames(self):
        rate = 48000
        write_reference_capture(self.folder, rate)
        report = verify_capture(self.folder)
        self.assertEqual(report["profile"], PROFILES[rate])
        compare_native_timing(self.folder, compare_javascript=False, rate=rate)
        path = self.folder / "saved-overdub.wav"
        samples = read_pcm(path.read_bytes(), path.name, 115200, rate)
        self.assertEqual(samples[43199:43205], (0, -6860, -6860, -6860, -6860, -6920))
        self.assertNotEqual(samples[59199], 0)
        self.assertFalse(any(samples[59200:]))
        metadata_path = self.folder / "capture.json"
        with metadata_path.open(encoding="utf-8") as metadata_file:
            metadata = json.load(metadata_file)
        metadata_path.write_text(json.dumps({**metadata, "profile": PROFILE}), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "seed: Manifest declarations changed"):
            verify_capture(self.folder)
