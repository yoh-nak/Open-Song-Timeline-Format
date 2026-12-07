"""Apply and undo OSTF Tools edits on a live CLAP sidechain compressor."""

from argparse import ArgumentParser
from contextlib import closing
import json
from math import isclose
from pathlib import Path
from queue import Empty, Queue
import subprocess
import sys
from threading import Thread

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python" / "src"))

from ostf_sdk import parse_draft_tool_parameter_catalog
from immediate_parameter_replay import make_typed_request
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


class SidechainBackend:
    format = "clap"
    catalog_revision = 1
    controls = {"threshold": (0, "dBFS", 256), "ratio": (1, ":1", 64)}

    def __init__(self, process):
        self.process = process
        self.lines = Queue()
        Thread(target=self._receive, daemon=True).start()
        status, self.plugin_id = self._reply()
        assert status == "ready"
        self.metadata = {}
        for control, (native_id, unit, _) in self.controls.items():
            status, identifier, minimum, maximum, name = self._reply()
            assert status == "info" and int(identifier) == native_id
            self.metadata[control] = {"id": control, "name": bytes.fromhex(name).decode("utf-8"),
                                      "type": "number", "unit": unit, "writable": True,
                                      "minimum": float(minimum), "maximum": float(maximum)}

    def _receive(self):
        try:
            for line in self.process.stdout:
                self.lines.put(line.split())
        finally:
            self.lines.put(None)

    def _reply(self):
        try:
            reply = self.lines.get(timeout=10)
        except Empty as error:
            raise RuntimeError("sidechain reference host timed out") from error
        if reply is None:
            raise RuntimeError("sidechain reference host closed before replying")
        return reply

    def _send(self, command):
        print(command, file=self.process.stdin, flush=True)
        return self._reply()

    def snapshot(self):
        status, *values = self._send("read")
        assert status == "values"
        return {"catalogRevision": self.catalog_revision, "parameters": [
            {**definition, "value": float(value)}
            for definition, value in zip(self.metadata.values(), values, strict=True)
        ]}

    def compare_and_set(self, revision, parameter_id, before, after):
        if revision != self.catalog_revision:
            return {"status": "catalog-changed"}
        native_id, _, steps = self.controls[parameter_id]
        if not (float(after) * steps).is_integer():
            return {"status": "invalid-value"}
        reply = self._send(f"set {native_id} {before:.17g} {after:.17g}")
        if reply == ["stale"]:
            return {"status": "stale"}
        status, value = reply
        if status != "value" or float(value) != after:
            raise RuntimeError(f"CLAP did not accept exact fixture value {after}: {reply}")
        return {"status": "applied", "value": float(value)}

    def check_pcm(self, attenuation_db):
        assert self._send("render 0") == ["pcm", "0.5", "-0.25"]
        status, left, right = self._send("render 1")
        gain = 10 ** (-attenuation_db / 20)
        assert status == "pcm" and isclose(float(left), 0.5 * gain, rel_tol=1e-7)
        assert isclose(float(right), -0.25 * gain, rel_tol=1e-7)


def check_catalog(backend):
    instance = "vocal-ducking"
    session = ReferencePluginSession("sidechain", {instance: backend}, lambda _: True, lambda *_: True)
    with closing(ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)) as client:
        assert client.list_instances() == [{"instanceId": instance,
                                            "plugin": {"format": "clap", "pluginId": backend.plugin_id}}]

        def read():
            catalog = client.read_catalog(instance)
            assert parse_draft_tool_parameter_catalog(json.dumps(catalog).encode()) == catalog
            return catalog, {row["id"]: row for row in catalog["parameters"]}

        _, initial = read()
        assert [(row["name"], row["value"], row["unit"], row["minimum"], row["maximum"])
                for row in initial.values()] == [("Threshold", -18, "dBFS", -120, 24), ("Ratio", 4, ":1", 1, 1000)]
        catalog, _ = read()
        unrepresentable = make_typed_request({**catalog, "parameters": [initial["ratio"]]}, 2.1)
        assert client.apply_change(instance, unrepresentable, request_id="off-grid") == {"status": "invalid-value"}
        assert read()[0] == catalog
        for parameter, after in (("threshold", -12), ("ratio", 2)):
            catalog, parameters = read()
            revision = catalog["projectRevision"]
            request = make_typed_request({**catalog, "parameters": [parameters[parameter]]}, after)
            backend.check_pcm(13.5)
            assert client.preview_change(instance, request) == {"status": "checked"}
            assert read()[0] == catalog
            backend.check_pcm(13.5)
            applied = client.apply_change(instance, request, request_id=f"set-{parameter}")
            assert applied == {"status": "applied", "revision": revision + 1, "value": after}
            assert read()[1] == {**parameters, parameter: {**parameters[parameter], "value": after}}
            backend.check_pcm(9)
            assert client.preview_change(instance, request) == {"status": "stale"}
            undone = client.undo_change(instance, expected_revision=revision + 1, request_id=f"undo-{parameter}")
            assert undone == {"status": "applied", "revision": revision + 2, "value": parameters[parameter]["value"]}
            assert read()[1] == initial
            backend.check_pcm(13.5)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("module", type=Path)
    args = parser.parse_args()
    command = [args.probe.resolve(strict=True), args.module.resolve(strict=True), "--sidechain-parameter-session"]
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8") as process:
        try:
            check_catalog(SidechainBackend(process))
            print("quit", file=process.stdin, flush=True)
            assert process.wait(timeout=10) == 0
        finally:
            if process.poll() is None:
                process.kill()
    print("CLAP threshold and ratio matched the OSTF Tools catalog, Apply, Undo and both detector PCM cases.")


if __name__ == "__main__":
    main()
