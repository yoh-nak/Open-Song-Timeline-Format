"""Replay a typed boolean change and Undo on native signal-switch fixtures."""

import json
import subprocess
import sys

from check_native_parameter import HERE, open_native, require
from ostf_sdk import parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request
from typed_parameter_gate import check_typed_edit


def replay(backend):
    revision = 1
    can_write = True

    def read_value():
        # The native probe also verifies the samples in both audio channels.
        percent = backend.snapshot()["parameters"][0]["value"]
        require(percent in (0, 100), "the switch reported a non-boolean native value")
        return percent == 100

    def proposal(before, after, *, base_revision=1):
        return {
            "revision": 1, "operation": "set-typed-plugin-parameter", "target": "plugin-parameter",
            "input": {"projectId": "switch-song", "instanceId": "vocal-switch", "parameterId": "signal-enabled",
                      "projectRevision": base_revision, "catalogRevision": 1, "before": before, "after": after},
        }

    def apply(request, *, confirmed=False):
        nonlocal revision
        catalog = {
            "revision": 1, "projectId": "switch-song", "instanceId": "vocal-switch", "projectRevision": revision,
            "catalogRevision": 1, "plugin": {"format": backend.format, "pluginId": backend.plugin_id},
            "parameters": [{"id": "signal-enabled", "name": "Signal enabled", "type": "boolean",
                            "value": read_value(),
                            "access": {"read": True, "write": can_write, "automate": False, "modulate": False}}],
        }
        encode = lambda value: json.dumps(value, allow_nan=False).encode()
        parsed = parse_draft_tool_proposal_request(encode(request))
        status = check_typed_edit(parse_draft_tool_parameter_catalog(encode(catalog)), parsed)
        reference = subprocess.run(
            ["node", str(HERE / "typed-parameter-gate.mjs")],
            input=encode({"cases": [{"catalog": catalog, "request": request}]}),
            capture_output=True, check=True, timeout=10,
        )
        require(json.loads(reference.stdout) == [status], "JavaScript and Python switch decisions differ")
        if status != "checked" or not confirmed:
            return status
        # This fixture maps false/true to native 0/1. The shared probe uses percent on its wire.
        fields = parsed["input"]
        result = backend.compare_and_set(1, backend.parameter_id, fields["before"] * 100, fields["after"] * 100)
        if result["status"] == "applied":
            revision += 1
        return result["status"]

    original = backend.capture_state()
    edit = proposal(True, False)
    require(read_value(), "fixture should pass the original signal")
    require(apply(edit) == "checked", "the preview should be accepted")
    require(apply(proposal(True, 0), confirmed=True) == "invalid-value", "a number must not pass as a boolean")
    can_write = False
    require(apply(edit, confirmed=True) == "denied", "revoked write should be denied")
    require(not backend.applications and backend.capture_state() == original and read_value(),
            "preview or rejected edit changed state or samples")
    can_write = True
    require(apply(edit, confirmed=True) == "applied" and not read_value(), "confirmed edit did not mute the signal")
    muted = backend.capture_state()
    require(muted != original, "muted state did not record the switch")
    require(apply(edit, confirmed=True) == "stale", "old edit should not get another native write")
    undo = proposal(False, True, base_revision=revision)
    require(apply(undo, confirmed=True) == "applied" and read_value(), "Undo did not restore the signal")
    require(backend.capture_state() == original and backend.applications == [0, 100],
            "Undo must restore the same state with exactly two native writes")
    return muted


if __name__ == "__main__":
    arguments = sys.argv[1:]
    vst3 = bool(arguments and arguments[0] == "--vst3")
    paths = arguments[1:] if vst3 else arguments
    if len(paths) != 2:
        raise SystemExit("usage: check_native_switch.py [--vst3] HOST SWITCH_MODULE")
    with open_native(paths, clap=not vst3, signal_switch=True) as native:
        muted_state = replay(native)
    with open_native(paths, clap=not vst3, signal_switch=True) as reopened:
        require(reopened.restore_state(muted_state), "fresh instance did not restore the saved switch")
        require(reopened.snapshot()["parameters"][0]["value"] == 0, "reopened state did not mute the samples")
    print(f"{'VST3' if vst3 else 'CLAP'} boolean: both SDK decisions matched; "
          "signal passed, muted, and passed after Undo; fresh restore muted.")
