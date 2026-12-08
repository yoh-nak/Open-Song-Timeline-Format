"""Apply and undo OSTF Tools edits on a live CLAP sidechain compressor."""

from argparse import ArgumentParser
from base64 import b64decode
from contextlib import closing, contextmanager
from dataclasses import replace
from hashlib import sha256
from io import BytesIO
import json
from math import exp, isclose, log10
from pathlib import Path
from queue import Empty, Queue
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python" / "src"))

from ostf_sdk import (
    ByteSequence, OstfpNativeSidechainPort, SqliteEfficientCheckpointStorage, bind_ostfp_production_wave, inspect_edition_ostfp,
    SdkError, parse_draft_tool_parameter_catalog, replace_candidate_score_title, replace_ostfp_plugin_state,
    replace_ostfp_sidechain_gain, read_core_source_frame_positions,
)
from check_clap_sidechain_evidence import (
    NATIVE_OBSERVATION_LAYOUT, SAVED_PROCESSOR, check_pcm, identity, inspect_inputs, pack_stereo, pcm_layout,
    save_replay_evidence, verify_native_detector_evidence, verify_saved_reopen,
)
from immediate_parameter_replay import make_typed_request
from native_plugin_state_package import (
    LIMITS, PRODUCTION, SOURCE_WAV, TEMPLATE, DeviceBinding, NativeState, build_package, mix_native_regions,
    read_bound_states, read_region_pcm16,
)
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
        status, port_id, channels = self._reply()
        assert status == "detector" and int(channels) == 1
        self.detector_id = f"clap-port.{int(port_id)}"
        self.detector_channels = int(channels)

    def detector_port(self, device_id):
        return OstfpNativeSidechainPort(device_id, "clap", self.plugin_id, self.detector_id, self.detector_channels)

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

    def check_pcm(self, attenuation_db, key=1):
        assert self._send("render 0") == ["pcm", "0.5", "-0.25"]
        status, left, right = self._send(f"render {key:.17g}")
        gain = 10 ** (-attenuation_db / 20)
        assert status == "pcm" and isclose(float(left), 0.5 * gain, rel_tol=1e-7)
        assert isclose(float(right), -0.25 * gain, rel_tol=1e-7)

    def render_blocks(self, blocks, *, curves=None):
        assert self._send("reset") == ["reset"]
        pcm = []
        sequence = ((block, None) for block in blocks) if curves is None else zip(blocks, curves, strict=True)
        for frames, curve in sequence:
            values = " ".join(f"{sample:.17g}" for frame in frames for sample in frame)
            if curve is None:
                request = f"render-block {len(frames)} {values}"
            else:
                events = " ".join(f"{offset} {threshold:.17g} {ratio:.17g}" for offset, threshold, ratio in curve)
                request = f"render-curve {len(frames)} {values} {len(curve)} {events}"
            status, *output = self._send(request)
            assert status == "pcm" and len(output) == len(frames) * 2
            samples = iter(map(float, output))
            pcm.extend(zip(samples, samples, strict=True))
        return pcm

    def capture_state(self):
        status, data = self._send("state")
        assert status == "state"
        return NativeState(self.format, self.plugin_id, bytes.fromhex(data))

    def restore_state(self, state):
        assert (state.format, state.plugin_id) == (self.format, self.plugin_id)
        assert self._send(f"restore {state.data.hex()}") == ["restored"]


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


@contextmanager
def open_sidechain(command):
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8") as process:
        try:
            yield SidechainBackend(process)
            print("quit", file=process.stdin, flush=True)
            assert process.wait(timeout=10) == 0
        finally:
            if process.poll() is None:
                process.kill()


def read_detector_frames(package, production, binding, live_port, count, *, sample_rate=48_000):
    connections = package.inspect_production_sidechains(binding.device_id)
    if not connections:
        return (0.0,) * count
    route, = connections
    assert route.target_channel_id == binding.channel_id
    status = package.inspect_native_sidechain_binding(route.id, live_port)
    if status == "disabled":
        return (0.0,) * count
    if status == "port-mismatch":
        raise ValueError("Saved detector port differs from live CLAP port")
    if status == "width-mismatch":
        raise ValueError("Saved detector channel count differs from live CLAP port")
    if status != "matched":
        raise ValueError("Saved detector device differs from live CLAP device")
    if route.source_muted and route.follow_mute:
        return (0.0,) * count
    regions = [row for row in production["audioRegions"] if row["channelId"] == route.source_channel_id]
    if sample_rate == 48_000 and len(regions) == 1 and regions[0]["playbackMode"] == "fit":
        samples = read_region_pcm16(package, regions[0], route.source_channels, count)
    elif route.source_channels == 1:
        samples, _ = mix_native_regions(package, production, route.source_channel_id, count, 1, sample_rate=sample_rate)
    else:
        raise ValueError("The detector fixture requires mono native regions")
    gain_db = route.gain_db
    if route.tap_point == "postFader":
        gain_db += route.source_gain_db
    scale = 10 ** (gain_db / 20) / 32768
    return tuple(sample * scale for sample in samples)


def read_detector_sample(package, production, binding, live_port):
    sample, = read_detector_frames(package, production, binding, live_port, 1)
    return sample


def compare_javascript_replay(saved, command, binding, route, production, program, detector, pcm):
    result = subprocess.run(["node", str(HERE / "replay-clap-sidechain.mjs"), saved, *command[:2],
                             binding.channel_id, binding.device_id], stdout=subprocess.PIPE, check=True, timeout=30)
    observed = json.loads(result.stdout)
    assert (observed["channelId"], observed["deviceId"], observed["link"]) == (binding.channel_id, binding.device_id, route)
    for name, channel, channels, samples in (
        ("program", binding.channel_id, 2, (sample for frame in program for sample in frame)),
        ("detector", route["sourceChannelId"], 1, detector),
    ):
        region, = [row for row in production["audioRegions"] if row["channelId"] == channel]
        frames = region["sourceFrameCount"]
        digest = sha256(struct.pack(f"<{frames * channels}h", *(int(sample * 32768) for sample in samples))).hexdigest()
        assert observed[name] == {"assetId": region["sourceAssetId"], "start": region["sourceStartFrame"],
                                  "frames": frames, "channels": channels, "sha256": digest}
    expected = struct.pack(f"<{len(pcm) * 2}f", *(sample for frame in pcm for sample in frame))
    assert b64decode(observed["pcm"], validate=True) == expected, "JavaScript SDK replay changed native PCM"


def read_stereo_program(package, production, channel_id, frames):
    region, = [row for row in production["audioRegions"] if row["channelId"] == channel_id]
    samples = iter(read_region_pcm16(package, region, 2, frames))
    return [(left / 32768, right / 32768) for left, right in zip(samples, samples, strict=True)]


def read_saved_sidechain_curve(package, production, binding, backend, sample_rate):
    """Translate paired saved step lanes for the selected native sidechain device."""
    lanes = {}
    for name, (native_id, _, _) in backend.controls.items():
        lane, = [entry for entry in production["automation"] if entry["target"] == {
            "kind": "device", "deviceId": binding.device_id, "parameterId": str(native_id),
        }]
        if lane["interpolation"] != "step":
            raise ValueError("Expected a saved sidechain step lane")
        lanes[name] = lane
    ticks = sorted({point["atTick"] for lane in lanes.values() for point in lane["points"]})
    score = package.read_member(package.score_path).copy_bytes()
    positions = read_core_source_frame_positions(score, ticks, sample_rate, LIMITS.max_expanded_bytes, 100)
    curve = []
    for position in positions:
        if curve and position.sample_frame <= curve[-1][0]:
            raise ValueError("Sidechain automation ticks overlap after sample-frame rounding")
        samples = {row.lane_id: row.value for row in package.inspect_production_automation(position.source_tick)}
        values = []
        for name, lane in lanes.items():
            spec = backend.metadata[name]
            value = spec["minimum"] + samples[lane["id"]] * (spec["maximum"] - spec["minimum"])
            native_steps = backend.controls[name][2]
            quantized = round(value * native_steps) / native_steps
            if not isclose(value, quantized, rel_tol=0, abs_tol=1e-9):
                raise ValueError("Saved curve value is not representable by the reference CLAP parameter")
            values.append(quantized)
        curve.append((position.sample_frame, *values))
    if not curve or curve[0][0] != 0:
        raise ValueError("Saved sidechain automation requires an initial curve at frame zero")
    return curve


def replay_saved_sidechain_curve_js(saved, command, channel_id, device_id, frames, sample_rate):
    with TemporaryDirectory() as scratch:
        options = [Path(scratch) / "observation.json", str(frames), str(sample_rate)] if sample_rate != 48_000 else []
        result = subprocess.run(["node", str(HERE / "replay-clap-sidechain.mjs"), saved, *command[:2],
                                 channel_id, device_id, *options, "--saved-automation"], stdout=subprocess.PIPE,
                                check=True, timeout=30)
    return json.loads(result.stdout)


def check_saved_sidechain_curve(command, directory, compare_js, *, sample_rate=48_000, evidence=None):
    native = sample_rate != 48_000
    if native:
        command = [*command, str(sample_rate)]
    binding = DeviceBinding("mix", "vocal-ducking", "Sidechain compressor")
    with ZipFile(TEMPLATE) as source:
        manifest = json.loads(source.read("manifest.json"))
        score = json.loads(source.read(manifest["score"]["path"]))
    score["ppq"] = sample_rate // 2
    score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}, {"at": 2, "bpm": 240}]
    ticks = (0, 1, 2, 4, 5, 8, 10, 12)
    thresholds = (-18, -24, -12, -30, -9, -21, -6, -15)
    ratios = (4, 6, 6, 5, 5, 6, 2, 3)
    frames = len(ticks)
    with open_sidechain(command) as author:
        state = author.capture_state()
        lanes = []
        for name, values in (("threshold", thresholds), ("ratio", ratios)):
            spec = author.metadata[name]
            native_id = author.controls[name][0]
            lanes.append({
                "id": f"saved-{name}", "target": {"kind": "device", "deviceId": binding.device_id,
                                                   "parameterId": str(native_id)},
                "points": [{"atTick": tick, "value": (value - spec["minimum"]) / (spec["maximum"] - spec["minimum"])}
                           for index, (tick, value) in enumerate(zip(ticks, values, strict=True))
                           if index == 0 or value != values[index - 1]],
                "valueType": "number", "interpolation": "step",
            })
        route = {"id": "automation-detector", "sourceChannelId": "detector", "targetDeviceId": binding.device_id,
                 "targetPortId": author.detector_id, "tapPoint": "preFader", "followMute": False,
                 "gainDb": 0, "enabled": True}
    source_samples = (24576, 32767, 8192, 24576, 0, 16384, 0, 24576)
    program_samples = (16384, -8192, -8192, 16384) * 4
    sidechain_region = {"durationTicks": 14, "sourceStartFrame": 0, "sourceFrameCount": frames}
    program_region = {**sidechain_region, "channelId": binding.channel_id}
    if native:
        sidechain_region.update(playbackMode="native", startTick=3, sourceStartFrame=1)
        program_region.update(playbackMode="native", sourceStartFrame=1)
        source_samples = (-32768, *source_samples)
        program_samples = (0, 0, *program_samples)
    data = build_package(
        (state,), bindings=(binding,), automation=lanes, score_override=json.dumps(score).encode(),
        project_id="sidechain-automation", title="Saved sidechain automation", sidechain=route, sample_rate=sample_rate,
        sidechain_region=sidechain_region, source_pcm16=struct.pack(f"<{len(source_samples)}h", *source_samples),
        program_pcm16=struct.pack(f"<{len(program_samples)}h", *program_samples), program_region=program_region,
    )
    saved = directory / f"sidechain-automation-{sample_rate}.ostfp" if evidence is None else evidence / "source.ostfp"
    saved.write_bytes(data)
    reopened_data = saved.read_bytes()
    package = inspect_edition_ostfp(reopened_data, LIMITS)
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    with open_sidechain(command) as player:
        player.restore_state(read_bound_states(reopened_data, {binding.device_id: binding})[binding.device_id])
        curve = read_saved_sidechain_curve(package, production, binding, player, sample_rate)
        audio_production = production
        if native:
            expected_targets = {("device", binding.device_id, str(parameter[0])) for parameter in player.controls.values()}
            assert all((target["kind"], target.get("deviceId"), target.get("parameterId")) in expected_targets
                       for target in (lane["target"] for lane in production["automation"]))
            # The curve is applied by the compressor. Input mixing uses the saved region placements.
            audio_production = {**production, "automation": []}
            samples, crops = mix_native_regions(package, audio_production, binding.channel_id, frames, 2,
                                                 sample_rate=sample_rate)
            assert crops[0]["start"] == 1
            values = iter(sample / 32768 for sample in samples)
            program = list(zip(values, values, strict=True))
        else:
            program = read_stereo_program(package, production, binding.channel_id, frames)
        detector = read_detector_frames(package, audio_production, binding, player.detector_port(binding.device_id),
                                        frames, sample_rate=sample_rate)
        if native:
            assert detector[:4] == (0, 0, 0, (24576 + 32767) / 65536)
        inputs = [(left, right, key) for (left, right), key in zip(program, detector, strict=True)]
        assert curve == list(zip(range(frames), thresholds, ratios, strict=True))
        whole = player.render_blocks([inputs], curves=[curve])
        cuts = ((0, 3), (3, 4), (4, frames))
        split = player.render_blocks([inputs[start:end] for start, end in cuts], curves=[
            [(offset - start, threshold, ratio) for offset, threshold, ratio in curve if start <= offset < end]
            for start, end in cuts
        ])
        assert whole == split and whole != program
        assert {row["id"]: row["value"] for row in player.snapshot()["parameters"]} == {"threshold": -15, "ratio": 3}
    if compare_js:
        observed = replay_saved_sidechain_curve_js(saved, command, binding.channel_id, binding.device_id, frames, sample_rate)
        assert (observed["channelId"], observed["deviceId"], observed["link"]) == (
            binding.channel_id, binding.device_id, route,
        )
        assert observed["curve"] == [list(point) for point in curve]
        assert b64decode(observed["pcm"], validate=True) == pack_stereo(whole)
        if native:
            crop, = observed["detector"]["crops"]
            assert (crop["start"], crop["timelineStartFrame"], crop["exactStartFrame"]) == (1, 3, "5/2")
            assert observed["detector"]["mixed"] == identity(struct.pack("<8f", *detector))
            assert observed["program"]["mixed"] == identity(pack_stereo(program))
    assert saved.read_bytes() == data
    if evidence is not None:
        pcm = pack_stereo(whole)
        (evidence / "output.f32le").write_bytes(pcm)
        (evidence / "curve.json").write_text(json.dumps({
            "format": "OSTF-CLAP-Saved-Sidechain-Curve-1",
            "archive": identity(data), "sampleRate": sample_rate, "frames": frames,
            "channelId": binding.channel_id, "deviceId": binding.device_id,
            "events": [{"frameOffset": offset, "thresholdDbFs": threshold, "ratio": ratio}
                       for offset, threshold, ratio in curve],
            "capture": {"encoding": "float32le-interleaved", "channels": 2, **identity(pcm)},
        }, indent=2) + "\n", encoding="utf-8")


def verify_saved_sidechain_automation(command, directory):
    for sample_rate in (48_000, 44_100):
        evidence = directory / str(sample_rate)
        saved = evidence / "source.ostfp"
        output = evidence / "output.f32le"
        receipt = json.loads((evidence / "curve.json").read_bytes())
        frames = receipt["frames"]
        if (receipt["format"] != "OSTF-CLAP-Saved-Sidechain-Curve-1" or receipt["sampleRate"] != sample_rate
                or type(frames) is not int or not 1 <= frames <= 8192):
            raise ValueError("Invalid saved sidechain evidence header")
        if saved.stat().st_size > LIMITS.max_archive_bytes or receipt["archive"] != identity(saved.read_bytes()):
            raise ValueError("Saved sidechain OSTFP identity differs from the evidence")
        if output.stat().st_size != frames * 8:
            raise ValueError("Saved sidechain PCM length differs from the evidence")
        pcm = output.read_bytes()
        if receipt["capture"] != {
            "encoding": "float32le-interleaved", "channels": 2, **identity(pcm),
        }:
            raise ValueError("Saved sidechain PCM identity or layout differs from the evidence")
        replayed = replay_saved_sidechain_curve_js(
            saved, command, receipt["channelId"], receipt["deviceId"], frames, sample_rate,
        )
        events = [{"frameOffset": offset, "thresholdDbFs": threshold, "ratio": ratio}
                  for offset, threshold, ratio in replayed["curve"]]
        if events != receipt["events"]:
            raise ValueError("Reopened saved sidechain curve differs from the evidence")
        if b64decode(replayed["pcm"], validate=True) != pcm:
            raise ValueError("Replay PCM differs from the saved sidechain evidence")
        print(f"Fresh CLAP process verified {len(events)} saved curve points and {frames} stereo frames at {sample_rate} Hz.")


def choose_effect_preview(package, production, binding, inventory, frames):
    """Resolve a reference host effect only by its saved format and plug-in ID."""
    device = next(slot for slot in package.inspect_production_device_chain(binding.channel_id)
                  if slot.device_id == binding.device_id)
    plugin = device.plugin
    assert plugin is not None and device.role == "effect" and device.enabled and not device.bypass
    identity = {"deviceId": device.device_id, "pluginId": plugin["pluginId"]}
    if any((entry["format"], entry["pluginId"]) == (plugin["format"], plugin["pluginId"]) for entry in inventory):
        return {"status": "plugin-available", "preview": "native", **identity}, None
    assert device.state_bytes is not None
    match device.on_unavailable:
        case "preserveAndBypass":
            mode = "bypass"
            pcm = read_stereo_program(package, production, binding.channel_id, frames)
        case "preserveAndSilence":
            mode = "silence"
            pcm = [(0.0, 0.0)] * frames
        case "reportAndPreserve":
            mode = "unavailable"
            pcm = None
        case _:
            raise ValueError("Fixture requires an explicit unavailable policy")
    return {"status": "plugin-unavailable", "preview": mode, **identity}, pcm


def check_unavailable_sidechain(command, directory, package, bindings, target, program, detector, wet):
    binding = bindings[target]
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    states = read_bound_states(package.original.copy_bytes(), bindings)
    plugin_id = states[target].plugin_id
    inventory = [{"format": "clap", "pluginId": f"{plugin_id}.other", "name": binding.plugin_name},
                 {"format": "vst3", "pluginId": plugin_id, "name": binding.plugin_name}]
    notice, preview = choose_effect_preview(package, production, binding, inventory, len(program))
    mode, expected = {"preserveAndBypass": ("bypass", program),
                      "preserveAndSilence": ("silence", [(0.0, 0.0)] * len(program)),
                      "reportAndPreserve": ("unavailable", None)}[binding.on_unavailable]
    assert notice == {"status": "plugin-unavailable", "preview": mode, "deviceId": target, "pluginId": plugin_id}
    assert preview == expected and preview != wet
    title = "Edited while CLAP is unavailable"
    edited = replace_candidate_score_title(package.original.copy_bytes(), LIMITS, title)["output"]
    assert edited.identify() != package.original.identify()
    path = directory / f"sidechain-offline-{binding.on_unavailable}.ostfp"
    path.write_bytes(edited.copy_bytes())
    saved = path.read_bytes()
    reopened = inspect_edition_ostfp(saved, LIMITS)
    assert reopened.score.title == title
    assert reopened.production_routing == package.production_routing
    saved_states = read_bound_states(saved, bindings)
    assert saved_states == states
    saved_production = json.loads(reopened.read_member(PRODUCTION).copy_bytes())
    expected_production = {**production, "score": {**production["score"], "sha256": reopened.score.original.identify().sha256}}
    assert saved_production == expected_production
    with ZipFile(BytesIO(package.original.copy_bytes())) as before, ZipFile(path) as after:
        assert set(before.namelist()) == set(after.namelist())
        changed = {name for name in before.namelist() if before.read(name) != after.read(name)}
        assert changed == {"manifest.json", package.score_path, PRODUCTION}
    assert choose_effect_preview(reopened, saved_production, binding, inventory, len(program)) == (notice, preview)
    with open_sidechain(command) as backend:
        available = [*inventory, {"format": backend.format, "pluginId": backend.plugin_id, "name": binding.plugin_name}]
        assert choose_effect_preview(reopened, saved_production, binding, available, len(program)) == (
            {"status": "plugin-available", "preview": "native", "deviceId": target, "pluginId": plugin_id}, None,
        )
        backend.restore_state(saved_states[target])
        restored_program = read_stereo_program(reopened, saved_production, binding.channel_id, len(program))
        restored_key = read_detector_frames(reopened, saved_production, binding, backend.detector_port(binding.device_id), len(detector))
        assert restored_program == program and restored_key == detector
        restored = [(left, right, key) for (left, right), key in zip(restored_program, restored_key, strict=True)]
        assert backend.render_blocks([restored]) == wet


def apply_checkpoint_curve(session, target):
    with closing(ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)) as client:
        for parameter, value in (("threshold", -12), ("ratio", 2)):
            catalog = client.read_catalog(target)
            selected = next(row for row in catalog["parameters"] if row["id"] == parameter)
            request = make_typed_request({**catalog, "parameters": [selected]}, value)
            assert client.apply_change(target, request, request_id=f"checkpoint-{parameter}") == {
                "status": "applied", "revision": catalog["projectRevision"] + 1, "value": value,
            }


def save_and_reopen_release(command, directory, package, bindings, target, frames):
    binding = bindings[target]
    source = package.original.copy_bytes()
    original = read_bound_states(source, bindings)
    with open_sidechain(command) as author:
        author.restore_state(original[target])
        apply_checkpoint_curve(ReferencePluginSession("release-save", {target: author}, lambda _: True, lambda *_: True),
                               target)
        edited = author.capture_state()
    updated = replace_ostfp_plugin_state(source, package.original.identify(), LIMITS, binding.channel_id,
                                        binding.device_id, edited.format, edited.plugin_id, edited.data)
    saved = directory / "release-edited.ostfp"
    saved.write_bytes(updated.copy_bytes())

    data = saved.read_bytes()
    states = read_bound_states(data, bindings)
    assert states == {**original, target: edited} and states != original
    reopened = inspect_edition_ostfp(data, LIMITS)
    production = json.loads(reopened.read_member(PRODUCTION).copy_bytes())
    program = read_stereo_program(reopened, production, binding.channel_id, frames)
    with open_sidechain(command) as backend:
        assert backend.capture_state() == original[target]
        backend.restore_state(states[target])
        controls = {row["id"]: row["value"] for row in backend.snapshot()["parameters"]}
        assert controls == {"threshold": SAVED_PROCESSOR["thresholdDbFs"], "ratio": SAVED_PROCESSOR["ratio"]}
        detector = read_detector_frames(reopened, production, binding, backend.detector_port(binding.device_id), frames)
        inputs = [(left, right, key) for (left, right), key in zip(program, detector, strict=True)]
        pcm = backend.render_blocks([inputs])
    return saved, production, program, detector, pcm


def check_saved_detector_gain(command, directory, package, bindings, route, program, detector, wet, compare_js):
    target = route["targetDeviceId"]
    binding = bindings[target]
    source = package.original.copy_bytes()
    previous = package.original.identify()
    assert replace_ostfp_sidechain_gain(source, previous, LIMITS, route["id"], target, 0).copy_bytes() == source
    gain_db = 20 * log10(0.5)
    candidate = replace_ostfp_sidechain_gain(source, previous, LIMITS, route["id"], target, gain_db)
    saved = directory / "detector-gain-edit.ostfp"
    saved.write_bytes(candidate.copy_bytes())
    data = saved.read_bytes()
    rejected = (
        (data, route["id"], target, gain_db, "SDK.STALE_ARTIFACT"),
        (source, route["id"], "another-device", gain_db, "SDK.INVALID_ARGUMENT"),
        (source, "missing-connection", target, gain_db, "SDK.UNRESOLVED_RESOURCE"),
        (source, route["id"], target, -121, "SDK.INVALID_ARGUMENT"),
        (source, route["id"], target, float("nan"), "SDK.INVALID_ARGUMENT"),
        (source, route["id"], target, True, "SDK.INVALID_ARGUMENT"),
    )
    for archive, connection_id, device, gain, reason in rejected:
        try:
            replace_ostfp_sidechain_gain(archive, previous, LIMITS, connection_id, device, gain)
        except SdkError as error:
            assert error.diagnostic.code == reason
        else:
            raise AssertionError(f"Detector gain edit should have failed: {reason}")
    with ZipFile(BytesIO(source)) as before, ZipFile(saved) as after:
        assert set(before.namelist()) == set(after.namelist())
        assert {name for name in before.namelist() if before.read(name) != after.read(name)} == {"manifest.json", PRODUCTION}
    reopened = inspect_edition_ostfp(data, LIMITS)
    assert reopened.production_routing == package.production_routing
    production = json.loads(reopened.read_member(PRODUCTION).copy_bytes())
    original_production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    peer_route, original_route = original_production["sidechainConnections"]
    assert original_route == route and peer_route["enabled"] is False
    assert production == {**original_production, "sidechainConnections": [peer_route, {**route, "gainDb": gain_db}]}
    if compare_js:
        base = directory / "detector-gain-base.ostfp"
        base.write_bytes(source)
        result = directory / "detector-gain-js.ostfp"
        subprocess.run(["node", HERE / "edit-sidechain-gain.mjs", base, result,
                        route["id"], target, str(gain_db)], check=True, timeout=30)
        with ZipFile(result) as js, ZipFile(saved) as py:
            assert set(js.namelist()) == set(py.namelist())
            assert all(js.read(name) == py.read(name) for name in py.namelist())
    restored_program = read_stereo_program(reopened, production, binding.channel_id, len(program))
    assert restored_program == program
    states = read_bound_states(data, bindings)
    assert states == read_bound_states(source, bindings)
    with open_sidechain(command) as backend:
        backend.restore_state(states[target])
        key = read_detector_frames(reopened, production, binding, backend.detector_port(target), len(detector))
        assert all(isclose(actual, sample / 2, abs_tol=1e-15) for actual, sample in zip(key, detector, strict=True))
        inputs = [(left, right, sample) for (left, right), sample in zip(restored_program, key, strict=True)]
        played = backend.render_blocks([inputs])
    expected_key = b"".join(struct.pack("<h", int(sample * 16384)) for sample in detector)
    expected_program = b"".join(struct.pack("<hh", int(left * 32768), int(right * 32768)) for left, right in program)
    check_pcm(pack_stereo(played), expected_program, expected_key)
    assert abs(played[4][0]) > abs(wet[4][0]), "lower detector gain did not reduce stereo attenuation"
    peer = peer_route["targetDeviceId"]
    with open_sidechain(command) as backend:
        backend.restore_state(states[peer])
        silent_key = read_detector_frames(reopened, production, bindings[peer], backend.detector_port(peer), len(program))
        assert silent_key == (0.0,) * len(program)
        peer_inputs = [(left, right, sample) for (left, right), sample in zip(program, silent_key, strict=True)]
        assert backend.render_blocks([peer_inputs]) == program


def check_detector_release(command, directory, project, bindings, route, initial, compare_js, export_replay):
    target = route["targetDeviceId"]
    frames, key_end = 4500, 20
    key = (0,) * 4 + (-24576,) * 16 + (0,) * (frames - key_end)
    # The first and last WAV samples are outside the saved region.
    wav_samples = (4096, *key, 16384)
    pattern = ((16384, -8192), (4096, 12288), (-8192, 16384), (-12288, -4096))
    expected_program = pattern * (frames // len(pattern))
    program_samples = (-28672, 2048, 30720, -15360, *(sample for stereo in expected_program for sample in stereo), 4096, 0)
    def build(selected_bindings, sidechain_peers=(), sidechain_source_channels=1):
        return build_package(tuple(initial.values()), bindings=tuple(selected_bindings.values()), project_id=project,
                             title="CLAP detector release", sidechain=route, sidechain_peers=sidechain_peers,
                             sidechain_source_channels=sidechain_source_channels,
                             sidechain_region={"durationTicks": 192, "sourceStartFrame": 1, "sourceFrameCount": frames},
                             source_pcm16=struct.pack(f"<{len(wav_samples)}h", *wav_samples),
                             program_pcm16=struct.pack(f"<{len(program_samples)}h", *program_samples),
                             program_region={"channelId": bindings[target].channel_id, "durationTicks": 192,
                                             "sourceStartFrame": 2, "sourceFrameCount": frames})

    archive = build(bindings)
    saved = directory / "release.ostfp"
    saved.write_bytes(archive)
    data = saved.read_bytes()
    states = read_bound_states(data, bindings)
    package = inspect_edition_ostfp(data, LIMITS)
    peer, = bindings.keys() - {target}
    assert package.inspect_production_sidechains(peer) == ()
    second_port = {**route, "id": "z-alternate-detector", "targetPortId": "alternate-input", "enabled": False}
    multiple = inspect_edition_ostfp(build(bindings, (second_port,)), LIMITS)
    assert [(row.id, row.target_port_id, row.enabled) for row in multiple.inspect_production_sidechains(target)] == [
        (second_port["id"], second_port["targetPortId"], False),
        (route["id"], route["targetPortId"], True),
    ]
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    program = read_stereo_program(package, production, bindings[target].channel_id, frames)
    assert program == [(left / 32768, right / 32768) for left, right in expected_program]
    with open_sidechain(command) as backend:
        backend.restore_state(states[target])
        port = backend.detector_port(target)
        assert package.inspect_native_sidechain_binding(route["id"], replace(port, format="vst3")) == "device-mismatch"
        assert package.inspect_native_sidechain_binding(route["id"], replace(port, plugin_id="different-plugin")) == "device-mismatch"
        detector = read_detector_frames(package, production, bindings[target], port, frames)
        assert detector == tuple(sample / 32768 for sample in key)
        inputs = [(left, right, key_sample) for (left, right), key_sample in zip(program, detector, strict=True)]
        whole = backend.render_blocks([inputs])
        split = backend.render_blocks([inputs[:key_end], *(
            inputs[start:start + 127] for start in range(key_end, frames, 127)
        )])
    assert whole == split
    pressed = whole[key_end - 1][0] / program[key_end - 1][0]
    releasing = whole[key_end][0] / program[key_end][0]
    assert pressed < releasing < 1 and whole[:4] == program[:4] and whole[-1] == program[-1]
    for frame, ((left, right), (dry_left, dry_right)) in enumerate(zip(whole, program, strict=True)):
        if frame < 4:
            gain = 1.0
        else:
            detector_envelope = 0.75 * exp(-max(0, frame - key_end + 1) / 2400)
            gain = 10 ** (-0.75 * max(0, 18 + 20 * log10(detector_envelope)) / 20)
        assert isclose(left, dry_left * gain, rel_tol=1e-7), (frame, left, gain)
        assert isclose(right, dry_right * gain, rel_tol=1e-7), (frame, right, gain)
    if compare_js:
        compare_javascript_replay(saved, command, bindings[target], route, production, program, detector, whole)
    wrong_width = directory / "detector-width-mismatch.ostfp"
    wrong_width_bytes = build(bindings, sidechain_source_channels=2)
    wrong_width.write_bytes(wrong_width_bytes)
    mismatch = inspect_edition_ostfp(wrong_width_bytes, LIMITS)
    mismatch_production = json.loads(mismatch.read_member(PRODUCTION).copy_bytes())
    reason = "Saved detector channel count differs from live CLAP port"
    with open_sidechain(command) as backend:
        try:
            read_detector_frames(mismatch, mismatch_production, bindings[target], backend.detector_port(target), frames)
        except ValueError as error:
            assert str(error) == reason
        else:
            raise AssertionError("Mismatched detector channel count was accepted")
    try:
        inspect_inputs(wrong_width_bytes, bindings[target].channel_id, target)
    except AssertionError as error:
        assert str(error) == "Saved source channel count differs from reference input"
    else:
        raise AssertionError("The evidence verifier accepted the mismatched channel count")
    if compare_js:
        capture = directory / "detector-width-mismatch.json"
        reply = subprocess.run(["node", HERE / "replay-clap-sidechain.mjs", wrong_width, *command[:2],
                                bindings[target].channel_id, target, capture], capture_output=True, timeout=30)
        assert reply.returncode and reason.encode() in reply.stderr and not reply.stdout and not capture.exists()
    peer_route = {**route, "id": "peer-detector", "targetDeviceId": peer, "gainDb": -3, "enabled": False}
    with_peer = inspect_edition_ostfp(build(bindings, (peer_route,)), LIMITS)
    assert with_peer.inspect_production_sidechains(peer) == (with_peer.inspect_production_sidechain(peer_route["id"]),)
    check_saved_detector_gain(command, directory, with_peer, bindings, route, program, detector, whole, compare_js)
    check_unavailable_sidechain(command, directory, package, bindings, target, program, detector, whole)
    for policy in ("preserveAndSilence", "reportAndPreserve"):
        variant = {**bindings, target: replace(bindings[target], on_unavailable=policy)}
        variant_package = inspect_edition_ostfp(build(variant), LIMITS)
        check_unavailable_sidechain(command, directory, variant_package, variant, target, program, detector, whole)
    binding = bindings[target]
    edited, saved_production, saved_program, saved_detector, saved_pcm = save_and_reopen_release(
        command, directory, package, bindings, target, frames,
    )
    if compare_js:
        compare_javascript_replay(edited, command, binding, route, saved_production, saved_program, saved_detector, saved_pcm)
    replay_directory = export_replay if export_replay is not None else directory / "reopen-evidence"
    save_replay_evidence(replay_directory, data, binding.channel_id, target, whole, *command[:2])
    save_replay_evidence(replay_directory / "after-save", edited.read_bytes(), binding.channel_id, target, saved_pcm,
                         *command[:2], processor=SAVED_PROCESSOR)
    assert verify_saved_reopen(replay_directory) == frames


def check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                  *, timing="constant", tap=None, mute_policy=None, disable_route=False, bind_detector_source=True):
    target = route["targetDeviceId"]
    dry = (0.5, -0.25)
    frames = 3000
    sample_rate = 44_100 if timing == "rate-44100" else 48_000
    fractional = timing in ("fractional", "region-gain")
    native_program_case = fractional or timing == "rate-44100"
    gain_db = -6.020599913279624 if timing == "region-gain" else 0
    region_gain = 0.5 if timing == "region-gain" else 1
    channel_gain_db = gain_db if tap else 0
    source_muted = mute_policy is not None
    if tap:
        route = {**route, "tapPoint": tap, "gainDb": gain_db, "followMute": mute_policy == "follow"}
    if disable_route:
        route = {**route, "enabled": False}
    first_region_end = 1470 if sample_rate == 44_100 else 1500
    # At 128 BPM and 960 PPQ, 32 Source Ticks are exactly 750 frames at 48 kHz.
    score_override = None
    program_clock = {"durationTicks": 128}
    label = "native-detector-regions"
    start_tick, later_start = 32, 750
    # The later Region starts at frame 750. At tick 64 it has consumed 750 source frames.
    # With a change to 96 BPM, the remaining 32 Ticks last 1000 frames instead of 750.
    later = (16384,) * 1500
    if timing in ("tempo-change", "rate-44100"):
        with ZipFile(TEMPLATE) as bundle:
            score = json.loads(bundle.read(json.loads(bundle.read("manifest.json"))["score"]["path"]))
        if sample_rate == 44_100:
            # At 120 BPM, 32 Ticks cover 735 frames at 44.1 kHz.
            score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}]
            later_start = 735
            later = (16384,) * 1470
            label = "native-detector-rate-44100"
        else:
            score["timeline"]["tempoChanges"].append({"at": 64, "bpm": 96})
            program_clock = {"durationTicks": 112, "playbackMode": "native"}
            later = (16384,) * 750 + (20480,) * 1000
            label = "native-detector-tempo-change"
        score_override = json.dumps(score).encode()
    elif fractional:
        start_tick, later_start = 33, 774
        later = (16384, 20480) * 750
        label = "native-detector-region-gain" if timing == "region-gain" else "native-detector-fractional"
    if tap:
        label = f"native-detector-{tap}"
    if source_muted:
        label += f"-muted-{mute_policy}"
    if disable_route:
        label += "-disabled"
    if not bind_detector_source:
        label += "-unbound"
    later_end = later_start + len(later)
    source = (4096, *(8192,) * 1125, -32768, *later, -32768)
    next_region = {"id": "detector-later", "channelId": route["sourceChannelId"], "sourceAssetId": "reference-audio",
                   "startTick": start_tick, "durationTicks": 64, "sourceStartFrame": 1127,
                   "sourceFrameCount": len(later) + (not fractional),
                   "playbackMode": "native", "gainDb": gain_db, "mute": False}
    muted = {**next_region, "id": "detector-muted", "startTick": 0, "mute": True}
    main_crop = struct.pack("<hh", 16384, -8192) * frames
    main_pcm = main_crop
    main_source_start, main_source_count = 0, frames
    expected_program = [dry] * frames
    if native_program_case:
        # The 44.1 kHz case starts at Tick 16 with a half-frame phase.
        main_tick, main_start = (16, 368) if sample_rate == 44_100 else (17, 399)
        main_source_start, main_source_count = 2, first_region_end
        main_crop = struct.pack("<hhhh", 16384, -8192, 8192, -16384) * (main_source_count // 2)
        main_pcm = bytes(8) + main_crop + struct.pack("<hh", -32768, 32767)
        program_clock = {"startTick": main_tick, "durationTicks": 64, "playbackMode": "native"}
        if sample_rate == 44_100:
            interpolated = [(0.375, -0.375)] * 1469 + [(0.25, -0.5)]
        else:
            interpolated = [(0.359375, -0.390625), (0.390625, -0.359375)] * 749 + [(0.359375, -0.390625), (0.25, -0.5)]
        expected_program = [(0.0, 0.0)] * main_start + interpolated + [(0.0, 0.0)] * (frames - main_start - len(interpolated))
        expected_program = [(left * region_gain, right * region_gain) for left, right in expected_program]

    def build(later_region, *, reenable=False, bind_source=bind_detector_source):
        return build_package(tuple(initial.values()), bindings=tuple(bindings.values()), project_id=project,
                             title="Overlapping native detector regions", sidechain={**route, "enabled": reenable or route["enabled"]},
                             score_override=score_override, bind_detector_source=bind_source,
                             sidechain_source_gain_db=channel_gain_db,
                             sidechain_source_muted=source_muted,
                             sidechain_region={"durationTicks": 64, "playbackMode": "native",
                                               "sourceStartFrame": 1, "sourceFrameCount": 1125},
                             additional_sidechain_regions=(later_region, muted),
                             source_pcm16=struct.pack(f"<{len(source)}h", *source),
                             sample_rate=sample_rate,
                             program_pcm16=main_pcm,
                             program_region={"channelId": bindings[target].channel_id, "sourceStartFrame": main_source_start,
                                             "sourceFrameCount": main_source_count, "gainDb": gain_db, **program_clock})

    archive = build(next_region)
    saved = directory / f"{label}.ostfp"
    saved.write_bytes(archive)
    package = inspect_edition_ostfp(saved.read_bytes(), LIMITS)
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    assert package.original.copy_bytes() == archive
    if native_program_case:
        native_program, _ = mix_native_regions(package, production, bindings[target].channel_id, frames, 2,
                                               sample_rate=sample_rate)
        normalized = (sample / 32768 for sample in native_program)
        program = list(zip(normalized, normalized, strict=True))
    else:
        program = read_stereo_program(package, production, bindings[target].channel_id, frames)
    assert program == expected_program
    if timing == "constant":
        try:
            package.inspect_native_audio_region_placements(("detector-later", "program-region"), 64)
        except SdkError as error:
            assert error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", error
        else:
            raise AssertionError("accepted a fitted Region in the native placement query")
    later_signal = tuple(sample / 32768 for sample in later)
    if fractional:
        # Tick 33 is frame 12375/16; first output frame 774 therefore starts 9/16 into the crop.
        later_signal = (0.5703125, 0.5546875) * 749 + (0.5703125, 0.625)
    if fractional and bind_detector_source:
        placement = package.inspect_native_audio_region_placement("detector-later", 64)
        assert (placement.start.source_tick, placement.start.numerator, placement.start.denominator,
                placement.start.sample_frame) == (33, "12375", "16", 773)
        assert (placement.end.source_tick, placement.end.numerator, placement.end.denominator,
                placement.end.sample_frame) == (97, "36375", "16", 2273)
        first = package.inspect_native_audio_region_placement("detector-region", 64)
        ids = ("detector-later", "detector-region", "detector-later")
        assert package.inspect_native_audio_region_placements(ids, 64) == (placement, first, placement)
        assert package.inspect_native_audio_region_placements((), 0) == ()
        for requested, budget, code in ((ids, 2, "SDK.RESOURCE_LIMIT"),
                                        (("detector-later", "missing"), 64, "SDK.UNRESOLVED_RESOURCE")):
            try:
                package.inspect_native_audio_region_placements(requested, budget)
            except SdkError as error:
                assert error.diagnostic.code == code, error
            else:
                raise AssertionError(code)
        for region_id, budget, code in (("detector-later", 2, "SDK.RESOURCE_LIMIT"),
                                        ("missing", 64, "SDK.UNRESOLVED_RESOURCE")):
            try:
                package.inspect_native_audio_region_placement(region_id, budget)
            except SdkError as error:
                assert error.diagnostic.code == code, error
            else:
                raise AssertionError(code)
    if not bind_detector_source:
        try:
            package.inspect_native_audio_region_placement("detector-later", 64)
        except SdkError as error:
            assert error.diagnostic.code == "SDK.UNRESOLVED_RESOURCE", error
        else:
            raise AssertionError("An unbound detector source cannot provide an Audio Region placement")
    later_signal = tuple(sample * region_gain for sample in later_signal)
    overlap = 1125 - later_start
    expected = (0.25,) * later_start + tuple(0.25 + sample for sample in later_signal[:overlap]) + later_signal[overlap:]
    expected += (0.0,) * (frames - later_end)
    mixed_detector = expected
    if disable_route or (source_muted and route["followMute"]):
        expected = (0.0,) * frames
    elif tap:
        tap_gain = 0.5 if tap == "preFader" else 0.25
        expected = tuple(sample * tap_gain for sample in mixed_detector)
    session = [*command, str(sample_rate)] if sample_rate != 48_000 else command
    with open_sidechain(session) as backend:
        backend.restore_state(read_bound_states(archive, bindings)[target])
        detector = read_detector_frames(package, production, bindings[target], backend.detector_port(target), frames,
                                       sample_rate=sample_rate)
        assert detector == expected
        inputs = [(*main, key) for main, key in zip(program, detector, strict=True)]
        wet = backend.render_blocks([inputs[:later_start], inputs[later_start:1125], inputs[1125:first_region_end],
                                     inputs[first_region_end:later_end], inputs[later_end:]])
    envelope = 0.0
    release = exp(-1 / ((sample_rate + 19) // 20))
    for frame, (key, dry_frame, (left, right)) in enumerate(zip(expected, expected_program, wet, strict=True)):
        envelope = key if key >= envelope else key + (envelope - key) * release
        gain = 10 ** (-0.75 * max(0, 18 + 20 * log10(max(envelope, 1e-20))) / 20)
        assert isclose(left, dry_frame[0] * gain, rel_tol=1e-7), (frame, left, dry_frame[0] * gain)
        assert isclose(right, dry_frame[1] * gain, rel_tol=1e-7), (frame, right, dry_frame[1] * gain)
    for changed, reason in (
        ({"audioTakeGroups": [{}]}, "cannot resolve take selection"),
        ({"audioRegions": [{**next_region, "fadeInTicks": 1}]}, "zero fades"),
    ):
        try:
            mix_native_regions(package, {**production, **changed}, route["sourceChannelId"], frames, 1)
        except ValueError as error:
            assert reason in str(error)
        else:
            raise AssertionError(f"Accepted detector input outside the fixture scope: {reason}")
    if timing == "fractional":
        # A final neighbour contributes only when it belongs to the authored source window.
        extended = {**next_region, "sourceFrameCount": len(later) + 1}
        extended_project = inspect_edition_ostfp(build(extended), LIMITS)
        alternate = json.loads(extended_project.read_member(PRODUCTION).copy_bytes())
        samples, crops = mix_native_regions(extended_project, alternate, route["sourceChannelId"], frames, 1)
        assert samples[later_end - 1] / 32768 == -0.2890625
        assert samples[later_end] == 0 and crops[1]["frames"] == 1501 and crops[1]["renderedFrames"] == 1500
    print(f"Native CLAP matched {frames} frames from {label}.")
    if compare_js:
        regions = [
            {"regionId": "detector-region", "timelineStartFrame": 0, "timelineEndFrame": first_region_end,
             "assetId": "reference-audio", "start": 1, "frames": 1125, "channels": 1,
             "sha256": sha256(struct.pack("<h", 8192) * 1125).hexdigest()},
            {"regionId": "detector-later", "timelineStartFrame": later_start, "timelineEndFrame": later_end,
             "assetId": "reference-audio", "start": 1127, "frames": len(later), "channels": 1,
             "sha256": sha256(struct.pack(f"<{len(later)}h", *later)).hexdigest()},
        ]
        if fractional:
            regions[1].update(exactStartFrame="12375/16", exactEndFrame="36375/16", renderedFrames=1500)
        if gain_db:
            regions[1]["gainDb"] = gain_db
        capture = pack_stereo(wet)
        detector_receipt = {"frames": frames, "channels": 1, "encoding": "float32le", **pcm_layout(1, sample_rate)}
        if bind_detector_source:
            detector_receipt.update(crops=regions, mixed=identity(struct.pack(f"<{frames}f", *mixed_detector)))
        else:
            detector_receipt["unboundSourceAssetIds"] = ["reference-audio"]
        if tap:
            detector_receipt["routeProcessing"] = {
                "tapPoint": tap, "gainDb": gain_db, "followMute": route["followMute"], "sourceGainDb": channel_gain_db,
                "sourceMuted": source_muted, "routed": identity(struct.pack(f"<{frames}f", *expected)),
            }
            if disable_route:
                detector_receipt["routeProcessing"]["enabled"] = False
        channel_id = bindings[target].channel_id
        observation_path = directory / f"{label}-observation.json"
        args = ["node", HERE / "replay-clap-sidechain.mjs", saved, *command[:2], channel_id, target, observation_path]
        program_receipt = {"assetId": "program-audio", "start": 0, "frames": frames, "channels": 2,
                           "encoding": "pcm16le", **pcm_layout(2), "crop": identity(main_crop)}
        if native_program_case:
            args.extend((str(frames), str(sample_rate)))
            exact_start, exact_end = ("735/2", "3675/2") if sample_rate == 44_100 else ("6375/16", "30375/16")
            crop = {"regionId": "program-region", "timelineStartFrame": main_start,
                    "timelineEndFrame": main_start + main_source_count, "assetId": "program-audio",
                    "start": 2, "frames": main_source_count, "channels": 2,
                    "sha256": identity(main_crop)["sha256"], "exactStartFrame": exact_start,
                    "exactEndFrame": exact_end, "renderedFrames": main_source_count}
            if gain_db:
                crop["gainDb"] = gain_db
            program_receipt = {"frames": frames, "channels": 2, "encoding": "float32le", "crops": [crop],
                               **pcm_layout(2, sample_rate), "mixed": identity(pack_stereo(expected_program))}
        reply = subprocess.run(args, stdout=subprocess.PIPE, check=True, timeout=30)
        observed = json.loads(reply.stdout)
        assert (observed["channelId"], observed["deviceId"], observed["link"], observed["detector"]) == (
            channel_id, target, route, detector_receipt)
        assert b64decode(observed["pcm"], validate=True) == capture
        observation = json.loads(observation_path.read_bytes())
        assert observation == {
            "format": NATIVE_OBSERVATION_LAYOUT,
            "openedArchive": identity(archive),
            "capture": {**identity(capture), **pcm_layout(2, sample_rate), "frames": frames, "channels": 2,
                        "encoding": "float32le-interleaved"},
            "device": {"format": "clap", "pluginId": initial[target].plugin_id, "channelId": channel_id,
                       "deviceId": target, "state": identity(initial[target].data)},
            "program": program_receipt,
            "detector": {**detector_receipt, "sourceChannelId": route["sourceChannelId"], "routeId": route["id"],
                         "livePortId": route["targetPortId"]},
        }
        if not bind_detector_source:
            enabled = directory / "native-detector-enabled-unbound.ostfp"
            enabled.write_bytes(build(next_region, reenable=True))
            refused_observation = directory / "native-detector-enabled-unbound-observation.json"
            refused = subprocess.run(["node", HERE / "replay-clap-sidechain.mjs", enabled, *command[:2], channel_id, target,
                                      refused_observation, str(frames), str(sample_rate)], capture_output=True, timeout=30)
            assert refused.returncode != 0 and not refused.stdout and not refused_observation.exists()
            assert b"Enabled detector has an unbound source asset" in refused.stderr, refused.stderr
        if export_replay is not None:
            evidence = export_replay / label
            evidence.mkdir()
            (evidence / "project.ostfp").write_bytes(archive)
            (evidence / "output.f32le").write_bytes(capture)
            (evidence / "observation.json").write_bytes(observation_path.read_bytes())
            if not bind_detector_source:
                check_unbound_detector_gain(command, directory, export_replay, saved, package, route, observation, capture)
                with ZipFile(BytesIO(build(next_region, bind_source=True))) as original:
                    wav_bytes = original.read(SOURCE_WAV)
                check_detector_rebind(command, export_replay, package, enabled.read_bytes(), wav_bytes, observation)
        print("Both references matched saved input crops, detector signal and native stereo PCM.")


def export_native_capture(command, folder, data, observation):
    folder.mkdir()
    archive_path = folder / "project.ostfp"
    archive_path.write_bytes(data)
    observation_path = folder / "observation.json"
    device, capture = observation["device"], observation["capture"]
    reply = subprocess.check_output(["node", HERE / "replay-clap-sidechain.mjs", archive_path, *command[:2], device["channelId"],
                                     device["deviceId"], observation_path, str(capture["frames"]), str(capture["sampleRate"])], timeout=30)
    pcm = b64decode(json.loads(reply)["pcm"], validate=True)
    (folder / "output.f32le").write_bytes(pcm)
    assert verify_native_detector_evidence(folder) == capture["frames"]
    return json.loads(observation_path.read_bytes()), pcm


def check_detector_rebind(command, export_replay, package, enabled_archive, wav_bytes, observation):
    original = package.original
    resource_id, asset_id = "reference-audio", "package-reference-audio"
    wave_file = export_replay.parent / "supplied-detector.wav"
    wave_file.write_bytes(wav_bytes)
    altered = wav_bytes[:-1] + bytes([wav_bytes[-1] ^ 1])
    for archive, output_path, candidate_wav, code in (
        (enabled_archive, SOURCE_WAV, wav_bytes, "SDK.STALE_ARTIFACT"),
        (original.copy_bytes(), SOURCE_WAV, altered, "SDK.INVALID_ARGUMENT"),
        (original.copy_bytes(), "ASSETS/PROGRAM.WAV", wav_bytes, "SDK.INVALID_ARGUMENT"),
    ):
        try:
            bind_ostfp_production_wave(archive, original.identify(), LIMITS, resource_id, asset_id, output_path, candidate_wav)
        except SdkError as error:
            assert error.diagnostic.code == code, error
        else:
            raise AssertionError(f"Detector rebind should have refused: {code}")

    enabled = inspect_edition_ostfp(enabled_archive, LIMITS)
    for label, base in (("rebound-disabled", package), ("rebound-enabled", enabled)):
        member_path = SOURCE_WAV if label == "rebound-disabled" else "assets/restored-detector.wav"
        preview = bind_ostfp_production_wave(base.original.copy_bytes(), base.original.identify(), LIMITS,
                                            resource_id, asset_id, member_path, wav_bytes)
        staged = inspect_edition_ostfp(preview.copy_bytes(), LIMITS)
        assert base.production_routing == staged.production_routing
        assert staged.unbound_resources == ()
        assert set(staged.member_paths) == {*base.member_paths, member_path}
        assert all(base.read_member(path).copy_bytes() == staged.read_member(path).copy_bytes()
                   for path in base.member_paths if path != "manifest.json")
        try:
            bind_ostfp_production_wave(preview.copy_bytes(), preview.identify(), LIMITS, resource_id, asset_id, SOURCE_WAV, wav_bytes)
        except SdkError as error:
            assert error.diagnostic.code == "SDK.UNRESOLVED_RESOURCE", error
        else:
            raise AssertionError("Detector rebind replaced an existing binding")
        js_input = export_replay.parent / f"{label}-input.ostfp"
        js_output = export_replay.parent / f"{label}-js.ostfp"
        js_input.write_bytes(base.original.copy_bytes())
        subprocess.run(["node", HERE / "bind-production-wave.mjs", js_input, js_output, resource_id, asset_id, member_path, wave_file],
                       check=True, timeout=30)
        with ZipFile(BytesIO(preview.copy_bytes())) as py, ZipFile(js_output) as js:
            assert set(py.namelist()) == set(js.namelist())
            assert all(py.read(name) == js.read(name) for name in py.namelist())
        report, pcm = export_native_capture(command, export_replay / f"native-detector-{label}", preview.copy_bytes(), observation)
        assert "unboundSourceAssetIds" not in report["detector"]
        assert (sha256(pcm).hexdigest() == observation["capture"]["sha256"]) == (label == "rebound-disabled")
    print("Rebound the original detector WAV explicitly and reopened both saved route states.")


def check_unbound_detector_gain(command, directory, export_replay, saved, package, route, observation, capture):
    """Preview, save, reopen and undo a gain change on one disabled connection."""
    target = route["targetDeviceId"]
    old_bytes = package.original
    new_gain = -12
    database = directory / "unbound-detector-gain.sqlite"

    def storage():
        return closing(SqliteEfficientCheckpointStorage(database, LIMITS.max_archive_bytes))

    with storage() as store:
        assert store.replace("unbound-detector", None, old_bytes, "open").revision == "1"
        preview = replace_ostfp_sidechain_gain(old_bytes.copy_bytes(), old_bytes.identify(), LIMITS, route["id"], target, new_gain)
        base = store.read("unbound-detector")
        assert base.revision == "1" and base.bytes.copy_bytes() == saved.read_bytes() == old_bytes.copy_bytes()
    js_candidate = directory / "unbound-gain-js.ostfp"
    subprocess.run(["node", HERE / "edit-sidechain-gain.mjs", saved, js_candidate, route["id"], target, str(new_gain)],
                   check=True, timeout=30)
    with ZipFile(BytesIO(old_bytes.copy_bytes())) as original, ZipFile(BytesIO(preview.copy_bytes())) as candidate, ZipFile(js_candidate) as js:
        members = original.namelist()
        assert set(members) == set(candidate.namelist()) == set(js.namelist())
        assert all(candidate.read(name) == js.read(name) for name in members)
        assert {name for name in members if original.read(name) != candidate.read(name)} == {"manifest.json", PRODUCTION}
        before_manifest = json.loads(original.read("manifest.json"))
        after_manifest = json.loads(candidate.read("manifest.json"))
        assert after_manifest == {**before_manifest, "documents": [{**before_manifest["documents"][0],
                                                                     "sha256": identity(candidate.read(PRODUCTION))["sha256"]}]}
        original_production = json.loads(original.read(PRODUCTION))
        assert json.loads(candidate.read(PRODUCTION)) == {**original_production, "sidechainConnections": [{**route, "gainDb": new_gain}]}

    with storage() as store:
        assert store.replace("unbound-detector", base.revision, preview, "apply").revision == "2"

    def export_reopened(label, reopened, gain):
        data = reopened.bytes.copy_bytes()
        assert inspect_edition_ostfp(data, LIMITS).unbound_resources == package.unbound_resources
        report, pcm = export_native_capture(command, export_replay / label, data, observation)
        assert capture == pcm
        assert report["detector"]["routeProcessing"]["gainDb"] == gain

    with storage() as store:
        applied = store.read("unbound-detector")
        assert applied.revision == "2" and applied.bytes.copy_bytes() == preview.copy_bytes()
        export_reopened("native-detector-unbound-gain-edited", applied, new_gain)
        assert store.replace("unbound-detector", applied.revision, old_bytes, "undo").revision == "3"
        assert store.replace("unbound-detector", applied.revision, preview, "stale-save").state == "conflict"
    with storage() as store:
        undone = store.read("unbound-detector")
        assert undone.revision == "3" and undone.bytes.copy_bytes() == old_bytes.copy_bytes()
        export_reopened("native-detector-unbound-gain-undone", undone, route["gainDb"])
    print("Saved and undid an unbound detector gain edit, with silent detector output after both reopens.")


def check_detector_taps(command, directory, project, bindings, route, initial, compare_js):
    target = route["targetDeviceId"]
    half_gain_db = 20 * log10(0.5)
    cases = (
        ("pre-fader", False, {}, -0.5),
        ("post-fader", False, {"tapPoint": "postFader"}, -0.25),
        ("post-fader-route-gain", False, {"tapPoint": "postFader", "gainDb": -half_gain_db}, -0.5),
        ("muted-follow", True, {"followMute": True}, 0),
        ("muted-independent", True, {"tapPoint": "postFader", "followMute": False}, -0.25),
        ("disabled", False, {"enabled": False}, 0),
    )
    with open_sidechain(command) as backend:
        backend.restore_state(initial[target])
        for name, source_muted, routing_changes, expected_key in cases:
            archive = build_package(tuple(initial.values()), bindings=tuple(bindings.values()), project_id=project,
                                    title=f"CLAP detector {name}", sidechain_source_gain_db=half_gain_db,
                                    sidechain_source_muted=source_muted, sidechain={**route, **routing_changes})
            saved = directory / f"{name}.ostfp"
            saved.write_bytes(archive)
            package = inspect_edition_ostfp(saved.read_bytes(), LIMITS)
            production = json.loads(package.read_member(PRODUCTION).copy_bytes())
            detector = read_detector_sample(package, production, bindings[target], backend.detector_port(target))
            assert isclose(detector, expected_key, abs_tol=1e-15), (name, detector, expected_key)
            reduction = 0 if expected_key == 0 else 0.75 * (18 + 20 * log10(abs(expected_key)))
            backend.check_pcm(reduction, detector)

    for label, gain in (("string", "unknown"), ("out-of-range", 25)):
        archive = build_package(tuple(initial.values()), bindings=tuple(bindings.values()), project_id=project,
                                sidechain={**route, "gainDb": gain})
        package = inspect_edition_ostfp(archive, LIMITS)
        try:
            package.inspect_production_sidechain(route["id"])
        except SdkError as error:
            assert error.diagnostic.code == "SDK.INVALID_STRUCTURE"
        else:
            raise AssertionError(f"Read malformed saved detector gain {gain!r}")
        try:
            replace_ostfp_sidechain_gain(archive, package.original.identify(), LIMITS, route["id"], target, 0)
        except SdkError as error:
            assert error.diagnostic.code == "SDK.INVALID_STRUCTURE"
        else:
            raise AssertionError(f"Replaced malformed saved detector gain {gain!r}")
        if compare_js:
            base = directory / f"malformed-{label}.ostfp"
            base.write_bytes(archive)
            result = directory / f"malformed-{label}-js.ostfp"
            reply = subprocess.run(["node", HERE / "edit-sidechain-gain.mjs", base, result,
                                    route["id"], target, "0"], capture_output=True, timeout=30)
            assert reply.returncode and b"SDK.INVALID_STRUCTURE" in reply.stderr and not result.exists(), reply.stderr


def check_checkpoint(command, directory, compare_js, export_replay):
    project = "sidechain-checkpoint"
    target, peer = "vocal-ducking", "drum-ducking"
    bindings = {key: DeviceBinding("mix", key, "Sidechain compressor") for key in (target, peer)}
    database = directory / "sidechain.sqlite"

    def storage():
        return closing(SqliteEfficientCheckpointStorage(database, LIMITS.max_archive_bytes))

    with open_sidechain(command) as lead, open_sidechain(command) as other:
        assert other.compare_and_set(1, "ratio", 4, 2) == {"status": "applied", "value": 2}
        other.check_pcm(9)
        initial = {key: backend.capture_state() for key, backend in ((target, lead), (peer, other))}
        route = {"id": "voice-key", "sourceChannelId": "detector", "targetDeviceId": target,
                 "targetPortId": lead.detector_id, "tapPoint": "preFader", "followMute": False,
                 "gainDb": 0, "enabled": True}
        archive = build_package(tuple(initial.values()), bindings=tuple(bindings.values()),
                                project_id=project, title="CLAP sidechain state example", sidechain=route)
        original = ByteSequence.capture(archive, LIMITS.max_archive_bytes)
        assert read_bound_states(archive, bindings) == initial

        apply_checkpoint_curve(ReferencePluginSession(project, {target: lead, peer: other}, lambda _: True, lambda *_: True),
                               target)
        lead.check_pcm(6)
        edited = lead.capture_state()
        assert other.capture_state() == initial[peer] and edited != initial[target] and edited != initial[peer]
        with storage() as store:
            assert store.replace(project, None, original, "open").revision == "1"
            base = store.read(project)
            binding = bindings[target]
            candidate = replace_ostfp_plugin_state(base.bytes.copy_bytes(), base.bytes.identify(), LIMITS,
                                                  binding.channel_id, binding.device_id, edited.format,
                                                  edited.plugin_id, edited.data)
            assert store.replace(project, base.revision, candidate, "apply").revision == "2"

    def reopen(data, expected, attenuation):
        states = read_bound_states(data, bindings)
        assert states == expected
        package = inspect_edition_ostfp(data, LIMITS)
        production = json.loads(package.read_member(PRODUCTION).copy_bytes())
        assert production["sidechainConnections"] == [route]
        try:
            wrong_port = OstfpNativeSidechainPort(target, "clap", states[target].plugin_id, "different-port", 1)
            read_detector_sample(package, production, bindings[target], wrong_port)
        except ValueError as error:
            assert str(error) == "Saved detector port differs from live CLAP port"
        else:
            raise AssertionError("Mismatched detector port was accepted")
        for key, reduction, expected_input in ((target, attenuation, -0.5), (peer, 0, 0.0)):
            with open_sidechain(command) as backend:
                assert backend.capture_state() == initial[target]
                backend.restore_state(states[key])
                assert backend.capture_state() == expected[key]
                detector = read_detector_sample(package, production, bindings[key], backend.detector_port(key))
                assert detector == expected_input
                backend.check_pcm(reduction, detector)

    with storage() as store:
        applied = store.read(project)
        data = applied.bytes.copy_bytes()
        assert applied.revision == "2" and data == candidate.copy_bytes()
        with ZipFile(BytesIO(archive)) as before, ZipFile(BytesIO(data)) as after:
            assert set(before.namelist()) == set(after.namelist())
            changed = {name for name in before.namelist() if before.read(name) != after.read(name)}
            assert changed == {"manifest.json", PRODUCTION, f"assets/{target}-state.bin"}
        reopen(data, {**initial, target: edited}, (12 + 20 * log10(0.5)) / 2)
        assert store.replace(project, applied.revision, original, "undo").revision == "3"
        assert store.replace(project, applied.revision, candidate, "stale-save").state == "conflict"

    with storage() as store:
        undone = store.read(project)
        assert undone.revision == "3" and undone.bytes.copy_bytes() == archive
        reopen(undone.bytes.copy_bytes(), initial, 0.75 * (18 + 20 * log10(0.5)))
    check_detector_taps(command, directory, project, bindings, route, initial, compare_js)
    check_detector_release(command, directory, project, bindings, route, initial, compare_js, export_replay)
    check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay)
    check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                  timing="tempo-change")
    check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                  timing="fractional")
    check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                  timing="rate-44100")
    check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                  timing="region-gain")
    for tap in ("preFader", "postFader"):
        check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                      timing="region-gain", tap=tap)
    for mute_policy in ("follow", "independent"):
        check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                      timing="region-gain", tap="postFader", mute_policy=mute_policy)
    check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                  timing="region-gain", tap="postFader", disable_route=True)
    check_native_detector_regions(command, directory, project, bindings, route, initial, compare_js, export_replay,
                                  timing="region-gain", tap="postFader", disable_route=True, bind_detector_source=False)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("module", type=Path)
    parser.add_argument("--checkpoint", action="store_true", help="also save, reopen and undo an OSTFP checkpoint")
    parser.add_argument("--saved-automation", action="store_true", help="reopen and render paired OSTFP automation lanes")
    parser.add_argument("--export-automation", type=Path, help="save automation replay evidence to a new directory")
    parser.add_argument("--verify-automation", type=Path, help="reopen exported automation evidence in a fresh CLAP host")
    parser.add_argument("--compare-js", action="store_true", help="compare the checkpoint replay with the built JavaScript SDK")
    parser.add_argument("--export-replay", type=Path, help="write the verified replay to a new directory")
    args = parser.parse_args()
    if args.compare_js and not (args.checkpoint or args.saved_automation or args.export_automation is not None):
        parser.error("--compare-js requires --checkpoint, --saved-automation or --export-automation")
    if args.export_replay is not None and (not args.checkpoint or args.export_replay.exists()):
        parser.error("--export-replay requires --checkpoint and a new directory")
    command = [args.probe.resolve(strict=True), args.module.resolve(strict=True), "--sidechain-parameter-session"]
    if args.verify_automation is not None:
        if args.checkpoint or args.saved_automation or args.export_automation is not None:
            parser.error("--verify-automation reopens existing evidence on its own")
        verify_saved_sidechain_automation(command, args.verify_automation)
        return
    with open_sidechain(command) as backend:
        check_catalog(backend)
    print("CLAP threshold and ratio matched the OSTF Tools catalog, Apply, Undo and both detector PCM cases.")
    if args.saved_automation or args.export_automation is not None:
        if args.export_automation is not None:
            args.export_automation.mkdir()
        with TemporaryDirectory() as directory:
            for sample_rate in (48_000, 44_100):
                evidence = None if args.export_automation is None else args.export_automation / str(sample_rate)
                if evidence is not None:
                    evidence.mkdir()
                check_saved_sidechain_curve(command, Path(directory), args.compare_js,
                                            sample_rate=sample_rate, evidence=evidence)
        print("Saved paired sidechain automation matched direct C++ in an eight-frame block and a 3/1/4 split.")
        if args.compare_js:
            print("The TypeScript SDK resolved the same saved automation and reproduced the same CLAP PCM.")
    if args.checkpoint:
        with TemporaryDirectory() as directory:
            check_checkpoint(command, Path(directory), args.compare_js, args.export_replay)
        print("OSTFP restored native state, Undo, six routing cases and 4500 frames of detector release.")
        print("Three unavailable policies preserved routing and state, refused decoys, and restored identical wet PCM.")
        print("The saved detector gain edit preserved CLAP state and changed the reopened stereo PCM as expected.")
        print("A fresh host reopened the edited CLAP curve and matched the expected stereo PCM with its routing intact.")
        if args.compare_js:
            print("JavaScript and Python resolved both saved input slices and reproduced identical native stereo PCM.")


if __name__ == "__main__":
    main()
