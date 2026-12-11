"""Check the bounded MusicXML repeat reader against independent written routes."""

from pathlib import Path
import re
import unittest
from unittest.mock import patch

from read_initial_tempo import TempoError
from read_repeat_order import read_repeat_order


DIRECTORY = Path(__file__).parent
FIXTURE = (DIRECTORY / "repeat-order.musicxml").read_bytes().replace(b"\r\n", b"\n")
RELEASED = (DIRECTORY / "two-endings.musicxml").read_bytes()
FORWARD = b'<repeat direction="forward"/>'
BACKWARD = b'<repeat direction="backward"/>'


def score(*parts):
    body = "".join(f'<part id="P{index}">{part}</part>' for index, part in enumerate(parts, 1))
    return f'<score-partwise version="4.0">{body}</score-partwise>'.encode()


class RepeatOrderTest(unittest.TestCase):
    def test_numbered_endings_span_more_than_one_measure(self):
        self.assertEqual(read_repeat_order(FIXTURE), {
            "partIds": ["P1"],
            "writtenMeasureOrder": list("0123456"),
            "playbackMeasureOrder": list("01231456"),
            "repeat": {
                "startMeasure": "1", "backwardMeasure": "3", "count": 2,
                "endings": [
                    {"pass": 1, "startMeasure": "2", "endMeasure": "3", "endType": "stop"},
                    {"pass": 2, "startMeasure": "4", "endMeasure": "5", "endType": "discontinue"},
                ],
            },
        })

    def test_plain_repeat_and_linear_order(self):
        plain = re.sub(rb"<ending [^>]*/>", b"", FIXTURE)
        self.assertEqual(read_repeat_order(plain)["playbackMeasureOrder"], list("0123123456"))
        three = plain.replace(BACKWARD, b'<repeat direction="backward" times="3"/>')
        order = read_repeat_order(three)
        self.assertEqual(order["playbackMeasureOrder"], list("0123123123456"))
        self.assertEqual(order["repeat"]["count"], 3)
        linear = plain.replace(FORWARD, b"").replace(BACKWARD, b"")
        self.assertEqual(read_repeat_order(linear)["playbackMeasureOrder"], list("0123456"))
        self.assertIsNone(read_repeat_order(linear)["repeat"])

    def test_parts_must_agree_on_the_same_measure_and_repeat_route(self):
        corrected = RELEASED.replace(b' times="2"', b"")
        result = read_repeat_order(corrected)
        self.assertEqual(result["partIds"], ["P1", "P2"])
        self.assertEqual(result["playbackMeasureOrder"], list("1213"))
        mismatched = corrected.rsplit(FORWARD, 1)
        with self.assertRaises(TempoError) as failure:
            read_repeat_order(b"".join(mismatched))
        self.assertEqual(failure.exception.code, "navigation-outside-scope")
        renamed = corrected.rsplit(b'<measure number="3">', 1)
        with self.assertRaises(TempoError) as failure:
            read_repeat_order(b'<measure number="other">'.join(renamed))
        self.assertEqual(failure.exception.code, "navigation-conflict")

    def test_unsupported_navigation_has_a_diagnostic(self):
        cases = [
            RELEASED,
            FIXTURE.replace(BACKWARD, b""),
            FIXTURE.replace(FORWARD, FORWARD + FORWARD),
            FIXTURE.replace(b'<ending number="2" type="start"/>', b'<ending number="2,3" type="start"/>'),
            FIXTURE.replace(b'<ending number="2" type="discontinue"/>', b'<ending number="1" type="stop"/>'),
            FIXTURE.replace(b'<measure number="1">', b'<measure number="0">'),
            FIXTURE.replace(b'location="left"', b'location="middle"', 1),
            FIXTURE.replace(b"</measure>", b'<sound dalsegno="return"/></measure>', 1),
            FIXTURE.replace(b"</measure>", b'<sound forward-repeat="yes"/></measure>', 1),
            FIXTURE.replace(b"</measure>", b'<direction><direction-type><segno/></direction-type></direction></measure>', 1),
        ]
        for index, xml in enumerate(cases):
            with self.subTest(case=index), self.assertRaises(TempoError) as failure:
                read_repeat_order(xml)
            self.assertEqual(failure.exception.code, "navigation-outside-scope")

    def test_repeat_limit_counts_expanded_visits(self):
        with patch("ostf_sdk._musicxml_repeat_navigation.MAX_VISITS", 7), self.assertRaises(TempoError) as failure:
            read_repeat_order(FIXTURE)
        self.assertEqual(failure.exception.code, "navigation-limit")

    def test_visit_plan_preserves_repeated_source_ticks_and_measure_ranges(self):
        result = read_repeat_order(FIXTURE, ppq=480)
        self.assertEqual(result["ppq"], 480)
        self.assertEqual(result["sourceDurationTicks"], 3360)
        self.assertEqual(result["performanceDurationTicks"], 3840)
        self.assertEqual(result["measureRanges"], [
            {"measure": str(index), "sourceRange": {"start": index * 480, "duration": 480}}
            for index in range(7)
        ])
        plan = result["corePerformancePlan"]
        self.assertEqual((plan["mode"], plan["defaultRealization"]), ("orderedFinite", "fixed"))
        self.assertEqual(plan["visits"], [
            {"id": f"visit-{ordinal}", "ordinal": ordinal, "sourceRange": {"start": start, "duration": 480}, "parts": []}
            for ordinal, start in enumerate((0, 480, 960, 1440, 480, 1920, 2400, 2880))
        ])

    def test_clock_uses_furthest_cursor_with_chords_backup_grace_and_divisions(self):
        first = """<measure number="pickup"><attributes><divisions>2</divisions></attributes>
          <note><rest/><duration>1</duration></note></measure>
          <measure number="A"><note><grace/></note>
          <note><duration>3</duration></note><note><chord/><duration>2</duration></note>
          <backup><duration>3</duration></backup><forward><duration>1</duration></forward>
          <note><duration>1.5</duration></note></measure>
          <measure number="B"><attributes><divisions>3</divisions></attributes>
          <note><rest/><duration>1</duration></note></measure>"""
        second = """<measure number="pickup"><attributes><divisions>6</divisions></attributes>
          <note><duration>3</duration></note></measure>
          <measure number="A"><note><duration>9</duration></note></measure>
          <measure number="B"><note><duration>2</duration></note></measure>"""
        self.assertEqual(read_repeat_order(score(first, second), ppq=480)["measureRanges"], [
            {"measure": "pickup", "sourceRange": {"start": 0, "duration": 240}},
            {"measure": "A", "sourceRange": {"start": 240, "duration": 720}},
            {"measure": "B", "sourceRange": {"start": 960, "duration": 160}},
        ])
        with self.assertRaises(TempoError) as failure:
            read_repeat_order(score(first, second.replace(">9</duration>", ">8</duration>")), ppq=480)
        self.assertEqual(failure.exception.code, "timing-conflict")

    def test_duration_diagnostics_preserve_navigation_without_ppq(self):
        attrs = "<attributes><divisions>3</divisions></attributes>"
        note = "<note><duration>1</duration></note>"
        for children, attrs_xml, code in (
            (note, "", "invalid-measure-clock"),
            (note + "<backup><duration>2</duration></backup>", attrs, "invalid-measure-clock"),
            ("<note><chord/><duration>1</duration></note>", attrs, "invalid-measure-clock"),
            (note + "<note><chord/><duration>2</duration></note>", attrs, "invalid-measure-clock"),
            (note + "<attributes><divisions>4</divisions></attributes>", attrs, "timing-outside-scope"),
            (note, attrs, "timing-off-grid"),
        ):
            with self.subTest(children=children, attrs=attrs_xml):
                xml = score(f'<measure number="1">{attrs_xml}{children}</measure>')
                self.assertEqual(read_repeat_order(xml)["playbackMeasureOrder"], ["1"])
                with self.assertRaises(TempoError) as failure:
                    read_repeat_order(xml, ppq=100)
                self.assertEqual(failure.exception.code, code)
        xml = score(f'<measure number="1" non-controlling="yes">{attrs}{note}</measure>')
        with self.assertRaises(TempoError) as failure:
            read_repeat_order(xml, ppq=480)
        self.assertEqual(failure.exception.code, "timing-outside-scope")
        with self.assertRaises(TempoError) as failure:
            read_repeat_order(FIXTURE, ppq=0)
        self.assertEqual(failure.exception.code, "invalid-ppq")

    def test_core_limit_applies_to_expanded_performance(self):
        with patch("ostf_sdk._musicxml_measure_timing.MAX_TICK", 3500), self.assertRaises(TempoError) as failure:
            read_repeat_order(FIXTURE, ppq=480)
        self.assertEqual(failure.exception.code, "timing-limit")


if __name__ == "__main__":
    unittest.main()
