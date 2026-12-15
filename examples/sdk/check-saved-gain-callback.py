# SPDX-License-Identifier: MIT
"""Prepare and verify the saved-gain series in a traced CLAP audio callback."""

from argparse import ArgumentParser
from bisect import bisect_left
from collections import deque
from fractions import Fraction
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import struct
import wave

from preset_map_inputs import read_bounded

callback = import_module("check-basic-graph-callback")
series = import_module("check-saved-gain-series")
RATES = series.SAMPLE_RATES
DEFAULT_RATE = 48000
ORIGIN = 140
FRAME_BYTES = 8
TRANSPORT_SAMPLE = (0.25, -0.125)
LOOP_FRAMES = 46080
CLAP_LOOP_ACTIVE = 1 << 6


def seek_destination(rate):
    return rate * 27 // 20


def fixture(directory, origin=ORIGIN, *, rate=DEFAULT_RATE):
    report = series.verify(directory)
    row = next((row for row in report["rates"] if row["sampleRateHz"] == rate), None)
    if row is None:
        raise ValueError(f"The saved-gain evidence has no {rate} Hz fixture.")
    plan = row["gainPlan"]
    source = read_bounded(directory / f"series-{rate}-input.f32le", 2 * rate * FRAME_BYTES)
    oracle = read_bounded(directory / f"series-{rate}-expected.f32le", 2 * rate * FRAME_BYTES)
    events = [(origin + item["frame"], item["linearGain"]) for item in plan["events"]]
    pcm = struct.pack(f"<{len(source) // 4}h", *(int(value * 32768) for value, in struct.iter_unpack("<f", source)))
    return row, events, pcm, oracle


def fixture_input(directory, *, seek=False, loop=False, rate=DEFAULT_RATE, origin=ORIGIN):
    if seek and loop:
        raise ValueError("Choose either the seek or the loop fixture.")
    if (seek or loop) and origin != ORIGIN:
        raise ValueError("A custom origin requires a continuous fixture.")
    origin = seek_destination(rate) - 3 if seek else origin
    if type(origin) is not int or not 0 <= origin < 2 * rate:
        raise ValueError("The origin must be within the two-second project window.")
    row, events, pcm, oracle = fixture(directory, origin, rate=rate)
    if seek or loop:
        pcm = struct.pack("<hh", *(int(sample * 32768) for sample in TRANSPORT_SAMPLE)) * (3 * rate)
    else:
        if origin * 4 + len(pcm) > 2 * rate * 4:
            raise ValueError("The fixture tail must fit in the two-second project window.")
        pcm = (bytes(origin * 4) + pcm).ljust(2 * rate * 4, bytes(1))
    return origin, row, events, pcm, oracle


def prepare(directory, output, *, seek=False, loop=False, rate=DEFAULT_RATE, loop_end=LOOP_FRAMES, origin=ORIGIN):
    origin, row, events, pcm, oracle = fixture_input(directory, seek=seek, loop=loop, rate=rate, origin=origin)
    output.mkdir()
    with wave.open(str(output / "dry.wav"), "wb") as dry:
        dry.setparams((2, 2, rate, 0, "NONE", "not compressed"))
        dry.writeframes(pcm)
    initial = row["gainPlan"]["initialGain"]
    content = [f"OSTF-Gain-Steps-1 {rate} {initial} {len(events)}", *(f"{frame} {level}" for frame, level in events)]
    (output / "gain-steps.txt").write_text("\n".join(content) + "\n", encoding="ascii")
    result = {"sampleRateHz": rate, "projectOrigin": origin, "projectEventFrames": [frame for frame, _ in events],
              "ostfpSha256": row["ostfpSha256"]}
    if seek:
        result["seekDestinationFrame"] = seek_destination(rate)
    elif loop:
        result["loopRange"] = [0, loop_end]
    else:
        result["seriesPcmSha256"] = sha256(oracle).hexdigest()
    return result


def transport_oracle(intervals, initial, events, *, retain_history=False, restore_gain=True):
    delay = series.DELAY
    signal = bytearray()
    zero = (0.0, 0.0)
    history = deque([zero] * delay)
    previous = zero
    positions = [at for at, _ in events]
    level = initial
    for start, end in intervals:
        if not retain_history:
            history = deque([zero] * delay)
            previous = zero
        index = bisect_left(positions, start)
        if restore_gain:
            level = events[index - 1][1] if index else initial
        for frame in range(start, end):
            # Each gain point is exact in binary32, as are the authored sample and filter.
            if index < len(events) and events[index][0] == frame:
                level = events[index][1]
                index += 1
            current = tuple(sample * level for sample in TRANSPORT_SAMPLE)
            history.append(tuple((a + b) / 2 for a, b in zip(current, previous, strict=True)))
            previous = current
            signal.extend(struct.pack("<ff", *history.popleft()))
    return bytes(signal)


def compare_transport_pcm(pcm, first, end, intervals, initial, events):
    expected = transport_oracle(intervals, initial, events)
    controls = {
        "continuedHistory": transport_oracle(intervals, initial, events, retain_history=True),
        "lostPreviousGain": transport_oracle(intervals, initial, events, restore_gain=False),
    }
    if any(witness == expected for witness in controls.values()):
        raise ValueError("A negative control does not distinguish the transport policy.")
    actual = pcm[first * FRAME_BYTES:end * FRAME_BYTES]
    if actual != expected:
        offset = next(i for i, pair in enumerate(zip(actual, expected, strict=True)) if pair[0] != pair[1])
        raise ValueError(f"Transport output first differs at playing frame {offset // FRAME_BYTES}.")
    return {"matchedFrames": end - first, "playingPcmSha256": sha256(actual).hexdigest(),
            "negativeControlsDiffer": list(controls)}


def verify_seek(trace, pcm, playing, initial, events, rate):
    first, _, start = playing[0]
    end = playing[-1][1]
    jumps = [(frame, frame - first, project) for previous, (frame, _, project) in zip(playing, playing[1:])
             if project != previous[2] + frame - previous[0]]
    if start != 0 or len(jumps) != 1:
        raise ValueError("Expected one forward seek during playback from project frame zero.")
    boundary, source_end, destination = jumps[0]
    destination_end = destination + end - boundary
    expected_destination = seek_destination(rate)
    if not (series.DELAY < source_end < expected_destination - 3 < destination == expected_destination
            and series.DELAY + 1 < end - boundary and destination_end <= 3 * rate):
        raise ValueError("The forward seek does not cover the expected reset and gain restoration witness.")
    resets = [frame for frame in callback.reset_frames(trace, len(pcm) // FRAME_BYTES) if first < frame < end]
    if resets and resets != [boundary]:
        raise ValueError("CLAP reset occurred away from the seek boundary.")
    intervals = [(0, source_end), (destination, destination_end)]
    result = compare_transport_pcm(pcm, first, end, intervals, initial, events)
    controls = result.pop("negativeControlsDiffer")
    result["seek"] = {"projectFrameBeforeEndExclusive": source_end, "projectFrameAfter": destination,
                      "captureFrame": boundary, "hostResetObserved": bool(resets), "negativeControlsDiffer": controls}
    return result


def observe_loop_clock(trace, playing, rate, loop_end):
    if not 8 <= loop_end <= 3 * rate:
        raise ValueError("The loop end must be within the fixture and allow at least eight frames.")
    first, _, _ = playing[0]
    end = playing[-1][1]

    def project_at(frame):
        return (frame - first) % loop_end

    if any(project != project_at(start) for start, _, project in playing):
        raise ValueError("The CLAP block clock disagrees with the declared loop.")
    wraps = list(range(first + loop_end, end, loop_end))
    if len(wraps) < 2 or end - wraps[-1] <= series.DELAY + 1:
        raise ValueError("Expected at least two loop wraps and their measured output.")
    events = callback.loop_transport_updates(trace, playing, rate, set(wraps), project_at)
    starts = [start for start, _, _ in playing]
    bounds = {}
    if (section := trace.get("loopTimeline")) is not None:
        if (not isinstance(section, dict) or type(section.get("omitted")) is not int or section["omitted"]
                or not isinstance(section.get("blocks"), list) or len(section["blocks"]) != len(starts)):
            raise ValueError("Expected complete host loop flags and seconds bounds.")
        for start, row in zip(starts, section["blocks"], strict=True):
            if (not isinstance(row, list) or len(row) != 4 or any(type(value) is not int for value in row)
                    or row[0] != start or not 0 <= row[1] < 1 << 32
                    or any(not -(1 << 63) <= value < 1 << 63 for value in row[2:])):
                raise ValueError("Invalid host loop bounds row.")
            flags, begin, stop = row[1:]
            if flags & callback.CLAP_HAS_SECONDS and flags & CLAP_LOOP_ACTIVE:
                bounds[start] = tuple(round(Fraction(value * rate, callback.CLAP_SECONDS_FACTOR))
                                      for value in (begin, stop))

    observations = []
    for wrap in wraps:
        index = bisect_left(starts, wrap)
        aligned = index < len(starts) and starts[index] == wrap
        block_start = starts[index if aligned else index - 1]
        if aligned:
            evidence = "block-start"
        elif wrap in events:
            evidence = "transport-event"
        elif bounds.get(block_start) == (0, loop_end):
            evidence = "seconds-loop-bounds"
        else:
            evidence = "missing"
        observations.append({"captureFrame": wrap, "blockStart": block_start, "offset": wrap - block_start,
                             "hostLoopBounds": bounds.get(block_start), "clockEvidence": evidence})
    return observations


def verify_loop(trace, pcm, playing, initial, events, rate, loop_end, clock_only):
    first, _, _ = playing[0]
    end = playing[-1][1]
    observations = observe_loop_clock(trace, playing, rate, loop_end)
    wraps = [row["captureFrame"] for row in observations]
    if clock_only:
        return {"loopClock": {"projectRange": [0, loop_end], "wraps": observations}}
    if any(row["offset"] and row["clockEvidence"] != "transport-event" for row in observations):
        raise ValueError("A wrap inside the callback requires an explicit CLAP transport event to verify PCM.")
    resets = [frame for frame in callback.reset_frames(trace, len(pcm) // FRAME_BYTES) if first < frame < end]
    block_wraps = {row["captureFrame"] for row in observations if not row["offset"]}
    if any(frame not in block_wraps for frame in resets):
        raise ValueError("CLAP reset occurred away from a loop wrap at a block start.")
    cuts = [first, *wraps, end]
    intervals = [(0, stop - start) for start, stop in zip(cuts, cuts[1:])]
    result = compare_transport_pcm(pcm, first, end, intervals, initial, events)
    result["loop"] = {"projectRange": [0, loop_end], "wrapCaptureFrames": wraps, "hostResetCaptureFrames": resets}
    return result


def verify_rendered_wave(path, rate, frames, expected):
    data = read_bounded(path, frames * 6 + 65536)
    with wave.open(BytesIO(data)) as rendered:
        if (rendered.getnchannels(), rendered.getsampwidth(), rendered.getframerate(), rendered.getnframes()) != (
            2, 3, rate, frames
        ):
            raise ValueError("Expected the stereo PCM24 render at the fixture rate and length.")
        pcm = rendered.readframes(frames)
    expected_pcm = bytearray()
    for value, in struct.iter_unpack("<f", expected):
        scaled = value * (1 << 23)
        if not scaled.is_integer():
            raise ValueError("The reference sample is not exactly representable in PCM24.")
        expected_pcm.extend(int(scaled).to_bytes(3, "little", signed=True))
    if pcm != expected_pcm:
        changed = next((index for index, pair in enumerate(zip(pcm, expected_pcm)) if pair[0] != pair[1]),
                       min(len(pcm), len(expected_pcm)))
        raise ValueError(f"The exported WAV differs from the exact PCM24 reference at project frame {changed // 6}.")
    return {"matchedFrames": frames, "encoding": "pcm24", "fileSha256": sha256(data).hexdigest()}


def verify(directory, trace_path, pcm_path, *, seek=False, loop=False, rate=DEFAULT_RATE, rendered_wave=None,
           loop_end=LOOP_FRAMES, clock_only=False, origin=ORIGIN):
    if seek and loop:
        raise ValueError("Choose either the seek or the loop fixture.")
    if (seek or loop) and rendered_wave is not None:
        raise ValueError("An exported WAV can be checked only with the continuous fixture.")
    origin, row, events, _, oracle = fixture_input(directory, seek=seek, loop=loop, rate=rate, origin=origin)
    trace = json.loads(read_bounded(trace_path, 256_000))
    if trace["sampleRate"] != rate:
        raise ValueError("The callback did not run at the fixture sample rate.")
    timing = callback.mpe.compare_callback_timing(trace, rate)
    pcm = callback.capture.read_callback_pcm(pcm_path, trace["callbackPcm"])
    blocks = trace["callbackTiming"]["blocks"]
    if any(status != 1 for _, _, status in blocks) or sum(frames for frames, _, _ in blocks) * FRAME_BYTES != len(pcm):
        raise ValueError("Callback blocks do not account for the successful PCM capture.")
    playing = list(callback.playing_blocks(trace["playingTimeline"], blocks, rate))
    if seek:
        result = verify_seek(trace, pcm, playing, row["gainPlan"]["initialGain"], events, rate)
        return {"sampleRateHz": rate, **result, "timing": timing}
    if loop:
        result = verify_loop(trace, pcm, playing, row["gainPlan"]["initialGain"], events, rate, loop_end, clock_only)
        return {"sampleRateHz": rate, **result, "timing": timing}
    frames = 2 * rate
    start = callback.timeline_start(trace["playingTimeline"], blocks, rate, frames)
    actual = pcm[start * FRAME_BYTES:(start + frames) * FRAME_BYTES]
    expected = (bytes(origin * FRAME_BYTES) + oracle).ljust(frames * FRAME_BYTES, bytes(1))
    if actual != expected:
        changed = next(index for index, pair in enumerate(zip(actual, expected, strict=True)) if pair[0] != pair[1])
        raise ValueError(f"The captured Float32 bytes first differ at project frame {changed // FRAME_BYTES}.")
    result = {"sampleRateHz": rate, "matchedFrames": frames, "projectPcmSha256": sha256(actual).hexdigest(),
              "eventsOnBlockStart": sorted({frame for frame, _ in events} & {frame for _, _, frame in playing}),
              "timing": timing}
    if rendered_wave is not None:
        result["renderedWave"] = verify_rendered_wave(rendered_wave, rate, frames, expected)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("series", type=Path, help="Retained offline saved-gain series")
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--prepare", type=Path, help="New directory for the WAV and gain schedule")
    operation.add_argument("--capture", type=Path, nargs=2, metavar=("TRACE", "PCM"))
    transport = parser.add_mutually_exclusive_group()
    transport.add_argument("--seek", action="store_true", help="Use the forward-seek reset and gain restoration witness")
    transport.add_argument("--loop", action="store_true", help="Verify gain and history at CLAP-signalled loop wraps")
    parser.add_argument("--rate", type=int, choices=RATES, default=DEFAULT_RATE, help="WAV and callback sample rate")
    parser.add_argument("--origin", type=int, default=ORIGIN, help="Project frame where continuous fixture input begins")
    parser.add_argument("--rendered-wave", type=Path, help="Compare an exported stereo PCM24 WAV with the continuous capture")
    parser.add_argument("--loop-end", type=int, default=LOOP_FRAMES, help="Exclusive project-frame end for a loop capture")
    parser.add_argument("--clock-only", action="store_true", help="Classify the host clock evidence for each loop wrap")
    args = parser.parse_args()
    if args.rendered_wave and (args.seek or args.loop or not args.capture):
        parser.error("--rendered-wave requires a continuous --capture.")
    if args.clock_only and (not args.loop or not args.capture):
        parser.error("--clock-only requires a loop --capture.")
    if args.origin != ORIGIN and (args.seek or args.loop):
        parser.error("--origin requires a continuous fixture.")
    if not 8 <= args.loop_end <= 3 * args.rate:
        parser.error("--loop-end must be within the fixture and allow at least eight frames.")
    result = (prepare(args.series, args.prepare, seek=args.seek, loop=args.loop, rate=args.rate,
                      loop_end=args.loop_end, origin=args.origin) if args.prepare
              else verify(args.series, *args.capture, seek=args.seek, loop=args.loop, rate=args.rate,
                          rendered_wave=args.rendered_wave, loop_end=args.loop_end, clock_only=args.clock_only,
                          origin=args.origin))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
