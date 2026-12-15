"""Check the bounded score-to-VST3 tuning projection and its refusal diagnostics."""

from importlib import import_module
import json
from pathlib import Path
from struct import iter_unpack
import unittest


reference = import_module("prepare-vst3-score-tuning")
SCORE = Path(__file__).with_name("stacked-tuning.ostf").read_bytes()


class Vst3ScoreTuningTests(unittest.TestCase):
    def prepare(self, score=SCORE, bend_range=6):
        return reference.prepare(score, "lead", "stacked", bend_range)

    def modified(self, update):
        score = json.loads(SCORE)
        update(score["tracks"][0]["clips"][0])
        return json.dumps(score).encode()

    def test_uses_source_tempo_change_and_explicit_note_identity(self):
        state, report = self.prepare()
        self.assertEqual(state[:12], b"OSTFTUN1\x07\x00\x00\x00")
        records = list(iter_unpack("<IHBBd", state[12:]))
        self.assertEqual([r[:4] for r in records],
                         [(0, 1, 0, 69), (2400, 2, 0, 69), (3600, 1, 2, 69), (4200, 1, 2, 69),
                          (4520, 1, 2, 69), (4680, 1, 1, 69), (6600, 2, 1, 69)])
        self.assertEqual([r[4] for r in records[2:5]], [.525, .475, .5])
        self.assertEqual([e["sourceNoteId"] for e in report["events"][2:5]], ["first-a"] * 3)
        self.assertEqual(self.prepare(), (state, report))

    def test_channel_wide_bend_refuses_before_exporting(self):
        score = self.modified(lambda clip: clip["midiEvents"][0].pop("targetNoteId"))
        with self.assertRaises(reference.ProjectionRefused) as caught:
            self.prepare(score)
        self.assertEqual(caught.exception.diagnostic["code"], "REFERENCE.TUNING_CONTROL_UNSUPPORTED")
        self.assertEqual(caught.exception.diagnostic["targetId"], "up")

    def test_outside_gate_and_excessive_frequency_refuse(self):
        score = self.modified(lambda clip: clip["midiEvents"][2].update(start=960))
        with self.assertRaises(reference.ProjectionRefused) as caught:
            self.prepare(score)
        self.assertEqual(caught.exception.diagnostic["code"], "REFERENCE.TUNING_OUTSIDE_GATE")
        with self.assertRaises(reference.ProjectionRefused) as caught:
            self.prepare(bend_range=120)
        self.assertEqual(caught.exception.diagnostic["code"], "REFERENCE.TUNING_ABOVE_NYQUIST")


if __name__ == "__main__":
    unittest.main()
