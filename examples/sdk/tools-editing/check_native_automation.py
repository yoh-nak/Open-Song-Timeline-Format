"""Render one confirmed automation proposal through the CLAP gain fixture."""

import json
from pathlib import Path
import subprocess
import sys

from check_native_parameter import HERE, require
from ostf_sdk import parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request
from typed_parameter_gate import check_typed_edit


def encode(value):
    return json.dumps(value, allow_nan=False).encode()


def replay(executable, module):
    command = [str(Path(path).resolve(strict=True)) for path in (executable, module)] + ["--automation-session"]
    context = {"projectId": "song-session", "instanceId": "vocal-gain", "projectRevision": 1, "catalogRevision": 1}
    block = {"id": "reference-block-41", "frameCount": 4}
    grants = {"read": True, "automate": True, "write": False, "modulate": False}
    catalog = {
        **context, "revision": 1,
        "plugin": {"format": "clap", "pluginId": "org.ostf.portable-dsp.gain-preview"},
        "parameters": [{"id": "gain", "name": "Gain", "type": "number", "unit": "percent", "value": 100,
                        "minimum": 0, "maximum": 100, "access": grants}],
    }
    request = {
        "revision": 1, "target": "plugin-parameter", "operation": "automate-typed-plugin-parameter",
        "input": {**context, "blockId": block["id"], "parameterId": "gain", "before": 100, "unit": "percent",
                  "points": [{"frameOffset": 1, "value": 50}, {"frameOffset": 3, "value": 25}]},
    }
    issued_block = block
    launches = 0

    def check(confirmed=False):
        nonlocal issued_block, launches
        parsed = parse_draft_tool_proposal_request(encode(request))
        status = check_typed_edit(parse_draft_tool_parameter_catalog(encode(catalog)), parsed, issued_block)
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
        plan = "\n".join([f"{fields['before']} {len(fields['points'])}", *(
            f"{int(point['frameOffset'])} {point['value']}" for point in fields["points"]
        )])
        result = subprocess.run(command, input=plan, text=True, capture_output=True, check=True, timeout=10)
        return [float(value) for value in result.stdout.split()]

    require(check() == "checked" and launches == 0, "preview dispatched")
    grants["automate"] = False
    require(check(confirmed=True) == "denied" and launches == 0, "revoked grant dispatched")
    grants["automate"] = True
    require(check(confirmed=True) == [1, .5, .5, .25, -1, -.5, -.5, -.25, 25],
            "native stereo frames or carried gain differ")
    require(check(confirmed=True) == "stale-block" and launches == 1, "consumed block dispatched again")

    # Verify the adapter's own guard against a mismatch between the view and the real plug-in.
    stale = subprocess.run(command, input="75 1\n1 50\n", text=True, capture_output=True, timeout=10)
    require(stale.returncode == 3 and not stale.stdout, "native adapter accepted a stale before value")
    print("CLAP automation: frames 1 and 3 applied; both SDKs agreed; replay and native stale gain were refused.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_native_automation.py CLAP_HOST GAIN_MODULE")
    replay(*sys.argv[1:])
