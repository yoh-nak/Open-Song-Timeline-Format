# SPDX-License-Identifier: MIT
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
import wave

from portable_dsp_sine_voice import sine_event_capabilities
from portable_dsp_sine_voice_wav import render_sine_delay_send_wav, render_sine_voice_pool_wav, render_sine_voice_wav


def example():
    return {
        "programVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 8,
        "attackFrames": 4, "releaseFrames": 4, "events": [
            {"frame": 0, "kind": "note-on", "noteId": 7, "frequencyHz": 12000, "linearGain": 1},
            {"frame": 4, "kind": "note-off", "noteId": 7},
        ],
    }


def chord_example():
    return example() | {"attackFrames": 0, "releaseFrames": 2, "events": [
        {"frame": 0, "kind": "note-on", "noteId": 10, "frequencyHz": 12000, "linearGain": .5},
        {"frame": 0, "kind": "note-on", "noteId": 20, "frequencyHz": 12000, "linearGain": .5},
        {"frame": 2, "kind": "note-off", "noteId": 10},
        {"frame": 4, "kind": "note-on", "noteId": 30, "frequencyHz": 12000, "linearGain": .25},
    ]}


class SineProgramTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.directory = Path(workspace.name)

    def test_installed_inventory_discovers_events_without_render(self):
        with patch("portable_dsp_sine_voice._supports_sine_event",
                   side_effect=AssertionError("discovery rendered an audio probe")):
            for voice_pool in (False, True):
                with self.subTest(voice_pool=voice_pool):
                    self.assertEqual(sine_event_capabilities(library, voice_pool=voice_pool), {
                        "note_choke": True, "note_gain": True, "note_frequency": True,
                    })
            backend = Mock()
            backend.portable_dsp_c_capability_id.side_effect = [
                b"sine-voice", b"sine-note-gain", b"future-feature", None,
                b"sine-voice", b"sine-note-gain", b"future-feature", None,
            ]
            self.assertEqual(sine_event_capabilities(library, backend=backend), {
                "note_choke": False, "note_gain": True, "note_frequency": False,
            })
            self.assertEqual(sine_event_capabilities(library, voice_pool=True, backend=backend), {
                "note_choke": False, "note_gain": False, "note_frequency": False,
            })

    def samples(self, path, channels, frames):
        with wave.open(str(path), "rb") as sound:
            self.assertEqual(sound.getparams()[:4], (channels, 2, 48000, frames))
            pcm = sound.readframes(frames + 1)
        return struct.unpack(f"<{channels * frames}h", pcm)

    def test_exact_pcm_independent_of_block_partition(self):
        files = []
        for width in (1, 2, 3, 8, 13):
            output = self.directory / f"voice-{width}.wav"
            report = render_sine_voice_wav(library, output, program=example(), block_frames=width)
            self.assertEqual(report, {"sampleRateHz": 48000, "channels": 2, "outputFrames": 8, "eventCount": 2})
            expected = (0, 16384, 0, -32768, 0, 16384, 0, 0)
            samples = self.samples(output, 2, 8)
            self.assertEqual(samples[::2], expected)
            self.assertEqual(samples[1::2], expected)
            files.append(output.read_bytes())
        self.assertTrue(all(payload == files[0] for payload in files))

    def test_same_frame_order_and_empty_program(self):
        program = example() | {"channels": 1}
        on = {"frame": 0, "kind": "note-on", "noteId": 7, "frequencyHz": 12000, "linearGain": 1}
        off = {"frame": 0, "kind": "note-off", "noteId": 7}
        mute = self.directory / "on-before-off.wav"
        sounding = self.directory / "off-before-on.wav"
        render_sine_voice_wav(library, mute, program=program | {"events": [on, off]})
        render_sine_voice_wav(library, sounding, program=program | {"events": [off, on]})
        self.assertEqual(self.samples(mute, 1, 8), (0,) * 8)
        self.assertEqual(self.samples(sounding, 1, 8)[1], 16384)
        empty = self.directory / "empty.wav"
        result = render_sine_voice_wav(library, empty, program=program | {"frames": 0, "events": []})
        self.assertEqual(result["outputFrames"], 0)
        self.assertEqual(result["eventCount"], 0)
        self.assertEqual(self.samples(empty, 1, 0), ())

    def test_pcm24_retains_quiet_notes_in_all_render_modes(self):
        event = {"frame": 0, "kind": "note-on", "noteId": 7, "frequencyHz": 12000, "linearGain": 2 ** -18}
        program = example() | {"channels": 1, "frames": 5, "attackFrames": 0, "events": [event]}
        for name, render, controls, samples in (
            ("voice", render_sine_voice_wav, {}, (0, 32, 0, -32, 0)),
            ("send", render_sine_delay_send_wav, {"delay_frames": 1, "dry_gain": .5, "send_gain": .25},
             (0, 16, 8, -16, -8)),
            ("pool", render_sine_voice_pool_wav, {"max_voices": 2, "max_storage_bytes": 4096},
             (0, 64, 0, -64, 0)),
        ):
            notes = program | {"events": [event, event | {"noteId": 8}]} if name == "pool" else program
            expected = b"".join(value.to_bytes(3, "little", signed=True) for value in samples)
            for width in (1, 3, 5):
                with self.subTest(mode=name, block_frames=width):
                    output = self.directory / f"{name}-{width}.wav"
                    result = render(library, output, program=notes, sample_bits=24, block_frames=width, **controls)
                    self.assertEqual((result["sampleBits"], result["outputFrames"]), (24, 5))
                    with wave.open(str(output), "rb") as audio:
                        self.assertEqual(audio.getparams()[:4], (1, 3, 48000, 5))
                        self.assertEqual(audio.readframes(5), expected)
                    self.assertEqual(output.read_bytes()[44:], expected + b"\x00")

    def test_pcm24_frame_bound_and_unsupported_width_publish_no_file(self):
        output = self.directory / "rejected.wav"
        with self.assertRaisesRegex(ValueError, "Sample bits"):
            render_sine_voice_wav(library, output, program=example(), sample_bits=32)
        program = example() | {"frames": 750_000_000}
        with self.assertRaisesRegex(ValueError, "Output frames"):
            render_sine_voice_wav(library, output, program=program, sample_bits=24)
        self.assertFalse(output.exists())

    def test_send_matches_independent_mix_and_block_partitions(self):
        controls = {"delay_frames": 2, "dry_gain": .5, "send_gain": .25}
        expected = (0, 8192, 0, -12288, 0, 0, 0, 4096)
        outputs = []
        for width in (1, 3, 8):
            output = self.directory / f"mix-{width}.wav"
            report = render_sine_delay_send_wav(library, output, program=example(), block_frames=width, **controls)
            self.assertEqual(report, {"sampleRateHz": 48000, "channels": 2, "outputFrames": 8, "eventCount": 2,
                                      "delayFrames": 2, "dryGain": .5, "sendGain": .25})
            samples = self.samples(output, 2, 8)
            self.assertEqual(samples[::2], expected)
            self.assertEqual(samples[1::2], expected)
            outputs.append(output.read_bytes())
        self.assertTrue(all(output == outputs[0] for output in outputs))

    def test_send_rejects_invalid_controls_and_clips_only_at_pcm_write(self):
        output = self.directory / "mix.wav"
        controls = {"delay_frames": 4, "dry_gain": 1, "send_gain": 1}
        for invalid in ({"delay_frames": 0}, {"delay_frames": 65537},
                        {"dry_gain": float("nan")}, {"send_gain": 2}, {"send_gain": True}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                render_sine_delay_send_wav(library, output, program=example(), **(controls | invalid))
            self.assertFalse(output.exists())
        program = example() | {"channels": 1, "attackFrames": 0, "events": example()["events"][:1]}
        render_sine_delay_send_wav(library, output, program=program, **controls)
        self.assertEqual(self.samples(output, 1, 8), (0, 32767, 0, -32768, 0, 32767, 0, -32768))
        original = output.read_bytes()
        with self.assertRaises(FileExistsError):
            render_sine_delay_send_wav(library, output, program=program, **controls)
        self.assertEqual(output.read_bytes(), original)

    def test_invalid_schedule_never_publishes_a_partial_output(self):
        destination = self.directory / "result.wav"
        program = example()
        for change in (
            {"channels": True}, {"frames": 0}, {"frames": 1 << 31},
            {"events": list(reversed(program["events"]))},
            {"events": [program["events"][0] | {"frequencyHz": 24000}]},
            {"events": [program["events"][0], program["events"][1] | {"frame": 8}]},
            {"events": [program["events"][1] | {"frequencyHz": 0}]},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                render_sine_voice_wav(library, destination, program=program | change, block_frames=1)
            self.assertEqual(list(self.directory.iterdir()), [])
        destination.write_bytes(b"existing")
        with self.assertRaises(FileExistsError):
            render_sine_voice_wav(library, destination, program=program)
        self.assertEqual(destination.read_bytes(), b"existing")

    def test_pool_matches_partitioned_wav_and_refuses_late_exhaustion(self):
        program = chord_example()
        settings = {"max_voices": 2, "max_storage_bytes": 4096}
        outputs = []
        for width in (1, 3, 8):
            output = self.directory / f"chord-{width}.wav"
            result = render_sine_voice_pool_wav(library, output, program=program, block_frames=width, **settings)
            self.assertEqual(result, {"sampleRateHz": 48000, "channels": 2, "outputFrames": 8, "eventCount": 4,
                                      "maxVoices": 2, "maxStorageBytes": 4096})
            samples = self.samples(output, 2, 8)
            self.assertEqual(samples[::2], (0, 32767, 0, -16384, 0, 24576, 0, -24576))
            self.assertEqual(samples[::2], samples[1::2])
            outputs.append(output.read_bytes())
        self.assertTrue(all(output == outputs[0] for output in outputs))

        extra_note = program["events"][-1] | {"frame": 6, "noteId": 40}
        exceeded = program | {"events": [*program["events"], extra_note]}
        failing = self.directory / "discard.wav"
        with self.assertRaises(ValueError):
            render_sine_voice_pool_wav(library, failing, program=exceeded, block_frames=3, **settings)
        self.assertFalse(failing.exists())
        self.assertEqual(len(list(self.directory.iterdir())), 3)

    def test_pool_budgets_events_by_block_for_a_sparse_program(self):
        events = []
        for note_id in range(512):
            start = 32 * note_id
            events.extend((
                {"frame": start, "kind": "note-on", "noteId": note_id, "frequencyHz": 12000, "linearGain": .25},
                {"frame": start + 16, "kind": "note-off", "noteId": note_id},
            ))
        frames = 32 * 512
        program = example() | {"channels": 1, "frames": frames, "attackFrames": 0, "releaseFrames": 0, "events": events}
        settings = {"max_voices": 1, "max_storage_bytes": 4096}
        expected_note = (0, 8192, 0, -8192) * 4 + (0,) * 16
        for width in (16, 64):
            output = self.directory / f"sparse-{width}.wav"
            result = render_sine_voice_pool_wav(library, output, program=program, block_frames=width, **settings)
            self.assertEqual(result["eventCount"], 1024)
            self.assertEqual(self.samples(output, 1, frames), expected_note * 512)
        too_dense = self.directory / "dense.wav"
        with self.assertRaises(ValueError):
            render_sine_voice_pool_wav(library, too_dense, program=program, block_frames=frames, **settings)
        self.assertFalse(too_dense.exists())

    def check_default_wav_profile(self, descriptor, output):
        profile = descriptor["outputAudio"]
        selection = descriptor["inputSchema"]["properties"]["sampleBits"]
        self.assertEqual(selection["enum"], [16, 24])
        self.assertEqual(profile["encodingBySampleBits"], {"16": "pcm-s16le", "24": "pcm-s24le"})
        header = output.read_bytes()
        tag, = struct.unpack_from("<H", header, 20)
        bits, = struct.unpack_from("<H", header, 34)
        self.assertEqual(profile["waveFormatTag"], tag)
        self.assertEqual(selection["default"], bits)
        self.assertEqual(profile["encodingBySampleBits"][str(bits)], profile["encoding"])

    def test_cli_descriptor_duplicate_keys_and_output_report(self):
        tool = Path(__file__).with_name("portable_dsp_sine_voice_wav.py")
        invocation = [sys.executable, "-B", tool]
        descriptor = json.loads(subprocess.check_output([*invocation, "--describe"]))
        self.assertEqual(descriptor["name"], "portable_dsp_wav_sine_voice")
        program = self.directory / "events.json"
        output = self.directory / "output.wav"
        program.write_text('{"programVersion":1,"programVersion":1}', encoding="utf-8")
        call = [*invocation, library, program, output, "--block-frames", "3"]
        result = subprocess.run(call, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn(b"Duplicate key", result.stderr)
        self.assertFalse(output.exists())
        program.write_text(json.dumps(example()), encoding="utf-8")
        report = json.loads(subprocess.check_output(call))
        self.assertEqual(set(report), set(descriptor["outputSchema"]["required"]))
        self.assertEqual(report["outputFrames"], 8)
        self.assertEqual(self.samples(output, 2, 8)[2:4], (16384, 16384))
        self.check_default_wav_profile(descriptor, output)
        options = ["--delay-send", "2", ".5", ".25"]
        mixed = self.directory / "mixed.wav"
        descriptor = json.loads(subprocess.check_output([*invocation, "--describe-delay-send"]))
        self.assertEqual(descriptor["name"], "portable_dsp_wav_sine_delay_send")
        self.assertEqual(descriptor["backend"]["requires"], "sine-voice-and-fixed-delay")
        report = json.loads(subprocess.check_output([*invocation, library, program, mixed, *options]))
        self.assertEqual(set(report), set(descriptor["outputSchema"]["required"]))
        self.assertEqual(self.samples(mixed, 2, 8)[-2:], (4096, 4096))
        self.check_default_wav_profile(descriptor, mixed)
        chord = self.directory / "chord.wav"
        program.write_text(json.dumps(chord_example()), encoding="utf-8")
        descriptor = json.loads(subprocess.check_output([*invocation, "--describe-voice-pool"]))
        self.assertEqual(descriptor["name"], "portable_dsp_wav_sine_voice_pool")
        report = json.loads(subprocess.check_output([
            *invocation, library, program, chord, "--voice-pool", "2", "4096",
        ]))
        self.assertEqual(set(report), set(descriptor["outputSchema"]["required"]))
        self.assertEqual(self.samples(chord, 2, 8)[-2:], (-24576, -24576))
        self.check_default_wav_profile(descriptor, chord)

    def test_library_specific_descriptors_and_pcm_for_note_choke(self):
        tool = Path(__file__).with_name("portable_dsp_sine_voice_wav.py")
        invocation = [sys.executable, "-B", tool]
        for flag in ("--describe", "--describe-delay-send", "--describe-voice-pool"):
            with self.subTest(flag=flag):
                for backend, expected in (([], False), ([library], True)):
                    descriptor = json.loads(subprocess.check_output([*invocation, flag, *backend]))
                    program_schema = descriptor["inputSchema"]["properties"]["program"]
                    variants = program_schema["properties"]["events"]["items"]["oneOf"]
                    self.assertEqual(any(v["properties"]["kind"]["const"] == "note-choke" for v in variants), expected)
        program = example()
        program["events"][1] = {"frame": 3, "kind": "note-choke", "noteId": 7}
        target = self.directory / "choked.wav"
        render_sine_voice_wav(library, target, program=program, block_frames=2)
        samples = self.samples(target, 2, 8)
        self.assertEqual(samples[::2], (0, 16384, 0, 0, 0, 0, 0, 0))
        self.assertEqual(samples[::2], samples[1::2])

    def test_previous_library_omits_choke_and_refuses_the_program(self):
        if previous is None:
            self.skipTest("Requires an ABI 1 library with voices that predate note-choke.")
        program = example()
        program["events"][1] = {"frame": 3, "kind": "note-choke", "noteId": 7}
        output = self.directory / "choked.wav"
        with self.assertRaisesRegex(ValueError, "native sine voice rejected"):
            render_sine_voice_wav(previous, output, program=program, block_frames=2)
        self.assertFalse(output.exists())
        tool = Path(__file__).with_name("portable_dsp_sine_voice_wav.py")
        for flag in ("--describe", "--describe-voice-pool"):
            descriptor = json.loads(subprocess.check_output([sys.executable, "-B", tool, flag, previous]))
            program_schema = descriptor["inputSchema"]["properties"]["program"]
            variants = program_schema["properties"]["events"]["items"]["oneOf"]
            self.assertEqual([v["properties"]["kind"]["const"] for v in variants], ["note-on", "note-off"])

    def test_gain_descriptors_and_pcm_across_block_boundaries(self):
        tool = Path(__file__).with_name("portable_dsp_sine_voice_wav.py")
        backends = (([], False), ([library], True))
        if before_gain is not None:
            backends += (([before_gain], False),)
        for flag in ("--describe", "--describe-delay-send", "--describe-voice-pool"):
            for backend, expected in backends:
                with self.subTest(flag=flag, backend=backend):
                    descriptor = json.loads(subprocess.check_output([sys.executable, "-B", tool, flag, *backend]))
                    program = descriptor["inputSchema"]["properties"]["program"]
                    variants = program["properties"]["events"]["items"]["oneOf"]
                    gain = [variant for variant in variants if variant["properties"]["kind"]["const"] == "note-gain"]
                    self.assertEqual(bool(gain), expected)
                    if expected:
                        self.assertEqual(set(gain[0]["required"]), {"frame", "kind", "noteId", "linearGain"})
        program = example()
        program["events"].insert(1, {"frame": 1, "kind": "note-gain", "noteId": 7, "linearGain": .25})
        targets = [self.directory / f"gain-{size}.wav" for size in (1, 8)]
        for target, size in zip(targets, (1, 8), strict=True):
            render_sine_voice_wav(library, target, program=program, block_frames=size)
        self.assertEqual(targets[0].read_bytes(), targets[1].read_bytes())
        samples = self.samples(targets[0], 2, 8)
        self.assertEqual(samples[::2], (0, 8192, 0, -8192, 0, 4096, 0, 0))
        self.assertEqual(samples[::2], samples[1::2])
        if before_gain is not None:
            target = self.directory / "unsupported.wav"
            with self.assertRaisesRegex(ValueError, "native sine voice rejected"):
                render_sine_voice_wav(before_gain, target, program=program, block_frames=1)
            self.assertFalse(target.exists())

    def test_gain_rejects_incorrect_fields_and_values(self):
        for fields in ({"linearGain": True}, {"linearGain": 1.01}, {"linearGain": .25, "frequencyHz": 0}, {}):
            with self.subTest(fields=fields):
                program = example()
                program["events"].insert(1, {"frame": 1, "kind": "note-gain", "noteId": 7} | fields)
                target = self.directory / "invalid.wav"
                with self.assertRaises(ValueError):
                    render_sine_voice_wav(library, target, program=program)
                self.assertFalse(target.exists())

    def test_frequency_descriptor_and_phase_continuity(self):
        tool = Path(__file__).with_name("portable_dsp_sine_voice_wav.py")
        backends = (([], False), ([library], True))
        if before_frequency is not None:
            backends += (([before_frequency], False),)
        for flag in ("--describe", "--describe-delay-send", "--describe-voice-pool"):
            for backend, expected in backends:
                with self.subTest(flag=flag, backend=backend):
                    descriptor = json.loads(subprocess.check_output([sys.executable, "-B", tool, flag, *backend]))
                    program = descriptor["inputSchema"]["properties"]["program"]
                    variants = program["properties"]["events"]["items"]["oneOf"]
                    tuning = [variant for variant in variants
                              if variant["properties"]["kind"]["const"] == "note-frequency"]
                    self.assertEqual(bool(tuning), expected)
                    if expected:
                        self.assertEqual(set(tuning[0]["required"]), {"frame", "kind", "noteId", "frequencyHz"})
        program = example()
        program["events"].insert(1, {"frame": 1, "kind": "note-frequency", "noteId": 7, "frequencyHz": 6000})
        targets = [self.directory / f"frequency-{size}.wav" for size in (1, 8)]
        for target, size in zip(targets, (1, 8), strict=True):
            render_sine_voice_wav(library, target, program=program, block_frames=size)
        self.assertEqual(targets[0].read_bytes(), targets[1].read_bytes())
        samples = self.samples(targets[0], 2, 8)
        self.assertEqual(samples[::2], (0, 16384, 17378, 0, -17378, -16384, -5793, 0))
        self.assertEqual(samples[::2], samples[1::2])
        if before_frequency is not None:
            target = self.directory / "unsupported-frequency.wav"
            with self.assertRaisesRegex(ValueError, "native sine voice rejected"):
                render_sine_voice_wav(before_frequency, target, program=program, block_frames=1)
            self.assertFalse(target.exists())

    def test_frequency_rejects_invalid_fields_and_nyquist(self):
        for fields in ({"frequencyHz": True}, {"frequencyHz": 24000}, {"frequencyHz": 6000, "linearGain": 0}, {}):
            with self.subTest(fields=fields):
                program = example()
                program["events"].insert(1, {"frame": 1, "kind": "note-frequency", "noteId": 7} | fields)
                target = self.directory / "invalid.wav"
                with self.assertRaises(ValueError):
                    render_sine_voice_wav(library, target, program=program)
                self.assertFalse(target.exists())


if __name__ == "__main__":
    if not 2 <= len(sys.argv) <= 5:
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY "
                         "[LIBRARY_WITHOUT_CHOKE [LIBRARY_WITHOUT_GAIN [LIBRARY_WITHOUT_FREQUENCY]]]")
    library = Path(sys.argv[1]).resolve(strict=True)
    previous = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv) >= 3 else None
    before_gain = Path(sys.argv[3]).resolve(strict=True) if len(sys.argv) >= 4 else None
    before_frequency = Path(sys.argv[4]).resolve(strict=True) if len(sys.argv) == 5 else None
    unittest.main(argv=[sys.argv[0]])
