# SPDX-License-Identifier: MIT
"""Compare WASAPI process-loopback packet positions with copied Float32 PCM."""

from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from hashlib import sha256
import json
from pathlib import Path

STRIDE = 8
TICKS_PER_SECOND = 10_000_000
DISCONTINUITY, SILENT, TIMESTAMP_ERROR = 1, 2, 4


class PacketTimestampOverlap(ValueError):
    """The capture clock assigns a master frame to more than one packet."""


def read_bounded(path, limit):
    with path.open("rb") as stream:
        payload = stream.read(limit + 1)
    if not 1 <= len(payload) <= limit:
        raise ValueError(f"{path.name} is empty or exceeds the acceptance limit.")
    return payload


def inspect(trace, pcm, anchors=(), anchor_period=None, *, device_window=None):
    keys = ("processId", "sampleRateHz", "channels", "frames", "packets", "discontinuities", "timestampErrors")
    if (not isinstance(trace, dict) or any(type(trace.get(key)) is not int or trace[key] < 0 for key in keys)
            or not trace["processId"] or trace["channels"] != 2 or trace["sampleRateHz"] not in (44100, 48000, 96000)
            or trace["frames"] * STRIDE != len(pcm)):
        raise ValueError("Expected a process capture receipt and its complete stereo PCM.")
    clock = trace.get("packetClock")
    if (not isinstance(clock, dict) or clock.get("version") not in (1, 2) or clock.get("omitted") != 0
            or not isinstance(clock.get("rows"), list) or not 1 <= len(clock["rows"]) <= 8192
            or len(clock["rows"]) != trace["packets"]):
        raise ValueError("Expected a complete packet-clock observation.")
    rows = clock["rows"]
    has_acquisition = clock["version"] == 2
    width = 6 if has_acquisition else 5
    copied = 0
    for row in rows:
        if not isinstance(row, list) or len(row) != width or any(type(value) is not int or not 0 <= value < 2**64 for value in row):
            raise ValueError("Each packet must supply copied frame, count, flags, device frame and QPC timestamp.")
        start, count, flags, _, _ = row[:5]
        if start != copied or not count or count > trace["frames"] - start or flags & ~7:
            raise ValueError("The packet record does not cover the PCM in copied-frame order.")
        copied += count
        if flags & SILENT and any(pcm[start * STRIDE:copied * STRIDE]):
            raise ValueError("A packet marked silent contains nonzero PCM.")
    if (copied != trace["frames"]
            or sum(bool(row[2] & DISCONTINUITY) for row in rows[1:]) != trace["discontinuities"]
            or sum(bool(row[2] & TIMESTAMP_ERROR) for row in rows) != trace["timestampErrors"]):
        raise ValueError("The packet counts and flags differ from the capture summary.")

    valid = [row for row in rows if not row[2] & TIMESTAMP_ERROR]
    device_advances = len({row[3] for row in valid}) > 1
    qpc_advances = len({row[4] for row in valid}) > 1
    rate = trace["sampleRateHz"]
    device_offsets = []
    qpc_offsets = []
    qpc_large_steps = []
    for previous, current in zip(rows, rows[1:]):
        if (previous[2] | current[2]) & TIMESTAMP_ERROR:
            continue
        if device_advances:
            delta = current[3] - previous[3] - previous[1]
            if delta:
                device_offsets.append({"copiedFrame": current[0], "differenceFrames": delta})
        if qpc_advances:
            qpc_delta = current[4] - previous[4]
            residual = qpc_delta * rate - previous[1] * TICKS_PER_SECOND
            difference = round(residual / TICKS_PER_SECOND, 3)
            qpc_offsets.append(difference)
            if abs(residual) >= TICKS_PER_SECOND:
                qpc_large_steps.append({"copiedFrame": current[0], "differenceFrames": difference})

    starts = [row[0] for row in rows]
    mapped = []
    for anchor in anchors:
        if type(anchor) is not int or not 0 <= anchor < copied:
            raise ValueError("An anchor falls outside copied PCM.")
        start, _, flags, device_frame, qpc = rows[bisect_right(starts, anchor) - 1][:5]
        valid_stamp = not flags & TIMESTAMP_ERROR
        mapped.append({"copiedFrame": anchor, "packetCopiedFrame": start, "flags": flags,
                       "deviceFrame": device_frame + anchor - start if valid_stamp and device_advances else None,
                       "packetQpc100ns": qpc if valid_stamp and qpc_advances else None})
    cadence = {}
    if anchor_period is not None:
        if type(anchor_period) is not int or anchor_period <= 0 or len(mapped) < 2 or list(anchors) != sorted(set(anchors)):
            raise ValueError("A periodic comparison requires a positive period and at least two ordered, distinct anchors.")
        first = mapped[0]
        errors = []
        for index, anchor in enumerate(mapped):
            copied_error = anchor["copiedFrame"] - first["copiedFrame"] - index * anchor_period
            qpc_error = None
            if anchor["packetQpc100ns"] is not None and first["packetQpc100ns"] is not None:
                within_packet = ((anchor["copiedFrame"] - anchor["packetCopiedFrame"])
                                 - (first["copiedFrame"] - first["packetCopiedFrame"]))
                ticks = anchor["packetQpc100ns"] - first["packetQpc100ns"]
                qpc_error = round(ticks * rate / TICKS_PER_SECOND + within_packet - index * anchor_period, 3)
            errors.append({"copiedFrame": anchor["copiedFrame"], "copiedCadenceErrorFrames": copied_error,
                           "qpcCadenceErrorFrames": qpc_error})
        cadence = {"anchorPeriodFrames": anchor_period, "anchorCadence": errors}
    acquisition = {"acquisition": inspect_acquisition(clock, qpc_large_steps)} if has_acquisition else {}
    device_coverage = {}
    if device_window is not None:
        device_coverage["devicePositionWindow"] = inspect_device_window(rows, copied, device_window)
    return {"format": "OSTF-WasapiPacketClockObservation-1", "processId": trace["processId"], "sampleRateHz": rate,
            "packets": trace["packets"], "copiedFrames": copied, "pcmSha256": sha256(pcm).hexdigest(),
            "deviceClockAdvances": device_advances, "devicePositionDifferences": device_offsets,
            "qpcAdvances": qpc_advances, "qpcStepErrorFrames": [min(qpc_offsets), max(qpc_offsets)] if qpc_offsets else None,
            "qpcStepsAtLeastOneFrame": qpc_large_steps,
            "timestampInvalidPackets": trace["timestampErrors"], "anchors": mapped, **cadence, **acquisition,
            **device_coverage}


def inspect_device_window(rows, copied, window):
    start, end = window
    if type(start) is not int or type(end) is not int or not 0 <= start < end <= copied:
        raise ValueError("The device-position window must lie inside the captured PCM.")
    selected = [row for row in rows if row[0] < end and row[0] + row[1] > start]
    valid = [row for row in selected if not row[2] & TIMESTAMP_ERROR]
    advances = len({row[3] for row in valid}) > 1
    invalid = [row[0] for row in selected if row[2] & TIMESTAMP_ERROR]
    flags = [row[0] for row in selected if start < row[0] and row[2] & DISCONTINUITY]
    issues = []
    if invalid:
        issues.append("unreliable-device-position")
    if len(valid) < 2:
        issues.append("insufficient-device-position-packets")
    elif not advances:
        issues.append("device-position-static")
    if flags:
        issues.append("device-discontinuity-flag")
    differences = []
    if advances:
        for previous, current in zip(selected, selected[1:]):
            if (previous[2] | current[2]) & TIMESTAMP_ERROR:
                continue
            change = current[3] - previous[3] - previous[1]
            if change:
                differences.append({"copiedFrame": current[0], "differenceFrames": change})
    if any(row["differenceFrames"] > 0 for row in differences):
        issues.append("device-position-gap")
    if any(row["differenceFrames"] < 0 for row in differences):
        issues.append("device-position-overlap")
    if issues:
        status = "unverified" if invalid or not advances else "discontinuous"
        device_frames = None
    else:
        status = "continuous"
        first, last = selected[0], selected[-1]
        device_frames = [first[3] + start - first[0], last[3] + end - last[0]]
    return {"status": status, "copiedFrameRange": [start, end], "deviceFrameRange": device_frames,
            "packetCount": len(selected), "issueCodes": issues, "positionDifferences": differences,
            "discontinuityBoundaries": flags, "unreliablePositionPackets": invalid}


def inspect_acquisition(clock, qpc_steps):
    frequency, mode, wakeups = (clock.get(key) for key in ("qpcFrequencyHz", "waitMode", "audioWakeups"))
    if (type(frequency) is not int or frequency <= 0 or mode not in ("poll", "event")
            or type(wakeups) is not int or wakeups < 0 or (mode == "poll" and wakeups)):
        raise ValueError("Expected QPC frequency and capture-worker wake statistics.")
    rows = clock["rows"]
    acquired = [row[5] for row in rows]
    if not acquired[0] or any(left > right for left, right in zip(acquired, acquired[1:])):
        raise ValueError("The packet acquisition clock must be monotonic.")
    ages = {row[0]: round((row[5] * TICKS_PER_SECOND - row[4] * frequency)
                          / (frequency * 10_000), 3) for row in rows if not row[2] & TIMESTAMP_ERROR}
    steps = {current[0]: round((current[5] - previous[5]) / frequency * 1000, 3)
             for previous, current in zip(rows, rows[1:])}
    result = {"waitMode": mode, "audioWakeups": wakeups,
              "packetAgeMs": [min(ages.values()), max(ages.values())] if ages else None,
              "largestAcquireStepMs": max(steps.values(), default=0),
              "atQpcSteps": [{**step, "packetAgeMs": ages[step["copiedFrame"]],
                              "acquireStepMs": steps[step["copiedFrame"]]} for step in qpc_steps]}
    ready = clock.get("captureReadyQpc")
    if ready is not None:
        if type(ready) is not int or not 0 < ready <= acquired[0]:
            raise ValueError("Capture readiness must precede the first acquired packet.")
        result["firstAcquisitionMsFromReady"] = round((acquired[0] - ready) * 1000 / frequency, 3)
    if "drainPause" in clock:
        pause = clock["drainPause"]
        keys = ("requestedAfterFrames", "requestedMs", "copiedFrames", "startQpc", "endQpc")
        if not isinstance(pause, dict) or any(type(pause.get(key)) is not int or pause[key] < 0 for key in keys):
            raise ValueError("Expected the controlled drain pause request and measurements.")
        target, duration, copied, start, end = (pause[key] for key in keys)
        if not target or not 0 < duration <= 500:
            raise ValueError("Invalid controlled drain pause request.")
        if copied == start == end == 0:
            result["drainPause"] = {**pause, "observedMs": None}
        elif (copied < target or not acquired[0] <= start < end
              or any(start < at < end for at in acquired)):
            raise ValueError("The measured drain pause overlaps packet acquisition or precedes its trigger.")
        else:
            next_packet = bisect_left(acquired, end)
            next_copied = rows[next_packet][0] if next_packet < len(rows) else rows[-1][0] + rows[-1][1]
            if copied != next_copied:
                raise ValueError("The copied frame count at the pause differs from the first packet after it.")
            result["drainPause"] = {**pause, "observedMs": round((end - start) * 1000 / frequency, 3)}
    return result


def compare_launch_clock(clock, launch):
    keys = ("captureReadyQpc", "qpcFrequencyHz", "playSentQpc", "playReplyQpc")
    if (not isinstance(launch, dict) or any(type(launch.get(key)) is not int for key in keys)
            or any(launch[key] != clock.get(key) for key in keys[:2])):
        raise ValueError("Expected the readiness identity and play request on the capture QPC clock.")
    ready, frequency, sent, reply = (launch[key] for key in keys)
    if not frequency > 0 or not 0 < ready <= sent <= reply:
        raise ValueError("The play request must follow capture readiness.")
    return {"playSentMsFromReady": round((sent - ready) * 1000 / frequency, 3),
            "playReplyMsFromReady": round((reply - ready) * 1000 / frequency, 3)}


def compare_master(trace, pcm, anchor, master, master_anchor, window, *, require_continuity=False):
    """Map received packets onto the master PCM clock without filling transport gaps."""
    start, end = window
    if (anchor["packetQpc100ns"] is None or len(master) % STRIDE
            or not 0 <= start <= master_anchor < end <= len(master) // STRIDE):
        raise ValueError("Expected a valid clock anchor inside the comparison window.")
    rate = trace["sampleRateHz"]
    anchor_packet_frame = master_anchor - (anchor["copiedFrame"] - anchor["packetCopiedFrame"])
    next_frame = start
    gaps, differences, discontinuities = [], [], []
    compared, differing = 0, 0
    for row in trace["packetClock"]["rows"]:
        copied, count, flags, _, qpc = row[:5]
        if flags & TIMESTAMP_ERROR:
            continue
        elapsed = (qpc - anchor["packetQpc100ns"]) * rate
        packet_frame = anchor_packet_frame + (elapsed + TICKS_PER_SECOND // 2) // TICKS_PER_SECOND
        left, right = max(packet_frame, start), min(packet_frame + count, end)
        if left >= right:
            continue
        if left < next_frame:
            raise PacketTimestampOverlap("The timestamp mapping overlaps already compared master frames.")
        if left > next_frame:
            gaps.append([next_frame, left])
        if copied and flags & DISCONTINUITY and start <= packet_frame < end:
            discontinuities.append({"masterFrame": packet_frame, "copiedFrame": copied})
        next_frame = right
        capture_frame = copied + left - packet_frame
        actual = pcm[capture_frame * STRIDE:(capture_frame + right - left) * STRIDE]
        expected = master[left * STRIDE:right * STRIDE]
        compared += right - left
        if actual != expected:
            offsets = [offset for offset in range(0, len(actual), STRIDE)
                       if actual[offset:offset + STRIDE] != expected[offset:offset + STRIDE]]
            differing += len(offsets)
            differences.append({"masterFrame": left + offsets[0] // STRIDE,
                                "copiedFrame": capture_frame + offsets[0] // STRIDE,
                                "differingFramesInPacket": len(offsets)})
    if next_frame < end:
        gaps.append([next_frame, end])
    if not compared:
        raise ValueError("No timestamped packet overlaps the master window.")
    result = {"masterWindow": [start, end], "masterSha256": sha256(master).hexdigest(), "comparedFrames": compared,
              "equalFrames": compared - differing, "differingFrames": differing,
              "unobservedMasterRanges": gaps, "waveformDifferences": differences}
    if require_continuity:
        issues = []
        if gaps:
            issues.append("master-window-unobserved-frames")
        if differing:
            issues.append("master-window-differing-pcm")
        if discontinuities:
            issues.append("master-window-discontinuity-flag")
        result["continuity"] = {"matches": not issues, "issueCodes": issues,
                                "flaggedBoundaries": discontinuities}
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("pcm", type=Path)
    parser.add_argument("--anchor", type=int, action="append", default=[], help="Add a measured copied-PCM frame")
    parser.add_argument("--anchor-period-frames", type=int, help="Compare successive anchors against this frame period")
    parser.add_argument("--master", type=Path, help="Compare the same capture to a master Float32 PCM recording")
    parser.add_argument("--master-alignment", nargs=3, type=int, metavar=("ANCHOR", "START", "END"),
                        help="Master frame matching the first anchor, followed by the half-open comparison window")
    parser.add_argument("--launch-clock", type=Path, help="Compare launch request and acknowledgment against capture readiness")
    parser.add_argument("--require-continuous-master", action="store_true",
                        help="Fail on uncovered frames, differing PCM, or discontinuity flags in the master window")
    args = parser.parse_args()
    if bool(args.master) != bool(args.master_alignment) or (args.master and not args.anchor):
        parser.error("Master comparison requires --master, --master-alignment and at least one --anchor.")
    if args.require_continuous_master and not args.master:
        parser.error("--require-continuous-master requires a master comparison.")
    try:
        receipt = read_bounded(args.receipt, 1_000_000)
        pcm = read_bounded(args.pcm, 96000 * 10 * STRIDE)
        trace = json.loads(receipt)
        result = inspect(trace, pcm, args.anchor, args.anchor_period_frames)
        if args.launch_clock:
            launch = read_bounded(args.launch_clock, 4096)
            result["launchClock"] = {**compare_launch_clock(trace["packetClock"], json.loads(launch)),
                                     "sha256": sha256(launch).hexdigest()}
        if args.master:
            master = read_bounded(args.master, 524288 * STRIDE)
            master_anchor, start, end = args.master_alignment
            result["masterComparison"] = compare_master(
                trace, pcm, result["anchors"][0], master, master_anchor, (start, end),
                require_continuity=args.require_continuous_master,
            )
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps({**result, "receiptSha256": sha256(receipt).hexdigest()}, indent=2))
    return int(args.require_continuous_master and not result["masterComparison"]["continuity"]["matches"])


if __name__ == "__main__":
    raise SystemExit(main())
