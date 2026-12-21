import tempfile
from pathlib import Path
import unittest

import restarts


class RestartTests(unittest.TestCase):
    def test_two_captures(self):
        for name in ("restarts_first.tsv", "restarts.tsv"):
            rows = restarts.load(Path(__file__).with_name(name))
            self.assertEqual(sum(p["end"]-p["resume"] for p in rows), 69120)
            self.assertEqual(sum(p["gap"] == 3 for p in rows), 8)
            for at in (22999, 24000, 24119):
                self.assertEqual(sum(p["at"] <= at < p["resume"] for p in rows), 8)

    def test_corrupt_clock_or_cursor(self):
        rows = Path(__file__).with_name("restarts_first.tsv").read_text().splitlines()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.tsv"
            for field, value, reason in [
                ("gap", "0", "order"), ("at", "22000", "cursor"),
                ("first", "0", "device"), ("last", "99999", "device"),
                ("resume", "28000", "device"), ("end", "30000", "rendered"),
                ("ticks", "0", "stream"), ("frequency", "0", "stream"),
                ("restart_ns", "0", "timing"),
            ]:
                with self.subTest(field=field):
                    changed = rows.copy()
                    parts = changed[2].split("\t")
                    parts[restarts.FIELDS.index(field)] = value
                    changed[2] = "\t".join(parts)
                    path.write_text("\n".join(changed))
                    with self.assertRaisesRegex(ValueError, reason):
                        restarts.load(path)
            path.write_text("\n".join(rows[:-1]))
            with self.assertRaisesRegex(ValueError, "incomplete"):
                restarts.load(path)
