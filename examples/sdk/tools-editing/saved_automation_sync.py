"""Replay scoped saved automation views from observed, durable checkpoints."""

import json

from native_parameter_sync import check_replay_parity, replay_views
from native_plugin_state_package import LIMITS
from ostf_sdk import ByteSequence, inspect_edition_ostfp

AT_TICK = 4
LANES = ("vst3-gain-lane", "clap-gain-lane")


def _project_views(archive, source_ticks=(AT_TICK, AT_TICK), *, allow_absent=False):
    project = inspect_edition_ostfp(archive, LIMITS)
    points = []
    for lane, tick in zip(LANES, source_ticks, strict=True):
        point = next((row for row in project.inspect_production_automation(tick) if row.lane_id == lane), None)
        if (point is None or point.target_kind != "device" or
                (point.source != "point" and not (allow_absent and point.source in ("held", "unresolved-baseline")))):
            raise RuntimeError("Expected a saved device lane with an allowed point state")
        points.append({"laneId": lane, "atTick": tick, "normalizedValue": point.value if point.source == "point" else None})
    score = json.loads(project.score.original.copy_bytes())
    views = {"all": {"points": points}, "vst3": {"points": points[:1]}, "score": {"title": score["song"]["title"]}}
    return {scope: ByteSequence.capture(json.dumps(view, separators=(",", ":")).encode(), 4096)
            for scope, view in views.items()}


def check_saved_automation_sync(directory, checkpoints, *, competing=False, native=None):
    directory.mkdir()
    narrow_at = None if competing else "narrow"
    trace = replay_views(checkpoints, _project_views, narrow_at=narrow_at)
    expected = ({"open": (1, [], .25, .125), "winner": (2, ["editor", "watcher"], .25, .0625),
                 "conflict": (2, [], .25, .0625), "rebased": (3, ["editor", "watcher"], .125, .0625),
                 "undo": (4, ["editor", "watcher"], .25, .0625), "stale-after-undo": (4, [], .25, .0625),
                 "fresh": (5, ["editor", "watcher"], .125, .0625)} if competing else
                {"open": (1, [], .25, .125), "preview": (1, [], .25, .125), "denied": (1, [], .25, .125),
                 "apply": (2, ["editor", "watcher"], .125, .125), "narrow": (2, [], .125, .125),
                 "stale": (2, [], .125, .125), "undo": (3, ["editor", "watcher"], .25, .125)})
    if [entry["stage"] for entry in trace] != list(expected):
        raise RuntimeError("Unexpected automation checkpoint sequence")
    for entry in trace:
        name = entry["stage"]
        revision, refreshed, vst3, clap = expected[name]
        points = [{"laneId": lane, "atTick": AT_TICK, "normalizedValue": value}
                  for lane, value in zip(LANES, (vst3, clap), strict=True)]
        if (entry["revision"], entry["refreshed"], entry["selection"], entry["watcher"]) != (
            revision, refreshed, "clap", {"points": points[:1]}
        ):
            raise RuntimeError(f"Unexpected revision or VST3 view at {name}")
        if not competing and name in ("narrow", "stale", "undo"):
            if list(entry["editor"]) != ["title"]:
                raise RuntimeError("Retired automation scope was still visible")
            if name == "narrow" and entry["retiringEditor"] != {"points": points}:
                raise RuntimeError("The editor lost its authorized view before narrowing")
        elif entry["editor"] != {"points": points}:
            raise RuntimeError("The editor's background view differs from the committed points")
    return check_replay_parity(directory, checkpoints, trace, {
        "savedAutomation": {"atTick": AT_TICK, "laneIds": LANES},
        "narrowAt": narrow_at,
    }, native)


def check_saved_insertion_sync(directory, checkpoints, *, native=None):
    expected = {
        "open": (1, None, .125), "preview": (1, None, .125), "denied": (1, None, .125),
        "insert": (2, .125, .125), "undo": (3, None, .125), "other-lane": (4, None, .0625),
        "stale-insert": (4, None, .0625), "rebased-insert": (5, .125, .0625),
        "rebased-undo": (6, None, .0625), "same-tick-winner": (7, .375, .0625),
        "conflict": (7, .375, .0625), "stale": (7, .375, .0625), "occupied": (7, .375, .0625),
    }
    return _check_point_presence_sync(directory, checkpoints, (2, AT_TICK), expected, "insertion", native)


def check_saved_removal_sync(directory, checkpoints, *, native=None):
    expected_vst3 = {
        "open": (1, .5), "preview": (1, .5), "denied": (1, .5),
        "remove": (2, None), "undo": (3, .5), "winner": (4, .75),
        "conflict": (4, .75), "stale": (4, .75), "fresh": (5, None),
        "fresh-undo": (6, .75), "single-point": (7, .5), "last-point": (7, .5),
    }
    # The final fixture drops other points only from the VST3 lane.
    expected = {stage: (revision, value, .125) for stage, (revision, value) in expected_vst3.items()}
    return _check_point_presence_sync(directory, checkpoints, (1, AT_TICK), expected, "removal", native)


def _check_point_presence_sync(directory, checkpoints, ticks, expected, operation, native):
    directory.mkdir()
    trace = replay_views(checkpoints, lambda archive: _project_views(archive, ticks, allow_absent=True), narrow_at=None)
    if [entry["stage"] for entry in trace] != list(expected):
        raise RuntimeError(f"Unexpected {operation} checkpoint sequence")
    previous = 1
    for entry in trace:
        revision, vst3, clap = expected[entry["stage"]]
        refreshed = ["editor", "watcher"] if revision != previous else []
        points = [{"laneId": lane, "atTick": tick, "normalizedValue": value}
                  for lane, tick, value in zip(LANES, ticks, (vst3, clap), strict=True)]
        if (entry["revision"], entry["refreshed"], entry["selection"], entry["editor"], entry["watcher"]) != (
            revision, refreshed, "clap", {"points": points}, {"points": points[:1]}
        ):
            raise RuntimeError(f"Unexpected {operation} view at {entry['stage']}")
        previous = revision
    return check_replay_parity(directory, checkpoints, trace, {
        "savedAutomation": {"laneIds": LANES, "sourceTicks": ticks, "allowAbsent": True},
        "savedPointOperation": operation,
        "narrowAt": None,
    }, native)
