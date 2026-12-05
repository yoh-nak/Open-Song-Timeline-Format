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
SOURCE_PCM = (0.5, -0.25, 0.125, -0.5)


class AudioUnitParameterTree:
    format = "au"
    plugin_id = "aufx/osgp/OSTF"

    def __init__(self, process, instance_id):
        self._process = process
        self._instance_id = instance_id

    def _read(self):
        line = self._process.stdout.readline()
        if not line:
            raise RuntimeError("AU parameter tree probe closed without replying")
        return json.loads(line)

    def _send(self, operation, arguments=""):
        self._process.stdin.write(f"{operation} {self._instance_id} {arguments}\n")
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
        return self._send("set", f"{parameter_id} {before:.17g} {after:.17g}")

    def render(self):
        reply = self._send("render")
        assert reply["status"] == "rendered", reply
        return reply["samples"]


def check(probe):
    with subprocess.Popen([str(probe)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8") as process:
        try:
            instances = {key: AudioUnitParameterTree(process, key) for key in ("mix", "copy")}
            assert instances["mix"]._read()["status"] == "ready"
            session = ReferencePluginSession("tree-test", instances, lambda _: True, lambda *_: True)
            client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
            try:
                exercise(client, lambda instance_id: instances[instance_id].render())
            finally:
                client.close()
            process.stdin.write("quit\n")
            process.stdin.flush()
            assert process.wait(timeout=5) == 0
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
    print("AUv3 grouped parameters: Node.js proposal preserved the full 64-bit address and instance through Apply and Undo.")
    print(f"AUv3 offline 48 kHz mono PCM: {[sample * .75 for sample in SOURCE_PCM]} -> "
          f"{[sample * .25 for sample in SOURCE_PCM]}; Undo restored the baseline, and the second instance stayed at 75%.")


def exercise(client, render):
    def read_catalog(instance_id="mix"):
        catalog = client.read_catalog(instance_id)
        assert parse_draft_tool_parameter_catalog(json.dumps(catalog).encode()) == catalog
        values = {entry["id"]: entry["value"] for entry in catalog["parameters"]}
        return catalog, values

    baseline_pcm = [sample * 0.75 for sample in SOURCE_PCM]

    def check_audio(mix_pcm):
        assert render("mix") == mix_pcm
        assert render("copy") == baseline_pcm

    assert client.list_instances() == [{"instanceId": key, "plugin": {
        "format": "au", "pluginId": AudioUnitParameterTree.plugin_id,
    }} for key in ("mix", "copy")]
    catalog, values = read_catalog()
    assert values == {LEAD: 75, OTHER: 50}
    assert read_catalog("copy")[1] == values
    check_audio(baseline_pcm)
    assert all(row["access"] == {"read": True, "write": True, "automate": False, "modulate": False}
               for row in catalog["parameters"])
    lead, = [row for row in catalog["parameters"] if row["id"] == LEAD]
    python_request = make_typed_request({**catalog, "parameters": [lead]}, 25)
    request = subprocess.run(
        ["node", str(Path(__file__).with_name("au-parameter-tree-request.mjs"))],
        input=json.dumps(catalog).encode(), stdout=subprocess.PIPE, check=True, timeout=15,
    ).stdout
    assert parse_draft_tool_proposal_request(request) == parse_draft_tool_proposal_request(python_request)
    assert client.apply_change("copy", request, request_id="wrong-device") == {"status": "wrong-target"}
    assert client.preview_change("mix", request) == {"status": "checked"}
    assert read_catalog()[1] == values
    check_audio(baseline_pcm)
    receipt = {"status": "applied", "revision": 2, "value": 25}
    assert client.apply_change("mix", request, request_id="lead-gain") == receipt
    assert client.read_change_receipt("mix", "lead-gain") == receipt
    assert client.read_change_receipt("copy", "lead-gain") == {"status": "not-found"}
    assert read_catalog()[1] == {LEAD: 25, OTHER: 50}
    assert read_catalog("copy")[1] == values
    assert client.undo_change("copy", request_id="wrong-undo", expected_revision=2) == {"status": "no-undo"}
    check_audio([sample * 0.25 for sample in SOURCE_PCM])
    assert client.undo_change("mix", request_id="undo-lead-gain", expected_revision=2) == {
        "status": "applied", "revision": 3, "value": 75,
    }
    assert read_catalog()[1] == values
    assert read_catalog("copy")[1] == values
    check_audio(baseline_pcm)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_au_parameter_tree.py AU_PARAMETER_TREE_PROBE")
    check(Path(sys.argv[1]).resolve(strict=True))
