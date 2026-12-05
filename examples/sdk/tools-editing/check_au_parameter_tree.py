"""Verify the common immediate edit path on a registered AUv3 parameter tree."""

from base64 import b64decode, b64encode
from contextlib import contextmanager
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from au_mixer_project import build_au_project, gain_lane, read_au_gain_point
from block_automation_host import AUTOMATION, TARGET, OfflineStepOffer
from check_native_parameter import make_typed_request
from native_plugin_state_package import LIMITS, PRODUCTION, DeviceBinding, NativeState, build_package, read_bound_states
from ostf_sdk import (
    encode_draft_tool_proposal_request, inspect_edition_ostfp, parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request,
    read_core_source_frame_positions, replace_ostfp_device_automation_point, replace_ostfp_plugin_state,
)
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


LEAD = "9007199254740993"
OTHER = "1"
SOURCE_PCM = (0.5, -0.25, 0.125, -0.5)
PLUGIN = {"format": "au", "pluginId": "aufx/osgp/OSTF"}
BINDINGS = {key: DeviceBinding(f"{key}-channel", f"{key}-effect") for key in ("mix", "copy")}


class AudioUnitParameterTree:
    format = PLUGIN["format"]
    plugin_id = PLUGIN["pluginId"]
    parameter_id = LEAD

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

    def capture_state(self):
        reply = self._send("capture-state")
        assert reply["status"] == "captured", reply
        return b64decode(reply["data"], validate=True)

    def restore_state(self, state):
        reply = self._send("restore-state", b64encode(state).decode("ascii"))
        return reply == {"status": "state-submitted"}


@contextmanager
def running_instances(probe):
    with subprocess.Popen([str(probe)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8") as process:
        try:
            instances = {key: AudioUnitParameterTree(process, key) for key in ("mix", "copy")}
            assert instances["mix"]._read()["status"] == "ready"
            yield instances
            process.stdin.write("quit\n")
            process.stdin.flush()
            assert process.wait(timeout=5) == 0
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()


def check(probe):
    def capture(instance):
        return NativeState(instance.format, instance.plugin_id, instance.capture_state())

    with running_instances(probe) as instances:
        original_states = {key: capture(instance) for key, instance in instances.items()}
        session = ReferencePluginSession("tree-test", instances, lambda _: True, lambda *_: True)
        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
        try:
            exercise(client, lambda instance_id: instances[instance_id].render())
        finally:
            client.close()
        # The second parameter distinguishes the saved document state from the opening-gain-only replay.
        assert instances["mix"].compare_and_set(1, OTHER, 50, 37.5) == {"status": "applied", "value": 37.5}
        states = {key: capture(instance) for key, instance in instances.items()}
        assert states["mix"].data != states["copy"].data
    reopened = reopen_native_states(original_states, states["mix"], verify_typescript=True)
    assert reopened == states
    with running_instances(probe) as fresh:
        verify_native_restore(fresh, reopened)
    with running_instances(probe) as fresh:
        check_timed_render(fresh)
    print("AUv3 grouped parameters: Node.js proposal preserved the full 64-bit address and instance through Apply and Undo.")
    print(f"AUv3 offline 48 kHz mono PCM: {[sample * .75 for sample in SOURCE_PCM]} -> "
          f"{[sample * .25 for sample in SOURCE_PCM]}; Undo restored the baseline, and the second instance stayed at 75%.")
    print("AUv3 OSTFP: reopened both device opening points and replayed the saved 25% gain on mix only.")
    print("AUv3 native state: Python and TypeScript produced identical updated OSTFP bytes; "
          "fresh process recalled both mix parameters and PCM.")


def read_timed_points(catalog):
    binding = BINDINGS["mix"]
    lane = "mix-timed-gain"
    points = [{"atTick": 0, "value": 0.75}, {"atTick": 8, "value": 0.25}, {"atTick": 16, "value": 0.5},
              {"atTick": 22, "value": 0.875}, {"atTick": 43, "value": 0.125}]
    authored = build_au_project("auv3-timed-gain", "AUv3 timed gain", PLUGIN, (binding,),
                                [gain_lane(lane, binding.device_id, LEAD, points)])
    project = inspect_edition_ostfp(authored.original.copy_bytes(), LIMITS)
    score = project.read_member(project.score_path).copy_bytes()
    frames = read_core_source_frame_positions(score, [8, 16, 22, 43], 48_000, 1_000_000, 100)
    assert [(frame.numerator, frame.denominator, frame.sample_frame) for frame in frames] == [
        ("375", "2", 188), ("375", "1", 375), ("4125", "8", 516), ("16125", "16", 1008),
    ]
    values = [read_au_gain_point(project, catalog, frame.source_tick, binding=binding, lane_id=lane, plugin=PLUGIN)
              for frame in frames]
    assert all(point["id"] == LEAD for point in values)
    return [{"frameOffset": frame.sample_frame, "value": point["value"]}
            for frame, point in zip(frames, values, strict=True)]


def check_timed_render(instances):
    target = instances["mix"]
    session = ReferencePluginSession("auv3-render", instances, lambda _: True, lambda *_: True)
    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
    try:
        points = read_timed_points(client.read_catalog("mix"))
        exercise_timed_offer(client, target, points[:2], points[2:])
    finally:
        client.close()
    baseline = [sample * 0.75 for sample in SOURCE_PCM]
    assert target.render() == [sample * 0.125 for sample in SOURCE_PCM]
    assert instances["copy"].render() == baseline
    print("AUv3 consecutive Node.js proposals: frames 188, 375, 516 and 1008; 1024 samples and gain readback matched.")


def exercise_timed_offer(client, target, points, following):
    assert target._send("render-steps", f"{LEAD} 2 0 25 512 50") == {"status": "invalid-step"}
    revoked = False
    rendered_steps = []

    def render_steps(parameter_id, steps):
        rendered_steps.append((parameter_id, steps))
        arguments = " ".join(f"{offset} {value}" for offset, value in steps)
        return target._send("render-steps", f"{parameter_id} {len(steps)} {arguments}")

    block = {"id": "auv3-offline-0", "frameCount": 512}
    offer = OfflineStepOffer(block, lambda: client.read_catalog("mix"), lambda key: not revoked and key == LEAD,
                             render_steps, max_points=2)
    catalog = offer.catalog()
    assert parse_draft_tool_parameter_catalog(json.dumps(catalog).encode()) == catalog
    assert {item["id"]: item["access"]["automate"] for item in catalog["parameters"]} == {LEAD: True, OTHER: False}
    assert not any(item["access"]["automate"] for item in client.read_catalog("copy")["parameters"])
    fields = {key: catalog[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
    fields.update(blockId=block["id"], parameterId=LEAD, before=75, unit="percent", points=points)
    capabilities = {"revisions": [1], "operations": [
        {"operation": AUTOMATION, "target": TARGET, "requiredHostFeatures": ["offline-step-render"]},
    ]}

    def proposal(**changes):
        return encode_draft_tool_proposal_request(capabilities, capabilities, TARGET, {"offline-step-render"},
                                                  AUTOMATION, json.dumps({**fields, **changes}).encode())

    def node_request(current_catalog, current_block, current_points):
        return subprocess.run(
            ["node", str(Path(__file__).with_name("au-parameter-tree-request.mjs")), "--timed"],
            input=json.dumps({"catalog": current_catalog, "capabilities": capabilities, "block": current_block,
                              "points": current_points}).encode(), stdout=subprocess.PIPE, check=True, timeout=15,
        ).stdout

    request = node_request(catalog, block, points)
    assert parse_draft_tool_proposal_request(request) == parse_draft_tool_proposal_request(proposal())
    assert offer.submit(proposal(blockId="old")) == {"status": "stale-block"}
    assert offer.submit(proposal(parameterId=OTHER, before=50)) == {"status": "denied"}
    assert offer.submit(proposal(points=[{"frameOffset": 512, "value": 25}])) == {"status": "invalid-point"}
    assert offer.submit(proposal(points=list(reversed(points)))) == {"status": "invalid-point"}
    assert offer.submit(proposal(points=[points[0], points[0]])) == {"status": "invalid-point"}
    assert offer.submit(proposal(points=[{"frameOffset": 0, "value": 75}, *points])) == {"status": "unsupported"}
    assert offer.submit(request) == {"status": "checked"}
    assert offer.submit(request, confirm=lambda: False) == {"status": "confirmation-declined"}

    def revoke():
        nonlocal revoked
        revoked = True
        return True

    assert offer.submit(request, confirm=revoke) == {"status": "denied"}
    revoked = False
    assert rendered_steps == []
    reply = offer.submit(request, confirm=lambda: True)
    first, second = [point["frameOffset"] for point in points]
    gains = [0.75] * first + [0.25] * (second - first) + [0.5] * (512 - second)
    expected = [sample * gain for sample, gain in zip(SOURCE_PCM * 128, gains, strict=True)]
    assert reply == {"status": "rendered", "samples": expected}
    assert offer.submit(request, confirm=lambda: True) == {"status": "stale-block"}
    assert rendered_steps == [(LEAD, [(188, 25), (375, 50)])]

    second_block = {"id": "auv3-offline-512", "frameCount": 512}
    next_offer = OfflineStepOffer(second_block, lambda: client.read_catalog("mix"), lambda key: key == LEAD,
                                  render_steps, max_points=2)
    next_catalog = next_offer.catalog()
    lead, = [row for row in next_catalog["parameters"] if row["id"] == LEAD]
    assert lead["value"] == 50, lead
    next_points = [{**point, "frameOffset": point["frameOffset"] - block["frameCount"]} for point in following]
    assert next_offer.submit(proposal(blockId=second_block["id"], points=next_points)) == {"status": "stale"}
    second_request = node_request(next_catalog, second_block, next_points)
    assert parse_draft_tool_proposal_request(second_request) == parse_draft_tool_proposal_request(
        proposal(blockId=second_block["id"], before=50, points=next_points))
    second_reply = next_offer.submit(second_request, confirm=lambda: True)
    second_gains = [0.5] * 4 + [0.875] * 492 + [0.125] * 16
    second_expected = [sample * gain for sample, gain in zip(SOURCE_PCM * 128, second_gains, strict=True)]
    assert second_reply == {"status": "rendered", "samples": second_expected}
    assert rendered_steps == [(LEAD, [(188, 25), (375, 50)]), (LEAD, [(4, 87.5), (496, 12.5)])]
    final, = [row for row in client.read_catalog("mix")["parameters"] if row["id"] == LEAD]
    assert final["value"] == 12.5, final


def reopen_native_states(states, replacement, *, verify_typescript=False):
    archive = build_package(tuple(states[key] for key in BINDINGS), bindings=tuple(BINDINGS.values()))
    original = inspect_edition_ostfp(archive, LIMITS)
    binding = BINDINGS["mix"]
    updated = replace_ostfp_plugin_state(archive, original.original.identify(), LIMITS, binding.channel_id,
                                         binding.device_id, replacement.format, replacement.plugin_id, replacement.data)
    with TemporaryDirectory(prefix="ostf-auv3-state-") as directory:
        directory = Path(directory)
        path = directory / "auv3-document-state.ostfp"
        path.write_bytes(updated.copy_bytes())
        reopened = read_bound_states(path.read_bytes(), BINDINGS)
        if verify_typescript:
            base, state, result = (directory / name for name in ("base.ostfp", "replacement.bin", "typescript.ostfp"))
            base.write_bytes(archive)
            state.write_bytes(replacement.data)
            subprocess.run(["node", str(Path(__file__).with_name("read-native-state-package.mjs")), str(base),
                            "--replace-binding", json.dumps([binding.channel_id, binding.device_id, replacement.format]),
                            str(state), str(result)], stdout=subprocess.PIPE, check=True, timeout=15)
            assert result.read_bytes() == path.read_bytes()
        updated_project = inspect_edition_ostfp(path.read_bytes(), LIMITS)
    assert reopened == {**states, "mix": replacement}, "Only the selected state may change"
    changed_members = {PRODUCTION, "manifest.json", f"assets/{binding.device_id}-state.bin"}
    assert updated_project.member_paths == original.member_paths
    for name in original.member_paths:
        if name not in changed_members:
            assert original.read_member(name).copy_bytes() == updated_project.read_member(name).copy_bytes()
    return reopened


def verify_native_restore(instances, states):
    def values(instance):
        return {entry["id"]: entry["value"] for entry in instance.snapshot()["parameters"]}

    baseline = {LEAD: 75, OTHER: 50}
    for instance in instances.values():
        assert values(instance) == baseline
        assert instance.render() == [sample * 0.75 for sample in SOURCE_PCM]
    target = instances["mix"]
    state = states["mix"]
    assert (state.format, state.plugin_id) == (target.format, target.plugin_id)
    assert target.restore_state(state.data)
    observed = values(instances["mix"])
    pcm = instances["mix"].render()
    assert (observed, pcm) == ({LEAD: 25, OTHER: 37.5}, [sample * 0.25 for sample in SOURCE_PCM]), (observed, pcm)
    assert values(instances["copy"]) == baseline
    assert instances["copy"].render() == [sample * 0.75 for sample in SOURCE_PCM]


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
    catalogs = {key: read_catalog(key)[0] for key in BINDINGS}
    opening = roundtrip_opening_gains(catalogs, receipt["value"])
    parameter, = [row for row in catalogs["mix"]["parameters"] if row["id"] == opening["mix"]["id"]]
    restore = make_typed_request({**catalogs["mix"], "parameters": [parameter]}, opening["mix"]["value"])
    assert client.apply_change("mix", restore, request_id="replay-opening-gain") == {
        "status": "applied", "revision": 4, "value": 25,
    }
    assert read_catalog("copy")[1][opening["copy"]["id"]] == opening["copy"]["value"]
    check_audio([sample * 0.25 for sample in SOURCE_PCM])


def roundtrip_opening_gains(catalogs, applied_value):
    def read_points(project):
        points = {}
        for key, binding in BINDINGS.items():
            catalog = catalogs[key]
            if catalog["instanceId"] != key:
                raise ValueError("The live instance does not match the fixture's device binding")
            points[key] = read_au_gain_point(project, catalog, 0, binding=binding,
                                            lane_id=f"{key}-opening-gain", plugin=PLUGIN)
        return points

    automation = [gain_lane(f"{key}-opening-gain", binding.device_id, LEAD, [{"atTick": 0, "value": 0.75}])
                  for key, binding in BINDINGS.items()]
    original = build_au_project("auv3-opening-gains", "AUv3 opening gains", PLUGIN, BINDINGS.values(), automation)
    assert read_points(original) == {key: {"id": LEAD, "value": 75} for key in BINDINGS}
    updated = replace_ostfp_device_automation_point(original.original.copy_bytes(), original.original.identify(),
                                                    LIMITS, "mix-opening-gain", 0, applied_value / 100)
    with TemporaryDirectory(prefix="ostf-auv3-") as directory:
        path = Path(directory) / "auv3-opening-gains.ostfp"
        path.write_bytes(updated.copy_bytes())
        reopened = inspect_edition_ostfp(path.read_bytes(), LIMITS)
    assert reopened.member_paths == original.member_paths
    for name in reopened.member_paths:
        if name not in {PRODUCTION, "manifest.json"}:
            assert reopened.read_member(name).copy_bytes() == original.read_member(name).copy_bytes()
    points = read_points(reopened)
    assert points == {"mix": {"id": LEAD, "value": applied_value}, "copy": {"id": LEAD, "value": 75}}
    return points


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_au_parameter_tree.py AU_PARAMETER_TREE_PROBE | --package-only")
    if sys.argv[1] == "--package-only":
        gain = {"id": LEAD, "type": "number", "unit": "percent", "minimum": 0, "maximum": 100,
                "access": {"write": True}}
        catalogs = {key: {"instanceId": key, "plugin": PLUGIN, "parameters": [gain]} for key in BINDINGS}
        roundtrip_opening_gains(catalogs, 25)
        try:
            roundtrip_opening_gains({key: catalogs[other] for key, other in (("mix", "copy"), ("copy", "mix"))}, 25)
        except ValueError as error:
            assert str(error) == "The live instance does not match the fixture's device binding"
        else:
            raise AssertionError("The fixture accepted swapped AUv3 instance bindings")
        states = {key: NativeState(PLUGIN["format"], PLUGIN["pluginId"], key.encode()) for key in BINDINGS}
        reopen_native_states(states, NativeState(PLUGIN["format"], PLUGIN["pluginId"], b"updated-mix-state"),
                             verify_typescript=True)
        assert read_timed_points(catalogs["mix"]) == [
            {"frameOffset": 188, "value": 25}, {"frameOffset": 375, "value": 50},
            {"frameOffset": 516, "value": 87.5}, {"frameOffset": 1008, "value": 12.5},
        ]
        print("AUv3 OSTFP: both device points survived reopen, and swapped live bindings were rejected.")
    else:
        check(Path(sys.argv[1]).resolve(strict=True))
