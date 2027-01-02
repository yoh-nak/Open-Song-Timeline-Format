# SPDX-License-Identifier: MIT
"""Offline stereo metrics on an arbitrary contiguous source-frame selection."""
from bisect import bisect_left
from copy import deepcopy
from math import fsum, log10, sqrt
from sys import float_info

from analysis import identity, integer
from onset_compare import REVERSE, ROOTS, SIZE, windowed_fft
from onset_ms_auditions import _audition_context, _check_context
from onset_ms_pcm import _mono_preview, _pcm_range, _snapshot
from onset_ms_ticks import _map_frames
from pcm16_wav import _read_pcm_blocks


def measure_stereo_selection(wav, *, start=0, end=None, frames_per_window=None,
                             score=None, origin=None, expected_source_id=None,
                             below_retained=None, min_input_power=0.0, min_duration_ms=0):
    """Measure [start, end) once, optionally reporting individual windows and score ticks."""
    if (score is None) != (origin is None):
        raise ValueError("Supply both score and frame-zero Source Tick, or neither")
    if frames_per_window is not None:
        integer(frames_per_window, 1, 2**31-1)
    _check_loss_settings(0 if below_retained is None else below_retained,
                         min_input_power, min_duration_ms)
    if below_retained is None and (min_input_power or min_duration_ms):
        raise ValueError("Loss filters require below_retained")
    if below_retained is not None and frames_per_window is None:
        raise ValueError("Loss intervals require frames_per_window")
    with _snapshot(wav) as (stream, digest, rate, width):
        if expected_source_id is not None and expected_source_id != digest:
            raise ValueError("Unexpected WAV source ID")
        total = stream.getnframes()
        integer(start, 0, total)
        end = total if end is None else integer(end, start, total)
        count = end-start
        step = frames_per_window or max(count, 1)
        if (count+step-1)//step > 4096:
            raise ValueError("More than 4096 stereo windows")

        mapping = ticks = None
        if score is not None:
            boundaries = [*range(start, end, step), end]
            mapping, ticks = _map_frames(score, origin, rate, boundaries)

        windows = []
        ll = rr = lr = 0
        if count:
            stream.setpos(start)
        for pos in range(start, end, step):
            length = min(step, end-pos)
            left, right, cross = _stereo_sums(stream, width, length)
            ll += left
            rr += right
            lr += cross
            if frames_per_window is not None:
                values = _stereo_result(width, length, left, right, cross, include_mono=True)
                windows.append(dict(startFrame=pos, frames=length, **values))

        # Sum sample energies, not window ratios. An empty range has no measurement.
        summary = _stereo_result(width, count, ll, rr, lr, include_mono=True) if count else None
        result = dict(contract="stereo-selection/1", measurement="stereo-rms-zero-lag-dc/1",
                      sourceId=digest, sourceFrames=total, sampleRate=rate, sampleBits=8*width,
                      layout=["L", "R"], requestedFrames=[start, end], processedFrames=[start, end],
                      pendingFrames=None, framesPerWindow=frames_per_window, windows=windows,
                      summary=summary, mapping=mapping, sourceTicks=ticks)
        return _finish_selection(result, below_retained, min_input_power, min_duration_ms)


def refilter_stereo_selection(saved, *, expected_result_id, current_source_id,
                              below_retained, min_input_power=0.0, min_duration_ms=0):
    """Re-evaluate a pinned windowed selection without opening the WAV or score."""
    _check_loss_settings(below_retained, min_input_power, min_duration_ms)
    result = _checked_selection(saved, expected_result_id, current_source_id)
    try:
        # Replace only the decisions, keeping the original measurements.
        for key in ("intervals", "belowRetained", "minInputPower", "minDurationMs", "minDurationFrames"):
            result.pop(key, None)
        return _finish_selection(result, below_retained, min_input_power, min_duration_ms)
    except (KeyError, TypeError, AttributeError, RecursionError) as exc:
        raise ValueError("Invalid saved stereo selection") from exc


def _checked_selection(saved, expected_result_id, current_source_id, *, require_windows=True):
    if (type(saved) is not dict or saved.get("contract") != "stereo-selection/1"
            or saved.get("measurement") != "stereo-rms-zero-lag-dc/1"
            or type(expected_result_id) is not str or saved.get("resultId") != expected_result_id
            or type(current_source_id) is not str or saved.get("sourceId") != current_source_id):
        raise ValueError("Unexpected stereo selection or stale source")
    if require_windows or saved.get("framesPerWindow") is not None:
        integer(saved.get("framesPerWindow"), 1, 2**31-1)
    if type(saved.get("windows")) is not list or len(saved["windows"]) > 4096:
        raise ValueError("Expected a windowed stereo selection")
    try:
        result = deepcopy({k: v for k, v in saved.items() if k != "resultId"})
        if identity(result) != expected_result_id:
            raise ValueError("Saved stereo selection changed")
        return result
    except (TypeError, RecursionError) as exc:
        raise ValueError("Invalid saved stereo selection") from exc


def rank_stereo_intervals(saved, *, expected_result_id, current_source_id):
    """Order detected runs by integrated side energy (FS² s), keeping original audition indices."""
    result = _checked_selection(saved, expected_result_id, current_source_id)
    if not isinstance(result.get("intervals"), list):
        raise ValueError("Rank requires a mono loss threshold")
    rate = result["sampleRate"]
    rows = []
    for index, run in enumerate(result["intervals"]):
        first, stop = run["windowRange"]
        # Weight a partial final window by its actual frame count. Use the
        # measured side fraction to avoid subtracting nearly equal powers.
        energy = fsum(w["frames"] * w["monoFoldDown"]["channelMeanPower"] * w["sidePowerFraction"]
                      for w in result["windows"][first:stop]) / rate
        rows.append(dict(intervalIndex=index, interval=run, lostEnergy=energy))
    rows.sort(key=lambda row: -row["lostEnergy"])  # stable, earliest first on ties
    return dict(resultId=expected_result_id, sourceId=current_source_id, sampleRate=rate,
                method="integrated-side-power/1", unit="FS^2 s", ranked=rows)


def _verified_selection(snapshot, saved, expected_result_id, *, require_windows):
    stream, digest, rate, width = snapshot
    result = _checked_selection(saved, expected_result_id, digest, require_windows=require_windows)
    lo, hi = result["processedFrames"]
    if (result["sampleRate"] != rate or result["sampleBits"] != 8*width
            or result["sourceFrames"] != stream.getnframes() or not 0 <= lo <= hi <= stream.getnframes()):
        raise ValueError("Selection does not match measured audio")
    return result


def _verified_intervals(snapshot, saved, expected_result_id):
    result = _verified_selection(snapshot, saved, expected_result_id, require_windows=True)
    runs = result.get("intervals")
    if not isinstance(runs, list) or not runs:
        raise ValueError("No mono loss intervals to audition")
    lo, hi = result["processedFrames"]
    return runs, lo, hi


def _accumulate_spectrum(samples, window, sums, local=None):
    samples.extend([0.0]*(SIZE-len(samples)))
    # The shared onset transform omits the two real endpoints.
    even, odd = fsum(samples[::2]), fsum(samples[1::2])
    dc, nyquist = (even+odd)**2, (even-odd)**2
    sums[0] += dc
    sums[-1] += nyquist
    if local is not None:
        local[0] += dc
        local[-1] += nyquist
    bins = windowed_fft(samples, 0, window, REVERSE, ROOTS)
    for k, z in enumerate(bins, 1):
        energy = 2*(z.real*z.real + z.imag*z.imag)
        sums[k] += energy
        if local is not None:
            local[k] += energy
    return even+odd, bins, even-odd


def _accumulate_cross(left, right, sums, local):
    # Integrate Re(L * conjugate(R)) directly. Subtracting mid and side
    # energies can lose precision when the channels have very different levels.
    dc, nyquist = left[0]*right[0], left[2]*right[2]
    sums[0] += dc
    sums[-1] += nyquist
    if local is not None:
        local[0] += dc
        local[-1] += nyquist
    for k, (l, r) in enumerate(zip(left[1], right[1], strict=True), 1):
        cross = 2*(l.real*r.real + l.imag*r.imag)
        sums[k] += cross
        if local is not None:
            local[k] += cross


def _add_correlation(row, cross):
    energy = row["channelEnergy"]
    left, right = energy["left"], energy["right"]
    row["crossEnergy"] = cross
    row["correlation"] = (max(-1., min(1., cross/sqrt(left*right)))
                          if left and right else None)


def _band_fold_down(mid, side):
    # Integrate both signals independently to preserve weak residuals.
    total = mid + side
    retained = mid/total if total else None
    return dict(channelMeanEnergy=total, monoEnergy=mid,
                status="silent" if not total else "cancelled" if not mid else "measured",
                retained=retained, lostFraction=side/total if total else None,
                changeDb=10*log10(retained) if mid else None)


def _correlation_floors(value):
    """Normalize a common dBFS floor or an ordered pair without rounding measured levels."""
    if value is None:
        return None
    pair = value if type(value) in (list, tuple) else (value, value)
    if len(pair) != 2 or any(type(x) not in (int, float) or not -float_info.max <= x <= 0 for x in pair):
        raise ValueError("Expected one finite nonpositive dBFS floor or a left/right pair")
    return dict(left=pair[0], right=pair[1])


def _flag_correlation(report, floors):
    """Attach level evidence only. Never replace a correlation or zero a measured channel."""
    report["correlationFloorDbfs"] = floors
    for group in (report, *report.get("points", ())):
        for row in (group, *group["bands"]):
            if row["levels"] is None:
                row["correlationLevel"] = dict(status="unmeasured", left=None, right=None)
                continue
            flags = {}
            for channel, floor in floors.items():
                db = row["levels"][channel]["dbfs"]
                flags[channel] = "silent" if db is None else "below" if db < floor else "meets"
            status = "silent" if "silent" in flags.values() else "below" if "below" in flags.values() else "meets"
            row["correlationLevel"] = dict(status=status, **flags)


def _level_options(include_levels, include_channels, include_balance, include_correlation, floors):
    if any(type(flag) is not bool for flag in
           (include_levels, include_channels, include_balance, include_correlation)):
        raise ValueError("Expected boolean level, channel, balance and correlation options")
    correlation = include_correlation or floors is not None
    balance = include_balance or correlation
    channels = include_channels or balance
    return include_levels or channels, channels, balance, correlation


def _channel_balance(left, right):
    """Compare integrated L/R energies. Positive values indicate a stronger right channel."""
    total = left + right
    if not total:
        return dict(status="silent", balance=None, rightMinusLeftDb=None)
    if not left or not right:
        return dict(status="right-only" if right else "left-only",
                    balance=1 if right else -1, rightMinusLeftDb=None)
    # Use the larger/smaller ratio so exchanging channels only flips the sign.
    delta = 10*log10(max(left, right)/min(left, right))
    return dict(status="measured", balance=(right-left)/total,
                rightMinusLeftDb=delta if right >= left else -delta)


def _add_band_levels(report, rate, count, include_balance):
    """Convert integrated energy using the real duration, excluding FFT padding."""
    if not count:
        report["levels"] = None
        if include_balance:
            report["channelBalance"] = None
        return

    def level(energy):
        rms = sqrt(energy*rate/count)
        return dict(rms=rms, dbfs=20*log10(rms) if rms else None)

    for row in (report, *report["bands"]):
        fold = row["monoFoldDown"]
        row["levels"] = dict(input=level(fold["channelMeanEnergy"]),
                             mid=level(fold["monoEnergy"]), side=level(row["lostEnergy"]))
        for channel, energy in row.get("channelEnergy", {}).items():
            row["levels"][channel] = level(energy)
        if include_balance:
            row["channelBalance"] = _channel_balance(**row["channelEnergy"])


def stereo_loss_bands(wav, saved, *, expected_result_id, interval_index, splits_hz=(250, 4000),
                      include_mono=False, include_levels=False, include_channels=False,
                      include_balance=False, include_correlation=False, correlation_floor_dbfs=None):
    """Measure side energy. Optional input, mid and side levels also enable mono analysis."""
    floors = _correlation_floors(correlation_floor_dbfs)
    include_levels, include_channels, include_balance, include_correlation = _level_options(
        include_levels, include_channels, include_balance, include_correlation, floors)
    if type(include_mono) is not bool:
        raise ValueError("Expected boolean include_mono")
    _check_splits(splits_hz)
    with _snapshot(wav) as snapshot:
        runs, lo, hi = _verified_intervals(snapshot, saved, expected_result_id)
        _, digest, rate, _ = snapshot
        integer(interval_index, 0, len(runs)-1)
        run = runs[interval_index]
        start, end = run["frames"]
        if not lo <= start < end <= hi:
            raise ValueError("Interval outside measured audio")
        report = _measure_bands(snapshot, start, end, splits_hz, include_mono or include_levels,
                                include_channels=include_channels, include_correlation=include_correlation)
        if include_levels:
            _add_band_levels(report, rate, end-start, include_balance)
        if floors is not None:
            _flag_correlation(report, floors)
        return dict(report, resultId=expected_result_id, sourceId=digest, sampleRate=rate,
                    intervalIndex=interval_index, interval=run)


def stereo_selection_bands(wav, saved, *, expected_result_id, splits_hz=(250, 4000),
                           blocks_per_point=None, score=None, include_levels=False,
                           include_channels=False, include_balance=False, include_correlation=False,
                           correlation_floor_dbfs=None, below_correlation=None, min_duration_ms=0,
                           group_intervals=False, min_simultaneous_bands=None, pin_history=False):
    """Measure a selection and optionally detect sustained negative correlation per band."""
    if type(pin_history) is not bool or (pin_history and blocks_per_point is None):
        raise ValueError("Expected boolean pin_history and a point size for pinned history")
    floors = _check_band_detection(splits_hz, blocks_per_point, correlation_floor_dbfs, below_correlation,
                                   min_duration_ms, group_intervals, min_simultaneous_bands)
    if pin_history:
        if type(include_correlation) is not bool:
            raise ValueError("Expected boolean include_correlation")
        include_correlation = True
    include_levels, include_channels, include_balance, include_correlation = _level_options(
        include_levels, include_channels, include_balance, include_correlation, floors)
    if score is not None and blocks_per_point is None:
        raise ValueError("Score mapping requires blocks_per_point")
    if blocks_per_point is not None:
        integer(blocks_per_point, 1, 2**31-1)
    with _snapshot(wav) as snapshot:
        result = _verified_selection(snapshot, saved, expected_result_id, require_windows=False)
        start, end = result["processedFrames"]
        ticks = result["sourceTicks"]
        if blocks_per_point is None:
            report = _measure_bands(snapshot, start, end, splits_hz, True,
                                    include_channels=include_channels, include_correlation=include_correlation)
        else:
            step = blocks_per_point*SIZE
            if end-start > 4096*step:
                raise ValueError("More than 4096 band points, increase blocks_per_point")
            # Validate placement before FFT work. Map absolute frames in one pass,
            # including the real end of a partial block, never its padded end.
            if score is not None:
                mapping = result["mapping"]
                if mapping is None:
                    raise ValueError("Selection has no pinned score mapping")
                boundaries = [*range(start, end, step), end]
                current, converted = _map_frames(score, mapping["frameZeroSourceTick"],
                                                 result["sampleRate"], boundaries)
                if current != mapping or any(ticks[k] != v for k, v in converted.items() if k in ticks):
                    raise ValueError("Score or Source Tick mapping changed")
                ticks = converted
            points = []
            report = _measure_bands(snapshot, start, end, splits_hz, True, step, points,
                                    include_channels=include_channels, include_correlation=include_correlation)
            report.update(blocksPerPoint=blocks_per_point, points=points)
            if score is not None:
                report["pointTickSource"] = "verified-score"
            for point in points:
                # Without the score, the saved selection may only cover the endpoints.
                point["sourceTicks"] = _endpoint_ticks(ticks, point["frames"])
        if include_levels:
            _add_band_levels(report, result["sampleRate"], end-start, include_balance)
            for point in report.get("points", ()):
                first, stop = point["frames"]
                _add_band_levels(point, result["sampleRate"], stop-first, include_balance)
        report.update(resultId=expected_result_id, sourceId=result["sourceId"],
                      sampleRate=result["sampleRate"], sampleBits=result["sampleBits"],
                      layout=result["layout"], requestedFrames=result["requestedFrames"],
                      processedFrames=[start, end], pendingFrames=None, mapping=result["mapping"],
                      sourceTicks=_endpoint_ticks(ticks, (start, end)))
        if pin_history:
            report["splitsHz"] = list(splits_hz)
        return _finish_band_detection(report, ticks, len(splits_hz)+1, floors, below_correlation,
                                      min_duration_ms, group_intervals, min_simultaneous_bands)


def _check_band_detection(splits_hz, blocks_per_point, correlation_floor_dbfs, below_correlation,
                          min_duration_ms, group_intervals, min_simultaneous_bands):
    floors = _correlation_floors(correlation_floor_dbfs)
    _check_duration(min_duration_ms)
    if type(group_intervals) is not bool or (group_intervals and below_correlation is None):
        raise ValueError("Expected boolean group_intervals and a threshold when grouping")
    if below_correlation is not None:
        if type(below_correlation) not in (int, float) or not -1 <= below_correlation <= 0:
            raise ValueError("Expected a correlation threshold in [-1, 0]")
        if blocks_per_point is None or floors is None:
            raise ValueError("Correlation intervals require blocks_per_point and correlation_floor_dbfs")
    elif min_duration_ms:
        raise ValueError("Minimum duration requires below_correlation")
    _check_splits(splits_hz)
    if min_simultaneous_bands is not None:
        if not group_intervals:
            raise ValueError("Simultaneous duration requires group_intervals=True")
        integer(min_simultaneous_bands, 2, len(splits_hz)+1)
    return floors


def _finish_band_detection(report, ticks, band_count, floors, below_correlation, min_duration_ms,
                           group_intervals, min_simultaneous_bands):
    start, end = report["processedFrames"]
    if floors is not None:
        _flag_correlation(report, floors)
    if below_correlation is not None:
        _correlation_runs(report, below_correlation, min_duration_ms, report["sampleRate"], ticks)
        if group_intervals:
            groups = _correlation_groups(report["correlationIntervals"], ticks)
            report["correlationGroups"] = groups
            if min_simultaneous_bands is not None:
                report["simultaneousDuration"] = _simultaneous_duration(
                    groups, min_simultaneous_bands, band_count, end-start,
                    report["sampleRate"], ticks)
    if "splitsHz" in report:
        report["historyId"] = identity(report)
    return report


def _checked_band_history(saved, expected_history_id, current_source_id):
    if (type(saved) is not dict or type(expected_history_id) is not str
            or saved.get("historyId") != expected_history_id or type(current_source_id) is not str
            or saved.get("sourceId") != current_source_id or saved.get("method") != "mid-side-rect-fft/1"
            or type(saved.get("points")) is not list or len(saved["points"]) > 4096):
        raise ValueError("Expected pinned band history for the current source")
    try:
        report = deepcopy({k: v for k, v in saved.items() if k != "historyId"})
        if identity(report) != expected_history_id:
            raise ValueError("Saved band history changed")
        return report
    except (TypeError, RecursionError) as exc:
        raise ValueError("Invalid saved band history") from exc


def refilter_band_history(saved, *, expected_history_id, current_source_id, correlation_floor_dbfs=None,
                          below_correlation=None, min_duration_ms=0, group_intervals=False,
                          min_simultaneous_bands=None):
    """Replace detection settings on a pinned correlation history without WAV, score or FFT access."""
    report = _checked_band_history(saved, expected_history_id, current_source_id)
    try:
        splits = report["splitsHz"]
        floors = _check_band_detection(splits, report["blocksPerPoint"], correlation_floor_dbfs,
                                       below_correlation, min_duration_ms, group_intervals,
                                       min_simultaneous_bands)
        # Clear all prior decisions, including flags when the new floor is disabled.
        for key in ("correlationFloorDbfs", "belowCorrelation", "minDurationMs", "minDurationFrames",
                    "correlationIntervals", "correlationGroups", "simultaneousDuration"):
            report.pop(key, None)
        ticks = deepcopy(report["sourceTicks"])
        for group in (report, *report["points"]):
            if ticks is not None:
                ticks.update(group["sourceTicks"])
            for row in (group, *group["bands"]):
                row.pop("correlationLevel", None)
        return _finish_band_detection(report, ticks, len(splits)+1, floors, below_correlation,
                                      min_duration_ms, group_intervals, min_simultaneous_bands)
    except (KeyError, TypeError, AttributeError, RecursionError) as exc:
        raise ValueError("Invalid saved band history") from exc


def _correlation_runs(report, threshold, duration, rate, ticks):
    """Keep independent runs in start-frame then band order. Never bridge a weak point."""
    minimum = _duration_frames(duration, rate)
    active = [None]*len(report["bands"])
    runs = []
    for i, point in enumerate(report["points"]):
        start, end = point["frames"]
        for j, band in enumerate(point["bands"]):
            value = band["correlation"]
            if band["correlationLevel"]["status"] != "meets" or value >= threshold:
                active[j] = None
                continue
            run = active[j]
            if run is None:
                run = dict(bandIndex=j, frames=[start, end], pointRange=[i, i+1],
                           minCorrelation=value, minPoint=i)
                runs.append(run)
                active[j] = run
            else:
                run["frames"][1] = end
                run["pointRange"][1] = i+1
                if value < run["minCorrelation"]:
                    run.update(minCorrelation=value, minPoint=i)
    kept = [run for run in runs if run["frames"][1]-run["frames"][0] >= minimum]
    for run in kept:
        run["sourceTicks"] = _endpoint_ticks(ticks, run["frames"])
    report.update(belowCorrelation=threshold, minDurationMs=duration, minDurationFrames=minimum,
                  correlationIntervals=kept)


def _correlation_groups(runs, ticks):
    """Group connected runs and retain exact spans with simultaneous band evidence."""
    events = {}
    for index, run in enumerate(runs):
        for side, key in enumerate(zip(run["frames"], run["pointRange"], strict=True)):
            events.setdefault(key, ([], []))[side].append(index)

    def span(first, stop, indices):
        frames = [first[0], stop[0]]
        return dict(frames=frames, pointRange=[first[1], stop[1]],
                    sourceTicks=_endpoint_ticks(ticks, frames), intervalIndices=indices)

    groups = []
    active = set()
    for boundary, (starts, stops) in sorted(events.items()):
        if len(active) >= 2:
            overlaps.append(span(previous, boundary, sorted(active)))
        # Remove ends before adding starts. Touching half-open spans do not overlap.
        active.difference_update(stops)
        if stops and not active:
            group = span(origin, boundary, members)
            group.update(bandIndices=sorted({runs[i]["bandIndex"] for i in members}),
                         maxSimultaneousBands=peak, overlaps=overlaps)
            groups.append(group)
        if starts:
            if not active:
                origin, members, overlaps, peak = boundary, [], [], 0
            active.update(starts)
            members.extend(starts)
            peak = max(peak, len(active))
        previous = boundary
    return groups


def _simultaneous_duration(groups, minimum, band_count, count, rate, ticks):
    """Count disjoint source spans once, even as the set of active bands changes."""
    histogram = [0]*(band_count+1)
    histogram[0] = count
    ranges = []
    group_counts = []
    for group in groups:
        start, end = group["frames"]
        histogram[0] -= end-start
        histogram[1] += end-start
        qualified = 0
        # Overlaps partition the multi-band part of a group by constant membership.
        for span in group["overlaps"]:
            active = len(span["intervalIndices"])
            a, b = span["frames"]
            histogram[1] -= b-a
            histogram[active] += b-a
            if active < minimum:
                continue
            qualified += b-a
            if ranges and ranges[-1]["frames"][1] == a:
                ranges[-1]["frames"][1] = b
                ranges[-1]["pointRange"][1] = span["pointRange"][1]
            else:
                ranges.append(dict(frames=[a, b], pointRange=span["pointRange"].copy()))
        group_counts.append(qualified)
    for row in ranges:
        a, b = row["frames"]
        row.update(frameCount=b-a, sourceTicks=_endpoint_ticks(ticks, row["frames"]))
    total = sum(group_counts)
    longest = max(range(len(ranges)), key=lambda i: ranges[i]["frameCount"], default=None)
    return dict(minBands=minimum, framesByBandCount=histogram, framesByGroup=group_counts,
                totalFrames=total, totalMs=1000*total/rate, ranges=ranges, longestIndex=longest)


def _endpoint_ticks(ticks, frames):
    if ticks is None:
        return None
    return {str(f): ticks[str(f)].copy() for f in frames if str(f) in ticks}


def _check_splits(splits_hz):
    if (type(splits_hz) not in (tuple, list) or not 1 <= len(splits_hz) <= 32
            or any(type(hz) not in (int, float) or not 0 < hz < 24000 for hz in splits_hz)
            or any(a >= b for a, b in zip(splits_hz, splits_hz[1:]))):
        raise ValueError("Expected 1 to 32 increasing positive frequency splits")


def _measure_bands(snapshot, start, end, splits_hz, include_mono, step=None, points=None, *,
                   include_channels=False, include_correlation=False):
    stream, _, rate, width = snapshot
    centers = [k*rate/SIZE for k in range(SIZE//2+1)]
    cuts = [0, *(bisect_left(centers, hz) for hz in splits_hz), len(centers)]
    if splits_hz[-1] >= rate/2 or any(a == b for a, b in zip(cuts, cuts[1:])):
        raise ValueError("Each band needs a bin and splits must be below Nyquist")
    edges = [0, *splits_hz, rate/2]
    if start == end:
        empty = dict(method="mid-side-rect-fft/1", fftSize=SIZE, binHz=rate/SIZE, paddedFrames=0,
                     unit="FS^2 s", bands=[], lostEnergy=None, monoFoldDown=None)
        if include_correlation:
            empty.update(crossEnergy=None, correlation=None)
        return empty
    # Rectangular, non-overlapping blocks preserve total energy, including the tail.
    window = [1.0]*SIZE
    sums = [0.0]*len(centers)
    mid_sums = [0.0]*len(centers) if include_mono else None
    # Direct channel transforms preserve weak or silent channels next to a loud one.
    channels = {key: [0.0]*len(centers) for key in ("left", "right")} if include_channels else {}
    cross = [0.0]*len(centers) if include_correlation else None
    local_cross = None
    local_channels = {}
    local_side = local_mid = None
    point_start = start
    stream.setpos(start)
    count = 0
    for block in _read_pcm_blocks(stream, end-start, width, 2, SIZE):
        left, right = block[::2], block[1::2]
        side = [(l-r)/2 for l, r in zip(left, right, strict=True)]
        if step and count % step == 0:
            local_side = [0.0]*len(centers)
            local_mid = [0.0]*len(centers)
            if include_correlation:
                local_cross = [0.0]*len(centers)
            local_channels = {key: [0.0]*len(centers) for key in channels}
        count += len(side)
        _accumulate_spectrum(side, window, sums, local_side)
        if include_mono:
            mid = [(l+r)/2 for l, r in zip(left, right, strict=True)]
            _accumulate_spectrum(mid, window, mid_sums, local_mid)
        if include_channels:
            lspec = _accumulate_spectrum(list(left), window, channels["left"], local_channels.get("left"))
            rspec = _accumulate_spectrum(list(right), window, channels["right"], local_channels.get("right"))
            if include_correlation:
                _accumulate_cross(lspec, rspec, cross, local_cross)
        if step and (count % step == 0 or start+count == end):
            stop = start+count
            point = _band_report(local_side, local_mid, cuts, edges, rate, stop-point_start,
                                 local_channels, local_cross)
            point["frames"] = [point_start, stop]
            points.append(point)
            point_start = stop
    if count != end-start:
        raise ValueError("Incomplete band analysis")
    return _band_report(sums, mid_sums, cuts, edges, rate, count, channels, cross)


def _band_report(sums, mid_sums, cuts, edges, rate, count, channels, cross):
    bands = [dict(lowHz=edges[i], highHz=edges[i+1], binRange=[a, b],
                  lostEnergy=fsum(sums[a:b])/(SIZE*rate))
             for i, (a, b) in enumerate(zip(cuts, cuts[1:]))]
    report = dict(method="side-rect-fft/1",
                  fftSize=SIZE, binHz=rate/SIZE, paddedFrames=(-count) % SIZE,
                  unit="FS^2 s", bands=bands, lostEnergy=fsum(b["lostEnergy"] for b in bands))
    if mid_sums is not None:
        report["method"] = "mid-side-rect-fft/1"
        for band in bands:
            a, b = band["binRange"]
            mono = fsum(mid_sums[a:b])/(SIZE*rate)
            band["monoFoldDown"] = _band_fold_down(mono, band["lostEnergy"])
        # Compute the ratio of totals, never an average of ratios or dB.
        mono = fsum(b["monoFoldDown"]["monoEnergy"] for b in bands)
        report["monoFoldDown"] = _band_fold_down(mono, report["lostEnergy"])
    if channels:
        for band in bands:
            a, b = band["binRange"]
            band["channelEnergy"] = {k: fsum(v[a:b])/(SIZE*rate) for k, v in channels.items()}
        report["channelEnergy"] = {k: fsum(b["channelEnergy"][k] for b in bands) for k in channels}
    if cross is not None:
        for band in bands:
            a, b = band["binRange"]
            _add_correlation(band, fsum(cross[a:b])/(SIZE*rate))
        _add_correlation(report, fsum(b["crossEnergy"] for b in bands))
    return report


def audition_stereo_interval(wav, saved, *, expected_result_id, interval_index,
                             pre_frames=0, post_frames=0):
    """Return synchronized stereo/mono with optional margins inside the measured selection."""
    return audition_stereo_intervals(wav, saved, expected_result_id=expected_result_id,
                                     requests=[(interval_index, pre_frames, post_frames)])[0]


_MAX_PAIR_BYTES = 128 << 20


def _checked_requests(requests):
    if type(requests) not in (list, tuple) or not 1 <= len(requests) <= 4096:
        raise ValueError("Expected 1 to 4096 audition requests")
    checked = []
    for item in requests:
        if type(item) not in (tuple, list) or len(item) != 3:
            raise ValueError("Expected interval index, pre frames and post frames")
        index, pre, post = item
        _check_context(pre, post)
        checked.append((index, pre, post))
    return checked


def _audition_pairs(snapshot, checked, runs, lo, hi):
    """Preflight the whole batch before extracting any original or half-sum PCM."""
    width = snapshot[3]
    plans = []
    size = 0
    for index, pre, post in checked:
        integer(index, 0, len(runs)-1)
        start, end = runs[index]["frames"]
        if not lo <= start < end <= hi:
            raise ValueError("Interval outside measured audio")
        context = _audition_context(start, end, lo, hi, pre, post)
        left, right = context.get("contextFrames", (start, end))
        # Charge each returned pair, including repeated or overlapping selections.
        size += (right-left)*(2*width+4)
        if size > _MAX_PAIR_BYTES:
            raise ValueError("Audition PCM exceeds 128 MiB")
        plans.append((index, left, right, context))

    pairs = []
    for index, left, right, context in plans:
        stereo = _pcm_range(snapshot, left, right)
        pairs.append(dict(stereo=stereo, mono=_mono_preview(stereo), **context))
    return pairs


def audition_stereo_intervals(wav, saved, *, expected_result_id, requests):
    """Extract ordered (interval index, pre frames, post frames) requests from one WAV snapshot."""
    checked = _checked_requests(requests)
    with _snapshot(wav) as snapshot:
        runs, lo, hi = _verified_intervals(snapshot, saved, expected_result_id)
        pairs = _audition_pairs(snapshot, checked, runs, lo, hi)
        for pair, (index, _, _) in zip(pairs, checked, strict=True):
            pair.update(resultId=expected_result_id, intervalIndex=index, interval=deepcopy(runs[index]))
        return pairs


def audition_band_ranges(wav, saved, *, expected_history_id, requests):
    """Extract full-band PCM for simultaneousDuration.ranges without rerunning the FFT."""
    checked = _checked_requests(requests)
    with _snapshot(wav) as snapshot:
        report = _verified_band_history(snapshot, saved, expected_history_id)
        return _band_pairs(snapshot, report, expected_history_id, checked)


def _verified_band_history(snapshot, saved, expected_history_id):
    stream, digest, rate, width = snapshot
    report = _checked_band_history(saved, expected_history_id, digest)
    lo, hi = report["processedFrames"]
    if (report["sampleRate"] != rate or report["sampleBits"] != width*8
            or report["layout"] != ["L", "R"] or not 0 <= lo <= hi <= stream.getnframes()):
        raise ValueError("Band history does not match measured audio")
    return report


def _band_pairs(snapshot, report, expected_history_id, checked):
    duration = report.get("simultaneousDuration")
    if not duration or not duration["ranges"]:
        raise ValueError("No simultaneous band ranges to audition")
    lo, hi = report["processedFrames"]
    ranges = duration["ranges"]
    pairs = _audition_pairs(snapshot, checked, ranges, lo, hi)
    for pair, (index, _, _) in zip(pairs, checked, strict=True):
        pair.update(historyId=expected_history_id, resultId=report["resultId"],
                    minBands=duration["minBands"], rangeIndex=index, range=deepcopy(ranges[index]))
    return pairs


def _finish_selection(result, below_retained, min_input_power, min_duration_ms):
    if below_retained is not None:
        ticks = result["sourceTicks"]
        _loss_runs([result], below_retained, min_input_power, min_duration_ms)
        for run in result["intervals"]:
            run["sourceTicks"] = (None if ticks is None else
                                  [ticks[str(frame)].copy() for frame in run["frames"]])
    return dict(result, resultId=identity(result))


def _stereo_sums(stream, width, count):
    # PCM16/24 are exactly representable by the shared decoder. Accumulate in
    # integer units to retain a one-bit side signal even under full-scale mid.
    scale = 1 << (8*width-1)
    ll = rr = lr = frames = 0
    for block in _read_pcm_blocks(stream, count, width, 2, 4096):
        for left, right in zip(block[::2], block[1::2], strict=True):
            lval, rval = int(left*scale), int(right*scale)
            ll += lval*lval
            rr += rval*rval
            lr += lval*rval
        frames += len(block)//2
    if frames != count:
        raise ValueError("Incomplete stereo measurement window")
    return ll, rr, lr


def _stereo_result(width, count, ll, rr, lr, *, include_mono):
    scale = 1 << (8*width-1)
    mid = ll + rr + 2*lr
    side = ll + rr - 2*lr
    total = mid + side
    correlation = max(-1., min(1., lr / sqrt(ll*rr))) if ll and rr else None
    result = dict(leftRms=sqrt(ll/count)/scale, rightRms=sqrt(rr/count)/scale,
                  midRms=sqrt(mid/count)/(2*scale), sideRms=sqrt(side/count)/(2*scale),
                  correlation=correlation, sidePowerFraction=side/total if total else None)
    if include_mono:
        # Use the exact half-sum energy. Subtracting a rounded side fraction
        # from one could hide a weak residual near complete cancellation.
        retained = mid/total if total else None
        status = "silent" if not total else "cancelled" if not mid else "measured"
        divisor = 4*count*scale*scale
        result["monoFoldDown"] = dict(
            method="half-sum/1", status=status, channelMeanPower=total/divisor,
            monoPower=mid/divisor, retained=retained,
            changeDb=10*log10(retained) if mid else None)
    return result


def _check_loss_settings(below_retained, min_input_power, min_duration_ms):
    if type(below_retained) not in (int, float) or not 0 <= below_retained <= 1:
        raise ValueError("Expected a retained power threshold in [0, 1]")
    if type(min_input_power) not in (int, float) or not 0 <= min_input_power <= 1:
        raise ValueError("Expected a mean input power floor in [0, 1]")
    _check_duration(min_duration_ms)


def _check_duration(min_duration_ms):
    if type(min_duration_ms) not in (int, float) or not 0 <= min_duration_ms <= 2**31-1:
        raise ValueError("Expected a minimum duration in [0, 2147483647] ms")


def _duration_frames(min_duration_ms, rate):
    # Round up once on the source clock, never to a whole analysis window.
    numerator, denominator = min_duration_ms.as_integer_ratio()
    return -(-numerator * rate // (1000 * denominator))


def _loss_runs(views, below_retained, min_input_power, min_duration_ms):
    min_frames = _duration_frames(min_duration_ms, views[0]["sampleRate"])
    boundaries = set()
    for view in views:
        view["belowRetained"] = below_retained
        if min_input_power or min_duration_ms:
            view.update(minInputPower=min_input_power, minDurationMs=min_duration_ms,
                        minDurationFrames=min_frames)
        intervals = []
        active = None
        for index, window in enumerate(view["windows"]):
            mono = window["monoFoldDown"]
            retained = mono["retained"]
            if (retained is None or retained >= below_retained
                    or mono["channelMeanPower"] < min_input_power):
                active = None
                continue
            start = window["startFrame"]
            if active is None:
                active = dict(frames=[start, start], windowRange=[index, index],
                              minRetained=retained, minWindow=index)
                intervals.append(active)
            active["frames"][1] = start + window["frames"]
            active["windowRange"][1] = index + 1
            if retained < active["minRetained"]:
                active.update(minRetained=retained, minWindow=index)
        view["intervals"] = [run for run in intervals
                             if run["frames"][1] - run["frames"][0] >= min_frames]
        for interval in view["intervals"]:
            boundaries.update(interval["frames"])
    return boundaries
