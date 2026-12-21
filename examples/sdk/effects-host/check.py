# SPDX-License-Identifier: MIT
"""Validate a complete host trace and keep queue observations separate from DSP time."""
import csv
import math
from statistics import median
from pathlib import Path
import sys


CLOCK_FIELDS = {"clock_hz", "position", "qpc_100ns"}


def clock_report(rows, hz):
    """Return clock intervals, never infer missing samples from padding."""
    fields = set(rows[0])
    if fields == {"hz", "capacity", "period_100ns", "start", "frames", "queued",
                  "parts", "dsp_us", "service_us", "gap_us", "forced"}:
        return None  # Original traces contain no audio clock.
    if not CLOCK_FIELDS <= fields:
        raise ValueError("Incomplete clock columns")

    def counter(row, key):
        value = row.get(key)
        if not value or not value.isascii() or not value.isdecimal() or int(value) >= 2**64:
            raise ValueError(f"Invalid {key}")
        return int(value)

    freq = counter(rows[0], "clock_hz")
    if not freq:
        raise ValueError("Zero clock frequency")
    positions, stamps = [], []
    for r in rows:
        if counter(r, "clock_hz") != freq:
            raise ValueError("Clock frequency changed")
        position = counter(r, "position")
        stamp = counter(r, "qpc_100ns")
        if positions and (position < positions[-1] or stamp < stamps[-1]):
            raise ValueError("Clock moved backwards")
        positions.append(position)
        stamps.append(stamp)
    if positions[-1] == positions[0] or stamps[-1] == stamps[0]:
        raise ValueError("No clock progress")

    def interval(i, j):
        ticks = stamps[j] - stamps[i]
        units = positions[j] - positions[i]
        # Subtract as integers before conversion, including large QPC origins.
        residual = (ticks*freq - units*10_000_000)*hz / (freq*10_000_000)
        return ticks/10_000, units*hz/freq, residual

    result = []
    for i, row in enumerate(rows):
        if int(row["queued"]) or not i:
            continue
        j = next((k for k in range(i+1, len(rows)) if stamps[k]-stamps[i] >= 2_000_000), None)
        # Keep the pre-gap anchor fixed. A second starvation contaminates the window.
        later = None if j is None or any(int(r["queued"]) == 0 for r in rows[i+1:j+1]) else interval(i-1,j)
        result.append((int(row["start"]), interval(i-1,i), later))
    return freq, interval(0,len(rows)-1), result


def feedback_peak(hz, lag, first):
    """Reconstruct the left send over the preceding period. Right is -L/2."""
    history = [0.0]*lag
    for i in range(min(first, 5*hz-4*lag)):
        if i < hz//2:
            gain = max(0, min(128, 158-i))/128
        elif i <= hz:
            gain = min(256, i-hz//2+1)/256
        else:
            gain = .25 + .75*max(0, min(64, i-4*hz-6))/64
        history[i % lag] = .5*(gain*math.sin(math.tau*997*i/hz) + history[i % lag])
    for i in range(5*hz-4*lag, first):
        history[i % lag] *= .5
    return .5*max(map(abs, history))


CPU_FIELDS = ("cpu_begin_100ns", "cpu_end_100ns", "cycles_begin", "cycles_end")


def cpu_report(rows, hz, report=print):
    """Thread accounting can be coarse. Never infer off-CPU time by subtraction."""
    last_cpu = last_cycles = 0
    ticks, cycles = [], []
    for row in rows:
        values = [row.get(k) for k in CPU_FIELDS]
        if not all(v and v.isascii() and v.isdecimal() and int(v) < 2**64 for v in values):
            raise ValueError("Invalid CPU counters")
        start, end, first, final = map(int, values)
        if not last_cpu <= start <= end or not last_cycles <= first <= final:
            raise ValueError("Thread counters moved backwards")
        last_cpu, last_cycles = end, final
        ticks.append(end-start)
        cycles.append(final-first)
    if not any(cycles):
        raise ValueError("No thread cycle progress")
    step = min((t for t in ticks if t), default=None)
    report(f"CPU zero deltas={ticks.count(0)}/{len(rows)}, min positive delta (100 ns)={step}, "
           f"cycles={sum(cycles)}")
    for r, t, c in zip(rows, ticks, cycles):
        if float(r["dsp_us"])*hz > int(r["frames"])*1e6:
            report(f"overrun at {r['start']}, frames={r['frames']}, DSP={r['dsp_us']} us, "
                   f"CPU delta (100 ns)={t}, cycles={c}")
    # Normalize elapsed time by packet duration before selecting the worst case.
    peak = max(range(len(rows)), key=lambda i: float(rows[i]["dsp_us"])/int(rows[i]["frames"]))
    packet = rows[peak]
    peers = [c for r, c in zip(rows, cycles) if r["frames"] == packet["frames"]]
    report(f"max budget fraction at {packet['start']}, DSP={packet['dsp_us']} us, "
           f"budget={int(packet['frames'])*1e6/hz:.3f} us, CPU delta (100 ns)={ticks[peak]}, "
           f"cycles={cycles[peak]}, same-size median={median(peers)} (n={len(peers)})")
    return dict(zero=ticks.count(0), step=step, cycles=sum(cycles), peak_cycles=cycles[peak],
                peak_ticks=ticks[peak], median_cycles=median(peers))


def read_trace(path):
    with Path(path).open(encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if len(set(reader.fieldnames or [])) != len(reader.fieldnames or []) or any(None in r for r in rows):
            raise ValueError("Duplicate or extra columns")
    if not rows:
        raise ValueError("No packets")
    return rows


def summarize(path, delayed=False, *, repeat=False, advance=False, feedback=False, continuous=False):
    result = validate_trace(path, read_trace(path), delayed, repeat=repeat, advance=advance,
                            feedback=feedback, continuous=continuous)
    return result["empty"]


def validate_trace(path, rows, delayed=False, *, repeat=False, advance=False, feedback=False,
                   continuous=False, report=print, profile=False):
    hz, capacity, period = (int(rows[0][key]) for key in ("hz", "capacity", "period_100ns"))
    if hz not in (44100, 48000) or min(capacity, period) <= 0:
        raise ValueError("Invalid stream")
    if profile != bool(set(CPU_FIELDS).intersection(rows[0])):
        raise ValueError("CPU traces require --cpu and all four counters")
    if sum((delayed, repeat, advance, feedback, continuous)) > 1:
        raise ValueError("Choose one delay schedule")
    length = (30 if continuous else 5)*hz
    phases = {"wait_us", "acquire_us", "release_us"}
    timed = phases <= set(rows[0])
    if (continuous or phases.intersection(rows[0])) and not timed:
        raise ValueError("Missing timing phases")
    advance = advance or feedback
    repeat = repeat or advance
    recovery = {"skipped", "catchup_parts", "catchup_us"}
    has_recovery = recovery <= set(rows[0])
    if (advance or continuous or recovery & set(rows[0])) and not has_recovery:
        raise ValueError("Incomplete recovery evidence")
    schedule = (hz, 2*hz, 4*hz) if repeat else (hz,) if delayed else ()
    echo_fields = {"echo_frames", "resume_wet_peak"}
    if (repeat or continuous) and not (CLOCK_FIELDS | echo_fields) <= set(rows[0]):
        raise ValueError("Replay requires clock and echo evidence")
    if echo_fields & set(rows[0]) and not echo_fields <= set(rows[0]):
        raise ValueError("Incomplete echo columns")
    peaks = {}
    pos = cursor = empty = late = service_late = low = 0
    times, gaps, forced = [], [], 0
    widths = (1, 7, 64, 127, 257, 512)
    def partition(count, index):
        while count:
            count -= min(count, widths[index % len(widths)])
            index += 1
        return index

    hidden = hidden_parts = 0
    recoveries = []
    for r in rows:
        if tuple(int(r[k]) for k in ("hz", "capacity", "period_100ns")) != (hz, capacity, period):
            raise ValueError("Stream changed")
        if int(r.get("feedback_permille", "0")) != (500 if feedback or continuous else 0):
            raise ValueError("Wrong feedback setting")
        n, queued = int(r["frames"]), int(r["queued"])
        due = forced < len(schedule) and pos >= schedule[forced]
        if has_recovery:
            skipped, parts = int(r["skipped"]), int(r["catchup_parts"])
            elapsed = float(r["catchup_us"])
            if not math.isfinite(elapsed) or not 0 <= elapsed <= float(r["gap_us"]):
                raise ValueError("Invalid catch-up time")
            if advance and due:
                count = (hz*(50,125,175)[forced]+500)//1000
                if skipped != count or pos+skipped >= 5*hz:
                    raise ValueError("Incorrect source advance")
                end = partition(skipped, cursor)
                if end-cursor != parts:
                    raise ValueError("Incorrect recovery partition")
                recoveries.append((pos, pos+skipped, elapsed))
                pos += skipped
                hidden += skipped
                hidden_parts += parts
                cursor = end
            elif skipped or parts or elapsed:
                raise ValueError("Unexpected catch-up")
        if int(r["start"]) != pos or not 0 <= queued < capacity or n != min(capacity-queued, length-pos) or n <= 0:
            raise ValueError("Invalid packet or gap")
        first = cursor
        cursor = partition(n, cursor)
        if cursor-first != int(r["parts"]):
            raise ValueError("Partition mismatch")
        pos += n
        dsp, service = float(r["dsp_us"]), float(r["service_us"])
        if not 0 <= dsp <= service or not math.isfinite(service):
            raise ValueError("Invalid timing")
        gap, flag = float(r["gap_us"]), int(r["forced"])
        if not math.isfinite(gap) or gap < 0 or flag not in (0, 1):
            raise ValueError("Invalid service gap")
        if timed:
            wait, acquire, release = (float(r[k]) for k in ("wait_us", "acquire_us", "release_us"))
            if not all(math.isfinite(v) and v >= 0 for v in (wait, acquire, release)):
                raise ValueError("Invalid timing phase")
            # Each reported duration is rounded independently to 0.001 us.
            if wait > gap or abs(acquire+dsp+release-service) > .002001:
                raise ValueError("Inconsistent timing phases")
            if not queued or service > period/10:
                report(f"  source={pos-n}, queued={queued}, gap={gap:.3f}, wait={wait:.3f}, "
                      f"acquire={acquire:.3f}, DSP={dsp:.3f}, release={release:.3f} us")
        if bool(flag) != due:
            raise ValueError("Unexpected stall position")
        if "echo_frames" in r:
            lag = int(r["echo_frames"])
            peak = float(r["resume_wet_peak"])
            if lag != ((hz+4)//8 if repeat or continuous else 0):
                raise ValueError("Wrong echo length")
            if feedback and flag:
                if pos-n+lag > 5*hz or not math.isclose(
                        peak, feedback_peak(hz, lag, pos-n), abs_tol=2e-6):
                    raise ValueError("Wrong feedback history at resume")
                peaks[pos-n] = peak
            elif repeat and flag:
                # Before the first stall gain is unity, then one quarter.
                # A packet may straddle the gain event. Require the known
                # pre-event peak only if at least 10 ms of that history remains.
                expected = .25 if forced == 0 or (advance and forced == 2) else .0625
                history = schedule[forced] - (pos-n-lag)
                # After a 175 ms skip the entire echo comes from after the
                # final ramp. A 125 ms skip begins at quarter gain.
                if advance and forced in (1, 2) and not math.isclose(peak, expected, abs_tol=.0001):
                    raise ValueError("Wrong gain after source advance")
                if not .01 < peak <= .25 or pos-n+lag > 5*hz or (
                        history >= hz//100 and (peak < expected-.0001 or
                            (forced != 2 or pos-n <= schedule[forced]+7) and peak > expected+.0001)):
                    raise ValueError("Missing or invalid echo at resume")
                peaks[pos-n] = peak
            elif peak != 0:
                raise ValueError("Unexpected echo witness")
        if flag:
            if pos-n < hz or queued or gap <= capacity*1e6/hz:
                raise ValueError("Delayed packet did not expose starvation")
            forced += 1
        if not queued:
            gaps.append(round(gap, 1))
        times.append(dsp)
        empty += queued == 0
        late += dsp > n * 1e6 / hz
        service_late += service > period / 10
        low += queued > 0 and service > queued * 1e6 / hz
    if forced != len(schedule):
        raise ValueError("Unexpected delay marker count")
    if pos != length:
        raise ValueError("Truncated trace")
    if profile:
        cpu_report(rows, hz, report)
    if continuous:
        report(f"capacity={capacity} frames, max wait={max(float(r['wait_us']) for r in rows):.3f} us")
    if advance:
        report(f"source={pos}, submitted={pos-hidden}, replayed={hidden}, replay blocks={hidden_parts}")
        for begin, end, elapsed in recoveries:
            report(f"  [{begin},{end}) catch-up={elapsed:.3f} us")
    p99 = sorted(times)[math.ceil(.99*len(times))-1]
    report(f"{path}: {hz} Hz, {pos-hidden} frames, {len(rows)} packets, {cursor-hidden_parts} DSP blocks, "
          f"p99={p99:.3f} us, max={max(times):.3f} us, "
          f"DSP>packet={late}, service>period={service_late}, service>positive padding={low}, empty={empty}, gaps_us={gaps}, forced={forced}")
    clocks = clock_report(rows, hz)
    if clocks is not None:
        freq, total, windows = clocks
        report(f"clock={freq} units/s, first-to-last QPC={total[0]:.4f} ms, device={total[1]:.3f} frames")
        for start, immediate, later in windows:
            if start in peaks:
                report(f"  retained wet peak={peaks[start]:.6f}")
            settled = "unavailable" if later is None else f"{later[2]:.3f} frames"
            report(f"  source={start} QPC={immediate[0]:.4f} ms, device={immediate[1]:.3f} frames, "
                  f"QPC minus device={immediate[2]:.3f} frames, after >=200 ms={settled}")
    return dict(packets=len(rows), empty=empty, dsp_p99_us=f"{p99:.3f}",
                dsp_over_packet=late, service_over_period=service_late, service_over_padding=low)


def check_ping_both(rows, seek=False, change=False, reverse=False):
    """Sum past sends with their feedback products and today's output mix."""
    change = change or reverse
    seek = seek or change
    count = 25 if reverse else 22 if change else 18 if seek else 36
    if len(rows) != 2*count:
        raise ValueError("Incomplete simultaneous automation trace")
    for i, row in enumerate(rows):
        hz = (44100, 48000)[i//count]
        lag = (hz+4)//8
        down, reveal, drop, back = hz-64, hz+2*lag-64, 2*hz+lag-64, 3*hz-64
        if seek:
            targets = (down, down+31, hz, hz+lag, reveal+31, hz+2*lag, hz+3*lag,
                       drop+31, drop+32, drop+48, drop+63, drop+64, back+31, 3*hz,
                       hz+2*lag, 0, 257, 5*hz-1)
            if change:
                sw = hz+2*lag-32
                targets = (sw-1, sw, sw+31, sw+32, sw+63, sw+64, hz+3*lag, hz+4*lag,
                           drop-1, drop, drop+31, drop+32, drop+63, drop+64, back, back+31,
                           back+63, 3*hz, sw+32, 0, 257, 5*hz-1)
                if reverse:
                    targets = (sw-1, sw, sw+31, sw+32, sw+33, sw+47, sw+48, sw+49, sw+110,
                               sw+111, sw+112, hz+4*lag, drop-1, drop, drop+15, drop+16,
                               drop+17, drop+78, drop+79, drop+80, sw+32, drop+16, 0, 257, 5*hz-1)
            index = i % count
            at = targets[index]
            start = targets[index-1]+257 if index else 0
            replayed = at if at < start else at-start
            end = min(at+257, 5*hz)
            fields = ("hz", "from", "target", "replayed", "frames", "meter_end")
            if tuple(int(row[k]) for k in fields) != (hz, start, at, replayed, end-at, end):
                raise ValueError(f"Wrong seek interval at row {i+1}")
        else:
            starts = (down, hz+lag, reveal, drop, drop+32, back)
            at = starts[i//6%6]+(-1, 0, 31, 32, 63, 64)[i%6]
            if (int(row["hz"]), int(row["at"])) != (hz, at):
                raise ValueError("Wrong simultaneous automation position")

        def controls(t):
            def ramp(start):
                return min(1., max(0., (t-start+1)/64))
            wet = .5-.5*ramp(down)+ramp(reveal)-.75*ramp(drop+32)+.25*ramp(back)
            feedback = .5+.25*ramp(down)-.75*ramp(drop)+.5*ramp(back)
            return wet, feedback

        def taps(t, spacing):
            wet, _ = controls(t)
            levels = [0., 0.]
            product = 1.
            for tap, onset in enumerate(range(t, -1, -spacing)):
                weight = product*wet if tap else 1-wet
                if onset == hz:
                    levels[tap%2] += .5*weight
                if 2*hz-64 <= onset < 3*hz:
                    levels[1-tap%2] -= .25*weight
                if tap:
                    product *= controls(onset)[1]
            return levels

        def long_mix(t):
            if reverse:
                # Closed-form slopes from the last reached weights, independent of SDK events.
                def steps(start, limit):
                    return min(limit, max(0, t-start+1))
                return (steps(sw, 32)/64 - steps(sw+32, 16)/128
                        + 5*steps(sw+48, 64)/512 - steps(drop, 16)/64
                        + steps(drop+16, 64)/256)
            if t < drop:
                fraction = (t-(hz+2*lag)+33)/64
            elif t < back:
                fraction = (drop+63-t)/64
            else:
                fraction = (t-back+1)/64
            return min(1., max(0., fraction))

        def stereo(t):
            short = taps(t, lag)
            if not change:
                return short
            x = long_mix(t)
            return [(1-x)*a+x*b for a, b in zip(short, taps(t, 2*lag))]

        if change and float(row["long_mix"]) != long_mix(at):
            raise ValueError(f"Wrong delay blend at row {i+1}")
        pair = ("last_left", "last_right") if seek else ("next_left", "next_right")
        keys = ("wet", "feedback", "left", "right", *pair)
        for key, value in zip(keys, (*controls(at), *stereo(at), *stereo(end-1 if seek else at+lag))):
            if not math.isclose(float(row[key]), value, rel_tol=0, abs_tol=5e-8):
                raise ValueError(f"Wrong {key} at row {i+1}")
    return len(rows)


def check_ping_returns(rows):
    """Sum dry and earlier taps. The current feedback affects the next return."""
    if len(rows) != 36:
        raise ValueError("Incomplete feedback schedule")
    for i, row in enumerate(rows):
        hz = (44100, 48000)[i//18]
        lag = (hz+4)//8
        starts = (hz-64, 2*hz-32, 3*hz+4*lag-32)
        at = starts[i//6%3] + (-1, 0, 31, 32, 63, 64)[i%6]
        if (int(row["hz"]), int(row["at"])) != (hz, at):
            raise ValueError("Unexpected feedback position")

        def amount(t):
            def ramp(start):
                return min(1., max(0., (t-start+1)/64))
            return .5-.5*ramp(starts[0])+.75*ramp(starts[1])-.5*ramp(starts[2])

        def stereo(t):
            result = [0., 0.]
            weight = .5
            for tap, onset in enumerate(range(t, -1, -lag)):
                if onset < 3*hz:
                    result[tap%2] += .25*weight
                    result[1-tap%2] -= .125*weight
                if tap:
                    weight *= amount(onset)
            return result

        keys = ("feedback", "left", "right", "next_left", "next_right")
        for key, expected in zip(keys, (amount(at), *stereo(at), *stereo(at+lag))):
            if not math.isclose(float(row[key]), expected, abs_tol=5e-8, rel_tol=0):
                raise ValueError(f"Wrong {key} at row {i+1}")
    return len(rows)


def check_ping_mix(rows):
    """Sum alternating taps using the mix at output, never at the input onset."""
    if len(rows) != 38:
        raise ValueError("Incomplete mix schedule")
    for i, row in enumerate(rows):
        hz = (44100, 48000)[i//19]
        lag = (hz+4)//8
        start = hz+lag-32
        at = (hz-65, hz-64, hz-33, hz-1, hz, start-1, start, start+31,
              start+32, start+63, start+64, hz+2*lag, 2*hz, 2*hz+lag,
              3*hz-65, 3*hz-64, 3*hz-33, 3*hz-1, 3*hz)[i%19]
        if (int(row["hz"]), int(row["at"])) != (hz, at):
            raise ValueError("Unexpected mix position")
        def ramp(first):
            return min(1., max(0., (at-first+1)/64))
        wet = .5 - .5*ramp(hz-64) + ramp(start) - .5*ramp(3*hz-64)
        def source(frame):
            return (.25 if frame < hz else .5 if frame == hz else 0.,
                    -.125 if frame >= 2*hz else 0.)
        levels = [(1-wet)*x for x in source(at)]
        for tap, onset in enumerate(range(at-lag, -1, -lag), 1):
            for ch, x in enumerate(source(onset)):
                levels[ch ^ (tap%2)] += wet*x*.5**(tap-1)
        for key, value in zip(("wet", "in_left", "in_right", "left", "right"),
                              (wet, *source(at), *levels)):
            if not math.isclose(float(row[key]), value, rel_tol=0, abs_tol=5e-8):
                raise ValueError(f"Wrong {key} at row {i+1}")
    return len(rows)


def check_ping_redirect(rows):
    """Reconstruct gain frame by frame, then sum taps at their original levels."""
    if len(rows) != 252:
        raise ValueError("Incomplete redirect schedule")
    for i, row in enumerate(rows):
        hz = (44100, 48000)[i//126]
        side = i//63 % 2
        offset = (0, 1, 31)[i//21 % 3]
        wrap = i//7 % 3+1
        lag = (hz+4)//8
        span = lag+1
        at = wrap*span+offset+(-1, 0, 1, 14, 15, 16, lag)[i%7]
        fields = ("hz", "side", "offset", "wrap", "at")
        if tuple(int(row[k]) for k in fields) != (hz, side, offset, wrap, at):
            raise ValueError(f"Wrong redirect position at row {i+1}")
        if i%21 == 0:
            dry = []
            level, delta, remaining = .5, 0., 0
            for frame in range(4*span):
                f = frame % span
                if f == span-32:
                    delta, remaining = (.125-level)/64, 64
                elif frame >= span and f == offset:
                    delta, remaining = (.5-level)/16, 16
                if remaining:
                    level += delta
                    remaining -= 1
                dry.append(level)
            dry.extend([0.]*lag)
        levels = [0., 0.]
        for tap, onset in enumerate(range(at, -1, -lag)):
            levels[side ^ (tap%2)] += dry[onset]*.5**max(1, tap)
        for key, expected in zip(("dry", "left", "right"), (dry[at], *levels)):
            if not math.isclose(float(row[key]), expected, rel_tol=0, abs_tol=1e-9):
                raise ValueError(f"Wrong {key} at row {i+1}")
    return len(rows)


def check_ping_automation(rows):
    """Reconstruct every overlapping tap from the gain at its original onset."""
    if len(rows) != 420:
        raise ValueError("Incomplete automation schedule")
    for i, row in enumerate(rows):
        hz = (44100, 48000)[i//210]
        side = i//105 % 2
        lag = (hz+4)//8
        span = lag-1+i//35%3
        wrap = i//5%7+1
        at = wrap*span + (-1, 0, 31, 32, span//2)[i%5]
        if tuple(int(row[k]) for k in ("hz", "side", "span", "wrap", "at")) != (
                hz, side, span, wrap, at):
            raise ValueError(f"Wrong automation position at row {i+1}")

        def dry(frame):
            # Relative to the nearest wrap, the fade occupies [-32, 32).
            boundary = (frame+(span-1)//2)//span
            offset = frame-boundary*span
            if not boundary or offset < -32 or frame%span == span//2:
                return .5
            return .5 - .375*min(64, offset+33)/64

        levels = [0., 0.]
        for tap, onset in enumerate(range(at, -1, -lag)):
            levels[side ^ (tap%2)] += dry(onset)*.5**max(1, tap)
        # A loop one frame longer than the delay already has a return on
        # its last frame, before the next reset. No older pass can contribute.
        reset = .5*dry(at-lag) if at%span >= lag else 0.
        for field, expected in zip(("dry", "left", "right", "reset_wet"), (dry(at), *levels, reset)):
            if not math.isclose(float(row[field]), expected, rel_tol=0, abs_tol=1e-9):
                raise ValueError(f"Incorrect {field} at row {i+1}")
    return len(rows)


def check_ping_loop(rows):
    """Sum the discrete echoes of each input impulse, including overlaps."""
    if len(rows) != 128:
        raise ValueError("Incomplete loop schedule")
    for i, r in enumerate(rows):
        hz = (44100, 48000)[i//64]
        lag = (hz+4)//8
        side, lap = i//32 % 2, i%8+1
        span = (lag-1, lag, lag+1, 4*lag+37)[i//8 % 4]
        at = lap*span-1+lag
        fields = ("hz", "side", "span", "lag", "pass", "at")
        if tuple(int(r[k]) for k in fields) != (hz, side, span, lag, lap, at):
            raise ValueError(f"Unexpected loop position at row {i+1}")
        levels = [0., 0.]
        for hit in range(span-1, 8*span, span):
            tap, offset = divmod(at-hit, lag)
            if tap >= 0 and not offset:
                levels[side ^ (tap%2)] += .5**(1+max(1, tap))
        if [float(r["left"]), float(r["right"])] != levels:
            raise ValueError(f"Incorrect echo sum at row {i+1}")
        if float(r["reset_wet"]) != (.25 if lap == 8 else 0):
            raise ValueError(f"Incorrect reset control at row {i+1}")
    return len(rows)


def check_ping_seek(rows):
    """Predict the first resumed sample by summing discrete impulse returns."""
    if len(rows) != 48:
        raise ValueError("Incomplete seek schedule")
    for i, row in enumerate(rows):
        hz = (44100, 48000)[i//24]
        side = i//12 % 2
        lag = (hz+4)//8
        hit, second = hz-1, 4*hz+38
        targets = (hit+lag-1, hit+lag, hit+lag+1, hit+2*lag, hit+5*lag,
                   4*hz+7, second, second+lag, second+3*lag, hit+lag, 0, second+2*lag)
        step = i % len(targets)
        target = targets[step]
        start = targets[step-1]+257 if step else 0
        replay = target if target < start else target-start
        fields = ("hz", "side", "from", "target", "replayed", "frames", "meter_end")
        if tuple(int(row[k]) for k in fields) != (hz, side, start, target, replay, 257, target+257):
            raise ValueError(f"Incorrect seek or history at row {i+1}")
        levels = [0., 0.]
        for onset, gain in ((hit, 1.), (second, .25+.75*32/64)):
            tap, offset = divmod(target-onset, lag)
            if tap >= 0 and not offset:
                levels[side ^ (tap % 2)] += gain * .5**max(1, tap)
        if [float(row["left"]), float(row["right"])] != levels:
            raise ValueError(f"Incorrect return at row {i+1}")
    return len(rows)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-time-reverse":
        print(check_ping_both(read_trace(sys.argv[2]), reverse=True), "reversed crossfade seeks verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-time-seek":
        print(check_ping_both(read_trace(sys.argv[2]), change=True), "delay time seeks verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-both-seek":
        print(check_ping_both(read_trace(sys.argv[2]), seek=True), "combined seeks verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-both":
        print(check_ping_both(read_trace(sys.argv[2])), "combined positions and returns verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-returns":
        print(check_ping_returns(read_trace(sys.argv[2])), "feedback positions and next returns verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-mix":
        print(check_ping_mix(read_trace(sys.argv[2])), "mix positions verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-redirect":
        print(check_ping_redirect(read_trace(sys.argv[2])), "redirect positions verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-automation":
        print(check_ping_automation(read_trace(sys.argv[2])), "automated positions verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-loop":
        print(check_ping_loop(read_trace(sys.argv[2])), "loop positions verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--ping-seek":
        print(check_ping_seek(read_trace(sys.argv[2])), "seek positions verified")
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--cpu":
        rows = read_trace(sys.argv[2])
        validate_trace(sys.argv[2], rows, continuous=True, profile=True)
        sys.exit(0)
    if len(sys.argv) == 3 and sys.argv[1] in ("--repeat", "--advance", "--feedback", "--continuous"):
        summarize(sys.argv[2], repeat=sys.argv[1]=="--repeat", advance=sys.argv[1]=="--advance",
                  feedback=sys.argv[1]=="--feedback", continuous=sys.argv[1]=="--continuous")
        sys.exit(0)
    if len(sys.argv) not in (2, 3):
        raise SystemExit("Usage: python check.py normal.csv [delayed.csv]")
    summarize(sys.argv[1])
    if len(sys.argv) == 3 and not summarize(sys.argv[2], True):
        raise SystemExit("Delayed run failed to expose an empty queue")
