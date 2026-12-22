# SPDX-License-Identifier: MIT
"""Transfer pitch edits between Python and Node using only the original and edit JSON."""
import argparse
import json
from pathlib import Path
import sys
import tempfile
import unittest

from pitch_handoff import encode, preview, reopen
from pitch_edge_smooth import INDEX
from pitch_session import _sha
from pitch_trim_curve import trim


class Handoff(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        index = (args.offsets/"index.json").read_bytes()
        if _sha(index) != INDEX:
            raise ValueError("unexpected sweep")
        cls.rows = [r for r in json.loads(index)["ranges"] if r["offset"] == [0, 0]]

    def record(self, case):
        raw = (args.offsets/case["record"]).read_bytes()
        self.assertEqual(_sha(raw), case["sha256"])
        return json.loads(raw)

    def transfer(self, row, saved, root, slide=False):
        source = args.takes/(row["name"]+"_long_straight_a.wav")
        original = source.read_bytes()
        old, curve = saved["analysis"].encode(), saved["curve"].encode()
        if slide:
            old, curve, _ = trim(source, old, curve, _sha(curve), row["start"]-220,
                                 row["end"]-220, True, slide="to-zero")
        a, c = root/"a.json", root/"c.json"
        a.write_bytes(old)
        c.write_bytes(curve)
        draft = root/"draft"
        result = preview(source, a, c, draft)
        audio = (draft/"preview.wav").read_bytes()
        self.assertEqual(_sha(audio), result["receipt"]["wavSha256"])
        if not slide:
            self.assertEqual(_sha(audio), saved["baselineSha256"])
        with tempfile.TemporaryDirectory() as elsewhere:
            moved = Path(elsewhere)/"renamed.wav"
            packet = Path(elsewhere)/"moved.json"
            moved.write_bytes(original)
            packet.write_bytes((draft/"edit.json").read_bytes())
            inputs = moved, packet, result["handoffSha256"], args.node
            # There is no preview WAV at the second host.
            if slide:
                export = Path(elsewhere)/"editable"
                self.assertEqual(reopen(*inputs, export=export), result["receipt"])
                self.assertEqual((export/"analysis.json").read_bytes(), old)
                self.assertEqual((export/"curve.json").read_bytes(), curve)
                self.assertEqual(json.loads((export/"receipt.json").read_bytes()), result["receipt"])
                changed = json.loads(curve)
                changed["points"][1][1] += 10
                (export/"curve.json").write_bytes(encode(changed))
                revised = preview(moved, export/"analysis.json", export/"curve.json", export/"next")
                self.assertNotEqual(revised["handoffSha256"], result["handoffSha256"])
                self.assertNotEqual(revised["receipt"]["wavSha256"], result["receipt"]["wavSha256"])
            target = Path(elsewhere)/"applied.wav"
            self.assertEqual(reopen(*inputs, target=target), result["receipt"])
            self.assertTrue(target.read_bytes() == audio)
            self.assertTrue(moved.read_bytes() == original)

    def test_vocals(self):
        self.assertEqual(len(self.rows), 4)
        for row in self.rows:
            self.assertEqual(len(row["edits"]), 3)
            for case in row["edits"]:
                with tempfile.TemporaryDirectory() as tmp:
                    self.transfer(row, self.record(case), Path(tmp))
            print(row["name"], "3 matches", flush=True)

    def test_slide(self):
        with tempfile.TemporaryDirectory() as tmp:
            row = next(r for r in self.rows if r["name"] == "f2")
            self.transfer(row, self.record(row["edits"][2]), Path(tmp), True)

    def test_refusals(self):
        row = self.rows[0]
        saved = self.record(row["edits"][0])
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            source = p/"source.wav"
            raw = (args.takes/(row["name"]+"_long_straight_a.wav")).read_bytes()
            source.write_bytes(raw)
            a, c = p/"a", p/"c"
            a.write_bytes(saved["analysis"].encode())
            c.write_bytes(saved["curve"].encode())
            result = preview(source, a, c, p/"draft")
            packet = p/"draft/edit.json"
            data = packet.read_bytes()
            target = p/"target.wav"
            inputs = source, packet, result["handoffSha256"], args.node
            packet.write_bytes(data+b" ")
            with self.assertRaisesRegex(ValueError, "untrusted-handoff"):
                reopen(*inputs, target=target)
            packet.write_bytes(data)
            source.write_bytes(raw[:-1]+bytes([raw[-1]^1]))
            with self.assertRaisesRegex(ValueError, "stale-analysis"):
                reopen(*inputs, target=target)
            source.write_bytes(raw)
            for field in ("curve", "analysis", "receipt"):
                doc = json.loads(data)
                if field == "receipt":
                    doc[field]["wavSha256"] = "0"*64
                else:
                    doc[field] += " "
                altered = encode(doc)
                packet.write_bytes(altered)
                with self.assertRaisesRegex(ValueError, "receipt-mismatch|stale-curve"):
                    reopen(source, packet, _sha(altered), args.node, target=target)
            self.assertFalse(target.exists())
            packet.write_bytes(data)
            target.write_bytes(b"existing")
            with self.assertRaises(FileExistsError):
                reopen(*inputs, target=target)
            self.assertEqual(target.read_bytes(), b"existing")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("offsets", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    unittest.main(argv=[sys.argv[0]])
