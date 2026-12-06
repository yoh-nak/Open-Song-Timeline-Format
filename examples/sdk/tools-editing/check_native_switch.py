"""Replay typed Boolean and choice edits on native parameter fixtures."""

import json
import subprocess
import sys

from check_native_parameter import HERE, open_native, require
from parameter_pipe import decode_parameter_json, dispatch_parameter_frame, encode_parameter_reply
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


class NativeSwitchAdapter:
    """Translate a fixture's native percentage values into declared typed values."""

    def __init__(self, backend, descriptor, domain):
        self._backend = backend
        self._descriptor = descriptor
        self._domain = domain
        self._values = {percent: value for value, percent in domain.items()}
        self.format, self.plugin_id = backend.format, backend.plugin_id
        self.parameter_id = descriptor["id"]
        self.applications = []

    def snapshot(self):
        native = self._backend.snapshot()
        # The native probe checks the audio along with the reported value.
        parameter, = [item for item in native["parameters"] if item["id"] == self._backend.parameter_id]
        percent = parameter["value"]
        require(percent in self._values, "fixture reported an unmapped native value")
        return {"catalogRevision": native["catalogRevision"], "parameters": [
            {**self._descriptor, "value": self._values[percent], "writable": parameter["writable"]},
        ]}

    def compare_and_set(self, revision, parameter_id, before, after):
        require(parameter_id == self._descriptor["id"], "the host dispatched to an unexpected parameter")
        result = self._backend.compare_and_set(
            revision, self._backend.parameter_id, self._domain[before], self._domain[after],
        )
        if result["status"] != "applied":
            return result
        percent = result["value"]
        self.applications.append(percent)
        return {**result, "value": self._values[percent]}

    def capture_state(self):
        return self._backend.capture_state()

    def restore_state(self, state):
        return self._backend.restore_state(state)


def discrete_mapping(choice, choice_unity):
    if choice:
        # Catalog order differs from native order. The IDs drive the mapping.
        domain = {"double-level": 2 * choice_unity, "muted-level": 0, "unity-level": choice_unity}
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
    return descriptor, domain, initial, edited, invalid_values


def replay(backend, *, choice=False, choice_unity=100, observe=None):
    can_write = True
    descriptor, domain, initial, edited, invalid_values = discrete_mapping(choice, choice_unity)
    instance = "vocal-switch"
    adapter = NativeSwitchAdapter(backend, descriptor, domain)
    session = ReferencePluginSession("switch-song", {instance: adapter}, lambda _: True,
                                     lambda _, access, __: access == "read" or can_write)
    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)

    def call(method, **fields):
        frame = json.dumps({"method": method, "instanceId": instance, **fields}, allow_nan=False).encode() + b"\n"
        response = encode_parameter_reply(dispatch_parameter_frame(client, frame))
        return decode_parameter_json(response.encode("ascii"))

    def catalog():
        return call("read-catalog")["catalog"]

    def read_value():
        value = catalog()["parameters"][0]["value"]
        require(type(value) is type(initial), "the catalog did not retain the parameter's JSON type")
        if observe is not None:
            observe(domain[value])
        return value

    def proposal(before, after, *, base_revision=1):
        return {
            "revision": 1, "operation": "set-typed-plugin-parameter", "target": "plugin-parameter",
            "input": {"projectId": "switch-song", "instanceId": instance, "parameterId": descriptor["id"],
                      "projectRevision": base_revision, "catalogRevision": 1, "before": before, "after": after},
        }

    def preview(request):
        status = call("preview-change", proposal=json.dumps(request))["status"]
        reference = subprocess.run(
            ["node", str(HERE / "typed-parameter-gate.mjs")],
            input=json.dumps({"cases": [{"catalog": catalog(), "request": request}]}).encode(),
            capture_output=True, check=True, timeout=10,
        )
        require(json.loads(reference.stdout) == [status], "JavaScript and Python proposal decisions differ")
        return status

    def apply(request, request_id):
        return call("apply-change", proposal=json.dumps(request), requestId=request_id)

    try:
        original = backend.capture_state()
        edit = proposal(initial, edited)
        require(read_value() == initial, "fixture did not start at the expected value")
        require(preview(edit) == "checked", "the preview should be accepted")
        for invalid in invalid_values:
            rejected = proposal(initial, invalid)
            require(preview(rejected) == "invalid-value"
                    and apply(rejected, "invalid") == {"status": "invalid-value"}, "an invalid value passed")
        with_unit = {**edit, "input": {**edit["input"], "unit": "percent"}}
        require(apply(with_unit, "invalid-unit") == {"status": "invalid-value"}, "a nonnumeric unit passed")
        can_write = False
        require(apply(edit, "edit") == {"status": "denied"}, "revoked write should be denied")
        require(not adapter.applications and backend.capture_state() == original and read_value() == initial,
                "preview or rejected edit changed state or samples")
        can_write = True
        applied = {"status": "applied", "revision": 2, "value": edited}
        require(apply(edit, "edit") == applied and read_value() == edited, "confirmed edit did not reach audio")
        changed = backend.capture_state()
        require(changed != original, "saved state did not record the change")
        require(apply(edit, "edit") == call("read-change-receipt", requestId="edit") == applied,
                "a retry did not recover the applied result")
        require(apply(edit, "stale") == {"status": "stale"}, "old edit should not get another native write")
        undone = {"status": "applied", "revision": 3, "value": initial}
        for _ in range(2):
            require(call("undo-change", projectRevision=2, requestId="undo") == undone
                    and read_value() == initial, "Undo did not restore the signal")
        require(backend.capture_state() == original and adapter.applications == [domain[edited], domain[initial]],
                "Undo must restore the same state with exactly two native writes")
        if choice:
            mute = proposal(initial, "muted-level", base_revision=3)
            require(apply(mute, "mute")["status"] == "applied" and read_value() == "muted-level",
                    "the third choice did not mute audio")
        return changed, domain[edited]
    finally:
        client.close()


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
