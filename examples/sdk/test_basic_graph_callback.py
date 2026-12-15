# SPDX-License-Identifier: MIT

from importlib import import_module
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
import wave

check = import_module("check-basic-graph-callback")
retained = import_module("replay-basic-graph-callback")


class BasicGraphCallbackTests(unittest.TestCase):
    def setUp(self):
        storage = TemporaryDirectory()
        self.addCleanup(storage.cleanup)
        self.root = Path(storage.name)
        self.dry = self.root / "dry.wav"
        self.trace = self.root / "trace.json"
        self.pcm = self.root / "output.f32"
        dry = [[0, 0], [16384, -16384], [0, 0], [8192, 0], *([[0, 0]] * 6)]
        with wave.open(str(self.dry), "wb") as stream:
            stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(b"".join(struct.pack("<hh", *frame) for frame in dry))
        self.signal = [(0, 0)] * 4 + [(.125, -.125), (.125, -.125), (.0625, 0), (.0625, 0), (0, 0), (0, 0)]
        for name in ("project", "host", "module"):
            (self.root / name).write_bytes(name.encode())

    def check(self, blocks, signal=None, *, start_frame=None):
        signal = self.signal if signal is None else signal
        self.pcm.write_bytes(b"".join(struct.pack("<ff", *frame) for frame in signal))
        self.trace.write_text(json.dumps({
            "sampleRate": 48000,
            "callbackTiming": {"omitted": 0, "blocks": blocks},
            "callbackPcm": {"file": self.pcm.name, "encoding": "float32-interleaved", "channels": 2,
                            "byteOrder": "little", "written": True,
                            "frames": len(signal), "activationFrames": len(signal)},
        }), encoding="utf-8")
        return check.verify_capture(self.dry, self.trace, self.pcm, self.root / "project",
                                    self.root / "host", self.root / "module", 48000,
                                    start_frame=start_frame)

    def test_partition_and_pcm_comparisons_are_independent(self):
        first = self.check([[10, 100, 1]])
        second = self.check([[6, 200_000, 1], [4, 100, 1]])
        check.compare_partitions(first, second)
        self.assertEqual(first["callbackTiming"]["status"], "matched")
        self.assertEqual(second["callbackTiming"]["status"], "refused")
        self.assertIsNone(second["pcmComparison"]["firstDifference"])
        with self.assertRaisesRegex(ValueError, "different callback sizes"):
            check.compare_partitions(first, first)
        changed = self.signal[:]
        changed[5] = (0, -.125)
        reflected = self.check([[6, 100, 1], [4, 100, 1]], changed)
        self.assertEqual(reflected["pcmComparison"]["firstDifference"]["frame"], 5)
        with self.assertRaisesRegex(ValueError, "PCM bytes differ"):
            check.compare_partitions(first, reflected)

    def test_incomplete_trace_and_wrong_status_are_refused(self):
        with self.assertRaisesRegex(ValueError, "complete successful PCM"):
            self.check([[9, 0, 1]])
        with self.assertRaisesRegex(ValueError, "complete successful PCM"):
            self.check([[10, 0, 0]])

    def test_supplied_start_frame_detects_a_shift_that_onset_alignment_hides(self):
        shifted = [(0, 0)] + self.signal
        relative = self.check([[11, 0, 1]], shifted)
        self.assertEqual(relative["pcmComparison"]["alignment"], "detected-onset")
        self.assertIsNone(relative["pcmComparison"]["firstDifference"])
        absolute = self.check([[11, 0, 1]], shifted, start_frame=0)
        self.assertEqual(absolute["pcmComparison"]["alignment"], "supplied-start-frame")
        self.assertEqual(absolute["pcmComparison"]["firstDifference"]["frame"], 4)
        correct = self.check([[11, 0, 1]], shifted, start_frame=1)
        self.assertIsNone(correct["pcmComparison"]["firstDifference"])

    def test_playing_timeline_requires_contiguous_clock_and_fixture_coverage(self):
        rate = 44100
        q31 = check.CLAP_SECONDS_FACTOR
        blocks = [[6, 0, 1], [6, 0, 1], [4, 0, 1], [8, 0, 1]]
        anchors = [[6, round(-2 * q31 / rate)], [12, round(4 * q31 / rate)],
                   [16, round(8 * q31 / rate)]]
        self.assertEqual(check.timeline_start({"omitted": 0, "blocks": anchors}, blocks, rate, 16), 8)
        with self.assertRaisesRegex(ValueError, "cover"):
            check.timeline_start({"omitted": 0, "blocks": anchors}, blocks, rate, 17)
        with self.assertRaisesRegex(ValueError, "gap"):
            check.timeline_start({"omitted": 0, "blocks": anchors[::2]}, blocks, rate, 16)
        anchors[2][1] = round(7 * q31 / rate)
        with self.assertRaisesRegex(ValueError, "inconsistent"):
            check.timeline_start({"omitted": 0, "blocks": anchors}, blocks, rate, 16)

    def test_independent_host_claim_requires_distinct_binary(self):
        first = self.check([[10, 0, 1]])
        second = self.check([[6, 0, 1], [4, 0, 1]])
        with self.assertRaisesRegex(ValueError, "distinct host"):
            check.compare_partitions(first, second, independent_hosts=True)
        (self.root / "host").write_bytes(b"independent host")
        second = self.check([[6, 0, 1], [4, 0, 1]])
        with self.assertRaisesRegex(ValueError, "same host executable"):
            check.compare_partitions(first, second)
        check.compare_partitions(first, second, independent_hosts=True)

    def test_seek_distinguishes_reset_and_preserved_history(self):
        rate = 48000
        before = [(0.5, -0.5)] * 8
        after = [(0, 0)] * 8
        frames = before + [(0, 0)] * 4 + after
        dry = b"".join(struct.pack("<ff", *pair) for pair in frames)
        reset_pcm = check.playback.expected_wave(before) + check.playback.expected_wave(after)
        continued_pcm = check.playback.expected_wave(before + after)
        blocks = [[8, 0, 1], [8, 0, 1]]
        trace = {"playingTimeline": {"omitted": 0, "blocks": [[0, 0], [8, round(12 * check.CLAP_SECONDS_FACTOR / rate)]]}}
        for resets, pcm in (([8], reset_pcm), ([], continued_pcm), ([], reset_pcm)):
            with self.subTest(resets=resets, pcm_matches_reset=pcm == reset_pcm):
                trace["resetTrace"] = {"omitted": 0, "frames": resets}
                actual = b"".join(struct.pack("<ff", *pair) for pair in pcm)
                report, _ = check.measure_seek(dry, actual, trace, blocks, rate)
                self.assertEqual(report["seek"]["resetObserved"], bool(resets))
                self.assertEqual(report["firstDifference"] is None, bool(resets) == (pcm == reset_pcm))
        trace.pop("resetTrace")
        with self.assertRaisesRegex(ValueError, "complete CLAP reset evidence"):
            check.measure_seek(dry, actual, trace, blocks, rate)

    def test_loop_checks_in_block_wrap_and_rejects_inconsistent_evidence(self):
        rate = 48000
        def time(frame):
            return round(frame * check.CLAP_SECONDS_FACTOR / rate)

        fixture = [(0, 0)] * 4 + [(0.5, -0.5)] * 4
        expected = check.playback.expected_wave(fixture * 3)
        dry = b"".join(struct.pack("<ff", *pair) for pair in fixture)
        actual = b"".join(struct.pack("<ff", *pair) for pair in expected)
        blocks = [[6, 0, 1]] * 4
        trace = {
            "playingTimeline": {"omitted": 0, "blocks": [[0, 0], [6, time(6)], [12, time(4)], [18, time(2)]]},
            "resetTrace": {"omitted": 0, "frames": []},
            "transportUpdates": {"omitted": 0, "events": [[6, 2, check.CLAP_IS_PLAYING | check.CLAP_HAS_SECONDS, 0]]},
        }
        report, _ = check.measure_loop(dry, actual, trace, blocks, rate, (0, 8))
        self.assertIsNone(report["firstDifference"])
        self.assertEqual([entry["clockEvidence"] for entry in report["loop"]["wraps"]],
                         ["transport-event", "inferred-from-range"])
        trace["transportUpdates"]["events"][0][3] = time(1)
        with self.assertRaisesRegex(ValueError, "update disagrees"):
            check.measure_loop(dry, actual, trace, blocks, rate, (0, 8))
        trace["transportUpdates"]["events"][0][2] = check.CLAP_HAS_SECONDS
        with self.assertRaisesRegex(ValueError, "reports stopped playback"):
            check.measure_loop(dry, actual, trace, blocks, rate, (0, 8))
        trace["transportUpdates"]["events"].clear()
        trace["resetTrace"]["frames"] = [6]
        with self.assertRaisesRegex(ValueError, "reset away"):
            check.measure_loop(dry, actual, trace, blocks, rate, (0, 8))

    def test_bypass_comparison_distinguishes_three_history_models(self):
        rate = 48000
        source = [(0, 0)] * 4 + [(0.5, 0.5)] * 12 + [(-0.75, -0.75)] * 12 + [(0, 0)] * 8
        before, skipped, after = source[:10], source[10:20], source[20:]
        dry = b"".join(struct.pack("<ff", *pair) for pair in source)
        wet = check.playback.expected_wave(source)
        trace = {"playingTimeline": {
            "omitted": 0, "blocks": [[0, 0], [18, round(18 * check.CLAP_SECONDS_FACTOR / rate)]],
        }}
        for mode, tail in (
            ("continued", wet[20:]),
            ("suspended", check.playback.expected_wave(before + after)[10:]),
            ("reset", check.playback.expected_wave(after)),
        ):
            with self.subTest(mode=mode):
                raw = b"".join(struct.pack("<ff", *pair) for pair in wet[:10] + skipped + tail)
                report, _ = check.measure_bypass(dry, raw, trace, [[18, 0, 1]] * 2, rate, (10, 20), 1)
                self.assertIsNone(report["firstDifference"])
                self.assertEqual(report["bypass"]["observedDryProjectRange"], [10, 20])
                self.assertEqual(report["bypass"]["matchedHistory"], mode)

    def test_retained_timeline_replay_checks_bytes_without_original_binaries(self):
        self.check([[6, 0, 1], [4, 0, 1]])
        payload = json.loads(self.trace.read_bytes())
        payload["playingTimeline"] = {
            "omitted": 0, "blocks": [[0, 0], [6, round(6 * check.CLAP_SECONDS_FACTOR / 48000)]],
        }
        self.trace.write_text(json.dumps(payload), encoding="utf-8")
        receipt = check.verify_capture(self.dry, self.trace, self.pcm, self.root / "project",
                                       self.root / "host", self.root / "module", 48000, use_timeline=True)
        (self.root / "report.json").write_text(
            json.dumps({"status": "matched", "independentHosts": False, "captures": [receipt]}), encoding="utf-8",
        )
        sources = tuple(self.root / name for name in ("host", "module", "project"))
        bound, _ = retained.replay("timeline", self.root, sources=sources)
        self.assertEqual(bound["identityScope"], "supplied-host-module-project-matched")
        project = sources[-1]
        original = project.read_bytes()
        project.write_bytes(bytes([original[0] ^ 1]) + original[1:])
        with self.assertRaisesRegex(ValueError, "Supplied project bytes differ"):
            retained.replay("timeline", self.root, sources=sources)
        for name in ("project", "host", "module"):
            (self.root / name).unlink()
        report, files = retained.replay("timeline", self.root)
        self.assertEqual(report["status"], "evidence-matched")
        self.assertEqual(len(files), 4)
        with self.assertRaisesRegex(ValueError, "not a loop observation"):
            retained.replay("loop", self.root)
        before = self.pcm.read_bytes()
        self.pcm.write_bytes(bytes([before[0] ^ 1]) + before[1:])
        with self.assertRaisesRegex(ValueError, "differ from the recorded result"):
            retained.replay("timeline", self.root)
        self.pcm.write_bytes(before)
        payload["callbackPcm"]["file"] = "../output.f32"
        self.trace.write_text(json.dumps(payload), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "sidecar filename"):
            retained.replay("timeline", self.root)

    def test_retained_sample_rate_comparison_requires_same_stimulus_and_module(self):
        with wave.open(str(self.dry), "rb") as stream:
            stimulus = stream.readframes(stream.getnframes())

        def record(folder, rate, samples, module, host=None):
            folder.mkdir()
            dry, trace, pcm = (folder / name for name in ("dry.wav", "trace.json", "signal.f32"))
            with wave.open(str(dry), "wb") as stream:
                stream.setparams((2, 2, rate, 0, "NONE", "not compressed"))
                stream.writeframes(samples)
            signal = check.playback.expected_wave(list(struct.iter_unpack(
                "<ff", check.normalize_fixture(dry.read_bytes(), rate),
            )))
            pcm.write_bytes(b"".join(struct.pack("<ff", *frame) for frame in signal))
            trace.write_text(json.dumps({
                "sampleRate": rate,
                "callbackTiming": {"omitted": 0, "blocks": [[6, 0, 1], [4, 0, 1]]},
                "playingTimeline": {"omitted": 0,
                                    "blocks": [[0, 0], [6, round(6 * check.CLAP_SECONDS_FACTOR / rate)]]},
                "callbackPcm": {"file": pcm.name, "encoding": "float32-interleaved", "channels": 2,
                                "byteOrder": "little", "written": True, "frames": 10, "activationFrames": 10},
            }), encoding="utf-8")
            receipt = check.verify_capture(dry, trace, pcm, self.root / "project",
                                           host or self.root / "host", module, rate, use_timeline=True)
            (folder / "report.json").write_text(
                json.dumps({"status": "matched", "independentHosts": False, "captures": [receipt]}),
                encoding="utf-8",
            )
            return folder

        module = self.root / "module"
        first = record(self.root / "standard", 48000, stimulus, module)
        second = record(self.root / "alternate", 44100, stimulus, module)
        result = retained.compare_timelines(first, second)
        self.assertEqual([row["observation"]["sampleRateHz"] for row in result["captures"]], [44100, 48000])
        self.assertEqual(result, retained.compare_timelines(second, first))
        with self.assertRaisesRegex(ValueError, "different observed rates"):
            retained.compare_timelines(first, first)
        other_module = record(self.root / "other-module", 44100, stimulus, self.root / "project")
        with self.assertRaisesRegex(ValueError, "same recorded module bytes"):
            retained.compare_timelines(first, other_module)
        different = record(self.root / "other-stimulus", 44100, stimulus[:-4] + b"\x01\x00\x00\x00", module)
        with self.assertRaisesRegex(ValueError, "same input frames"):
            retained.compare_timelines(first, different)
        peer = record(self.root / "other-host", 48000, stimulus, module, host=self.root / "project")
        result = retained.compare_timelines(first, peer, compare_hosts=True)
        self.assertEqual(result["case"], "timeline-hosts")
        self.assertFalse(result["sameRecordedHost"])
        self.assertEqual(result, retained.compare_timelines(peer, first, compare_hosts=True))
        location = self.root / "retained-pair"
        self.assertEqual(result, retained.compare_timelines(first, peer, compare_hosts=True, retain=location))
        self.assertEqual(result, retained.compare_timelines(location / "first", location / "second", compare_hosts=True))
        first_sources = (self.root / "host", module, self.root / "project")
        peer_sources = (self.root / "project", module, self.root / "project")
        bound = retained.compare_timelines(first, peer, compare_hosts=True, retain=self.root / "bound-pair",
                                          first_sources=first_sources, second_sources=peer_sources)
        self.assertEqual([row["identityScope"] for row in bound["captures"]],
                         ["supplied-host-module-project-matched"] * 2)
        self.assertEqual(bound, retained.compare_timelines(peer, first, compare_hosts=True,
                                                           first_sources=peer_sources, second_sources=first_sources))
        for invalid_peer in (first, second):
            with self.assertRaisesRegex(ValueError, "distinct recorded hosts at the same observed rate"):
                retained.compare_timelines(first, invalid_peer, compare_hosts=True)


if __name__ == "__main__":
    unittest.main()
