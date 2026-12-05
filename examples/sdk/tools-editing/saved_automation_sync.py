"""Replay scoped saved automation views from observed, durable checkpoints."""

import json

from native_parameter_sync import check_replay_parity, replay_views
from native_plugin_state_package import LIMITS
from ostf_sdk import ByteSequence, inspect_edition_ostfp

AT_TICK = 4
LANES = ("vst3-gain-lane", "clap-gain-lane")


def _project_views(archive):
    project = inspect_edition_ostfp(archive, LIMITS)
    rows = {row.lane_id: row for row in project.inspect_production_automation(AT_TICK)}
    points = []
    for lane in LANES:
        point = rows[lane]
        if point.target_kind != "device" or point.source != "point":
            raise RuntimeError("Expected an evaluated point in the saved device lane")
        points.append({"laneId": lane, "atTick": AT_TICK, "normalizedValue": point.value})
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
