"""Verify the common immediate edit path on a registered AUv3 parameter tree."""

from base64 import b64decode, b64encode
from contextlib import contextmanager
from dataclasses import dataclass
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from au_mixer_project import build_au_project, gain_lane, read_au_gain_point
from block_automation_host import AUTOMATION, LINEAR_RAMP, TARGET, OfflineStepOffer
from check_parameter_pipe import check_manual_during_approval, run_connection, run_external
from check_native_switch import replay as replay_discrete_parameter
from check_saved_discrete_parameter import check_saved_edit as check_saved_discrete_edit
from immediate_parameter_replay import make_typed_request, replay_immediate_gain
from native_plugin_state_package import LIMITS, PRODUCTION, TEMPLATE, DeviceBinding, NativeState, build_package, read_bound_states
from ostf_sdk import (
    encode_draft_tool_proposal_request, inspect_edition_ostfp, parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request,
    read_core_source_frame_positions, replace_ostfp_device_automation_point, replace_ostfp_plugin_state,
)
from parameter_pipe import dispatch_parameter_frame, serve_parameter_pipe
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

    def render_pcm(self):
        return [self.render()]

    def capture_state(self):
        reply = self._send("capture-state")
        assert reply["status"] == "captured", reply
        return b64decode(reply["data"], validate=True)

    def restore_state(self, state):
        reply = self._send("restore-state", b64encode(state).decode("ascii"))
        return reply == {"status": "state-submitted"}


@contextmanager
def running_instances(probe, *, adapter=AudioUnitParameterTree, sidechain=False, sample_rate=48_000):
    if sample_rate not in (44_100, 48_000) or (sample_rate != 48_000 and not sidechain):
        raise ValueError("The requested sample rate is outside the AU fixture's supported layouts.")
    command = [str(probe), *(("--sidechain",) if sidechain else ())]
    if sample_rate != 48_000:
        command.extend(("--rate", str(sample_rate)))
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8") as process:
        try:
            instances = {key: adapter(process, key) for key in ("mix", "copy")}
            assert instances["mix"]._read()["status"] == "ready"
            yield instances
            process.stdin.write("quit\n")
            process.stdin.flush()
            assert process.wait(timeout=5) == 0
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()


def check_pipe(instances):
    session = ReferencePluginSession("tree-pipe-test", instances, lambda _: True, lambda *_: True)
    baseline = [sample * 0.75 for sample in SOURCE_PCM]
    lowered = [sample * 0.25 for sample in SOURCE_PCM]

    def review(action, instance_id):
        for key, instance in instances.items():
            expected = lowered if key == instance_id and action == "undo" else baseline
            assert instance.render() == expected, (action, instance_id, key)

    approvals = []
    run_connection(session, "common", approvals, parameter_id=LEAD, review=review)
    assert approvals == [(action, key) for key in instances for action in ("apply", "undo")]
    for key, instance in instances.items():
        catalog = session.catalog(key)
        assert catalog["projectRevision"] == 5
        assert {row["id"]: row["value"] for row in catalog["parameters"]} == {LEAD: 75, OTHER: 50}
        assert instance.render() == baseline
    check_manual_during_approval(session, instances, LEAD)
    assert instances["mix"].render() == [sample * 0.125 for sample in SOURCE_PCM]
    assert instances["copy"].render() == baseline


def check_discrete_parameters(probe):
    """Exercise the common host with discrete mappings of a live AUv3 gain."""
    def rendered(percent):
        return [sample * percent / 100 for sample in SOURCE_PCM]

    for choice in (False, True):
        initial = 50 if choice else 100
        with running_instances(probe) as instances:
            target, peer = instances["mix"], instances["copy"]
            assert target.compare_and_set(1, LEAD, 75, initial) == {"status": "applied", "value": initial}
            peer_state = peer.capture_state()

            def observe(percent):
                assert target.render() == rendered(percent)
                assert peer.render() == rendered(75) and peer.capture_state() == peer_state

            changed, edited = replay_discrete_parameter(target, choice=choice, choice_unity=50, observe=observe)
            observe(0 if choice else initial)
        with running_instances(probe) as reopened:
            target, peer = reopened["mix"], reopened["copy"]
            assert target.restore_state(changed)
            values = {row["id"]: row["value"] for row in target.snapshot()["parameters"]}
            assert values == {LEAD: edited, OTHER: 50}
            assert target.render() == rendered(edited) and peer.render() == rendered(75)
        print(f"AUv3 {'choice' if choice else 'switch'} adapter: shared pipe edit, receipt, Undo, "
              "fresh restore and peer isolation passed.")


def check_saved_discrete_parameters(probe):
    @contextmanager
    def native_pair():
        with running_instances(probe) as instances:
            yield instances["mix"], instances["copy"]

    for choice in (False, True):
        initial = 50 if choice else 100
        with TemporaryDirectory(prefix="ostf-auv3-discrete-") as directory, native_pair() as (lead, peer):
            for native in (lead, peer):
                assert native.compare_and_set(1, LEAD, 75, initial) == {"status": "applied", "value": initial}
            check_saved_discrete_edit(lead, peer, native_pair, Path(directory), choice=choice, choice_unity=50)
        print(f"AUv3 {'choice' if choice else 'switch'} adapter: saved OSTFP, fresh reopen, "
              "exact Undo and competing-save recovery passed.")


def serve_read_only_pipe(instances):
    session = ReferencePluginSession("tree-read-only-test", instances, lambda _: True, lambda *_: True)
    baseline = [sample * 0.75 for sample in SOURCE_PCM]
    lowered = [sample * 0.25 for sample in SOURCE_PCM]
    approvals = []

    def confirm(action, instance_id, _request):
        approvals.append((action, instance_id))
        assert instances["copy"].render() == baseline
        assert instances["mix"].render() == (lowered if action == "undo" else baseline)
        return True

    client = ReferenceParameterClient(session, lambda _: True,
                                      lambda instance_id, access, _: instance_id == "mix" or access == "read",
                                      confirm)
    serve_parameter_pipe(client, sys.stdin.buffer, sys.stdout.buffer)
    assert approvals == [("apply", "mix"), ("undo", "mix")]
    for instance_id, instance in instances.items():
        catalog = session.catalog(instance_id)
        assert catalog["projectRevision"] == 3
        assert {row["id"]: row["value"] for row in catalog["parameters"]} == {LEAD: 75, OTHER: 50}
        assert instance.render() == baseline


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
        check_pipe(fresh)
    print("Shared immediate gain replay passed over local JSON pipes with native AUv3; both PCM streams matched.")
    run_external([sys.executable, str(Path(__file__).resolve()), "--serve-native-read-only-fixture", str(probe)],
                 {instance: LEAD for instance in BINDINGS}, 30, read_only_instance="copy")
    with running_instances(probe) as fresh:
        check_timed_render(fresh)
    with running_instances(probe) as fresh:
        check_timed_render(fresh, boundary=True)
    for tempo_tick in (None, 512, 510):
        with running_instances(probe) as fresh:
            check_native_ramp(fresh, tempo_tick=tempo_tick)
    with running_instances(probe) as fresh:
        check_native_ramp_reservation(fresh)
    print("AUv3 grouped parameters: Node.js proposal preserved the full 64-bit address and instance through Apply and Undo.")
    print(f"AUv3 offline 48 kHz mono PCM: {[sample * .75 for sample in SOURCE_PCM]} -> "
          f"{[sample * .25 for sample in SOURCE_PCM]}; Undo restored the baseline, and the second instance stayed at 75%.")
    print("AUv3 OSTFP: reopened both device opening points and replayed the saved 25% gain on mix only.")
    print("AUv3 native state: Python and TypeScript produced identical updated OSTFP bytes; "
          "fresh process recalled both mix parameters and PCM.")


def score_with_fixture_clock(tempo_changes, *, ppq=24_000):
    with ZipFile(TEMPLATE) as bundle:
        manifest = json.loads(bundle.read("manifest.json"))
        score = json.loads(bundle.read(manifest["score"]["path"]))
    score["ppq"] = ppq
    score["timeline"]["tempoChanges"] = tempo_changes
    return json.dumps(score).encode()


def build_timed_project(*, boundary=False, collision=False):
    binding = BINDINGS["mix"]
    lane = "mix-timed-gain"
    ticks = [256, 511, 512, 1024] if boundary else [8, 16, 22, 43]
    points = [{"atTick": tick, "value": value}
              for tick, value in zip([0, *ticks], [0.75, 0.25, 0.5, 0.875, 0.125], strict=True)]
    score_override = None
    if boundary:
        # A separate fixture has one frame per tick before the boundary and half a frame after it.
        score_override = score_with_fixture_clock([{"at": 0, "bpm": 120}, {"at": 512, "bpm": 240}])
        if collision:
            points.insert(-1, {"atTick": 513, "value": 0.625})
    return build_au_project("auv3-timed-gain", "AUv3 timed gain", PLUGIN, (binding,),
                            [gain_lane(lane, binding.device_id, LEAD, points)], score_override=score_override)


def read_timed_points(catalog, *, boundary=False, collision=False, archive=None):
    binding = BINDINGS["mix"]
    lane_id = "mix-timed-gain"
    if archive is None:
        archive = build_timed_project(boundary=boundary, collision=collision).original.copy_bytes()
    project = inspect_edition_ostfp(archive, LIMITS)
    score = project.read_member(project.score_path).copy_bytes()
    production = json.loads(project.read_member(PRODUCTION).copy_bytes())
    lane, = [lane for lane in production["automation"] if lane["id"] == lane_id]
    ticks = [point["atTick"] for point in lane["points"]]
    if lane["interpolation"] != "step" or ticks[0] != 0:
        raise ValueError("Expected a step lane with an opening point")
    frames = read_core_source_frame_positions(score, ticks, 48_000, 1_000_000, 100)
    for previous, frame in zip(frames, frames[1:]):
        if previous.sample_frame >= frame.sample_frame:
            raise ValueError(f"Source Ticks {previous.source_tick} and {frame.source_tick} collide at frame {frame.sample_frame}")
    points = []
    for frame in frames[1:]:
        stored = read_au_gain_point(project, catalog, frame.source_tick, binding=binding, lane_id=lane_id, plugin=PLUGIN)
        assert stored["id"] == LEAD
        points.append({"frameOffset": frame.sample_frame, "value": stored["value"]})
    return points


def check_rounded_collision(catalog):
    try:
        read_timed_points(catalog, boundary=True, collision=True)
    except ValueError as error:
        assert str(error) == "Source Ticks 512 and 513 collide at frame 512"
    else:
        raise AssertionError("Rounded events were accepted at the same sample")


def check_timed_render(instances, *, boundary=False, archive=None):
    target = instances["mix"]
    session = ReferencePluginSession("auv3-render", instances, lambda _: True, lambda *_: True)
    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
    try:
        catalog = client.read_catalog("mix")
        if boundary:
            check_rounded_collision(catalog)
        points = read_timed_points(catalog, boundary=boundary, archive=archive)
        first = [point for point in points if point["frameOffset"] < 512]
        following = [point for point in points if 512 <= point["frameOffset"] < 1024]
        assert len(first) == len(following) == 2
        measured = exercise_timed_offer(client, target, first, following)
    finally:
        client.close()
    baseline = [sample * 0.75 for sample in SOURCE_PCM]
    assert target.render() == [sample * 0.125 for sample in SOURCE_PCM]
    assert instances["copy"].render() == baseline
    positions = ", ".join(str(point["frameOffset"]) for point in points)
    print(f"AUv3 consecutive Node.js proposals: frames {positions}; 1024 samples and gain readback matched.")
    if boundary:
        print("AUv3 OSTFP rejected the rounded frame 512 collision before scheduling.")
    return measured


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
    expected = expected_pcm(0.75, points)
    assert reply == {"status": "rendered", "samples": expected}
    assert offer.submit(request, confirm=lambda: True) == {"status": "stale-block"}
    assert rendered_steps == [(LEAD, [(point["frameOffset"], point["value"]) for point in points])]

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
    second_expected = expected_pcm(0.5, next_points)
    assert second_reply == {"status": "rendered", "samples": second_expected}
    assert len(rendered_steps) == 2
    assert rendered_steps[-1] == (LEAD, [(point["frameOffset"], point["value"]) for point in next_points])
    final, = [row for row in client.read_catalog("mix")["parameters"] if row["id"] == LEAD]
    assert final["value"] == 12.5, final
    return {"samples": reply["samples"] + second_reply["samples"], "readback": [lead["value"], final["value"]]}


def expected_pcm(gain, points):
    first, second = [point["frameOffset"] for point in points]
    gains = [gain] * first + [points[0]["value"] / 100] * (second - first) + [points[1]["value"] / 100] * (512 - second)
    return [sample * gain for sample, gain in zip(SOURCE_PCM * 128, gains, strict=True)]


def build_linear_ramp_project(*, tempo_tick=None, fractional=False):
    binding = BINDINGS["mix"]
    tempo_changes = [{"at": 0, "bpm": 120}]
    if tempo_tick is not None:
        tempo_changes.append({"at": tempo_tick, "bpm": 240})
    start_tick = 509 if fractional else (tempo_tick or 512) - 4
    points = [{"atTick": 0, "value": 0.75}, {"atTick": start_tick, "value": 0.75}, {"atTick": start_tick + 8, "value": 0.25}]
    return build_au_project("auv3-linear-gain", "AUv3 linear gain", PLUGIN, (binding,),
                            [gain_lane("mix-ramp", binding.device_id, LEAD, points, interpolation="linear")],
                            score_override=score_with_fixture_clock(tempo_changes, ppq=48_000 if fractional else 24_000))


@dataclass(frozen=True)
class SavedGainRamp:
    offset: int
    duration: int
    before: float
    after: float


def read_linear_ramps(project, catalog):
    lane_id = "mix-ramp"
    production = json.loads(project.read_member(PRODUCTION).copy_bytes())
    lane, = [row for row in production["automation"] if row["id"] == lane_id]
    opening, start, end = [point["atTick"] for point in lane["points"]]
    if lane["interpolation"] != "linear" or opening != 0:
        raise ValueError("Expected a linear gain segment with an opening point")
    score = project.read_member(project.score_path).copy_bytes()
    tempos = json.loads(score)["timeline"]["tempoChanges"]
    cuts = [start, *(point["at"] for point in tempos if start < point["at"] < end), end]
    frames = read_core_source_frame_positions(score, cuts, 48_000, 1_000_000, 100)
    if any(frame.denominator != "1" for frame in frames):
        raise ValueError("This AU ramp requires integer sample endpoints")
    if not 0 <= frames[0].sample_frame < 512 <= frames[-1].sample_frame < 1024:
        raise ValueError("This AU ramp fixture requires a segment across two render blocks")
    for tick in (opening, start, end):
        point = read_au_gain_point(project, catalog, tick, binding=BINDINGS["mix"], lane_id=lane_id, plugin=PLUGIN)
        assert point["id"] == LEAD

    def value_at(tick):
        value, = [value for value in project.inspect_production_automation(tick) if value.lane_id == lane_id]
        return value.value

    assert value_at(opening) == value_at(start)
    ramps = []
    expected_span = []
    for left, right in zip(frames, frames[1:]):
        length = right.sample_frame - left.sample_frame
        if length <= 0:
            raise ValueError("Saved ramp endpoints collapse to one frame")
        ticks_per_sample = Fraction(right.source_tick - left.source_tick, length)
        if ticks_per_sample.denominator != 1:
            raise ValueError("This AU fixture checks PCM at exact source Ticks")
        ramps.append(SavedGainRamp(left.sample_frame, length, value_at(left.source_tick) * 100,
                                   value_at(right.source_tick) * 100))
        expected_span.extend(value_at(left.source_tick + index * ticks_per_sample.numerator) for index in range(length))
    if any(sum(block <= ramp.offset < block + 512 for ramp in ramps) > 2 for block in (0, 512)):
        raise ValueError("This AU fixture can start at most two ramps per block")
    expected_span.append(value_at(end))
    return ramps, expected_span


def check_linear_ramp_package(catalog, *, tempo_tick=None):
    ramps, span = read_linear_ramps(build_linear_ramp_project(tempo_tick=tempo_tick), catalog)
    if tempo_tick is not None:
        assert ramps == [SavedGainRamp(tempo_tick - 4, 4, 75, 50), SavedGainRamp(tempo_tick, 2, 50, 25)]
        assert span == [0.75, 0.6875, 0.625, 0.5625, 0.5, 0.375, 0.25]
    else:
        assert ramps == [SavedGainRamp(508, 8, 75, 25)]
        assert span == [0.75, 0.6875, 0.625, 0.5625, 0.5, 0.4375, 0.375, 0.3125, 0.25]
    try:
        read_linear_ramps(build_linear_ramp_project(fractional=True), catalog)
    except ValueError as error:
        assert str(error) == "This AU ramp requires integer sample endpoints"
    else:
        raise AssertionError("Fractional frame endpoints were accepted")
    return ramps, span


def check_native_ramp(instances, *, tempo_tick=None):
    target = instances["mix"]
    native_parameters = [{**row, "access": {"write": row["writable"]}}
                         for row in target.snapshot()["parameters"]]
    ramps, span = check_linear_ramp_package({"plugin": PLUGIN, "parameters": native_parameters}, tempo_tick=tempo_tick)
    initial, final = ramps[0], ramps[-1]
    assert next(row["value"] for row in native_parameters if row["id"] == LEAD) == initial.before
    assert target._send("render-ramps", f"{LEAD} 2 0 4 25 512 8 50") == {"status": "invalid-ramp"}
    assert target._send("render-ramps", f"{LEAD} 2 0 4 25 3 8 50") == {"status": "invalid-ramp"}
    source = SOURCE_PCM * 128
    timeline = [initial.before / 100] * initial.offset + span + [final.after / 100] * (1024 - initial.offset - len(span))
    for block_start in (0, 512):
        starts = [ramp for ramp in ramps if block_start <= ramp.offset < block_start + 512]
        if not starts:
            reply = target._send("render-block")
        else:
            reply = render_negotiated_ramps(instances, block_start, starts)
        gains = timeline[block_start:block_start + 512]
        assert reply == {"status": "rendered", "samples": [sample * gain for sample, gain in zip(source, gains, strict=True)]}
        lead, = [row for row in target.snapshot()["parameters"] if row["id"] == LEAD]
        assert lead["value"] == gains[-1] * 100, lead
    assert instances["copy"].render() == [sample * 0.75 for sample in SOURCE_PCM]
    end = final.offset + final.duration
    print(f"AUv3 common OSTFP linear ramp: {len(ramps)} segment(s), frames {initial.offset} to {end}, matched all 1024 samples.")


def check_native_ramp_reservation(instances):
    target = instances["mix"]
    source = SOURCE_PCM * 128
    first = render_negotiated_ramps(instances, 0, [SavedGainRamp(508, 8, 75, 25)])
    first_gains = [0.75] * 508 + [0.75, 0.6875, 0.625, 0.5625]
    assert first == {"status": "rendered", "samples": [sample * gain for sample, gain in zip(source, first_gains, strict=True)]}
    assert target._send("render-ramps", f"{LEAD} 1 0 4 100") == {"status": "invalid-ramp"}
    assert target._send("render-steps", f"{LEAD} 1 3 100") == {"status": "invalid-step"}
    second = render_negotiated_ramps(instances, 512, [SavedGainRamp(516, 4, 25, 50)])
    second_gains = [0.5, 0.4375, 0.375, 0.3125, 0.25, 0.3125, 0.375, 0.4375] + [0.5] * 504
    assert second == {"status": "rendered", "samples": [sample * gain for sample, gain in zip(source, second_gains, strict=True)]}
    assert instances["copy"].render() == [sample * 0.75 for sample in SOURCE_PCM]
    print("AUv3 ramp reservation: rejected an overlapping ramp and step, accepted a ramp at the prior endpoint, matched all 1024 samples.")


def render_negotiated_ramps(instances, block_start, ramps):
    session = ReferencePluginSession("auv3-linear-offline", instances, lambda _: True, lambda *_: True)
    def confirm(*_):
        return confirmation()

    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm,
                                      find_timed_offer=lambda key: offer if key == "mix" else None)
    dispatched = []
    revoked = False

    def render(parameter_id, points):
        dispatched.append(points)
        arguments = " ".join(f"{offset} {duration} {value}" for offset, duration, value in points)
        return instances["mix"]._send("render-ramps", f"{parameter_id} {len(points)} {arguments}")

    def read_catalog():
        return client.read_catalog("mix")

    def allows_ramp(key):
        return not revoked and key == LEAD

    def revoke_during_confirmation():
        nonlocal revoked
        revoked = True
        return True

    block = {"id": f"auv3-linear-{block_start}", "frameCount": 512, "linearParameterIds": [LEAD]}
    offer = OfflineStepOffer(block, read_catalog, allows_ramp, render, max_points=2, operation=LINEAR_RAMP,
                             sample_rate=48000, pcm_channels=1)
    points = [{"frameOffset": ramp.offset - block_start, "durationFrames": ramp.duration, "value": ramp.after} for ramp in ramps]
    features = {"offline-linear-render"}
    capabilities = {"revisions": [1], "operations": [
        {"operation": LINEAR_RAMP, "target": TARGET, "requiredHostFeatures": sorted(features)},
    ]}
    try:
        read_offer = b'{"method":"read-timed-offer","instanceId":"mix"}\n'
        discovered = dispatch_parameter_frame(client, read_offer)["offer"]
        assert discovered["block"] == {"id": block["id"], "frameCount": 512, "sampleRate": 48000}
        audio_format = {"sampleRate": 48000, "frameCount": 512, "channelCount": 1, "layout": "planar"}
        assert discovered["audioFormat"] == audio_format
        assert discovered["parameterIds"] == [LEAD] and discovered["operation"] == LINEAR_RAMP
        catalog = offer.catalog()
        lead, = [row for row in catalog["parameters"] if row["id"] == LEAD]
        fields = {key: catalog[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
        fields.update(blockId=block["id"], parameterId=LEAD, before=lead["value"], unit=lead["unit"], points=points)
        python_request = encode_draft_tool_proposal_request(
            capabilities, capabilities, TARGET, features, LINEAR_RAMP, json.dumps(fields).encode(),
        )
        request = subprocess.run(
            ["node", str(Path(__file__).with_name("au-parameter-tree-request.mjs")), "--ramp"],
            input=json.dumps({"catalog": catalog, "capabilities": capabilities, "block": block, "points": points}).encode(),
            stdout=subprocess.PIPE, check=True, timeout=15,
        ).stdout
        assert parse_draft_tool_proposal_request(request) == parse_draft_tool_proposal_request(python_request)

        def submit(method):
            frame = {"method": method, "instanceId": "mix", "proposal": request.decode()}
            return dispatch_parameter_frame(client, json.dumps(frame).encode() + b"\n")

        denied = OfflineStepOffer({"id": block["id"], "frameCount": 512}, read_catalog, allows_ramp, render,
                                  max_points=2, operation=LINEAR_RAMP)
        assert denied.submit(request) == {"status": "denied"}
        assert submit("preview-timed-render") == {"status": "checked"}
        confirmation = lambda: False
        assert submit("render-timed") == {"status": "confirmation-declined"}
        confirmation = revoke_during_confirmation
        assert submit("render-timed") == {"status": "denied"}
        assert not dispatched
        revoked = False
        confirmation = lambda: True
        reply = submit("render-timed")
        assert reply.pop("audioFormat") == audio_format
        assert submit("render-timed") == {"status": "stale-block"}
        assert dispatch_parameter_frame(client, read_offer) == {"offer": None}
        assert len(dispatched) == 1
        return reply
    finally:
        client.close()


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
    def observe(value):
        check_audio([sample * (value / 100) for sample in SOURCE_PCM])

    receipt = replay_immediate_gain(client, "mix", "copy", LEAD, observe, proposal=request)
    print("Shared immediate gain replay passed on native AUv3.")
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
    if len(sys.argv) == 3 and sys.argv[1] == "--saved-discrete":
        check_saved_discrete_parameters(Path(sys.argv[2]).resolve(strict=True))
        raise SystemExit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--discrete":
        check_discrete_parameters(Path(sys.argv[2]).resolve(strict=True))
        raise SystemExit(0)
    if len(sys.argv) == 3 and sys.argv[1] == "--serve-native-read-only-fixture":
        with running_instances(Path(sys.argv[2]).resolve(strict=True)) as devices:
            serve_read_only_pipe(devices)
        raise SystemExit(0)
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_au_parameter_tree.py [--discrete | --saved-discrete] AU_PARAMETER_TREE_PROBE | --package-only")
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
        assert read_timed_points(catalogs["mix"], boundary=True) == [
            {"frameOffset": 256, "value": 25}, {"frameOffset": 511, "value": 50},
            {"frameOffset": 512, "value": 87.5}, {"frameOffset": 768, "value": 12.5},
        ]
        check_rounded_collision(catalogs["mix"])
        check_linear_ramp_package(catalogs["mix"])
        check_linear_ramp_package(catalogs["mix"], tempo_tick=512)
        check_linear_ramp_package(catalogs["mix"], tempo_tick=510)
        print("AUv3 OSTFP: both device points survived reopen, and swapped live bindings were rejected.")
    else:
        check(Path(sys.argv[1]).resolve(strict=True))
