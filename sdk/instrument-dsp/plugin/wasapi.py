"""Check and summarize Instrument probe 1 --wasapi output. Python 3.10+."""
import csv
import math
import statistics
import sys
from collections import defaultdict


def summarize(rows, key):
    values = sorted(float(row[key]) for row in rows)
    return "/".join(f"{x:.3f}" for x in (
        statistics.median(values), values[(99 * len(values) - 1) // 100], values[-1]))


def analyze(rows):
    sustained = len(rows) == 12000
    loop = bool(rows and "restart_loop" in rows[0])
    if loop and len(rows) != 201 * 32:
        raise ValueError("expected 201 restart loop passes")
    if not loop and not sustained and len(rows) != 1024:
        raise ValueError("expected 1024 or 12000 blocks")
    sliced = "slice_limit" in rows[0]
    periodic = "engine_frames" in rows[0]
    pedals = "pedal_phase" in rows[0]
    tracks = "track_events" in rows[0]
    mix_fields = ("mix_sources", "mix_frame", "mix_wait_us", "mix_cpu_us")
    mixing = any(key in rows[0] for key in mix_fields)
    controlled = "mix_controls" in rows[0] or "all_muted_frames" in rows[0]
    faded = "mute_fade_frames" in rows[0]
    pan_fields = ("pan_events", "left_peak", "right_peak")
    panning = any(key in rows[0] for key in pan_fields)
    variable = "mix_blocks" in rows[0]
    widths = []
    seeking = "automation_frame" in rows[0]
    if seeking and not variable:
        raise ValueError("seek trace requires variable blocks")
    if variable and not panning:
        raise ValueError("variable blocks require the stereo mix trace")
    if panning and not faded:
        raise ValueError("pan trace requires the mute envelope")
    if faded and not controlled:
        raise ValueError("mute fades require mix controls")
    if controlled and not mixing:
        raise ValueError("automation requires the three-source mix")
    if mixing and not tracks:
        raise ValueError("mix requires shared track input")
    reroute = "route_shift" in rows[0]
    automated = "param_events" in rows[0]
    timing = ("wait_us", "pass_cpu_us", "restart_us", "transfer_us")
    phases = ("stop_reset_us", "detach_us", "transfer_us", "prepare_us", "start_us")
    details = ("retained", "revert_us", "plugin_stop_us")
    peers = ("peer_a_cycles", "peer_b_cycles")
    parallel = any(k in rows[0] for k in peers)
    if parallel and (not loop or rows[0].get("retained") != "1"):
        raise ValueError("parallel probe requires retained MMCSS")
    split = any(k in rows[0] for k in details)
    if split and (not loop or rows[0].get("retained") not in ("0", "1")):
        raise ValueError("invalid MMCSS timing mode")
    timed = any(k in rows[0] for k in timing)
    if timed and not automated:
        raise ValueError("restart timings require automation")
    recovered = "recovered" in rows[0]
    if loop and not (recovered and timed):
        raise ValueError("restart loop requires recovery and timing fields")
    if recovered and not automated:
        raise ValueError("rollback requires automation")
    if automated and not reroute:
        raise ValueError("automation restart requires route shifts")
    if reroute and (tracks or pedals or not sliced or rows[0]["slice_limit"] != "128"):
        raise ValueError("invalid stopped routing configuration")
    if tracks and (pedals or not sliced or (not mixing and rows[0]["slice_limit"] != "128")):
        raise ValueError("invalid shared track configuration")
    if pedals and (not sliced or rows[0]["slice_limit"] != "128"):
        raise ValueError("pedal replay requires 128-frame slices")
    if sliced or periodic:
        if sustained or (sliced and periodic) or rows[0].get("mmcss") != "1":
            raise ValueError("invalid WASAPI mode")
        field = "slice_limit" if sliced else "engine_frames"
        limit = int(rows[0][field])
        if limit <= 0 or (sliced and limit not in (64, 128, 256)):
            raise ValueError("invalid frame limit")
    count = 32 if loop else 12000 if sustained else (1024 if sliced and not reroute else 512)
    if sustained and rows[0].get("mmcss") != "1":
        raise ValueError("long run requires MMCSS Audio")
    groups = defaultdict(list)
    extra = {"mmcss", "thread_cycles", "pad_to_release_us"}
    extended = bool(extra.intersection(rows[0]))
    margins = []
    cycles = []
    mix_frame = 0
    capacity = int(rows[0]["frames"]) + int(rows[0]["padding"])
    for i, row in enumerate(rows):
        stage, block = divmod(i, count)
        boundary = stage > 0 and block == 0
        if parallel:
            for peer in peers:
                cycles_text = row.get(peer) or ""
                if (not cycles_text.isascii() or not cycles_text.isdecimal()
                        or int(cycles_text) >= 2**32
                        or (int(cycles_text) > 0) != (block == count-1)):
                    raise ValueError(f"invalid {peer} in block {i}")
        if loop and row.get("restart_loop") != "1":
            raise ValueError("missing loop marker")
        if timed:
            if any(row.get(k) in (None, "") for k in timing):
                raise ValueError(f"incomplete timings in block {i}")
            wait, cpu, restart, transfer = (float(row[k]) for k in timing)
            if (not all(math.isfinite(x) and x >= 0 for x in (wait, cpu, restart, transfer))
                    or (cpu and (i + 1) % count)
                    or (boundary and not 0 < transfer <= restart)
                    or (not boundary and (restart or transfer))):
                raise ValueError(f"invalid timings in block {i}")
            if loop:
                if any(row.get(k) in (None, "") for k in phases):
                    raise ValueError(f"missing restart phase in block {i}")
                parts = [float(row[k]) for k in phases]
                if (not all(math.isfinite(x) and x >= 0 for x in parts)
                        or not math.isclose(sum(parts), restart, rel_tol=1e-12)):
                    raise ValueError(f"inconsistent restart phases in block {i}")
                if split:
                    if (row.get("retained") != rows[0]["retained"] or
                            any(row.get(k) in (None, "") for k in details)):
                        raise ValueError(f"incomplete MMCSS timings in block {i}")
                    revert, stop = float(row["revert_us"]), float(row["plugin_stop_us"])
                    if (not all(math.isfinite(x) and x >= 0 for x in (revert, stop))
                            or (row["retained"] == "1" and revert)
                            or revert + stop > float(row["detach_us"]) + 1e-8
                            or (not boundary and (revert or stop))):
                        raise ValueError(f"invalid detach counters in block {i}")
        if automated and row.get("param_events") != ("96" if i in ((7, 31) if loop else (255, 511)) else "0"):
            raise ValueError(f"invalid automation count in block {i}")
        rollback = stage > 0 and recovered and (not loop or stage % 2 == 0)
        shift = 5 * ((stage + 1) // 2) % 16 if loop else (0 if recovered else 5 * stage)
        if recovered and row.get("recovered") != str(int(rollback)):
            raise ValueError("incorrect recovery boundary")
        if reroute and row.get("route_shift") != str(shift):
            raise ValueError(f"invalid route shift in block {i}")
        if tracks:
            phase = i % 32
            expected = (48, 16, 16, 32, 16)[phase] if phase < 5 else (3 if 6 <= phase <= 21 else 0)
            if row.get("track_events") != str(expected):
                raise ValueError(f"invalid merged event count in block {i}")
        if pedals and row.get("pedal_phase") != str(i % 32):
            raise ValueError(f"invalid pedal phase in block {i}")
        if (sliced or periodic) and row.get(field) != rows[0][field]:
            raise ValueError(f"changed frame setting in block {i}")
        frames, pad = int(row["frames"]), int(row["padding"])
        if mixing:
            if (row.get("mix_sources") != "3" or row.get("mix_frame") != str(mix_frame)
                    or any(row.get(key) in (None, "") for key in mix_fields)):
                raise ValueError(f"invalid mix clock or inputs in block {i}")
            wait, cpu = float(row["mix_wait_us"]), float(row["mix_cpu_us"])
            if (not all(math.isfinite(x) and x >= 0 for x in (wait, cpu))
                    or (cpu and i != count-1)):
                raise ValueError(f"invalid mix timing in block {i}")
            if controlled:
                if faded and row.get("mute_fade_frames") != "128":
                    raise ValueError(f"invalid mute fade length in block {i}")
                # The last mute starts at 2655 and reaches zero on its final frame.
                silent_start = 2655 + (127 if faded else 0)
                # Count event timestamps and the intersection of the three mute intervals.
                offsets = (128, 479, 512, 1920, 2655, 3424, 3841, 3841, 6976, 8192, 8192, 8192)
                control_frame = mix_frame
                if seeking:
                    targets = (0, 530, 530, 3444, 8250, 6976, 2690, 3841)
                    region, offset = divmod(i % 32, 4)
                    control_frame = targets[region] + offset * 480
                    if frames != 480 or row.get("automation_frame") != str(control_frame):
                        raise ValueError(f"wrong automation frame in packet {i}")
                end = control_frame + frames
                if not 0 < frames <= 8192:
                    raise ValueError("invalid mix length")
                if variable:
                    pattern = (1, 63, 64, 127, 128, 97, 255, 256)
                    remaining = frames
                    index = (mix_frame // 480) % len(pattern)
                    before = len(widths)
                    while remaining:
                        width = min(pattern[index % len(pattern)], remaining, limit)
                        widths.append(width)
                        remaining -= width
                        index += 1
                    if row.get("mix_blocks") != str(len(widths)-before):
                        raise ValueError(f"invalid variable block count in packet {i}")
                pan_count = changes = muted = 0
                for cycle in range(control_frame // 15360, (end - 1) // 15360 + 1):
                    base = cycle * 15360
                    if panning:
                        pan_count += sum(control_frame <= base + t < end for t in
                                         (127, 479, 512, 3841, 6976, 8192, 8192, 8192))
                    changes += sum(control_frame <= base + t < end for t in offsets)
                    muted += max(0, min(end, base + 3424) - max(control_frame, base + silent_start))
                if (row.get("mix_controls") != str(changes)
                        or row.get("all_muted_frames") != str(muted)
                        or (muted == frames and float(row["peak"]) != 0)):
                    raise ValueError(f"invalid mix automation in block {i}")
                if panning:
                    if (row.get("pan_events") != str(pan_count)
                            or any(row.get(k) in (None, "") for k in pan_fields)):
                        raise ValueError(f"invalid pan trace in block {i}")
                    left, right = float(row["left_peak"]), float(row["right_peak"])
                    phase = control_frame % 15360
                    if (not all(math.isfinite(v) and v >= 0 for v in (left, right))
                            or max(left, right) != float(row["peak"])
                            or (606 <= phase and phase + frames <= 3424 and right != 0)
                            or (7103 <= phase and phase + frames <= 8192 and left != 0)):
                        raise ValueError(f"invalid stereo peaks in block {i}")
            mix_frame += frames
        interval, process, submit, peak = (float(row[k]) for k in
                                         ("interval_us", "process_us", "submit_us", "peak"))
        if (divmod(i, count) != (int(row["pass"]), int(row["block"]))
                or not 0 < frames <= capacity <= 8192 or frames + pad != capacity
                or not all(math.isfinite(x) and x >= 0 for x in (interval, process, submit, peak))
                or process > submit or (i % count == 0 and (interval != 0 or (peak == 0) != reroute))
                or (reroute and i % count == count - 1 and peak == 0)):
            raise ValueError(f"invalid block {i}")
        if extended:
            if not extra.issubset(row) or any(row[k] is None for k in extra):
                raise ValueError(f"incomplete counters in block {i}")
            elapsed = float(row["pad_to_release_us"])
            ticks = int(row["thread_cycles"])
            if (row["mmcss"] not in ("0", "1") or row["mmcss"] != rows[0]["mmcss"]
                    or not process <= elapsed <= submit or not 0 <= ticks < 2**64):
                raise ValueError(f"invalid counters in block {i}")
            # Positive padding can run out before submission. Empty at entry is separate.
            if pad:
                margins.append(pad * 1e6 / 48000 - elapsed)
            cycles.append(ticks)
        elif extra.intersection(row):
            raise ValueError("mixed CSV versions")
        groups[frames].append(row)
    if parallel:
        for peer in peers:
            completed = [int(row[peer]) for row in rows[count-1::count]]
            print(peer, "passes", len(completed), "min", min(completed), "total", sum(completed))
    if loop:
        if split:
            transitions = rows[count::count]
            print("retained", rows[0]["retained"])
            for key in ("restart_us", "revert_us", "plugin_stop_us", "transfer_us"):
                print(key, summarize(transitions, key), "over 10 ms",
                      sum(float(x[key]) > 10000 for x in transitions))
        for offset, label in ((1, "rotation"), (2, "rollback")):
            starts = rows[offset*count::2*count]
            print(label, len(starts), "restart_us median/p99/max", summarize(starts, "restart_us"),
                  "transfer_us", summarize(starts, "transfer_us"))
            worst = max(starts, key=lambda row: float(row["restart_us"]))
            print("restarts over 10 ms", sum(float(x["restart_us"]) > 10000 for x in starts),
                  "slowest pass", worst["pass"], *(f"{k}={float(worst[k]):.3f}" for k in phases))
        print("wait_us median/p99/max", summarize(rows, "wait_us"),
              "total thread_cpu_us", math.fsum(float(x["pass_cpu_us"]) for x in rows))
    elif timed:
        print("restart_us", rows[count]["restart_us"], "transfer_us", rows[count]["transfer_us"])
        print("wait_us median/p99/max", summarize(rows, "wait_us"))
        for start in (0, count):
            section = rows[start:start+count]
            print("pass", start // count, "thread_cpu_us", section[-1]["pass_cpu_us"],
                  "total_wait_us", round(math.fsum(float(x["wait_us"]) for x in section), 3))
    if reroute and not loop:
        for start in (0, count):
            section = rows[start:start+count]
            print("route shift", section[0]["route_shift"], "frames",
                  sum(int(x["frames"]) for x in section), "process_us", summarize(section, "process_us"))
    if tracks:
        if any(float(rows[i]["peak"]) == 0 for i in range(0, count, 32)):
            raise ValueError("silent track cycle")
        print("shared tracks 16, merged events", sum(int(x["track_events"]) for x in rows),
              "stereo frames", sum(int(x["frames"]) for x in rows))
    if pedals:
        if any(float(rows[i]["peak"]) == 0 for i in range(0, count, 32)):
            raise ValueError("silent pedal cycle")
        print("CC66 cycles", count // 32, "stereo frames", sum(int(x["frames"]) for x in rows))
    if sliced:
        calls = sum((int(x["frames"]) + limit - 1) // limit for x in rows)
        if variable:
            calls = len(widths)
            print("variable mix blocks", calls, "frames", min(widths), "to", max(widths))
        if mixing:
            calls *= 3
            if controlled:
                print("mix controls", sum(int(x["mix_controls"]) for x in rows),
                      "all muted frames", sum(int(x["all_muted_frames"]) for x in rows))
            if panning:
                print("pan events", sum(int(x["pan_events"]) for x in rows),
                      "left/right peaks", *(max(float(x[k]) for x in rows) for k in pan_fields[1:]))
            print("3 synchronized sources, peak", max(float(row["peak"]) for row in rows))
            print("thread_cpu_us", rows[-1]["mix_cpu_us"], "wait_us median/p99/max",
                  summarize(rows, "mix_wait_us"))
        print("CLAP slice limit", limit, "calls", calls, "timings per WASAPI packet")
    if periodic:
        print("shared engine frames", limit)
    if sustained:
        frames_total = sum(int(row["frames"]) for row in rows)
        print("frames", frames_total, "rendered seconds", round(frames_total / 48000, 6),
              "silent blocks", sum(float(row["peak"]) == 0 for row in rows))
        print("first_block process_us over_span zero_padding")
        for start in range(0, count, 1000):
            chunk = rows[start:start + 1000]
            print(start, summarize(chunk, "process_us"),
                  sum(float(x["process_us"]) > int(x["frames"]) * 1e6 / 48000 for x in chunk),
                  sum(int(x["padding"]) == 0 for x in chunk))
    if extended:
        worst = max(rows, key=lambda x: float(x["process_us"]))
        peers = groups[int(worst["frames"])]
        print("mmcss", rows[0]["mmcss"], "positive padding exhausted (estimate)",
              sum(x <= 0 for x in margins), "minimum margin us",
              round(min(margins), 3) if margins else "n/a")
        print("cycles median/p99/max", statistics.median(cycles),
              sorted(cycles)[(99 * len(cycles) - 1) // 100], max(cycles))
        print("slowest pass/block/frames/cycles", worst["pass"], worst["block"],
              worst["frames"], worst["thread_cycles"], "same-width median cycles",
              statistics.median(int(x["thread_cycles"]) for x in peers))
    print("frames count zero_padding process_us submit_us process_over submit_over")
    for width, group in [*sorted(groups.items()), ("all", rows)]:
        print(width, len(group), sum(int(x["padding"]) == 0 for x in group),
              *(summarize(group, k) for k in ("process_us", "submit_us")),
              *(sum(float(x[k]) > int(x["frames"]) * 1e6 / 48000 for x in group)
                for k in ("process_us", "submit_us")))
    print("interval_us", summarize([x for x in rows if int(x["block"])], "interval_us"))


if __name__ == "__main__":
    for path in sys.argv[1:] or ["wasapi.csv"]:
        print(path)
        with open(path, newline="", encoding="ascii") as source:
            analyze(list(csv.DictReader(source)))
