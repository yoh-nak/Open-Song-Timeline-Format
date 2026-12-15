# SPDX-License-Identifier: MIT
"""Check an explicit MPE audition route against the same addressed-note intent."""

from argparse import ArgumentParser
from copy import deepcopy
from importlib import import_module
import json
from pathlib import Path
import struct

from ostf_sdk import read_core_source_frame_positions

native = import_module("check-addressed-note-reopen")
planner = import_module("check-mpe-adoption")
player = import_module("check-mpe-player")
delivery = import_module("check-mpe-clap-delivery")
HERE = Path(__file__).resolve().parent
FRAME_SCALE = 1200
FIXTURE_ROUTE = {"profile": "midi-ci-mpe", "manager": 1, "members": [2, 3]}
EVIDENCE_FILES = (
    "intent.mid", "captured.rpp", "expressed.wav", "route-comparison.json",
    "before/notes-0.json", "before/notes-0.f32", "after/notes-0.json", "after/notes-0.f32",
    "native/captured.rpp", "native/before-notes.csv", "native/after-notes.csv",
    "native/before/notes-0.json", "native/before/notes-0.f32",
    "native/after/notes-0.json", "native/after/notes-0.f32",
)
ISOLATION_FILES = (
    "intent.mid", "captured.rpp", "expressed.wav", "dual-mpe-route.json",
    "before-notes.csv", "after-notes.csv",
    "before/notes-0.json", "before/notes-0.f32", "after/notes-0.json", "after/notes-0.f32",
    "before-retargeted.json", "retargeted-refusal.json",
)


def fixture_plan(score):
    prepared = planner.prepare(score, FIXTURE_ROUTE)
    if prepared["status"] != "prepared":
        raise ValueError("The source does not fit the explicit two-member audition route.")
    messages = prepared["messages"]
    positions = read_core_source_frame_positions(
        score, sorted({row[0] for row in messages}), native.RATE, len(score), 2000,
    )
    if any(position.denominator != "1" for position in positions):
        raise ValueError("Expected exact source-frame positions for the audition scale.")
    frames = {position.source_tick: position.sample_frame * FRAME_SCALE for position in positions}
    return [(frames[tick], note, kind, message) for tick, note, kind, message in messages]


def midi_bytes(plan):
    return player.standard_midi([(frame, note, message) for frame, note, _, message in plan], stereo_pan=False)


def member_events(rows):
    if not isinstance(rows, list):
        raise ValueError("Expected CLAP event rows.")
    channels = {channel - 1 for channel in FIXTURE_ROUTE["members"]}
    members, outside = [], []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError("Expected a structured CLAP event row.")
        if row.get("type") == 10 and row.get("port") == 0:
            channel, _, _, _ = delivery.accept_midi(row.get("midi"))
            if channel not in channels:
                outside.append({"code": "CLAP_MIDI_OUTSIDE_MPE_ROUTE", "pointer": f"/events/{index}",
                                "channel": channel + 1, "cause": "The channel is outside the assigned MPE members."})
                continue
        members.append(row)
    return members, outside


def measure(plan, trace_path, pcm_path, reference, *, require_dual=False):
    raw = native.read_bounded(trace_path, 256_000)
    trace = json.loads(raw)
    if not isinstance(trace, dict):
        raise ValueError("Expected a CLAP callback trace object.")
    if require_dual:
        dialects = trace.get("noteDialects")
        if (not isinstance(dialects, dict) or dialects.get("plugin") != 10
                or type(dialects.get("host")) is not int or not 0 <= dialects["host"] < 2**32
                or not dialects["host"] & 2):
            raise ValueError("Expected the dual-dialect instrument and a host advertising raw MIDI.")
        rows, outside = member_events(trace["events"])
        trace = {**trace, "events": rows}
    events = delivery.compare(plan, trace, native.RATE)
    origins = {event["frame"] - native.clap_timeline_frame(event, native.RATE)
               for event in trace["events"] if (event["midi"][0] & 0xf0) in (0x80, 0x90, 0xd0)}
    if len(origins) != 1:
        raise ValueError("Expected one project-frame origin throughout the MPE capture.")
    (start,) = origins
    pcm = native.pcm_reader.read_callback_pcm(pcm_path, trace.get("callbackPcm"))
    end = start + native.FRAMES
    if start < 0 or end * 8 > len(pcm):
        raise ValueError("The MPE callback PCM does not cover the audition and tail.")
    aligned = pcm[start * 8:end * 8]
    signal = native.playback.check_signal(
        reference, struct.iter_unpack("<ff", aligned), native.playback.ABSOLUTE_ERROR,
    )
    report = {
        "events": events, "trace": native.playback.identify(raw), "captureFrameRange": [start, end],
        "pcm": {**signal, "identity": native.playback.identify(aligned)},
    }
    if require_dual:
        report["noteDialects"] = dialects
        report["outsideRoute"] = outside
    return report


def assess_route(plan, first, reopened):
    identical_events = first["events"]["observed"] == reopened["events"]["observed"]
    identical_pcm = first["pcm"]["identity"] == reopened["pcm"]["identity"]
    matched = (identical_events and identical_pcm and first["events"]["status"] == reopened["events"]["status"] == "matched"
               and first["pcm"]["firstDifference"] is None and reopened["pcm"]["firstDifference"] is None)
    return {
        "status": "matched" if matched else "refused",
        "scope": "explicit-fixture-mpe-route", "frameScale": FRAME_SCALE,
        "referenceAbsoluteTolerance": native.playback.ABSOLUTE_ERROR,
        "selectedRoute": "mpe-member-channels" if matched else None,
        "packets": len(plan), "repeat": {"eventSemantics": identical_events, "pcmBytes": identical_pcm},
        "before": first, "reopened": reopened,
    }


def assess_native_capture(directory, second_channel, reference):
    def paths(phase):
        return (directory / f"{phase}-notes.csv", directory / phase / "notes-0.json",
                directory / phase / "notes-0.f32")

    project = native.playback.binary_identity(directory / "captured.rpp")
    return native.assess_reopen(project, paths("before"), paths("after"),
                                native.fixture_notes(second_channel), reference)


def compare_capture(score, midi, project, reference_path, before, reopened, native_capture=None, second_channel=0,
                    *, require_dual=False):
    plan = fixture_plan(score)
    wire = midi_bytes(plan)
    if native.read_bounded(midi, 65536) != wire:
        raise ValueError("The imported file differs from the exact MPE audition MIDI.")
    reference = native.read_reference(reference_path)
    result = assess_route(plan, measure(plan, *before, reference, require_dual=require_dual),
                          measure(plan, *reopened, reference, require_dual=require_dual))
    result.update(sourceScore=native.playback.identify(score), midi=native.playback.identify(wire),
                  project=native.playback.binary_identity(project),
                  reference=native.playback.binary_identity(reference_path))
    if native_capture is not None:
        result["nativeClap"] = assess_native_capture(native_capture, second_channel, reference)
    return result


def replay_evidence(directory, score):
    def paths(phase):
        return directory / phase / "notes-0.json", directory / phase / "notes-0.f32"

    result = compare_capture(score, directory / "intent.mid", directory / "captured.rpp",
                             directory / "expressed.wav", paths("before"), paths("after"),
                             directory / "native", second_channel=1)
    saved = json.loads(native.read_bounded(directory / "route-comparison.json", 128_000))
    if saved != json.loads(json.dumps(result)):
        raise ValueError("The stored route comparison differs from replay of the retained inputs.")
    if result["status"] != "matched" or result["nativeClap"]["status"] != "refused":
        raise ValueError("Expected the accepted MPE route and the refused native CLAP control.")
    return result


def recorded_json(path, limit=256_000):
    return json.loads(native.read_bounded(path, limit))


def verify_pressure_control(original, altered, plan):
    frame, _, _, pressure = next(row for row in plan if row[2] == "pressure")
    expected = deepcopy(original)
    targets = [row for row in expected["events"]
               if row["type"] == 10 and row["port"] == 0 and row["midi"] == [*pressure, 0]
               and native.clap_timeline_frame(row, native.RATE) == frame]
    if len(targets) != 1:
        raise ValueError("Expected one addressed pressure event in the original capture.")
    targets[0]["midi"][0] = (pressure[0] & 0xf0) | 8
    if altered != expected:
        raise ValueError("The pressure control must change only the addressed pressure channel to 9.")


def observed_outside_messages(trace, events):
    observation = []
    for entry in events:
        index = int(entry["pointer"].rsplit("/", 1)[-1])
        row = trace["events"][index]
        observation.append([native.clap_timeline_frame(row, native.RATE), *row["midi"]])
    return observation


def replay_isolation_evidence(directory, score):
    before = directory / "before"
    after = directory / "after"
    inputs = (score, directory / "intent.mid", directory / "captured.rpp", directory / "expressed.wav")
    before_trace = recorded_json(before / "notes-0.json")
    after_trace = recorded_json(after / "notes-0.json")
    altered_path = directory / "before-retargeted.json"
    verify_pressure_control(before_trace, recorded_json(altered_path), fixture_plan(score))

    after_paths = (after / "notes-0.json", after / "notes-0.f32")
    accepted = compare_capture(*inputs, (before / "notes-0.json", before / "notes-0.f32"), after_paths,
                               require_dual=True)
    refused = compare_capture(*inputs, (altered_path, before / "notes-0.f32"), after_paths,
                              require_dual=True)
    for name, replayed in (("dual-mpe-route.json", accepted), ("retargeted-refusal.json", refused)):
        if recorded_json(directory / name) != json.loads(json.dumps(replayed)):
            raise ValueError(f"The stored result in {name} differs from replay.")

    intended = [{**note, "channel": note["channel"] + 1} for note in native.fixture_notes(1)]
    gates = {phase: native.saved_gate_observation(
        native.read_bounded(directory / name, 4096), intended)
        for phase, name in (("before", "before-notes.csv"), ("reopened", "after-notes.csv"))}
    for phase, gate in gates.items():
        if gate["status"] != "matched":
            raise ValueError(f"The {phase} saved gates differ from the configured MPE audition. "
                             f"{json.dumps(gate['diagnostics'])}")
    unassigned = observed_outside_messages(before_trace, accepted["before"]["outsideRoute"])
    expected = [[3200, 0x98, 72, 100], [3800, 0x88, 72, 0]]
    if unassigned != expected or unassigned != observed_outside_messages(after_trace, accepted["reopened"]["outsideRoute"]):
        raise ValueError("Expected the same channel 9 note and release during both captures.")
    if (accepted["status"] != "matched" or refused["status"] != "refused" or refused["selectedRoute"] is not None
            or refused["before"]["pcm"]["identity"] != accepted["before"]["pcm"]["identity"]
            or not any(row["code"] == "mpe-message-sequence" for row in refused["before"]["events"]["diagnostics"])):
        raise ValueError("Expected to accept the unassigned note and refuse the retargeted pressure with unchanged PCM.")
    return {"status": "matched", "scope": "dual-mpe-route-isolation", "accepted": accepted,
            "savedGates": gates, "outsideMessages": unassigned, "retargeted": refused}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write-midi", type=Path, help="Create the manually configured MPE audition MIDI")
    parser.add_argument("--evidence", type=Path, help="Recompute a saved comparison from retained files")
    parser.add_argument("--isolation-evidence", type=Path,
                        help="Recompute the dual-dialect route isolation and pressure refusal from retained files")
    parser.add_argument("--retain", type=Path, help="Retain the verified evidence in a new directory")
    parser.add_argument("--midi", type=Path, help="The exact audition MIDI imported into the host")
    parser.add_argument("--project", type=Path, help="Saved native project used for the two observations")
    parser.add_argument("--reference", type=Path, help="Independent addressed-expression stereo WAV")
    parser.add_argument("--before", nargs=2, type=Path, metavar=("TRACE", "PCM"))
    parser.add_argument("--reopened", nargs=2, type=Path, metavar=("TRACE", "PCM"))
    parser.add_argument("--native-capture", type=Path, help="Also recheck the native CLAP capture for the same fixture")
    parser.add_argument("--native-second-channel", type=int, choices=(0, 1), default=0)
    parser.add_argument("--require-dual", action="store_true", help="Verify the MIDI 2.0 and raw MIDI CLAP declaration")
    args = parser.parse_args()
    replay = (args.midi, args.project, args.reference, args.before, args.reopened)
    evidence = args.evidence or args.isolation_evidence
    modes = (args.write_midi is not None, args.evidence is not None, args.isolation_evidence is not None, all(replay))
    if sum(modes) != 1 or ((args.write_midi or evidence) and (any(replay) or args.native_capture)):
        parser.error("Generate a new MIDI file, replay one evidence directory, or supply all five verification inputs.")
    if args.native_second_channel and args.native_capture is None:
        parser.error("--native-second-channel applies to a supplied native capture.")
    if args.retain and evidence is None:
        parser.error("--retain requires an evidence directory.")
    if args.require_dual and not all(replay):
        parser.error("--require-dual applies to a direct capture comparison.")
    try:
        score = (HERE / "stacked-notes.ostf").read_bytes()
        if args.write_midi:
            wire = midi_bytes(fixture_plan(score))
            with args.write_midi.open("xb") as stream:
                stream.write(wire)
            return 0
        if evidence:
            verify = replay_isolation_evidence if args.isolation_evidence else replay_evidence
            files = ISOLATION_FILES if args.isolation_evidence else EVIDENCE_FILES
            result = verify(evidence, score)
            if args.retain:
                args.retain.mkdir()
                for name in files:
                    target = args.retain / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(native.read_bounded(evidence / name, 16_000_000))
                result = verify(args.retain, score)
        else:
            result = compare_capture(score, args.midi, args.project, args.reference, args.before, args.reopened,
                                     args.native_capture, args.native_second_channel, require_dual=args.require_dual)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))
    return int(result["status"] != "matched")


if __name__ == "__main__":
    raise SystemExit(main())
