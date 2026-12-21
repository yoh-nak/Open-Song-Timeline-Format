# SPDX-License-Identifier: MIT
"""Exercise the listening comparison with synthetic votes, never audience evidence."""
import base64
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
import wave

from pitch_edge_listen import (EDGES, FADE, HALF, RATE, evaluate, identity, make_key,
                               page, pairs, prepare)


class Listening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clips = prepare(SOURCE, RECORD)

    def setUp(self):
        self.key = make_key(self.clips)
        self.report = dict(format="pitch-edge-answers/1", session=identity(self.key),
                           answers=["same" if a == b else "A" if a == "trial" else "B"
                                    for _, a, b in self.key["order"]])

    def test_audio(self):
        with wave.open(str(SOURCE)) as src:
            for edge, center in zip(EDGES, (264600, 272328)):
                src.setpos(center-HALF)
                original = src.readframes(2*HALF)
                sections = []
                for name in ("baseline", "trial"):
                    with wave.open(io.BytesIO(self.clips[edge+"/"+name])) as wav:
                        self.assertEqual(wav.getparams()[:4], (1, 2, RATE, 35280))
                        first = wav.readframes(2*HALF)
                        self.assertEqual(wav.readframes(RATE//5), bytes(2*(RATE//5)))
                        self.assertEqual(wav.readframes(2*HALF), first)
                        self.assertEqual(first[:2] + first[-2:], bytes(4))
                        outside = slice(2*FADE, 2*HALF) if edge == "start" else slice(2*HALF, -2*FADE)
                        self.assertTrue(first[outside] == original[outside])
                        sections.append(first)
                left, right = sections
                self.assertFalse(left == right)
                self.assertTrue(left[:2*(HALF-441)] == right[:2*(HALF-441)])
                self.assertTrue(left[2*(HALF+441):] == right[2*(HALF+441):])

    def test_assignment(self):
        self.assertCountEqual(self.key["order"], pairs())
        content = page(self.key, self.clips)
        state = json.loads(content.split("const data = ")[1].split(";")[0])
        self.assertEqual(set(state), {"session", "trials", "audio"})
        self.assertEqual(state["session"], identity(self.key))
        for indices, (edge, a, b) in zip(state["trials"], self.key["order"], strict=True):
            for index, name in zip(indices, (a, b), strict=True):
                self.assertTrue(base64.b64decode(state["audio"][index]) == self.clips[edge+"/"+name])
        result = evaluate(self.key, self.report, self.clips)
        for edge in EDGES:
            self.assertEqual(result["preferences"][edge], {"trial": 2})
            self.assertEqual(result["identicalPairs"][edge], "same")
        self.report["answers"] = ["unsure"] * 6
        result = evaluate(self.key, self.report, self.clips)
        self.assertEqual(result["preferences"]["end"], {"unsure": 2})

    def test_reject(self):
        for patch in (dict(answers=[]), dict(answers=["same"]*5+["unknown"]), dict(extra=True),
                      dict(session="0"*64), dict(format="pitch-ratings/1")):
            with self.assertRaises(ValueError):
                evaluate(self.key, dict(self.report, **patch), self.clips)
        for item in ("order", "nonce", "clips", "replay"):
            altered = copy.deepcopy(self.key)
            altered[item] = None
            with self.assertRaises(ValueError):
                evaluate(altered, self.report, self.clips)
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "bad"
            bad.write_bytes(RECORD.read_bytes()+b" ")
            with self.assertRaisesRegex(ValueError, "pinned"):
                prepare(SOURCE, bad)
            with self.assertRaisesRegex(ValueError, "original"):
                prepare(bad, RECORD)


if __name__ == "__main__":
    SOURCE, RECORD = Path(sys.argv.pop(1)), Path(sys.argv.pop(1))
    unittest.main()
