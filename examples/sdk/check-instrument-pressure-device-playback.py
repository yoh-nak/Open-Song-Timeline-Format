# SPDX-License-Identifier: MIT
"""Verify addressed pressure and isolated gain at the instrument and digital outputs."""

from argparse import ArgumentParser
from base64 import b64decode
import json
from math import isfinite
from pathlib import Path

from device_playback_evidence import MARKED, PACKETS, identity, verify_output
import instrument_pressure_delivery as GAIN

FRAMES = GAIN.PLAYBACK_FRAMES
TOLERANCE = 2 ** -22


def voice(trace_path, plan, expected_gates, start, route, index):
    trace = json.loads(PACKETS.read_bounded(trace_path, 1024 * 1024))
    controls = [event for event in trace["events"] if event["type"] not in (0, 1)]
    note_trace = {**trace, "events": [event for event in trace["events"] if event["type"] in (0, 1)]}
    events = GAIN.overlap.read_notes(note_trace, ((64, 96)[index],), project_start=start)
    expected = expected_gates[index]
    if ([(event["frame"], event["type"], event["channel"]) for event in events]
            != [(expected["startFrame"], "on", expected["channel"]), (expected["endFrame"], "off", expected["channel"])]
            or events[0]["noteId"] != events[1]["noteId"]):
        raise ValueError("Delivered note lifetime or address differs from the score.")
    delivered = None
    if route == "isolated-instance-gain":
        delivered = GAIN.read_gain(trace, events, plan if index == 0 else None, project_start=start)
    elif route == "native-pressure" and index == 0:
        event, = controls
        origin = GAIN.overlap.clock.clap_timeline_frame(event, GAIN.overlap.RATE)
        if (event["type"] != 4 or event["expression"] != GAIN.capture.CLAP_PRESSURE or event["port"] != 0
                or event["channel"] != expected["channel"] or event["key"] != expected["pitch"]
                or event["noteId"] < 0 or event["noteId"] != events[0]["noteId"]
                or origin - start != plan["steps"][1]["frame"]
                or not isfinite(event["value"]) or abs(event["value"] - plan["linearRatio"]) > 1e-7):
            raise ValueError("The pressure event did not reach the first addressed voice.")
        delivered = {"frame": origin - start, "noteId": event["noteId"], "ratio": event["value"]}
    elif controls:
        raise ValueError("Unexpected expression in the clean voice or native-pressure loss control.")
    pcm_name = trace["callbackPcm"]["file"]
    if Path(pcm_name).name != pcm_name:
        raise ValueError("Expected a sibling callback recording.")
    _, samples, timing = GAIN.playback_slice(
        trace, PACKETS.read_bounded(trace_path.with_name(pcm_name), 8 * 1024 * 1024), project_start=start)
    return samples, {"events": events, "expression": delivered, "callbackTiming": timing}


def verify(directory, module, project, archive, preset, solo, offline, trace_paths):
    transfer = GAIN.capture.transfer
    instrument_id = transfer.NATIVE_NOTE_PLUGIN_ID
    authorization, score, state = transfer.authorize_required_preset(
        PACKETS.read_bounded(archive, transfer.LIMITS.max_archive_bytes),
        PACKETS.read_bounded(preset, 4096), instrument_id)
    if state is None:
        raise ValueError("The supplied preset is not authorized for the saved score.")
    notes, _ = GAIN.capture.score_reader.stacked_note_inputs(score)
    plan = GAIN.plan_isolated_gain(score, instrument_id, state, {note.id: str(i) for i, note in enumerate(notes)})
    gates, _, _ = GAIN.capture.audition_plan(score)
    host = json.loads(PACKETS.read_bounded(directory / "host-observation.json", 16384))
    process, = host["processes"]
    route, start = host["expressionRoute"], host["projectStartFrame"]
    if (route not in ("native-pressure", "isolated-instance-gain", "native-pressure-not-delivered") or start != 12000
            or host["sampleRateHz"] != GAIN.overlap.RATE or host["nullAudio"] is not False
            or host["module"] != identity(module) or process["project"] != identity(project)):
        raise ValueError("The host observation differs from the reviewed device-backed audition.")
    source_observation = {}
    if route == "native-pressure-not-delivered":
        path = directory / "pressure-input.json"
        recorded = json.loads(PACKETS.read_bounded(path, 4096))
        if recorded != {"instance": 0, "relativeFrame": plan["steps"][1]["frame"],
                        "channel": gates[0]["channel"], "pitch": gates[0]["pitch"],
                        "value": plan["midiValue"], "pressureCount": 1}:
            raise ValueError("Expected saved pressure input for the loss control.")
        source_observation = {"observedPressureInput": recorded, "inputObservation": identity(path)}
    callbacks, voices = [], []
    for index, trace_path in enumerate(trace_paths):
        if b64decode(PACKETS.read_bounded(directory / f"state-{index}.b64", 4096), validate=True) != state:
            raise ValueError("The restored instance state differs from the authorized preset.")
        pcm, lane = voice(trace_path, plan, gates, start, route, index)
        callbacks.append(pcm)
        voices.append(lane)
    reference = GAIN.packed_wave(PACKETS.read_bounded, offline)[1][:FRAMES * 2]
    untreated = GAIN.packed_wave(PACKETS.read_bounded, solo)[1][:FRAMES * 2]
    if callbacks[1] != untreated:
        raise ValueError("The untreated voice differs from its solo reference.")
    peak = max(abs(a + b - target) for a, b, target in zip(*callbacks, reference, strict=True))
    if peak > TOLERANCE:
        raise ValueError("The restored processor mix differs from the reviewed offline audition.")
    receipt = json.loads(PACKETS.read_bounded(directory / "process.json", 3 * 1024 * 1024))
    if process["pid"] != receipt["processId"] or process["pid"] != receipt["endpoint"]["processId"]:
        raise ValueError("Both audio streams must identify the observed host process.")
    output = {kind: verify_output(directory / f"{kind}.f32le", record, reference,
                                endpoint=kind == "endpoint", sample_rate=GAIN.overlap.RATE, tolerance=TOLERANCE)
              for kind, record in (("process", receipt), ("endpoint", receipt["endpoint"]))}
    return {"format": "OSTF-InstrumentPressureDevicePlayback-1", "scope": "isolated-instances-digital-playback",
            "route": route, "archiveIdentity": authorization["archiveIdentity"], "host": host["host"],
            "module": host["module"], "project": process["project"], "processId": process["pid"],
            "offline": identity(offline), "untreatedSolo": identity(solo), "untreatedSoloPcmMatched": True,
            "targetNoteId": plan["targetNoteId"], "voices": voices, "callbackMixMaxAbsoluteError": peak,
            **source_observation, **output}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("directory", "module", "project", "archive", "preset", "solo", "offline"):
        parser.add_argument(name, type=Path)
    parser.add_argument("trace_paths", nargs=2, type=Path)
    try:
        print(json.dumps(verify(**vars(parser.parse_args())), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify the instrument playback: {error}\n")


if __name__ == "__main__":
    main()
