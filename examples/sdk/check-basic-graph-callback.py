# SPDX-License-Identifier: MIT
"""Check a fixed graph's plug-in callback measurements independently of PCM."""

from argparse import ArgumentParser
from fractions import Fraction
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import struct
import wave

playback = import_module("check-basic-graph-host-playback")
mpe = import_module("check-mpe-clap-delivery")
capture = import_module("check-held-note-loop-capture")
reader = import_module("check-retained-dawproject-capture")
CLAP_SECONDS_FACTOR = 1 << 31
CLAP_HAS_SECONDS = 1 << 2
CLAP_IS_PLAYING = 1 << 4


def playing_blocks(timeline, blocks, rate):
    if (not isinstance(timeline, dict) or type(timeline.get("omitted")) is not int
            or timeline["omitted"] or not isinstance(timeline.get("blocks"), list)
            or len(timeline["blocks"]) < 2):
        raise ValueError("Expected complete CLAP playing timeline anchors.")
    anchors = timeline["blocks"]
    if len(anchors) > len(blocks):
        raise ValueError("Too many CLAP playing timeline anchors.")
    boundaries = {}
    frame = 0
    for frames, _, _ in blocks:
        boundaries[frame] = frame + frames
        frame += frames
    end = None
    for anchor in anchors:
        if (not isinstance(anchor, list) or len(anchor) != 2
                or any(type(value) is not int for value in anchor)
                or anchor[0] not in boundaries or not -(1 << 63) <= anchor[1] < (1 << 63)):
            raise ValueError("Invalid CLAP playing timeline anchor.")
        frame, seconds = anchor
        if end is not None and frame != end:
            raise ValueError("The playing timeline has a gap or unordered blocks.")
        end = boundaries[frame]
        yield frame, end, round(Fraction(seconds * rate, CLAP_SECONDS_FACTOR))


def timeline_start(timeline, blocks, rate, fixture_frames):
    playing = list(playing_blocks(timeline, blocks, rate))
    first, _, project_start = playing[0]
    start = first - project_start
    if any(frame - project != start for frame, _, project in playing):
        raise ValueError("The playing timeline has a seek, loop or inconsistent frame origin.")
    end = playing[-1][1]
    if start < first or start + fixture_frames > end:
        raise ValueError("The playing timeline does not cover the fixture from project frame zero.")
    return start


def reset_frames(trace, frame_count):
    reset = trace.get("resetTrace")
    if (not isinstance(reset, dict) or type(reset.get("omitted")) is not int or reset["omitted"]
            or not isinstance(reset.get("frames"), list)):
        raise ValueError("Expected complete CLAP reset evidence.")
    frames = reset["frames"]
    if (len(frames) > 64 or any(type(frame) is not int or not 0 <= frame <= frame_count for frame in frames)
            or frames != sorted(set(frames))):
        raise ValueError("Invalid CLAP reset frame records.")
    return frames


def measure_seek(dry, actual, trace, blocks, rate):
    playing = list(playing_blocks(trace.get("playingTimeline"), blocks, rate))
    first, _, project_start = playing[0]
    end = playing[-1][1]
    jumps = [(frame, previous_project + frame - previous_frame, project)
             for (previous_frame, _, previous_project), (frame, _, project)
             in zip(playing, playing[1:]) if project != previous_project + frame - previous_frame]
    if project_start != 0 or len(jumps) != 1:
        raise ValueError("Expected one forward seek during continuous playback from project frame zero.")
    boundary, source_end, destination = jumps[0]
    if source_end < 4 or end - boundary < 4 or destination <= source_end:
        raise ValueError("The forward seek must have four measured frames on each side.")
    frames = reset_frames(trace, len(actual) // 8)
    in_playback = [frame for frame in frames if first < frame < end]
    if in_playback and in_playback != [boundary]:
        raise ValueError("Unexpected CLAP reset away from the seek boundary.")

    dry_frames = list(struct.iter_unpack("<ff", dry))
    destination_end = destination + end - boundary
    if destination_end > len(dry_frames):
        raise ValueError("The fixture does not cover both project intervals around the seek.")
    before = dry_frames[:source_end]
    after = dry_frames[destination:destination_end]
    clean = playback.expected_wave(before) + playback.expected_wave(after)
    continued = playback.expected_wave(before + after)
    join = source_end
    difference = playback.check_signal(clean[join:join + 4], continued[join:join + 4], playback.ABSOLUTE_ERROR)
    if difference["firstDifference"] is None:
        raise ValueError("The seek fixture does not distinguish reset from continued DSP history.")
    aligned = actual[first * 8:end * 8]
    observed = tuple(struct.iter_unpack("<ff", aligned))
    reset_report = playback.check_signal(clean, observed, playback.ABSOLUTE_ERROR)
    continued_report = playback.check_signal(continued, observed, playback.ABSOLUTE_ERROR)
    observed_reset = boundary in in_playback
    return {
        "captureFrameRange": [first, end], "alignment": "clap-forward-seek",
        "seek": {"captureFrame": boundary, "projectFrameBeforeEndExclusive": source_end,
                 "projectFrameAfter": destination, "resetObserved": observed_reset,
                 "withReset": reset_report, "withContinuedHistory": continued_report},
        **(reset_report if observed_reset else continued_report),
    }, aligned


def loop_transport_updates(trace, playing, rate, wraps, project_at):
    updates = trace.get("transportUpdates")
    if (not isinstance(updates, dict) or type(updates.get("omitted")) is not int or updates["omitted"]
            or not isinstance(updates.get("events"), list) or len(updates["events"]) > 256):
        raise ValueError("Expected complete opt-in CLAP transport update evidence.")
    by_frame = {start: end for start, end, _ in playing}
    first, end = playing[0][0], playing[-1][1]
    reported_wraps = set()
    previous = (-1, -1)
    for row in updates["events"]:
        if (not isinstance(row, list) or len(row) != 4 or any(type(value) is not int for value in row)
                or row[0] < 0 or row[1] < 0 or not 0 <= row[2] < 1 << 32
                or not -(1 << 63) <= row[3] < 1 << 63 or tuple(row[:2]) < previous):
            raise ValueError("Invalid CLAP transport update.")
        start, offset, flags, seconds = row
        previous = (start, offset)
        if not first <= start < end:
            continue
        if start not in by_frame or start + offset >= by_frame[start]:
            raise ValueError("The CLAP transport update is outside its processing block.")
        if not flags & CLAP_IS_PLAYING:
            raise ValueError("A CLAP transport update reports stopped playback inside the loop.")
        if not flags & CLAP_HAS_SECONDS:
            continue
        position = round(Fraction(seconds * rate, CLAP_SECONDS_FACTOR))
        if position != project_at(start + offset):
            raise ValueError("A CLAP transport update disagrees with the declared loop.")
        if offset and start + offset in wraps:
            reported_wraps.add(start + offset)
    return reported_wraps


def measure_loop(dry, actual, trace, blocks, rate, loop_range):
    begin, stop = loop_range
    if not 0 <= begin < stop <= len(dry) // 8 or stop - begin < 8:
        raise ValueError("Expected a loop range of at least eight frames within the fixture.")
    span = stop - begin
    playing = list(playing_blocks(trace.get("playingTimeline"), blocks, rate))
    first, _, first_project = playing[0]
    end = playing[-1][1]

    def project_at(frame):
        return begin + (frame - first) % span

    if first_project != begin or any(project != project_at(start) for start, _, project in playing):
        raise ValueError("The CLAP block clock disagrees with the declared continuous loop.")
    wraps = set(range(first + span, end, span))
    if end - first < span + 4:
        raise ValueError("Expected at least one loop wrap with four subsequent measured frames.")
    reported_wraps = loop_transport_updates(trace, playing, rate, wraps, project_at)
    starts = {start for start, _, _ in playing}
    resets = {frame for frame in reset_frames(trace, len(actual) // 8) if first < frame < end}
    if not resets <= (wraps & starts):
        raise ValueError("Unexpected CLAP reset away from a loop wrap at a block boundary.")

    fixture = list(struct.iter_unpack("<ff", dry))
    timeline_input = [fixture[project_at(frame)] for frame in range(first, end)]
    cuts = [0, *(frame - first for frame in sorted(resets)), end - first]
    expected = []
    for start, stop_frame in zip(cuts, cuts[1:]):
        expected.extend(playback.expected_wave(timeline_input[start:stop_frame]))
    aligned = actual[first * 8:end * 8]
    comparison = playback.check_signal(expected, struct.iter_unpack("<ff", aligned), playback.ABSOLUTE_ERROR)
    return {
        "captureFrameRange": [first, end], "alignment": "clap-loop-clock",
        "loop": {"projectRange": [begin, stop], "wraps": [
            {"captureFrame": frame, "resetObserved": frame in resets, "framesAfter": min(4, end - frame),
             "clockEvidence": ("block-start" if frame in starts else
                               "transport-event" if frame in reported_wraps else "inferred-from-range")}
            for frame in sorted(wraps)
        ]},
        **comparison,
    }, aligned


def measure_bypass(dry, actual, trace, blocks, rate, window, tolerance):
    playing = list(playing_blocks(trace.get("playingTimeline"), blocks, rate))
    first, _, first_project = playing[0]
    end = playing[-1][1]
    count = end - first
    if first_project or any(frame - first != project for frame, _, project in playing):
        raise ValueError("The downstream tap needs a continuous clock from project frame zero.")
    fixture = list(struct.iter_unpack("<ff", dry))
    last_signal = next((index for index in range(len(fixture) - 1, -1, -1) if any(fixture[index])), -1)
    if not last_signal + 4 < count <= len(fixture):
        raise ValueError("The downstream tap must cover the signal and its four-frame tail.")
    begin, stop = window
    if not 4 <= begin - tolerance < begin + tolerance + 1 <= stop - tolerance or stop + tolerance + 4 > count:
        raise ValueError("Expected distinct bypass search windows inside the capture.")
    dry_frames = fixture[:count]
    wet = playback.expected_wave(dry_frames)
    aligned = actual[first * 8:end * 8]
    observed = list(struct.iter_unpack("<ff", aligned))
    dry_matches = [frame for frame in range(begin - tolerance, stop + tolerance)
                   if observed[frame] == dry_frames[frame] and dry_frames[frame] != wet[frame]]
    if not dry_matches:
        raise ValueError("No observable dry bypass interval was found.")
    start, finish = dry_matches[0], dry_matches[-1] + 1
    if len(dry_matches) != finish - start or abs(start - begin) > tolerance or abs(finish - stop) > tolerance:
        raise ValueError("The observed dry interval disagrees with the bypass search windows.")

    before, skipped, after = dry_frames[:start], dry_frames[start:finish], dry_frames[finish:]
    references = {
        "continued": wet[finish:],
        "suspended": playback.expected_wave(before + after)[start:],
        "reset": playback.expected_wave(after),
    }
    if len({tuple(values[:4]) for values in references.values()}) != len(references):
        raise ValueError("The fixture does not distinguish continued, suspended and reset history.")
    comparisons = {
        mode: playback.check_signal(wet[:start] + skipped + values, observed, playback.ABSOLUTE_ERROR)
        for mode, values in references.items()
    }
    matches = [mode for mode, comparison in comparisons.items() if comparison["firstDifference"] is None]
    if len(matches) > 1:
        raise ValueError("The capture matches multiple bypass history references within tolerance.")
    best = min(comparisons, key=lambda mode: comparisons[mode]["peakAbsoluteError"])
    return {
        "captureFrameRange": [first, end], "alignment": "clap-downstream-tap",
        "bypass": {"requestedProjectRange": list(window), "toleranceFrames": tolerance,
                   "observedDryProjectRange": [start, finish], "matchedHistory": matches[0] if matches else None,
                   "references": comparisons},
        **comparisons[best],
    }, aligned


def normalize_fixture(payload, rate):
    try:
        with wave.open(BytesIO(payload)) as stream:
            if (stream.getnchannels(), stream.getsampwidth(), stream.getframerate()) != (2, 2, rate):
                raise ValueError("Expected a stereo PCM16 or Float32 fixture at the selected rate.")
            raw = stream.readframes(stream.getnframes())
            if len(raw) != stream.getnframes() * 4:
                raise ValueError("The PCM16 fixture is truncated.")
    except wave.Error:
        _, result = reader.float32_wave(payload, 2, rate)
        return result
    return b"".join(struct.pack("<f", value / 32768) for value, in struct.iter_unpack("<h", raw))


def measure_signal(dry, actual, start_frame=None):
    """Check the complete fixture at the supplied capture frame or at the detected onset."""
    expected = playback.expected_wave(list(struct.iter_unpack("<ff", dry)))
    actual_frames = tuple(struct.iter_unpack("<ff", actual))
    first_expected = next((i for i, frame in enumerate(expected) if any(frame)), None)
    first_actual = next((i for i, frame in enumerate(actual_frames) if any(frame)), None)
    if first_expected is None or first_actual is None:
        raise ValueError("The graph fixture and capture must contain a nonzero onset.")
    start = first_actual - first_expected if start_frame is None else start_frame
    end = start + len(expected)
    if start < 0 or end > len(actual_frames):
        raise ValueError("The callback PCM does not cover the whole fixture and tail.")
    if start_frame is not None and first_actual < start:
        raise ValueError("Unexpected nonzero callback PCM before the supplied fixture start.")
    if any(any(frame) for frame in actual_frames[end:]):
        raise ValueError("Unexpected nonzero callback PCM after the fixture.")
    aligned = actual[start * 8:end * 8]
    comparison = playback.check_signal(expected, struct.iter_unpack("<ff", aligned), playback.ABSOLUTE_ERROR)
    return {
        "captureFrameRange": [start, end],
        "alignment": "detected-onset" if start_frame is None else "supplied-start-frame",
        **comparison,
    }, aligned


def replay_capture(dry_path, trace_path, pcm_path, rate, *,
                   start_frame=None, use_timeline=False, use_seek=False, loop_range=None,
                   bypass_window=None, bypass_tolerance=0):
    dry = reader.read_bounded(dry_path, playback.MAX_WAVE)
    pcm_input = normalize_fixture(dry, rate)
    trace_source = reader.read_bounded(trace_path, 256_000)
    trace = json.loads(trace_source)
    if not isinstance(trace, dict) or type(trace.get("sampleRate")) is not int or trace["sampleRate"] != rate:
        raise ValueError("The callback trace does not match the input sample rate.")
    timing = mpe.compare_callback_timing(trace, rate)
    pcm = capture.read_callback_pcm(pcm_path, trace.get("callbackPcm"))
    blocks = trace["callbackTiming"]["blocks"]
    if any(status != 1 for _, _, status in blocks) or sum(frames for frames, _, _ in blocks) * 8 != len(pcm):
        raise ValueError("The callback rows do not account for the complete successful PCM capture.")
    activation = trace.get("activationRange")
    if "activationRange" in trace:
        if (not isinstance(activation, dict) or type(activation.get("minFrames")) is not int
                or type(activation.get("maxFrames")) is not int
                or not 1 <= activation["minFrames"] <= activation["maxFrames"] <= 65536):
            raise ValueError("Invalid Basic Graph activation frame range.")
        if any(frames > activation["maxFrames"] for frames, _, _ in blocks):
            raise ValueError("A callback exceeds the prepared maximum.")
        timing["activationRange"] = {
            **activation,
            "callbacksBelowMinimum": sum(frames < activation["minFrames"] for frames, _, _ in blocks),
        }
    if bypass_window is not None:
        comparison, aligned = measure_bypass(pcm_input, pcm, trace, blocks, rate, bypass_window, bypass_tolerance)
    elif loop_range is not None:
        comparison, aligned = measure_loop(pcm_input, pcm, trace, blocks, rate, loop_range)
    elif use_seek:
        comparison, aligned = measure_seek(pcm_input, pcm, trace, blocks, rate)
    elif use_timeline:
        start_frame = timeline_start(trace.get("playingTimeline"), blocks, rate, len(pcm_input) // 8)
        comparison, aligned = measure_signal(pcm_input, pcm, start_frame)
        comparison["alignment"] = "clap-playing-timeline"
    else:
        comparison, aligned = measure_signal(pcm_input, pcm, start_frame)
    return {
        "scope": ("clap-downstream-tap-callback-and-pcm" if bypass_window is not None
                  else "clap-plugin-callback-and-pre-routing-pcm"), "sampleRateHz": rate,
        "dry": playback.identify(dry),
        "trace": playback.identify(trace_source), "pcm": playback.identify(pcm),
        "alignedPcm": playback.identify(aligned), "callbacks": len(blocks),
        "pcmComparison": comparison, "callbackTiming": timing,
    }


def verify_capture(dry_path, trace_path, pcm_path, project, host, module, rate, *, effect_module=None, **options):
    result = replay_capture(dry_path, trace_path, pcm_path, rate, **options)
    result.update(host=playback.binary_identity(host), module=playback.binary_identity(module),
                  project=playback.binary_identity(project))
    if effect_module is not None:
        result["bypassedEffect"] = playback.binary_identity(effect_module)
    return result


def compare_partitions(first, second, *, independent_hosts=False):
    for key in ("sampleRateHz", "dry", "module"):
        if first[key] != second[key]:
            raise ValueError(f"The paired captures disagree on {key}.")
    same_host = first["host"] == second["host"]
    if independent_hosts and same_host:
        raise ValueError("Expected distinct host executable bytes.")
    if not independent_hosts and not same_host:
        raise ValueError("Expected the same host executable for a partition-only comparison.")
    if set(first["callbackTiming"]["byBlockFrames"]) == set(second["callbackTiming"]["byBlockFrames"]):
        raise ValueError("The paired captures do not show different callback sizes.")
    if first["alignedPcm"] != second["alignedPcm"]:
        raise ValueError("Aligned callback PCM bytes differ between the block configurations.")


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("dry", "trace", "pcm", "project", "host", "module"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--peer", nargs=3, type=Path, metavar=("TRACE", "PCM", "PROJECT"))
    parser.add_argument("--peer-host", type=Path, help="Require a different host executable for the peer capture")
    parser.add_argument("--start-frame", type=int, help="Capture frame of fixture frame zero, measured separately")
    parser.add_argument("--peer-start-frame", type=int, help="Separately measured fixture start in the peer capture")
    parser.add_argument("--timeline", action="store_true", help="Require CLAP playing timeline evidence")
    parser.add_argument("--peer-timeline", action="store_true", help="Require CLAP playing timeline evidence for the peer")
    parser.add_argument("--seek", action="store_true", help="Verify one forward seek using CLAP clock and reset evidence")
    parser.add_argument("--require-seek-reset", action="store_true", help="Require an observed reset at the seek")
    parser.add_argument("--loop-range", nargs=2, type=int, metavar=("START", "END"),
                        help="Verify repeated playback in the half-open project frame range")
    parser.add_argument("--bypass-window", nargs=2, type=int, metavar=("START", "END"),
                        help="Locate the observed dry interval near a planned host bypass window")
    parser.add_argument("--bypass-tolerance", type=int, default=0, help="Maximum deviation in frames at each boundary")
    parser.add_argument("--effect-module", type=Path, help="Identify the upstream effect in bypass mode")
    parser.add_argument("--require-within-period", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.rate <= 768000:
        parser.error("Expected a valid sample rate.")
    if (args.peer_host or args.peer_start_frame is not None or args.peer_timeline) and not args.peer:
        parser.error("Peer options require --peer.")
    if (args.timeline and args.start_frame is not None) or (args.peer_timeline and args.peer_start_frame is not None):
        parser.error("Choose one timeline source per capture.")
    if args.seek and (args.timeline or args.start_frame is not None or args.peer):
        parser.error("--seek verifies a single capture with CLAP transport evidence.")
    if args.loop_range is not None and (args.seek or args.timeline or args.start_frame is not None or args.peer):
        parser.error("--loop-range verifies one loop capture with CLAP transport evidence.")
    if args.bypass_window is not None:
        if (args.seek or args.timeline or args.start_frame is not None or args.peer or args.loop_range is not None
                or not args.effect_module or args.bypass_tolerance < 0):
            parser.error("--bypass-window requires one downstream tap capture and --effect-module.")
    elif args.bypass_tolerance or args.effect_module:
        parser.error("Bypass options require --bypass-window.")
    if args.require_seek_reset and not args.seek:
        parser.error("--require-seek-reset requires --seek.")
    if any(frame is not None and frame < 0 for frame in (args.start_frame, args.peer_start_frame)):
        parser.error("Start frames must be nonnegative.")
    try:
        report = [verify_capture(args.dry, args.trace, args.pcm, args.project, args.host, args.module,
                                 args.rate, start_frame=args.start_frame, use_timeline=args.timeline,
                                 use_seek=args.seek, loop_range=args.loop_range, bypass_window=args.bypass_window,
                                 bypass_tolerance=args.bypass_tolerance, effect_module=args.effect_module)]
        if args.peer:
            report.append(verify_capture(args.dry, *args.peer, args.peer_host or args.host, args.module,
                                         args.rate, start_frame=args.peer_start_frame,
                                         use_timeline=args.peer_timeline))
            compare_partitions(*report, independent_hosts=args.peer_host is not None)
        pcm_matched = all(row["pcmComparison"]["firstDifference"] is None for row in report)
        timing_matched = all(row["callbackTiming"]["status"] == "matched" for row in report)
    except (OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    reset_matched = not args.require_seek_reset or report[0]["pcmComparison"]["seek"]["resetObserved"]
    matched = pcm_matched and reset_matched and (timing_matched or not args.require_within_period)
    result = {"status": "matched" if matched else "refused", "independentHosts": args.peer_host is not None,
              "captures": report}
    if not reset_matched:
        result["diagnostics"] = [{
            "code": "clap-seek-reset-not-observed",
            "captureFrame": report[0]["pcmComparison"]["seek"]["captureFrame"],
            "cause": "The host did not call reset at the observed seek boundary.",
        }]
    print(json.dumps(result, indent=2))
    return int(not matched)


if __name__ == "__main__":
    raise SystemExit(main())
