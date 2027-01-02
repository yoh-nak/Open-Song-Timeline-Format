# SPDX-License-Identifier: MIT
"""Read-only marker candidates derived from a replayed stereo review."""
from contextlib import contextmanager
from copy import deepcopy

from analysis import identity, integer
from pcm16_wav import _read_pcm_blocks
from onset_ms_pcm import _clip, _recheck_snapshot, _snapshot
from onset_ms_ticks import _map_checked, map_review_ticks


def propose_markers(wav, record, score, *, origin, expected_id=None, expected_mapping_id=None):
    """One candidate per review group. Context never changes the marker span."""
    saved = deepcopy(record)
    mapped = map_review_ticks(wav, saved, score, origin=origin, expected_id=expected_id,
                              expected_mapping_id=expected_mapping_id)
    return _proposal(saved, mapped)


def _proposal(saved, mapped):
    report = mapped["report"]
    ticks = mapped["sourceTicks"]

    def span(frames):
        return dict(frames=list(frames), sourceTicks=[ticks[str(f)].copy() for f in frames])

    candidates = []
    for index, group in enumerate(report["groups"]):
        marker = span(group["auditionFrames"])
        audition = span(group.get("contextFrames", group["auditionFrames"]))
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
    if not isinstance(proposal, dict) or proposal.get("contract") != "stereo-review-markers/1":
        raise ValueError("Expected a stereo review marker proposal")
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
            windows = [_window(stream, width, pos, min(end-pos, frames_per_window))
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
