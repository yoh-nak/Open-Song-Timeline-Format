"""Exercise the overlap diagnostic independently of a DAW installation."""

import unittest
from hashlib import sha256
import json

from check_stacked_note_daw import assess, assess_clap_traces, assess_expression, assess_saved_notes


def stereo(frames):
    return 48000, tuple(sample for value in frames for sample in (value, -value)), {}, "float32"


class StackedNoteTests(unittest.TestCase):
    first = stereo([.125, .125, .0625, 0, 0, 0, 0])
    second = stereo([0, .25, .25, .25, .25, .125, 0])
    stacked = stereo([.125, .375, .3125, .25, .25, .125, 0])
    early_release = stereo([.125, .375, .3125, 0, 0, 0, 0])

    def test_overlapping_notes_and_reload(self):
        report = assess(self.first, self.second, self.stacked, self.stacked, 2, 5, 1)
        self.assertEqual(report["diagnostics"], [])
        self.assertTrue(report["reopenSamplesExactlyEqual"])

    def test_saved_notes_record_distinct_ids_separately_from_runtime_delivery(self):
        project = b"example saved receiver project"
        waveform = assess(self.first, self.second, self.stacked, self.stacked, 2, 5, 1)
        receipt = {
            "format": "OSTF-DAWSavedStackedNotes-1", "hostBuild": "Reference fixture",
            "projectIdentity": {"sha256": sha256(project).hexdigest(), "byteLength": len(project)},
            "sampleRateHz": 48000,
            "exports": {name: waveform["artifacts"][name]["identity"] for name in ("stacked", "reopened")},
            "notes": [
                {"pitch": 69, "channel": 0, "startFrame": 0, "endFrame": 2, "instanceId": "voice", "noteId": "a"},
                {"pitch": 69, "channel": 1, "startFrame": 1, "endFrame": 5, "instanceId": "voice", "noteId": "b"},
            ],
        }
        report = assess_saved_notes(project, receipt, waveform, 2, 5)
        self.assertTrue(report["observedDistinctNoteIds"])
        self.assertEqual(report["observedInstanceCount"], 1)
        self.assertEqual(report["runtimeNoteIdDelivery"], "unverified")
        for note in receipt["notes"]:
            del note["noteId"]
        self.assertFalse(assess_saved_notes(project, receipt, waveform, 2, 5)["observedDistinctNoteIds"])
        with self.assertRaisesRegex(ValueError, "project identity differs"):
            assess_saved_notes(project + b"changed", receipt, waveform, 2, 5)
        with self.assertRaisesRegex(ValueError, "checked WAV exports"):
            assess_saved_notes(project, {**receipt, "exports": {}}, waveform, 2, 5)

    def test_exact_reload_can_preserve_a_bad_release(self):
        report = assess(self.first, self.second, self.early_release, self.early_release, 2, 5, 1)
        self.assertIn({"code": "note-release-not-independent", "frame": 3, "channel": "left"},
                      report["diagnostics"])
        self.assertTrue(report["reopenSamplesExactlyEqual"])

    def test_reload_drift_is_reported_separately(self):
        report = assess(self.first, self.second, self.stacked, self.early_release, 2, 5, 1)
        self.assertEqual(report["diagnostics"], [{"code": "reopen-pcm-mismatch", "frame": 3, "channel": "left"}])

    def test_silent_solo_does_not_pass_as_a_held_note(self):
        with self.assertRaisesRegex(ValueError, "solo controls"):
            assess(self.first, stereo([0] * 7), self.stacked, self.stacked, 2, 5, 1)

    def test_expression_changes_only_the_target_voice_and_survives_reopen(self):
        expected = stereo([.125, .3125, .28125, .25, .25, .125, 0])
        report = assess_expression(self.first, self.second, expected, expected, 1, .5, 2)
        self.assertEqual(report["diagnostics"], [])
        self.assertTrue(report["reopenSamplesExactlyEqual"])

    def test_untargeted_and_lost_expression_are_reported(self):
        both = stereo([.125, .1875, .15625, .125, .125, .0625, 0])
        report = assess_expression(self.first, self.second, both, self.stacked, 1, .5, 2)
        self.assertEqual(report["diagnostics"], [
            {"code": "note-expression-mismatch", "output": "expressed", "frame": 1, "channel": "left"},
            {"code": "note-expression-mismatch", "output": "reopened", "frame": 1, "channel": "left"},
        ])

    def test_expression_requires_distinct_solo_controls(self):
        with self.assertRaisesRegex(ValueError, "distinct solo"):
            assess_expression(self.first, self.first, self.stacked, self.stacked, 1, .5, 2)


class ClapTraceTests(unittest.TestCase):
    saved = {
        "projectIdentity": {"sha256": "fixture", "byteLength": 0},
        "notes": [
            {"instanceId": "voice", "startFrame": 0, "endFrame": 4800, "channel": 0, "pitch": 69},
            {"instanceId": "voice", "startFrame": 2400, "endFrame": 7200, "channel": 1, "pitch": 69},
        ],
    }

    @staticmethod
    def event(frame, kind, note_id, channel, expression=-1, value=0):
        return {"frame": 192000 + frame, "type": kind, "noteId": note_id, "port": 0,
                "channel": channel, "key": 69, "expression": expression, "value": value}

    def assess(self, events, omitted=0):
        capture = json.dumps({"sampleRate": 48000, "omitted": omitted, "events": events}).encode()
        return assess_clap_traces(self.saved, 48000, {"voice": (192000, capture)}, (3600, 6, .25))

    def test_distinct_notes_and_expression_at_export_relative_frames(self):
        report = self.assess([self.event(0, 0, 23, 0), self.event(2400, 0, 91, 1),
                              self.event(3600, 4, 23, 0, 6, .25), self.event(4800, 1, 23, 0),
                              self.event(7200, 1, 91, 1)])
        self.assertEqual(report["status"], "matched")
        self.assertEqual([gate["noteId"] for gate in report["gates"]], [23, 91])

    def test_early_release_channel_collapse_and_wrong_expression_are_independent(self):
        report = self.assess([self.event(0, 0, 0, 0), self.event(2400, 1, 0, 0),
                              self.event(2400, 0, 1, 0), self.event(3600, 4, 1, 0, 6, .25),
                              self.event(4800, 1, 1, 0)])
        self.assertEqual([item["code"] for item in report["diagnostics"]], [
            "clap-note-release-frame", "clap-note-channel", "clap-note-release-frame", "clap-expression-target",
        ])

    def test_wildcard_off_and_truncated_capture_cannot_prove_note_identity(self):
        events = [self.event(0, 0, 23, 0), self.event(2400, 0, 91, 1),
                  self.event(3600, 4, 23, 0, 6, .25), self.event(4800, 1, -1, -1),
                  self.event(7200, 1, 91, 1)]
        self.assertIn("clap-note-off-not-addressed", [item["code"] for item in self.assess(events)["diagnostics"]])
        with self.assertRaisesRegex(ValueError, "omission count"):
            self.assess(events, omitted=1)

    def test_clap_transport_uses_seconds_and_offset_independent_of_first_note(self):
        events = [self.event(0, 0, 23, 0), self.event(2400, 0, 91, 1),
                  self.event(4800, 1, 23, 0), self.event(7200, 1, 91, 1)]
        for event, frame in zip(events, (0, 2400, 4800, 7200), strict=True):
            # Model a transport update eight frames before each event except the first.
            delta = min(frame, 8)
            event.update(transportFlags=20, transportSecondsQ31=round((frame-delta)*2**31/48000),
                         transportOffset=23, offset=23 + delta)

        def report():
            capture = json.dumps({"sampleRate": 48000, "omitted": 0, "events": events}).encode()
            return assess_clap_traces(self.saved, 48000, {"voice": ("transport", capture)})

        self.assertEqual(report()["status"], "matched")
        events[0]["offset"] += 8
        self.assertEqual(report()["diagnostics"][0]["actual"], 8)
        events[0]["transportFlags"] = 16
        with self.assertRaisesRegex(ValueError, "playing CLAP seconds timeline"):
            report()
