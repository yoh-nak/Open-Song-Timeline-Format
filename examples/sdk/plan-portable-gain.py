# SPDX-License-Identifier: MIT
"""Compile a saved Portable DSP gain lane into excerpt-relative DSP events."""

from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction
import json
from math import ceil
from pathlib import Path

from ostf_sdk import OstfpInspection, OstfpLimits, SdkError, open_project, read_core_source_frame_positions


LIMITS = OstfpLimits(max_archive_bytes=16 * 1024 * 1024, max_expanded_bytes=16 * 1024 * 1024, max_members=256)


def only(items, description):
    if len(items) != 1:
        raise ValueError(f"Expected one {description}.")
    return items[0]


def linear_events(ticks, positions, points, frames, initial, static, mapped):
    """Compile each affine section on the sample grid, including clipped sections."""
    point_ticks = [point["atTick"] for point in points]
    events = []
    current = initial
    for left_tick, right_tick, left, right in zip(ticks[:-1], ticks[1:], positions[:-1], positions[1:], strict=True):
        first, stop = ceil(left), min(frames, ceil(right))
        if first >= stop:
            continue
        index = bisect_right(point_ticks, left_tick) - 1
        if index < 0:
            first_gain = last_gain = static
        elif index == len(points) - 1:
            first_gain = last_gain = mapped(points[index]["value"])
        else:
            prior, following = points[index:index + 2]

            def gain_at(frame):
                tick = left_tick + (frame - left) * (right_tick - left_tick) / (right - left)
                ratio = (tick - prior["atTick"]) / (following["atTick"] - prior["atTick"])
                return mapped(prior["value"] + (following["value"] - prior["value"]) * float(ratio))

            first_gain, last_gain = gain_at(first), gain_at(stop - 1)

        if current != first_gain:
            events.append({"frame": first, "linearGain": first_gain, "rampFrames": 0})
        if last_gain != first_gain:
            # The smoother advances one step on the frame receiving a ramp event.
            events.append({"frame": first + 1, "linearGain": last_gain, "rampFrames": stop - first - 1})
        current = last_gain
    return events


def prepare_gain_plan(archive, lane_id, start_tick, end_tick, *, track_id=None):
    """Read verified members and resolve one normalized lane for a gain effect."""
    if type(start_tick) is not int or type(end_tick) is not int or not 0 <= start_tick < end_tick:
        raise ValueError("Expected a nonnegative, half-open Source Tick interval.")
    project = open_project(archive, LIMITS)
    if not isinstance(project, OstfpInspection):
        raise ValueError("Expected an OSTFP with Production and Portable DSP documents.")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())

    def document(role):
        entry = only([row for row in manifest["documents"] if row["role"] == role], f"{role} document")
        return json.loads(project.read_member(entry["path"]).copy_bytes())

    production, dsp = document("productionSession"), document("dsp")
    lanes = production.get("automation", [])
    lane = only([row for row in lanes if row["id"] == lane_id], "saved automation lane with that ID")
    target = lane["target"]
    if target["kind"] != "device" or lane["interpolation"] not in ("step", "linear") or lane["valueType"] != "number":
        raise ValueError("The lane must be normalized numeric step or linear automation of a device parameter.")
    device_id = target["deviceId"]
    device = only([row for row in project.portable_device_dependencies if row.device_id == device_id],
                  "selected Portable DSP device")
    if device.status != "mapped" or not device.enabled or device.bypass:
        raise ValueError("The selected Portable DSP effect must be available, enabled and active.")
    if track_id is not None:
        channel = only([row for row in production["channels"] if device_id in row.get("deviceIds", [])],
                       "owning channel for the saved gain device")
        if channel["kind"] != "track" or channel.get("trackId") != track_id:
            raise ValueError("The saved gain device must belong to the selected audition track.")
    if any(other is not lane and other["target"].get("deviceId") == device_id for other in lanes):
        raise ValueError("This example supports one automation lane on the selected effect.")

    graph = only([row for row in dsp["graphs"] if row["id"] == device.graph_id], "bound graph")
    node = only(graph["nodes"], "gain node")
    parameter = only(graph["parameters"], "exported gain parameter")
    main = only(graph["inputs"], "main input")
    path = [
        {"from": {"kind": "input", "id": main["id"]}, "to": {"kind": "node", "id": node["id"], "port": "in"}},
        {"from": {"kind": "node", "id": node["id"]}, "to": {"kind": "output"}},
    ]
    if (graph["role"] != "effect" or node["kind"] != "gain" or parameter["nodeId"] != node["id"]
            or parameter["id"] != target["parameterId"] or parameter["field"] != "gain"
            or parameter["scale"] != "linear" or parameter["quantization"] != "continuous"
            or graph["channels"] not in (1, 2) or main["binding"] != "main"
            or len(graph["connections"]) != len(path) or any(edge not in graph["connections"] for edge in path)
            or graph["tailFrames"] or graph["compensationFrames"]):
        raise ValueError("Expected a single zero-latency gain effect with a continuous linear gain mapping.")
    low, high, static = parameter["minimum"], parameter["maximum"], node["gain"]
    if not 0 <= low < high <= 1 or not 0 <= static <= 1:
        raise ValueError("The standalone gain example supports linear gains from zero to one.")

    def mapped(normalized):
        return low + (high - low) * normalized

    active = only([row for row in project.inspect_production_automation(start_tick)
                   if row.lane_id == lane_id], "evaluated automation lane")
    initial = static if active.value is None else mapped(active.value)
    score = project.score.original.copy_bytes()
    points = [point for point in lane["points"] if start_tick < point["atTick"] < end_tick]
    linear = lane["interpolation"] == "linear"
    boundaries = {start_tick, end_tick, *[point["atTick"] for point in points]}
    if linear:
        boundaries.update(change["at"] for change in json.loads(score)["timeline"]["tempoChanges"]
                          if start_tick < change["at"] < end_tick)
    ticks = sorted(boundaries)
    clock = read_core_source_frame_positions(score, ticks,
                                              graph["sampleRateHz"], LIMITS.max_expanded_bytes, 100000)
    exact = [Fraction(int(row.numerator), int(row.denominator)) for row in clock]
    frames = round(exact[-1] - exact[0])
    if not frames:
        raise ValueError("The selected interval is shorter than one rounded audio frame.")
    events = []
    if linear:
        events = linear_events(ticks, [position - exact[0] for position in exact], lane["points"],
                               frames, initial, static, mapped)
    else:
        for position, point in zip(exact[1:-1], points, strict=True):
            frame = round(position - exact[0])
            if frame >= frames or (events and events[-1]["frame"] == frame):
                raise ValueError("Saved gain changes must map to distinct frames before the exclusive WAV end.")
            events.append({"frame": frame, "linearGain": mapped(point["value"]), "rampFrames": 0})
    return {"graphId": graph["id"], "deviceId": device_id, "parameterId": parameter["id"],
            "startTick": start_tick, "endTick": end_tick, "sampleRateHz": graph["sampleRateHz"],
            "channels": graph["channels"], "frames": frames, "initialGain": initial, "events": events}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("lane_id")
    parser.add_argument("--track-id", help="Require the saved gain device to belong to this Core track.")
    parser.add_argument("--source-ticks", type=int, nargs=2, metavar=("START", "END"), required=True)
    args = parser.parse_args()
    try:
        with args.project.open("rb") as source:
            archive = source.read(LIMITS.max_archive_bytes + 1)
        plan = prepare_gain_plan(archive, args.lane_id, *args.source_ticks, track_id=args.track_id)
    except (OSError, ValueError, SdkError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(plan, allow_nan=False))


if __name__ == "__main__":
    main()
