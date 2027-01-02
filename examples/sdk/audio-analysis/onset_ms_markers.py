# SPDX-License-Identifier: MIT
"""Read-only marker candidates derived from a replayed stereo review."""
from copy import deepcopy

from analysis import identity
from onset_ms_ticks import map_review_ticks


def propose_markers(wav, record, score, *, origin, expected_id=None, expected_mapping_id=None):
    """One candidate per review group. Context never changes the marker span."""
    saved = deepcopy(record)
    mapped = map_review_ticks(wav, saved, score, origin=origin, expected_id=expected_id,
                              expected_mapping_id=expected_mapping_id)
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
    if not isinstance(proposal, dict) or proposal.get("contract") != "stereo-review-markers/1":
        raise ValueError("Expected a stereo review marker proposal")
    current = propose_markers(wav, record, score, origin=origin)
    if expected_proposal_id is not None and current["proposalId"] != expected_proposal_id:
        raise ValueError("Unexpected marker proposal ID")
    if identity(proposal) != identity(current):
        raise ValueError("Marker proposal does not match current review and placement")
    return current
