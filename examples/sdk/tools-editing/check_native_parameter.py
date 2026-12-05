"""Replay a common OSTF Tools request with live VST3 and optional CLAP gain."""

import json
from contextlib import contextmanager
import hashlib
from pathlib import Path
from queue import Empty, Queue
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python" / "src"))

from ostf_sdk import (
    SdkError, encode_draft_tool_proposal_request, inspect_edition_ostfp,
    parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request, replace_ostfp_plugin_state,
)
from native_plugin_state_package import (
    LIMITS, SOURCE_WAV, NativeState, build_package, check_rejections, read_states, with_shared_vst3_state,
)
from native_parameter_sync import check_parameter_sync
from native_state_checkpoint import check_checkpoint
from plugin_parameter_host import OPERATION, TARGET, ReferenceParameterHost
from typed_parameter_gate import check_typed_edit


class NativeGain:
    def __init__(self, process):
        self.process = process
        self.lines = Queue()
        self.applications = []
        Thread(target=self._receive, daemon=True).start()
        ready = self._reply()
        require(len(ready) == 4 and ready[0] == "ready" and ready[1].isascii() and ready[1].isdecimal(),
                f"invalid readiness reply: {ready}")
        self.native_parameter_id = ready[1]
        self.format, self.plugin_id = ready[2:]
        self.parameter_id = "gain"

    def _receive(self):
        try:
            for line in self.process.stdout:
                if line.startswith("parameter "):
                    self.lines.put(line.split()[1:])
        finally:
            self.lines.put(None)

    def _reply(self):
        try:
            reply = self.lines.get(timeout=10)
        except Empty as error:
            raise RuntimeError("native gain fixture timed out") from error
        if reply is None:
            raise RuntimeError("native gain fixture closed before replying")
        return reply

    def _send(self, text):
        self.process.stdin.write(text + "\n")
        self.process.stdin.flush()
        return self._reply()

    def snapshot(self):
        status, value, sample = self._send("read")
        value = float(value)
        require(status == "value" and float(sample) == audio_gain(value), "native readback differs from audio")
        return {"catalogRevision": 1, "parameters": [
            {"id": self.parameter_id, "name": "Gain", "type": "number", "unit": "percent",
             "minimum": 0, "maximum": 100, "writable": True, "value": value},
        ]}

    def compare_and_set(self, revision, parameter_id, before, after):
        if revision != 1:
            return {"status": "catalog-changed"}
        if parameter_id != self.parameter_id:
            return {"status": "unsupported"}
        reply = self._send(f"set {before:.17g} {after:.17g}")
        if reply == ["stale"]:
            return {"status": "stale"}
        if reply == ["invalid"]:
            return {"status": "invalid-value"}
        status, value, sample = reply
        value, sample = float(value), float(sample)
        require(status == "applied" and value == after and sample == audio_gain(value),
                f"unexpected native applied reply: {reply}")
        self.applications.append(value)
        return {"status": "applied", "value": value}

    def capture_state(self):
        status, state = self._send("state")
        require(status == "state", f"native state capture failed: {status}")
        return bytes.fromhex(state)

    def restore_state(self, state):
        return self._send(f"restore {state.hex()}") == ["restored"]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def audio_gain(percent):
    return struct.unpack("<f", struct.pack("<f", percent / 100))[0]


def check_live_catalog(host, backend, *, can_write=True):
    snapshot = host.catalog()
    catalog = {
        "revision": 1,
        "projectId": snapshot["projectId"], "instanceId": snapshot["instanceId"],
        "projectRevision": snapshot["revision"], "catalogRevision": snapshot["catalogRevision"],
        "plugin": {"format": backend.format, "pluginId": backend.plugin_id},
        "parameters": [{
            "id": item["id"], "name": item["name"], "type": "number", "unit": "percent",
            "minimum": item["minimum"], "maximum": item["maximum"], "value": item["value"],
            "access": {"read": True, "write": can_write and item["writable"],
                       "automate": False, "modulate": False},
            "conversion": {"kind": "linear", "nativeMinimum": 0, "nativeMaximum": 1,
                           "nativeUnit": "normalized" if backend.format == "vst3" else "ratio"},
        } for item in snapshot["parameters"]],
    }
    wire = json.dumps(catalog, separators=(",", ":")).encode()
    python = parse_draft_tool_parameter_catalog(wire)
    javascript = subprocess.run(["node", str(HERE / "plugin-parameter-request.mjs"), "--catalog"],
                                input=wire, stdout=subprocess.PIPE, check=True, timeout=10)
    require(json.loads(javascript.stdout) == python == catalog, "catalog decoders disagree on the live native gain")
    return python


def replay(backend, initial, edited):
    authorized = True
    host = ReferenceParameterHost("song-session", "vocal-gain", backend,
                                  lambda access, key: key == backend.parameter_id and (access == "read" or authorized))
    catalog = check_live_catalog(host, backend)
    parameter = catalog["parameters"][0]
    feature = "parameter-edit"
    capabilities = {"revisions": [1], "operations": [
        {"operation": OPERATION, "target": TARGET, "requiredHostFeatures": [feature]},
    ]}
    edit = {
        "projectId": "song-session", "instanceId": "vocal-gain", "parameterId": parameter["id"],
        "baseRevision": 1, "catalogRevision": 1, "before": initial, "after": edited, "unit": "percent",
    }
    initial_state = backend.capture_state()

    def input_bytes(value):
        return json.dumps(value, separators=(",", ":")).encode()

    def python_request(value):
        return encode_draft_tool_proposal_request(capabilities, capabilities, TARGET, {feature}, OPERATION,
                                                  input_bytes(value))

    require(parameter["value"] == initial, f"unexpected initial fixture gain: {parameter['value']}")
    request = subprocess.run(["node", str(HERE / "plugin-parameter-request.mjs")], input=input_bytes(edit),
                             stdout=subprocess.PIPE, check=True, timeout=10).stdout
    require(request == python_request(edit), "JavaScript and Python requests differ")
    require(host.proposal(request)["status"] == "checked" and not backend.applications, "checking wrote to the plug-in")
    wrong_instance = python_request({**edit, "instanceId": "guitar-gain"})
    require(host.proposal(wrong_instance, True)["status"] == "wrong-target" and not backend.applications,
            "another instance's proposal reached the plug-in")
    typed_operation = "set-typed-plugin-parameter"
    typed_capabilities = {"revisions": [1], "operations": [
        {"operation": typed_operation, "target": TARGET, "requiredHostFeatures": [feature]},
    ]}
    typed_edit = {key: value for key, value in edit.items() if key != "baseRevision"}
    typed_edit["projectRevision"] = edit["baseRevision"]

    def typed_proposal(value, confirmed=False):
        wire = encode_draft_tool_proposal_request(typed_capabilities, typed_capabilities, TARGET, {feature},
                                                  typed_operation, input_bytes(value))
        proposal = parse_draft_tool_proposal_request(wire)
        current = check_live_catalog(host, backend, can_write=authorized)
        status = check_typed_edit(current, proposal)
        if status != "checked" or not confirmed:
            return {"status": status}
        # Use the established native compare-and-set and Undo path for numeric gain.
        legacy = {key: item for key, item in value.items() if key != "projectRevision"}
        return host.proposal(python_request({**legacy, "baseRevision": value["projectRevision"]}), True)

    require(typed_proposal(typed_edit)["status"] == "checked", "typed preview was not accepted")
    require(typed_proposal({**typed_edit, "unit": "ratio"}, True)["status"] == "invalid-value",
            "wrong typed unit reached the native route")
    authorized = False
    require(host.proposal(request, True)["status"] == "denied" and not backend.applications,
            "revoked grant reached the plug-in")
    require(typed_proposal(typed_edit, True)["status"] == "denied" and not backend.applications,
            "revoked typed grant reached the plug-in")
    require(backend.capture_state() == initial_state and backend.snapshot()["parameters"][0]["value"] == initial,
            "a rejected typed proposal changed gain or native state")
    authorized = True
    applied = typed_proposal(typed_edit, True)
    require(applied == {"status": "applied", "revision": 2, "value": edited}, "confirmed request was not applied")
    require(check_live_catalog(host, backend)["parameters"][0]["value"] == edited,
            "catalog did not report the applied gain")
    edited_state = backend.capture_state()
    require(initial_state != edited_state, "native state did not record the confirmed edit")
    require(host.proposal(request, True)["status"] == "stale", "replayed request was not rejected")
    undone = host.undo(True)
    require(undone == {"status": "applied", "revision": 3, "value": initial}, "Undo failed")
    require(check_live_catalog(host, backend)["parameters"][0]["value"] == initial,
            "catalog did not report restored gain")
    require(backend.applications == [edited, initial], "native write count or ordering differs")
    require(backend.capture_state() == initial_state, "Undo changed the original native state bytes")

    follow_up = python_request({**edit, "baseRevision": 3, "after": 62.5})
    require(host.proposal(follow_up, True) == {"status": "applied", "revision": 4, "value": 62.5},
            "Python follow-up was not applied")
    follow_up_state = backend.capture_state()
    require(backend.compare_and_set(1, parameter["id"], 62.5, 50)["status"] == "applied", "fixture manual edit failed")
    require(backend.compare_and_set(1, parameter["id"], 62.5, initial)["status"] == "stale",
            "native compare-and-set did not report a stale expected value")
    stale_undo = host.undo(True)
    require(stale_undo["status"] == "stale" and host.catalog()["parameters"][0]["value"] == 50,
            "stale Undo changed the manual edit")
    return (request, applied, undone, stale_undo), edited_state, follow_up_state


@contextmanager
def open_native(paths, *, clap, signal_switch=False):
    executable, module = (str(Path(arg).resolve(strict=True)) for arg in paths)
    options = ["--switch-session" if signal_switch else "--parameter-session"]
    if not clap:
        options.insert(0, "--fixture")
    with subprocess.Popen([executable, module, *options], text=True, encoding="utf-8",
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        try:
            backend = NativeGain(process)
            require(backend.format == ("clap" if clap else "vst3"), "fixture reported a different plug-in format")
            yield backend
            process.stdin.write("quit\n")
            process.stdin.flush()
            require(process.wait(timeout=10) == 0, "native gain fixture did not close cleanly")
        finally:
            if process.poll() is None:
                process.kill()


def run_reference(paths, initial, edited, *, clap=False, seed=False):
    with open_native(paths, clap=clap) as backend:
        if seed:
            before = backend.snapshot()["parameters"][0]["value"]
            require(backend.compare_and_set(1, backend.parameter_id, before, initial)["status"] == "applied",
                    "could not seed reference gain")
            backend.applications.clear()
        if clap:
            require(backend.compare_and_set(1, backend.parameter_id, initial, 25.5)["status"] == "invalid-value"
                    and backend.snapshot()["parameters"][0]["value"] == initial,
                    "CLAP accepted a change it cannot round-trip exactly")
        result, state, follow_up = replay(backend, initial, edited)
        return (backend.native_parameter_id, result, NativeState(backend.format, backend.plugin_id, state),
                NativeState(backend.format, backend.plugin_id, follow_up))


def check_reopen(paths, state, expected, wrong_format=None, *, clap=False):
    with open_native(paths, clap=clap) as backend:
        require((backend.format, backend.plugin_id) == (state.format, state.plugin_id),
                "loaded plug-in identity differs from saved state binding")
        fresh = backend.snapshot()["parameters"][0]["value"]
        require(fresh == (100 if clap else 35) and fresh != expected, "reopened instance is not fresh")
        saved = state.data
        require(backend.restore_state(saved), "native state could not be restored")
        require(backend.snapshot()["parameters"][0]["value"] == expected, "restored gain differs from saved gain")
        require(backend.capture_state() == saved, "recaptured state bytes differ")
        rejected = [saved[:-1], saved + b"\x00", bytes([saved[0] ^ 1]) + saved[1:]]
        if wrong_format is not None:
            rejected.append(wrong_format)
        for invalid in rejected:
            require(not backend.restore_state(invalid), "invalid or foreign native state was accepted")
            require(backend.snapshot()["parameters"][0]["value"] == expected and backend.capture_state() == saved,
                    "rejected state changed gain, audio or captured bytes")
    return hashlib.sha256(saved).hexdigest()


def check_package_edit(package_path, package, replacement, clap_state):
    original = inspect_edition_ostfp(package, LIMITS)
    before = original.original.identify()

    def edit(source, expected, state, plugin_id=replacement.plugin_id):
        return replace_ostfp_plugin_state(source, expected, LIMITS, "vst3", "vst3-gain", "vst3", plugin_id, state)

    staged = edit(package, before, replacement.data)
    shared = with_shared_vst3_state(package)
    shared_id = inspect_edition_ostfp(shared, LIMITS).original.identify()
    for args, reason in (
        ((staged.copy_bytes(), before, replacement.data), "SDK.STALE_ARTIFACT"),
        ((package, before, replacement.data, "different-class"), "SDK.INVALID_ARGUMENT"),
        ((shared, shared_id, replacement.data), "SDK.UNSUPPORTED_FORMAT"),
    ):
        try:
            edit(*args)
        except SdkError as error:
            require(error.diagnostic.code == reason, f"unexpected state write error: {error.diagnostic.code}")
        else:
            raise RuntimeError(f"state write should fail with {reason}")
    require(edit(staged.copy_bytes(), staged.identify(), replacement.data).copy_bytes() == staged.copy_bytes(),
            "unchanged plug-in state rewrote the archive")
    different_size = replacement.data + b"\x00"
    require(read_states(edit(package, before, different_size).copy_bytes())[0].data == different_size,
            "opaque state with a different length did not round-trip")
    directory = package_path.parent
    native_state = directory / "changed-state.bin"
    output = directory / "javascript-edited.ostfp"
    shared_path = directory / "shared.ostfp"
    native_state.write_bytes(replacement.data)
    shared_path.write_bytes(shared)
    javascript = subprocess.run(["node", str(HERE / "read-native-state-package.mjs"), str(package_path),
                                 str(native_state), str(output), str(shared_path)], stdout=subprocess.PIPE, check=True, timeout=10)
    require(json.loads(javascript.stdout) == [replacement.receipt(), clap_state.receipt()],
            "JS readback did not find the updated device and untouched state")
    require(output.read_bytes() == staged.copy_bytes(), "JavaScript and Python staged different package bytes")
    updated = inspect_edition_ostfp(output.read_bytes(), LIMITS)
    require(updated.member_paths == original.member_paths, "member order differs after replacement")
    mutable = {"manifest.json", "production.json", "assets/vst3-state.bin"}
    for path in original.member_paths:
        if path not in mutable:
            require(updated.read_member(path).copy_bytes() == original.read_member(path).copy_bytes(),
                    f"unrelated member changed: {path}")
    require(updated.resolve_resource("production.json", "productionAsset", "reference-audio").copy_bytes() ==
            original.read_member(SOURCE_WAV).copy_bytes(), "unrelated audio binding changed")
    return read_states(output.read_bytes())


def main():
    if len(sys.argv) == 3:
        paths = sys.argv[1:3]
        _, _, state, _ = run_reference(paths, 35, 25.5)
        with TemporaryDirectory(prefix="ostf-native-gain-") as directory:
            saved_file = Path(directory) / "gain.vst3-state"
            saved_file.write_bytes(state.data)
            digest = check_reopen(paths, NativeState(state.format, state.plugin_id, saved_file.read_bytes()), 25.5)
        print(f"VST3 applied 25.5%, survived a fresh instance, and recaptured state SHA-256 {digest}.")
        return
    if (len(sys.argv) not in (6, 9) or sys.argv[3] != "--clap"
            or (len(sys.argv) == 9 and sys.argv[6] != "--vst3-sync")):
        raise SystemExit("Usage: check_native_parameter.py LOADER VST3_MODULE "
                         "[--clap HOST CLAP_MODULE [--vst3-sync PROBE SYNC_MODULE]]")
    vst_paths, clap_paths = sys.argv[1:3], sys.argv[4:6]
    native_sync = tuple(str(Path(path).resolve(strict=True)) for path in sys.argv[7:9])
    vst_id, vst, vst_state, replacement = run_reference(vst_paths, 37.5, 25, seed=True)
    clap_id, clap, clap_state, changed_clap = run_reference(clap_paths, 37.5, 25, clap=True, seed=True)
    require(vst == clap, "VST3 and CLAP requests or receipts differ")
    print(f"VST3 (native ID {vst_id}) and CLAP (native ID {clap_id}) matched requests and receipts.")
    print("Audio gain: 37.5 -> 25 -> 37.5; stale Undo preserved 50 in both.")
    with TemporaryDirectory(prefix="ostf-native-gain-") as directory:
        package_path = Path(directory) / "native-gain-state.ostfp"
        package_path.write_bytes(build_package((vst_state, clap_state)))
        package = package_path.read_bytes()
        loaded = read_states(package)
        require(loaded == (vst_state, clap_state), "OSTFP state bindings did not recover original bytes")
        javascript = subprocess.run(["node", str(HERE / "read-native-state-package.mjs"), str(package_path)],
                                    stdout=subprocess.PIPE, check=True, timeout=10)
        require(json.loads(javascript.stdout) == [state.receipt() for state in loaded],
                "JavaScript and Python disagree on reopened state identity")
        check_rejections(package)
        vst_digest = check_reopen(vst_paths, loaded[0], 25, loaded[1].data)
        clap_digest = check_reopen(clap_paths, loaded[1], 25, loaded[0].data, clap=True)
        updated_vst, untouched_clap = check_package_edit(package_path, package, replacement, clap_state)
        check_reopen(vst_paths, updated_vst, 62.5, untouched_clap.data)
        check_reopen(clap_paths, untouched_clap, 25, updated_vst.data, clap=True)
        snapshots = []
        for mode in ("rollback", "wal"):
            checkpoint_dir = package_path.parent / mode
            checkpoint_dir.mkdir()
            snapshots.append(check_checkpoint(checkpoint_dir, package, replacement, changed_clap, clap_state,
                                              wal=mode == "wal"))
        require(snapshots[0] == snapshots[1], "SQLite journal modes reopened different bytes")
        undone, winning, sync_stages = snapshots[1]
        undone_vst, undone_clap = read_states(undone)
        winning_vst, winning_clap = read_states(winning)
        require((undone_vst, undone_clap) == loaded, "persistent Undo restored different device states")
        require((winning_vst, winning_clap) == (replacement, clap_state), "later checkpoint lost a device edit")
        check_reopen(vst_paths, undone_vst, 25, undone_clap.data)
        check_reopen(clap_paths, undone_clap, 25, undone_vst.data, clap=True)
        check_reopen(vst_paths, winning_vst, 62.5, winning_clap.data)
        check_reopen(clap_paths, winning_clap, 25, winning_vst.data, clap=True)
        trace = check_parameter_sync(package_path.parent, sync_stages,
                                     [(vst_state, 25), (clap_state, 25), (replacement, 62.5), (changed_clap, 62.5)],
                                     native_sync)
    print("OSTFP device bindings reopened in JavaScript and Python; invalid bindings and digests were rejected.")
    print(f"Fresh instances restored 25% and rejected each other's state. VST3 {len(vst_state.data)} bytes {vst_digest}.")
    print(f"CLAP {len(clap_state.data)} bytes {clap_digest}.")
    print("Both SDKs staged identical replacement ZIPs. VST3 reopened at 62.5%, CLAP at 25%; Score and WAV were unchanged.")
    print("Both SDKs agreed on live VST3 and CLAP gain catalogs before Apply, after Apply and after Undo.")
    print("SQLite rollback journal and WAL reopened identical ZIPs. Undo restored revision 3; later saves preserved revision 6.")
    print(f"Both Project Sync hosts matched {len(trace)} stages, including grant narrowing and late-delivery rejection.")
    if native_sync:
        print("Both projection sets passed the VST3 Project Sync ABI replay with two live Tool instances.")


if __name__ == "__main__":
    main()
