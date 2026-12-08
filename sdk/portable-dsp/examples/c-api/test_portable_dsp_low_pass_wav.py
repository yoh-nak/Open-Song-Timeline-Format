# SPDX-License-Identifier: MIT
import math
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
import wave

from portable_dsp_low_pass_wav import process_low_pass_plan_wav, process_low_pass_retune_wav, process_low_pass_wav


class LowPassWavTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.source = self.root / "input.wav"
        self.destination = self.root / "output.wav"

    def write_source(self, samples):
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack(f"={len(samples)}h", *samples))

    def test_block_size_does_not_change_filtered_pcm(self):
        self.write_source((32767, 0, 0, 0, -32768, 0))
        original = self.source.read_bytes()
        expected = (23987, 0, 6427, 0, -22266, 0)
        for width in (1, 2, 3):
            with self.subTest(block_frames=width):
                destination = self.root / f"filtered-{width}.wav"
                result = process_low_pass_wav(library_path, self.source, destination,
                                              cutoff_hz=12000, block_frames=width)
                self.assertEqual(result, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                          "outputFrames": 3, "tailFrames": 0, "cutoffHz": 12000})
                with wave.open(str(destination), "rb") as audio:
                    self.assertEqual(audio.getparams()[:4], (2, 2, 48000, 3))
                    self.assertEqual(struct.unpack("=6h", audio.readframes(3)), expected)
                self.assertEqual(self.source.read_bytes(), original)

    def test_invalid_cutoff_does_not_create_a_file(self):
        self.write_source((1, -1))
        with self.assertRaisesRegex(ValueError, "low-pass configuration"):
            process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=24000)
        self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_retune_at_source_frame_preserves_history_across_block_sizes(self):
        self.write_source((32767, -16384, 0, 0, 0, 0, 0, 0))
        original = self.source.read_bytes()
        outputs = []
        cosine = math.sqrt(0.5)
        pole = 2 - cosine - math.sqrt((1 - cosine) * (3 - cosine))
        for block_frames in (1, 2, 4):
            destination = self.root / f"retune-{block_frames}.wav"
            report = process_low_pass_retune_wav(library_path, self.source, destination, cutoff_hz=12000,
                                                 change_frame=1, target_cutoff_hz=6000, block_frames=block_frames)
            self.assertEqual(report, {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 4,
                                      "outputFrames": 4, "tailFrames": 0, "cutoffHz": 12000,
                                      "changeFrame": 1, "targetCutoffHz": 6000})
            with wave.open(str(destination), "rb") as audio:
                self.assertEqual(audio.getparams()[:4], (2, 2, 48000, 4))
                expected = tuple(round(sample * (math.sqrt(3) - 1) * pole**frame)
                                 for frame in range(4) for sample in (32767, -16384))
                self.assertEqual(struct.unpack("<8h", audio.readframes(4)), expected)
            outputs.append(destination.read_bytes())
        self.assertEqual(outputs, [outputs[0]] * 3)
        self.assertEqual(self.source.read_bytes(), original)

    def test_retune_refuses_an_out_of_range_frame_or_cutoff_without_publishing(self):
        self.write_source((32767, 0, 0, 0))
        for frame, cutoff, message in ((False, 6000, "integer"), (-1, 6000, "nonnegative"), (2, 6000, "inside the input"),
                                       (1, 24000, "below half"), (1, float("nan"), "below half")):
            with self.subTest(frame=frame, cutoff=cutoff), self.assertRaisesRegex(ValueError, message):
                process_low_pass_retune_wav(library_path, self.source, self.destination, cutoff_hz=12000,
                                             change_frame=frame, target_cutoff_hz=cutoff)
            self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_packed_pcm24_retune_at_frame_zero_uses_new_cutoff(self):
        samples = (1234567, -1234567, 0, 0, 23, -23)
        with wave.open(str(self.source), "wb") as audio:
            audio.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(b"".join(value.to_bytes(3, "little", signed=True) for value in samples))
        fixed = self.root / "fixed-24.wav"
        process_low_pass_wav(library_path, self.source, fixed, cutoff_hz=6000, block_frames=1)
        report = process_low_pass_retune_wav(library_path, self.source, self.destination, cutoff_hz=12000,
                                             change_frame=0, target_cutoff_hz=6000, block_frames=3)
        self.assertEqual(report["sampleBits"], 24)
        self.assertEqual(self.destination.read_bytes(), fixed.read_bytes())

    def test_plan_keeps_history_across_multiple_changes_in_a_block(self):
        self.write_source((32767, -16384, *([0] * 8)))
        changes = [{"frame": frame, "cutoffHz": cutoff} for frame, cutoff in ((1, 6000), (2, 3000), (4, 12000))]
        gain = math.sqrt(3) - 1
        expected = []
        for frame, cutoff in enumerate((12000, 6000, 3000, 3000, 12000)):
            if frame:
                cosine = math.cos(math.tau * cutoff / 48000)
                gain *= 2 - cosine - math.sqrt((1 - cosine) * (3 - cosine))
            expected.extend(round(sample * gain) for sample in (32767, -16384))
        outputs = []
        for width in (1, 2, 5):
            destination = self.root / f"plan-{width}.wav"
            report = process_low_pass_plan_wav(library_path, self.source, destination, cutoff_hz=12000,
                                               changes=changes, block_frames=width)
            self.assertEqual(report["changes"], changes)
            with wave.open(str(destination), "rb") as audio:
                self.assertEqual(audio.getparams()[:4], (2, 2, 48000, 5))
                self.assertEqual(struct.unpack("<10h", audio.readframes(5)), tuple(expected))
            outputs.append(destination.read_bytes())
        self.assertEqual(outputs, [outputs[0]] * 3)

    def test_plan_refuses_duplicate_and_unapplied_events(self):
        self.write_source((32767, 0, 0, 0))
        for frames, message in (((1, 1), "strictly increasing"), ((1, 0), "strictly increasing"),
                                ((0, 2), "inside the input")):
            changes = [{"frame": frame, "cutoffHz": 6000} for frame in frames]
            with self.subTest(frames=frames), self.assertRaisesRegex(ValueError, message):
                process_low_pass_plan_wav(library_path, self.source, self.destination,
                                          cutoff_hz=12000, changes=changes)
            self.assertEqual(set(self.root.iterdir()), {self.source})

    def test_rejects_partial_frame_after_complete_frames(self):
        self.write_source((32767, 0))
        original = self.source.read_bytes()
        for trailing in (b"", b"\x01", b"\x01\x00"):
            with self.subTest(available_trailing_bytes=len(trailing)):
                payload = original + trailing
                trailing_count = max(1, len(trailing))
                padding = trailing_count % 2
                malformed = bytearray(payload + b"\x00" * (padding if trailing else 0))
                struct.pack_into("<I", malformed, 4, len(original) + trailing_count + padding - 8)
                struct.pack_into("<I", malformed, 40, len(original) - 44 + trailing_count)
                self.source.write_bytes(malformed)
                with self.assertRaisesRegex(ValueError, "partial PCM16 frame"):
                    process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000, block_frames=1)
                self.assertEqual(set(self.root.iterdir()), {self.source})
                self.assertEqual(self.source.read_bytes(), malformed)

    def test_rejects_inconsistent_pcm_format_fields(self):
        self.write_source((32767, 0))
        original = self.source.read_bytes()
        for name, offset, encoding, value in (
            ("container bits", 34, "<H", 12),
            ("frame alignment", 32, "<H", 2),
            ("byte rate", 28, "<I", 96000),
        ):
            with self.subTest(field=name):
                malformed = bytearray(original)
                struct.pack_into(encoding, malformed, offset, value)
                self.source.write_bytes(malformed)
                with self.assertRaisesRegex(ValueError, "PCM WAV format"):
                    process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
                self.assertEqual(set(self.root.iterdir()), {self.source})

    @unittest.skipUnless(sys.version_info >= (3, 12), "wave requires Python 3.12 for extensible PCM")
    def test_extensible_pcm16_requires_all_container_bits_to_be_valid(self):
        self.write_source((32767, 0))
        original = self.source.read_bytes()
        fmt = bytearray(original[20:36])
        struct.pack_into("<H", fmt, 0, 0xFFFE)
        for valid_bits in (12, 16):
            with self.subTest(valid_bits=valid_bits):
                extension = struct.pack("<HHI", 22, valid_bits, 3) + bytes.fromhex("0100000000001000800000aa00389b71")
                chunks = b"WAVEfmt " + struct.pack("<I", len(fmt) + len(extension)) + fmt + extension + original[36:]
                self.source.write_bytes(b"RIFF" + struct.pack("<I", len(chunks)) + chunks)
                if valid_bits == 12:
                    with self.assertRaisesRegex(ValueError, "valid bits"):
                        process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
                    self.assertEqual(set(self.root.iterdir()), {self.source})
                else:
                    report = process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
                    self.assertEqual(report["sourceFrames"], 1)
                    with wave.open(str(self.destination), "rb") as audio:
                        self.assertEqual(struct.unpack("=2h", audio.readframes(1)), (23987, 0))

    def test_half_sample_rounds_away_from_zero(self):
        self.write_source((1, -1))
        cutoff_for_half_gain_on_first_frame = 48000 * math.acos(0.75) / (2 * math.pi)
        process_low_pass_wav(library_path, self.source, self.destination,
                             cutoff_hz=cutoff_for_half_gain_on_first_frame)
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(struct.unpack("=2h", audio.readframes(1)), (1, -1))

    def test_empty_and_existing_outputs(self):
        self.write_source(())
        report = process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
        self.assertEqual(report["outputFrames"], 0)
        with wave.open(str(self.destination), "rb") as audio:
            self.assertEqual(audio.readframes(1), b"")
        saved = self.destination.read_bytes()
        with self.assertRaises(FileExistsError):
            process_low_pass_wav(library_path, self.source, self.destination, cutoff_hz=12000)
        self.assertEqual(self.destination.read_bytes(), saved)

    def test_cli_descriptor_without_a_wav_or_library(self):
        command = [sys.executable, Path(__file__).with_name("portable_dsp_low_pass_wav.py"), "--describe"]
        descriptor = json.loads(subprocess.check_output(command, cwd=self.root))
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertEqual(descriptor["name"], "portable_dsp_wav_low_pass")
        self.assertEqual(descriptor["backend"], {"abiVersion": 1, "requires": "one-pole-low-pass"})
        self.assertEqual(descriptor["inputSchema"]["properties"]["cutoffHz"]["exclusiveMinimum"], 0)
        self.assertEqual(descriptor["outputSchema"]["properties"]["tailFrames"]["const"], 0)
        output_by_input = {"pcm-s16le": "pcm-s16le", "pcm-s24le": "pcm-s24le"}
        if sys.version_info >= (3, 12):
            self.assertEqual(descriptor["audio"]["extensibleValidBitsByContainerBits"], {
                "16": [16], "24": [24], "32": [24],
            })
            output_by_input["pcm-s24-in-s32le"] = "pcm-s24le"
        else:
            self.assertNotIn("extensibleValidBitsByContainerBits", descriptor["audio"])
        self.assertEqual(descriptor["outputAudio"]["encodingByInputEncoding"], output_by_input)
        self.assertEqual(descriptor["outputAudio"]["waveFormatTag"], 1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY")
    library_path = sys.argv.pop()
    unittest.main()
