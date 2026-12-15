# SPDX-License-Identifier: MIT
"""Associate WASAPI submission observations with raw Microsoft-Windows-Audio events."""

import argparse
from bisect import bisect_right
from collections import Counter
import json
from pathlib import Path
import re
from xml.etree import ElementTree

from check_wasapi_marker import verify_marker
from check_wasapi_observation import REPORT_LIMIT, identify, load_json, verify

AUDIO = "{ae4bd3be-f36f-45b6-8d21-bdd6fb832853}"
HEADER = "{9e814aad-3204-11d2-9a82-006008a86939}"
NS = {"e": "http://schemas.microsoft.com/win/2004/08/events/event"}
EVENT_TAG = f"{{{NS['e']}}}Event"
XML_LIMIT = 256 * 1024 * 1024
SUMMARY_LIMIT = 1024 * 1024
SIGNAL = 160
ENGINE_EVENTS = {142: "engine-glitch", 143: "engine-drop"}


def number(fields, name):
    value = fields[name].strip()
    return int(value, 16) if value.lower().startswith("0x") else int(value)


def relevant_events(file):
    with file.open("rb") as stream:
        # The supported tracerpt export starts at its root without a prologue.
        if not stream.read(32).removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"<Events>"):
            raise ValueError("Expected the flat tracerpt XML export without a prologue.")
        stream.seek(0)
        records = ElementTree.iterparse(stream, events=("start", "end"))
        _, root = next(records)
        if root.tag != "Events":
            raise ValueError("Expected a tracerpt XML events document.")
        for action, element in records:
            if action != "end" or element.tag != EVENT_TAG:
                continue
            system = element.find("e:System", NS)
            provider = system.find("e:Provider", NS).attrib.get("Guid", "").lower()
            if provider in (AUDIO, HEADER):
                event_id = int(system.findtext("e:EventID", namespaces=NS))
                if provider == HEADER or event_id in (SIGNAL, *ENGINE_EVENTS):
                    if provider == AUDIO and system.findtext("e:Version", namespaces=NS) != "0":
                        raise ValueError("Unsupported Microsoft-Windows-Audio event version.")
                    pid = int(system.find("e:Execution", NS).attrib["ProcessID"])
                    timestamp = int(system.find("e:TimeCreated", NS).attrib["RawTime"])
                    data = {child.attrib["Name"]: child.text for child in element.findall("e:EventData/e:Data", NS)}
                    if provider != HEADER or "PerfFreq" in data:
                        yield provider, event_id, pid, timestamp, data
            root.remove(element)


def summary_counts(path):
    with path.open("rb") as stream:
        payload = stream.read(SUMMARY_LIMIT + 1)
    if len(payload) > SUMMARY_LIMIT:
        raise ValueError("The tracerpt summary exceeds its byte limit.")
    report = payload.decode("utf-16" if payload.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig",
                            errors="replace").replace("\r\n", "\n")
    loss = re.findall(r"^Total Events\s+Lost\s+(\d+)\s*$", report, flags=re.MULTILINE)
    table = re.search(r"\bEvent ID\s+Version\s+Guid\s*\|", report)
    if loss != ["0"] or table is None:
        raise ValueError("Expected the event ID summary and zero events lost.")
    counts = Counter()
    for count, event_id, version in re.findall(
            rf"^\|\s*(\d+)\s+Microsoft-Windows-Audio\s+(\d+)\s+(\d+)\s+{re.escape(AUDIO)}\s*\|$",
            report[table.end():], flags=re.MULTILINE | re.IGNORECASE):
        event_id = int(event_id)
        if event_id in (SIGNAL, *ENGINE_EVENTS):
            if version != "0" or event_id in counts:
                raise ValueError("Unexpected engine event version or duplicate summary entry.")
            counts[event_id] = int(count)
    return counts


def correlate(observation, records, expected_counts=None, *, include_process_objects=False):
    trace = observation["traceWindows"]
    windows = trace["render"]
    _, _, last_release, _ = windows[-1]
    first_wake = windows[0][0]
    rate = observation["sampleRateHz"]
    frequency = trace["frequencyHz"]
    period = max(1, (observation["devicePeriod100ns"] * frequency + 9_999_999) // 10_000_000)
    headers = []
    signals = {}
    candidates = []
    event_counts = Counter()
    for provider, event_id, pid, timestamp, data in records:
        if provider == HEADER:
            headers.append((timestamp, data))
            continue
        event_counts[event_id] += 1
        if event_id == SIGNAL and first_wake - period <= timestamp <= last_release + period:
            if number(data, "ClientProcessId") == trace["processId"]:
                key = (pid, number(data, "objInstance"), number(data, "EventHandle"))
                signals.setdefault(key, []).append(timestamp)
        elif event_id in ENGINE_EVENTS and first_wake <= timestamp <= last_release:
            amount = number(data, "GlitchFrameCount" if event_id == 142 else "u64ByteCount")
            if amount > 0:
                candidates.append((event_id, pid, number(data, "objInstance"), timestamp, amount))
    if expected_counts is not None and event_counts != expected_counts:
        raise ValueError("The XML and tracerpt summary disagree on selected engine event counts.")
    if len(headers) != 1:
        raise ValueError("Expected one trace header.")
    start, header = headers[0]
    if (number(header, "PerfFreq") != frequency or number(header, "ReservedFlags") != 1
            or number(header, "EventsLost") != 0 or number(header, "BuffersLost") != 0
            or start > first_wake):
        raise ValueError("The trace must use the same raw QPC clock and have no reported loss.")
    if not signals or (len(signals) != 1 and not include_process_objects):
        raise ValueError("Client pump signals must identify exactly one engine object and event handle.")
    object_keys = {(pid, object_id) for pid, object_id, _ in signals}
    signal_times = sorted(time for times in signals.values() for time in times)
    if not (signal_times[0] <= first_wake + period and signal_times[-1] >= last_release - period):
        raise ValueError("The identified client pump signals do not cover the render run.")
    warnings = []
    wake_ticks = [window[0] for window in windows]
    local_events = []
    other_counts = Counter()
    for event_id, pid, instance, timestamp, amount in sorted(candidates, key=lambda row: row[3]):
        if (pid, instance) not in object_keys:
            other_counts[ENGINE_EVENTS[event_id]] += 1
            continue
        index = bisect_right(wake_ticks, timestamp) - 1
        local_events.append({"kind": ENGINE_EVENTS[event_id], "qpc": timestamp,
                             "block": index + 1 if timestamp <= windows[index][2] else None,
                             "amount": amount, "unit": "frames" if event_id == 142 else "bytes"})
    counts_by_block = Counter(event["block"] for event in local_events)
    for index, (wake, padding_begin, released, padding) in enumerate(windows, 1):
        if padding != 0 and (released - padding_begin) * rate <= padding * frequency:
            continue
        prior = bisect_right(signal_times, wake) - 1
        warnings.append({"block": index, "queuedFrames": padding, "wakeQpc": wake, "releaseQpc": released,
                         "engineSignalsDuringSubmission": bisect_right(signal_times, released) - (prior + 1),
                         "objectEventsDuringSubmission": counts_by_block[index]})
    scope = ("microsoft-windows-audio-events-on-process-pump-objects" if include_process_objects
             else "microsoft-windows-audio-events-on-client-pump-object")
    return {"clientPumpSignals": len(signal_times), "clientPumpObjects": len(object_keys),
            "selectedTraceEventCounts": dict(event_counts),
            "queueWarnings": warnings, "engineObjectEvents": local_events,
            "eventsWithOtherIdentity": dict(other_counts), "scope": scope, "audibleContinuity": "unverified"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("probe", "library", "observation", "xml", "summary", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--marker-pcm", type=Path, help="Verify a process-loopback observation against its Float32 PCM")
    args = parser.parse_args()
    try:
        if args.xml.stat().st_size > XML_LIMIT or args.output.exists():
            raise ValueError("Use a bounded tracerpt XML export and a new report path.")
        observation_identity = identify(args.observation)
        report = load_json(args.observation, REPORT_LIMIT)
        marker = None
        if args.marker_pcm is None:
            verify(args.probe, args.library, report)
        else:
            marker_identity = identify(args.marker_pcm)
            assessment = verify_marker(report, args.probe, args.library, args.marker_pcm)
            marker = {"capture": marker_identity, "assessment": assessment["processMixMarker"]}
        if "renderSubmission" not in report["assessment"]:
            raise ValueError("The observation has no verified render windows.")
        identity = identify(args.xml)
        summary_identity = identify(args.summary)
        correlation = correlate(report["observation"], relevant_events(args.xml), summary_counts(args.summary),
                                include_process_objects=marker is not None)
        if (identity != identify(args.xml) or observation_identity != identify(args.observation)
                or summary_identity != identify(args.summary)
                or (marker is not None and marker_identity != identify(args.marker_pcm))):
            raise ValueError("The trace or observation changed during verification.")
        result = {"format": "OSTF-WASAPI-Engine-Correlation-1", "observation": observation_identity,
                  "traceXml": identity, "traceSummary": summary_identity, **correlation}
        if marker is not None:
            result["processLoopback"] = marker
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(result, output, indent=2)
            output.write("\n")
        print(json.dumps(result))
    except (AttributeError, IndexError, KeyError, OSError, TypeError, ValueError, ElementTree.ParseError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
