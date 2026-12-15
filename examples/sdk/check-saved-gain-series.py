# SPDX-License-Identifier: MIT
"""Replay a saved gain lane before a stateful filter and delay through Portable DSP C ABI."""

from argparse import ArgumentParser
from array import array
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from math import ceil
from pathlib import Path
import struct
import sys
from zipfile import ZipFile, ZipInfo

from ostf_sdk import SDK_VERSION
from preset_map_inputs import read_bounded

HERE = Path(__file__).resolve().parent
NATIVE = HERE.parents[1] / "sdk/portable-dsp/examples/c-api"
sys.path.insert(0, str(NATIVE))

from portable_dsp_biquad import Biquad
from portable_dsp_delay import FixedDelay
from portable_dsp_gain_smoother import GainEvent, GainSmoother
from portable_dsp_native import ABI_VERSION
from portable_dsp_wav_identity import native_binary_identity

gain = import_module("plan-portable-gain")
LANE = "lead-gain-envelope"
CHANNEL = "lead-mixer"
BASE_FIXTURE = HERE / "portable-gain-step.ostfp"
END_TICK = 104
LEGACY_SAMPLE_RATES = (48000, 96000)
SAMPLE_RATES = (44100, *LEGACY_SAMPLE_RATES)
FILTER = {"b0": 0.5, "b1": 0.5, "b2": 0, "a1": 0, "a2": 0}
DELAY = 3
POINTS = ((0, 0.25), (1, 0), (2, 0.5), (8, 1), (9, 0.25), (12, 0.75), (20, 0.125), (END_TICK, 0))


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode("utf-8")


def static_stage(stage_id, kind, rate, tail, options):
    return {"id": stage_id, "name": stage_id, "role": "effect", "sampleRateHz": rate, "channels": 2,
            "arithmetic": "float64-ordered", "initialization": "node-defined-reset",
            "compensationFrames": 0, "tailFrames": tail,
            "inputs": [{"id": "main", "binding": "main", "channels": 2, "required": True}],
            "nodes": [{"id": "stage", "kind": kind, "channels": 2, **options}],
            "connections": [
                {"from": {"kind": "input", "id": "main"}, "to": {"kind": "node", "id": "stage", "port": "in"}},
                {"from": {"kind": "node", "id": "stage"}, "to": {"kind": "output"}},
            ], "parameters": []}


def downstream(rate):
    return [static_stage("averaging-filter", "biquad", rate, 1, FILTER),
            static_stage("fixed-delay", "delay", rate, DELAY, {"delayFrames": DELAY})]


def make_fixture(rate, *, reordered=False):
    with ZipFile(BASE_FIXTURE) as base:
        members = {name: base.read(name) for name in base.namelist()}
    manifest = json.loads(members["manifest.json"])
    path = manifest["score"]["path"]
    score = json.loads(members[path])
    score["ppq"] = 48000
    score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}, {"at": 8, "bpm": 240}]
    score["harmony"]["chords"] = []
    for track in score["tracks"]:
        track["clips"] = []
    members[path] = encode(score)
    score_pin = sha256(members[path]).hexdigest()
    manifest["score"]["sha256"] = score_pin
    manifest["projectId"] = "saved-gain-series"
    manifest["title"] = "Step automation, averaging filter and fixed delay"
    prod = json.loads(members["production.json"])
    prod["score"]["sha256"] = score_pin
    lane, = prod["automation"]
    lane["points"] = [{"atTick": tick, "value": value} for tick, value in POINTS]
    saved = gain.only([row for row in prod["channels"] if row["id"] == CHANNEL], "source channel")
    stages = downstream(rate)
    for graph in stages:
        stage_id = graph["id"]
        saved["deviceIds"].append(stage_id)
        prod["devices"].append({"id": stage_id, "role": "effect", "enabled": True, "bypass": False,
                                "portableDspGraphId": stage_id, "rendererSelection": "portable"})
    if reordered:
        saved["deviceIds"][:2] = reversed(saved["deviceIds"][:2])
    members["production.json"] = encode(prod)
    dsp = json.loads(members["dsp.json"])
    dsp["score"]["sha256"] = score_pin
    dsp["productionSha256"] = sha256(members["production.json"]).hexdigest()
    dsp["graphs"][0]["sampleRateHz"] = rate
    dsp["graphs"].extend(stages)
    members["dsp.json"] = encode(dsp)
    for doc in manifest["documents"]:
        doc["sha256"] = sha256(members[doc["path"]]).hexdigest()
    members["manifest.json"] = encode(manifest)
    out = BytesIO()
    with ZipFile(out, "w") as bundle:
        for name, data in members.items():
            entry = ZipInfo(name)
            entry.create_system = 0
            bundle.writestr(entry, data)
    return out.getvalue()


def prepare(archive):
    project = gain.open_preview_project(archive)
    plan = gain.compile_gain_plan(project, LANE, 0, END_TICK, mixer_target=("track", CHANNEL))
    prod, dsp = (gain.read_gain_document(project, role) for role in ("productionSession", "dsp"))
    channel = gain.only([row for row in prod["channels"] if row["id"] == CHANNEL], "source channel")
    stages = downstream(plan["sampleRateHz"])
    dependencies = {row.device_id: row for row in project.portable_device_dependencies}
    order = [plan["deviceId"], *(graph["id"] for graph in stages)]
    if channel["deviceIds"] != order:
        raise ValueError("Expected the saved gain, filter and delay order.")
    for graph in stages:
        bound = dependencies[graph["id"]]
        body = gain.only([row for row in dsp["graphs"] if row["id"] == bound.graph_id], "bound downstream graph")
        if bound.status != "mapped" or not bound.enabled or bound.bypass or body != graph:
            raise ValueError("The configured downstream effect differs from the reference processing stage.")
    return plan, order


def audio_frames(samples, levels, *, gain_after_filter=False):
    zero = (Fraction(0), Fraction(0))
    if not gain_after_filter:
        samples = [(left * level, right * level) for (left, right), level in zip(samples, levels, strict=True)]
    filtered = [tuple((a + b) / 2 for a, b in zip(current, previous, strict=True))
                for current, previous in zip([*samples, zero], [zero, *samples], strict=True)]
    if gain_after_filter:
        filtered = [(left * level, right * level)
                    for (left, right), level in zip(filtered, [*levels, levels[-1]], strict=True)]
    return [zero] * DELAY + filtered


def f32_bytes(samples):
    return struct.pack(f"<{len(samples)}f", *samples)


def reference_audio(rate):
    scale = Fraction(rate, 48000)
    # There is a sample at every integer frame strictly before the exact end.
    frames = ceil(scale * 28)
    samples = [(Fraction(frame % 5 - 2, 8), Fraction(3 - frame % 7, 16)) for frame in range(frames)]
    lookup = defaultdict(list)
    levels = []
    point_index = 0
    for frame in range(frames):
        # Invert the authored clock independently, using exact frame intervals on each side of Tick 8.
        position = Fraction(frame, scale)
        tick = 2 * position if position < 4 else 8 + 4 * (position - 4)
        while point_index + 1 < len(POINTS) and POINTS[point_index + 1][0] <= tick:
            point_index += 1
            lookup[frame].append(POINTS[point_index][0])
        levels.append(Fraction(1, 4) + Fraction(3, 4) * Fraction(POINTS[point_index][1]))
    expected = audio_frames(samples, levels)
    incorrect = audio_frames(samples, levels, gain_after_filter=True)
    different_frame = next(index for index, pair in enumerate(zip(expected, incorrect, strict=True)) if pair[0] != pair[1])
    raw = array("f", (sample for frame in [*samples, *([(0, 0)] * (DELAY + 1))] for sample in frame))
    oracle = f32_bytes([sample for frame in expected for sample in frame])
    return frames, raw, oracle, levels, dict(lookup), different_frame


def render(library, plan, source, block_frames, *, gain_after_filter=False):
    config = dict(channels=2, max_block_frames=block_frames)
    timing = config | {"sample_rate_hz": plan["sampleRateHz"]}
    output = array("f")
    with (GainSmoother(library, **config, initial_gain=plan["initialGain"], max_events=block_frames) as level,
          Biquad(library, **timing, coefficients=FILTER.values()) as average,
          FixedDelay(library, **timing, delay_frames=DELAY) as delay):
        for start in range(0, len(source) // 2, block_frames):
            end = min(len(source) // 2, start + block_frames)
            frames = source[2 * start:2 * end]
            events = [GainEvent(event["frame"] - start, event["linearGain"], event["rampFrames"])
                      for event in plan["events"] if start <= event["frame"] < end]
            if gain_after_filter:
                average.process(frames)
                level.process(frames, events)
            else:
                level.process(frames, events)
                average.process(frames)
            delay.process(frames)
            output.extend(frames)
    return f32_bytes(output)


def expected_rate(archive, rate):
    plan, order = prepare(archive)
    frames, source, oracle, levels, points, different_frame = reference_audio(rate)
    expected_events = [{"frame": frame, "linearGain": float(levels[frame]), "rampFrames": 0} for frame in points]
    if plan["frames"] != frames or plan["initialGain"] != levels[0] or plan["events"] != expected_events:
        raise AssertionError("The authored Tick points did not compile to the expected audio frames.")
    blocks = (1, 4, 7, len(source) // 2)
    report = {"sampleRateHz": rate, "scoreTickRange": [0, END_TICK], "inputFrames": frames, "tailFrames": DELAY + 1,
              "chain": order, "gainPlan": plan, "coalescedSourceTicks": [[frame, ticks] for frame, ticks in points.items()
                                                                       if len(ticks) > 1], "blockFrames": list(blocks),
              "ostfpSha256": sha256(archive).hexdigest(), "pcmSha256": sha256(oracle).hexdigest(),
              "reorderedChainRefused": True, "reorderedFirstDifferentFrame": different_frame}
    return source, oracle, report


def check_rate(library, rate):
    archive = make_fixture(rate)
    source, oracle, report = expected_rate(archive, rate)
    plan = report["gainPlan"]
    blocks = report["blockFrames"]
    actual = render(library, plan, source, blocks[-1])
    if actual != oracle:
        raise AssertionError("The single-block saved DSP series differs from its oracle.")
    for length in blocks[:-1]:
        if render(library, plan, source, length) != actual:
            raise AssertionError(f"The saved DSP series differs from its oracle with block size {length}.")
    reordered = render(library, plan, source, blocks[1], gain_after_filter=True)
    different_frame = next((index // 8 for index in range(0, len(actual), 8)
                            if actual[index:index + 8] != reordered[index:index + 8]), None)
    if different_frame != report["reorderedFirstDifferentFrame"]:
        raise AssertionError("Moving gain after the filter differed from the expected first changed frame.")
    try:
        prepare(make_fixture(rate, reordered=True))
    except ValueError as error:
        if "filter and delay order" not in str(error):
            raise
    else:
        raise AssertionError("A reordered chain passed the saved-series check.")
    return archive, f32_bytes(source), oracle, actual, report


def verify(directory):
    report = json.loads(read_bounded(directory / "report.json", 65536))
    rates = tuple(row["sampleRateHz"] for row in report["rates"])
    if (report["scope"] != "saved-device-automation-offline-pre-fader" or report["abiVersion"] != ABI_VERSION
            or report["sdkVersion"] != SDK_VERSION or rates not in (SAMPLE_RATES, LEGACY_SAMPLE_RATES)):
        raise ValueError("The saved gain series has unexpected scope, SDK, ABI or sample rates.")
    for row in report["rates"]:
        rate = row["sampleRateHz"]
        stem = directory / f"series-{rate}"
        source, oracle, expected = expected_rate(read_bounded(stem.with_suffix(".ostfp"), gain.LIMITS.max_archive_bytes), rate)
        if (row != expected or read_bounded(stem.with_name(stem.name + "-input.f32le"), len(oracle)) != f32_bytes(source)
                or any(read_bounded(stem.with_name(stem.name + f"-{role}.f32le"), len(oracle)) != oracle
                       for role in ("expected", "actual"))):
            raise ValueError(f"The retained {rate} Hz gain series differs from the computed sample and event oracle.")
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, nargs="?")
    parser.add_argument("--export", type=Path, help="New folder for the OSTFP fixtures and exact Float32 evidence")
    parser.add_argument("--verify", type=Path, help="Recompute the sample oracle from saved evidence without loading native code")
    args = parser.parse_args()
    if args.verify:
        if args.library or args.export:
            parser.error("Use --verify with only the evidence directory.")
        print(json.dumps(verify(args.verify), indent=2))
        return
    if not args.library:
        parser.error("Pass the Portable DSP C shared library or --verify.")
    library = native_binary_identity(args.library.resolve(strict=True))
    runs = [check_rate(args.library, rate) for rate in SAMPLE_RATES]
    result = {"scope": "saved-device-automation-offline-pre-fader", "sdkVersion": SDK_VERSION, "abiVersion": ABI_VERSION,
              "librarySha256": library["sha256"], "rates": [run[-1] for run in runs]}
    if args.export:
        args.export.mkdir()
        for archive, source, expected, actual, report in runs:
            stem = f"series-{report['sampleRateHz']}"
            for suffix, data in ((".ostfp", archive), ("-input.f32le", source), ("-expected.f32le", expected),
                                 ("-actual.f32le", actual)):
                (args.export / f"{stem}{suffix}").write_bytes(data)
        (args.export / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
