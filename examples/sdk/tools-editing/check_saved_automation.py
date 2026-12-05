"""Prepare a saved step lane and render its block in both native fixtures."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_native_automation import replay
from check_native_parameter import HERE, open_native, require
from native_plugin_state_package import LIMITS, PRODUCTION, TEMPLATE, NativeState, build_package, read_states
from ostf_sdk import inspect_edition_ostfp, read_core_source_frame_positions


FORMATS = ("vst3", "clap")
FULL_SCALE = {"vst3": 100, "clap": 200}


def build_fixture(states, parameter_ids, *, collision=False):
    with ZipFile(TEMPLATE) as bundle:
        manifest = json.loads(bundle.read("manifest.json"))
        score = json.loads(bundle.read(manifest["score"]["path"]))
    # Use a separate, generated Score with one frame per tick before the tempo change.
    score["ppq"] = 24_000
    score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}, {"at": 2, "bpm": 240}]
    points = [{"atTick": 0, "value": 1}, {"atTick": 1, "value": .5},
              {"atTick": 4, "value": .25}, {"atTick": 6, "value": 0}]
    if collision:
        # Ticks 2 and 3 have exact frames 2 and 2.5, both rounding to sample 2.
        points[2:2] = [{"atTick": 2, "value": .75}, {"atTick": 3, "value": .375}]
    lanes = [{"id": f"{name}-gain-lane",
              "target": {"kind": "device", "deviceId": f"{name}-gain", "parameterId": parameter_ids[name]},
              # Production saves normalized values. CLAP's full native range reaches gain 2.
              "points": [{"atTick": point["atTick"], "value": point["value"] * 100 / FULL_SCALE[name]}
                         for point in points],
              "valueType": "number", "interpolation": "step"}
             for name in FORMATS]
    return build_package(states, score_override=json.dumps(score).encode(), automation=lanes)


def read_plan(data, parameter_ids):
    project = inspect_edition_ostfp(data, LIMITS)
    production = json.loads(project.read_member(PRODUCTION).copy_bytes())
    score = project.read_member(project.score_path).copy_bytes()
    result = {}
    for format_name in FORMATS:
        lane = next(lane for lane in production["automation"] if lane["target"] == {
            "kind": "device", "deviceId": f"{format_name}-gain", "parameterId": parameter_ids[format_name],
        })
        require(lane["interpolation"] == "step", "expected the saved device gain step lane")
        ticks = [point["atTick"] for point in lane["points"]]
        points = []
        frames = read_core_source_frame_positions(score, ticks, 48_000, 1_000_000, 100)
        for frame in frames:
            sample = next(result for result in project.inspect_production_automation(frame.source_tick)
                          if result.lane_id == lane["id"])
            require(sample.source == "point" and type(sample.value) in (int, float), "missing evaluated gain point")
            if points and frame.sample_frame <= points[-1]["frameOffset"]:
                raise ValueError("Saved gain points collide after sample-frame rounding")
            points.append({"frameOffset": frame.sample_frame, "value": sample.value * FULL_SCALE[format_name]})
        require(points and points[0]["frameOffset"] == 0, "expected a frame-zero fixture baseline")
        result[format_name] = {
            "frames": [[frame.source_tick, frame.numerator, frame.denominator, frame.sample_frame] for frame in frames],
            "input": {"before": points[0]["value"], "points": [point for point in points[1:] if point["frameOffset"] < 4]},
        }
    return result


def main(paths):
    states = []
    parameter_ids = {}
    for format_name, pair in zip(FORMATS, (paths[:2], paths[2:]), strict=True):
        with open_native(pair, clap=format_name == "clap") as native:
            states.append(NativeState(format_name, native.plugin_id, native.capture_state()))
            parameter_ids[format_name] = native.native_parameter_id
    saved = build_fixture(tuple(states), parameter_ids)
    require(read_states(saved) == tuple(states), "OSTFP did not preserve original native state")
    with TemporaryDirectory() as directory:
        path = Path(directory) / "step-gain.ostfp"
        path.write_bytes(saved)
        command = ["node", str(HERE / "read-saved-automation.mjs"), str(path), *(parameter_ids[name] for name in FORMATS)]
        actual = read_plan(saved, parameter_ids)
        node = subprocess.run(command, capture_output=True, timeout=10)
        require(node.returncode == 0, node.stderr.decode(errors="replace"))
        expected = {
            "frames": [[0, "0", "1", 0], [1, "1", "1", 1], [4, "3", "1", 3], [6, "4", "1", 4]],
            "input": {"before": 100, "points": [{"frameOffset": 1, "value": 50}, {"frameOffset": 3, "value": 25}]},
        }
        require(json.loads(node.stdout) == actual == {"vst3": expected, "clap": expected}, "SDK block plans differ")
        collided = build_fixture(tuple(states), parameter_ids, collision=True)
        path.write_bytes(collided)
        try:
            read_plan(collided, parameter_ids)
        except ValueError as error:
            require("collide" in str(error), "unexpected collision diagnosis")
        else:
            raise AssertionError("Python accepted two points at one frame")
        refused = subprocess.run(command, capture_output=True, timeout=10)
        require(refused.returncode != 0 and b"collide" in refused.stderr, "JavaScript accepted two points at one frame")
    replay(*paths[:2], vst3=True, saved_input=actual["vst3"]["input"])
    replay(*paths[2:], saved_input=actual["clap"]["input"])
    print("Saved OSTFP: Tempo changed at Tick 2; Ticks 1 and 4 reached frames 1 and 3; frame 4 stayed outside the block.")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("usage: check_saved_automation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
    main(sys.argv[1:])
