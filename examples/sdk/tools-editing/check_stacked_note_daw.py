"""Check overlapping note lifetimes and reload fidelity using four DAW exports."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path

from check_sidechain_daw_wave import TOLERANCE, read_wave


def assess_saved_notes(project, observation, wave_report, first_off, second_off):
    """Bind a receiver's saved-note observation to a project and two checked exports."""
    if not isinstance(observation, dict) or observation.get("format") != "OSTF-DAWSavedStackedNotes-1":
        raise ValueError("Expected a saved stacked-note observation.")
    host = observation.get("hostBuild")
    if not isinstance(host, str) or not host.strip():
        raise ValueError("The receiver build was not recorded.")
    identity = {"sha256": sha256(project).hexdigest(), "byteLength": len(project)}
    if observation.get("projectIdentity") != identity:
        raise ValueError("Saved project identity differs from the note observation.")
    exports = {name: wave_report["artifacts"][name]["identity"] for name in ("stacked", "reopened")}
    if observation.get("exports") != exports or observation.get("sampleRateHz") != wave_report["sampleRateHz"]:
        raise ValueError("The note observation does not bind to the checked WAV exports.")
    notes = observation.get("notes")
    if not isinstance(notes, list) or len(notes) != 2 or not all(isinstance(note, dict) for note in notes):
        raise ValueError("Expected two saved notes.")
    for note, end in zip(notes, (first_off, second_off), strict=True):
        if (type(note.get("pitch")) is not int or not 0 <= note["pitch"] <= 127
                or type(note.get("channel")) is not int or not 0 <= note["channel"] < 16
                or type(note.get("startFrame")) is not int or not 0 <= note["startFrame"] < end
                or type(note.get("endFrame")) is not int or note["endFrame"] != end
                or not isinstance(note.get("instanceId"), str) or not note["instanceId"]
                or ("noteId" in note and (not isinstance(note["noteId"], str) or not note["noteId"]))):
            raise ValueError("Invalid saved note or gate boundary.")
    if notes[0]["pitch"] != notes[1]["pitch"] or not notes[0]["startFrame"] < notes[1]["startFrame"] < first_off:
        raise ValueError("The saved notes must overlap at one pitch.")
    identities = {note["noteId"] for note in notes if "noteId" in note}
    return {"hostBuild": host, "projectIdentity": identity, "notes": notes,
            "observedDistinctNoteIds": len(identities) == 2,
            "observedInstanceCount": len({note["instanceId"] for note in notes}),
            "runtimeNoteIdDelivery": "unverified"}


def read_bounded(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path.name} exceeds the fixture input limit.")
    return data


def retain_capture_file(path, limit, output=None):
    data = read_bounded(path, limit)
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("xb") as stream:
            stream.write(data)
    return data


def clap_timeline_frame(event, sample_rate, *, loop=False):
    """Read the song-frame coordinate from the CLAP seconds timeline."""
    seconds_flag, playing_flag, loop_flag, preroll_flag = 4, 16, 64, 128
    flags, seconds, start, offset = (event.get(key) for key in (
        "transportFlags", "transportSecondsQ31", "transportOffset", "offset"))
    required = seconds_flag | playing_flag | (loop_flag if loop else 0)
    excluded = preroll_flag | (0 if loop else loop_flag)
    if (any(type(value) is not int for value in (flags, seconds, start, offset))
            or not 0 <= flags < 2**32 or flags & required != required or flags & excluded
            or not 0 <= seconds < 2**63 or not 0 <= start <= offset < 2**32):
        expected = "with loop active and without preroll" if loop else "without loop or preroll"
        raise ValueError(f"Expected a playing CLAP seconds timeline {expected}.")
    # CLAP seconds use 31 fractional bits. Round to the nearest frame before adding the event offset.
    return (seconds * sample_rate + 2**30) // 2**31 + offset - start


def read_vst3_capture(path, sample_rate, *, project_start=0, project_end=None):
    raw = read_bounded(path, 1_000_000)
    return normalize_vst3_capture(json.loads(raw), path.name, sha256(raw).hexdigest(), sample_rate,
                                  project_start=project_start, project_end=project_end)


def normalize_vst3_capture(trace, filename, digest, sample_rate, *, project_start=0, project_end=None):
    if (not isinstance(trace, dict) or trace.get("sampleRate") != sample_rate
            or type(trace.get("omitted")) is not int or trace["omitted"] != 0
            or not isinstance(trace.get("events"), list) or not trace["events"]):
        raise ValueError("Expected a complete VST3 trace with events at the comparison sample rate.")
    keys = ("type", "noteId", "bus", "channel", "key", "expressionTypeId", "blockError")
    events = []
    modes = set()
    origin = None
    previous_activation = -1
    excluded = 0
    if (type(project_start) is not int or project_start < 0
            or (project_end is None and project_start != 0)
            or (project_end is not None and (type(project_end) is not int or project_end <= project_start))):
        raise ValueError("Expected an ordered project frame range.")
    for event in trace["events"]:
        if (not isinstance(event, dict)
                or any(type(event.get(key)) is not int
                       for key in (*keys, "processMode", "projectBlockFrame", "offset"))
                or event["projectBlockFrame"] < 0 or event["offset"] < 0
                or type(event.get("value")) not in (int, float) or not isfinite(event["value"])):
            raise ValueError("Expected VST3 events with valid project positions and values.")
        frame = event["projectBlockFrame"] + event["offset"]
        if project_end is not None:
            activation_block = event.get("blockFrame")
            if type(activation_block) is not int or activation_block < 0:
                raise ValueError("A scoped VST3 trace needs a valid activation clock.")
            activation = activation_block + event["offset"]
            if activation < previous_activation:
                raise ValueError("The VST3 activation clock moves backwards.")
            previous_activation = activation
            if origin is None:
                if frame != project_start:
                    raise ValueError("A scoped VST3 trace must begin with an event at the project start frame.")
                origin = activation - project_start
            # A host can send preview or reset events after the observed transport window.
            if activation >= origin + project_end:
                excluded += 1
                continue
            if activation - origin != frame:
                raise ValueError("The project clock disagrees with the activation clock inside the VST3 window.")
        if events and frame < events[-1]["frame"]:
            raise ValueError("Expected one monotonic project render in each VST3 trace.")
        events.append({"frame": frame, **{key: event[key] for key in keys}, "value": event["value"]})
        modes.add(event["processMode"])
    result = {"file": filename, "sha256": digest, "processModes": sorted(modes), "events": events}
    if project_end is not None:
        result.update(projectFrameRange=[project_start, project_end], activationOriginFrame=origin, excludedEvents=excluded)
    return result


def assess_clap_traces(saved, sample_rate, captures, expression=None):
    """Compare one isolated CLAP activation per saved instance on the export's frame axis."""
    notes = saved["notes"]
    if set(captures) != {note["instanceId"] for note in notes}:
        raise ValueError("Provide exactly one CLAP trace for each saved instance.")
    timelines = {}
    for instance, (origin, raw) in captures.items():
        trace = json.loads(raw)
        transport = origin == "transport"
        if ((not transport and (type(origin) is not int or origin < 0)) or not isinstance(trace, dict)
                or trace.get("sampleRate") != sample_rate or type(trace.get("omitted")) is not int
                or trace["omitted"] != 0 or not isinstance(trace.get("events"), list)):
            raise ValueError("Invalid CLAP trace, sample rate, frame origin or omission count.")
        events = []
        previous = 0 if transport else origin
        previous_timeline = 0
        for event in trace["events"]:
            if (not isinstance(event, dict)
                    or any(type(event.get(key)) is not int
                           for key in ("frame", "type", "noteId", "port", "channel", "key", "expression"))
                    or event["frame"] < previous):
                raise ValueError("Expected ordered CLAP events at or after the export origin.")
            previous = event["frame"]
            frame = clap_timeline_frame(event, sample_rate) if transport else event["frame"] - origin
            if frame < previous_timeline:
                raise ValueError("The CLAP song position moves backwards within the fixture.")
            previous_timeline = frame
            events.append({**event, "frame": frame})
        timelines[instance] = events
    return {**assess_note_delivery(notes, timelines, "clap", expression),
            "projectIdentity": saved["projectIdentity"], "sampleRateHz": sample_rate,
            "captures": {instance: {"sha256": sha256(raw).hexdigest(),
                                    **({"origin": "clap-seconds-timeline"} if origin == "transport"
                                       else {"originFrame": origin})}
                         for instance, (origin, raw) in captures.items()},
            "expectedExpression": (None if expression is None else
                                   dict(zip(("frame", "expressionId", "value"), expression, strict=True)))}


def assess_note_delivery(notes, timelines, protocol, expression=None):
    diagnostics, gates, expressions = [], [], []
    tolerance = 1e-7 if protocol == "vst3" else 1e-9
    for instance, events in timelines.items():
        for event in events:
            if (expression is not None and event["type"] == 4
                    and event["expression"] == expression[1] and event["frame"] == expression[0]):
                expressions.append((instance, event))
            if event.get("blockError", 0):
                diagnostics.append({"code": f"{protocol}-block-rejected", "instanceId": instance,
                                    "frame": event["frame"], "error": event["blockError"]})
        expected = [(index, note) for index, note in enumerate(notes) if note["instanceId"] == instance]
        starts = [event for event in events if event["type"] == 0]

        def diagnostic(code, **detail):
            diagnostics.append({"code": f"{protocol}-{code}", "instanceId": instance, **detail})

        if len(starts) != len(expected):
            diagnostic("native-note-on-count", expected=len(expected), actual=len(starts))
            continue
        if len({start["noteId"] for start in starts if start["noteId"] >= 0}) != len(starts):
            diagnostic("note-id-not-distinct")
        for (index, note), start in zip(expected, starts, strict=True):
            address = {key: start[key] for key in ("noteId", "port", "channel", "key")}
            frame = start["frame"]
            if frame != note["startFrame"]:
                diagnostic("note-on-frame", note=index, expected=note["startFrame"], actual=frame)
            if (start["key"] != note["pitch"] or start["port"] < 0 or start["noteId"] < 0
                    or (protocol == "vst3" and start["port"] != 0)):
                diagnostic("note-address", note=index, actual=address)
            if start["channel"] != note["channel"]:
                diagnostic("note-channel", note=index, expected=note["channel"], actual=start["channel"])
            releases = [event for event in events if event["type"] in (1, 2)
                        and event["frame"] >= start["frame"]
                        and all(event[key] in (-1, value) for key, value in address.items())]
            end = releases[0]["frame"] if releases else None
            if end != note["endFrame"]:
                diagnostic("note-release-frame", note=index, expected=note["endFrame"], actual=end)
            if (len(releases) != 1 or releases[0]["type"] != 1
                    or any(releases[0][key] != value for key, value in address.items())):
                diagnostic("note-off-not-addressed", note=index)
            gates.append({"note": index, "instanceId": instance, **address,
                          "startFrame": frame, "endFrame": end})
    if expression is not None:
        frame, _, value = expression
        target = next((gate for gate in gates if gate["note"] == 0), None)
        detail = {"instanceId": notes[0]["instanceId"], "frame": frame}
        if len(expressions) != 1:
            diagnostics.append({"code": f"{protocol}-expression-missing-or-ambiguous", **detail, "count": len(expressions)})
        elif target is not None:
            instance, event = expressions[0]
            keys = ("noteId", "port", "channel", "key")
            if protocol == "vst3" and event["expression"] >= 0:
                keys = ("noteId", "port")
            expected = {"instanceId": target["instanceId"], **{key: target[key] for key in keys}}
            actual = {"instanceId": instance, **{key: event[key] for key in keys}}
            if actual != expected:
                diagnostics.append({"code": f"{protocol}-expression-target", **detail, "expected": expected, "actual": actual})
            elif target["endFrame"] is None or not target["startFrame"] <= frame < target["endFrame"]:
                diagnostics.append({"code": f"{protocol}-expression-outside-gate", **detail})
            elif (type(event.get("value")) not in (float, int)
                  or not isfinite(event["value"]) or abs(event["value"] - value) > tolerance):
                diagnostics.append({"code": f"{protocol}-expression-value", **detail, "expected": value})
    return {"status": "mismatch" if diagnostics else "matched", "gates": gates, "diagnostics": diagnostics}


def assess_vst3_traces(saved, sample_rate, captures, expression=None):
    """Compare VST3 bus and note addresses against saved gates before export acceptance."""
    notes = saved["notes"]
    if set(captures) != {note["instanceId"] for note in notes}:
        raise ValueError("Provide exactly one VST3 trace for each saved instance.")
    timelines = {
        instance: [
            {**event, "port": event["bus"], "type": {0: 0, 1: 1, 3: 4, 4: 4}.get(event["type"], -1),
             "expression": -1 if event["type"] == 3 else event["expressionTypeId"]}
            for event in capture["events"]
        ]
        for instance, capture in captures.items()
    }
    return {
        **assess_note_delivery(notes, timelines, "vst3", expression),
        "projectIdentity": saved["projectIdentity"], "sampleRateHz": sample_rate,
        "captures": {instance: {key: capture[key] for key in ("file", "sha256", "processModes")}
                     for instance, capture in captures.items()},
        "expectedExpression": (None if expression is None else
                               {"frame": expression[0], "kind": "pressure" if expression[1] == -1 else "volume",
                                "value": expression[2]}),
    }


def assess(first, second, stacked, reopened, first_off, second_off, release):
    rate, first_pcm, _, _ = first
    frames = len(first_pcm) // 2
    if any(wave[0] != rate or len(wave[1]) != frames * 2 for wave in (second, stacked, reopened)):
        raise ValueError("All WAVs must have the same sample rate and frame count.")
    if release < 0 or not 0 < first_off <= first_off + release < second_off <= second_off + release < frames:
        raise ValueError("The exports must include a held interval after the first release and silence after the second.")

    second_pcm, stacked_pcm, reopened_pcm = second[1], stacked[1], reopened[1]
    held_start = (first_off + release) * 2
    held_end = second_off * 2
    tail_end = (second_off + release) * 2
    if (max(map(abs, first_pcm[:first_off * 2])) <= TOLERANCE
            or max(map(abs, first_pcm[held_start:])) > TOLERANCE
            or max(map(abs, second_pcm[held_start:held_end])) <= TOLERANCE
            or max(map(abs, second_pcm[tail_end:])) > TOLERANCE):
        raise ValueError("The solo controls must establish both note lifetimes and the release bound.")

    diagnostics = []

    def difference(expected, actual, code, sample_offset=0):
        peak = 0.0
        first_mismatch = None
        for index, (target, observed) in enumerate(zip(expected, actual, strict=True)):
            error = abs(target - observed)
            peak = max(peak, error)
            if first_mismatch is None and error > TOLERANCE:
                first_mismatch = index + sample_offset
        if first_mismatch is not None:
            diagnostics.append({"code": code, "frame": first_mismatch // 2,
                                "channel": ("left", "right")[first_mismatch % 2]})
        return peak

    peak = difference((a + b for a, b in zip(first_pcm, second_pcm, strict=True)), stacked_pcm,
                      "stacked-pcm-mismatch")
    difference(second_pcm[held_start:held_end], stacked_pcm[held_start:held_end],
               "note-release-not-independent", sample_offset=held_start)
    reopen_peak = difference(stacked_pcm, reopened_pcm, "reopen-pcm-mismatch")
    return {"sampleRateHz": rate, "frames": frames, "absoluteTolerance": TOLERANCE,
            "maxAbsoluteError": peak, "reopenMaxAbsoluteError": reopen_peak,
            "reopenSamplesExactlyEqual": stacked_pcm == reopened_pcm, "diagnostics": diagnostics,
            "artifacts": {name: {"identity": wave[2], "encoding": wave[3]}
                          for name, wave in zip(("first", "second", "stacked", "reopened"),
                                                (first, second, stacked, reopened), strict=True)}}


def assess_expression(first, second, expressed, reopened, frame, ratio, first_off):
    rate, first_pcm, _, _ = first
    frames = len(first_pcm) // 2
    if any(wave[0] != rate or len(wave[1]) != frames * 2 for wave in (second, expressed, reopened)):
        raise ValueError("All expression WAVs must match the solo exports' sample rate and frame count.")
    if not 0 <= frame < first_off <= frames or not isfinite(ratio) or not 0 <= ratio < 1:
        raise ValueError("The expression must attenuate the first note during the overlap.")
    second_pcm = second[1]
    start, end = frame * 2, first_off * 2
    if min(max(map(abs, pcm[start:end])) for pcm in (first_pcm, second_pcm)) * (1 - ratio) <= TOLERANCE:
        raise ValueError("Both solo notes must be audible enough after the expression to identify its target.")
    if max(abs(a - b) for a, b in zip(first_pcm[start:end], second_pcm[start:end], strict=True)) * (1 - ratio) <= TOLERANCE:
        raise ValueError("Use distinct solo waveforms to distinguish expression applied to the wrong note.")

    # This fixture uses immediate linear gain that holds through the targeted voice's release.
    expected = tuple(a * (ratio if index >= start else 1) + b
                     for index, (a, b) in enumerate(zip(first_pcm, second_pcm, strict=True)))
    diagnostics = []
    outputs = {}
    for name, wave in (("expressed", expressed), ("reopened", reopened)):
        errors = tuple(abs(sample - target) for target, sample in zip(expected, wave[1], strict=True))
        mismatch = next((index for index, error in enumerate(errors) if error > TOLERANCE), None)
        if mismatch is not None:
            diagnostics.append({"code": "note-expression-mismatch", "output": name, "frame": mismatch // 2,
                                "channel": ("left", "right")[mismatch % 2]})
        outputs[name] = {"identity": wave[2], "encoding": wave[3], "maxAbsoluteError": max(errors)}
    return {"frame": frame, "target": "first", "linearRatio": ratio, "outputs": outputs,
            "reopenSamplesExactlyEqual": expressed[1] == reopened[1], "diagnostics": diagnostics}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("first", "second", "stacked", "reopened"):
        parser.add_argument(name, type=Path)
    for name in ("first-off", "second-off", "release"):
        parser.add_argument(f"--{name}", type=int, required=True, metavar="FRAMES")
    parser.add_argument("--expression-wavs", nargs=2, type=Path, metavar=("EXPRESSED", "REOPENED"))
    parser.add_argument("--expression-frame", type=int)
    parser.add_argument("--expression-ratio", type=float)
    parser.add_argument("--saved-notes", nargs=2, type=Path, metavar=("PROJECT", "OBSERVATION"),
                        help="Bind saved notes and device instances to the project and WAV exports")
    parser.add_argument("--clap-trace", nargs=3, action="append", metavar=("INSTANCE", "ORIGIN", "TRACE"),
                        help="Compare a CLAP activation. ORIGIN is the export start frame or 'transport'.")
    parser.add_argument("--clap-expression", nargs=3, metavar=("FRAME", "EXPRESSION_ID", "VALUE"),
                        help="Expect one native expression at this frame addressed to the first saved note")
    parser.add_argument("--vst3-trace", nargs=2, action="append", metavar=("INSTANCE", "TRACE"),
                        help="Verify one VST3 activation for a saved instance using project frames")
    parser.add_argument("--vst3-expression", nargs=3, metavar=("FRAME", "KIND", "VALUE"),
                        help="Expect pressure or volume addressed to the first saved note")
    args = parser.parse_args()
    try:
        first, second = read_wave(args.first), read_wave(args.second)
        result = assess(first, second, read_wave(args.stacked), read_wave(args.reopened),
                        args.first_off, args.second_off, args.release)
        if args.saved_notes:
            project, observation = args.saved_notes
            result["savedNotes"] = assess_saved_notes(read_bounded(project, 2_000_000),
                                                      json.loads(read_bounded(observation, 65536)),
                                                      result, args.first_off, args.second_off)
        if args.clap_expression and not args.clap_trace:
            raise ValueError("CLAP expression comparison requires a CLAP trace.")
        if args.clap_trace:
            if not args.saved_notes:
                raise ValueError("CLAP trace comparison requires the saved project and observation.")
            captures = {instance: ("transport" if origin == "transport" else int(origin),
                                   read_bounded(Path(path), 1_000_000))
                        for instance, origin, path in args.clap_trace}
            if len(captures) != len(args.clap_trace):
                raise ValueError("Provide only one CLAP trace per instance.")
            expression = None
            if args.clap_expression:
                frame, expression_id, value = args.clap_expression
                expression = int(frame), int(expression_id), float(value)
                start = result["savedNotes"]["notes"][1]["startFrame"]
                if not start <= expression[0] < args.first_off or expression[1] < 0 or not isfinite(expression[2]):
                    raise ValueError("The expected CLAP expression must be finite and within the saved overlap.")
            result["clapTrace"] = assess_clap_traces(result["savedNotes"], result["sampleRateHz"], captures, expression)
        if args.vst3_expression and not args.vst3_trace:
            raise ValueError("VST3 expression comparison requires a VST3 trace.")
        if args.vst3_trace:
            if not args.saved_notes:
                raise ValueError("VST3 trace comparison requires the saved project and observation.")
            captures = {instance: read_vst3_capture(Path(path), result["sampleRateHz"])
                        for instance, path in args.vst3_trace}
            if len(captures) != len(args.vst3_trace):
                raise ValueError("Provide only one VST3 trace per instance.")
            expression = None
            if args.vst3_expression:
                frame, kind, value = args.vst3_expression
                types = {"pressure": -1, "volume": 0}
                if kind not in types:
                    raise ValueError("Use pressure or volume for the expected VST3 expression.")
                expression = int(frame), types[kind], float(value)
                start = result["savedNotes"]["notes"][1]["startFrame"]
                if not start <= expression[0] < args.first_off or not 0 <= expression[2] <= 1:
                    raise ValueError("VST3 expression must have a normalized value within the saved overlap.")
            result["vst3Trace"] = assess_vst3_traces(result["savedNotes"], result["sampleRateHz"], captures, expression)
        options = args.expression_wavs, args.expression_frame, args.expression_ratio
        if any(value is not None for value in options):
            if None in options:
                raise ValueError("Provide both expression WAVs, the expression frame and its linear ratio.")
            result["expression"] = assess_expression(first, second, *(read_wave(path) for path in args.expression_wavs),
                                                    args.expression_frame, args.expression_ratio, args.first_off)
    except (OSError, ValueError, OverflowError) as exc:
        result = {"diagnostics": [{"code": "invalid-fixture", "reason": str(exc)}]}
    print(json.dumps(result, indent=2))
    return int(any(result.get(key, {}).get("diagnostics") for key in ("expression", "clapTrace", "vst3Trace"))
               or bool(result["diagnostics"]))


if __name__ == "__main__":
    raise SystemExit(main())
