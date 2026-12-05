"""Prepare a saved step lane and render its block in both native fixtures."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_native_automation import automation_command, encode_plan, rendered_blocks, replay
from check_native_parameter import HERE, open_native, require
from native_plugin_state_package import LIMITS, PRODUCTION, TEMPLATE, NativeState, build_package, read_states
from ostf_sdk import inspect_edition_ostfp, read_core_source_frame_positions


FORMATS = ("vst3", "clap")
FULL_SCALE = {"vst3": 100, "clap": 200}


def build_fixture(states, parameter_ids, *, collision=False, interpolation="step"):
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
              "valueType": "number", "interpolation": interpolation}
             for name in FORMATS]
    return build_package(states, score_override=json.dumps(score).encode(), automation=lanes)


def read_plan(data, parameter_ids, block_start=0):
    if type(block_start) is not int or not 0 <= block_start < 2**53 - 4:
        raise ValueError("Invalid absolute block start")
    block_end = block_start + 4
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
        events = points[1:]
        baseline = next((point for point in reversed(events) if point["frameOffset"] < block_start), points[0])
        result[format_name] = {
            "frames": [[frame.source_tick, frame.numerator, frame.denominator, frame.sample_frame] for frame in frames],
            "input": {
                "before": baseline["value"],
                "points": [{"frameOffset": point["frameOffset"] - block_start, "value": point["value"]}
                           for point in events if block_start <= point["frameOffset"] < block_end],
            },
        }
    return result


def replay_adjacent(pair, format_name, windows):
    vst3 = format_name == "vst3"
    command = automation_command(*pair, vst3=vst3)
    expected = ([[1, .5, .5, .25, 25], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]] if vst3 else
                [[1, .5, .5, .25, -1, -.5, -.5, -.25, 25], [0] * 9, [0] * 9])
    input_plans = [windows[index][format_name]["input"] for index in (0, 4, 8)]
    sequence = "\n".join(map(encode_plan, input_plans))
    result = subprocess.run(command, input=sequence, text=True, capture_output=True, timeout=10)
    require(result.returncode == 0, result.stderr or f"{format_name} sequence failed")
    require(rendered_blocks(result.stdout, vst3=vst3) == expected,
            f"{format_name} consecutive block samples or carried gain differ")

    # A malformed handoff must stop after the already completed first block.
    stale_second = {**input_plans[1], "before": 100}
    stale = subprocess.run(command, input="\n".join(map(encode_plan, [input_plans[0], stale_second])),
                           text=True, capture_output=True, timeout=10)
    require(stale.returncode == (4 if vst3 else 3) and
            rendered_blocks(stale.stdout, vst3=vst3) == expected[:1],
            f"{format_name} accepted a stale gain in the second block")


def replay_seek(pair, format_name, windows, original, foreign):
    vst3 = format_name == "vst3"
    start = 2
    plan = windows[start][format_name]["input"]
    encoded_plan = encode_plan(plan)
    failure = 4 if vst3 else 3
    normal = automation_command(*pair, vst3=vst3)
    seek = automation_command(*pair, vst3=vst3, seek=True)

    def run(command, payload):
        return subprocess.run(command, input=payload, text=True, capture_output=True, timeout=10)

    unprepared = run(normal, encoded_plan)
    require(unprepared.returncode == failure and not rendered_blocks(unprepared.stdout, vst3=vst3),
            f"{format_name} rendered a seek window without the held gain")
    for state in (original, foreign):
        refused = run(seek, f"{start} {state.data.hex()}\n{encoded_plan}")
        require(refused.returncode == failure and not rendered_blocks(refused.stdout, vst3=vst3),
                f"{format_name} rendered a seek window with the wrong state")

    # The disposable fixture is restored and prepared in advance at the saved lane's held gain.
    with open_native(pair, clap=not vst3) as native:
        require(native.restore_state(original.data), f"{format_name} could not restore the saved initial state")
        require(native.compare_and_set(1, native.parameter_id, 100, plan["before"])["status"] == "applied",
                f"{format_name} could not prepare the held gain")
        prepared = native.capture_state()
    resumed = run(seek, f"{start} {prepared.hex()}\n{encoded_plan}")
    expected = [.5, .25, 0, 0, 0] if vst3 else [.5, .25, 0, 0, -.5, -.25, 0, 0, 0]
    require(resumed.returncode == 0 and rendered_blocks(resumed.stdout, vst3=vst3) == [expected],
            resumed.stderr or f"{format_name} did not render the prepared seek window")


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
        frames = [[0, "0", "1", 0], [1, "1", "1", 1], [4, "3", "1", 3], [6, "4", "1", 4]]
        cases = [(0, 100, [(1, 50), (3, 25)]), (1, 100, [(0, 50), (2, 25), (3, 0)]),
                 (2, 50, [(1, 25), (2, 0)]), (4, 25, [(0, 0)]), (5, 0, []), (8, 0, [])]
        windows = {}
        for start, before, points in cases:
            actual = read_plan(saved, parameter_ids, start)
            node = subprocess.run([*command, str(start)], capture_output=True, timeout=10)
            require(node.returncode == 0, node.stderr.decode(errors="replace"))
            expected = {"frames": frames, "input": {"before": before, "points": [
                {"frameOffset": offset, "value": value} for offset, value in points
            ]}}
            require(json.loads(node.stdout) == actual == {"vst3": expected, "clap": expected},
                    f"SDK block plans differ at sample {start}")
            windows[start] = actual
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
    replay(*paths[:2], vst3=True, saved_input=windows[0]["vst3"]["input"])
    replay(*paths[2:], saved_input=windows[0]["clap"]["input"])
    for index, (format_name, pair) in enumerate(zip(FORMATS, (paths[:2], paths[2:]), strict=True)):
        replay_adjacent(pair, format_name, windows)
        replay_seek(pair, format_name, windows, states[index], states[1 - index])
    print("Saved OSTFP: both formats carried adjacent blocks and restored the 50% starting gain after seeking to sample 2.")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("usage: check_saved_automation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
    main(sys.argv[1:])
