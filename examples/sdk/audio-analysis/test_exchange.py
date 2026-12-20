# SPDX-License-Identifier: MIT
import json
import math
import os
from copy import deepcopy
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from analysis import analyze, apply, compare, identity, load, propose, request
from fixture import generate, write


class TestExchange(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.worker = os.environ["OSTF_LOUDNESS_EXE"]
        tmp = TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        cls.folder = cls.root/"fixture"
        cls.truth = generate(cls.folder, 44100)
        cls.wav = cls.folder/"mix.wav"
        cls.score = cls.folder/"guide.ostf"
        cls.req = load(cls.folder/"request.json")
        cls.report = analyze(cls.req, cls.wav, cls.worker, cls.score, block_frames=317)

    def test_reference(self):
        rows = self.report["observations"]
        hits = [e for e in rows if e["kind"] == "onset"]
        self.assertEqual([e["value"] for e in hits], [n["frames"][0] for n in self.truth["notes"]])
        self.assertTrue(all(e["confidence"] is None for e in hits))
        self.assertEqual(rows[-2]["value"], 120)
        self.assertEqual(rows[-2]["confidence"]["score"], 1)
        self.assertIsNone(rows[-1]["confidence"])
        self.assertGreater(rows[-1]["evidence"]["gatedBlocks"], 0)
        for note in self.truth["notes"]:
            stable = [e for e in rows if e["kind"] == "pitch" and e["frames"][0] >= note["frames"][0]+1024
                      and e["frames"][1] <= note["frames"][1]-512]
            self.assertTrue(stable)
            for e in stable:
                self.assertLess(abs(1200*math.log2(e["value"]/note["pitchHz"])), 5)
                self.assertEqual(e["confidence"]["score"], e["evidence"]["periodicity"])

    def test_all_kinds_review_and_replay(self):
        ids = [next(e["id"] for e in self.report["observations"] if e["kind"] == k and e["value"] is not None)
               for k in ("pitch", "onset", "tempo", "loudness")]
        original = (self.wav.read_bytes(), self.score.read_bytes(), identity(self.report))
        plan = propose(self.report, ids)
        with self.assertRaises(ValueError):
            apply(self.report, plan, "", self.wav, self.worker, self.score)
        layer = apply(self.report, plan, identity(plan), self.wav, self.worker, self.score)
        self.assertEqual([e["operation"] for e in layer["edits"]],
                         ["pitch-guide","attack-marker","tempo-guide","gain-guide"])
        self.assertEqual(layer["stage"], "guide-layer")
        self.assertEqual(original, (self.wav.read_bytes(), self.score.read_bytes(), identity(self.report)))
        plan["edits"][0]["hz"] = 1
        with self.assertRaises(ValueError):
            apply(self.report, plan, identity(plan), self.wav, self.worker, self.score)

    def test_short_silence_and_budget(self):
        path = self.root/"silent.wav"
        write(path, [0]*30000, 48000)
        result = analyze(request(path, start=37, end=25000, budget=19207), path, self.worker)
        self.assertEqual(result["processed"], [37,19244])
        self.assertIsNone(result["sourceTicks"])
        self.assertEqual(result["coverage"]["loudness"]["unanalyzed"],
                         [dict(frames=[19237,19244],reason="incomplete-window"),
                          dict(frames=[19244,25000],reason="budget")])
        self.assertTrue(all(e["value"] is None for e in result["observations"]))
        with self.assertRaises(ValueError):
            propose(result, [result["observations"][0]["id"]])
        tiny = analyze(request(path, start=5, end=6), path, self.worker)
        self.assertFalse(tiny["observations"])
        for item in tiny["coverage"].values():
            self.assertEqual(item["analyzed"], [5,5])
            self.assertEqual(item["unanalyzed"][0]["frames"], [5,6])

    def test_tempo_change_and_origin(self):
        core = load(self.score)
        core["timeline"]["tempoChanges"].append(dict(at=480,bpm=60))
        score = self.root/"change.ostf"
        score.write_text(json.dumps(core))
        # At 120 BPM from tick 240, frame 11025 reaches tick 480.
        req = request(self.wav, start=11024, end=11026, score=score, origin=240)
        result = analyze(req, self.wav, self.worker, score)
        def at(f):
            return Fraction(*map(int,result["sourceTicks"][str(f)]))
        self.assertEqual(at(11024), 480-Fraction(960,44100))
        self.assertEqual(at(11026), 480+Fraction(480,44100))
        with self.assertRaises(ValueError):
            analyze(req, self.wav, self.worker, self.score)

    def test_stale_or_mismatched(self):
        req = request(self.wav, start=1000, end=5000)
        copy = self.root/"changed.wav"
        data = bytearray(self.wav.read_bytes())
        data[-1] ^= 1
        copy.write_bytes(data)
        with self.assertRaises(ValueError):
            analyze(req, copy, self.worker)
        req["conditions"]["onset"]["floor"] = 0
        with self.assertRaises(ValueError):
            analyze(req, self.wav, self.worker)
        self.assertTrue(all(d["delta"] in (0,None) for d in compare(self.report, deepcopy(self.report))))
        for key in ("processed","coverage","sourceTicks","pcmF32LeSha256"):
            with self.assertRaises(ValueError):
                compare(self.report, self.report | {key: None})

    def test_contract_and_confidence(self):
        spec = load(Path(__file__).with_name("contract-v1.json"))
        self.assertEqual(spec["profile"], self.req["conditions"])
        for key, obj in (("request", self.req), ("analysis", self.report)):
            self.assertEqual(set(spec[key]["required"]), set(obj))
        invalid = deepcopy(self.report)
        invalid["observations"][-1]["confidence"] = dict(score=1,metric="certain")
        with self.assertRaises(ValueError):
            propose(invalid, [invalid["observations"][-1]["id"]])
        with self.assertRaises(ValueError):
            compare(invalid, invalid)

    def test_stereo_channel_and_unsupported(self):
        path = self.root/"pair.wav"
        import wave
        import struct
        with wave.open(str(path), "wb") as w:
            w.setparams((2,2,24000,0,"NONE",""))
            w.writeframes(b"".join(struct.pack("<hh",0,int(5000*math.sin(math.tau*250*i/24000)))
                                   for i in range(4096)))
        for channel in (0,1):
            r = analyze(request(path,channel=channel), path, None)
            self.assertEqual(r["coverage"]["loudness"]["unanalyzed"],
                             [dict(frames=[0,4096],reason="unsupported-rate")])
            self.assertEqual(r["observations"][0]["value"] is None, channel == 0)
            self.assertTrue(compare(r,r))

    def test_invalid_input(self):
        for args in (dict(channel=1), dict(start=True), dict(budget=0), dict(end=999999),
                     dict(origin=0), dict(score=self.score)):
            with self.assertRaises(ValueError):
                request(self.wav, **args)


if __name__ == "__main__":
    unittest.main()
