"""Check the common OSTF Tools operations on the macOS AudioToolbox mixer."""

import json
from math import isclose
from pathlib import Path
import subprocess
import sys

from check_native_parameter import make_typed_request, require
from ostf_sdk import parse_draft_tool_parameter_catalog
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


class AudioUnitMixer:
    format = "au"
    plugin_id = "aumx/mcmx/appl"

    def __init__(self, process):
        self._process = process
        ready = self._read_reply()
        require(ready["status"] == "ready", "Audio Unit probe did not start")
        self.parameter_id = f'{ready["scope"]}:0:{ready["parameterId"]}'

    def _read_reply(self):
        reply = self._process.stdout.readline()
        require(bool(reply), "Audio Unit probe closed without replying")
        return json.loads(reply)

    def _send(self, command):
        self._process.stdin.write(command + "\n")
        self._process.stdin.flush()
        return self._read_reply()

    def snapshot(self):
        reading = self._send("read")
        require(reading["status"] == "value", "Audio Unit volume could not be read")
        return {"catalogRevision": 1, "parameters": [{
            "id": self.parameter_id, "name": "Mixer volume", "type": "number", "unit": "percent",
            "minimum": 0, "maximum": 100, "value": reading["value"] * 100, "writable": True,
            "semantic": {"id": "gain.linearMultiplier", "source": "adapter"},
            "conversion": {"kind": "linear", "nativeMinimum": 0, "nativeMaximum": 1, "nativeUnit": "ratio"},
        }]}

    def compare_and_set(self, catalog_revision, parameter_id, before, after):
        if catalog_revision != 1:
            return {"status": "catalog-changed"}
        if parameter_id != self.parameter_id:
            return {"status": "unsupported"}
        response = self._send(f"set {before / 100:.17g} {after / 100:.17g}")
        if response["status"] == "applied":
            response["value"] *= 100
        return response

    def reopen(self):
        return self._send("reopen")

    def check_audio(self, gain):
        reply = self._send("render")
        expected = [sample * gain for sample in (0.5, -0.25, 0.125, -0.5)]
        assert reply["status"] == "rendered" and all(
            isclose(actual, target, rel_tol=0, abs_tol=1e-6)
            for actual, target in zip(reply["samples"], expected, strict=True)
        ), reply
        return reply["samples"]

    def replay_volume(self, parameter):
        scope, _element, parameter_id = parameter["id"].split(":")
        return self._send(f'replay-volume {scope} {parameter_id} {parameter["value"] / 100:.17g}')


def check(probe):
    with subprocess.Popen([str(probe)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as process:
        try:
            mixer = AudioUnitMixer(process)
            session = ReferencePluginSession("mix", {"mixer": mixer}, lambda _: True, lambda *_: True)
            client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
            directory = client.list_instances()
            assert directory == [{"instanceId": "mixer", "plugin": {"format": "au", "pluginId": mixer.plugin_id}}]
            catalog = client.read_catalog("mixer")
            assert parse_draft_tool_parameter_catalog(json.dumps(catalog).encode()) == catalog
            assert catalog["parameters"][0]["value"] == 100
            original_audio = mixer.check_audio(1)
            request = make_typed_request(catalog, 25)
            assert client.preview_change("mixer", request) == {"status": "checked"}
            assert client.read_catalog("mixer")["parameters"][0]["value"] == 100
            receipt = {"status": "applied", "revision": 2, "value": 25}
            assert client.apply_change("mixer", request, request_id="volume") == receipt
            assert client.read_change_receipt("mixer", "volume") == receipt
            edited = client.read_catalog("mixer")["parameters"][0]
            assert edited["value"] == 25
            edited_audio = mixer.check_audio(0.25)
            reopened = mixer.reopen()
            assert reopened["status"] in {"restored", "state-mismatch"} and reopened["fresh"] == 1, reopened
            if reopened["status"] == "restored":
                assert reopened["value"] == 0.25, reopened
            else:
                assert reopened["value"] != 0.25, reopened
            assert mixer.replay_volume(edited) == {"status": "replayed", "value": 0.25}
            assert client.read_catalog("mixer")["parameters"][0]["value"] == 25
            assert mixer.check_audio(0.25) == edited_audio
            undo = {"status": "applied", "revision": 3, "value": 100}
            assert client.undo_change("mixer", request_id="undo-volume", expected_revision=2) == undo
            assert client.read_change_receipt("mixer", "undo-volume") == undo
            assert client.read_catalog("mixer")["parameters"][0]["value"] == 100
            assert mixer.check_audio(1) == original_audio
            client.close()
            process.stdin.write("quit\n")
            process.stdin.flush()
            assert process.wait(timeout=5) == 0
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
    print(f"Apple Multichannel Mixer: catalog, 25% edit, fresh-instance parameter replay, and Undo passed; "
          f"native state recall: {reopened['status']} (gain {reopened['value']}).")
    print(f"Offline mono Float32 at 48 kHz: {original_audio} -> {edited_audio}; replay and Undo matched.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_au_mixer.py AU_MIXER_PROBE")
    check(Path(sys.argv[1]).resolve(strict=True))
