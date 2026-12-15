# SPDX-License-Identifier: MIT
"""Compare instrument events with a reviewed same-pitch DAWproject export."""

from argparse import ArgumentParser
from fractions import Fraction
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import re
import struct
import sys

REOPEN = import_module("check-dawproject-reopen")
EXPORT = REOPEN.EXPORT
sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
CLOCK = import_module("check_stacked_note_daw")


def read_json(path):
    raw = REOPEN.read_bounded(path, 1_000_000)
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError(f"{path.name}: expected a JSON object")
    return raw, value


def expected_notes(review, source_track, pitch, rate):
    routes = review["overlapRouting"]["routes"]
    track_ids = {source_track} | {row["isolatedTrackId"] for row in routes if row["sourceTrackId"] == source_track}
    scale = Fraction(60 * rate, review["ppq"]) / Fraction(str(review["tempo"]))
    result = {}
    for track in review["tracks"]:
        identifier = track["trackId"]
        if identifier not in track_ids:
            continue
        notes = []
        for note in track["notes"]:
            if note["pitch"] != pitch:
                continue
            start, end = (int(note[key] * scale + Fraction(1, 2)) for key in ("start", "end"))
            if start >= end:
                raise ValueError("The note is shorter than one frame at the comparison sample rate")
            notes.append({"instanceId": identifier, "pitch": pitch, "channel": review["midiChannel"],
                          "startFrame": start, "endFrame": end, "velocity": note["velocity"]})
        if notes:
            result[identifier] = notes
    if source_track not in result or len(result) < 2:
        raise ValueError("Select a pitch routed from the source track to at least one isolated track")
    return result


def read_capture(path, protocol, rate, pitch):
    raw, trace = read_json(path)
    digest = EXPORT.digest(raw)
    if trace.get("sampleRate") != rate or type(trace.get("omitted")) is not int or trace["omitted"] != 0:
        raise ValueError(f"{path.name}: sample rate differs or trace omitted events")
    if not isinstance(trace.get("events"), list):
        raise ValueError(f"{path.name}: expected an event array")
    details = {"sha256": digest}
    if protocol == "vst3":
        capture = CLOCK.normalize_vst3_capture(trace, path.name, digest, rate)
        details["processModes"] = capture["processModes"]
        events = [{**event, "port": event["bus"]} for event in capture["events"] if event["type"] in (0, 1)]
        if any(event["blockError"] for event in capture["events"]):
            raise ValueError(f"{path.name}: VST3 process block failed")
    else:
        events = [{**event, "frame": CLOCK.clap_timeline_frame(event, rate)}
                  for event in trace["events"] if event["type"] in (0, 1, 2) and event["key"] in (-1, pitch)]
    previous = -1
    for event in events:
        integer_fields = ("frame", "type", "noteId", "port", "channel", "key")
        value = event.get("value")
        if (any(type(event.get(key)) is not int for key in integer_fields) or event["frame"] < previous
                or type(value) not in (int, float) or not isfinite(value) or not 0 <= value <= 1):
            raise ValueError(f"{path.name}: invalid or unordered note event")
        previous = event["frame"]
    return details, [event for event in events if event["key"] in (-1, pitch)]


def assess_instance_gates(by_instance, timelines):
    """Check gates using separate instrument instances when CLAP omits note IDs."""
    gates, diagnostics = [], []
    for instance, notes in by_instance.items():
        events = timelines[instance]
        if len(events) != len(notes) * 2:
            diagnostics.append({"code": "note-event-count", "instanceId": instance,
                                "expected": len(notes) * 2, "actual": len(events)})
            continue
        for index, (note, start, stop) in enumerate(zip(notes, events[::2], events[1::2], strict=True)):
            pair = (start, stop)
            if any((event["type"], event["noteId"], event["port"], event["channel"], event["key"]) !=
                   (kind, -1, 0, note["channel"], note["pitch"]) for kind, event in enumerate(pair)):
                diagnostics.append({"code": "clap-isolated-gate-address", "instanceId": instance, "note": index})
                continue
            for label, expected, event in (("note-on-frame", note["startFrame"], start),
                                           ("note-release-frame", note["endFrame"], stop)):
                if expected != event["frame"]:
                    diagnostics.append({"code": f"clap-{label}", "instanceId": instance, "note": index,
                                        "expected": expected, "actual": event["frame"]})
            gates.append({"instanceId": instance, "note": index,
                          **{key: start[key] for key in ("noteId", "port", "channel", "key")},
                          "startFrame": start["frame"], "endFrame": stop["frame"]})
    return {"gates": gates, "diagnostics": diagnostics}


def compare_callback_pcm(delivery, hosts):
    """Compare the primary's offline mix with a sum of the peer's per-instance callback outputs."""
    if set(hosts) != {"primary", "peer"} or any(host["protocol"] != "clap" for host in hosts.values()):
        raise ValueError("PCM comparison needs two verified CLAP hosts")
    primary, peer = hosts["primary"], hosts["peer"]
    rate = primary["sampleRate"]
    if peer["sampleRate"] != rate or primary["instrumentSha256"] != peer["instrumentSha256"]:
        raise ValueError("PCM comparison needs the same sample rate and instrument binary")
    capture = import_module("instrument_pressure_delivery")
    wave = import_module("check-retained-dawproject-capture")
    phases = {}
    for phase in REOPEN.PHASES:
        payload = REOPEN.read_bounded(delivery / "primary" / f"{phase}.wav", 16_000_000)
        frames, offline = wave.float32_wave(payload, 2, rate)
        if frames < max(gate["endFrame"] for gate in peer["phases"][phase]["gates"]):
            raise ValueError("The offline mix does not span every verified gate")
        if any(not isfinite(sample) for (sample,) in struct.iter_unpack("<f", offline)):
            raise ValueError("The offline mix contains a non-finite sample")
        callbacks, identities, block_sizes = [], [], set()
        for index in range(len(peer["phases"][phase]["traceSha256"])):
            path = delivery / "peer" / f"{phase}-{index}.json"
            _, trace = read_json(path)
            raw = REOPEN.read_bounded(path.with_suffix(".f32"), 16_000_000)
            _, samples, details = capture.playback_slice(trace, raw, playback_frames=frames)
            callbacks.append(samples)
            identities.append(REOPEN.identity(raw))
            block_sizes.update(details["sizes"])
        try:
            pcm = b"".join(struct.pack("<f", sum(samples)) for samples in zip(*callbacks, strict=True))
        except OverflowError as error:
            raise ValueError("Summed callback samples exceed the Float32 range") from error
        exact = pcm == offline
        peak = 0 if exact else max(abs(left - right) for (left,), (right,) in zip(
            struct.iter_unpack("<f", offline), struct.iter_unpack("<f", pcm), strict=True))
        phases[phase] = {"frameCount": frames, "callbackBlockSizes": sorted(block_sizes),
                         "offlineWave": REOPEN.identity(payload), "offlinePcm": REOPEN.identity(offline),
                         "callbackPcm": identities, "summedPcm": REOPEN.identity(pcm),
                         "peakAbsoluteError": peak, "exact": exact}
    return {"scope": "primary-offline-mix-to-peer-summed-plugin-output", "sampleRate": rate,
            "status": "matched" if all(row["exact"] for row in phases.values()) and
            phases["before"]["summedPcm"] == phases["after"]["summedPcm"] else "mismatch", "phases": phases}


def verify(directory, delivery, *, compare_pcm=False):
    saved = REOPEN.verify(directory, reviewed_score=True)
    _, review = read_json(directory / "review.json")
    _, manifest = read_json(delivery / "capture.json")
    if "overlapRouting" not in saved or manifest["dawprojectSha256"] != saved["dawproject"]["sha256"]:
        raise ValueError("The capture must identify the reviewed overlap-isolated DAWproject")
    pitch = manifest["pitch"]
    if type(pitch) is not int or not 0 <= pitch <= 127:
        raise ValueError("Expected a valid MIDI note number")
    observations = {}
    for role in ("primary", "peer"):
        _, observation = read_json(directory / role / "observation.json")
        observations[role] = saved["hosts"][observation["implementation"]]
    hosts = manifest["hosts"]
    if not isinstance(hosts, dict) or not hosts or not hosts.keys() <= observations.keys():
        raise ValueError("Capture must identify at least one of the verified hosts")
    result = {}
    for role, host in hosts.items():
        protocol, rate, instrument = (host[k] for k in ("protocol", "sampleRate", "instrumentSha256"))
        if protocol not in ("clap", "vst3") or type(rate) is not int or rate <= 0:
            raise ValueError(f"{role}: unsupported protocol or sample rate")
        addressing = host.get("addressing", "note-id")
        if addressing not in ("note-id", "isolated-instance") or (addressing == "isolated-instance" and protocol != "clap"):
            raise ValueError(f"{role}: unsupported note addressing")
        required_mode = host.get("requiredProcessMode")
        if "requiredProcessMode" in host and (protocol != "vst3" or type(required_mode) is not int
                                               or required_mode not in (0, 1, 2)):
            raise ValueError(f"{role}: expected a VST3 processing mode of 0, 1 or 2")
        if not isinstance(instrument, str) or not re.fullmatch(r"[0-9a-f]{64}", instrument):
            raise ValueError(f"{role}: expected the instrument binary SHA-256")
        by_instance = expected_notes(review, manifest["sourceTrackId"], pitch, rate)
        # The manifest binds trace slots to stable track IDs in preview order.
        if host["tracks"] != list(by_instance):
            raise ValueError(f"{role}: trace tracks differ from the reviewed routes")
        notes = [note for group in by_instance.values() for note in group]
        phases = {}
        for phase in REOPEN.PHASES:
            if host["nativeSha256"][phase] != observations[role]["native"][phase]["sha256"]:
                raise ValueError(f"{role}/{phase}: native snapshot differs from its instrument trace")
            timelines, captures = {}, {}
            for index, instance in enumerate(by_instance):
                path = delivery / role / f"{phase}-{index}.json"
                captures[instance], events = read_capture(path, protocol, rate, pitch)
                timelines[instance] = events
            assessment = (assess_instance_gates(by_instance, timelines) if addressing == "isolated-instance"
                          else CLOCK.assess_note_delivery(notes, timelines, protocol))
            if required_mode is not None:
                for instance, capture in captures.items():
                    if capture["processModes"] != [required_mode]:
                        assessment["diagnostics"].append({"code": "vst3-process-mode", "instanceId": instance,
                                                           "expected": required_mode, "actual": capture["processModes"]})
            for instance, expected in by_instance.items():
                events = timelines[instance]
                starts = [event["value"] for event in events if event["type"] == 0]
                if addressing == "note-id" and len(events) != 2 * len(expected):
                    assessment["diagnostics"].append({"code": "note-event-count", "instanceId": instance,
                                                       "expected": 2 * len(expected), "actual": len(events)})
                if len(starts) == len(expected):
                    for velocity, note in zip(starts, expected, strict=True):
                        if abs(velocity - note["velocity"] / 127) > 1e-7:
                            assessment["diagnostics"].append({"code": "note-velocity", "instanceId": instance,
                                                               "frame": note["startFrame"],
                                                               "expected": note["velocity"] / 127, "actual": velocity})
            assessment["status"] = "mismatch" if assessment["diagnostics"] else "matched"
            phases[phase] = {**assessment, "traceSha256": {key: value["sha256"] for key, value in captures.items()}}
            if protocol == "vst3":
                phases[phase]["vst3ProcessModes"] = {key: value["processModes"] for key, value in captures.items()}
        result[role] = {"protocol": protocol, "sampleRate": rate, "addressing": addressing,
                        "instrumentSha256": instrument, "phases": phases}
        if required_mode is not None:
            result[role]["requiredProcessMode"] = required_mode
    report = {"scope": "reviewed-dawproject-isolated-note-delivery", "pitch": pitch, "dawproject": saved["dawproject"],
              "status": "matched" if all(p["status"] == "matched" for h in result.values()
                                         for p in h["phases"].values()) else "mismatch", "hosts": result}
    if compare_pcm and report["status"] == "matched":
        report["pcm"] = compare_callback_pcm(delivery, result)
        report["status"] = report["pcm"]["status"]
    return report


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reopen_capture", type=Path)
    parser.add_argument("delivery_capture", type=Path)
    parser.add_argument("--compare-pcm", action="store_true")
    args = parser.parse_args()
    try:
        report = verify(args.reopen_capture, args.delivery_capture, compare_pcm=args.compare_pcm)
    except (KeyError, OSError, TypeError, ValueError, EXPORT.SdkError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["status"] == "matched" else 1)
