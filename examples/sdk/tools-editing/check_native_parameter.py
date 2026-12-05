"""Apply a common OSTF Tools request to a live Windows VST3 reference module."""

import json
from pathlib import Path
from queue import Empty, Queue
import struct
import subprocess
import sys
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
        self.parameter_id = ready[1]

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
            raise RuntimeError("VST3 fixture timed out") from error
        if reply is None:
            raise RuntimeError("VST3 fixture closed before replying")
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


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def audio_gain(percent):
    return struct.unpack("<f", struct.pack("<f", percent / 100))[0]


def replay(backend):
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
        "baseRevision": 1, "catalogRevision": 1, "before": parameter["value"], "after": 25.5, "unit": "percent",
    }

    def input_bytes(value):
        return json.dumps(value, separators=(",", ":")).encode()

    def python_request(value):
        return encode_draft_tool_proposal_request(capabilities, capabilities, TARGET, {feature}, OPERATION,
                                                  input_bytes(value))

    # JSON has a single number type. Use the original whole-number spelling
    # in both SDKs for the cross-language byte comparison.
    require(edit["before"] == 35, f"unexpected initial fixture gain: {edit['before']}")
    edit["before"] = 35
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
    require(host.proposal(request, True) == {"status": "applied", "revision": 2, "value": 25.5},
            "confirmed request was not applied")
    require(host.proposal(request, True)["status"] == "stale", "replayed request was not rejected")
    require(host.undo(True) == {"status": "applied", "revision": 3, "value": 35}, "Undo failed")
    require(backend.applications == [25.5, 35], "native write count or ordering differs")

    follow_up = python_request({**edit, "baseRevision": 3, "after": 62.5})
    require(host.proposal(follow_up, True) == {"status": "applied", "revision": 4, "value": 62.5},
            "Python follow-up was not applied")
    require(backend.compare_and_set(1, parameter["id"], 62.5, 50)["status"] == "applied", "fixture manual edit failed")
    require(backend.compare_and_set(1, parameter["id"], 62.5, 35)["status"] == "stale",
            "native compare-and-set accepted an outdated value")
    require(host.undo(True)["status"] == "stale" and host.catalog()["parameters"][0]["value"] == 50,
            "stale Undo changed the manual edit")


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: check_native_parameter.py LOADER VST3_MODULE")
    paths = [str(Path(arg).resolve(strict=True)) for arg in sys.argv[1:]]
    with subprocess.Popen([*paths, "--fixture", "--parameter-session"], text=True, encoding="utf-8",
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        try:
            replay(NativeGain(process))
            process.stdin.write("quit\n")
            process.stdin.flush()
            require(process.wait(timeout=10) == 0, "VST3 fixture did not close cleanly")
        finally:
            if process.poll() is None:
                process.kill()
    print("Identical SDK requests drove native VST3 gain 35 -> 25.5 -> 35; stale Undo preserved 50.")


if __name__ == "__main__":
    main()
