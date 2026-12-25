"""Optional reuse of placed stems from deterministic offline engines."""
import hashlib

from ._singing_transport import _prepare, _wire


def _digest(job):
    return hashlib.sha256(_wire({k: v for k, v in job.items() if k != "requestId"})).hexdigest()


def _shared_edges(old, job, *, rest_edges=False):
    """Preserve outside edges. A moved rest must stay open on both clocks."""
    before, after = old["phonemes"], job["phonemes"]
    def span(event):
        return ((event["startFrame"], event.get("start_tick")),
                (event["endFrame"], event.get("end_tick")))
    old_end = new_end = None
    for prior, event in zip(before, after, strict=True):
        old_start, a = span(prior)
        new_start, b = span(event)
        if prior.get("note_id") != event.get("note_id"):
            return False
        if old_start != new_start or old_end != new_end:
            if old_end is None or old_start[1] is None or new_start[1] is None:
                return False
            if old_end != old_start or new_end != new_start:
                if not rest_edges or not all(
                    type(end[1]) is int and type(start[1]) is int
                    and end[0] < start[0] and end[1] < start[1]
                    for end, start in ((old_end, old_start), (new_end, new_start))
                ):
                    return False
        if old_start[0] >= a[0] or new_start[0] >= b[0]:
            return False
        old_end, new_end = a, b
    return old_end == new_end


def _affected(old, job, *, shared_edges=False, rest_edges=False):
    # All metadata except explicitly scoped controls must match. In particular a
    # tempo, alignment, capability, placement or engine change invalidates reuse.
    scoped = {"sourceSha256", "requestId", "unsupported", "units", "notes", "pitchCurves", "phonemes"}
    def fixed(r):
        return _wire({k: v for k, v in r.items() if k not in scoped})

    if fixed(old) != fixed(job):
        return None
    if len(old["phonemes"]) != len(job["phonemes"]):
        return None
    if shared_edges and not _shared_edges(old, job, rest_edges=rest_edges):
        return None

    def changed(key, field):
        def index(r):
            return {v[field]: _wire(v) for v in r[key]}
        a, b = index(old), index(job)
        return {k for k in a.keys() | b.keys() if a.get(k) != b.get(k)}

    units = changed("units", "id")
    notes = changed("notes", "id") | changed("pitchCurves", "targetNoteId")
    affected = []
    for index, (prior, event) in enumerate(zip(old["phonemes"], job["phonemes"])):
        if any(prior[k] != event[k] for k in ("id", "resolvedNoteId", "unit_id")):
            return None
        if not shared_edges and any(prior[k] != event[k] for k in ("startFrame","endFrame")):
            return None
        if shared_edges and rest_edges and index and (
                prior["startFrame"] != event["startFrame"] or prior.get("start_tick") != event.get("start_tick")):
            # The previous phone can shape its release from the length of the
            # silence. Never resume from the shifted onset's old checkpoint.
            left = job["phonemes"][index-1]
            if left["endFrame"] < event["startFrame"] and (not affected or affected[-1] is not left):
                affected.append(left)
        if prior != event or event["unit_id"] in units or event["resolvedNoteId"] in notes:
            affected.append(event)
    return affected


def _window(old, job):
    """Return None for full render, () for reuse, or (context job, copy start, copy end)."""
    caps = job["capabilities"]
    policy = caps.get("range")
    if not isinstance(policy, dict) or policy.get("mode") != "independent-phonemes/1":
        return None
    history = policy.get("tailHistoryFrames")
    if type(history) is not int or not 0 <= history <= 96000:
        return None
    affected = _affected(old, job)
    if affected is None:
        return None
    if not affected:
        return ()
    shape = job["pcm"]
    origin = shape["startFrame"]
    end = origin + shape["frameCount"]
    timing = caps["timing"]
    ahead = timing["lookaheadFrames"]
    # A future peak may alter earlier output. Recompute those samples too.
    left = max(origin, affected[0]["startFrame"] - ahead)
    right = affected[-1]["endFrame"]
    tail = timing["tailFrames"]
    if tail and right > end - history:
        right = end + tail
    begin = min(left, max(origin, end - history)) if right > end else left
    stop = min(end, right + ahead)
    # Send complete intersecting events so phase never restarts inside a phone.
    phones = [e for e in job["phonemes"] if e["startFrame"] < stop and e["endFrame"] > begin]
    begin = min(begin, phones[0]["startFrame"])
    stop = max(stop, phones[-1]["endFrame"])
    if begin == origin and stop == end:
        return None
    shape = dict(shape, startFrame=begin, frameCount=stop-begin)
    context = _prepare(dict(job, pcm=shape, phonemes=phones), caps)
    return context, left, right


def _splice(job, prior, plan, rendered):
    context, left, right = plan
    start = 2 * (left - job["pcm"]["startFrame"])
    offset = 2 * (left - context["pcm"]["startFrame"])
    length = 2 * (right - left)
    if offset < 0 or offset + length > len(rendered) or start + length > len(prior):
        raise ValueError("invalid replacement extent")
    return prior[:start] + rendered[offset:offset+length] + prior[start+length:]
