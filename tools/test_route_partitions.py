from dataclasses import replace
import json
import unittest

import check_route_partitions as split


class Join(unittest.TestCase):
    def test_preserve_authored_order_and_unisons(self):
        a, b = ["a", 2, 6, 69], ["b", 0, 4, 69]
        self.assertEqual(split.join([[b], [a, b], [a]], ["a", "b"], True), [a, b])

    def test_conflict_and_local_duplicate(self):
        a = ["a", 0, 4, 69]
        with self.assertRaisesRegex(ValueError, "conflicting"):
            split.join([[a], [["a", 0, 3, 69]]], ["a"], True)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            split.join([[a, a]], ["a"], True)

    def test_message_once_and_in_order(self):
        a, b = dict(id="a"), dict(id="b")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            split.join([[a], [a]], ["a"], False)
        with self.assertRaisesRegex(ValueError, "order"):
            split.join([[b], [a]], ["a", "b"], False)

    def test_missing_or_substituted_identity(self):
        for rows in ([], [["other"]]):
            with self.assertRaisesRegex(ValueError, "identity"):
                split.join([rows], ["expected"], True)

    def test_reject_invalid_or_unbounded_grid(self):
        for cuts in ((0, 1, 1), (0, 3, 2), tuple(range(13))):
            with self.assertRaisesRegex(ValueError, "grid"):
                split.verify(cuts, None, None, None)


class RevisionGuard(unittest.TestCase):
    def setUp(self):
        self.data = bytearray((split.cr.ROOT / split.CORE).read_bytes())
        _, self.read, _, self.binding = split.windows(split.CORE, self.data, "r1")
        self.parts = [self.read(0, 3)[1], self.read(3, 8)[1]]

    def test_unanimously_stale_and_refresh(self):
        changed = bytes(self.data).replace(b'"value": 32', b'"value": 33')
        self.assertEqual(len(changed), len(self.data))
        _, fresh, _, binding = split.windows(split.CORE, changed, "r1")
        self.assertNotEqual(binding.source.sha256, self.binding.source.sha256)
        with self.assertRaises(split.StaleWindow):
            split.checked_parts(binding, [0, 3, 8], self.parts)
        updated = [fresh(0, 3)[1], fresh(3, 8)[1]]
        self.assertEqual(updated[0].rows, self.parts[0].rows)
        with self.assertRaises(split.StaleWindow):
            split.checked_parts(binding, [0, 3, 8], [self.parts[0], updated[1]])
        rows = split.checked_parts(binding, [0, 3, 8], updated)
        self.assertEqual(rows[1][1][0]["value"], 33)

    def test_original_and_cached_rows_are_independent(self):
        self.data[:] = b"{}"
        rows = split.checked_parts(self.binding, [0, 3, 8], self.parts)
        rows[0][0].clear()
        self.assertEqual(self.read(0, 3)[1], self.parts[0])
        self.assertEqual(len(split.checked_parts(self.binding, [0, 3, 8], self.parts)[0][0]), 2)

    def test_reject_scope_clock_and_revision_before_decode(self):
        for change in (dict(scope=("other",)), dict(ppq=960), dict(revision="r2")):
            bad = replace(self.parts[1], binding=replace(self.binding, **change))
            with self.assertRaises(split.StaleWindow):
                split.checked_parts(self.binding, [0, 3, 8], [replace(self.parts[0], rows=b"!"), bad])

    def test_interval_and_missing_part(self):
        with self.assertRaises(split.StaleWindow):
            split.checked_parts(self.binding, [0, 4, 8], self.parts)
        with self.assertRaises(ValueError):
            split.checked_parts(self.binding, [0, 3, 8], self.parts[:1])

    def test_explicit_revision(self):
        for token in ("", "  ", None):
            with self.assertRaisesRegex(ValueError, "explicit revision"):
                split.windows(split.CORE, self.data, token)


class PartitionAudit(unittest.TestCase):
    def test_all_splits(self):
        result = split.audit()
        self.assertTrue(result["passed"])
        lite, core = result["results"]
        for report in (lite, core):
            self.assertEqual((report["windows"], report["partitions"]), (36, 128))
            self.assertEqual(report["rejected"], dict(revision=7, source=7))
        self.assertEqual((lite["naiveFailures"], core["naiveFailures"]), (120, 124))

    def test_missing_gate_cannot_hide_in_union(self):
        data = (split.cr.ROOT / split.CORE).read_bytes()
        cuts, read, order, binding = split.windows(split.CORE, data, "r1")

        def broken(left, right):
            expected, item = read(left, right)
            actual = json.loads(item.rows)
            if (left, right) == (2, 3):
                actual[0].pop(0)
            return expected, replace(item, rows=split.encode(actual))

        result = split.verify(cuts, broken, order, binding)
        self.assertFalse(result["passed"])
        self.assertEqual(result["errors"][0]["window"], [2, 3])
        self.assertEqual(result["partitions"], 0)

    def test_misdirected_pressure(self):
        data = (split.cr.ROOT / split.CORE).read_bytes()
        cuts, read, order, binding = split.windows(split.CORE, data, "r1")

        def broken(left, right):
            expected, item = read(left, right)
            actual = json.loads(item.rows)
            if (left, right) == (3, 4):
                actual[1][0]["targetNoteId"] = "second-a"
            return expected, replace(item, rows=split.encode(actual))

        result = split.verify(cuts, broken, order, binding)
        self.assertFalse(result["passed"])
        self.assertEqual(result["errors"][0]["expected"][1][0]["targetNoteId"], "first-a")
