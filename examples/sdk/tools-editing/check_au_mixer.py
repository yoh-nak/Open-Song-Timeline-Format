"""Check the common OSTF Tools operations on the macOS AudioToolbox mixer."""

import json
from math import isclose
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_native_parameter import make_typed_request, require
from au_mixer_project import CHANNEL, LANE, PLUGIN, build_au_gain_project, read_au_gain_point, read_au_opening_gain
from native_plugin_state_package import LIMITS, PRODUCTION
from ostf_sdk import (
    check_draft_tool_parameter_proposal, inspect_edition_ostfp, parse_draft_tool_parameter_catalog,
    parse_draft_tool_proposal_request, read_core_source_frame_positions, replace_ostfp_device_automation_point,
)
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


class AudioUnitMixer:
    format = PLUGIN["format"]
    plugin_id = PLUGIN["pluginId"]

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

    def probe_timed_gain(self, catalog):
        offset, parameter = reopen_timed_gain(catalog)
        scope, _element, parameter_id = parameter["id"].split(":")
        reply = self._send(f'schedule-gain {scope} {parameter_id} {offset} {parameter["value"] / 100:.17g}')
        block_frames = 512
        measurement_frames = block_frames * 8
        assert reply["status"] == "step-probed" and len(reply["samples"]) == measurement_frames
        pattern = (0.5, -0.25, 0.125, -0.5)
        baseline = [pattern[i % len(pattern)] for i in range(measurement_frames)]
        target = [sample * 0.25 for sample in baseline]

        def differences(expected):
            return [i for i, (actual, value) in enumerate(zip(reply["samples"], expected, strict=True))
                    if not isclose(actual, value, rel_tol=0, abs_tol=1e-6)]

        changed = differences(baseline)
        deviations = differences(baseline[:offset] + target[offset:])
        last_deviation = deviations[-1] if deviations else offset - 1
        settled = last_deviation + 1 if measurement_frames - last_deviation - 1 >= block_frames else None
        assert not changed or changed[0] >= offset, "Audio Unit output changed before the scheduled frame"
        print(f'Audio Unit scheduled gain: expected offset {offset}; OSStatus {reply["scheduleStatus"]}; '
              f'first changed frame {changed[0] if changed else None}; '
              f'first-block step deviations {sum(frame < block_frames for frame in deviations)}; '
              f'settled frame {settled} within {measurement_frames} frames; '
              f'control readback {reply["value"]}; samples around step {reply["samples"][offset - 2:offset + 3]}.')


def reopen_timed_gain(catalog):
    initial, = catalog["parameters"]
    authored = build_au_gain_project(initial["id"], timed=True)
    with TemporaryDirectory(prefix="ostf-au-timed-") as directory:
        path = Path(directory) / "au-mixer-timed-gain.ostfp"
        path.write_bytes(authored.original.copy_bytes())
        project = inspect_edition_ostfp(path.read_bytes(), LIMITS)
    assert read_au_opening_gain(project, catalog) == {"id": initial["id"], "value": 100}
    score = project.read_member(project.score_path).copy_bytes()
    frame, = read_core_source_frame_positions(score, [16], 48_000, 1_000_000, 100)
    assert (frame.numerator, frame.denominator, frame.sample_frame) == ("375", "1", 375), frame
    return frame.sample_frame, read_au_gain_point(project, catalog, frame.source_tick)


def check_au_gain_access(catalog):
    """Check the common gate's independent grants for the measured AU control."""
    initial, = catalog["parameters"]
    assert initial["access"] == {"read": True, "write": True, "automate": False, "modulate": False}
    offset, selected = reopen_timed_gain(catalog)
    immediate = parse_draft_tool_proposal_request(make_typed_request(catalog, selected["value"]))
    timed_input = immediate["input"].copy()
    after = timed_input.pop("after")
    timed_input.update(blockId="first-block", points=[{"frameOffset": offset, "value": after}])
    block = {"id": "first-block", "frameCount": 512}
    timed = {**immediate, "operation": "automate-typed-plugin-parameter", "input": timed_input}
    assert check_draft_tool_parameter_proposal(catalog, immediate) == "checked"
    assert check_draft_tool_parameter_proposal(catalog, timed, block) == "denied"
    # A control catalog with the grant isolates the capability check from payload validation.
    granted = {**catalog, "parameters": [{**initial, "access": {**initial["access"], "automate": True}}]}
    assert check_draft_tool_parameter_proposal(granted, timed, block) == "checked"
    print("AU capability check: immediate gain checked; the same gain at frame 375 denied by the common catalog.")


def save_and_reopen_gain(catalog, applied_value):
    initial, = catalog["parameters"]
    original = build_au_gain_project(initial["id"])
    assert read_au_opening_gain(original, catalog) == {"id": initial["id"], "value": 100}
    updated = replace_ostfp_device_automation_point(original.original.copy_bytes(), original.original.identify(), LIMITS,
                                                    LANE, 0, applied_value / 100)
    with TemporaryDirectory(prefix="ostf-au-mixer-") as directory:
        path = Path(directory) / "au-mixer-opening-gain.ostfp"
        path.write_bytes(updated.copy_bytes())
        reopened = inspect_edition_ostfp(path.read_bytes(), LIMITS)
    assert reopened.member_paths == original.member_paths
    for name in reopened.member_paths:
        if name not in {PRODUCTION, "manifest.json"}:
            assert reopened.read_member(name).copy_bytes() == original.read_member(name).copy_bytes()
    assert reopened.inspect_production_device_chain(CHANNEL)[0].state_bytes is None
    for wrong in ({**catalog, "plugin": {**PLUGIN, "pluginId": "aumx/other/appl"}},
                  {**catalog, "parameters": [{**initial, "id": "wrong-scope:0:0"}]}):
        try:
            read_au_opening_gain(reopened, wrong)
        except ValueError:
            pass
        else:
            raise AssertionError("Saved gain was offered to a mismatched product or scope")
    return read_au_opening_gain(reopened, catalog)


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
            check_au_gain_access(catalog)
            original_audio = mixer.check_audio(1)
            request = make_typed_request(catalog, 25)
            assert client.preview_change("mixer", request) == {"status": "checked"}
            assert client.read_catalog("mixer")["parameters"][0]["value"] == 100
            receipt = {"status": "applied", "revision": 2, "value": 25}
            assert client.apply_change("mixer", request, request_id="volume") == receipt
            assert client.read_change_receipt("mixer", "volume") == receipt
            persisted = save_and_reopen_gain(catalog, receipt["value"])
            assert persisted == {"id": catalog["parameters"][0]["id"], "value": 25}
            edited = client.read_catalog("mixer")["parameters"][0]
            assert edited["value"] == 25
            edited_audio = mixer.check_audio(0.25)
            reopened = mixer.reopen()
            assert reopened["status"] in {"restored", "state-mismatch"} and reopened["fresh"] == 1, reopened
            if reopened["status"] == "restored":
                assert reopened["value"] == 0.25, reopened
            else:
                assert reopened["value"] != 0.25, reopened
            assert mixer.replay_volume(persisted) == {"status": "replayed", "value": 0.25}
            assert client.read_catalog("mixer")["parameters"][0]["value"] == 25
            assert mixer.check_audio(0.25) == edited_audio
            undo = {"status": "applied", "revision": 3, "value": 100}
            assert client.undo_change("mixer", request_id="undo-volume", expected_revision=2) == undo
            assert client.read_change_receipt("mixer", "undo-volume") == undo
            assert client.read_catalog("mixer")["parameters"][0]["value"] == 100
            assert mixer.check_audio(1) == original_audio
            mixer.probe_timed_gain(catalog)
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
    print(f"Offline mono Float32 at 48 kHz: {original_audio} -> {edited_audio}; OSTFP replay and Undo matched.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_au_mixer.py AU_MIXER_PROBE | --package-only")
    if sys.argv[1] == "--package-only":
        catalog = {"plugin": PLUGIN, "parameters": [{"id": "2:0:0", "type": "number", "unit": "percent",
                                                    "minimum": 0, "maximum": 100, "access": {"write": True}}]}
        assert save_and_reopen_gain(catalog, 25) == {"id": "2:0:0", "value": 25}
        print("AU OSTFP opening gain: saved at Source Tick 0 and reopened with the same target identity.")
        assert reopen_timed_gain(catalog) == (375, {"id": "2:0:0", "value": 25})
        print("AU OSTFP timed gain: Source Tick 16 maps to frame 375 at 48 kHz.")
    else:
        check(Path(sys.argv[1]).resolve(strict=True))
