"""Verify VST3 trace comparison without requiring a binary module."""

import json
from pathlib import Path
from struct import pack
from tempfile import TemporaryDirectory
import unittest

from check_vst3_note_trace import compare, read_capture
from check_stacked_note_daw import assess_vst3_traces
from check_vst3_native_identity import FRAMES, assess as assess_native
from check_vst3_address_fallback import reference_voice


class Vst3TraceTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.directory = Path(directory.name)

    def capture(self, name, events, omitted=0, *, project_start=0, project_end=None):
        path = self.directory / name
        path.write_text(json.dumps({"sampleRate": 48000, "omitted": omitted, "events": events}), encoding="utf-8")
        return read_capture(path, 48000, project_start=project_start, project_end=project_end)

    def note(self, **changes):
        return {"type": 0, "noteId": 17, "bus": 0, "channel": 0, "key": 69, "expressionTypeId": -1,
                "blockError": 0, "processMode": 2, "projectBlockFrame": 512, "offset": 13,
                "value": .75, **changes}

    def test_absolute_positions_ignore_block_partition_and_process_mode(self):
        offline = self.capture("offline.json", [self.note()])
        playback = self.capture("playback.json", [self.note(projectBlockFrame=480, offset=45, processMode=0)])
        self.assertEqual(compare([offline], [playback])["status"], "matched")
        self.assertEqual((offline["processModes"], playback["processModes"]), ([2], [0]))

    def test_time_and_address_changes_fail(self):
        offline = self.capture("offline.json", [self.note()])
        for change in ({"offset": 14}, {"noteId": 18}, {"blockError": 7}):
            with self.subTest(change=change):
                playback = self.capture("playback.json", [self.note(**change)])
                report = compare([offline], [playback])
                self.assertEqual(report["status"], "mismatch")
                self.assertEqual([d["code"] for d in report["diagnostics"]],
                                 ["vst3-trace-missing-in-playback", "vst3-trace-extra-in-playback"])

    def test_separate_activations_preserve_multiplicity(self):
        early = self.capture("early.json", [self.note(offset=0)])
        later = self.capture("late.json", [self.note(offset=200)])
        self.assertEqual(compare([early, later], [later, early])["status"], "matched")
        self.assertEqual(compare([early, later], [early, early])["status"], "mismatch")

    def test_position_and_completeness_are_required(self):
        with self.assertRaisesRegex(ValueError, "valid project positions"):
            self.capture("no-context.json", [self.note(projectBlockFrame=None)])
        with self.assertRaisesRegex(ValueError, "complete VST3 trace"):
            self.capture("truncated.json", [self.note()], omitted=1)
        with self.assertRaisesRegex(ValueError, "monotonic"):
            self.capture("rewound.json", [self.note(offset=200), self.note(offset=0)])

    def test_stopped_host_events_do_not_extend_a_scoped_timeline(self):
        first = self.note(blockFrame=12800, projectBlockFrame=0, offset=0)
        release = self.note(blockFrame=13312, projectBlockFrame=512, offset=13, type=1)
        after = self.note(blockFrame=13824, projectBlockFrame=0, offset=0, type=3)
        scoped = self.capture("scope.json", [first, release, after], project_end=1000)
        self.assertEqual([item["frame"] for item in scoped["events"]], [0, 525])
        self.assertEqual(scoped["excludedEvents"], 1)
        with self.assertRaisesRegex(ValueError, "disagrees with the activation clock"):
            self.capture("inner-rewind.json", [first, {**release, "projectBlockFrame": 0}], project_end=1000)
        with self.assertRaisesRegex(ValueError, "activation clock moves backwards"):
            self.capture("invalid-clock.json", [first, after, release], project_end=1000)

    def test_scoped_trace_supports_explicit_project_lead_in(self):
        first = self.note(blockFrame=12256, projectBlockFrame=11776, offset=224)
        release = self.note(blockFrame=16864, projectBlockFrame=16384, offset=416, type=1)
        captured = self.capture("lead-in.json", [first, release], project_start=12000, project_end=22000)
        self.assertEqual(captured["activationOriginFrame"], 480)
        self.assertEqual([event["frame"] for event in captured["events"]], [12000, 16800])
        with self.assertRaisesRegex(ValueError, "start frame"):
            self.capture("wrong-lead.json", [first, release], project_start=12001, project_end=22000)
        with self.assertRaisesRegex(ValueError, "activation clock"):
            self.capture("wrong-clock.json", [first, {**release, "blockFrame": 16865}],
                         project_start=12000, project_end=22000)

    def test_intended_gates_and_volume_use_vst3_note_id_and_bus(self):
        saved = {"projectIdentity": {"sha256": "example"}, "notes": [
            {"instanceId": "instrument", "pitch": 69, "channel": 0, "startFrame": 0, "endFrame": 4800},
            {"instanceId": "instrument", "pitch": 69, "channel": 1, "startFrame": 2400, "endFrame": 7200},
        ]}
        events = [
            self.note(projectBlockFrame=0, offset=0),
            self.note(projectBlockFrame=2400, offset=0, noteId=23, channel=1),
            self.note(projectBlockFrame=3600, offset=0, type=4, expressionTypeId=0, channel=-1, key=-1, value=.125),
            self.note(projectBlockFrame=4800, offset=0, type=1),
            self.note(projectBlockFrame=7200, offset=0, type=1, noteId=23, channel=1),
        ]
        capture = self.capture("volume.json", events)
        report = assess_vst3_traces(saved, 48000, {"instrument": capture}, (3600, 0, .125))
        self.assertEqual(report["status"], "matched")

        events[2].update(type=3, expressionTypeId=-1, noteId=23, channel=1, key=69, value=.5)
        capture = self.capture("pressure.json", events)
        report = assess_vst3_traces(saved, 48000, {"instrument": capture}, (3600, -1, .5))
        self.assertEqual([entry["code"] for entry in report["diagnostics"]], ["vst3-expression-target"])

    def test_live_native_identity_qualifies_intended_expression_and_pcm(self):
        events = [
            self.note(projectBlockFrame=0, offset=0, value=.5),
            self.note(projectBlockFrame=2400, offset=0, noteId=23, value=.75),
            self.note(projectBlockFrame=3600, offset=0, type=4, expressionTypeId=0, channel=-1, key=-1, value=.125),
            self.note(projectBlockFrame=4800, offset=0, type=1, value=0),
            self.note(projectBlockFrame=7200, offset=0, type=1, noteId=23, value=0),
        ]
        raw = bytearray()
        for frame in range(FRAMES):
            sample = reference_voice(frame, 0, 4800, .5, expression_gain=.5) + reference_voice(frame, 2400, 7200, .75)
            raw.extend(pack("<ff", sample, sample))
        pcm = bytes(raw)
        good = self.capture("native.json", events)
        self.assertEqual(assess_native(good, good, pcm, pcm, {})["status"], "verified")
        events[2]["noteId"] = 23
        wrong = self.capture("wrong-target.json", events)
        with self.assertRaisesRegex(ValueError, "vst3-expression-target"):
            assess_native(wrong, wrong, pcm, pcm, {})
        with self.assertRaisesRegex(ValueError, "PCM exceeds"):
            assess_native(good, good, bytes(len(pcm)), bytes(len(pcm)), {})

    def test_native_tuning_requires_the_correct_note_schedule_and_pitch(self):
        events = [
            self.note(projectBlockFrame=0, offset=0, value=.5),
            self.note(projectBlockFrame=2400, offset=0, noteId=23, value=.75),
            *(self.note(projectBlockFrame=frame, offset=0, type=4, expressionTypeId=2,
                        channel=-1, key=-1, value=value)
              for frame, value in ((3600, .55), (4200, .45), (4600, .5))),
            self.note(projectBlockFrame=4800, offset=0, type=1, value=0),
            self.note(projectBlockFrame=7200, offset=0, type=1, noteId=23, value=0),
        ]
        changes = ((3600, 880), (4200, 220), (4600, 440))

        def pcm(first_steps=(), second_steps=()):
            data = bytearray()
            for frame in range(FRAMES):
                value = (reference_voice(frame, 0, 4800, .5, frequency_steps=first_steps) +
                         reference_voice(frame, 2400, 7200, .75, frequency_steps=second_steps))
                data.extend(pack("<ff", value, value))
            return data

        expected = pcm(first_steps=changes)
        good = self.capture("tuning.json", events)
        self.assertTrue(assess_native(good, good, expected, expected, {}, tuning=True)["reopenedPcmExactlyEqual"])
        for wrong in (pcm(), pcm(second_steps=changes)):
            with self.assertRaisesRegex(ValueError, "PCM exceeds"):
                assess_native(good, good, wrong, wrong, {}, tuning=True)
        wrong = self.capture("wrong-tuning-note.json", [*events[:2], {**events[2], "noteId": 23}, *events[3:]])
        with self.assertRaisesRegex(ValueError, "native IDs"):
            assess_native(wrong, wrong, expected, expected, {}, tuning=True)
        wrong = self.capture("wrong-tuning-frame.json", [*events[:2], {**events[2], "offset": 1}, *events[3:]])
        with self.assertRaisesRegex(ValueError, "three authored frames"):
            assess_native(wrong, wrong, expected, expected, {}, tuning=True)
