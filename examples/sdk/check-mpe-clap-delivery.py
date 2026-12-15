# SPDX-License-Identifier: MIT
"""Compare the approved MPE fixture with what a CLAP MIDI input actually received."""

import argparse
from collections import Counter
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite, sin, tau
from pathlib import Path
import struct
import sys

from ostf_sdk import SdkError, read_core_source_frame_positions

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools-editing"))
from check_stacked_note_daw import clap_timeline_frame, read_bounded


def accept_midi(message):
    if (not isinstance(message, list) or len(message) != 3
            or any(type(value) is not int for value in message)
            or not 0x80 <= message[0] < 0xf0 or any(not 0 <= value <= 127 for value in message[1:])):
        raise ValueError("Expected a valid CLAP MIDI channel message.")
    status, key, value = message
    opcode = status & 0xf0
    if opcode == 0x90 and value == 0:
        opcode = 0x80
    return status & 15, opcode, key, value


def compare(plan, trace, rate, project_start_frame=0, *, include_block_offsets=False, loop=False):
    if (not isinstance(trace, dict) or trace.get("sampleRate") != rate
            or type(trace.get("omitted")) is not int or trace["omitted"] != 0
            or not isinstance(trace.get("events"), list) or not trace["events"]):
        raise ValueError("Expected a complete CLAP trace at the plan sample rate.")
    expected = []
    for frame, note_id, kind, message in plan:
        channel, opcode, key, value = accept_midi([*message, 0] if len(message) == 2 else message)
        expected.append({"frame": frame, "noteId": note_id, "kind": kind,
                         "channel": channel, "signature": (opcode, key, value)})

    observed = []
    block_offsets = []
    previous = 0
    for event in trace["events"]:
        if not isinstance(event, dict) or type(event.get("type")) is not int:
            raise ValueError("Expected structured CLAP event rows.")
        if event["type"] != 10:
            raise ValueError("Expected the CLAP MIDI note dialect.")
        channel, opcode, key, value = accept_midi(event.get("midi"))
        if opcode not in (0x80, 0x90, 0xd0):
            continue
        if event.get("port") != 0:
            raise ValueError("Expected MIDI events on the fixture input port.")
        frame = clap_timeline_frame(event, rate, loop=loop) - project_start_frame
        if frame < previous:
            raise ValueError("Expected a monotonic CLAP project timeline.")
        previous = frame
        observed.append({"frame": frame, "channel": channel, "signature": (opcode, key, value)})
        if include_block_offsets:
            block_offsets.append(event["offset"])

    direct = [{key: item[key] for key in ("frame", "channel", "signature")} for item in expected]
    diagnostics = []
    if direct != observed:
        first = next((index for index, (target, actual) in enumerate(zip(direct, observed)) if target != actual),
                     min(len(expected), len(observed)))
        diagnostics.append({"code": "mpe-message-sequence", "firstDivergentIndex": first,
                            "expectedCount": len(expected), "actualCount": len(observed)})
        for index, (release, reset, onset) in enumerate(zip(expected, expected[1:], expected[2:])):
            if (release["signature"][0] == 0x80 and reset["signature"] == (0xd0, 0, 0)
                    and onset["signature"][0] == 0x90
                    and release["frame"] == reset["frame"] == onset["frame"]
                    and release["channel"] == reset["channel"] == onset["channel"]
                    and observed[index:index + 3] == [direct[index + 1], direct[index], direct[index + 2]]):
                diagnostics.append({"code": "mpe-reuse-pressure-before-release", "sourceFrame": release["frame"],
                                    "channel": release["channel"], "releasedNoteId": release["noteId"],
                                    "nextNoteId": onset["noteId"]})
        # Repeated key releases and zero-pressure messages cannot be assigned by their bytes.
        expected_counts = Counter(item["signature"] for item in expected)
        observed_counts = Counter(item["signature"] for item in observed)
        observed_by_signature = {item["signature"]: item for item in observed}
        for target in expected:
            signature = target["signature"]
            if expected_counts[signature] != 1 or observed_counts[signature] != 1:
                continue
            actual = observed_by_signature[signature]
            for field in ("channel", "frame"):
                if target[field] != actual[field]:
                    diagnostics.append({"code": f"mpe-message-{field}", "noteId": target["noteId"],
                                        "kind": target["kind"], "sourceFrame": target["frame"],
                                        "expected": target[field], "actual": actual[field]})
    result = {"status": "refused" if diagnostics else "matched", "channelBase": 0,
              "expected": expected, "observed": observed, "diagnostics": diagnostics}
    if include_block_offsets:
        result["eventBlockOffsets"] = block_offsets
    return result


def compare_loop_cycles(plan, trace, rate, loop_frames, expected_cycles):
    """Require exact packets and positions in several observed cycles of one CLAP activation."""
    if (not isinstance(trace, dict) or trace.get("sampleRate") != rate
            or type(trace.get("omitted")) is not int or trace["omitted"] != 0
            or not isinstance(trace.get("events"), list) or not trace["events"]):
        raise ValueError("Expected a complete CLAP trace at the plan sample rate.")
    if not max(row[0] for row in plan) < loop_frames < 2**32 or not 2 <= expected_cycles <= 16:
        raise ValueError("Expected 2 through 16 cycles and a loop containing the entire schedule.")

    groups = {}
    previous = -1
    for event in trace["events"]:
        if not isinstance(event, dict) or type(event.get("frame")) is not int or event["frame"] < previous:
            raise ValueError("Expected ordered CLAP activation frames.")
        previous = event["frame"]
        project_frame = clap_timeline_frame(event, rate, loop=True)
        origin = previous - project_frame
        if not 0 <= project_frame < loop_frames or origin < 0:
            raise ValueError("A captured event is outside the zero-based loop.")
        groups.setdefault(origin, []).append(event)

    origins = list(groups)
    diagnostics = []
    if len(origins) != expected_cycles:
        diagnostics.append({"code": "mpe-loop-cycle-count", "expected": expected_cycles, "actual": len(origins)})
    if any(second - first != loop_frames for first, second in zip(origins, origins[1:])):
        diagnostics.append({"code": "mpe-loop-boundary-spacing", "expectedFrames": loop_frames})
    cycles = []
    for index, (origin, events) in enumerate(groups.items(), 1):
        report = compare(plan, {**trace, "events": events}, rate, loop=True)
        diagnostics.extend({**item, "cycle": index} for item in report["diagnostics"])
        cycles.append({"activationStartFrame": origin, "observed": report["observed"]})
    return {"status": "refused" if diagnostics else "matched", "loopFrames": loop_frames,
            "cycles": cycles, "diagnostics": diagnostics}


def preflight_loop(plan, start, end, release_tail_frames):
    """Check whether a loop needs instrument-state reconstruction at its boundaries."""
    limit = 2**32
    if not 0 <= start < end < limit:
        raise ValueError("Expected an increasing half-open loop in the audition frame clock.")
    if release_tail_frames is not None and not 0 <= release_tail_frames < limit:
        raise ValueError("Expected a nonnegative release tail or 'unknown'.")

    note_ends = {note_id: frame for frame, note_id, kind, _ in plan if kind == "note-off"}
    notes = [(note_id, frame, note_ends[note_id])
             for frame, note_id, kind, _ in plan if kind == "note-on"]
    diagnostics = []
    for boundary, frame in (("start", start), ("end", end)):
        for note_id, note_start, release in notes:
            details = {}
            if note_start < frame <= release:
                code = "mpe-loop-held-note"
            elif release < frame and release_tail_frames is None:
                code = "mpe-loop-tail-unknown"
            elif release_tail_frames is not None and release < frame < release + release_tail_frames:
                code = "mpe-loop-release-tail"
                details["tailEndFrameExclusive"] = release + release_tail_frames
            else:
                continue
            diagnostics.append({"code": code, "boundary": boundary, "frame": frame,
                                "noteId": note_id, "noteOnFrame": note_start, "noteOffFrame": release, **details})
    return {"status": "refused" if diagnostics else "ready", "startFrame": start, "endFrameExclusive": end,
            "releaseTailFrames": release_tail_frames, "diagnostics": diagnostics}


def delay_reuse_for_control(plan):
    # Keep the outgoing Note Off and delay only the third note's reset and onset.
    if len(plan) != 10 or [row[0] for row in plan[5:8]] != [4096] * 3:
        raise ValueError("Expected the 1024x MPE reuse fixture.")
    return [(frame + (index in (6, 7)), note_id, kind, message)
            for index, (frame, note_id, kind, message) in enumerate(plan)]


def compare_reference_audio(path, delayed_reuse=False, gain=1.0, *, seek_frame=None, mute_before_seek=False):
    from check_sidechain_daw_wave import read_wave

    rate, samples, wave_identity, encoding = read_wave(path)
    if rate != 48000 or len(samples) != 2 * 10240:
        raise ValueError("Expected the fixture's 10,240 stereo frames at 48 kHz.")
    return {**compare_reference_samples(samples, delayed_reuse, gain, seek_frame=seek_frame,
                                        mute_before_seek=mute_before_seek),
            "encoding": encoding, "wave": wave_identity}


def compare_reference_samples(samples, delayed_reuse, gain, *, seek_frame=None, mute_before_seek=False):
    # Independent expected signal for the approved 1024x audition fixture.
    maximum_error = 0.0
    first_difference = None
    tolerance = 2 ** -22
    start = seek_frame if mute_before_seek else 0
    for frame in range(start, 10240):
        expected = 0.0
        for start, end, velocity in ((0, 4096, 64), (2048, 6144, 96), (4096 + delayed_reuse, 8192, 70)):
            age = frame - start
            if age < 0 or frame >= end + 480:
                continue
            attack = min(1, (age + 1) / 48)
            release = 1 if frame < end else 1 - (frame - end + 1) / 480
            pressure = 32 / 127 if start == 0 and frame >= 3072 else 1
            expected += sin(tau * 440 * age / 48000) * attack * release * pressure * velocity / (8 * 127)
        expected *= gain
        error = max(abs(samples[frame * 2] - expected), abs(samples[frame * 2 + 1] - expected))
        maximum_error = max(maximum_error, error)
        if first_difference is None and error > tolerance:
            first_difference = frame
    pcm = struct.pack(f"<{len(samples)}f", *samples)
    result = {"status": "matched" if first_difference is None else "refused",
              "decodedFloat32Sha256": sha256(pcm).hexdigest(),
              "tolerance": tolerance, "peakError": maximum_error, "firstDivergentFrame": first_difference}
    if seek_frame is not None:
        result["continuationFloat32Sha256"] = sha256(pcm[8 * seek_frame:]).hexdigest()
    if mute_before_seek:
        audible_prefix = next((index // 2 for index, value in enumerate(samples[:2 * seek_frame]) if value), None)
        result["firstAudiblePrefixFrame"] = audible_prefix
        if audible_prefix is not None:
            result["status"] = "refused"
    return result


def compare_loopback(receipt_path, pcm_path, delayed_reuse, gain):
    receipt = json.loads(read_bounded(receipt_path, 4096))
    if (not isinstance(receipt, dict) or (receipt.get("sampleRateHz"), receipt.get("channels")) != (48000, 2)
            or any(type(receipt.get(field)) is not int for field in
                   ("processId", "frames", "packets", "discontinuities", "timestampErrors"))
            or receipt["processId"] <= 0 or not 10240 < receipt["frames"] <= 8 * 48000
            or receipt["packets"] <= 0 or receipt["discontinuities"] != 0 or receipt["timestampErrors"] != 0):
        raise ValueError("Expected a bounded continuous 48 kHz stereo process capture.")
    frames = receipt["frames"]
    payload = read_bounded(pcm_path, frames * 8)
    if len(payload) != frames * 8:
        raise ValueError("Process capture size differs from its receipt.")
    samples = struct.unpack(f"<{frames * 2}f", payload)
    if not all(map(isfinite, samples)):
        raise ValueError("Process capture contains a non-finite sample.")
    # The fixture starts with one zero sample. Align the first active sample
    # independently of the known project placement used to check MIDI packets.
    first = next((index for index in range(frames) if abs(samples[2 * index]) > 1e-7), None)
    if first is None or first < 2 or first - 1 + 10240 > frames:
        raise ValueError("Process capture does not include the complete rehearsal and its lead-in.")
    origin = first - 1
    result = compare_reference_samples(samples[2 * origin:2 * (origin + 10240)], delayed_reuse, gain)
    result.update({"receipt": receipt, "captureSha256": sha256(payload).hexdigest(), "pcmStartFrame": origin})
    return result


def compare_callback_timing(trace, rate):
    timing = trace.get("callbackTiming")
    if (not isinstance(timing, dict) or type(timing.get("omitted")) is not int or timing["omitted"] != 0
            or not isinstance(timing.get("blocks"), list) or not 1 <= len(timing["blocks"]) <= 2048):
        raise ValueError("Expected complete callback timing from the opt-in CLAP observer.")
    by_frames = {}
    for row in timing["blocks"]:
        if (not isinstance(row, list) or len(row) != 3 or any(type(value) is not int for value in row)
                or not 1 <= row[0] < 2**32 or not 0 <= row[1] < 2**63 or not 0 <= row[2] <= 4):
            raise ValueError("Invalid CLAP callback timing row.")
        frames, nanos, status = row
        bucket = by_frames.setdefault(frames, {"count": 0, "maximumElapsedNs": 0, "overPeriod": 0, "processErrors": 0})
        bucket["count"] += 1
        bucket["maximumElapsedNs"] = max(bucket["maximumElapsedNs"], nanos)
        bucket["overPeriod"] += nanos * rate > frames * 1_000_000_000
        bucket["processErrors"] += status == 0
    failed = any(group["overPeriod"] or group["processErrors"] for group in by_frames.values())
    return {"status": "refused" if failed else "matched", "byBlockFrames": dict(sorted(by_frames.items()))}


def assess_capture(plan, rate, trace, wave, delayed_reuse, gain, project_start_frame=0, require_timing=False,
                   *, include_block_offsets=False, seek_frame=None, mute_before_seek=False):
    raw_trace = read_bounded(trace, 1_000_000)
    events = json.loads(raw_trace)
    result = compare(plan, events, rate, project_start_frame, include_block_offsets=include_block_offsets)
    result["traceSha256"] = sha256(raw_trace).hexdigest()
    if require_timing:
        timing = compare_callback_timing(events, rate)
        result["callbackTiming"] = timing
        if timing["status"] != "matched":
            result["status"] = "refused"
    if wave is not None:
        audio = compare_reference_audio(wave, delayed_reuse, gain, seek_frame=seek_frame,
                                        mute_before_seek=mute_before_seek)
        result["audio"] = audio
        if audio["status"] != "matched":
            result["status"] = "refused"
    return result


def bound_reference_gain(path, score, external_preset=None, host_states=None):
    from ostf_sdk import OstfpLimits, inspect_edition_ostfp

    archive = read_bounded(path, 16384)
    instrument = "org.ostf.portable-dsp.sine-mpe-reference"
    evidence = {}
    if external_preset is not None:
        transfer = import_module("check-instrument-preset-transfer")
        preset = read_bounded(external_preset, 4096)
        authorization, bound_score, state = transfer.authorize_required_preset(archive, preset, instrument)
        if state is None:
            raise ValueError(f"External MPE preset authorization failed: {authorization['diagnostic']['code']}.")
        if host_states is None:
            raise ValueError("Provide the instrument state extracted from both native project snapshots.")
        for label, state_path in zip(("saved", "reopened"), host_states, strict=True):
            observed = read_bounded(state_path, 4096)
            if observed != state:
                raise ValueError(f"The {label} host state differs from the authorized MPE preset.")
            evidence[f"{label}StateSha256"] = sha256(observed).hexdigest()
        evidence["suppliedPreset"] = authorization["suppliedPreset"]
    else:
        project = inspect_edition_ostfp(archive, OstfpLimits(
            max_archive_bytes=16384, max_expanded_bytes=16384, max_members=5))
        bound_score = project.score.original.copy_bytes()
        slot, = project.inspect_production_device_chain("lead-channel")
        plugin = slot.plugin or {}
        if (slot.role, plugin.get("format"), plugin.get("pluginId"), slot.state.status) != (
                "instrument", "clap", instrument, "bound"):
            raise ValueError("Expected a bound state for the scoped CLAP MPE instrument.")
        state = slot.state_bytes.copy_bytes()
    if bound_score != score:
        raise ValueError("The instrument state package contains a different Score.")
    if len(state) != 12 or state[:8] != b"PDSP\x01\x00\x00\x00":
        raise ValueError("Unrecognized MPE reference state.")
    gain, = struct.unpack_from("<f", state, 8)
    if not 0 <= gain <= 1:
        raise ValueError("The reference gain is out of range.")
    return {"gain": gain, "archiveSha256": sha256(archive).hexdigest(), "stateSha256": sha256(state).hexdigest(),
            **evidence}


def compare_reopen(before, after, *, require_repartition=False, seek_frame=None):
    same_events = before["observed"] == after["observed"]
    hash_field = "decodedFloat32Sha256" if seek_frame is None else "continuationFloat32Sha256"
    same_pcm = before["audio"][hash_field] == after["audio"][hash_field]
    result = {"identicalEvents": same_events}
    if seek_frame is None:
        result["identicalDecodedPcm"] = same_pcm
    else:
        result.update(seekFrame=seek_frame, identicalContinuationPcm=same_pcm,
                      mutedPrefix=after["audio"]["firstAudiblePrefixFrame"] is None)
    accepted = same_events and same_pcm and before["status"] == after["status"] == "matched"
    if require_repartition:
        changed = same_events and before["eventBlockOffsets"] != after["eventBlockOffsets"]
        result["differentEventBlockOffsets"] = changed
        accepted = accepted and changed
    return {"status": "matched" if accepted else "refused", **result}


def ordered_schedule(archive, replay, plan, rate, frame_scale):
    """Return the exact packet order for a one-pass audition, with frames relative to its start."""
    return {
        "format": "ostf-example-mpe-ordered-schedule",
        "sampleRateHz": rate,
        "frameScale": frame_scale,
        "archiveSha256": sha256(archive).hexdigest(),
        "scoreSha256": replay["scoreSha256"],
        "events": [
            {"frame": frame, "noteId": note_id, "kind": kind, "message": list(message)}
            for frame, note_id, kind, message in plan
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, help="Output directory from check-mpe-adoption.py")
    parser.add_argument("source", nargs="?", type=Path, help="The imported MIDI file or exported schedule")
    parser.add_argument("trace", nargs="?", type=Path, help="One CLAP MIDI observer activation")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--ordered-schedule", action="store_true",
                       help="Verify packet delivery from the exported schedule instead of a MIDI import")
    modes.add_argument("--export-schedule", action="store_true",
                       help="Write the verified fixture's ordered packet schedule to stdout")
    modes.add_argument("--preflight-loop", nargs=3, metavar=("START", "END", "TAIL"),
                       help="Check the half-open loop before playback using a tail in frames or 'unknown'")
    parser.add_argument("--frame-scale", type=int, default=1024)
    parser.add_argument("--project-start-frame", type=int, default=0,
                        help="Known audition placement in the CLAP transport clock, before any alignment")
    parser.add_argument("--without-stereo-pan", action="store_true",
                        help="Verify the reference instrument's fixture without SoundFont pan setup")
    parser.add_argument("--reference-instrument-wave", type=Path,
                        help="Assess a stereo WAV rendered by the scoped MPE CLAP instrument")
    parser.add_argument("--reuse-delay-control", action="store_true",
                        help="Check the separate fixture delaying the third reset and onset by one frame")
    parser.add_argument("--after-reopen", nargs=2, metavar=("TRACE", "WAV"), type=Path,
                        help="Require a second accepted capture with identical events and decoded PCM")
    parser.add_argument("--require-repartition", action="store_true",
                        help="Require at least one matched packet at a different offset inside its callback block")
    parser.add_argument("--muted-prefix-frames", type=int,
                        help="Check an after-reopen WAV with a silent prefix and an exact continuous suffix")
    parser.add_argument("--loop-cycles", nargs=2, type=int, metavar=("FRAMES", "COUNT"),
                        help="Compare complete repetitions of the ordered schedule in one playing CLAP activation")
    parser.add_argument("--state-package", type=Path, help="Use a bound MPE state from an OSTFP with the exact fixture Score")
    parser.add_argument("--external-preset", type=Path, help="Use the host-authorized bytes of a required preset")
    parser.add_argument("--host-states", nargs=2, metavar=("SAVED", "REOPENED"), type=Path,
                        help="State bytes extracted by the receiving host adapter from each native project")
    parser.add_argument("--process-loopback", nargs=2, metavar=("RECEIPT", "PCM"), type=Path,
                        help="Compare a continuous process loopback independently aligned by audible onset")
    parser.add_argument("--require-callback-timing", action="store_true",
                        help="Require a complete opt-in timing trace without process errors or period overruns")
    args = parser.parse_args()
    if args.export_schedule or args.preflight_loop:
        if args.source or args.trace:
            parser.error("Schedule export and loop preflight use the plan directory without capture inputs.")
    elif args.source is None or args.trace is None:
        parser.error("Supply both the MIDI file or schedule and the trace.")
    if (args.export_schedule or args.ordered_schedule or args.preflight_loop) and args.reuse_delay_control:
        parser.error("The ordered schedule uses the original same-frame events.")
    if args.after_reopen and not args.reference_instrument_wave:
        parser.error("--after-reopen requires --reference-instrument-wave for the original capture")
    if args.require_repartition and not args.after_reopen:
        parser.error("--require-repartition requires --after-reopen")
    seek_frame = args.muted_prefix_frames
    if seek_frame is not None and (not args.after_reopen or not 1 <= seek_frame < 10240):
        parser.error("--muted-prefix-frames requires --after-reopen and a frame from 1 through 10239")
    if args.loop_cycles and (not args.ordered_schedule or args.project_start_frame != 0 or args.state_package
                             or args.reference_instrument_wave or args.process_loopback or args.require_callback_timing):
        parser.error("--loop-cycles requires a zero-based ordered schedule and one CLAP trace.")
    if args.state_package and not (args.reference_instrument_wave or args.process_loopback):
        parser.error("--state-package requires --reference-instrument-wave or --process-loopback")
    if bool(args.external_preset) != bool(args.host_states) or (args.external_preset and not (args.state_package and args.after_reopen)):
        parser.error("Use --external-preset and --host-states together with --state-package and --after-reopen.")
    try:
        if not 1 <= args.frame_scale <= 4096:
            raise ValueError("Expected a fixture frame scale between 1 and 4096.")
        if not 0 <= args.project_start_frame < 2**32:
            raise ValueError("Expected a nonnegative audition start frame.")
        if (args.reference_instrument_wave or args.process_loopback or args.reuse_delay_control) and (
                args.frame_scale != 1024 or not args.without_stereo_pan):
            raise ValueError("The waveform and reuse control require the 1024x fixture without SoundFont pan setup.")
        player = import_module("check-mpe-player")
        archive, score, replay = player.reference.planner.read_replay_plan(args.plan)
        rate = player.RATE
        positions = read_core_source_frame_positions(
            score, sorted({row[0] for row in replay["messages"]}), rate, len(score), 2000)
        frames = {position.source_tick: position.sample_frame * args.frame_scale for position in positions}
        plan = [(frames[tick], note_id, kind, message) for tick, note_id, kind, message in replay["messages"]]
        if args.preflight_loop:
            start, end, tail = args.preflight_loop
            preflight = preflight_loop(plan, int(start), int(end), None if tail == "unknown" else int(tail))
            preflight.update({"sampleRateHz": rate, "frameScale": args.frame_scale,
                              "archiveSha256": sha256(archive).hexdigest(), "scoreSha256": replay["scoreSha256"]})
            print(json.dumps(preflight, indent=2))
            return int(preflight["status"] != "ready")
        if args.reuse_delay_control:
            plan = delay_reuse_for_control(plan)
        if args.export_schedule or args.ordered_schedule:
            schedule = json.dumps(ordered_schedule(archive, replay, plan, rate, args.frame_scale), indent=2)
            if args.export_schedule:
                print(schedule)
                return 0
            source = read_bounded(args.source, 65536)
            # Normalize platform line endings from stdout redirection.
            if source.decode("utf-8").replace("\r\n", "\n") != schedule + "\n":
                raise ValueError("The packet schedule differs from the verified order or fixture.")
            source_digest = {"scheduleSha256": sha256(source).hexdigest()}
        else:
            midi = read_bounded(args.source, 65536)
            midi_messages = [(frame, note_id, message) for frame, note_id, _, message in plan]
            if player.standard_midi(midi_messages, stereo_pan=not args.without_stereo_pan) != midi:
                raise ValueError("The imported MIDI bytes differ from the verified MPE fixture.")
            source_digest = {"midiSha256": sha256(midi).hexdigest()}
        reference_state = (bound_reference_gain(args.state_package, score, args.external_preset, args.host_states)
                           if args.state_package else None)
        gain = reference_state["gain"] if reference_state is not None else 1.0
        if args.loop_cycles:
            raw_trace = read_bounded(args.trace, 1_000_000)
            result = compare_loop_cycles(plan, json.loads(raw_trace), rate, *args.loop_cycles)
            result["traceSha256"] = sha256(raw_trace).hexdigest()
        else:
            result = assess_capture(plan, rate, args.trace, args.reference_instrument_wave, args.reuse_delay_control,
                                    gain, args.project_start_frame, args.require_callback_timing,
                                    include_block_offsets=args.require_repartition, seek_frame=seek_frame)
        if reference_state is not None:
            result["referenceState"] = reference_state
        if args.process_loopback:
            loopback = compare_loopback(*args.process_loopback, args.reuse_delay_control, gain)
            result["processLoopback"] = loopback
            if loopback["status"] != "matched":
                result["status"] = "refused"
        if args.after_reopen:
            reopened = assess_capture(plan, rate, *args.after_reopen, args.reuse_delay_control,
                                      gain, args.project_start_frame, args.require_callback_timing,
                                      include_block_offsets=args.require_repartition, seek_frame=seek_frame,
                                      mute_before_seek=seek_frame is not None)
            comparison = compare_reopen(result, reopened, require_repartition=args.require_repartition,
                                        seek_frame=seek_frame)
            result["reopened"] = reopened
            result["reopenComparison"] = comparison
            if comparison["status"] != "matched":
                result["status"] = "refused"
                if args.require_repartition and comparison["identicalEvents"] and not comparison["differentEventBlockOffsets"]:
                    result["diagnostics"].append({"code": "mpe-event-block-offsets-unchanged"})
                if seek_frame is not None and not comparison["mutedPrefix"]:
                    result["diagnostics"].append({"code": "mpe-prefix-audible",
                                                  "frame": reopened["audio"]["firstAudiblePrefixFrame"]})
                if seek_frame is not None and not comparison["identicalContinuationPcm"]:
                    result["diagnostics"].append({"code": "mpe-seek-continuation-mismatch", "frame": seek_frame})
        result.update({"sampleRateHz": rate, "reuseDelayControl": args.reuse_delay_control,
                       "projectStartFrame": args.project_start_frame,
                       "scoreSha256": replay["scoreSha256"],
                       "archiveSha256": sha256(archive).hexdigest(), **source_digest})
    except (OSError, ValueError, OverflowError) as exc:
        diagnostic = {"code": "invalid-mpe-delivery-evidence", "reason": str(exc)}
        if isinstance(exc, SdkError):
            diagnostic["sdkCode"] = exc.diagnostic.code
            if exc.pointer is not None:
                diagnostic["pointer"] = exc.pointer
        result = {"status": "invalid", "diagnostics": [diagnostic]}
    print(json.dumps(result, indent=2))
    return int(result["status"] != "matched")


if __name__ == "__main__":
    raise SystemExit(main())
