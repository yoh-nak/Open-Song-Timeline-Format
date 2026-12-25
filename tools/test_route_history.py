from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import route_history as log


class History(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def insert(self, item):
        raw = log.encode(item)
        key = log.cr.digest(raw)
        (self.root / f"{key}.json").write_bytes(raw)
        return key

    def test_filter_and_reproduce(self):
        records = [log.save(name, self.root) for name in log.EXPERIMENTS]
        self.assertEqual([r["decision"] for r in records],
                         ["review", "reject", "no-measured-gain", "incomplete-baseline"])
        match, = log.history("reject", self.root)
        self.assertTrue(match["contextMatches"])
        self.assertEqual(match["id"], records[1]["id"])
        for record in records:
            result = log.replay(record["id"], self.root)
            self.assertTrue(result["reproduced"])
            self.assertEqual(result["decision"], record["decision"])
        self.assertEqual(len(list(self.root.iterdir())), 4)

    def test_stale_input_and_source_rejected_before_execution(self):
        key = log.save("control", self.root)["id"]
        for field in ("inputs", "files", "profileSha256", "python"):
            context = log.identity()
            context[field] = None
            with patch.object(log, "identity", return_value=context), patch.object(log, "run") as run:
                self.assertFalse(next(log.history(directory=self.root))["contextMatches"])
                with self.assertRaisesRegex(ValueError, "stale"):
                    log.replay(key, self.root)
                run.assert_not_called()

    def test_corrupt_record(self):
        key = log.save("control", self.root)["id"]
        (self.root / f"{key}.json").write_bytes(b"{}")
        with self.assertRaisesRegex(ValueError, "integrity"):
            log.replay(key, self.root)

    def test_rehashed_wrong_result(self):
        item = log.read(log.save("control", self.root)["id"], self.root)
        item["report"]["candidate"]["checkpoints"] -= 1
        with self.assertRaisesRegex(ValueError, "not reproduced"):
            log.replay(self.insert(item), self.root)

    def test_only_local_experiments(self):
        with self.assertRaisesRegex(ValueError, "invalid record ID"):
            log.read("../elsewhere", self.root)
        key = self.insert(dict(contract=log.CONTRACT, experiment="unregistered"))
        with self.assertRaisesRegex(ValueError, "unknown experiment"):
            log.replay(key, self.root)

    def test_changed_during_run_is_not_saved(self):
        current = log.identity()
        with patch.object(log, "identity", side_effect=[current, dict(current, python="changed")]):
            with self.assertRaisesRegex(ValueError, "changed during"):
                log.save("control", self.root)
        self.assertEqual(list(self.root.iterdir()), [])
