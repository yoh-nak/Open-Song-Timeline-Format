"""Replay typed Boolean and choice edits on native parameter fixtures."""

import json
import subprocess
import sys

from check_native_parameter import HERE, open_native, require
from ostf_sdk import (
    check_draft_tool_parameter_proposal, parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request,
)


def replay(backend, *, choice=False):
    revision = 1
    can_write = True
    if choice:
        # Catalog order differs from native order. The IDs drive the mapping.
        domain = {"double-level": 200, "muted-level": 0, "unity-level": 100}
        descriptor = {"id": "output-level", "name": "Output level", "type": "choice", "choices": [
            {"id": "double-level", "label": "Double"},
            {"id": "muted-level", "label": "Muted"},
            {"id": "unity-level", "label": "Unity"},
        ]}
        initial, edited = "unity-level", "double-level"
        invalid_values = ("Double", "unknown-level", 2)
    else:
        domain = {False: 0, True: 100}
        descriptor = {"id": "signal-enabled", "name": "Signal enabled", "type": "boolean"}
        initial, edited = True, False
        invalid_values = (0,)
    native_values = {percent: value for value, percent in domain.items()}

    def read_value():
        # The native probe verifies the audio samples alongside the value.
        percent = backend.snapshot()["parameters"][0]["value"]
        require(percent in native_values, "fixture reported an unmapped native value")
        return native_values[percent]

    def proposal(before, after, *, base_revision=1):
        return {
            "revision": 1, "operation": "set-typed-plugin-parameter", "target": "plugin-parameter",
            "input": {"projectId": "switch-song", "instanceId": "vocal-switch", "parameterId": descriptor["id"],
                      "projectRevision": base_revision, "catalogRevision": 1, "before": before, "after": after},
        }

    def apply(request, *, confirmed=False):
        nonlocal revision
        catalog = {
            "revision": 1, "projectId": "switch-song", "instanceId": "vocal-switch", "projectRevision": revision,
            "catalogRevision": 1, "plugin": {"format": backend.format, "pluginId": backend.plugin_id},
            "parameters": [{**descriptor, "value": read_value(),
                            "access": {"read": True, "write": can_write, "automate": False, "modulate": False}}],
        }
        encode = lambda value: json.dumps(value, allow_nan=False).encode()
        parsed = parse_draft_tool_proposal_request(encode(request))
        status = check_draft_tool_parameter_proposal(parse_draft_tool_parameter_catalog(encode(catalog)), parsed)
        reference = subprocess.run(
            ["node", str(HERE / "typed-parameter-gate.mjs")],
            input=encode({"cases": [{"catalog": catalog, "request": request}]}),
            capture_output=True, check=True, timeout=10,
        )
        require(json.loads(reference.stdout) == [status], "JavaScript and Python proposal decisions differ")
        if status != "checked" or not confirmed:
            return status
        # The shared probe uses percent on its wire. Only checked values reach the mapping.
        fields = parsed["input"]
        result = backend.compare_and_set(1, backend.parameter_id, domain[fields["before"]], domain[fields["after"]])
        if result["status"] == "applied":
            revision += 1
        return result["status"]

    original = backend.capture_state()
    edit = proposal(initial, edited)
    require(read_value() == initial, "fixture did not start at the expected value")
    require(apply(edit) == "checked", "the preview should be accepted")
    for invalid in invalid_values:
        require(apply(proposal(initial, invalid), confirmed=True) == "invalid-value", "an invalid value passed")
    can_write = False
    require(apply(edit, confirmed=True) == "denied", "revoked write should be denied")
    require(not backend.applications and backend.capture_state() == original and read_value() == initial,
            "preview or rejected edit changed state or samples")
    can_write = True
    require(apply(edit, confirmed=True) == "applied" and read_value() == edited, "confirmed edit did not reach audio")
    changed = backend.capture_state()
    require(changed != original, "saved state did not record the change")
    require(apply(edit, confirmed=True) == "stale", "old edit should not get another native write")
    undo = proposal(edited, initial, base_revision=revision)
    require(apply(undo, confirmed=True) == "applied" and read_value() == initial, "Undo did not restore the signal")
    require(backend.capture_state() == original and backend.applications == [domain[edited], domain[initial]],
            "Undo must restore the same state with exactly two native writes")
    if choice:
        mute = proposal(initial, "muted-level", base_revision=revision)
        require(apply(mute, confirmed=True) == "applied" and read_value() == "muted-level",
                "the third choice did not mute audio")
    return changed, domain[edited]


if __name__ == "__main__":
    arguments = sys.argv[1:]
    vst3 = bool(arguments and arguments[0] in ("--vst3", "--vst3-choice"))
    choice = bool(arguments and arguments[0] in ("--clap-choice", "--vst3-choice"))
    paths = arguments[1:] if vst3 or choice else arguments
    if len(paths) != 2:
        raise SystemExit("usage: check_native_switch.py [--vst3 | --clap-choice | --vst3-choice] HOST MODULE")
    session = "choice" if choice else "switch"
    with open_native(paths, clap=not vst3, session=session) as native:
        changed_state, expected = replay(native, choice=choice)
    with open_native(paths, clap=not vst3, session=session) as reopened:
        require(reopened.restore_state(changed_state), "fresh instance did not restore the edited state")
        require(reopened.snapshot()["parameters"][0]["value"] == expected, "reopened state did not restore audio")
    print(f"{'VST3' if vst3 else 'CLAP'} {session}: both SDK decisions matched; "
          f"Undo restored original audio and bytes; fresh restore produced {expected}% gain.")
