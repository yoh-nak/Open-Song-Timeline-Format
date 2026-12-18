"""Opt-in causal offline engines. State blobs are opaque data to the host."""
import base64

from ._offline_singing import _require
from ._singing_range import _affected
from ._singing_transport import _prepare, _wire


def _causal(job):
    policy = job["capabilities"].get("range")
    return isinstance(policy, dict) and policy.get("mode") == "causal-checkpoints/1"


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
    if (timing["lookaheadFrames"] or not isinstance(policy.get("stateFormat"), str)
            or not policy["stateFormat"] or not points):
        return None
    affected = _affected(old, job)
    if affected is None:
        return None
    if not affected:
        return ()
    start = affected[0]["startFrame"]
    shape = job["pcm"]
    end = shape["startFrame"] + shape["frameCount"]
    if start == shape["startFrame"]:
        return None
    events = job["phonemes"]
    index = events.index(affected[0])
    pcm = dict(shape, startFrame=start, frameCount=end-start)
    context = _prepare(dict(job, resume=points[index], pcm=pcm, phonemes=events[index:]),
                       job["capabilities"])
    return context, start, end + timing["tailFrames"]
