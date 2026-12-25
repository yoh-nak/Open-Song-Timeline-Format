"""Opt-in stateful offline engines. State blobs are opaque data to the host."""
import base64

from ._offline_singing import _require
from ._singing_range import _affected
from ._singing_transport import _prepare, _wire


def _stateful(job):
    policy = job["capabilities"].get("range")
    return isinstance(policy, dict) and policy.get("mode") in (
        "causal-checkpoints/1", "bounded-lookahead/1")


def _checkpoints(job, points):
    """One bounded, ordered state immediately before each event's first sample."""
    events = job["phonemes"]
    _require(isinstance(points, list) and len(events) == len(points), "missing checkpoint")
    total = 0
    for event, point in zip(events, points):
        _require(isinstance(point, dict) and set(point) == {"eventId", "frame", "state"}
                 and point["eventId"] == event["id"] and type(point["frame"]) is int
                 and point["frame"] == event["startFrame"], "misplaced checkpoint")
        state = point["state"]
        _require(isinstance(state, str) and 0 < len(state) <= 65536, "invalid checkpoint size")
        total += len(state)
        _require(total <= 4 * 1024 * 1024, "checkpoint budget exceeded")
        base64.b64decode(state, validate=True)
    if "resume" in job:
        _require(_wire(points[0]) == _wire(job["resume"]), "engine did not restore checkpoint")
    return points


def _resume(old, job, points):
    """Render through the end: a pitch change can alter every subsequent cycle."""
    policy = job["capabilities"]["range"]
    timing = job["capabilities"]["timing"]
    ahead = timing["lookaheadFrames"]
    if (not _stateful(job) or (ahead and policy["mode"] != "bounded-lookahead/1")
            or not isinstance(policy.get("stateFormat"), str)
            or not policy["stateFormat"] or not points):
        return None
    # The left phone changes duration too. Its unchanged onset, not the new
    # boundary or note gate, is the earliest possible influence before lookahead.
    shared = (policy["mode"] == "bounded-lookahead/1" and ahead > 0
              and policy.get("boundaryReuse") in ("shared-edge/1", "rest-edge/1"))
    affected = _affected(old, job, shared_edges=shared,
                         rest_edges=shared and policy["boundaryReuse"] == "rest-edge/1")
    if affected is None:
        return None
    if not affected:
        return ()
    return _resume_from(job, points, affected[0]["startFrame"])


def _resume_from(job, points, onset):
    timing = job["capabilities"]["timing"]
    ahead = timing["lookaheadFrames"]
    shape = job["pcm"]
    end = shape["startFrame"] + shape["frameCount"]
    # Output at t can depend on input through t + ahead. A snapshot taken
    # before sample t may therefore depend on input through t - 1 + ahead.
    left = onset - ahead
    events = job["phonemes"]
    index = next((i for i in range(len(events)-1, -1, -1)
                  if events[i]["startFrame"] <= left), None)
    if index is None or events[index]["startFrame"] == shape["startFrame"]:
        return None
    start = events[index]["startFrame"]
    pcm = dict(shape, startFrame=start, frameCount=end-start)
    context = _prepare(dict(job, resume=points[index], pcm=pcm, phonemes=events[index:]),
                       job["capabilities"])
    return context, left, end + timing["tailFrames"]


def _verify_overlap(job, plan, prior, rendered):
    """Refuse any change in the rerendered prefix outside the declared influence."""
    context, left, _ = plan
    begin = context["pcm"]["startFrame"]
    offset = 2 * (begin - job["pcm"]["startFrame"])
    size = 2 * (left - begin)
    _require(0 <= size <= len(rendered) and rendered[:size] == prior[offset:offset+size],
             "checkpoint overlap differs before declared lookahead")
