# SPDX-License-Identifier: MIT
"""Replay real selections against independently saved full analyses and WAV digests."""
import argparse
import json
from pathlib import Path
import struct
import tempfile
import unittest

from pitch_reselect import publish, reselect
from pitch_edge_smooth import INDEX
from pitch_session import _render, _sha


class Reselect(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        index = (args.offsets / "index.json").read_bytes()
        if _sha(index) != INDEX:
            raise ValueError("unexpected sweep")
        cls.rows = json.loads(index)["ranges"]

    def record(self, case):
        data = (args.offsets / case["record"]).read_bytes()
        self.assertEqual(_sha(data), case["sha256"])
        return json.loads(data)

    def test_ranges(self):
        reused = measured = renders = stale = 0
        for original in self.rows:
            if original["offset"] != [0, 0]:
                continue
            source = args.takes / (original["name"] + "_long_straight_a.wav")
            raw = source.read_bytes()
            first = self.record(original["edits"][0])
            previous = first["analysis"].encode()
            for row in self.rows:
                if row["name"] != original["name"]:
                    continue
                a, b = row["start"], row["end"]
                data, receipt = reselect(source, previous, _sha(previous), [[a, b, "mono"]])
                info = json.loads(data)
                self.assertEqual(receipt["spans"], row["spans"])
                self.assertEqual(receipt["analysisSha256"], _sha(data))
                reused += receipt["reused"]
                measured += receipt["measured"]
                x = struct.unpack_from(f"<{b-a}h", raw, 44+2*a)
                if row != original:
                    with self.assertRaisesRegex(ValueError, "stale-curve"):
                        _render(x, info, _sha(data), json.loads(first["curve"]))
                    stale += 1
                else:
                    self.assertEqual(receipt["measured"], 0)
                for edit in row["edits"]:
                    saved = self.record(edit)
                    self.assertEqual(data, saved["analysis"].encode())
                    pcm, _ = _render(x, info, _sha(data), json.loads(saved["curve"]))
                    self.assertEqual(_sha(raw[:44+2*a]+pcm+raw[44+2*b:]), saved["baselineSha256"])
                    renders += 1
            print(original["name"], reused, "reused,", measured, "measured,", renders, "renders", flush=True)
        self.assertEqual((renders, stale), (156, 48))

    def test_dry_regions(self):
        import wave
        from pitch_session import _analyze

        # One exact voiced window, an explicit consonant and one silent mono window.
        tone = [10000, 7071, 0, -7071, -10000, -7071, 0, 7071]
        x = [v for v in tone for _ in range(10)] * 10 + [123]*160 + [0]*800
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "mixed.wav"
            with wave.open(str(source), "wb") as w:
                w.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                w.writeframes(struct.pack(f"<{len(x)}h", *x))
            identity = dict(sha256=_sha(source.read_bytes()), frames=len(x), sampleRateHz=16000)
            old = json.dumps(_analyze(x, identity, [[0, 800, "mono"]])).encode()
            regions = [[0, 800, "mono"], [800, 960, "unvoiced"], [960, 1760, "mono"]]
            data, result = reselect(source, old, _sha(old), regions)
            self.assertEqual((result["reused"], result["measured"]), (1, 1))
            self.assertEqual(json.loads(data), _analyze(x, identity, regions))
            self.assertEqual(result["spans"], [[0, 800, "voiced"], [800, 960, "unvoiced"],
                                               [960, 1760, "undetected"]])
            curve = dict(format="pitch-curve-v1", analysisSha256=_sha(data), points=[[0, 200], [1760, 200]])
            pcm, _ = _render(x, json.loads(data), _sha(data), curve)
            self.assertEqual(pcm[1600:], struct.pack("<960h", *x[800:]))
            self.assertNotEqual(pcm[:1600], struct.pack("<800h", *x[:800]))

    def test_guards(self):
        row = self.rows[0]
        old = self.record(row["edits"][0])["analysis"].encode()
        source = args.takes / (row["name"] + "_long_straight_a.wav")
        a, b = row["start"], row["end"]
        regions = [[a, b, "mono"]]
        with self.assertRaisesRegex(ValueError, "untrusted-analysis"):
            reselect(source, old+b" ", _sha(old), regions)
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "copy.wav"
            raw = source.read_bytes()
            target.write_bytes(raw[:-1]+bytes([raw[-1] ^ 1]))
            with self.assertRaisesRegex(ValueError, "stale-source"):
                reselect(target, old, _sha(old), regions)
            with self.assertRaises(FileExistsError):
                publish(target, old)
            self.assertEqual(target.read_bytes()[-1], raw[-1] ^ 1)
            publish(Path(folder) / "new.json", old)
            self.assertEqual((Path(folder) / "new.json").read_bytes(), old)
        for field, value in (("minHz", 100), ("engine", "other"), ("channel", 1)):
            prior = json.loads(old)
            prior["windows"][0][field] = value
            data = json.dumps(prior).encode()
            with self.assertRaisesRegex(ValueError, "invalid-window"):
                reselect(source, data, _sha(data), regions)
        with self.assertRaisesRegex(ValueError, "unsupported-source"):
            reselect(source, old, _sha(old), [[a, b, "poly"]])
        data, receipt = reselect(source, old, _sha(old), [[a, b, "unvoiced"]])
        self.assertEqual(json.loads(data)["windows"], [])
        self.assertEqual(receipt["spans"], [[a, b, "unvoiced"]])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("offsets", type=Path)
    args = parser.parse_args()
    unittest.main(argv=[__file__])
