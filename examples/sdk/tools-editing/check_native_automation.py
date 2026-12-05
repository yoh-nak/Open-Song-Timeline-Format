"""Render the same confirmed automation proposal through native gain fixtures."""

import json
from pathlib import Path
import subprocess
import sys

from check_native_parameter import HERE, require
from ostf_sdk import (
    check_draft_tool_parameter_proposal, parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request,
)


def encode(value):
    return json.dumps(value, allow_nan=False).encode()


def automation_command(executable, module, *, vst3=False, seek=False):
    command = [str(Path(path).resolve(strict=True)) for path in (executable, module)]
    if vst3:
        command.append("--fixture")
    command.append("--automation-seek" if seek else "--automation-session")
    return command


def encode_plan(fields):
    return "\n".join([f"{fields['before']} {len(fields['points'])}", *(
        f"{int(point['frameOffset'])} {point['value']}" for point in fields["points"]
    )])


def rendered_blocks(output, *, vst3=False):
    prefix = "automation samples "
    lines = output.splitlines()
    if vst3:
        lines = [line[len(prefix):] for line in lines if line.startswith(prefix)]
    return [[float(value) for value in line.split()] for line in lines]


def replay(executable, module, *, vst3=False, saved_input=None):
    command = automation_command(executable, module, vst3=vst3)
    context = {"projectId": "song-session", "instanceId": "vocal-gain", "projectRevision": 1, "catalogRevision": 1}
    block = {"id": "reference-block-41", "frameCount": 4}
    grants = {"read": True, "automate": True, "write": False, "modulate": False}
    catalog = {
        **context, "revision": 1,
        "plugin": {
            "format": "vst3" if vst3 else "clap",
            "pluginId": "E9754965F53D424490F2FCCC39C4437B" if vst3 else "org.ostf.portable-dsp.gain-preview",
        },
        "parameters": [{"id": "gain", "name": "Gain", "type": "number", "unit": "percent", "value": 100,
                        "minimum": 0, "maximum": 100, "access": grants}],
    }
    request = {
        "revision": 1, "target": "plugin-parameter", "operation": "automate-typed-plugin-parameter",
        "input": {**context, "blockId": block["id"], "parameterId": "gain", "unit": "percent", **(
            saved_input if saved_input is not None else
            {"before": 100, "points": [{"frameOffset": 1, "value": 50}, {"frameOffset": 3, "value": 25}]}
        )},
    }
    issued_block = block
    launches = 0

    def check(confirmed=False):
        nonlocal issued_block, launches
        parsed = parse_draft_tool_proposal_request(encode(request))
        status = check_draft_tool_parameter_proposal(
            parse_draft_tool_parameter_catalog(encode(catalog)), parsed, issued_block,
        )
        result = subprocess.run(
            ["node", str(HERE / "typed-parameter-gate.mjs")],
            input=encode({"cases": [{"catalog": catalog, "request": request, "block": issued_block}]}),
            capture_output=True, check=True, timeout=10,
        )
        require(json.loads(result.stdout) == [status], "the automation gates disagreed")
        if not confirmed or status != "checked":
            return status
        issued_block = None
        launches += 1
        fields = parsed["input"]
        result = subprocess.run(command, input=encode_plan(fields), text=True, capture_output=True,
                                check=True, timeout=10)
        blocks = rendered_blocks(result.stdout, vst3=vst3)
        require(len(blocks) == 1, "the native probe did not report one rendered block")
        return blocks[0]

    require(check() == "checked" and launches == 0, "preview dispatched")
    grants["automate"] = False
    require(check(confirmed=True) == "denied" and launches == 0, "revoked grant dispatched")
    grants["automate"] = True
    expected = [1, .5, .5, .25, 25] if vst3 else [1, .5, .5, .25, -1, -.5, -.5, -.25, 25]
    require(check(confirmed=True) == expected, "native frames or carried gain differ")
    require(check(confirmed=True) == "stale-block" and launches == 1, "consumed block dispatched again")

    # Verify the adapter's own guard against a mismatch between the view and the real plug-in.
    stale = subprocess.run(command, input="75 1\n1 50\n", text=True, capture_output=True, timeout=10)
    stale_rejected = (stale.returncode == 4 and "stale automation gain" in stale.stderr and
                      "automation samples " not in stale.stdout) if vst3 else stale.returncode == 3 and not stale.stdout
    require(stale_rejected, "native adapter accepted a stale before value")
    print(f"{'VST3' if vst3 else 'CLAP'} automation: frames 1 and 3 applied; "
          "both SDKs agreed; replay and native stale gain were refused.")


if __name__ == "__main__":
    arguments = sys.argv[1:]
    vst3 = bool(arguments and arguments[0] == "--vst3")
    paths = arguments[1:] if vst3 else arguments
    if len(paths) != 2:
        raise SystemExit("usage: check_native_automation.py [--vst3] HOST GAIN_MODULE")
    replay(*paths, vst3=vst3)
