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

from ostf_sdk import encode_draft_tool_proposal_request
from plugin_parameter_host import OPERATION, TARGET, ReferenceParameterHost


class NativeGain:
    def __init__(self, process):
        self.process = process
        self.lines = Queue()
        self.applications = []
        Thread(target=self._receive, daemon=True).start()
        ready = self._reply()
        require(len(ready) == 2 and ready[0] == "ready" and ready[1].isascii() and ready[1].isdecimal(),
                f"invalid readiness reply: {ready}")
        self.native_parameter_id = ready[1]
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


def replay(backend, initial, edited):
    authorized = True
    host = ReferenceParameterHost("song-session", "vocal-gain", backend,
                                  lambda access, key: key == backend.parameter_id and (access == "read" or authorized))
    parameter = host.catalog()["parameters"][0]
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
    authorized = False
    require(host.proposal(request, True)["status"] == "denied" and not backend.applications,
            "revoked grant reached the plug-in")
    authorized = True
    applied = host.proposal(request, True)
    require(applied == {"status": "applied", "revision": 2, "value": edited}, "confirmed request was not applied")
    edited_state = backend.capture_state()
    require(initial_state != edited_state, "native state did not record the confirmed edit")
    require(host.proposal(request, True)["status"] == "stale", "replayed request was not rejected")
    undone = host.undo(True)
    require(undone == {"status": "applied", "revision": 3, "value": initial}, "Undo failed")
    require(backend.applications == [edited, initial], "native write count or ordering differs")
    require(backend.capture_state() == initial_state, "Undo changed the original native state bytes")

    follow_up = python_request({**edit, "baseRevision": 3, "after": 62.5})
    require(host.proposal(follow_up, True) == {"status": "applied", "revision": 4, "value": 62.5},
            "Python follow-up was not applied")
    require(backend.compare_and_set(1, parameter["id"], 62.5, 50)["status"] == "applied", "fixture manual edit failed")
    require(backend.compare_and_set(1, parameter["id"], 62.5, initial)["status"] == "stale",
            "native compare-and-set did not report a stale expected value")
    stale_undo = host.undo(True)
    require(stale_undo["status"] == "stale" and host.catalog()["parameters"][0]["value"] == 50,
            "stale Undo changed the manual edit")
    return (request, applied, undone, stale_undo), edited_state


@contextmanager
def open_native(paths, *, clap):
    executable, module = (str(Path(arg).resolve(strict=True)) for arg in paths)
    options = ["--parameter-session"] if clap else ["--fixture", "--parameter-session"]
    with subprocess.Popen([executable, module, *options], text=True, encoding="utf-8",
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        try:
            yield NativeGain(process)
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
        result, state = replay(backend, initial, edited)
        return backend.native_parameter_id, result, state


def check_reopen(paths, saved_file, expected, wrong_format=None, *, clap=False):
    with open_native(paths, clap=clap) as backend:
        fresh = backend.snapshot()["parameters"][0]["value"]
        require(fresh == (100 if clap else 35) and fresh != expected, "reopened instance is not fresh")
        saved = saved_file.read_bytes()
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


def main():
    if len(sys.argv) == 3:
        paths = sys.argv[1:3]
        _, _, state = run_reference(paths, 35, 25.5)
        with TemporaryDirectory(prefix="ostf-native-gain-") as directory:
            saved_file = Path(directory) / "gain.vst3-state"
            saved_file.write_bytes(state)
            digest = check_reopen(paths, saved_file, 25.5)
        print(f"VST3 applied 25.5%, survived a fresh instance, and recaptured state SHA-256 {digest}.")
        return
    if len(sys.argv) != 6 or sys.argv[3] != "--clap":
        raise SystemExit("Usage: check_native_parameter.py LOADER VST3_MODULE [--clap HOST CLAP_MODULE]")
    vst_paths, clap_paths = sys.argv[1:3], sys.argv[4:6]
    vst_id, vst, vst_state = run_reference(vst_paths, 37.5, 25, seed=True)
    clap_id, clap, clap_state = run_reference(clap_paths, 37.5, 25, clap=True, seed=True)
    require(vst == clap, "VST3 and CLAP requests or receipts differ")
    print(f"VST3 (native ID {vst_id}) and CLAP (native ID {clap_id}) matched requests and receipts.")
    print("Audio gain: 37.5 -> 25 -> 37.5; stale Undo preserved 50 in both.")
    with TemporaryDirectory(prefix="ostf-native-gain-") as directory:
        vst_file = Path(directory) / "gain.vst3-state"
        clap_file = Path(directory) / "gain.clap-state"
        vst_file.write_bytes(vst_state)
        clap_file.write_bytes(clap_state)
        vst_digest = check_reopen(vst_paths, vst_file, 25, clap_state)
        clap_digest = check_reopen(clap_paths, clap_file, 25, vst_state, clap=True)
    print(f"Fresh instances restored 25% and rejected each other's state. VST3 {len(vst_state)} bytes {vst_digest}.")
    print(f"CLAP {len(clap_state)} bytes {clap_digest}.")


if __name__ == "__main__":
    main()
