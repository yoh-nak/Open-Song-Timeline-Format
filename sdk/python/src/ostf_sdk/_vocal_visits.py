"""Flatten one resolved finite plan onto the vocal project's performance clock."""
from bisect import bisect_right

from ._native_session import _project_finite_visit_route
from ._validation import (_take_group_budget, _unique_visit_record, _visit_window_notes,
                          MAX_SAFE_INTEGER)


def project(parsed, timeline, plan_id, require, warn):
    path = "/options/performancePlanId"
    require(isinstance(plan_id, str) and plan_id.strip(), "invalid", "PLAN_ID", path)
    require("clipChoices" not in parsed, "unsupported", "CLIP_CHOICES", "/clipChoices")
    spend = _take_group_budget(100000)
    plans = parsed.get("performancePlans", [])
    require(isinstance(plans, list) and sum(isinstance(p, dict) and p.get("id") == plan_id for p in plans) == 1,
            "invalid", "PLAN_ID", path)
    plan = _unique_visit_record(plans, plan_id, spend)
    require(plan.get("mode") == "orderedFinite", "unsupported", "PLAN_MODE", path)
    visits, groups, _ = _project_finite_visit_route(parsed, plan, spend)
    require(visits, "invalid", "EMPTY_PLAN", path)
    segments = [item for group in groups for item in group["segments"]]
    require(len(segments) <= 256, "limit", "PLAN_SEGMENTS", path)
    end = segments[-1]["performanceStartTick"] + segments[-1]["durationTicks"]
    require(end <= 2**31 - 1, "limit", "PLAN_DURATION", path)
    times, clips = {}, set()
    for item in _visit_window_notes(parsed, plan_id, 0, MAX_SAFE_INTEGER, spend):
        note = item.note
        require(note.probability == 1, "unsupported", "PLAN_PROBABILITY", path)
        clips.add((note.track_id, note.clip_id))
        times.setdefault(note.id, []).append((item.performance_start_tick, item.performance_end_tick))
        if item.performance_end_tick - item.performance_start_tick < note.end_tick - note.start_tick:
            warn("VISIT_GATE_TRUNCATED", path)
    clock = {"duration": end}
    for field in ("tempoChanges", "meterChanges"):
        rows = timeline[field]
        positions = [r["at"] for r in rows]
        out = clock[field] = []
        previous = None
        for segment in segments:
            start = segment["sourceStartTick"]
            stop = start + segment["durationTicks"]
            offset = segment["performanceStartTick"] - start
            index = bisect_right(positions, start) - 1
            while index < len(rows) and positions[index] < stop:
                spend()
                row = rows[index]
                value = row["bpm"] if field == "tempoChanges" else (row["numerator"], row["denominator"])
                if value != previous:
                    out.append(dict(row, at=max(start, row["at"]) + offset))
                    previous = value
                index += 1
    warn("FINITE_PLAN_RENDERED", path)
    return times, clips, clock, dict(id=plan_id, visits=len(visits), segments=len(segments), durationTicks=end)
