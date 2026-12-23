# SPDX-License-Identifier: MIT
"""Relocate, undo, redo and branch a verified pitch batch."""
import argparse
import json
from pathlib import Path
import tempfile
import unittest

from pitch_history import LIMIT, step, validate
from pitch_handoff import EXAMPLES, encode, preview
from pitch_session import _session, _sha
from pitch_session_demo import _fixture, _verify


def prepare(source, root, regions):
    info, edit = root/"info.json", root/"curve.json"
    result = _session(source, info, regions=regions)
    edit.write_bytes(encode(dict(format="pitch-curve-v1", analysisSha256=result["analysisSha256"],
                                 points=[[regions[0][0], 100], [regions[-1][1], 100]])))
    prior = preview(source, info, edit, root/"before")
    return step("start", source, root/"before/edit.json", prior["handoffSha256"],
                root/"start", node=args.node)


class History(unittest.TestCase):
    def test_vocals(self):
        refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())
        count = 0
        for ref in refs["results"]:
            if ref["cents"] != 200:
                continue
            source = args.takes/ref["file"]
            self.assertEqual(_sha(source.read_bytes()), ref["sourceSha256"])
            a, b = ref["startFrame"], ref["startFrame"]+ref["frameCount"]
            mid = (a+b)//2
            regions = [[a, mid-220, "mono"], [mid-220, mid+220, "mono"], [mid+220, b, "mono"]]
            plan = [[a, mid-220, -200, "replace"], [mid+220, b, 100, "relative"]]
            with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as other:
                root, moved = Path(tmp), Path(other)
                start = prepare(source, root, regions)
                batch = step("edit", source, root/"start/history.json", start["historySha256"],
                             root/"edited", plan=plan, node=args.node)
                self.assertEqual((batch["undoCount"], batch["redoCount"]), (1, 0))
                self.assertNotEqual(start["receipt"]["wavSha256"], batch["receipt"]["wavSha256"])
                wav = moved/"renamed.wav"
                wav.write_bytes(source.read_bytes())
                record = moved/"relocated.json"
                record.write_bytes((root/"edited/history.json").read_bytes())
                selected = step("select", wav, record, batch["historySha256"],
                                moved/"selected", index=0, node=args.node)
                undo = step("undo", wav, record, batch["historySha256"], moved/"undo", node=args.node)
                self.assertEqual(selected, undo)
                for name in ("history.json", "edit.json", "preview.wav"):
                    self.assertEqual((moved/"selected"/name).read_bytes(), (moved/"undo"/name).read_bytes())
                self.assertEqual((undo["undoCount"], undo["redoCount"]), (0, 1))
                self.assertEqual(undo["receipt"], start["receipt"])
                redo = step("redo", wav, moved/"undo/history.json", undo["historySha256"],
                            moved/"redo", node=args.node)
                self.assertEqual(redo, batch)
                for previous, new in ((root/"before", moved/"undo"), (root/"edited", moved/"redo")):
                    for name in ("edit.json", "preview.wav"):
                        self.assertTrue((previous/name).read_bytes() == (new/name).read_bytes())
                _verify(wav, moved/"redo/preview.wav", redo["receipt"], False)
                count += 1
                print(ref["file"], record.stat().st_size, "bytes", flush=True)
        self.assertEqual(count, 4)

    def test_branch_and_refusals(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wav = root/"source.wav"
            start = prepare(wav, root, _fixture(wav))

            def act(action, old, receipt, name, plan=None):
                return step(action, wav, root/old/"history.json", receipt["historySha256"],
                            root/name, node=args.node, plan=plan)

            first = [1600, 17600, -200, "replace"]
            second = [24000, 30400, 100, "relative"]
            one = act("edit", "start", start, "one", [first])
            two = act("edit", "one", one, "two", [second])
            self.assertEqual(two["undoCount"], 2)
            def select(old, receipt, name, index, action="select"):
                return step(action, wav, root/old/"history.json", receipt["historySha256"],
                            root/name, node=args.node, index=index)

            initial = select("two", two, "initial", 0)
            self.assertEqual(initial["receipt"], start["receipt"])
            self.assertEqual(initial["redoCount"], 2)
            self.assertEqual(select("initial", initial, "last", 2), two)
            for invalid in (-1, 3, True, 1.5):
                with self.assertRaisesRegex(ValueError, "invalid-index"):
                    select("two", two, "bad", invalid)
            for action, index in (("select", None), ("undo", 0)):
                with self.assertRaisesRegex(ValueError, "expected-index-only-for-select"):
                    select("two", two, "bad", index, action)
            back = act("undo", "two", two, "back")
            self.assertEqual(back["receipt"], one["receipt"])
            fork = act("edit", "back", back, "fork", [[24000, 30400, -100, "relative"]])
            self.assertEqual((fork["undoCount"], fork["redoCount"]), (2, 0))
            self.assertNotEqual(fork["receipt"]["wavSha256"], two["receipt"]["wavSha256"])
            self.assertEqual(act("redo", "back", back, "again"), two)
            self.assertEqual(act("reopen", "fork", fork, "copy"), fork)
            _verify(wav, root/"copy/preview.wav", fork["receipt"], True)
            for action, old, receipt, reason in (("undo", "start", start, "nothing-to-undo"),
                                                 ("redo", "fork", fork, "nothing-to-redo"),
                                                 ("reopen", "two", fork, "untrusted-record")):
                with self.assertRaisesRegex(ValueError, reason):
                    act(action, old, receipt, "bad")
            with self.assertRaisesRegex(ValueError, "unchanged-curve"):
                act("edit", "fork", fork, "bad", [[1600, 17600, 0, "relative"]])
            with self.assertRaisesRegex(ValueError, "expected-one-voiced-span"):
                act("edit", "start", start, "bad", [first, [17600, 20800, 50, "relative"]])
            with self.assertRaises(FileExistsError):
                act("reopen", "two", two, "one")
            data = json.loads((root/"two/history.json").read_bytes())
            data["cursor"] = True
            with self.assertRaisesRegex(ValueError, "invalid-cursor"):
                validate(data)
            data["versions"] = [data["versions"][0]]*LIMIT
            data["cursor"] = LIMIT-1
            full = encode(data)
            (root/"full.json").write_bytes(full)
            with self.assertRaisesRegex(ValueError, "history-full"):
                step("edit", wav, root/"full.json", _sha(full), root/"bad", plan=[first], node=args.node)
            raw = wav.read_bytes()
            wav.write_bytes(raw[:-1]+bytes([raw[-1] ^ 1]))
            with self.assertRaisesRegex(ValueError, "stale-analysis"):
                act("undo", "two", two, "bad")
            self.assertFalse((root/"bad").exists())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    unittest.main(argv=[__file__])
