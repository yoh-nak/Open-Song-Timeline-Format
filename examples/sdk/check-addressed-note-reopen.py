# SPDX-License-Identifier: MIT
"""Compare saved gates, CLAP note addresses and PCM before and after reopen."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools-editing"))
from check_stacked_note_daw import assess_clap_traces, clap_timeline_frame, read_bounded, read_wave

pcm_reader = import_module("check-held-note-loop-capture")
playback = import_module("check-basic-graph-host-playback")
RATE = 48000
FRAMES = 8000
EXPRESSION = (3600, 6, 32 / 127)


def fixture_notes(second_channel):
    return [
        {"noteId": "first-a", "instanceId": "lead", "startFrame": 0, "endFrame": 4800,
         "pitch": 69, "velocity": 64, "channel": 0},
        {"noteId": "second-a", "instanceId": "lead", "startFrame": 2400, "endFrame": 7200,
         "pitch": 69, "velocity": 96, "channel": second_channel},
    ]


def saved_gate_observation(source, intended):
    fields = ("startFrame", "endFrame", "channel", "pitch", "velocity")
    rows = source.decode("utf-8").splitlines()
    if len(rows) != len(intended):
        raise ValueError("Expected two independently read saved-note rows.")
    observed, diagnostics = [], []
    for row, note in zip(rows, intended, strict=True):
        parts = row.split(",")
        if len(parts) != len(fields):
            raise ValueError("Expected start, end, channel, pitch and velocity.")
        current = dict(zip(fields, map(int, parts), strict=True))
        observed.append(current)
        for field in fields:
            if current[field] != note[field]:
                diagnostics.append({"code": "saved-note-field-mismatch", "targetId": note["noteId"],
                                    "pointer": f"/notes/{len(observed) - 1}/{field}",
                                    "expected": note[field], "actual": current[field]})
    return {"status": "mismatch" if diagnostics else "matched", "notes": observed, "diagnostics": diagnostics}


def event_signature(events):
    """Normalize instance-local IDs to the order in which note-ons acquired them."""
    names = {}
    normalized = []
    for event in events:
        if type(event.get("value")) not in (float, int) or not isfinite(event["value"]):
            raise ValueError("Expected finite note and expression values.")
        note_id = event["noteId"]
        if event["type"] == 0 and note_id >= 0:
            names.setdefault(note_id, len(names))
        target = note_id if note_id < 0 else names.get(note_id, "unbound")
        normalized.append([
            clap_timeline_frame(event, RATE), event["type"], target, event["port"], event["channel"],
            event["key"], event["expression"], event["value"],
        ])
    return normalized


def read_reference(path):
    rate, samples, _, _ = read_wave(path)
    if rate != RATE or len(samples) < 2 * FRAMES:
        raise ValueError("Expected a 48 kHz independent stereo reference.")
    return list(zip(samples[:2 * FRAMES:2], samples[1:2 * FRAMES:2], strict=True))


def assess(project, saved_path, trace_path, pcm_path, intended, reference, plain_reference):
    saved = saved_gate_observation(read_bounded(saved_path, 4096), intended)
    raw = read_bounded(trace_path, 256_000)
    delivery = assess_clap_traces({"projectIdentity": project, "notes": intended}, RATE,
                                 {"lead": ("transport", raw)}, EXPRESSION)
    trace = json.loads(raw)
    events = trace["events"]
    signature = event_signature(events)
    starts = [event for event in events if event["type"] == 0]
    if len(starts) == len(intended):
        for index, (event, note) in enumerate(zip(starts, intended, strict=True)):
            if abs(event["value"] - note["velocity"] / 127) > 1e-9:
                delivery["diagnostics"].append({
                    "code": "clap-note-velocity", "note": index,
                    "expected": note["velocity"] / 127, "actual": event["value"],
                })
    for diagnostic in delivery["diagnostics"]:
        index = diagnostic.get("note")
        if index is None and diagnostic["code"].startswith("clap-expression"):
            index = 0
        diagnostic["targetId"] = intended[index]["noteId"] if index is not None else "lead"
        diagnostic["pointer"] = f"/notes/{index}" if index is not None else "/events"
    if delivery["diagnostics"]:
        delivery["status"] = "mismatch"
    origin = {event["frame"] - clap_timeline_frame(event, RATE) for event in events}
    if len(origin) != 1:
        raise ValueError("Expected one stable project-to-capture origin for the note events.")
    (start,) = origin
    pcm = pcm_reader.read_callback_pcm(pcm_path, trace.get("callbackPcm"))
    if start < 0 or (start + FRAMES) * 8 > len(pcm):
        raise ValueError("The callback PCM does not cover the addressed note fixture and tail.")
    aligned = pcm[start * 8:(start + FRAMES) * 8]
    signal = playback.check_signal(reference, struct.iter_unpack("<ff", aligned), playback.ABSOLUTE_ERROR)
    result = {"saved": saved, "delivery": delivery, "pcm": {**signal, "identity": playback.identify(aligned)}}
    if plain_reference is not None:
        result["pcmWithoutExpression"] = playback.check_signal(
            plain_reference, struct.iter_unpack("<ff", aligned), playback.ABSOLUTE_ERROR,
        )
    return result, signature


def assess_reopen(project, before_paths, reopened_paths, intended, reference, plain_reference=None):
    before, before_events = assess(project, *before_paths, intended, reference, plain_reference)
    reopened, reopened_events = assess(project, *reopened_paths, intended, reference, plain_reference)
    repeat = {
        "savedNotes": before["saved"]["notes"] == reopened["saved"]["notes"],
        "eventSemantics": before_events == reopened_events,
        "pcmBytes": before["pcm"]["identity"] == reopened["pcm"]["identity"],
    }
    matched = all(repeat.values()) and all(
        row["saved"]["status"] == row["delivery"]["status"] == "matched"
        and row["pcm"]["firstDifference"] is None for row in (before, reopened)
    )
    return {"status": "matched" if matched else "refused", "before": before, "reopened": reopened, "repeat": repeat}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("reference_wave", type=Path, help="Independent addressed-expression stereo reference")
    parser.add_argument("--plain-wave", type=Path, help="Independent gate-only stereo control")
    parser.add_argument("--before", type=Path, nargs=3, required=True, metavar=("NOTES", "TRACE", "PCM"))
    parser.add_argument("--reopened", type=Path, nargs=3, required=True, metavar=("NOTES", "TRACE", "PCM"))
    parser.add_argument("--second-channel", type=int, choices=(0, 1), default=0)
    args = parser.parse_args()
    try:
        project = playback.binary_identity(args.project)
        reference = read_reference(args.reference_wave)
        plain_reference = read_reference(args.plain_wave) if args.plain_wave else None
        references = {"addressed": playback.binary_identity(args.reference_wave)}
        if args.plain_wave is not None:
            references["gateOnly"] = playback.binary_identity(args.plain_wave)
        intended = fixture_notes(args.second_channel)
        results = assess_reopen(project, args.before, args.reopened, intended, reference, plain_reference)
    except (OSError, TypeError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps({**results, "intended": intended, "references": references}, indent=2))
    return int(results["status"] != "matched")


if __name__ == "__main__":
    raise SystemExit(main())
