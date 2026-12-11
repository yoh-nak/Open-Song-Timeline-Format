# SPDX-License-Identifier: MIT
"""Verify compensated PCM output against the native interleaved processors."""

import argparse
from array import array
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples
from portable_dsp_biquad import Biquad, design_high_shelf, design_low_shelf
from portable_dsp_low_pass import OnePoleLowPass
from portable_dsp_planar_chain_wav import _WavChain
from portable_dsp_planar_chain_wav import inspect_planar_chain_wav_budget, preview_planar_chain_wav, process_planar_chain_wav
from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter


class PlanarChainWavTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "dry.wav"

    def write_input(self, rate, channels, width, samples):
        with wave.open(str(self.source), "wb") as output:
            output.setparams((channels, width, rate, 0, "NONE", "not compressed"))
            output.writeframes(b"".join(value.to_bytes(width, "little", signed=True) for value in samples))

    def test_staged_writer_must_write_exact_pcm_bytes_before_publication(self):
        for writer, width in ((new_pcm16_wav, 2), (new_pcm24_wav, 3)):
            for extra_bytes in (-width, -1, 1, width):
                with self.subTest(width=width, extra_bytes=extra_bytes):
                    destination = self.root / f"bad-render-{width}-{extra_bytes}.wav"
                    with self.assertRaisesRegex(ValueError, "declared PCM data size"):
                        with writer(destination, channels=1, rate=48000, frames=3) as candidate:
                            candidate.writeframesraw(bytes(3 * width + extra_bytes))
                    self.assertFalse(destination.exists())
                    self.assertEqual(list(self.root.glob(".portable-dsp-*")), [])

    def test_late_destination_conflict_preserves_the_other_writer(self):
        destination = self.root / "already-saved.wav"
        competing_bytes = b"created while rendering"

        def publish_competing_file(candidate):
            with wave.open(str(candidate), "rb") as staged:
                self.assertEqual(staged.readframes(2), b"\x01\x00\x00")
            with destination.open("xb") as competing:
                competing.write(competing_bytes)

        with self.assertRaises(FileExistsError):
            with new_pcm24_wav(destination, channels=1, rate=48000, frames=1,
                               inspect_staged=publish_competing_file) as candidate:
                candidate.writeframesraw(b"\x01\x00\x00")
        self.assertEqual(destination.read_bytes(), competing_bytes)
        self.assertEqual(list(self.root.glob(".portable-dsp-*")), [])

    def test_stereo_matches_interleaved_reference(self):
        rate = 44100
        for width in (2, 3):
            ceiling_db = -6 if width == 2 else -9.25
            lookahead_frames = 2 if width == 2 else 7
            full_scale = 1 << (8 * width - 1)
            samples = (full_scale - 1, 0, full_scale - 1, 0, 0, 0, 0, 0, 0, -(full_scale // 4))
            self.write_input(rate, 2, width, samples)
            original = self.source.read_bytes()
            reference = array("f", (sample / full_scale for sample in samples))
            stream = {"sample_rate_hz": rate, "channels": 2, "max_block_frames": max(5, lookahead_frames)}
            with OnePoleLowPass(library, cutoff_hz=11025, **stream) as low_pass:
                low_pass.process(reference)
            with LookaheadSamplePeakLimiter(
                library, ceiling_db=ceiling_db, lookahead_frames=lookahead_frames, release_frames=3,
                max_history_bytes=1024, **stream,
            ) as limiter:
                limiter.process(reference)
                tail = array("f", [0]) * (lookahead_frames * 2)
                self.assertEqual(limiter.drain(tail), lookahead_frames)
                reference.extend(tail)
                del reference[:lookahead_frames * 2]
            expected_path = self.root / f"reference-{width}.wav"
            writer = write_pcm16_samples if width == 2 else write_pcm24_samples
            ceiling = int(full_scale * 10 ** (ceiling_db / 20))
            with wave.open(str(expected_path), "wb") as output:
                output.setparams((2, width, rate, 5, "NONE", "not compressed"))
                writer(output, reference, ceiling)
            for block_frames in (1, 3, 8):
                with self.subTest(width=width, block_frames=block_frames):
                    path = self.root / f"chain-{width}-{block_frames}.wav"
                    result = process_planar_chain_wav(
                        library, self.source, path, block_frames=block_frames, ceiling_db=ceiling_db,
                        lookahead_frames=lookahead_frames,
                    )
                    self.assertEqual(result["outputFrames"], 5)
                    self.assertEqual(result["tailFrames"], 0)
                    self.assertEqual(result["ceilingDb"], ceiling_db)
                    self.assertEqual(result.get("latencyFrames"), None if width == 2 else lookahead_frames)
                    self.assertEqual(path.read_bytes(), expected_path.read_bytes())
                    with wave.open(str(path), "rb") as output:
                        pcm_bytes = output.readframes(5)
                    pcm = [int.from_bytes(pcm_bytes[i:i + width], "little", signed=True)
                           for i in range(0, len(pcm_bytes), width)]
                    left_peak = max(map(abs, pcm[::2])) / full_scale
                    right_peak = abs(pcm[-1]) / full_scale
                    self.assertEqual(pcm[1:-1:2], [0] * 4)
                    self.assertEqual(left_peak, ceiling / full_scale)
                    self.assertLess(0, right_peak)
                    self.assertLess(right_peak, left_peak)
                    self.assertEqual(result["outputPeakLinear"], [left_peak, right_peak])
            before = set(self.root.iterdir())
            preview = preview_planar_chain_wav(library, self.source, block_frames=2, ceiling_db=ceiling_db,
                                               lookahead_frames=lookahead_frames)
            self.assertEqual(preview, result)
            self.assertEqual(set(self.root.iterdir()), before)
            self.assertEqual(self.source.read_bytes(), original)

    def test_empty_and_one_frame_mono(self):
        for samples in ((), (32767,)):
            self.write_input(48000, 1, 2, samples)
            path = self.root / f"mono-{len(samples)}.wav"
            result = process_planar_chain_wav(library, self.source, path, block_frames=1)
            with wave.open(str(path), "rb") as source:
                self.assertEqual(source.getparams()[:4], (1, 2, 48000, len(samples)))
                expected = int(32768 * 10 ** (-6 / 20)).to_bytes(2, "little") if samples else b""
                self.assertEqual(source.readframes(2), expected)
            self.assertEqual(result["outputPeakLinear"], [int.from_bytes(expected, "little") / 32768])

    def test_bound_export_checks_settings_wav_bytes_and_a_concurrent_change(self):
        self.write_input(48000, 1, 2, (0, 1100, -25000, 22000))
        original = self.source.read_bytes()
        options = {"ceiling_db": -9, "low_shelf": {"centerHz": 450, "gainDb": 4}, "lookahead_frames": 5}
        preview = preview_planar_chain_wav(library, self.source, block_frames=1, include_input_identities=True, **options)
        identity = preview.pop("inputIdentities")
        options["expected_input_identities"] = identity
        output = self.root / "bound.wav"
        self.assertEqual(process_planar_chain_wav(library, self.source, output, block_frames=4, **options), preview)
        rejected = self.root / "rejected.wav"
        for replacement in ({"low_shelf": {"centerHz": 450, "gainDb": 3}}, {"lookahead_frames": 6},
                            {"max_history_bytes": 768}, {"ceiling_db": -10}):
            with self.subTest(replacement=replacement), self.assertRaisesRegex(ValueError, "preview input identities"):
                process_planar_chain_wav(library, self.source, rejected, **(options | replacement))
            self.assertFalse(rejected.exists())
        self.source.write_bytes(original[:-1] + bytes((original[-1] ^ 1,)))
        with self.assertRaisesRegex(ValueError, "preview input identities"):
            process_planar_chain_wav(library, self.source, rejected, **options)
        self.source.write_bytes(original)
        process = _WavChain.process
        initial = self.source.stat()

        def touch_source(chain, block):
            process(chain, block)
            os.utime(self.source, ns=(initial.st_atime_ns, initial.st_mtime_ns + 2_000_000_000))

        with patch.object(_WavChain, "process", touch_source), self.assertRaisesRegex(RuntimeError, "changed during"):
            process_planar_chain_wav(library, self.source, rejected, **options)
        self.assertEqual(set(self.root.iterdir()), {self.source, output})

    def test_shelves_match_interleaved_reference_before_limiting(self):
        rate, frames = 48000, 16
        limit_db, lookahead = -9, 5
        full_scale = 1 << 23
        samples = [value for frame in range(frames)
                   for value in ((-1) ** frame * 6500000, 750000 if frame >= 3 else 0)]
        self.write_input(rate, 2, 3, samples)
        original = self.source.read_bytes()
        low = {"centerHz": 450, "gainDb": 7}
        high = {"centerHz": 6000, "gainDb": -11}
        reference = array("f", (sample / full_scale for sample in samples))
        stream = {"sample_rate_hz": rate, "channels": 2, "max_block_frames": frames}
        with OnePoleLowPass(library, cutoff_hz=rate / 4, **stream) as low_pass:
            low_pass.process(reference)
        for design, settings in ((design_low_shelf, low), (design_high_shelf, high)):
            coefficients = design(library, sample_rate_hz=rate,
                                  center_hz=settings["centerHz"], gain_db=settings["gainDb"])
            with Biquad(library, coefficients=coefficients, **stream) as shelf:
                shelf.process(reference)
        with LookaheadSamplePeakLimiter(library, ceiling_db=limit_db, lookahead_frames=lookahead,
                                        release_frames=3, max_history_bytes=1024, **stream) as limiter:
            limiter.process(reference)
            tail = array("f", [0]) * (lookahead * 2)
            self.assertEqual(limiter.drain(tail), lookahead)
            reference.extend(tail)
        expected = self.root / "shelf-reference.wav"
        with wave.open(str(expected), "wb") as output:
            output.setparams((2, 3, rate, frames, "NONE", "not compressed"))
            write_pcm24_samples(output, reference[lookahead * 2:], int(full_scale * 10 ** (limit_db / 20)))
        for block_frames in (1, 3, frames):
            with self.subTest(block_frames=block_frames):
                destination = self.root / f"shelves-{block_frames}.wav"
                report = process_planar_chain_wav(library, self.source, destination, block_frames=block_frames,
                                                  ceiling_db=limit_db, lookahead_frames=lookahead,
                                                  low_shelf=low, high_shelf=high)
                self.assertEqual(destination.read_bytes(), expected.read_bytes())
                self.assertEqual((report["lowShelf"], report["highShelf"]), (low, high))
                self.assertEqual((report["outputFrames"], report["tailFrames"], report["latencyFrames"]),
                                 (frames, 0, lookahead))
        before = set(self.root.iterdir())
        script = Path(__file__).with_name("portable_dsp_planar_chain_wav.py")
        completed = subprocess.run(
            [sys.executable, "-B", str(script), library, str(self.source), "--preview", "--block-frames", "2",
             "--low-shelf", "450", "7", "--high-shelf", "6000", "-11", "--ceiling-db", "-9", "--lookahead-frames", "5"],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(json.loads(completed.stdout), report)
        self.assertEqual(set(self.root.iterdir()), before)
        invalid = self.root / "unwritten.wav"
        with self.assertRaisesRegex(ValueError, "Nyquist"):
            process_planar_chain_wav(library, self.source, invalid, high_shelf={"centerHz": rate / 2, "gainDb": 1})
        self.assertFalse(invalid.exists())
        self.assertEqual(self.source.read_bytes(), original)

    def test_truncated_source_does_not_publish_output(self):
        self.write_input(48000, 2, 2, (0, 1) * (DEFAULT_BLOCK_FRAMES + 1))
        self.source.write_bytes(self.source.read_bytes()[:-1])
        destination = self.root / "output.wav"
        with self.assertRaises(ValueError):
            process_planar_chain_wav(library, self.source, destination, block_frames=1)
        with self.assertRaises(ValueError):
            preview_planar_chain_wav(library, self.source, block_frames=1)
        with self.assertRaisesRegex(ValueError, "declared frame count"):
            inspect_planar_chain_wav_budget(library, self.source, block_frames=1)
        self.assertEqual(list(self.root.iterdir()), [self.source])

    def test_cli_inspects_budget_without_writing_a_file(self):
        self.write_input(48000, 2, 3, (32767, 0, 0, -8192))
        original = self.source.read_bytes()
        script = Path(__file__).with_name("portable_dsp_planar_chain_wav.py")
        command = [sys.executable, "-B", str(script), library, str(self.source), "--inspect-budget",
                   "--max-history-bytes", "256", "--block-frames", "3"]
        completed = subprocess.run(command, check=True, capture_output=True, text=True)
        report = json.loads(completed.stdout)
        maximum = report["maxLookaheadFrames"]
        self.assertGreater(maximum, 0)
        self.assertEqual(report, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 2,
                                  "sampleBits": 24, "sourceContainerBits": 24, "blockFrames": 3,
                                  "maxHistoryBytes": 256, "maxLookaheadFrames": maximum})
        destination = self.root / "output.wav"
        invalid = subprocess.run([*command, str(destination)], capture_output=True, text=True)
        self.assertEqual(invalid.returncode, 2)
        self.assertEqual(list(self.root.iterdir()), [self.source])
        self.assertEqual(self.source.read_bytes(), original)
        settings = {"block_frames": 3, "max_history_bytes": 256}
        with self.assertRaisesRegex(ValueError, f"allows at most {maximum} lookahead frames"):
            process_planar_chain_wav(library, self.source, destination, lookahead_frames=maximum + 1, **settings)
        result = process_planar_chain_wav(library, self.source, destination, lookahead_frames=maximum, **settings)
        self.assertEqual(result["latencyFrames"], maximum)

    def test_cli_reports_requested_ceiling_and_written_peak(self):
        self.write_input(48000, 1, 2, (32767, 32767, 0))
        script = Path(__file__).with_name("portable_dsp_planar_chain_wav.py")
        destination = self.root / "limited.wav"
        completed = subprocess.run(
            [sys.executable, "-B", str(script), library, str(self.source), str(destination),
             "--ceiling-db", "-12", "--block-frames", "1", "--lookahead-frames", "5", "--max-history-bytes", "256"],
            check=True, capture_output=True, text=True,
        )
        report = json.loads(completed.stdout)
        with wave.open(str(destination), "rb") as output:
            pcm = struct.unpack("<3h", output.readframes(4))
        ceiling = int(32768 * 10 ** (-12 / 20))
        self.assertEqual(max(map(abs, pcm)), ceiling)
        self.assertEqual(report["ceilingDb"], -12)
        self.assertEqual(report["latencyFrames"], 5)
        self.assertEqual(report["outputPeakLinear"], [ceiling / 32768])

    def test_history_budget_rejection_does_not_publish_output(self):
        self.write_input(48000, 2, 2, (1, -1))
        path = self.root / "over-budget.wav"
        with self.assertRaisesRegex(ValueError, "allows at most 0 lookahead frames"):
            process_planar_chain_wav(library, self.source, path, lookahead_frames=3, max_history_bytes=1)
        self.assertEqual(inspect_planar_chain_wav_budget(library, self.source, max_history_bytes=1)["maxLookaheadFrames"], 0)
        self.assertEqual(list(self.root.iterdir()), [self.source])

    def test_older_lookahead_without_budget_query(self):
        if budgetless_library is None:
            self.skipTest("Pass an older planar library without the native budget query.")
        self.write_input(48000, 2, 2, (32767, 0, 0, -8192))
        new, old = self.root / "new.wav", self.root / "old.wav"
        settings = {"lookahead_frames": 5, "max_history_bytes": 256, "block_frames": 1}
        self.assertIsNone(inspect_planar_chain_wav_budget(budgetless_library, self.source)["maxLookaheadFrames"])
        self.assertEqual(process_planar_chain_wav(library, self.source, new, **settings),
                         process_planar_chain_wav(budgetless_library, self.source, old, **settings))
        self.assertEqual(new.read_bytes(), old.read_bytes())

    def test_invalid_ceiling_does_not_create_output(self):
        self.write_input(48000, 1, 2, (32767,))
        destination = self.root / "invalid.wav"
        for value in (-120.01, .01, float("nan"), float("inf")):
            with self.subTest(ceiling_db=value), self.assertRaisesRegex(ValueError, "between -120 and 0"):
                process_planar_chain_wav(library, self.source, destination, ceiling_db=value)
        self.assertFalse(destination.exists())

    @unittest.skipUnless(sys.version_info >= (3, 12), "Python wave needs WAVE_FORMAT_EXTENSIBLE support.")
    def test_extensible_pcm_writes_packed_24_bit(self):
        pcm_guid = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 1, 48000, 192000, 4, 32, 22, 24, 4) + pcm_guid
        chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<Ii", 4, (1 << 31) - 256)
        self.source.write_bytes(b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks)
        destination = self.root / "packed.wav"
        result = process_planar_chain_wav(library, self.source, destination, block_frames=1)
        self.assertEqual((result["sampleBits"], result["sourceContainerBits"]), (24, 32))
        with wave.open(str(destination), "rb") as source:
            self.assertEqual(source.getparams()[:4], (1, 3, 48000, 1))
            expected = int(8388608 * 10 ** (-6 / 20)).to_bytes(3, "little")
            self.assertEqual(source.readframes(2), expected)
        self.assertEqual(result["outputPeakLinear"], [int.from_bytes(expected, "little") / 8388608])
        report = inspect_planar_chain_wav_budget(library, self.source)
        self.assertEqual((report["sampleBits"], report["sourceContainerBits"]), (24, 32))
        payload = struct.pack("<i", -256) * DEFAULT_BLOCK_FRAMES + struct.pack("<i", 1)
        bad_chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(payload)) + payload
        self.source.write_bytes(b"RIFF" + struct.pack("<I", 4 + len(bad_chunks)) + b"WAVE" + bad_chunks)
        with self.assertRaisesRegex(ValueError, "Nonzero padding bits"):
            inspect_planar_chain_wav_budget(library, self.source)
        corrupt_output = self.root / "corrupt-output.wav"
        with self.assertRaisesRegex(ValueError, "Nonzero padding bits"):
            process_planar_chain_wav(library, self.source, corrupt_output)
        self.assertFalse(corrupt_output.exists())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("--without-budget-query")
    args = parser.parse_args()
    library, budgetless_library = args.library, args.without_budget_query
    unittest.main(argv=[sys.argv[0]])
