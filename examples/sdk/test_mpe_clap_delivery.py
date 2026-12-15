"""Check that the MPE observer distinguishes channel and order loss."""

from importlib import import_module
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

delivery = import_module("check-mpe-clap-delivery")
compare = delivery.compare


class MpeClapDeliveryTests(unittest.TestCase):
    plan = [
        (0, "first", "initial-pressure", [0xd1, 0]),
        (0, "first", "note-on", [0x91, 69, 64]),
        (2400, "second", "initial-pressure", [0xd2, 0]),
        (2400, "second", "note-on", [0x92, 69, 96]),
        (3600, "first", "pressure", [0xd1, 32]),
        (4800, "first", "note-off", [0x81, 69, 0]),
        (7200, "second", "note-off", [0x82, 69, 0]),
    ]

    def fixture(self, plan=None):
        return {"sampleRate": 48000, "omitted": 0, "events": [
            {"type": 10, "port": 0, "midi": (message + [0])[:3], "offset": 0, "transportOffset": 0,
             "transportFlags": 20, "transportSecondsQ31": round(frame * 2**31 / 48000)}
            for frame, _, _, message in (self.plan if plan is None else plan)
        ]}

    def test_exact_route(self):
        self.assertEqual(compare(self.plan, self.fixture(), 48000)["status"], "matched")

    def test_loop_preflight_separates_held_notes_and_tails_at_half_open_boundaries(self):
        ready = delivery.preflight_loop(self.plan, 0, 7680, 480)
        self.assertEqual(ready["status"], "ready")
        # A Note Off at the exclusive end would be skipped by the loop.
        held = delivery.preflight_loop(self.plan, 0, 7200, 480)
        self.assertEqual(held["diagnostics"], [{
            "code": "mpe-loop-held-note", "boundary": "end", "frame": 7200,
            "noteId": "second", "noteOnFrame": 2400, "noteOffFrame": 7200,
        }])
        # At the new start, the first note is inside its tail and the second is held.
        cut_start = delivery.preflight_loop(self.plan, 4801, 7680, 480)
        self.assertEqual([(item["code"], item["boundary"], item["noteId"]) for item in cut_start["diagnostics"]],
                         [("mpe-loop-release-tail", "start", "first"), ("mpe-loop-held-note", "start", "second")])
        self.assertEqual(cut_start["diagnostics"][0]["tailEndFrameExclusive"], 5280)
        unknown = delivery.preflight_loop(self.plan, 0, 9000, None)
        self.assertEqual({item["code"] for item in unknown["diagnostics"]}, {"mpe-loop-tail-unknown"})
        self.assertEqual(delivery.preflight_loop(self.plan, 7680, 9000, 480)["status"], "ready")
        with self.assertRaisesRegex(ValueError, "half-open"):
            delivery.preflight_loop(self.plan, 9000, 9000, 480)

    def test_loop_cycles_require_both_clocks_and_the_exact_cycle(self):
        def capture():
            trace = self.fixture()
            trace["events"] = [
                {**event, "transportFlags": 20 | 64, "frame": 10000 + cycle * 8192 + row[0]}
                for cycle in range(2)
                for row, event in zip(self.plan, self.fixture()["events"])
            ]
            return trace

        report = delivery.compare_loop_cycles(self.plan, capture(), 48000, 8192, 2)
        self.assertEqual(report["status"], "matched")
        self.assertEqual([row["activationStartFrame"] for row in report["cycles"]], [10000, 18192])
        self.assertEqual(delivery.compare_loop_cycles(self.plan, capture(), 48000, 8192, 3)["diagnostics"][0]["code"],
                         "mpe-loop-cycle-count")
        shifted = capture()
        for event in shifted["events"][len(self.plan):]:
            event["frame"] += 1
        self.assertEqual(delivery.compare_loop_cycles(self.plan, shifted, 48000, 8192, 2)["diagnostics"][0]["code"],
                         "mpe-loop-boundary-spacing")
        extra = capture()
        extra["events"].insert(9, dict(extra["events"][8]))
        report = delivery.compare_loop_cycles(self.plan, extra, 48000, 8192, 2)
        self.assertEqual(report["diagnostics"][0]["code"], "mpe-message-sequence")
        self.assertEqual(report["diagnostics"][0]["cycle"], 2)
        linear = capture()
        linear["events"][0]["transportFlags"] = 20
        with self.assertRaisesRegex(ValueError, "loop active"):
            delivery.compare_loop_cycles(self.plan, linear, 48000, 8192, 2)

    def test_repartition_requires_observed_offsets_to_change_without_moving_packets(self):
        original = self.fixture()
        repartitioned = self.fixture()
        for event in repartitioned["events"][2:4]:
            event["offset"] = 96
            event["transportSecondsQ31"] = round((2400 - 96) * 2**31 / 48000)
        before = compare(self.plan, original, 48000, include_block_offsets=True)
        after = compare(self.plan, repartitioned, 48000, include_block_offsets=True)
        before["audio"] = after["audio"] = {"decodedFloat32Sha256": "same"}
        self.assertEqual(after["eventBlockOffsets"], [0, 0, 96, 96, 0, 0, 0])
        self.assertEqual(delivery.compare_reopen(before, after, require_repartition=True), {
            "status": "matched", "identicalEvents": True, "identicalDecodedPcm": True,
            "differentEventBlockOffsets": True,
        })
        self.assertEqual(delivery.compare_reopen(before, before, require_repartition=True)["status"], "refused")
        repartitioned["events"][2]["offset"] -= 1
        moved = compare(self.plan, repartitioned, 48000, include_block_offsets=True)
        moved["audio"] = after["audio"]
        self.assertEqual(delivery.compare_reopen(before, moved, require_repartition=True)["status"], "refused")

    def test_schedule_export_and_refusal_of_reordered_reuse(self):
        here = Path(__file__).resolve().parent

        def run(script, *args):
            return subprocess.run([sys.executable, "-B", str(here / script), *map(str, args)],
                                  capture_output=True, check=False)

        with TemporaryDirectory() as directory:
            root = Path(directory)
            prepared = root / "plan"
            result = run("check-mpe-adoption.py", prepared)
            self.assertEqual(result.returncode, 0, result.stderr)
            result = run("check-mpe-clap-delivery.py", prepared, "--export-schedule")
            self.assertEqual(result.returncode, 0, result.stderr)
            schedule_file = root / "schedule.json"
            schedule_file.write_bytes(result.stdout)
            schedule = json.loads(result.stdout)
            events = schedule["events"]
            self.assertEqual([(row["frame"], row["kind"]) for row in events[5:8]], [
                (4096, "note-off"), (4096, "initial-pressure"), (4096, "note-on"),
            ])
            plan = [(row["frame"], row["noteId"], row["kind"], row["message"]) for row in events]
            trace_file = root / "trace.json"
            trace_file.write_text(json.dumps(self.fixture(plan)), encoding="utf-8")
            invocation = ("check-mpe-clap-delivery.py", prepared, schedule_file, trace_file, "--ordered-schedule")
            verified = run(*invocation)
            self.assertEqual(verified.returncode, 0, verified.stdout)
            receipt = json.loads(verified.stdout)
            self.assertIn("scheduleSha256", receipt)
            self.assertNotIn("midiSha256", receipt)
            events[5], events[6] = events[6], events[5]
            schedule_file.write_text(json.dumps(schedule, indent=2) + "\n", encoding="utf-8")
            refused = run(*invocation)
            self.assertEqual(refused.returncode, 1, refused.stdout)
            self.assertIn("differs from the verified order", json.loads(refused.stdout)["diagnostics"][0]["reason"])

    def test_project_start_is_explicit_for_a_shifted_capture(self):
        offset = 12000
        trace = self.fixture()
        for event in trace["events"]:
            event["transportSecondsQ31"] += round(offset * 2**31 / 48000)
        self.assertEqual(compare(self.plan, trace, 48000, offset)["status"], "matched")
        self.assertEqual(compare(self.plan, trace, 48000)["status"], "refused")

    def test_timing_period_and_processing_errors_are_distinct_from_packet_conformance(self):
        timing = {"callbackTiming": {"omitted": 0, "blocks": [[480, 10_000_000, 1], [240, 5_000_001, 0]]}}
        result = delivery.compare_callback_timing(timing, 48000)
        self.assertEqual(result["status"], "refused")
        self.assertEqual(result["byBlockFrames"][480]["overPeriod"], 0)
        self.assertEqual(result["byBlockFrames"][240]["overPeriod"], 1)
        self.assertEqual(result["byBlockFrames"][240]["processErrors"], 1)
        timing["callbackTiming"]["omitted"] = 1
        with self.assertRaisesRegex(ValueError, "complete callback timing"):
            delivery.compare_callback_timing(timing, 48000)

    def test_channel_flattening_and_reordered_initialization(self):
        trace = self.fixture()
        events = trace["events"]
        events[0], events[1] = events[1], events[0]
        for event in events:
            event["midi"][0] &= 0xf0
        report = compare(self.plan, trace, 48000)
        self.assertEqual(report["status"], "refused")
        self.assertEqual(report["diagnostics"][0]["firstDivergentIndex"], 0)
        self.assertEqual([row["kind"] for row in report["diagnostics"][1:]], ["note-on", "note-on", "pressure"])

    def test_incomplete_trace_is_invalid(self):
        trace = self.fixture()
        trace["omitted"] = 1
        with self.assertRaisesRegex(ValueError, "complete CLAP trace"):
            compare(self.plan, trace, 48000)

    def test_channel_reuse_pressure_moved_before_release(self):
        plan = self.plan[:6] + [
            (4800, "third", "initial-pressure", [0xd1, 0]),
            (4800, "third", "note-on", [0x91, 69, 70]),
            self.plan[-1],
            (9600, "third", "note-off", [0x81, 69, 0]),
        ]
        trace = self.fixture(plan)
        self.assertEqual(compare(plan, trace, 48000)["status"], "matched")
        trace["events"][5], trace["events"][6] = trace["events"][6], trace["events"][5]
        self.assertEqual(compare(plan, trace, 48000)["diagnostics"][-1], {
            "code": "mpe-reuse-pressure-before-release", "sourceFrame": 4800, "channel": 1,
            "releasedNoteId": "first", "nextNoteId": "third",
        })

    def test_reuse_control_preserves_the_canonical_plan(self):
        plan = [(frame, "note", "event", [0x91, 69, 64])
                for frame in (0, 0, 2048, 2048, 3072, 4096, 4096, 4096, 6144, 8192)]
        control = delivery.delay_reuse_for_control(plan)
        self.assertEqual([frame for frame, *_ in control], [0, 0, 2048, 2048, 3072, 4096, 4097, 4097, 6144, 8192])
        self.assertEqual([row[1:] for row in control], [row[1:] for row in plan])
        self.assertEqual([row[0] for row in plan[5:8]], [4096, 4096, 4096])

    def test_reopen_requires_two_accepted_captures_with_identical_pcm_and_events(self):
        before = {"status": "matched", "observed": ["midi"],
                  "audio": {"decodedFloat32Sha256": "same", "wave": {"sha256": "original"}}}
        after = {**before, "audio": {"decodedFloat32Sha256": "same", "wave": {"sha256": "different"}}}
        self.assertEqual(delivery.compare_reopen(before, after), {
            "status": "matched", "identicalEvents": True, "identicalDecodedPcm": True,
        })
        for changed in ({"status": "refused"}, {"observed": []},
                        {"audio": {"decodedFloat32Sha256": "different"}}):
            with self.subTest(changed=changed):
                self.assertEqual(delivery.compare_reopen(before, {**after, **changed})["status"], "refused")

    def test_muted_prefix_requires_exact_silence_and_exact_continuation(self):
        target = 3120
        samples = [0.0] * (10240 * 2)
        continuous = delivery.compare_reference_samples(samples, False, 0, seek_frame=target)
        before = {"status": "matched", "observed": ["midi"], "audio": continuous}

        def compare_masked_capture():
            audio = delivery.compare_reference_samples(samples, False, 0, seek_frame=target, mute_before_seek=True)
            after = {**before, "audio": audio, "status": audio["status"]}
            return delivery.compare_reopen(before, after, seek_frame=target), audio

        result, _ = compare_masked_capture()
        self.assertEqual(result, {"status": "matched", "identicalEvents": True, "seekFrame": target,
                                  "identicalContinuationPcm": True, "mutedPrefix": True})
        # A single below-tolerance sample in the prefix is still an output leak.
        samples[2 * target - 1] = 2 ** -24
        result, audio = compare_masked_capture()
        self.assertEqual(result["status"], "refused")
        self.assertEqual(audio["firstAudiblePrefixFrame"], target - 1)
        self.assertTrue(result["identicalContinuationPcm"])
        # A below-tolerance suffix error must still fail exact continuation.
        samples[2 * target - 1] = 0
        samples[2 * target] = 2 ** -24
        result, audio = compare_masked_capture()
        self.assertEqual(audio["status"], "matched")
        self.assertEqual(result["status"], "refused")
        self.assertFalse(result["identicalContinuationPcm"])

    def test_gain_requires_exact_score_and_verified_bound_instrument(self):
        package = import_module("check-instrument-preset-transfer").package
        score = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
        plugin = "org.ostf.portable-dsp.sine-mpe-reference"
        state = b"PDSP\x01\x00\x00\x00" + struct.pack("<f", 0.5)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "instrument.ostfp"
            path.write_bytes(package(score, state, plugin))
            self.assertEqual(delivery.bound_reference_gain(path, score)["gain"], 0.5)
            with self.assertRaisesRegex(ValueError, "different Score"):
                delivery.bound_reference_gain(path, score + b"\n")
            path.write_bytes(package(score, state, "example.other-instrument"))
            with self.assertRaisesRegex(ValueError, "Expected a bound state"):
                delivery.bound_reference_gain(path, score)
            path.write_bytes(package(score, state, plugin, member_bytes=state[:-1] + b"\x00"))
            with self.assertRaises(delivery.SdkError) as rejected:
                delivery.bound_reference_gain(path, score)
            self.assertEqual(rejected.exception.diagnostic.code, "SDK.INVALID_MANIFEST")

    def test_required_preset_binds_saved_and_reopened_native_state(self):
        package = import_module("check-instrument-preset-transfer").package
        score = Path(__file__).with_name("stacked-notes.ostf").read_bytes()
        plugin = "org.ostf.portable-dsp.sine-mpe-reference"
        state = b"PDSP\x01\x00\x00\x00" + struct.pack("<f", 0.5)
        alternate = state[:-4] + struct.pack("<f", 1)
        with TemporaryDirectory() as directory:
            archive, preset, saved, reopened = (Path(directory) / name for name in (
                "instrument.ostfp", "preset.bin", "saved.bin", "reopened.bin",
            ))
            archive.write_bytes(package(score, state, plugin, required_preset=state))
            for path in (preset, saved, reopened):
                path.write_bytes(state)
            verified = delivery.bound_reference_gain(archive, score, preset, (saved, reopened))
            self.assertEqual(verified["gain"], 0.5)
            self.assertEqual(verified["savedStateSha256"], verified["suppliedPreset"]["sha256"])
            self.assertEqual(verified["reopenedStateSha256"], verified["suppliedPreset"]["sha256"])
            for path, reason in ((preset, "SDK.STALE_ARTIFACT"), (saved, "saved host state differs"),
                                 (reopened, "reopened host state differs")):
                with self.subTest(path=path.name), self.assertRaisesRegex(ValueError, reason):
                    path.write_bytes(alternate)
                    try:
                        delivery.bound_reference_gain(archive, score, preset, (saved, reopened))
                    finally:
                        path.write_bytes(state)
