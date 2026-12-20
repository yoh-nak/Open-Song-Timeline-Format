# SPDX-License-Identifier: MIT
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import wave

from analysis import EXTENDED, analyze, apply, identity, propose, request, validate
from fixture import write


class TestBlocks(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.wav = Path(folder.name)/"audio.wav"

    def test_long_selection(self):
        worker = os.environ["OSTF_LOUDNESS_EXE"]
        start = 37
        count = 240017
        pcm = [0]*(start+count+131)
        expected = list(range(start+24000, start+count, 24000))[:-1]
        for frame in expected + [start+192960]:
            pcm[frame:frame+96] = [20000]*96
        write(self.wav, pcm, 48000)
        req = request(self.wav, start=start, budget=count, contract=EXTENDED)
        result = analyze(req, self.wav, worker, block_frames=317)
        self.assertEqual(result, analyze(req, self.wav, worker, block_frames=192000))
        self.assertEqual(result["processed"], [start, start+count])
        rows = result["observations"]
        hits = [row for row in rows if row["kind"] == "onset"]
        self.assertEqual([row["value"] for row in hits], expected)
        self.assertEqual(rows[-2]["value"], 120)
        self.assertIsNotNone(rows[-1]["value"])
        self.assertEqual(result["coverage"]["pitch"]["analyzed"], [start, start+117*2048])
        self.assertEqual(result["coverage"]["onset"]["unanalyzed"][-1],
                         dict(frames=[start+count, len(pcm)], reason="budget"))
        proposal = propose(result, [hits[-1]["id"], rows[-2]["id"], rows[-1]["id"]])
        layer = apply(result, proposal, identity(proposal), self.wav, worker)
        self.assertEqual(layer["contract"], EXTENDED)
        self.assertEqual(layer["edits"], proposal["edits"])
        result["request"]["contract"] = result["contract"] = "audio-analysis/1"
        with self.assertRaises(ValueError):
            validate(result)

    def test_single_frames_stereo(self):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((2, 2, 24000, 0, "NONE", ""))
            w.writeframes(b"\0\0\0\0"*247 + b"\0\0\0@"*48 + b"\0\0\0\0"*3950)
        req = request(self.wav, start=7, channel=1)
        result = analyze(req, self.wav, None, block_frames=1)
        self.assertEqual(result, analyze(req, self.wav, None, block_frames=8192))
        self.assertEqual([e["value"] for e in result["observations"] if e["kind"] == "onset"], [247])
        validate(result)

    def test_bounds(self):
        write(self.wav, [0]*50, 44100)
        for contract, limit in [("audio-analysis/1", 192000), (EXTENDED, 1920000)]:
            request(self.wav, contract=contract, budget=limit)
            with self.assertRaises(ValueError):
                request(self.wav, contract=contract, budget=limit+1)
        for bad in (True, 0, 192001):
            with self.assertRaises(ValueError):
                analyze(request(self.wav), self.wav, None, block_frames=bad)
