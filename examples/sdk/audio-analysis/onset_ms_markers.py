# SPDX-License-Identifier: MIT
"""Read-only marker candidates derived from a replayed stereo review."""
from contextlib import contextmanager
from copy import deepcopy
from functools import partial

from analysis import bounded, identity, integer, read_core_source_tick_positions, sha
from pcm16_wav import _read_pcm_blocks
from onset_ms_auditions import _span
from onset_ms_pcm import _clip, _mono_preview, _pcm_range, _recheck_snapshot, _snapshot
from onset_ms_ticks import _map_checked, _map_frames, map_review_ticks
from stereo_selection import (_band_pairs, _check_loss_settings, _checked_requests, _loss_runs,
                              _verified_band_history,
                              _stereo_result, _stereo_sums)


def propose_markers(wav, record, score, *, origin, expected_id=None, expected_mapping_id=None):
    """One candidate per review group. Context never changes the marker span."""
    saved = deepcopy(record)
    mapped = map_review_ticks(wav, saved, score, origin=origin, expected_id=expected_id,
                              expected_mapping_id=expected_mapping_id)
    return _proposal(saved, mapped)


def _mapped_span(frames, ticks):
    return dict(frames=list(frames), sourceTicks=[ticks[str(f)].copy() for f in frames])


def propose_band_markers(wav, saved, score, *, expected_history_id, origin):
    """Propose one read-only marker per simultaneous range from verified band history."""
    with _snapshot(wav) as snapshot:
        report = _verified_band_history(snapshot, saved, expected_history_id)
    return _band_proposal(report, score, origin, expected_history_id)


def audition_band_markers(wav, saved, score, proposal, *, expected_history_id, expected_proposal_id,
                          origin, requests):
    """Replay a pinned proposal and extract (candidate ID, pre frames, post frames) requests."""
    checked = _checked_requests(requests)
    if type(expected_proposal_id) is not str or any(type(cid) is not str or not cid for cid, _, _ in checked):
        raise ValueError("Expected proposal and candidate IDs")
    with _snapshot(wav) as snapshot:
        report = _verified_band_history(snapshot, saved, expected_history_id)
        current = _band_proposal(report, score, origin, expected_history_id)
        _require_match(proposal, current, expected_proposal_id)
        by_id = {c["id"]: c for c in current["candidates"]}
        if len(by_id) != len(current["candidates"]) or any(cid not in by_id for cid, _, _ in checked):
            raise ValueError("Unknown or ambiguous band marker ID")
        indices = [(by_id[cid]["rangeIndex"], pre, post) for cid, pre, post in checked]
        pairs = _band_pairs(snapshot, report, expected_history_id, indices)
        for pair, (cid, _, _) in zip(pairs, checked, strict=True):
            pair.update(candidateId=cid, proposalId=current["proposalId"], mappingId=current["mappingId"],
                        marker=deepcopy(by_id[cid]["marker"]))
        return pairs


def _band_proposal(report, score, origin, expected_history_id):
    start = report["processedFrames"][0]
    rate = report["sampleRate"]
    if report["mapping"] is None or "simultaneousDuration" not in report:
        raise ValueError("Expected a score-bound history with simultaneous ranges")
    # Even a summary-only selection may now need interior ticks. Never interpolate.
    frames = [start, *(point["frames"][1] for point in report["points"])]
    mapping, ticks = _map_frames(score, origin, rate, frames)
    if mapping != report["mapping"]:
        raise ValueError("Band marker score or placement changed")
    duration = report["simultaneousDuration"]
    conditions = {k: report[k] for k in ("method", "fftSize", "blocksPerPoint", "splitsHz",
                                         "correlationFloorDbfs", "belowCorrelation",
                                         "minDurationMs", "minDurationFrames")}
    conditions["minBands"] = duration["minBands"]
    source = {k: report[k] for k in ("sourceId", "sampleRate", "sampleBits", "layout",
                                     "requestedFrames", "processedFrames", "pendingFrames")}
    mapping_id = identity([expected_history_id, mapping, ticks])
    # Sweep sorted disjoint spans once, keeping active-band changes inside the marker.
    spans = (span for group in report["correlationGroups"] for span in group["overlaps"]
             if len(span["intervalIndices"]) >= duration["minBands"])
    candidates = []
    for index, row in enumerate(duration["ranges"]):
        cursor, stop = row["frames"]
        evidence = []
        while cursor < stop:
            span = next(spans, None)
            if span is None or span["frames"][0] != cursor or not cursor < span["frames"][1] <= stop:
                raise ValueError("Incomplete simultaneous marker evidence")
            evidence.append(_band_span_evidence(report, span, ticks))
            cursor = span["frames"][1]
        candidate = dict(operation="stereo-band-marker", rangeIndex=index,
                         marker=_mapped_span(row["frames"], ticks), evidence=evidence, confidence=None)
        candidate["id"] = identity([mapping_id, candidate])
        candidates.append(candidate)
    if next(spans, None) is not None:
        raise ValueError("Unexpected simultaneous marker evidence")
    proposal = dict(contract="stereo-band-markers/1", stage="proposal", source=source,
                    historyId=expected_history_id, resultId=report["resultId"], mappingId=mapping_id,
                    mapping=mapping, conditions=conditions, sourceTicks=ticks, candidates=candidates)
    return dict(proposal, proposalId=identity(proposal))


def _band_span_evidence(report, span, ticks):
    """Find each band's minimum inside this overlap, not elsewhere in its longer run."""
    first, stop = span["pointRange"]
    points = report["points"]
    bands = []
    for index in span["intervalIndices"]:
        band_index = report["correlationIntervals"][index]["bandIndex"]
        peak = min(range(first, stop), key=lambda i: points[i]["bands"][band_index]["correlation"])
        band = points[peak]["bands"][band_index]
        bands.append(dict(intervalIndex=index, bandIndex=band_index,
                          lowHz=band["lowHz"], highHz=band["highHz"],
                          minPoint=peak, minCorrelation=band["correlation"],
                          leftDbfs=band["levels"]["left"]["dbfs"],
                          rightDbfs=band["levels"]["right"]["dbfs"]))
    return dict(_mapped_span(span["frames"], ticks), pointRange=span["pointRange"], bands=bands)


def _proposal(saved, mapped):
    report = mapped["report"]
    ticks = mapped["sourceTicks"]

    candidates = []
    for index, group in enumerate(report["groups"]):
        marker = _mapped_span(group["auditionFrames"], ticks)
        audition = _mapped_span(group.get("contextFrames", group["auditionFrames"]), ticks)
        evidence = []
        for item in group["evidence"]:
            end = item["endDecisionFrame"]
            evidence.append(dict(item,
                                 activatedAtTick=ticks[str(item["activatedAtFrame"])].copy(),
                                 endDecisionTick=None if end is None else ticks[str(end)].copy()))
        candidate = dict(operation="stereo-review-marker", groupIndex=index, marker=marker,
                         audition=audition, evidence=evidence, confidence=None)
        candidate["id"] = identity([mapped["mappingId"], candidate])
        candidates.append(candidate)

    source = {k: report[k] for k in ("sourceId", "sampleRate", "sampleBits", "layout",
                                     "requestedFrames", "processedFrames", "pendingFrames")}
    proposal = dict(contract="stereo-review-markers/1", stage="proposal", source=source,
                    reviewId=mapped["reviewId"], mappingId=mapped["mappingId"],
                    mapping=mapped["mapping"], conditions=saved["conditions"],
                    sourceTicks=ticks, candidates=candidates)
    return dict(proposal, proposalId=identity(proposal))


def recheck_markers(wav, record, score, proposal, *, origin, expected_proposal_id=None):
    """Return only freshly derived candidates after exact proposal comparison."""
    current = propose_markers(wav, record, score, origin=origin)
    _require_match(proposal, current, expected_proposal_id)
    return current


def _require_match(proposal, current, expected_proposal_id):
    if not isinstance(proposal, dict) or proposal.get("contract") != current["contract"]:
        raise ValueError("Expected a matching marker proposal contract")
    if expected_proposal_id is not None and current["proposalId"] != expected_proposal_id:
        raise ValueError("Unexpected marker proposal ID")
    if identity(proposal) != identity(current):
        raise ValueError("Marker proposal does not match current review and placement")


def audition_marker(wav, record, score, proposal, candidate_id, *, origin, expected_proposal_id=None):
    """Resolve an exact candidate ID and extract the checked audition range."""
    return audition_markers(wav, record, score, proposal, [candidate_id], origin=origin,
                            expected_proposal_id=expected_proposal_id)[0]


def audition_markers(wav, record, score, proposal, candidate_ids, *, origin,
                     expected_proposal_id=None, max_pcm_bytes=64 << 20):
    """Replay once and return complete, independently bounded clips in selection order."""
    integer(max_pcm_bytes, 1, 64 << 20)
    with _selected(wav, record, score, proposal, candidate_ids, origin,
                   expected_proposal_id) as (snapshot, review, current, selected):
        # Overlapping context is returned in each clip, so charge it each time.
        frames = sum(end-start for start, end in (c["audition"]["frames"] for c in selected))
        if frames * 2 * snapshot[3] > max_pcm_bytes:
            raise ValueError("Selected PCM exceeds byte limit")

        results = []
        for candidate in selected:
            group = review["report"]["groups"][candidate["groupIndex"]]
            clip = _clip(snapshot, group)
            if clip["frames"] != candidate["audition"]["frames"]:
                raise ValueError("Audition range changed")
            results.append(dict(candidateId=candidate["id"], proposalId=current["proposalId"],
                                mappingId=current["mappingId"], reviewId=current["reviewId"],
                                marker=candidate["marker"], audition=candidate["audition"], clip=clip))
        return results


@contextmanager
def _selected(wav, record, score, proposal, candidate_ids, origin, expected_proposal_id):
    if type(candidate_ids) not in (list, tuple) or not candidate_ids:
        raise ValueError("Expected a nonempty list or tuple of candidate IDs")
    ids = tuple(candidate_ids)
    if any(type(cid) is not str or not cid for cid in ids):
        raise ValueError("Expected a marker candidate ID")
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate marker candidate ID")

    saved = deepcopy(record)
    with _snapshot(wav) as snapshot:
        review = _recheck_snapshot(snapshot, saved)
        mapped = _map_checked(review, score, origin)
        current = _proposal(saved, mapped)
        _require_match(proposal, current, expected_proposal_id)
        candidates = current["candidates"]
        by_id = {c["id"]: c for c in candidates}
        if len(by_id) != len(candidates) or any(cid not in by_id for cid in ids):
            raise ValueError("Unknown or ambiguous marker candidate ID")
        yield snapshot, review, current, [by_id[cid] for cid in ids]


def marker_waveforms(wav, record, score, proposal, candidate_ids, *, origin,
                     frames_per_window, expected_proposal_id=None):
    """Summarize verified stereo auditions in request order without exporting PCM."""
    return _marker_windows(wav, record, score, proposal, candidate_ids, origin,
                           frames_per_window, expected_proposal_id, _window)


def marker_stereo_metrics(wav, record, score, proposal, candidate_ids, *, origin,
                          frames_per_window, expected_proposal_id=None, include_mono=False):
    """Measure full-band L/R and M/S RMS and zero-lag correlation including DC."""
    if type(include_mono) is not bool:
        raise ValueError("Expected boolean include_mono")
    summarize = partial(_stereo_metrics, include_mono=include_mono)
    results = _marker_windows(wav, record, score, proposal, candidate_ids, origin,
                              frames_per_window, expected_proposal_id, summarize)
    for result in results:
        result["measurement"] = "stereo-rms-zero-lag-dc/1"
    return results


def marker_mono_loss_intervals(wav, record, score, proposal, candidate_ids, *, origin,
                               frames_per_window, below_retained, expected_proposal_id=None,
                               min_input_power=0.0, min_duration_ms=0):
    """Group consecutive non-silent audition windows strictly below a power ratio."""
    _check_loss_settings(below_retained, min_input_power, min_duration_ms)
    views = marker_stereo_metrics(wav, record, score, proposal, candidate_ids, origin=origin,
                                  frames_per_window=frames_per_window, include_mono=True,
                                  expected_proposal_id=expected_proposal_id)
    boundaries = _loss_runs(views, below_retained, min_input_power, min_duration_ms)
    if boundaries:
        ticks = _loss_ticks(score, proposal, origin, views[0]["sampleRate"], boundaries)
        _map_loss_runs(views, ticks)
    return views


def prepare_mono_loss_review(wav, record, score, proposal, candidate_ids, *, origin,
                             frames_per_window, expected_proposal_id=None):
    """Verify a selection once and bind every possible window boundary for offline reuse."""
    views = marker_stereo_metrics(wav, record, score, proposal, candidate_ids, origin=origin,
                                  frames_per_window=frames_per_window, include_mono=True,
                                  expected_proposal_id=expected_proposal_id)
    boundaries = {v["audition"]["frames"][1] for v in views}
    boundaries.update(w["startFrame"] for v in views for w in v["windows"])
    ticks = _loss_ticks(score, proposal, origin, views[0]["sampleRate"], boundaries)
    body = dict(contract="mono-loss-review/1", proposalId=views[0]["proposalId"],
                views=views, sourceTicks=ticks)
    return dict(body, cacheId=identity(body))


def refilter_mono_loss(review, *, expected_cache_id, current_proposal_id, below_retained,
                       min_input_power=0.0, min_duration_ms=0, intervals_only=False):
    """Apply new thresholds to a pinned JSON snapshot. No file access or DSP replay."""
    if type(intervals_only) is not bool:
        raise ValueError("Expected boolean intervals_only")
    _check_loss_settings(below_retained, min_input_power, min_duration_ms)
    if (type(review) is not dict or review.get("contract") != "mono-loss-review/1"
            or type(expected_cache_id) is not str or review.get("cacheId") != expected_cache_id
            or type(current_proposal_id) is not str or review.get("proposalId") != current_proposal_id):
        raise ValueError("Unexpected mono loss review or stale proposal")
    try:
        body = deepcopy({k: v for k, v in review.items() if k != "cacheId"})
        if identity(body) != expected_cache_id:
            raise ValueError("Saved mono loss review changed")
        views = body["views"]
        _loss_runs(views, below_retained, min_input_power, min_duration_ms)
        _map_loss_runs(views, body["sourceTicks"])
        if intervals_only:
            return [_interval_summary(v, expected_cache_id) for v in views]
        return views
    except (KeyError, IndexError, TypeError, RecursionError) as exc:
        raise ValueError("Invalid mono loss review") from exc


def _interval_summary(view, cache_id):
    # windowRange and minWindow remain indices into the pinned candidate.
    summary = {k: v for k, v in view.items() if k != "windows"}
    return dict(summary, cacheId=cache_id, windowCount=len(view["windows"]))


def mono_loss_evidence(review, summary, interval, *, expected_cache_id, current_proposal_id,
                       below_retained, min_input_power=0.0, min_duration_ms=0):
    """Resolve one interval from an unchanged compact row under the current settings."""
    if type(summary) is not dict or type(interval) is not dict:
        raise ValueError("Expected a compact candidate and an interval")
    views = refilter_mono_loss(review, expected_cache_id=expected_cache_id,
                               current_proposal_id=current_proposal_id,
                               below_retained=below_retained, min_input_power=min_input_power,
                               min_duration_ms=min_duration_ms)
    matches = [v for v in views if v["candidateId"] == summary.get("candidateId")]
    if len(matches) != 1:
        raise ValueError("Unknown or ambiguous mono loss candidate")
    view, = matches
    current = _interval_summary(view, expected_cache_id)
    try:
        if identity(summary) != identity(current):
            raise ValueError("Mono loss summary changed or settings are stale")
        wanted = identity(interval)
    except (TypeError, RecursionError) as exc:
        raise ValueError("Invalid mono loss selection JSON") from exc

    # Only index with the regenerated interval, never a range supplied by the caller.
    for run in current.pop("intervals"):
        if identity(run) == wanted:
            first, stop = run["windowRange"]
            return dict(current, interval=run, windows=view["windows"][first:stop],
                        minWindowOffset=run["minWindow"]-first)
    raise ValueError("Interval does not belong to this mono loss candidate")


def audition_mono_loss(wav, review, summary, interval, *, expected_cache_id, current_proposal_id,
                       below_retained, min_input_power=0.0, min_duration_ms=0,
                       max_pcm_bytes=64 << 20, include_mono=False):
    """Attach original stereo PCM for just one verified mono loss interval."""
    if type(include_mono) is not bool:
        raise ValueError("Expected boolean include_mono")
    integer(max_pcm_bytes, 1, 64 << 20)
    detail = mono_loss_evidence(
        review, summary, interval, expected_cache_id=expected_cache_id,
        current_proposal_id=current_proposal_id, below_retained=below_retained,
        min_input_power=min_input_power, min_duration_ms=min_duration_ms)
    start, end = _span(detail["interval"]["frames"])
    first, stop = _span(detail["audition"]["frames"])
    if not first <= start < end <= stop:
        raise ValueError("Loss interval outside audition")
    with _snapshot(wav) as snapshot:
        _, digest, rate, width = snapshot
        if (digest != detail["sourceId"] or rate != detail["sampleRate"]
                or width*8 != detail["sampleBits"] or detail["layout"] != ["L", "R"]):
            raise ValueError("WAV does not match mono loss review")
        if (end-start)*(2*width + (4 if include_mono else 0)) > max_pcm_bytes:
            raise ValueError("Selected PCM exceeds byte limit")
        detail["clip"] = _pcm_range(snapshot, start, end)
    if include_mono:
        detail["monoClip"] = _mono_preview(detail["clip"])
    return detail


def _loss_ticks(score, proposal, origin, rate, boundaries):
    # Interior window boundaries may not be present in the marker proposal.
    data = bounded(score, 1_000_000)
    if sha(data) != proposal["mapping"]["scoreSha256"]:
        raise ValueError("Score changed while mapping loss intervals")
    frames = sorted(boundaries)
    positions = read_core_source_tick_positions(
        data, frames, rate, origin, 1_000_000, 50_000)
    return {str(f): [p.numerator, p.denominator] for f, p in zip(frames, positions, strict=True)}


def _map_loss_runs(views, ticks):
    for view in views:
        for interval in view["intervals"]:
            interval.update(_mapped_span(interval["frames"], ticks))


def aggregate_marker_stereo(wav, record, score, proposal, candidate_ids, *, origin,
                            expected_proposal_id=None, scope="audition", include_mono=False):
    """Measure marker or audition unions, optionally comparing both in one replay."""
    if type(include_mono) is not bool:
        raise ValueError("Expected boolean include_mono")
    if scope not in ("marker", "audition", "both"):
        raise ValueError("Expected marker, audition or both")
    scopes = ("marker", "audition") if scope == "both" else (scope,)
    with _selected(wav, record, score, proposal, candidate_ids, origin,
                   expected_proposal_id) as (snapshot, _, current, selected):
        stream, digest, rate, width = snapshot
        ranges = {name: _union_ranges(selected, name) for name in scopes}
        # Each scope has disjoint ranges. Toggle membership at their endpoints,
        # sharing the integer sums wherever both measurements need the same PCM.
        events = {}
        for name, spans in ranges.items():
            for span in spans:
                for frame in span:
                    events.setdefault(frame, set()).add(name)
        active = set()
        sums = {name: (0, 0, 0) for name in scopes}
        previous = 0
        for frame in sorted(events):
            if active:
                stream.setpos(previous)
                left, right, cross = _stereo_sums(stream, width, frame-previous)
                for name in active:
                    ll, rr, lr = sums[name]
                    sums[name] = ll+left, rr+right, lr+cross
            active.symmetric_difference_update(events[frame])
            previous = frame

        results = {}
        for name, spans in ranges.items():
            count = sum(end-start for start, end in spans)
            results[name] = dict(
                measurement="stereo-rms-zero-lag-dc/1", aggregation=name+"-union",
                candidateIds=[c["id"] for c in selected], proposalId=current["proposalId"],
                mappingId=current["mappingId"], reviewId=current["reviewId"],
                sourceId=digest, sampleRate=rate, sampleBits=8*width, layout=["L", "R"],
                ranges=[_mapped_span(span, current["sourceTicks"]) for span in spans],
                frames=count, **_stereo_result(width, count, *sums[name], include_mono=include_mono))
        return results if scope == "both" else results[scope]


def _union_ranges(selected, scope):
    ranges = []
    for start, end in sorted(c[scope]["frames"] for c in selected):
        if ranges and start <= ranges[-1][1]:
            ranges[-1][1] = max(ranges[-1][1], end)
        else:
            ranges.append([start, end])
    return ranges


def _stereo_metrics(stream, width, start, count, *, include_mono):
    sums = _stereo_sums(stream, width, count)
    return dict(startFrame=start, frames=count,
                **_stereo_result(width, count, *sums, include_mono=include_mono))


def marker_scope_points(wav, record, score, proposal, candidate_ids, *, origin,
                        frames_per_window, expected_proposal_id=None):
    """Return simultaneous L/R samples at each window's earliest absolute channel peak."""
    results = _marker_windows(wav, record, score, proposal, candidate_ids, origin,
                              frames_per_window, expected_proposal_id, _scope_point)
    for result in results:
        result["selection"] = "first-absolute-channel-peak"
        result["points"] = result.pop("windows")
    return results


def _scope_point(stream, width, start, count):
    best = -1.
    pos = start
    for block in _read_pcm_blocks(stream, count, width, 2, 4096):
        # The first interleaved maximum also identifies the earliest winning frame.
        index = max(range(len(block)), key=lambda i: abs(block[i]))
        level = abs(block[index])
        if level > best:
            best = level
            frame = pos + index//2
            left = index - index%2
            pair = [block[left], block[left+1]]
        pos += len(block)//2
    if pos != start + count or best < 0:
        raise ValueError("Incomplete stereo scope window")
    return dict(startFrame=start, frames=count, sourceFrame=frame, pairLinear=pair)


def _marker_windows(wav, record, score, proposal, candidate_ids, origin,
                    frames_per_window, expected_proposal_id, summarize):
    integer(frames_per_window, 1, 2**31-1)
    with _selected(wav, record, score, proposal, candidate_ids, origin,
                   expected_proposal_id) as (snapshot, review, current, selected):
        spans = [c["audition"]["frames"] for c in selected]
        if sum((b-a+frames_per_window-1)//frames_per_window for a, b in spans) > 4096:
            raise ValueError("More than 4096 waveform windows")
        stream, digest, rate, width = snapshot
        results = []
        for candidate, (start, end) in zip(selected, spans, strict=True):
            stream.setpos(start)
            windows = [summarize(stream, width, pos, min(end-pos, frames_per_window))
                       for pos in range(start, end, frames_per_window)]
            results.append(dict(candidateId=candidate["id"], proposalId=current["proposalId"],
                                mappingId=current["mappingId"], reviewId=current["reviewId"],
                                marker=candidate["marker"], audition=candidate["audition"],
                                sourceId=digest, sampleRate=rate, sampleBits=8*width,
                                layout=["L", "R"], framesPerWindow=frames_per_window,
                                windows=windows))
        return results


def _window(stream, width, start, count):
    # Keep the earliest position on ties, including ties across decoder blocks.
    low, high = [2., 2.], [-2., -2.]
    first_low, first_high = [None, None], [None, None]
    pos = start
    for block in _read_pcm_blocks(stream, count, width, 2, 4096):
        for ch in range(2):
            samples = block[ch::2]
            lo, hi = min(samples), max(samples)
            if lo < low[ch]:
                low[ch], first_low[ch] = lo, pos + samples.index(lo)
            if hi > high[ch]:
                high[ch], first_high[ch] = hi, pos + samples.index(hi)
        pos += len(block)//2
    if pos != start + count:
        raise ValueError("Incomplete waveform window")
    return dict(startFrame=start, frames=count, minLinear=low, maxLinear=high,
                minFrame=first_low, maxFrame=first_high,
                peakLinear=[max(abs(a), abs(b)) for a, b in zip(low, high)])


def recheck_marker_waveforms(wav, record, score, proposal, candidate_ids, saved_views, *,
                             origin, frames_per_window, expected_proposal_id=None):
    """Replay the requested selection once and return fresh results only on a full match."""
    integer(frames_per_window, 1, 2**31-1)
    if (type(candidate_ids) not in (list, tuple) or not candidate_ids
            or type(saved_views) is not list or len(saved_views) != len(candidate_ids)
            or len(saved_views) > 4096):
        raise ValueError("Expected one saved waveform per requested marker")
    ids = tuple(candidate_ids)
    count = 0
    for cid, view in zip(ids, saved_views, strict=True):
        if (type(view) is not dict or view.get("candidateId") != cid
                or view.get("framesPerWindow") != frames_per_window
                or type(view.get("windows")) is not list or not view["windows"]):
            raise ValueError("Saved waveform selection or resolution changed")
        count += len(view["windows"])
        if count > 4096:
            raise ValueError("More than 4096 saved waveform windows")

    try:
        saved_id = identity(saved_views)
    except (TypeError, ValueError, RecursionError) as exc:
        raise ValueError("Invalid saved waveform JSON") from exc
    current = marker_waveforms(wav, record, score, proposal, ids, origin=origin,
                               frames_per_window=frames_per_window,
                               expected_proposal_id=expected_proposal_id)
    if identity(current) != saved_id:
        raise ValueError("Saved waveforms do not match the current audio and placement")
    return current


def coarsen_marker_waveform(view, *, frames_per_window):
    """Merge aligned windows from one trusted marker view without reopening the WAV."""
    try:
        step = integer(view["framesPerWindow"], 1, 2**31-1)
        integer(frames_per_window, step, 2**31-1)
        if frames_per_window % step:
            raise ValueError("Target width must be a multiple of the current width")
        start, end = _span(view["audition"]["frames"])
        windows = view["windows"]
        if (view["layout"] != ["L", "R"] or type(windows) is not list
                or len(windows) != (end-start+step-1)//step or len(windows) > 4096):
            raise ValueError("Expected complete stereo waveform coverage")
        for i, window in enumerate(windows):
            pos = start + i*step
            _check_window(window, pos, min(pos+step, end))
    except (KeyError, TypeError, IndexError) as exc:
        raise ValueError("Invalid marker waveform") from exc

    factor = frames_per_window // step
    result = deepcopy({k: v for k, v in view.items() if k != "windows"})
    result["framesPerWindow"] = frames_per_window
    result["windows"] = [_merge_windows(windows[i:i+factor])
                         for i in range(0, len(windows), factor)]
    return result


def _check_window(window, start, end):
    integer(window["startFrame"], start, start)
    integer(window["frames"], end-start, end-start)
    for key in ("minLinear", "maxLinear", "peakLinear", "minFrame", "maxFrame"):
        if type(window[key]) is not list or len(window[key]) != 2:
            raise ValueError("Expected two waveform channels")
    for ch in range(2):
        lo, hi, peak = (window[k][ch] for k in ("minLinear", "maxLinear", "peakLinear"))
        a = integer(window["minFrame"][ch], start, end-1)
        b = integer(window["maxFrame"][ch], start, end-1)
        if (any(type(v) not in (int, float) for v in (lo, hi, peak))
                or not -1 <= lo <= hi < 1 or peak != max(abs(lo), abs(hi))
                or (lo == hi and (a != start or b != start)) or (lo != hi and a == b)):
            raise ValueError("Inconsistent waveform extrema")


def _merge_windows(group):
    # Contiguous input is chronological. min and max retain the first equal key.
    merged = dict(startFrame=group[0]["startFrame"], frames=sum(w["frames"] for w in group))
    for name, choose in (("min", min), ("max", max)):
        values, positions = name+"Linear", name+"Frame"
        winners = [choose(group, key=lambda w: w[values][ch]) for ch in range(2)]
        merged[values] = [w[values][ch] for ch, w in enumerate(winners)]
        merged[positions] = [w[positions][ch] for ch, w in enumerate(winners)]
    merged["peakLinear"] = [max(w["peakLinear"][ch] for w in group) for ch in range(2)]
    return merged
