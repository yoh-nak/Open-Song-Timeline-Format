# SPDX-License-Identifier: MIT
"""Exercise an OSTFP gain plan against an installed, OSTF-independent DSP library."""

from array import array
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo


HERE = Path(__file__).resolve().parent
GAIN = HERE.parents[1] / "sdk" / "portable-dsp" / "examples" / "c-api"
sys.path.insert(0, str(GAIN))
from portable_dsp_gain_smoother import GainEvent, GainSmoother


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode("utf-8")


def make_fixture(*, interpolation="step", bypass=False):
    with ZipFile(HERE / "phrase-routing-waltz.ostfp") as base:
        members = {name: base.read(name) for name in base.namelist()}
    manifest = json.loads(members["manifest.json"])
    manifest["projectId"] = "portable-gain-step"
    manifest["title"] = "A saved Portable DSP gain lane"
    production = json.loads(members["production.json"])
    production["channels"][0]["deviceIds"] = ["lead-gain"]
    production["devices"] = [{"id": "lead-gain", "role": "effect", "enabled": True, "bypass": bypass,
                              "portableDspGraphId": "gain-stage", "rendererSelection": "portable"}]
    production["automation"] = [{"id": "lead-gain-envelope", "valueType": "number", "interpolation": interpolation,
                                 "target": {"kind": "device", "deviceId": "lead-gain", "parameterId": "level"},
                                 "points": [{"atTick": tick, "value": value} for tick, value in
                                            ((1, 0), (2, 0.5), (8, 1), (10, 0.25))]}]
    members["production.json"] = encode(production)
    production_digest = sha256(members["production.json"]).hexdigest()
    manifest["documents"][0]["sha256"] = production_digest
    dsp = {
        "profile": "OSTF-Portable-DSP", "profileVersion": "1.1.0", "id": "lead-gain-dsp",
        "score": production["score"], "productionSha256": production_digest, "resources": [],
        "graphs": [{
            "id": "gain-stage", "name": "Lead gain", "role": "effect", "sampleRateHz": 48000, "channels": 2,
            "arithmetic": "float64-ordered", "initialization": "node-defined-reset",
            "compensationFrames": 0, "tailFrames": 0,
            "inputs": [{"id": "main", "binding": "main", "channels": 2, "required": True}],
            "nodes": [{"id": "level-node", "kind": "gain", "channels": 2, "gain": 0.75}],
            "connections": [
                {"from": {"kind": "input", "id": "main"}, "to": {"kind": "node", "id": "level-node", "port": "in"}},
                {"from": {"kind": "node", "id": "level-node"}, "to": {"kind": "output"}},
            ],
            "parameters": [{"id": "level", "nodeId": "level-node", "field": "gain", "minimum": 0.25,
                            "maximum": 1, "scale": "linear", "quantization": "continuous"}],
        }],
    }
    members["dsp.json"] = encode(dsp)
    manifest["documents"].append({"id": "portable", "role": "dsp", "path": "dsp.json", "family": dsp["profile"],
                                  "version": dsp["profileVersion"], "sha256": sha256(members["dsp.json"]).hexdigest()})
    members["manifest.json"] = encode(manifest)
    output = BytesIO()
    with ZipFile(output, "w") as package:
        for name, content in members.items():
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, content)
    return output.getvalue()


def render(library, plan, block_frames):
    output = array("f")
    with GainSmoother(library, max_block_frames=block_frames, channels=2, max_events=block_frames,
                      initial_gain=plan["initialGain"]) as processor:
        for start in range(0, plan["frames"], block_frames):
            end = min(start + block_frames, plan["frames"])
            samples = array("f", [0.5, -0.25]) * (end - start)
            events = [GainEvent(row["frame"] - start, row["linearGain"], row["rampFrames"])
                      for row in plan["events"] if start <= row["frame"] < end]
            processor.process(samples, events)
            output.extend(samples)
    return output


def check(library):
    script = HERE / "plan-portable-gain.py"
    prepare = runpy.run_path(str(script))["prepare_gain_plan"]
    lane = "lead-gain-envelope"
    original = (HERE / "portable-gain-step.ostfp").read_bytes()
    assert original == make_fixture()
    with TemporaryDirectory() as directory:
        project = Path(directory) / "portable-gain.ostfp"
        project.write_bytes(original)
        plan = json.loads(subprocess.check_output([sys.executable, script, project, lane, "--source-ticks", "1", "10"],
                                                  timeout=30))
        assert project.read_bytes() == original
    assert plan == {"graphId": "gain-stage", "deviceId": "lead-gain", "parameterId": "level", "startTick": 1,
                    "endTick": 10, "sampleRateHz": 48000, "channels": 2, "frames": 482, "initialGain": 0.25,
                    "events": [{"frame": 54, "linearGain": 0.625, "rampFrames": 0},
                               {"frame": 375, "linearGain": 1, "rampFrames": 0}]}
    assert prepare(original, lane, 0, 1)["initialGain"] == 0.75
    assert prepare(original, lane, 3, 8)["initialGain"] == 0.625
    assert prepare(original, lane, 3, 8)["events"] == []
    expected = (array("f", [0.125, -0.0625]) * 54 + array("f", [0.3125, -0.15625]) * 321
                + array("f", [0.5, -0.25]) * 107)
    for block_frames in (17, 54, 482):
        assert render(library, plan, block_frames) == expected
    for invalid, required in ((make_fixture(interpolation="linear"), "numeric step"),
                              (make_fixture(bypass=True), "enabled and active")):
        try:
            prepare(invalid, lane, 1, 10)
        except ValueError as error:
            assert required in str(error)
        else:
            raise AssertionError("Accepted a gain plan outside the supported scope")
    print("Saved gain automation produced matching native stereo outputs across 482 frames and three block sizes.")


if __name__ == "__main__":
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("usage: python test_plan_portable_gain.py SHARED_LIBRARY")
    check(Path(sys.argv[1]).resolve(strict=True))
