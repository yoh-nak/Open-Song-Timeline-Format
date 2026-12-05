"""Verify the common immediate edit path on a registered AUv3 parameter tree."""

import json
from pathlib import Path
import subprocess
import sys

from check_native_parameter import make_typed_request
from ostf_sdk import parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


LEAD = "9007199254740993"
OTHER = "1"


class AudioUnitParameterTree:
    format = "au"
    plugin_id = "aufx/osgp/OSTF"

    def __init__(self, process):
        self._process = process
        assert self._read()["status"] == "ready"

    def _read(self):
        line = self._process.stdout.readline()
        if not line:
            raise RuntimeError("AU parameter tree probe closed without replying")
        return json.loads(line)

    def _send(self, command):
        self._process.stdin.write(command + "\n")
        self._process.stdin.flush()
        return self._read()

    def snapshot(self):
        reply = self._send("list")
        assert reply["status"] == "catalog", reply
        return {"catalogRevision": 1, "parameters": reply["parameters"]}

    def compare_and_set(self, catalog_revision, parameter_id, before, after):
        if catalog_revision != 1:
            return {"status": "catalog-changed"}
        if parameter_id not in {LEAD, OTHER}:
            return {"status": "unsupported"}
        return self._send(f"set {parameter_id} {before:.17g} {after:.17g}")


def check(probe):
    with subprocess.Popen([str(probe)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8") as process:
        try:
            backend = AudioUnitParameterTree(process)
            session = ReferencePluginSession("tree-test", {"mix": backend}, lambda _: True, lambda *_: True)
            client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
            try:
                exercise(client)
            finally:
                client.close()
            process.stdin.write("quit\n")
            process.stdin.flush()
            assert process.wait(timeout=5) == 0
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
    print("AUv3 grouped parameters: Node.js proposal preserved the full 64-bit address through Apply, readback and Undo.")


def exercise(client):
    def read_catalog():
        catalog = client.read_catalog("mix")
        assert parse_draft_tool_parameter_catalog(json.dumps(catalog).encode()) == catalog
        values = {entry["id"]: entry["value"] for entry in catalog["parameters"]}
        return catalog, values

    assert client.list_instances() == [{"instanceId": "mix", "plugin": {
        "format": "au", "pluginId": AudioUnitParameterTree.plugin_id,
    }}]
    catalog, values = read_catalog()
    assert values == {LEAD: 75, OTHER: 50}
    assert all(row["access"] == {"read": True, "write": True, "automate": False, "modulate": False}
               for row in catalog["parameters"])
    lead, = [row for row in catalog["parameters"] if row["id"] == LEAD]
    python_request = make_typed_request({**catalog, "parameters": [lead]}, 25)
    request = subprocess.run(
        ["node", str(Path(__file__).with_name("au-parameter-tree-request.mjs"))],
        input=json.dumps(catalog).encode(), stdout=subprocess.PIPE, check=True, timeout=15,
    ).stdout
    assert parse_draft_tool_proposal_request(request) == parse_draft_tool_proposal_request(python_request)
    assert client.preview_change("mix", request) == {"status": "checked"}
    assert read_catalog()[1] == values
    receipt = {"status": "applied", "revision": 2, "value": 25}
    assert client.apply_change("mix", request, request_id="lead-gain") == receipt
    assert client.read_change_receipt("mix", "lead-gain") == receipt
    assert read_catalog()[1] == {LEAD: 25, OTHER: 50}
    assert client.undo_change("mix", request_id="undo-lead-gain", expected_revision=2) == {
        "status": "applied", "revision": 3, "value": 75,
    }
    assert read_catalog()[1] == values


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_au_parameter_tree.py AU_PARAMETER_TREE_PROBE")
    check(Path(sys.argv[1]).resolve(strict=True))
