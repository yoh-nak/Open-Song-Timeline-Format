# SPDX-License-Identifier: MIT
"""Control cases for binding raw Audio ETW events to a render process."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_wasapi_engine_trace import AUDIO, HEADER, correlate, relevant_events, summary_counts


OBSERVATION = {"sampleRateHz": 48000, "devicePeriod100ns": 10000,
               "traceWindows": {"frequencyHz": 1_000_000, "processId": 30,
                                "render": [[1000, 1002, 1300, 12], [2000, 2010, 2030, 24]]}}
HEADER_DATA = {"PerfFreq": "1000000", "ReservedFlags": "0x1", "EventsLost": "0", "BuffersLost": "0"}
FILE_HEADER = (HEADER, 0, 1, 100, HEADER_DATA)


def signal(stamp, client="30", obj="0x55", handle="0x99"):
    return AUDIO, 160, 40, stamp, {"ClientProcessId": client, "objInstance": obj, "EventHandle": handle}


def glitch(stamp, obj="0x55", pid=40):
    return AUDIO, 142, pid, stamp, {"objInstance": obj, "GlitchFrameCount": "12"}


class EngineTraceTests(unittest.TestCase):
    def test_attribution_requires_matching_engine_object(self):
        result = correlate(OBSERVATION, [FILE_HEADER, signal(999), signal(1100), signal(1999),
                                        glitch(1160), glitch(1170, "0x56"), glitch(1180, pid=41)])
        self.assertEqual(result["queueWarnings"][0]["objectEventsDuringSubmission"], 1)
        self.assertEqual(result["queueWarnings"][0]["engineSignalsDuringSubmission"], 1)
        self.assertEqual(result["eventsWithOtherIdentity"], {"engine-glitch": 2})
        self.assertEqual(result["audibleContinuity"], "unverified")
        self.assertEqual(result["engineObjectEvents"],
                         [{"kind": "engine-glitch", "qpc": 1160, "block": 1, "amount": 12, "unit": "frames"}])

    def test_an_event_between_submissions_is_not_assigned_to_a_block(self):
        result = correlate(OBSERVATION, [FILE_HEADER, signal(999), signal(1999), glitch(1600)])
        self.assertIsNone(result["engineObjectEvents"][0]["block"])
        self.assertEqual(result["queueWarnings"][0]["objectEventsDuringSubmission"], 0)

    def test_ambiguous_or_uncovered_stream_is_refused(self):
        for records in ([signal(999), signal(1999, obj="0x56")],
                        [signal(999), signal(1000)], [signal(1999, client="31")]):
            with self.subTest(records=records), self.assertRaises(ValueError):
                correlate(OBSERVATION, [FILE_HEADER, *records])

    def test_process_scope_includes_both_clients_without_claiming_render_only(self):
        records = [FILE_HEADER, signal(999), signal(1999), signal(1000, obj="0x56", handle="0x88"),
                   signal(2000, obj="0x56", handle="0x88"), glitch(1200), glitch(1200, obj="0x56")]
        with self.assertRaisesRegex(ValueError, "exactly one"):
            correlate(OBSERVATION, records)
        result = correlate(OBSERVATION, records, include_process_objects=True)
        self.assertEqual(result["clientPumpObjects"], 2)
        self.assertEqual(result["clientPumpSignals"], 4)
        self.assertEqual(result["engineObjectEvents"][0]["block"], 1)
        self.assertEqual(len(result["engineObjectEvents"]), 2)
        self.assertEqual(result["scope"], "microsoft-windows-audio-events-on-process-pump-objects")

    def test_wrong_clock_and_trace_loss_are_refused(self):
        for change in ({"EventsLost": "1"}, {"BuffersLost": "1"}, {"ReservedFlags": "0x2"}, {"PerfFreq": "1"}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "same raw QPC"):
                correlate(OBSERVATION, [(HEADER, 0, 1, 100, {**HEADER_DATA, **change}), signal(999), signal(1999)])

    def test_summary_and_xml_counts_must_agree(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "summary.txt"
            path.write_bytes(("Total Events  Lost      0\r\n| Event ID Version Guid |\r\n"
                              f"| 2 Microsoft-Windows-Audio 160 0 {AUDIO} |\r\n").encode("utf-8"))
            result = correlate(OBSERVATION, [FILE_HEADER, signal(999), signal(1999)], summary_counts(path))
            self.assertEqual(result["selectedTraceEventCounts"], {160: 2})
            with self.assertRaisesRegex(ValueError, "disagree"):
                correlate(OBSERVATION, [FILE_HEADER, signal(999)], summary_counts(path))

    def test_tracerpt_xml_reads_raw_time_and_rejects_xml_prologue(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "trace.xml"
            xml = ('<Events><Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event"><System>'
                   f'<Provider Guid="{AUDIO}" /><EventID>160</EventID><Version>0</Version>'
                   '<Execution ProcessID="40"/><TimeCreated RawTime="999"/></System><EventData>'
                   '<Data Name="ClientProcessId">30</Data><Data Name="objInstance">0x55</Data>'
                   '<Data Name="EventHandle">0x99</Data></EventData></Event></Events>')
            path.write_text(xml, encoding="utf-8")
            self.assertEqual(list(relevant_events(path)), [signal(999)])
            path.write_text("<!DOCTYPE Events>" + xml, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "without a prologue"):
                list(relevant_events(path))


if __name__ == "__main__":
    unittest.main()
