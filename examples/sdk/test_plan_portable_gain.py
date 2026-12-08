# SPDX-License-Identifier: MIT
"""Exercise an OSTFP gain plan against an installed, OSTF-independent DSP library."""

from argparse import ArgumentParser
from array import array
import asyncio
from contextlib import AsyncExitStack
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
import runpy
from shutil import copyfile
from struct import unpack
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZipInfo


HERE = Path(__file__).resolve().parent
GAIN = HERE.parents[1] / "sdk" / "portable-dsp" / "examples" / "c-api"
sys.path.insert(0, str(GAIN))
from portable_dsp_delay_inspect_mcp import call, connect_processor
from portable_dsp_gain_smoother import GainEvent, GainSmoother
from portable_dsp_wav_identity import native_binary_identity


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode("utf-8")


def make_fixture(*, interpolation="step", bypass=False, tempo_change=False, audition=False, region_start=None,
                 region_ticks=14, region_width=2, region_gain_db=0, fades=None, track_mix=False, track_controls=None,
                 automate_track=False, send_preview=False, multi_source=False, automate_bus=False, bus_device=False,
                 direct_bus=False, automate_master=False, nested_bus=False, second_master_bus=False,
                 return_to_cue=False, master_device=False, native_secondary=False, production_only=False):
    with ZipFile(HERE / "phrase-routing-waltz.ostfp") as base:
        members = {name: base.read(name) for name in base.namelist()}
    manifest = json.loads(members["manifest.json"])
    manifest["projectId"] = "portable-gain-step"
    manifest["title"] = "A saved Portable DSP gain lane"
    production = json.loads(members["production.json"])
    if tempo_change or audition:
        score_path = manifest["score"]["path"]
        score = json.loads((HERE / "composition-mixed-meter.ostf").read_bytes() if audition else members[score_path])
        score["timeline"]["tempoChanges"].append({"at": 720 if audition else 4, "bpm": 140})
        if audition:
            bass = next(track for track in score["tracks"] if track["id"] == "bass")
            bass["clips"].insert(0, {"id": "intro-bass", "start": 0, "duration": 1920, "notes": [
                {"id": "intro-bass-note", "start": 0, "duration": 960, "pitch": 43, "velocity": 80},
            ]})
        members[score_path] = encode(score)
        digest = sha256(members[score_path]).hexdigest()
        manifest["score"]["sha256"] = production["score"]["sha256"] = digest
        manifest["projectId"] = "portable-gain-audition" if audition else "portable-gain-linear"
        manifest["title"] = ("Lead and bass with a saved lead gain lane" if audition
                             else "A saved Portable DSP gain ramp across a tempo change")
    production["channels"][0]["deviceIds"] = ["lead-gain"]
    production["devices"] = [{"id": "lead-gain", "role": "effect", "enabled": True, "bypass": bypass,
                              "portableDspGraphId": "gain-stage", "rendererSelection": "portable"}]
    values = ((0, 0), (240, 1), (480, 0.5), (1440, 0.25)) if audition else ((1, 0), (2, 0.5), (8, 1), (10, 0.25))
    if region_start is not None:
        values = ((0, 0), (14, 1), (21, 0.5))
        manifest["projectId"] = "portable-gain-audio-region"
        manifest["title"] = "A source crop with a saved Audio Track gain lane"
        if tempo_change:
            values = ((0, 0), (10, 1))
            manifest["projectId"] = "portable-gain-region-tempo-change"
            manifest["title"] = "A fractional recording crop with a gain ramp across a tempo change"
        if region_gain_db:
            manifest["projectId"] = "portable-gain-region-level"
            manifest["title"] = "Saved clip gain and a Portable DSP track gain ramp"
        if fades is not None:
            manifest["projectId"] = "portable-gain-region-fades"
            manifest["title"] = "Saved clip fades and a Portable DSP track gain ramp"
        if not tempo_change and region_ticks != 14:
            side = "short-timeline" if region_ticks < 14 else "short-crop"
            manifest["projectId"] = f"portable-gain-region-{side}"
            manifest["title"] = f"Native clip with a {side.replace('-', ' ')}"
        production["channels"][0]["deviceIds"] = []
        source_path, source_id = "assets/recording.wav", "recording"
        crop_start, crop_count = 3, 375 if tempo_change else 750
        scale = 256 if region_width == 3 else 1

        def stereo(left, right):
            return b"".join((sample * scale).to_bytes(region_width, "little", signed=True) for sample in (left, right))

        wav = BytesIO()
        left, right = (21000, -23000) if region_gain_db else (4096, -8192)
        with wave.open(wav, "wb") as audio:
            audio.setparams((2, region_width, 48000, 0, "NONE", "not compressed"))
            crop = (b"".join(stereo(left + 7 * frame, right + 14 * frame) for frame in range(crop_count))
                    if region_start == 8 or tempo_change else stereo(4096, -8192) * crop_count)
            audio.writeframes(stereo(30000, -30000) * crop_start + crop + stereo(-20000, 20000))
        content = members[source_path] = wav.getvalue()
        digest = sha256(content).hexdigest()
        production["assets"].append({"id": source_id, "purpose": "audioSource", "uri": source_path,
                                     "sha256": digest, "mediaType": "audio/wav", "byteLength": len(content),
                                     "sampleRateHz": 48000, "frameCount": crop_start + crop_count + 1,
                                     "audioChannels": 2})
        manifest["assets"].append({"id": source_id, "path": source_path, "purpose": "audioSource",
                                   "mediaType": "audio/wav", "sha256": digest, "sizeBytes": len(content)})
        manifest["bindings"].append({"documentPath": "production.json", "resourceKind": "productionAsset",
                                     "resourceId": source_id, "assetId": source_id})
        production["audioRegions"] = []
        for channel_id, devices in (("recording-track", ["lead-gain"]), ("other-track", [])):
            production["channels"].append({"id": channel_id, "kind": "audioTrack", "audioChannels": 2,
                                           "gainDb": 0, "pan": 0, "mute": False, "solo": False, "soloSafe": False,
                                           "deviceIds": devices, "outputChannelId": "master"})
            production["audioRegions"].append({"id": channel_id + "-clip", "channelId": channel_id,
                                               "sourceAssetId": source_id, "sourceStartFrame": crop_start,
                                               "sourceFrameCount": crop_count, "startTick": region_start,
                                               "durationTicks": region_ticks, "playbackMode": "native",
                                               "gainDb": region_gain_db, "mute": False})
            if fades is not None:
                production["audioRegions"][-1].update(fadeInTicks=fades[0], fadeOutTicks=fades[1])
        if track_mix:
            manifest["projectId"] = "portable-gain-audio-track-mix"
            manifest["title"] = "Overlapping clips and a gap before a saved device gain lane"
            template = production["audioRegions"][0]
            overlap_gain_db = 12.041199826559248
            if track_controls is not None:
                manifest["projectId"] = "portable-gain-audio-track-controls"
                manifest["title"] = "An Audio Track with a saved fader and rightward stereo balance"
                channel = next(row for row in production["channels"] if row["id"] == template["channelId"])
                channel["gainDb"], channel["pan"] = track_controls
                overlap_gain_db = 15.563025007672874
            production["audioRegions"].extend([
                template | {"id": "overlap", "startTick": 14, "gainDb": overlap_gain_db, "fadeInTicks": 4},
                template | {"id": "after-gap", "startTick": 35, "durationTicks": 7, "gainDb": 0},
                template | {"id": "muted-on-track", "startTick": 28, "mute": True},
            ])
            values = ((0, 0), (14, 0.5), (21, 1))
    production["automation"] = [{"id": "lead-gain-envelope", "valueType": "number", "interpolation": interpolation,
                                 "target": {"kind": "device", "deviceId": "lead-gain", "parameterId": "level"},
                                 "points": [{"atTick": tick, "value": value} for tick, value in values]}]
    if automate_track:
        manifest["projectId"] = "portable-gain-audio-track-automation"
        manifest["title"] = "An Audio Track with animated fader, pan and mute through a tempo change"
        channel = next(row for row in production["channels"] if row["id"] == "recording-track")
        gain_db = -6.020599913279624
        channel.update(gainDb=gain_db, pan=-0.5, mute=True)
        for parameter, mode, kind, points in (
            ("gainDb", "linear", "number", ((2, gain_db), (6, 0))),
            ("pan", "linear", "number", ((3, -0.5), (8, 0.5))),
            ("mute", "step", "boolean", ((2, False), (7, True), (8, False))),
        ):
            production["automation"].append({"id": "channel-" + parameter, "valueType": kind, "interpolation": mode,
                                             "target": {"kind": "channel", "channelId": "recording-track",
                                                        "parameter": parameter},
                                             "points": [{"atTick": tick, "value": value} for tick, value in points]})
    if send_preview:
        manifest["projectId"] = "portable-gain-audio-track-sends"
        manifest["title"] = "Preview saved pre-fader and post-fader Sends to a Bus"
        channel = next(row for row in production["channels"] if row["id"] == "recording-track")
        half_gain_db = -6.020599913279624
        channel["sends"] = [
            {"id": identifier, "targetChannelId": "cue-bus", "gainDb": half_gain_db,
             "preFader": pre, "enabled": enabled}
            for identifier, pre, enabled in (("cue-pre", True, False), ("cue-post", False, True), ("cue-off", True, False))
        ]
        production["channels"].append({"id": "cue-bus", "kind": "bus", "audioChannels": 2, "gainDb": -12,
                                       "pan": 0.5, "mute": True, "solo": False, "soloSafe": False,
                                       "deviceIds": [], "outputChannelId": "master"})
        for parameter, mode, kind, points in (
            ("gainDb", "linear", "number", ((3, half_gain_db), (8, 0))),
            ("enabled", "step", "boolean", ((3, True), (5, False), (6, True))),
        ):
            production["automation"].append({"id": "cue-pre-" + parameter, "valueType": kind, "interpolation": mode,
                                             "target": {"kind": "send", "sendId": "cue-pre", "parameter": parameter},
                                             "points": [{"atTick": tick, "value": value} for tick, value in points]})
    if multi_source:
        manifest["projectId"] = "portable-gain-multi-source-bus"
        manifest["title"] = "Two independently processed Audio Tracks send to a common Bus"
        secondary = next(row for row in production["channels"] if row["id"] == "other-track")
        secondary["deviceIds"] = ["secondary-gain"]
        secondary["sends"] = [{"id": "secondary-cue", "targetChannelId": "cue-bus",
                                "gainDb": -6.020599913279624, "preFader": True, "enabled": True}]
        clip = next(row for row in production["audioRegions"] if row["id"] == "other-track-clip")
        clip["gainDb"] = -6.020599913279624
        production["audioRegions"].append(clip | {"id": "other-track-late-clip", "startTick": 92})
        production["devices"].append(production["devices"][0] | {"id": "secondary-gain", "portableDspGraphId": "secondary-stage"})
        production["automation"].append({"id": "secondary-envelope", "valueType": "number", "interpolation": "linear",
                                         "target": {"kind": "device", "deviceId": "secondary-gain", "parameterId": "level"},
                                         "points": [{"atTick": 2, "value": 0.25}, {"atTick": 100, "value": 1.0}]})
    if automate_bus:
        manifest.update(projectId="portable-gain-bus-output", title="Mix Audio Track Sends through an automated Bus fader")
        bus = next(row for row in production["channels"] if row["id"] == "cue-bus")
        bus["gainDb"] = -12.041199826559248
        for parameter, mode, kind, points in (
            ("gainDb", "linear", "number", ((2, bus["gainDb"]), (6, 0))),
            ("pan", "linear", "number", ((2, 0.5), (6, -0.5))),
            ("mute", "step", "boolean", ((2, False), (7, True), (96, False))),
        ):
            production["automation"].append({"id": "bus-" + parameter, "valueType": kind, "interpolation": mode,
                                             "target": {"kind": "channel", "channelId": "cue-bus", "parameter": parameter},
                                             "points": [{"atTick": tick, "value": value} for tick, value in points]})
    if bus_device:
        manifest.update(projectId="portable-gain-bus-device", title="Apply a Portable DSP gain device to summed Sends")
        bus["deviceIds"] = ["cue-gain"]
        production["devices"].append(production["devices"][0] | {"id": "cue-gain", "portableDspGraphId": "cue-stage"})
        production["automation"].append({"id": "cue-envelope", "valueType": "number", "interpolation": "step",
                                         "target": {"kind": "device", "deviceId": "cue-gain", "parameterId": "level"},
                                         "points": [{"atTick": 4, "value": 0}, {"atTick": 96, "value": 1}]})
    if direct_bus:
        manifest.update(projectId="portable-gain-bus-direct", title="Mix saved direct output and Sends into a Bus")
        channel = next(row for row in production["channels"] if row["id"] == "recording-track")
        channel["outputChannelId"] = "cue-bus"
    if automate_master:
        manifest.update(projectId="portable-gain-bus-master", title="Preview a saved Bus through its master output")
        master = next(row for row in production["channels"] if row["kind"] == "master")
        master.update(gainDb=-6.020599913279624, pan=0.5)
        for parameter, mode, kind, points in (
            ("gainDb", "linear", "number", ((2, master["gainDb"]), (6, 0))),
            ("pan", "linear", "number", ((2, 0.5), (6, -0.5))),
            ("mute", "step", "boolean", ((5, True), (99, False))),
        ):
            production["automation"].append({"id": "master-" + parameter, "valueType": kind, "interpolation": mode,
                                             "target": {"kind": "channel", "channelId": master["id"],
                                                        "parameter": parameter},
                                             "points": [{"atTick": tick, "value": value} for tick, value in points]})
    if nested_bus:
        production["channels"].append(bus | {"id": "outer-bus", "deviceIds": [], "outputChannelId": "master"})
        bus["outputChannelId"] = "outer-bus"
    if second_master_bus:
        manifest.update(projectId="portable-gain-master-two-buses", title="Sum two processed Buses at a shared master")
        production["channels"].append(bus | {"id": "return-bus", "deviceIds": ["return-gain"],
                                             "gainDb": -6.020599913279624, "pan": -0.25, "mute": False})
        if return_to_cue:
            manifest.update(projectId="portable-gain-nested-buses", title="Route a processed return Bus through a parent Bus")
            production["channels"][-1]["outputChannelId"] = "cue-bus"
        secondary["sends"].append({"id": "secondary-return", "targetChannelId": "return-bus", "gainDb": 0,
                                   "preFader": True, "enabled": True})
        production["devices"].append(production["devices"][0] | {"id": "return-gain", "portableDspGraphId": "return-stage"})
        production["automation"].append({"id": "return-envelope", "valueType": "number", "interpolation": "step",
                                         "target": {"kind": "device", "deviceId": "return-gain", "parameterId": "level"},
                                         "points": [{"atTick": 2, "value": 1}, {"atTick": 96, "value": 0}]})
    if master_device:
        manifest.update(projectId="portable-gain-master-device", title="Process aligned Bus outputs through a master device")
        master["deviceIds"] = ["master-gain"]
        production["devices"].append(production["devices"][0] | {"id": "master-gain", "portableDspGraphId": "master-stage"})
        production["automation"].append({"id": "master-envelope", "valueType": "number", "interpolation": "step",
                                         "target": {"kind": "device", "deviceId": "master-gain", "parameterId": "level"},
                                         "points": [{"atTick": 3, "value": 0}, {"atTick": 99, "value": 0.5}]})
        production["channels"].append(bus | {"id": "parallel-bus", "deviceIds": [], "outputChannelId": "master",
                                             "gainDb": -12.041199826559248, "pan": 0, "mute": False})
        secondary["sends"].append({"id": "parallel-send", "targetChannelId": "parallel-bus", "gainDb": 0,
                                   "preFader": True, "enabled": True})
    if native_secondary:
        manifest.update(projectId="portable-gain-master-native-track", title="Mix a device-free Audio Track with a processed Bus")
        secondary.update(deviceIds=[], gainDb=-6.020599913279624, pan=0.25)
        production["devices"] = [device for device in production["devices"] if device["id"] != "secondary-gain"]
        production["automation"] = [lane for lane in production["automation"] if lane["id"] != "secondary-envelope"]
    if production_only:
        manifest.update(projectId="portable-gain-production-only", title="Preview native audio using the Production Session mixer")
        for channel in production["channels"]:
            channel["deviceIds"] = []
        production["devices"] = []
        production["automation"] = [lane for lane in production["automation"] if lane["target"]["kind"] != "device"]
    members["production.json"] = encode(production)
    production_digest = sha256(members["production.json"]).hexdigest()
    manifest["documents"][0]["sha256"] = production_digest
    if not production_only:
        dsp = {
            "profile": "OSTF-Portable-DSP", "profileVersion": "1.1.0", "id": "lead-gain-dsp",
            "score": production["score"], "productionSha256": production_digest, "resources": [],
            "graphs": [{
                "id": "gain-stage", "name": "Lead gain", "role": "effect", "sampleRateHz": 48000, "channels": 2,
                "arithmetic": "float64-ordered", "initialization": "node-defined-reset",
                "compensationFrames": 0, "tailFrames": 0,
                "inputs": [{"id": "main", "binding": "main", "channels": 2, "required": True}],
                "nodes": [{"id": "level-node", "kind": "gain", "channels": 2, "gain": 0.75}],
                "connections": [
                    {"from": {"kind": "input", "id": "main"}, "to": {"kind": "node", "id": "level-node", "port": "in"}},
                    {"from": {"kind": "node", "id": "level-node"}, "to": {"kind": "output"}},
                ],
                "parameters": [{"id": "level", "nodeId": "level-node", "field": "gain", "minimum": 0.25,
                                "maximum": 1, "scale": "linear", "quantization": "continuous"}],
            }],
        }
        if multi_source and not native_secondary:
            dsp["graphs"].append(dsp["graphs"][0] | {"id": "secondary-stage", "name": "Secondary track gain"})
        if bus_device:
            dsp["graphs"].append(dsp["graphs"][0] | {"id": "cue-stage", "name": "Bus gain"})
        if second_master_bus:
            dsp["graphs"].append(dsp["graphs"][0] | {"id": "return-stage", "name": "Return Bus gain"})
        if master_device:
            dsp["graphs"].append(dsp["graphs"][0] | {"id": "master-stage", "name": "Master gain"})
        members["dsp.json"] = encode(dsp)
        manifest["documents"].append({"id": "portable", "role": "dsp", "path": "dsp.json", "family": dsp["profile"],
                                      "version": dsp["profileVersion"], "sha256": sha256(members["dsp.json"]).hexdigest()})
    members["manifest.json"] = encode(manifest)
    output = BytesIO()
    with ZipFile(output, "w") as package:
        for name, content in members.items():
            entry = ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, content)
    return output.getvalue()


def render(library, plan, block_frames):
    output = array("f")
    with GainSmoother(library, max_block_frames=block_frames, channels=2, max_events=block_frames,
                      initial_gain=plan["initialGain"]) as processor:
        for start in range(0, plan["frames"], block_frames):
            end = min(start + block_frames, plan["frames"])
            samples = array("f", [0.5, -0.25]) * (end - start)
            events = [GainEvent(row["frame"] - start, row["linearGain"], row["rampFrames"])
                      for row in plan["events"] if start <= row["frame"] < end]
            processor.process(samples, events)
            output.extend(samples)
    return output


def expected_linear_samples(frames, origin=Fraction(0)):
    samples = array("f")
    for frame in range(frames):
        # Independent clock at PPQ 480 and 48 kHz: 375/7 then 300/7 frames per Tick.
        absolute = (origin + frame) * 7
        tick = absolute / 375 if absolute < 1500 else 4 + (absolute - 1500) / 300
        if tick < 1:
            gain = Fraction(3, 4)
        else:
            if tick < 2:
                normalized = (tick - 1) / 2
            elif tick < 8:
                normalized = Fraction(1, 2) + (tick - 2) / 12
            elif tick < 10:
                normalized = 1 - (tick - 8) * Fraction(3, 8)
            else:
                normalized = Fraction(1, 4)
            gain = Fraction(1, 4) + normalized * Fraction(3, 4)
        samples.extend((float(gain / 2), float(-gain / 4)))
    return samples


async def check_exported_gain_excerpt(library, source, plan, rendered_pcm):
    directory = source.parent
    source_bytes = source.read_bytes()
    # Starts inside a ramp and crosses the tempo change at local frame 54.
    start, count = 48, 12
    request = {"source": source.name, "gainPlan": plan, "startFrame": start, "frameCount": count}
    async with AsyncExitStack() as stack:
        client = await connect_processor(stack, library, directory)
        files = set(directory.iterdir())
        observed = await call(client, "portable_dsp_wav_preview_gain_plan", request | {
            "blockFrames": 3, "framesPerWindow": 5, "includeInputIdentities": True,
        })
        assert set(directory.iterdir()) == files
        receipt = await call(client, "portable_dsp_wav_gain_plan", request | {
            "destination": "gain-excerpt.wav", "blockFrames": 7, "rejectClipping": True,
            "expectedInputIdentities": observed["inputIdentities"],
        })
    assert (observed["sourceFrames"], observed["startFrame"], observed["frameCount"]) == (268, start, count)
    assert [(row["startFrame"], row["frames"]) for row in observed["windows"]] == [(48, 5), (53, 5), (58, 2)]
    assert receipt["artifact"] == {"mediaType": "audio/wav", "name": "gain-excerpt.wav"}
    result = receipt["audioResult"]
    assert (result["sourceFrames"], result["startFrame"], result["outputFrames"]) == (268, start, count)
    expected = rendered_pcm[start * 6:(start + count) * 6]
    with wave.open(str(directory / "gain-excerpt.wav"), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 48000, count)
        assert audio.readframes(count + 1) == expected
    for channel in range(2):
        samples = [int.from_bytes(expected[offset:offset + 3], "little", signed=True)
                   for offset in range(channel * 3, len(expected), 6)]
        for row in observed["windows"]:
            position, length = row["startFrame"] - start, row["frames"]
            window = samples[position:position + length]
            assert row["afterPeakLinear"][channel] == max(map(abs, window)) / 2**23
            assert row["afterRmsLinear"][channel] == math.sqrt(sum(value**2 for value in window) / length) / 2**23
    assert source.read_bytes() == source_bytes
    print("Exported OSTFP gain plan: external MCP preview and WAV excerpt matched across the tempo change.")
    return observed, receipt


def check_linear(library, lane, directory, *, excerpt_evidence=None):
    original = (HERE / "portable-gain-linear.ostfp").read_bytes()
    assert original == make_fixture(interpolation="linear", tempo_change=True)
    project = directory / "portable-gain-linear.ostfp"
    project.write_bytes(original)
    def plan_excerpt(start_tick, end_tick):
        result = subprocess.check_output([
            sys.executable, HERE / "plan-portable-gain.py", project, lane, "--source-ticks", str(start_tick), str(end_tick),
        ], timeout=30)
        assert project.read_bytes() == original
        return json.loads(result)

    plan = plan_excerpt(0, 11)
    assert plan["frames"] == 514 and plan["initialGain"] == 0.75
    assert [row["frame"] for row in plan["events"]] == [54, 55, 108, 109, 215, 216, 386, 387, 472]
    assert plan["events"][3]["frame"] + plan["events"][3]["rampFrames"] == 215
    assert plan["events"][5]["frame"] + plan["events"][5]["rampFrames"] == 386

    expected = expected_linear_samples(514)
    whole = render(library, plan, 514)
    assert whole[53 * 2] == 0.375 and whole[54 * 2] < 0.13
    assert whole == render(library, plan, 17) == render(library, plan, 215)
    maximum_error = max(abs(actual - target) for actual, target in zip(whole, expected, strict=True))
    assert maximum_error < 1e-7
    print(f"Linear gain across a tempo change matched 514 frames with Float32 error {maximum_error:.3g}.")

    clipped = plan_excerpt(3, 9)
    assert clipped["frames"] == 268 and abs(clipped["initialGain"] - 0.6875) < 1e-12
    assert [(row["frame"], row["rampFrames"]) for row in clipped["events"]] == [
        (1, 53), (54, 0), (55, 170), (225, 0), (226, 42),
    ]
    clipped_samples = render(library, clipped, 268)
    for block_frames in (1, 54, 225):
        assert clipped_samples == render(library, clipped, block_frames)
    origin = Fraction(1125, 7)
    expected = expected_linear_samples(268, origin)
    error = max(abs(actual - target) for actual, target in zip(clipped_samples, expected, strict=True))
    assert error < 1e-7
    shifted = expected_linear_samples(268, Fraction(round(origin)))
    difference = max(abs(actual - target) for actual, target in zip(clipped_samples, shifted, strict=True))
    assert difference > 1e-5
    wav_directory = directory / "linear-wav"
    wav_directory.mkdir()
    gain_path = wav_directory / "clipped-gain.json"
    gain_path.write_text(json.dumps(clipped), encoding="utf-8")
    source_wav, filtered_wav = wav_directory / "source.wav", wav_directory / "filtered.wav"
    scale = 1 << 23
    source_frame = b"".join(sample.to_bytes(3, "little", signed=True) for sample in (scale // 2, -scale // 4))
    with wave.open(str(source_wav), "wb") as audio:
        audio.setparams((2, 3, 48000, clipped["frames"], "NONE", "not compressed"))
        audio.writeframes(source_frame * clipped["frames"])
    receipt = json.loads(subprocess.check_output([
        sys.executable, GAIN / "portable_dsp_gain_plan_wav.py", library, source_wav, filtered_wav,
        "--gain-plan", gain_path, "--block-frames", "54",
    ], timeout=30))
    assert receipt["sampleBits"] == 24 and receipt["outputFrames"] == clipped["frames"]
    with wave.open(str(filtered_wav), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 48000, 268)
        pcm = audio.readframes(268)
    for offset, sample in enumerate(clipped_samples):
        integer = int.from_bytes(pcm[offset * 3:offset * 3 + 3], "little", signed=True)
        assert abs(integer - sample * scale) <= 0.5
    preview, excerpt = asyncio.run(check_exported_gain_excerpt(library, source_wav, clipped, pcm))
    assert project.read_bytes() == original
    if excerpt_evidence is not None:
        excerpt_evidence.mkdir()
        for name, path in (("gain-plan.json", gain_path), ("source.wav", source_wav), ("full-render.wav", filtered_wav),
                           ("gain-excerpt.wav", wav_directory / "gain-excerpt.wav")):
            copyfile(path, excerpt_evidence / name)
        for name, report in (("preview.json", preview), ("render.json", excerpt),
                             ("input-identities.json", preview["inputIdentities"])):
            (excerpt_evidence / name).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        files = {}
        for path in sorted(excerpt_evidence.iterdir()):
            data = path.read_bytes()
            files[path.name] = {"byteLength": len(data), "sha256": sha256(data).hexdigest()}
        capture = {
            "version": 1, "sourceProject": {"name": project.name, "sha256": sha256(original).hexdigest()},
            "library": native_binary_identity(library), "files": files,
        }
        (excerpt_evidence / "capture.json").write_text(json.dumps(capture, indent=2) + "\n", encoding="utf-8")
    print(f"Clipped linear gain matched 268 frames from exact origin 1125/7 with Float32 error {error:.3g}.")
    print("The standalone WAV tool applied the emitted plan to PCM24 without reading the OSTFP.")


def check_saved_gain_audition(library, directory, lane, inspector):
    source = HERE / "portable-gain-audition.ostfp"
    original = source.read_bytes()
    assert original == make_fixture(interpolation="linear", audition=True)
    dry, wet, bass = (directory / name for name in ("lead-dry.wav", "lead-wet.wav", "bass-dry.wav"))
    script = HERE / "render-phrase-excerpt-mcp.py"
    selection = ("--source-ticks", "0", "1920", "--sample-bits", "24")
    command = [sys.executable, script, library, source]
    for output, part in ((dry, "lead"), (bass, "bass")):
        subprocess.run([*command, output, *selection, "--part", part], check=True, capture_output=True, timeout=60)
    bass_bytes = bass.read_bytes()
    apply = [*command, wet, *selection, "--part", "lead", "--saved-gain-lane", lane]
    description = json.loads(subprocess.check_output([*apply, "--describe-output"], timeout=60))
    assert not wet.exists()
    assert "savedGainPreview" not in description
    saved = json.loads(subprocess.check_output(apply, timeout=60))
    assert saved["artifact"] == {"name": wet.name, "mediaType": "audio/wav"}
    assert description["savedGainPlan"] == saved["savedGainPlan"]
    assert list(saved["excerpt"]["tracks"]) == ["lead"]
    preview = saved["savedGainPreview"]
    identity = preview["inputIdentities"]
    assert identity["source"]["sha256"] == sha256(dry.read_bytes()).hexdigest()
    assert (identity["startFrame"], identity["frameCount"]) == (0, 90000)

    reference = directory / "lead-reference.wav"
    explicit = directory / "frame-plan.json"
    explicit.write_bytes(encode(saved["savedGainPlan"]))
    subprocess.run([sys.executable, GAIN / "portable_dsp_gain_plan_wav.py", library, dry, reference,
                    "--gain-plan", explicit, "--block-frames", "257"],
                   check=True, capture_output=True, timeout=30)
    assert wet.read_bytes() == reference.read_bytes() != dry.read_bytes()
    before_preview = set(directory.iterdir())
    preview_only = json.loads(subprocess.check_output([
        *command, *selection, "--part", "lead", "--saved-gain-lane", lane,
        "--preview-effect", "--measure-window-frames", "6000",
    ], timeout=60))
    assert preview_only["previewOnly"] is True and "artifact" not in preview_only
    assert preview_only["savedGainPlan"] == saved["savedGainPlan"]
    assert set(directory.iterdir()) == before_preview
    preview_report = preview_only["savedGainPreview"]
    assert preview_report["framesPerWindow"] == 6000 and len(preview_report["windows"]) == 15
    assert {k: v for k, v in preview_report.items() if k not in ("windows", "framesPerWindow")} == preview
    plot = directory / "lead-gain.svg"
    measured = json.loads(subprocess.check_output([
        *command, *selection, "--part", "lead", "--saved-gain-lane", lane, "--measure-with", inspector,
        "--measure-window-frames", "6000", "--measurement-svg", plot, "--include-score-clock",
    ], timeout=60))
    assert measured["savedGainPlan"] == saved["savedGainPlan"]
    assert measured["savedGainPreview"] == preview
    assert measured["audioResult"]["outputFrames"] == 90000
    windows = measured["comparison"]["windows"]
    for prefix, wav in (("before", dry), ("after", wet)):
        inspected = json.loads(subprocess.check_output([
            inspector, "--inspect", wav, "--frames-per-window", "6000",
            "--include-window-rms", "--include-window-peak-frames",
        ], timeout=30))
        for metric, key in (("PeakLinear", "peakLinear"), ("RmsLinear", "rmsLinear")):
            assert all(math.isclose(expected, observed, rel_tol=1e-12, abs_tol=0)
                       for expected, observed in zip(
                           preview[prefix + metric], (level[key] for level in inspected["levels"]), strict=True))
        for row, expected, effect_window in zip(windows, inspected["windows"], preview_report["windows"], strict=True):
            assert row[prefix + "RmsLinear"] == expected["rmsLinear"]
            assert row[prefix + "PeakFrames"] == expected["peakFrames"]
            assert (effect_window["startFrame"], effect_window["frames"]) == (row["startFrame"], row["frames"])
            assert effect_window[prefix + "PeakLinear"] == expected["peakLinear"]
            assert all(math.isclose(measured, actual, rel_tol=1e-12) for measured, actual in zip(
                effect_window[prefix + "RmsLinear"], expected["rmsLinear"], strict=True))
    assert any(row["afterRmsLinear"] != row["beforeRmsLinear"] for row in windows)
    assert [position["startFrame"] for position in measured["comparedPeakScorePositions"]] == [
        row["startFrame"] for row in windows
    ]
    ns = {"s": "http://www.w3.org/2000/svg"}
    lines = ET.parse(plot).findall(".//s:g[@data-markers='after']/s:line", ns)
    assert [int(line.attrib["data-frame"]) for line in lines] == [
        0, 1, 12857, 12858, 12859, 25714, 25715, 25716, 38571, 38572, 38573, 69428, 69429,
    ]
    assert "artifact" not in measured
    print("Gain audition compared 15 PCM24 measurement windows and 13 exact gain markers.")
    rejected = directory / "rejected.wav"
    for part, reason in ((["--part", "bass"], b"must belong to the selected audition track"),
                         ([], b"requires exactly one selected --part")):
        refused = subprocess.run([*command, rejected, *selection, *part, "--saved-gain-lane", lane],
                                 capture_output=True, timeout=45)
        assert refused.returncode != 0 and reason in refused.stderr, refused
        assert not rejected.exists()
    mutate_before_export = """
import runpy
import sys

sys.argv.pop(0)
main = runpy.run_path(sys.argv[0])["main"]
prepare = main.__globals__["prepare_saved_gain"]

def prepare_with_changed_wav(*args):
    plan, render = prepare(*args)

    def change_source(library, source, destination, **settings):
        with source.open("ab") as stream:
            stream.write(b"changed after preview")
        return render(library, source, destination, **settings)

    return plan, change_source

main.__globals__["prepare_saved_gain"] = prepare_with_changed_wav
main()
"""
    stale = subprocess.run([sys.executable, "-B", "-c", mutate_before_export, *command[1:],
                            rejected, *selection, "--part", "lead", "--saved-gain-lane", lane],
                           capture_output=True, timeout=60)
    assert stale.returncode == 1 and not stale.stdout, stale
    assert b"does not match the preview input identities" in stale.stderr and not rejected.exists(), stale
    assert source.read_bytes() == original and bass.read_bytes() == bass_bytes
    print("The lead audition matched standalone gain-plan PCM24; bass stayed dry and an unowned gain request was rejected.")


def check_audio_region_gain(library, directory, lane):
    project = HERE / "portable-gain-audio-region.ostfp"
    original = project.read_bytes()
    assert original == make_fixture(region_start=7)
    output = directory / "recording-with-gain.wav"

    def command(source, destination, region):
        return [sys.executable, HERE / "plan-portable-gain.py", source, lane, "--audio-region-id", region,
                "--library", library, "--output-wav", destination]

    result = json.loads(subprocess.check_output(command(project, output, "recording-track-clip"), timeout=35))
    assert result["audioRegionId"] == "recording-track-clip" and result["channelId"] == "recording-track"
    assert (result["sourceStartFrame"], result["timelineStartFrame"], result["timelineEndFrame"]) == (3, 375, 1125)
    assert result["gainPlan"]["initialGain"] == 0.25
    assert result["gainPlan"]["events"] == [{"frame": 375, "linearGain": 1.0, "rampFrames": 0}]
    assert result["sourceInterpolationPhase"] == "0"
    with wave.open(str(output), "rb") as wav:
        assert wav.getparams()[:4] == (2, 2, 48000, 750)
        samples = unpack("<1500h", wav.readframes(750))
    assert samples == (1024, -2048) * 375 + (4096, -8192) * 375
    before = output.read_bytes()
    duplicate = subprocess.run(command(project, output, "recording-track-clip"), capture_output=True, timeout=35)
    assert duplicate.returncode and output.read_bytes() == before

    fractional = HERE / "portable-gain-fractional-region.ostfp"
    fractional_original = fractional.read_bytes()
    assert fractional_original == make_fixture(region_start=8)
    linear = directory / "linear-region.ostfp"
    linear.write_bytes(make_fixture(region_start=8, interpolation="linear"))
    pcm24 = directory / "fractional-pcm24.ostfp"
    pcm24.write_bytes(make_fixture(region_start=8, region_width=3))
    for source, mode, width in ((fractional, "step", 2), (linear, "linear", 2), (pcm24, "step", 3)):
        out = directory / f"fractional-{mode}-{width}.wav"
        observed = json.loads(subprocess.check_output(command(source, out, "recording-track-clip"), timeout=35))
        assert (observed["timelineStartFrame"], observed["timelineEndFrame"]) == (429, 1179)
        assert (observed["exactTimelineStartFrame"], observed["exactTimelineEndFrame"],
                observed["sourceInterpolationPhase"]) == ("3000/7", "8250/7", "3/7")
        if mode == "step":
            assert observed["gainPlan"]["events"] == [
                {"frame": 321, "linearGain": 1.0, "rampFrames": 0},
                {"frame": 696, "linearGain": 0.625, "rampFrames": 0},
            ]
        with wave.open(str(out), "rb") as wav:
            assert wav.getparams()[:4] == (2, width, 48000, 750)
            raw_data = wav.readframes(750)
        pcm = [int.from_bytes(raw_data[i:i + width], sys.byteorder, signed=True)
               for i in range(0, len(raw_data), width)]
        scale = 1 if width == 2 else 256
        for frame, (left, right) in enumerate(zip(pcm[::2], pcm[1::2], strict=True)):
            absolute = 429 + frame
            tick = Fraction(absolute * 7, 375)
            phase = Fraction(3, 7) if frame < 749 else 0
            if mode == "step":
                gain = Fraction(1, 4) if absolute < 750 else 1 if absolute < 1125 else Fraction(5, 8)
            else:
                normalized = (tick / 14 if tick <= 14 else
                              1 - (tick - 14) / 14 if tick <= 21 else Fraction(1, 2))
                gain = Fraction(1, 4) + Fraction(3, 4) * normalized
            signal = (4096 + 7 * (frame + phase), -8192 + 14 * (frame + phase))
            assert all(abs(sample - raw * gain * scale) <= Fraction(1001, 2000)
                       for sample, raw in zip((left, right), signal, strict=True))

    refused_path = directory / "wrong-recording.wav"
    refused = subprocess.run(command(project, refused_path, "other-track-clip"), capture_output=True, timeout=35)
    assert refused.returncode and b"must belong to the Audio Region's channel" in refused.stderr, refused
    assert not refused_path.exists()
    assert project.read_bytes() == original and fractional.read_bytes() == fractional_original
    print("The native Audio Region rendered 750 PCM16 frames from source frame 3 and switched gain at timeline frame 750.")
    print("Fractional placement used phase 3/7 at frame 429 and held the crop's final sample. PCM16 steps and ramps and PCM24 steps matched an independent calculation.")

    changing_tempo = HERE / "portable-gain-region-tempo-change.ostfp"
    tempo_original = changing_tempo.read_bytes()
    assert tempo_original == make_fixture(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear")
    across_tempo = directory / "gain-across-tempo-change.wav"
    receipt = json.loads(subprocess.check_output(command(changing_tempo, across_tempo, "recording-track-clip"), timeout=35))
    assert (receipt["timelineStartFrame"], receipt["timelineEndFrame"]) == (54, 429)
    assert (receipt["exactTimelineStartFrame"], receipt["exactTimelineEndFrame"],
            receipt["sourceInterpolationPhase"]) == ("375/7", "3000/7", "3/7")
    # Two ramps can share the same tick-domain slope but have different slopes per sample.
    ramps = [(row["frame"], row["rampFrames"]) for row in receipt["gainPlan"]["events"] if row["rampFrames"]]
    assert ramps == [(1, 160), (162, 213)]
    with wave.open(str(across_tempo), "rb") as wav:
        assert wav.getparams()[:4] == (2, 2, 48000, 375)
        actual = unpack("=750h", wav.readframes(375))
    worst_error = 0
    for frame in range(375):
        absolute = 54 + frame
        position = absolute * 7
        tick = Fraction(position, 375) if position < 1500 else 4 + Fraction(position - 1500, 300)
        gain = Fraction(1, 4) + Fraction(3, 40) * tick
        source = frame + (Fraction(3, 7) if frame < 374 else 0)
        expected = ((4096 + 7 * source) * gain, (-8192 + 14 * source) * gain)
        error = max(abs(sample - want) for sample, want in zip(actual[2 * frame:2 * frame + 2], expected, strict=True))
        worst_error = max(worst_error, error)
    assert worst_error <= Fraction(1001, 2000)
    assert changing_tempo.read_bytes() == tempo_original
    print(f"Fractional clip through a tempo change matched 375 PCM16 frames; error at most {float(worst_error):.6f} PCM units.")

    for first, end, expected_start, expected_end, exact_start, exact_end in (
        (3, 8, 161, 386, "1125/7", "2700/7"),
        (7, 9, 343, 429, "2400/7", "3000/7"),
    ):
        cropped = directory / f"gain-ticks-{first}-{end}.wav"
        selection = [*command(changing_tempo, cropped, "recording-track-clip"), "--source-ticks", str(first), str(end)]
        exported = json.loads(subprocess.check_output(selection, timeout=35))
        assert (exported["timelineStartFrame"], exported["timelineEndFrame"]) == (expected_start, expected_end)
        assert (exported["exactTimelineStartFrame"], exported["exactTimelineEndFrame"]) == (exact_start, exact_end)
        assert exported["sourceStartFrame"] == 3
        assert exported["renderSourceStartFrame"] == 3 + expected_start - 54
        assert exported["sourceInterpolationPhase"] == "3/7"
        frames = expected_end - expected_start
        with wave.open(str(cropped), "rb") as wav:
            assert wav.getparams()[:4] == (2, 2, 48000, frames)
            cropped_samples = unpack(f"={frames * 2}h", wav.readframes(frames))
        assert cropped_samples == actual[(expected_start - 54) * 2:(expected_end - 54) * 2]

    for start_tick, end_tick in ((0, 8), (3, 10), (4, 4)):
        selection = [*command(changing_tempo, refused_path, "recording-track-clip"),
                     "--source-ticks", str(start_tick), str(end_tick)]
        refused = subprocess.run(selection, capture_output=True, timeout=35)
        assert refused.returncode and b"must lie inside the selected Audio Region" in refused.stderr, refused
        assert not refused_path.exists()
    assert changing_tempo.read_bytes() == tempo_original
    print("Selected clip ranges matched 225 and 86 frames of the whole clip exactly and rejected ranges outside the clip.")

    region_gain_db = 6.020599913279624
    gained = HERE / "portable-gain-region-level.ostfp"
    gained_original = gained.read_bytes()
    assert gained_original == make_fixture(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear",
                                           region_gain_db=region_gain_db)
    full = directory / "clip-level-full.wav"
    receipt = json.loads(subprocess.check_output(command(gained, full, "recording-track-clip"), timeout=35))
    assert receipt["gainPlan"]["regionGainDb"] == region_gain_db
    assert receipt["sourceInterpolationPhase"] == "3/7"
    with wave.open(str(full), "rb") as wav:
        assert wav.getparams()[:4] == (2, 2, 48000, 375)
        full_samples = unpack("=750h", wav.readframes(375))
    for frame in range(375):
        position = (54 + frame) * 7
        tick = Fraction(position, 375) if position < 1500 else 4 + Fraction(position - 1500, 300)
        multiplier = 2 * (Fraction(1, 4) + Fraction(3, 40) * tick)
        source = frame + (Fraction(3, 7) if frame < 374 else 0)
        raw = ((21000 + 7 * source) * multiplier, (-23000 + 14 * source) * multiplier)
        expected = [max(-32768, min(32767, sample)) for sample in raw]
        assert all(abs(result - value) <= Fraction(1001, 2000) for result, value in
                   zip(full_samples[2 * frame:2 * frame + 2], expected, strict=True))
    # The clip is above full scale before the graph. The attenuating graph must receive the full input.
    assert full_samples[0] == 13677 and full_samples[-2] == 32767 and full_samples[-1] == -32768
    selected = directory / "clip-level-selected.wav"
    selected_receipt = json.loads(subprocess.check_output([
        *command(gained, selected, "recording-track-clip"), "--source-ticks", "3", "8",
    ], timeout=35))
    assert selected_receipt["gainPlan"]["regionGainDb"] == region_gain_db
    with wave.open(str(selected), "rb") as wav:
        assert wav.getparams()[:4] == (2, 2, 48000, 225)
        selected_samples = unpack("=450h", wav.readframes(225))
    assert selected_samples == full_samples[107 * 2:332 * 2]
    assert gained.read_bytes() == gained_original
    print("The saved +6.02 dB clip gain fed the graph without interim clipping; the 225-frame selection matched the full render.")

    faded = HERE / "portable-gain-region-fades.ostfp"
    faded_original = faded.read_bytes()
    fixture = {"region_start": 1, "region_ticks": 8, "tempo_change": True, "interpolation": "linear"}
    assert faded_original == make_fixture(**fixture, fades=(4, 3))
    full = directory / "clip-fades-full.wav"
    receipt = json.loads(subprocess.check_output(command(faded, full, "recording-track-clip"), timeout=35))
    assert (receipt["gainPlan"]["regionFadeInTicks"], receipt["gainPlan"]["regionFadeOutTicks"]) == (4, 3)
    assert (receipt["timelineStartFrame"], receipt["timelineEndFrame"]) == (54, 429)
    with wave.open(str(full), "rb") as wav:
        assert wav.getparams()[:4] == (2, 2, 48000, 375)
        full_samples = unpack("=750h", wav.readframes(375))
    for frame in range(375):
        position = (54 + frame) * 7
        tick = Fraction(position, 375) if position < 1500 else 4 + Fraction(position - 1500, 300)
        fade = min((tick - 1) / 4, 1, (9 - tick) / 3)
        source = frame + (Fraction(3, 7) if frame < 374 else 0)
        gain = (Fraction(1, 4) + Fraction(3, 40) * tick) * fade
        expected = ((4096 + 7 * source) * gain, (-8192 + 14 * source) * gain)
        assert all(abs(sample - value) <= Fraction(1001, 2000) for sample, value in
                   zip(full_samples[2 * frame:2 * frame + 2], expected, strict=True))
    selected = directory / "clip-fades-selected.wav"
    subrange = [*command(faded, selected, "recording-track-clip"), "--source-ticks", "3", "8"]
    measured = json.loads(subprocess.check_output(subrange, timeout=35))
    assert (measured["timelineStartFrame"], measured["timelineEndFrame"]) == (161, 386)
    with wave.open(str(selected), "rb") as wav:
        assert wav.getparams()[:4] == (2, 2, 48000, 225)
        selected_samples = unpack("=450h", wav.readframes(225))
    assert selected_samples == full_samples[214:664] and selected_samples[0] != 0
    invalid = directory / "clip-fades-overlap.ostfp"
    invalid.write_bytes(make_fixture(**fixture, fades=(5, 4)))
    refused = subprocess.run(command(invalid, refused_path, "recording-track-clip"), capture_output=True, timeout=35)
    assert refused.returncode and b"fade" in refused.stderr.lower(), refused
    assert not refused_path.exists() and faded.read_bytes() == faded_original
    print("The original Tick fades matched all 375 frames, including the tempo change and the 225-frame subrange.")

    for side, ticks, frames, region_end, audible_end in (
        ("short-timeline", 13, 696, "1125", "1125"), ("short-crop", 15, 750, "8625/7", "8250/7"),
    ):
        package = HERE / f"portable-gain-region-{side}.ostfp"
        original = package.read_bytes()
        assert original == make_fixture(region_start=8, region_ticks=ticks, fades=(4, 3))
        whole = directory / f"clip-{side}.wav"
        receipt = json.loads(subprocess.check_output(command(package, whole, "recording-track-clip"), timeout=35))
        assert (receipt["timelineStartFrame"], receipt["timelineEndFrame"]) == (429, 429 + frames)
        assert receipt["exactRegionEndFrame"] == region_end and receipt["exactTimelineEndFrame"] == audible_end
        assert receipt["exactSourceCropEndFrame"] == "8250/7"
        with wave.open(str(whole), "rb") as wav:
            assert wav.getparams()[:4] == (2, 2, 48000, frames)
            full_samples = unpack(f"={2 * frames}h", wav.readframes(frames))
        for frame in range(frames):
            tick = Fraction((429 + frame) * 7, 375)
            fade = min((tick - 8) / 4, 1, (8 + ticks - tick) / 3)
            gain = Fraction(1, 4) if tick < 14 else 1 if tick < 21 else Fraction(5, 8)
            source = frame + (Fraction(3, 7) if frame < 749 else 0)
            expected = ((4096 + 7 * source) * gain * fade, (-8192 + 14 * source) * gain * fade)
            assert all(abs(sample - value) <= Fraction(1001, 2000) for sample, value in
                       zip(full_samples[2 * frame:2 * frame + 2], expected, strict=True))
        if side == "short-crop":
            selected = directory / "clip-up-to-crop-end.wav"
            request = command(package, selected, "recording-track-clip")
            clipped = json.loads(subprocess.check_output([*request, "--source-ticks", "21", "23"], timeout=35))
            assert clipped["exactTimelineEndFrame"] == "8250/7"
            with wave.open(str(selected), "rb") as wav:
                assert wav.getparams()[:4] == (2, 2, 48000, 54)
                assert unpack("=108h", wav.readframes(54)) == full_samples[-108:]
            request = command(package, refused_path, "recording-track-clip")
            refused = subprocess.run([*request, "--source-ticks", "22", "23"], capture_output=True, timeout=35)
            assert refused.returncode and b"contains no native source frames" in refused.stderr, refused
            assert not refused_path.exists()
        assert package.read_bytes() == original
    print("Native clips stopped at 696 frames on the shorter timeline and at 750 on the shorter crop, with original fades.")


def check_audio_track_gain(library, directory, lane):
    project = HERE / "portable-gain-audio-track-mix.ostfp"
    original = project.read_bytes()
    assert original == make_fixture(region_start=7, region_gain_db=6.020599913279624, track_mix=True)

    def command(channel, first, last, output, source=project):
        return [sys.executable, HERE / "plan-portable-gain.py", source, lane, "--audio-track-id", channel,
                "--source-ticks", str(first), str(last), "--library", library, "--output-wav", output]

    def samples(wav_path, frames):
        with wave.open(str(wav_path), "rb") as wav:
            assert wav.getparams()[:4] == (2, 3, 48000, frames)
            data = wav.readframes(frames)
        return [int.from_bytes(data[i:i + 3], sys.byteorder, signed=True) for i in range(0, len(data), 3)]

    output = directory / "mix-before-fader.wav"
    report = json.loads(subprocess.check_output(command("recording-track", 0, 42, output), timeout=40))
    assert report["audioRegionIds"] == ["recording-track-clip", "overlap", "after-gap"]
    assert (report["timelineStartFrame"], report["timelineEndFrame"]) == (0, 2250)
    assert "clipSpans" not in report
    full_plan = json.loads(subprocess.check_output([*command("recording-track", 0, 42, output)[:-2], "--check-mix"], timeout=40))
    assert full_plan["uncoveredTimelineFrameRanges"] == [[0, 375], [1500, 1875]]
    silent_plan = json.loads(subprocess.check_output([*command("recording-track", 28, 35, output)[:-2], "--check-mix"], timeout=40))
    assert silent_plan["uncoveredTimelineFrameRanges"] == [[1500, 1875]] and not silent_plan["audioRegionIds"]
    assert silent_plan["clipSpans"] == [{"audioRegionId": "muted-on-track", "sourceAssetId": "recording", "state": "muted"}]
    observed = samples(output, 2250)
    for frame in range(2250):
        tick = Fraction(frame * 7, 375)
        mix = 2 if 375 <= frame < 1125 else 0
        if 750 <= frame < 1500:
            mix += 4 * min(1, (tick - 14) / 4)
        if 1875 <= frame < 2250:
            mix += 1
        gain = Fraction(1, 4) if frame < 750 else Fraction(5, 8) if frame < 1125 else 1
        expected = (256 * 4096 * mix * gain, 256 * -8192 * mix * gain)
        assert all(abs(value - sample) <= 1 for value, sample in
                   zip(observed[2 * frame:2 * frame + 2], expected, strict=True)), frame
    assert observed[2 * 1000 + 1] == -7864320  # The pre-device sum exceeds full scale at this frame.
    assert not any(observed[2 * 1500:2 * 1875])
    selection = directory / "mix-selection.wav"
    selected = json.loads(subprocess.check_output(command("recording-track", 10, 24, selection), timeout=40))
    assert selected["audioRegionIds"] == ["recording-track-clip", "overlap"]
    assert (selected["timelineStartFrame"], selected["timelineEndFrame"]) == (536, 1286)
    assert samples(selection, 750) == observed[2 * 536:2 * 1286]
    no_match = directory / "wrong-audio-track.wav"
    denied = subprocess.run(command("other-track", 0, 42, no_match), capture_output=True, timeout=30)
    assert denied.returncode and b"must belong to the selected Audio Track" in denied.stderr, denied
    assert not no_match.exists() and project.read_bytes() == original
    print("The Audio Track mixed overlapping clips before device gain, preserved a 375-frame gap, and matched the 750-frame slice.")

    centered = directory / "mix-centered-post.wav"
    centered_report = json.loads(subprocess.check_output([
        *command("recording-track", 0, 42, centered), "--post-fader",
    ], timeout=40))
    assert centered_report["tapPoint"] == "postFader" and centered_report["channelPan"] == 0
    assert centered.read_bytes() == output.read_bytes()

    controlled = HERE / "portable-gain-audio-track-controls.ostfp"
    controlled_original = controlled.read_bytes()
    controls = (-6.020599913279624, 0.5)
    assert controlled_original == make_fixture(region_start=7, region_gain_db=6.020599913279624, track_mix=True,
                                                track_controls=controls)
    pre, post = directory / "controlled-pre.wav", directory / "controlled-post.wav"
    pre_report = json.loads(subprocess.check_output(command("recording-track", 0, 42, pre, controlled), timeout=40))
    post_report = json.loads(subprocess.check_output([
        *command("recording-track", 0, 42, post, controlled), "--post-fader",
    ], timeout=40))
    assert pre_report["tapPoint"] == "preFader" and post_report["tapPoint"] == "postFader"
    assert (post_report["channelGainDb"], post_report["channelPan"]) == controls
    assert post_report["gainPlan"] == pre_report["gainPlan"]
    before, after = samples(pre, 2250), samples(post, 2250)
    for frame in range(2250):
        tick = Fraction(frame * 7, 375)
        mix = 2 if 375 <= frame < 1125 else 0
        if 750 <= frame < 1500:
            mix += 6 * min(1, (tick - 14) / 4)
        if 1875 <= frame < 2250:
            mix += 1
        gain = Fraction(1, 4) if frame < 750 else Fraction(5, 8) if frame < 1125 else 1
        dry = (256 * 4096 * mix * gain, 256 * -8192 * mix * gain)
        expected_pre = [max(-8388608, min(8388607, value)) for value in dry]
        expected_post = (dry[0] / 4, dry[1] / 2)
        for output_samples, expected in ((before, expected_pre), (after, expected_post)):
            assert all(abs(value - sample) <= 1 for value, sample in
                       zip(output_samples[2 * frame:2 * frame + 2], expected, strict=True)), frame
    assert before[2 * 1200 + 1] == -8388608 and after[2 * 1200 + 1] == -6291456
    post_selection = directory / "controlled-post-selection.wav"
    subprocess.check_output([*command("recording-track", 10, 24, post_selection, controlled), "--post-fader"], timeout=40)
    assert samples(post_selection, 750) == after[2 * 536:2 * 1286]
    assert controlled.read_bytes() == controlled_original
    print("Post-fader PCM24 matched static stereo balance, centered parity and the 750-frame slice without pre-fader clipping.")

    automated = HERE / "portable-gain-audio-track-automation.ostfp"
    automated_original = automated.read_bytes()
    assert automated_original == make_fixture(region_start=1, region_ticks=8, tempo_change=True,
                                               interpolation="linear", automate_track=True)
    pre, post = directory / "automated-pre.wav", directory / "automated-post.wav"
    pre_report = json.loads(subprocess.check_output(command("recording-track", 1, 9, pre, automated), timeout=40))
    post_report = json.loads(subprocess.check_output([
        *command("recording-track", 1, 9, post, automated), "--post-fader",
    ], timeout=40))
    assert post_report["channelAutomationLaneIds"] == ["channel-gainDb", "channel-pan", "channel-mute"]
    assert pre_report["gainPlan"] == post_report["gainPlan"]
    pre_sample, post_sample = samples(pre, 375), samples(post, 375)
    for i in range(375):
        frame = i + 54
        position = frame * 7
        tick = Fraction(position, 375) if position < 1500 else 4 + Fraction(position - 1500, 300)
        phase = Fraction(3, 7) if i < 374 else 0
        raw_gain = Fraction(1, 4) + Fraction(3, 40) * tick
        raw = (256 * (4096 + 7 * (i + phase)) * raw_gain, 256 * (-8192 + 14 * (i + phase)) * raw_gain)
        assert all(abs(a - b) <= 1 for a, b in zip(pre_sample[2 * i:2 * i + 2], raw, strict=True)), frame
        if tick < 2 or 7 <= tick < 8:
            expected = (0, 0)
        else:
            fader = 2 ** float(min(1, (tick - 6) / 4)) if tick < 6 else 1
            balance = float(max(Fraction(-1, 2), min(Fraction(1, 2), (tick - 3) / 5 - Fraction(1, 2))))
            expected = (raw[0] * fader * (1 - max(0, balance)), raw[1] * fader * (1 + min(0, balance)))
        assert all(abs(a - b) <= 1 for a, b in zip(post_sample[2 * i:2 * i + 2], expected, strict=True)), frame
    assert pre_sample[0] != 0 and post_sample[0] == 0
    assert post_sample[2 * (343 - 54)] == 0 and post_sample[2 * (386 - 54)] != 0
    selected = directory / "automated-post-selection.wav"
    subprocess.check_output([*command("recording-track", 3, 8, selected, automated), "--post-fader"], timeout=40)
    assert all(abs(a - b) <= 1 for a, b in zip(samples(selected, 225), post_sample[214:664], strict=True))
    assert automated.read_bytes() == automated_original
    print("Automated fader, pan and mute matched their Score clock while the pre-fader export retained the device output.")

    send_project = HERE / "portable-gain-audio-track-sends.ostfp"
    send_original = send_project.read_bytes()
    assert send_original == make_fixture(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear",
                                          automate_track=True, send_preview=True)
    buffers = {}
    for send_id, tap in (("cue-pre", "preFader"), ("cue-post", "postFader"), ("cue-off", "preFader")):
        sent = directory / f"{send_id}.wav"
        report = json.loads(subprocess.check_output([
            *command("recording-track", 1, 9, sent, send_project), "--send-id", send_id,
        ], timeout=40))
        assert (report["sendId"], report["tapPoint"], report["targetChannelId"], report["directOutputChannelId"]) == (
            send_id, tap, "cue-bus", "master",
        )
        expected_lanes = ["cue-pre-gainDb", "cue-pre-enabled"] if send_id == "cue-pre" else []
        assert report["sendAutomationLaneIds"] == expected_lanes
        buffers[send_id] = samples(sent, 375)
    for i in range(375):
        position = (i + 54) * 7
        tick = Fraction(position, 375) if position < 1500 else 4 + Fraction(position - 1500, 300)
        if 3 <= tick < 5 or 6 <= tick < 7 or tick >= 8:
            phase = Fraction(3, 7) if i < 374 else 0
            gain = (Fraction(1, 4) + Fraction(3, 40) * tick) * 2 ** float(min(0, (tick - 8) / 5))
            expected = (256 * (4096 + 7 * (i + phase)) * gain, 256 * (-8192 + 14 * (i + phase)) * gain)
        else:
            expected = (0, 0)
        assert all(abs(a - b) <= 1 for a, b in zip(buffers["cue-pre"][2 * i:2 * i + 2], expected, strict=True))
    assert all(abs(a - b / 2) <= 1 for a, b in zip(buffers["cue-post"], post_sample, strict=True))
    assert not any(buffers["cue-off"])
    subsection = directory / "cue-pre-selection.wav"
    subprocess.check_output([
        *command("recording-track", 3, 8, subsection, send_project), "--send-id", "cue-pre",
    ], timeout=40)
    assert all(abs(a - b) <= 1 for a, b in zip(samples(subsection, 225), buffers["cue-pre"][214:664], strict=True))
    direct = directory / "send-project-direct.wav"
    subprocess.check_output([*command("recording-track", 1, 9, direct, send_project), "--post-fader"], timeout=40)
    assert direct.read_bytes() == post.read_bytes()
    denied = subprocess.run([*command("recording-track", 1, 9, no_match, send_project), "--send-id", "missing"],
                            capture_output=True, timeout=35)
    assert denied.returncode and b"saved Send on the selected Audio Track" in denied.stderr, denied
    assert not no_match.exists() and send_project.read_bytes() == send_original
    print("Saved Sends retained the pre/post tap, automated enable and gain, and separate direct output across 375 frames.")

    combined = directory / "cue-bus-input.wav"
    report = json.loads(subprocess.check_output([
        *command("recording-track", 1, 9, combined, send_project), "--send-bus-id", "cue-bus",
    ], timeout=40))
    assert (report["tapPoint"], report["targetChannelId"], report["directOutputChannelId"]) == (
        "busInput", "cue-bus", "master",
    )
    assert [(row["sendId"], row["tapPoint"]) for row in report["sends"]] == [
        ("cue-pre", "preFader"), ("cue-post", "postFader"), ("cue-off", "preFader"),
    ]
    combined_samples = samples(combined, 375)
    for i in range(375):
        position = (i + 54) * 7
        tick = Fraction(position, 375) if position < 1500 else 4 + Fraction(position - 1500, 300)
        phase = Fraction(3, 7) if i < 374 else 0
        raw_gain = Fraction(1, 4) + Fraction(3, 40) * tick
        raw = (256 * (4096 + 7 * (i + phase)) * raw_gain, 256 * (-8192 + 14 * (i + phase)) * raw_gain)
        if tick < 2 or 7 <= tick < 8:
            expected = (0, 0)
        else:
            pre_gain = 2 ** float((tick - 8) / 5) if 3 <= tick < 5 or 6 <= tick < 7 else int(tick >= 8)
            fader = 2 ** float((tick - 6) / 4) if tick < 6 else 1
            balance = float(max(Fraction(-1, 2), min(Fraction(1, 2), (tick - 3) / 5 - Fraction(1, 2))))
            expected = (raw[0] * (pre_gain + fader * (1 - max(0, balance)) / 2),
                        raw[1] * (pre_gain + fader * (1 + min(0, balance)) / 2))
        assert all(abs(value - target) <= 1 for value, target in
                   zip(combined_samples[2 * i:2 * i + 2], expected, strict=True)), i
    selected_mix = directory / "cue-bus-input-selection.wav"
    subprocess.check_output([
        *command("recording-track", 3, 8, selected_mix, send_project), "--send-bus-id", "cue-bus",
    ], timeout=40)
    assert all(abs(a - b) <= 1 for a, b in zip(samples(selected_mix, 225), combined_samples[214:664], strict=True))
    denied = subprocess.run([*command("recording-track", 1, 9, no_match, send_project), "--send-bus-id", "master"],
                            capture_output=True, timeout=35)
    assert denied.returncode and b"no saved Sends to the target Bus" in denied.stderr, denied
    assert not no_match.exists() and send_project.read_bytes() == send_original
    print("Combined Sends matched 375 frames before PCM conversion, including mute, a disabled Send, and the 225-frame slice.")


def check_multi_source_bus(library, directory, lane):
    project = HERE / "portable-gain-multi-source-bus.ostfp"
    original = project.read_bytes()
    assert original == make_fixture(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear",
                                    automate_track=True, send_preview=True, multi_source=True)
    command = [sys.executable, HERE / "plan-portable-gain.py", project, "--bus-mix-id", "cue-bus",
               "--bus-source", "recording-track", lane, "--bus-source", "other-track", "secondary-envelope",
               "--library", library]
    output = directory / "multi-source-cue-bus.wav"
    report = json.loads(subprocess.check_output([*command, "--source-ticks", "1", "100", "--output-wav", output], timeout=40))
    assert report["targetChannelId"] == "cue-bus" and report["tapPoint"] == "busInput"
    assert (report["timelineStartFrame"], report["timelineEndFrame"]) == (54, 4329)
    assert [(row["channelId"], row["gainPlan"]["deviceId"]) for row in report["sources"]] == [
        ("recording-track", "lead-gain"), ("other-track", "secondary-gain"),
    ]

    def pcm(path, frames):
        with wave.open(str(path), "rb") as wav:
            assert wav.getparams()[:4] == (2, 3, 48000, frames)
            data = wav.readframes(frames)
        return [int.from_bytes(data[i:i + 3], sys.byteorder, signed=True) for i in range(0, len(data), 3)]

    actual = pcm(output, 4275)
    for frame in range(54, 4329):
        position = frame * 7
        tick = Fraction(position, 375) if position < 1500 else 4 + Fraction(position - 1500, 300)
        expected = [0.0, 0.0]
        if frame < 429:
            phase = Fraction(3, 7) if frame < 428 else 0
            source = frame - 54 + phase
            if 2 <= tick < 7 or tick >= 8:
                pre = 2 ** float((tick - 8) / 5) if 3 <= tick < 5 or 6 <= tick < 7 else int(tick >= 8)
                fader = 2 ** float(min(0, (tick - 6) / 4))
                pan = float(max(Fraction(-1, 2), min(Fraction(1, 2), (tick - 3) / 5 - Fraction(1, 2))))
                gain = Fraction(1, 4) + Fraction(3, 40) * tick
                expected = [256 * (4096 + 7 * source) * gain * (pre + fader * (1 - max(0, pan)) / 2),
                            256 * (-8192 + 14 * source) * gain * (pre + fader * (1 + min(0, pan)) / 2)]
        if frame < 429 or 3986 <= frame < 4329:
            source = (frame - 54 + (Fraction(3, 7) if frame < 428 else 0) if frame < 429
                      else frame - 3986 + Fraction(2, 7))
            gain = Fraction(3, 4) if tick < 2 else Fraction(7, 16) + Fraction(9, 16) * (tick - 2) / 98
            expected[0] += 256 * (4096 + 7 * source) * gain / 4
            expected[1] += 256 * (-8192 + 14 * source) * gain / 4
        index = 2 * (frame - 54)
        assert all(abs(a - b) <= 1 for a, b in zip(actual[index:index + 2], expected, strict=True)), frame
    assert not any(actual[750:2 * (3986 - 54)]) and actual[8192] != 0
    selected = directory / "multi-source-selection.wav"
    subprocess.check_output([*command, "--source-ticks", "3", "8", "--output-wav", selected], timeout=40)
    assert all(abs(a - b) <= 1 for a, b in zip(pcm(selected, 225), actual[214:664], strict=True))
    rejected = directory / "duplicate-bus-source.wav"
    duplicate = subprocess.run([*command, "--bus-source", "other-track", "secondary-envelope",
                                "--source-ticks", "1", "9", "--output-wav", rejected], capture_output=True, timeout=35)
    assert duplicate.returncode and b"Select each Audio Track once" in duplicate.stderr, duplicate
    wrong_lane = [lane if token == "secondary-envelope" else token for token in command]
    denied = subprocess.run([*wrong_lane, "--source-ticks", "1", "9", "--output-wav", rejected],
                            capture_output=True, timeout=35)
    assert denied.returncode and b"must belong to the selected Audio Track" in denied.stderr, denied
    assert not rejected.exists() and project.read_bytes() == original
    print("Two independent gain processors matched 4275 Bus input frames, including a gap, an active block boundary and a 225-frame slice.")

    direct_project = HERE / "portable-gain-bus-direct.ostfp"
    direct_original = direct_project.read_bytes()
    assert direct_original == make_fixture(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear",
                                           automate_track=True, send_preview=True, multi_source=True, direct_bus=True)
    direct_command = [sys.executable, HERE / "plan-portable-gain.py", direct_project, "--library", library,
                      "--source-ticks", "1", "100"]
    direct_options = ["--bus-mix-id", "cue-bus", "--bus-direct-source", "recording-track", lane]
    reference_wav, direct_wav, mixed_wav = (directory / name for name in ("track-post.wav", "bus-direct.wav", "bus-both.wav"))
    subprocess.check_output([*direct_command, lane, "--audio-track-id", "recording-track", "--post-fader",
                             "--output-wav", reference_wav], timeout=40)
    subprocess.check_output([*direct_command, *direct_options, "--output-wav", direct_wav], timeout=40)
    assert direct_wav.read_bytes() == reference_wav.read_bytes()
    send_options = ["--bus-source", "recording-track", lane, "--bus-source", "other-track", "secondary-envelope"]
    report = json.loads(subprocess.check_output([*direct_command, *direct_options, *send_options,
                                                 "--output-wav", mixed_wav], timeout=40))
    recording, other = report["sources"]
    assert len(recording["sends"]) == 3 and recording["directOutput"]["tapPoint"] == "postFader"
    assert "directOutput" not in other and other["channelId"] == "other-track"
    assert all(abs(mixed - sent - routed) <= 1 for mixed, sent, routed in
               zip(pcm(mixed_wav, 4275), actual, pcm(direct_wav, 4275), strict=True))
    for selections, message in (
        (["--bus-direct-source", "other-track", "secondary-envelope"], b"no saved direct output"),
        ([*send_options, "--bus-direct-source", "recording-track", "secondary-envelope"], b"same saved gain lane"),
    ):
        result = subprocess.run([*direct_command, "--bus-mix-id", "cue-bus", *selections,
                                 "--output-wav", rejected], capture_output=True, timeout=40)
        assert result.returncode and message in result.stderr and not rejected.exists(), result
    assert direct_project.read_bytes() == direct_original
    print("The direct Bus route matched the post-fader track exactly. Its sum with Sends matched all 4275 frames.")

    muted = directory / "muted-bus-output.wav"
    subprocess.check_output([*command, "--post-fader", "--source-ticks", "1", "100", "--output-wav", muted], timeout=40)
    assert any(actual) and not any(pcm(muted, 4275))
    automated = HERE / "portable-gain-bus-output.ostfp"
    original = automated.read_bytes()
    assert original == make_fixture(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear",
                                    automate_track=True, send_preview=True, multi_source=True, automate_bus=True)
    command = [automated if argument == project else argument for argument in command]
    output = directory / "automated-bus-output.wav"
    report = json.loads(subprocess.check_output([*command, "--post-fader", "--source-ticks", "1", "100",
                                                 "--output-wav", output], timeout=40))
    assert report["tapPoint"] == "busOutput" and report["outputChannelId"] == "master"
    assert set(report["channelAutomationLaneIds"]) == {"bus-gainDb", "bus-pan", "bus-mute"}
    processed = pcm(output, 4275)
    for frame in range(54, 4329):
        tick = Fraction(frame * 7, 375) if frame * 7 < 1500 else 4 + Fraction(frame * 7 - 1500, 300)
        progress = float(min(1, max(0, (tick - 2) / 4)))
        gain = 4 ** (progress - 1) if 2 <= tick < 7 or tick >= 96 else 0
        pan = 0.5 - progress
        i = 2 * (frame - 54)
        assert abs(processed[i] - actual[i] * gain * (1 - max(0, pan))) <= 1.5, frame
        assert abs(processed[i + 1] - actual[i + 1] * gain * (1 + min(0, pan))) <= 1.5, frame
    first_unmuted = 2 * (108 - 54)  # First integer frame at or after Source Tick 2.
    assert not any(processed[:first_unmuted]) and any(processed[first_unmuted:600]) and any(processed[-100:])
    assert automated.read_bytes() == original
    print("Bus output matched saved fader, pan and mute across the tempo change. Muting the Bus left its input audible.")

    bus_project = HERE / "portable-gain-bus-device.ostfp"
    original = bus_project.read_bytes()
    assert original == make_fixture(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear",
                                    automate_track=True, send_preview=True, multi_source=True, automate_bus=True,
                                    bus_device=True)
    command = [bus_project if argument == automated else argument for argument in command]
    device_output = directory / "bus-device-output.wav"
    options = ["--source-ticks", "1", "100", "--output-wav", device_output]
    for flags, tap_name, expected in (([], "busPreFader", actual), (["--post-fader"], "busOutput", processed)):
        report = json.loads(subprocess.check_output([*command, *flags, "--bus-gain-lane", "cue-envelope", *options], timeout=40))
        assert report["tapPoint"] == tap_name and report["busGainPlan"]["deviceId"] == "cue-gain"
        measured = pcm(device_output, 4275)
        for frame in range(54, 4329):
            gain = 0.75 if frame < 215 else 0.25 if frame < 4158 else 1
            i = 2 * (frame - 54)
            assert all(abs(measured[j] - expected[j] * gain) <= 1.5 for j in (i, i + 1)), frame
        device_output.unlink()
    for flags, message in ((["--post-fader"], b"--bus-gain-lane"),
                           (["--bus-gain-lane", lane], b"must belong to the selected Bus")):
        result = subprocess.run([*command, *flags, *options], capture_output=True, timeout=40)
        assert result.returncode and message in result.stderr and not device_output.exists(), result
    assert bus_project.read_bytes() == original
    print("The saved Bus device matched 4275 frames before and after the fader, with two gain steps on the Score clock.")

    master_project = HERE / "portable-gain-bus-master.ostfp"
    original = master_project.read_bytes()
    fixture_settings = dict(region_start=1, region_ticks=8, tempo_change=True, interpolation="linear",
                            automate_track=True, send_preview=True, multi_source=True, automate_bus=True,
                            bus_device=True, direct_bus=True, automate_master=True)
    assert original == make_fixture(**fixture_settings)
    command = [master_project if argument == bus_project else argument for argument in command]
    command.extend(["--bus-direct-source", "recording-track", lane, "--bus-gain-lane", "cue-envelope"])
    bus_wav, master_wav = directory / "bus-before-master.wav", directory / "saved-master.wav"
    subprocess.check_output([*command, "--post-fader", "--source-ticks", "1", "100", "--output-wav", bus_wav], timeout=40)
    options = ["--master-output", "--source-ticks", "1", "100", "--output-wav", master_wav]
    report = json.loads(subprocess.check_output([*command, *options], timeout=40))
    assert report["tapPoint"] == "masterOutput" and report["masterChannelId"] == "master"
    assert set(report["masterMixer"]["channelAutomationLaneIds"]) == {"master-gainDb", "master-pan", "master-mute"}
    bus_samples, master_samples = pcm(bus_wav, 4275), pcm(master_wav, 4275)
    for frame in range(54, 4329):
        tick = Fraction(frame * 7, 375) if frame < 215 else 4 + Fraction(frame * 7 - 1500, 300)
        progress = float(min(1, max(0, (tick - 2) / 4)))
        gain = 0 if 5 <= tick < 99 else 2 ** (progress - 1)
        pan = 0.5 - progress
        i = 2 * (frame - 54)
        assert abs(master_samples[i] - bus_samples[i] * gain * (1 - max(0, pan))) <= 1.5, frame
        assert abs(master_samples[i + 1] - bus_samples[i + 1] * gain * (1 + min(0, pan))) <= 1.5, frame
    assert any(master_samples[:400]) and any(bus_samples[-140:-90]) and not any(master_samples[-140:-90])
    assert any(master_samples[-60:]) and master_project.read_bytes() == original
    nested = directory / "nested-bus.ostfp"
    nested.write_bytes(make_fixture(**fixture_settings, nested_bus=True))
    nested_command = [nested if argument == master_project else argument for argument in command]
    master_wav.unlink()
    result = subprocess.run([*nested_command, *options], capture_output=True, timeout=40)
    assert result.returncode and b"must route directly to the master channel" in result.stderr and not master_wav.exists(), result
    print("The selected Bus matched 4275 master frames with independently evaluated master controls and rejected an intervening Bus.")

    two_buses = HERE / "portable-gain-master-two-buses.ostfp"
    original = two_buses.read_bytes()
    assert original == make_fixture(**fixture_settings, second_master_bus=True)
    base = [sys.executable, HERE / "plan-portable-gain.py", two_buses, "--library", library, "--source-ticks", "1", "100"]
    return_wav = directory / "return-before-master.wav"
    subprocess.check_output([*base, "--bus-mix-id", "return-bus", "--bus-source", "other-track", "secondary-envelope",
                             "--bus-gain-lane", "return-envelope", "--post-fader", "--output-wav", return_wav], timeout=40)
    cue_routes = ["--master-bus-source", "cue-bus", "recording-track", lane, "--master-bus-source", "cue-bus",
                  "other-track", "secondary-envelope", "--master-bus-direct-source", "cue-bus", "recording-track", lane,
                  "--master-bus-gain-lane", "cue-bus", "cue-envelope"]
    return_routes = ["--master-bus-source", "return-bus", "other-track", "secondary-envelope",
                     "--master-bus-gain-lane", "return-bus", "return-envelope"]
    multi = directory / "two-buses-master.wav"
    report = json.loads(subprocess.check_output([*base, *cue_routes, *return_routes, "--master-output",
                                                 "--output-wav", multi], timeout=40))
    assert report["tapPoint"] == "masterOutput" and report["masterChannelId"] == "master"
    assert [(bus["targetChannelId"], bus["busGainPlan"]["deviceId"]) for bus in report["buses"]] == [
        ("cue-bus", "cue-gain"), ("return-bus", "return-gain"),
    ]
    return_samples, mix_samples = pcm(return_wav, 4275), pcm(multi, 4275)
    for frame in range(54, 4329):
        tick = Fraction(frame * 7, 375) if frame < 215 else 4 + Fraction(frame * 7 - 1500, 300)
        progress = float(min(1, max(0, (tick - 2) / 4)))
        gain = 0 if 5 <= tick < 99 else 2 ** (progress - 1)
        pan = 0.5 - progress
        i = 2 * (frame - 54)
        assert abs(mix_samples[i] - (bus_samples[i] + return_samples[i]) * gain * (1 - max(0, pan))) <= 1.5, frame
        assert abs(mix_samples[i + 1] - (bus_samples[i + 1] + return_samples[i + 1]) * gain * (1 + min(0, pan))) <= 1.5, frame
    reversed_mix = directory / "reversed-buses-master.wav"
    subprocess.check_output([*base, *return_routes, *cue_routes, "--master-output", "--output-wav", reversed_mix], timeout=40)
    assert reversed_mix.read_bytes() == multi.read_bytes() and two_buses.read_bytes() == original
    result = subprocess.run([*base, *cue_routes, "--master-bus-gain-lane", "return-bus", "return-envelope", "--master-output",
                             "--output-wav", rejected], capture_output=True, timeout=40)
    assert result.returncode and b"one gain lane for each included Bus" in result.stderr and not rejected.exists(), result
    print("Two processed Buses matched 4275 master frames and produced identical WAVs in either selection order.")

    nested_buses = HERE / "portable-gain-nested-buses.ostfp"
    original = nested_buses.read_bytes()
    assert original == make_fixture(**fixture_settings, second_master_bus=True, return_to_cue=True)
    base = [nested_buses if argument == two_buses else argument for argument in base]
    cue_local_wav = directory / "cue-local.wav"
    subprocess.check_output([*base, "--bus-mix-id", "cue-bus", "--bus-source", "recording-track", lane,
                             "--bus-direct-source", "recording-track", lane, "--bus-gain-lane", "cue-envelope",
                             "--post-fader", "--output-wav", cue_local_wav], timeout=40)
    local = pcm(cue_local_wav, 4275)
    parent_options = ["--master-bus-gain-lane", "cue-bus", "cue-envelope"]
    local_routes = ["--master-bus-source", "cue-bus", "recording-track", lane,
                    "--master-bus-direct-source", "cue-bus", "recording-track", lane]
    for include_local in (True, False):
        nested_mix = directory / f"nested-master-{include_local}.wav"
        report = json.loads(subprocess.check_output([*base, *(local_routes if include_local else []), *return_routes,
                                                     *parent_options, "--master-output", "--output-wav", nested_mix], timeout=40))
        child, parent = report["buses"]
        assert (child["targetChannelId"], child["outputChannelId"]) == ("return-bus", "cue-bus")
        assert parent["upstreamBusIds"] == ["return-bus"] and bool(parent["sources"]) == include_local
        mixed = pcm(nested_mix, 4275)
        if include_local:
            nested_reference = mixed
        for frame in range(54, 4329):
            tick = Fraction(frame * 7, 375) if frame < 215 else 4 + Fraction(frame * 7 - 1500, 300)
            progress = float(min(1, max(0, (tick - 2) / 4)))
            master_gain = 0 if 5 <= tick < 99 else 2 ** (progress - 1)
            parent_gain = (0.75 if frame < 215 else 0.25 if frame < 4158 else 1)
            parent_gain *= 4 ** (progress - 1) if 2 <= tick < 7 or tick >= 96 else 0
            pan = 0.5 - progress
            i = 2 * (frame - 54)
            for j, balance in enumerate((1 - max(0, pan), 1 + min(0, pan)), i):
                parent_sample = return_samples[j] * parent_gain * balance + (local[j] if include_local else 0)
                assert abs(mixed[j] - parent_sample * master_gain * balance) <= 2, frame
    assert nested_buses.read_bytes() == original
    print("The child Bus reached the master through its parent with and without explicitly selected parent inputs.")

    master_device = HERE / "portable-gain-master-device.ostfp"
    original = master_device.read_bytes()
    assert original == make_fixture(**fixture_settings, second_master_bus=True, return_to_cue=True, master_device=True)
    base = [master_device if argument == nested_buses else argument for argument in base]
    parallel_wav = directory / "master-parallel-bus.wav"
    subprocess.check_output([*base, "--bus-mix-id", "parallel-bus", "--bus-source", "other-track", "secondary-envelope",
                             "--post-fader", "--output-wav", parallel_wav], timeout=40)
    parallel = pcm(parallel_wav, 4275)
    options = [*local_routes, *return_routes, *parent_options, "--master-bus-source", "parallel-bus", "other-track",
               "secondary-envelope", "--master-output"]
    output = directory / "master-device.wav"
    result = json.loads(subprocess.check_output([*base, *options, "--master-gain-lane", "master-envelope",
                                                 "--output-wav", output], timeout=40))
    assert result["masterGainPlan"]["deviceId"] == "master-gain" and result["tapPoint"] == "masterOutput"
    rendered = pcm(output, 4275)
    for frame in range(54, 4329):
        tick = Fraction(frame * 7, 375) if frame < 215 else 4 + Fraction(frame * 7 - 1500, 300)
        progress = float(min(1, max(0, (tick - 2) / 4)))
        mixer_gain = 0 if 5 <= tick < 99 else 2 ** (progress - 1)
        device_gain = 0.75 if tick < 3 else 0.25 if tick < 99 else 0.625
        pan = 0.5 - progress
        i = 2 * (frame - 54)
        for j, balance in enumerate((1 - max(0, pan), 1 + min(0, pan)), i):
            expected = (nested_reference[j] + parallel[j] * mixer_gain * balance) * device_gain
            assert abs(rendered[j] - expected) <= 1.5, frame
    direct = [*base, "--bus-mix-id", "parallel-bus", "--bus-source", "other-track", "secondary-envelope", "--master-output"]
    report = json.loads(subprocess.check_output([*direct, "--master-gain-lane", "master-envelope", "--output-wav", output.with_suffix(".single.wav")], timeout=40))
    assert report["targetChannelId"] == "parallel-bus" and report["masterGainPlan"] == result["masterGainPlan"]
    for lane_args, message in (([], b"--master-gain-lane"), (["--master-gain-lane", "cue-envelope"], b"selected Master")):
        rejected = directory / "master-invalid.wav"
        failure = subprocess.run([*base, *options, *lane_args, "--output-wav", rejected], capture_output=True, timeout=40)
        assert failure.returncode and message in failure.stderr and not rejected.exists(), failure
    assert master_device.read_bytes() == original
    print("The saved master device matched 4275 frames after summing direct and nested Bus outputs.")

    track_wav = directory / "track-direct-before-master.wav"
    subprocess.check_output([*base, "secondary-envelope", "--audio-track-id", "other-track", "--post-fader",
                             "--output-wav", track_wav], timeout=40)
    track_samples = pcm(track_wav, 4275)
    track_option = ["--master-track-source", "other-track", "secondary-envelope"]
    for include_buses in (True, False):
        master_wav = directory / f"master-direct-{include_buses}.wav"
        routes = options if include_buses else ["--master-output"]
        report = json.loads(subprocess.check_output([*base, *routes, *track_option, "--master-gain-lane",
                                                     "master-envelope", "--output-wav", master_wav], timeout=40))
        assert len(report["buses"]) == (3 if include_buses else 0)
        direct_track, = report["directSources"]
        assert (direct_track["channelId"], direct_track["outputChannelId"], direct_track["tapPoint"]) == (
            "other-track", "master", "postFader",
        )
        mixed = pcm(master_wav, 4275)
        for frame in range(54, 4329):
            tick = Fraction(frame * 7, 375) if frame < 215 else 4 + Fraction(frame * 7 - 1500, 300)
            progress = float(min(1, max(0, (tick - 2) / 4)))
            mixer_gain = 0 if 5 <= tick < 99 else 2 ** (progress - 1)
            device_gain = 0.75 if tick < 3 else 0.25 if tick < 99 else 0.625
            pan = 0.5 - progress
            i = 2 * (frame - 54)
            for j, balance in enumerate((1 - max(0, pan), 1 + min(0, pan)), i):
                buses_sample = rendered[j] if include_buses else 0
                assert abs(mixed[j] - buses_sample - track_samples[j] * mixer_gain * device_gain * balance) <= 1.5, frame
    for selections, message in ((["--master-track-source", "recording-track", lane], b"must route directly"),
                                ([*track_option, *track_option], b"once")):
        failure = subprocess.run([*base, "--master-output", *selections, "--master-gain-lane", "master-envelope",
                                  "--output-wav", rejected], capture_output=True, timeout=40)
        assert failure.returncode and message in failure.stderr and not rejected.exists(), failure
    assert master_device.read_bytes() == original
    print("A direct track matched 4275 master frames with and without its Bus sends, and incorrect or duplicate routes were rejected.")

    native_project = HERE / "portable-gain-master-native-track.ostfp"
    original = native_project.read_bytes()
    assert original == make_fixture(**fixture_settings, second_master_bus=True, return_to_cue=True,
                                    master_device=True, native_secondary=True)
    native_base = [native_project if argument == master_device else argument for argument in base]
    native_args = ["--native-sample-rate", "48000"]
    lead = [*local_routes, *parent_options, "--master-output", "--master-gain-lane", "master-envelope"]
    lead_wav, native_wav, native_mix = (directory / name for name in ("native-lead.wav", "native-only.wav", "native-mix.wav"))
    subprocess.check_output([*native_base, *lead, "--output-wav", lead_wav], timeout=40)
    report = json.loads(subprocess.check_output([*native_base, *native_args, "-", "--audio-track-id", "other-track",
                                                 "--post-fader", "--output-wav", native_wav], timeout=40))
    assert report["nativePlan"] == {"sampleRateHz": 48000, "channels": 2, "frames": 4275} and "gainPlan" not in report
    report = json.loads(subprocess.check_output([*native_base, *lead, *native_args, "--master-track-source", "other-track", "-",
                                                 "--master-bus-source", "parallel-bus", "other-track", "-",
                                                 "--output-wav", native_mix], timeout=40))
    assert "nativePlan" in report["directSources"][0] and len(report["buses"]) == 2
    lead_pcm, native_pcm, mix_pcm = (pcm(path, 4275) for path in (lead_wav, native_wav, native_mix))
    for frame in range(54, 4329):
        tick = Fraction(frame * 7, 375) if frame < 215 else 4 + Fraction(frame * 7 - 1500, 300)
        progress = float(min(1, max(0, (tick - 2) / 4)))
        master_gain = (0 if 5 <= tick < 99 else 2 ** (progress - 1)) * (0.75 if tick < 3 else 0.25 if tick < 99 else 0.625)
        pan = 0.5 - progress
        source = None
        if frame < 429:
            source = frame - 54 + (Fraction(3, 7) if frame < 428 else 0)
        elif frame >= 3986:
            source = frame - 3986 + Fraction(2, 7)
        samples = (0, 0) if source is None else (128 * (4096 + 7 * source), 128 * (-8192 + 14 * source))
        i = 2 * (frame - 54)
        for j, (sample, track_pan, master_pan) in enumerate(zip(samples, (0.75, 1), (1 - max(0, pan), 1 + min(0, pan))), i):
            direct = sample * 0.5 * track_pan
            assert abs(native_pcm[j] - direct) <= 0.5, frame
            assert abs(mix_pcm[j] - lead_pcm[j] - (direct + sample * 0.25) * master_gain * master_pan) <= 1.5, frame
    for route, rate, error in (("recording-track", "48000", b"empty device chain"),
                               ("other-track", "44100", b"source sample rate")):
        result = subprocess.run([*native_base, "--native-sample-rate", rate, "-", "--audio-track-id", route,
                                 "--output-wav", rejected], capture_output=True, timeout=40)
        assert result.returncode and error in result.stderr and not rejected.exists(), result
    assert native_project.read_bytes() == original
    print("A device-free track matched 4275 frames on both its fader and its mixed master routes.")

    production_only = HERE / "portable-gain-production-only.ostfp"
    original = production_only.read_bytes()
    assert original == make_fixture(**fixture_settings, second_master_bus=True, return_to_cue=True,
                                    master_device=True, native_secondary=True, production_only=True)
    with ZipFile(production_only) as package:
        assert "dsp.json" not in package.namelist()
        manifest = json.loads(package.read("manifest.json"))
        assert [document["role"] for document in manifest["documents"]] == ["productionSession"]
    production_base = [sys.executable, HERE / "plan-portable-gain.py", production_only, *native_args,
                       "--source-ticks", "1", "100"]
    track_wav, bus_wav, live_wav = (directory / name for name in ("production-track.wav", "production-bus.wav", "production-master.wav"))
    subprocess.check_output([*production_base, "-", "--audio-track-id", "other-track", "--post-fader",
                             "--output-wav", track_wav], timeout=40)
    assert pcm(track_wav, 4275) == native_pcm
    subprocess.check_output([*production_base, "--bus-mix-id", "parallel-bus", "--bus-source", "other-track", "-",
                             "--post-fader", "--output-wav", bus_wav], timeout=40)
    mix_options = [*production_base, "--master-track-source", "other-track", "-", "--master-bus-source", "parallel-bus",
                   "other-track", "-", "--master-output"]
    report = json.loads(subprocess.check_output([*mix_options, "--output-wav", live_wav], timeout=40))
    assert "masterGainPlan" not in report and report["masterChannelId"] == "master"
    assert report["buses"][0]["targetChannelId"] == "parallel-bus" and len(report["directSources"]) == 1
    master_samples, bus_samples = pcm(live_wav, 4275), pcm(bus_wav, 4275)
    for frame in range(54, 4329):
        tick = Fraction(frame * 7, 375) if frame < 215 else 4 + Fraction(frame * 7 - 1500, 300)
        progress = float(min(1, max(0, (tick - 2) / 4)))
        gain = 0 if 5 <= tick < 99 else 2 ** (progress - 1)
        pan = 0.5 - progress
        i = 2 * (frame - 54)
        for j, balance in enumerate((1 - max(0, pan), 1 + min(0, pan)), i):
            assert abs(master_samples[j] - (native_pcm[j] + bus_samples[j]) * gain * balance) <= 1.5, frame
    without_loading = directory / "production-no-library-load.wav"
    subprocess.check_output([*mix_options, "--library", directory / "nonexistent.dll",
                             "--output-wav", without_loading], timeout=40)
    assert without_loading.read_bytes() == live_wav.read_bytes() and production_only.read_bytes() == original

    measured_options = (
        (mix_options, live_wav),
        ([*production_base, "-", "--audio-track-id", "other-track", "--post-fader"], track_wav),
        ([*production_base, "--bus-mix-id", "parallel-bus", "--bus-source", "other-track", "-", "--post-fader"], bus_wav),
    )
    verifier = (sys.executable, HERE / "mixer_output_measurement.py")
    descriptor = json.loads(subprocess.check_output([*verifier, "--describe"], cwd=directory, timeout=40))
    assert descriptor["descriptorVersion"] == 1 and descriptor["readOnly"] is True
    assert descriptor["argumentOrder"] == descriptor["inputSchema"]["required"] == ["report", "wav"]
    assert descriptor["audio"]["sampleFormats"] == ["pcm16", "pcm24"]
    for index, (arguments, reference) in enumerate(measured_options):
        measured_wav = directory / f"measured-output-{index}.wav"
        measurement_report = json.loads(subprocess.check_output([*arguments, "--output-wav", measured_wav, "--measure-output"], timeout=40))
        exported = measured_wav.read_bytes()
        assert exported == reference.read_bytes()
        identity = measurement_report["audioResult"]["wavIdentity"]
        assert identity == {"sha256": sha256(exported).hexdigest(), "bytes": len(exported)}
        changed = exported[:-1] + bytes([exported[-1] ^ 1])
        assert len(changed) == identity["bytes"] and sha256(changed).hexdigest() != identity["sha256"]
        samples = pcm(measured_wav, 4275)
        signal_frames = [54 + index // 2 for index in range(0, len(samples), 2) if any(samples[index:index + 2])]
        assert measurement_report["audioResult"]["pcmMeasurement"] == {
            "peakPcmByChannel": [max(map(abs, samples[::2])), max(map(abs, samples[1::2]))],
            "silentFrames": 4275 - len(signal_frames), "nonzeroTimelineFrameRange": [signal_frames[0], signal_frames[-1] + 1],
        }
        possible_ranges = [[54, 258], [4286, 4329]] if index == 0 else [[54, 429], [3986, 4329]]
        inside = sum(any(first <= frame < last for first, last in possible_ranges) for frame in signal_frames)
        assert measurement_report["audioResult"]["sourceRangeComparison"] == {
            "possibleTimelineFrameRanges": possible_ranges,
            "nonzeroFramesInside": inside, "nonzeroFramesOutside": len(signal_frames) - inside,
            "zeroFramesInside": sum(last - first for first, last in possible_ranges) - inside,
        }
        report_path = directory / f"measurement-{index}.json"
        report_path.write_text(json.dumps(measurement_report), encoding="utf-8")
        copied_wav = directory / f"copied-output-{index}.wav"
        copied_wav.write_bytes(exported)
        verify_args = (*verifier, report_path, copied_wav)
        verified = json.loads(subprocess.check_output(verify_args, timeout=40))
        assert verified == {key: measurement_report["audioResult"][key] for key in
                            ("wavIdentity", "pcmMeasurement", "sourceRangeComparison")}
        if index == 0:
            for key, schema in descriptor["outputSchema"]["properties"].items():
                assert set(verified[key]) == set(schema["required"])
            failed = subprocess.run([*verify_args, "--describe"], capture_output=True, timeout=40)
            assert failed.returncode == 2 and b"--describe must be used on its own" in failed.stderr
            copied_wav.write_bytes(changed)
            failed = subprocess.run(verify_args, capture_output=True, timeout=40)
            assert failed.returncode == 1 and b"WAV identity does not match" in failed.stderr
            copied_wav.write_bytes(exported)
            measurement_report["audioResult"]["pcmMeasurement"]["silentFrames"] += 1
            report_path.write_text(json.dumps(measurement_report), encoding="utf-8")
            failed = subprocess.run(verify_args, capture_output=True, timeout=40)
            assert failed.returncode == 1 and b"do not match pcmMeasurement" in failed.stderr
    silent_wav = directory / "measured-silent.wav"
    silent_report = json.loads(subprocess.check_output([*production_base[:-2], "20", "30", "-", "--audio-track-id",
                                                        "other-track", "--output-wav", silent_wav, "--measure-output"], timeout=40))
    assert silent_report["audioResult"]["pcmMeasurement"] == {
        "peakPcmByChannel": [0, 0], "silentFrames": silent_report["audioResult"]["outputFrames"], "nonzeroTimelineFrameRange": None,
    }
    assert silent_report["audioResult"]["sourceRangeComparison"] == {
        "possibleTimelineFrameRanges": [], "nonzeroFramesInside": 0, "nonzeroFramesOutside": 0, "zeroFramesInside": 0,
    }
    measure = runpy.run_path(str(HERE / "plan-portable-gain.py"))["PcmOutputMeasurement"](2, 99, [[99, 100]])
    from pcm16_wav import new_pcm24_wav, write_pcm24_samples
    saturated_wav = directory / "measured-saturation.wav"
    with new_pcm24_wav(saturated_wav, channels=2, rate=48000, frames=3) as wav:
        write_pcm24_samples(wav, [0.49 / (1 << 23), 0, 1.25, -1.25, 0, 0], observe=measure.observe)
    assert measure.report() == {"peakPcmByChannel": [8388607, 8388608], "silentFrames": 2, "nonzeroTimelineFrameRange": [100, 101]}
    assert measure.output_report()["sourceRangeComparison"] == {
        "possibleTimelineFrameRanges": [[99, 100]], "nonzeroFramesInside": 0, "nonzeroFramesOutside": 1, "zeroFramesInside": 1,
    }
    with wave.open(str(saturated_wav), "rb") as wav:
        assert wav.readframes(3) == bytes.fromhex("000000000000ffff7f000080000000000000")
    padded_wav = directory / "measured-padded.wav"
    with new_pcm24_wav(padded_wav, channels=1, rate=48000, frames=1, inspect_staged=measure.inspect_wav) as wav:
        write_pcm24_samples(wav, [0.125])
    padded = padded_wav.read_bytes()
    assert len(padded) == 48 and padded[-1] == 0
    assert measure.output_report()["wavIdentity"] == {"sha256": sha256(padded).hexdigest(), "bytes": len(padded)}
    invalid = subprocess.run([*mix_options, "--check-mix", "--measure-output"], capture_output=True, timeout=40)
    assert invalid.returncode and b"--measure-output requires" in invalid.stderr, invalid
    print("Render measurements matched direct WAV scans inside and outside the possible source windows.")

    needs_library = [sys.executable, HERE / "plan-portable-gain.py", native_project, *native_args, "--source-ticks", "1", "100"]
    protected = directory / "protected.wav"
    protected.write_bytes(b"existing contents")
    for arguments in ([lane, "--audio-track-id", "recording-track"],
                      ["--master-track-source", "other-track", "-", "--master-output", "--master-gain-lane", "master-envelope"],
                      ["--bus-mix-id", "cue-bus", "--bus-direct-source", "recording-track", lane]):
        result = subprocess.run([*needs_library, *arguments, "--output-wav", protected], capture_output=True, timeout=40)
        assert result.returncode and b"--library is required" in result.stderr and protected.read_bytes() == b"existing contents", result
    print("A Production-only project rendered 4275 master frames without loading a shared library.")

    script = HERE / "plan-portable-gain.py"
    inventory = json.loads(subprocess.check_output([sys.executable, script, production_only, "--list-mixer-routes"], timeout=40))
    assert inventory["master"] == {"channelId": "master", "channels": 2, "gain": {"mode": "none"}}
    track = next(row for row in inventory["audioTracks"] if row["channelId"] == "other-track")
    assert track["nativeSampleRatesHz"] == [48000] and track["gain"] == {"mode": "native"}
    direct = next(row for row in track["masterRoutes"] if row["channelPath"] == ["other-track", "master"])
    send = next(row for row in track["masterRoutes"] if row["channelPath"] == ["other-track", "parallel-bus", "master"])
    assert not (direct["mixerArguments"] or send["mixerArguments"])
    listed_wav = directory / "production-listed-routes.wav"
    subprocess.check_output([*production_base, *direct["sourceArguments"], *send["sourceArguments"],
                             "--master-output", "--output-wav", listed_wav], timeout=40)
    assert listed_wav.read_bytes() == live_wav.read_bytes() and production_only.read_bytes() == original

    inventory = json.loads(subprocess.check_output([sys.executable, script, master_device, "--list-mixer-routes"], timeout=40))
    track = next(row for row in inventory["audioTracks"] if row["channelId"] == "other-track")
    nested = next(row for row in track["masterRoutes"] if row["channelPath"] == ["other-track", "return-bus", "cue-bus", "master"])
    assert nested["sourceArguments"] == ["--master-bus-source", "return-bus", "other-track", "secondary-envelope"]
    assert nested["mixerArguments"] == ["--master-bus-gain-lane", "return-bus", "return-envelope",
                                        "--master-bus-gain-lane", "cue-bus", "cue-envelope",
                                        "--master-gain-lane", "master-envelope"]
    assert nested["requiredSampleRateHz"] == 48000
    result = subprocess.run([sys.executable, script, production_only, "--list-mixer-routes", "--output-wav", rejected],
                            capture_output=True, timeout=40)
    assert result.returncode and not rejected.exists(), result
    print("The mixer inventory reported native and nested DSP routes, and its selected arguments reproduced the master WAV byte for byte.")

    preflight = json.loads(subprocess.check_output([*mix_options, "--check-mix"], timeout=40))
    assert "audioResult" not in preflight and preflight["plannedAudio"] == report["audioResult"]
    assert preflight["preflight"] == {"requiresLibrary": False, "preparedGainDevices": 0, "sourceTicks": [1, 100]}
    assert [preflight[key] for key in ("timelineStartFrame", "timelineEndFrame")] == [54, 4329]
    assert preflight["masterMixer"]["mutedTimelineFrameRanges"] == [[258, 4286]]
    assert preflight["directSources"][0]["mutedTimelineFrameRanges"] == []
    assert preflight["possibleSources"] == [
        {"channelPath": ["other-track", "parallel-bus", "master"], "sendId": "parallel-send",
         "timelineFrameRanges": [[54, 258], [4286, 4329]]},
        {"channelPath": ["other-track", "master"], "timelineFrameRanges": [[54, 258], [4286, 4329]]},
    ]
    direct_plan = json.loads(subprocess.check_output([*production_base, "-", "--audio-track-id", "other-track",
                                                      "--post-fader", "--check-mix"], timeout=40))
    assert direct_plan["plannedAudio"] == preflight["plannedAudio"] and direct_plan["tapPoint"] == "postFader"
    bus_plan = json.loads(subprocess.check_output([*production_base, "--bus-mix-id", "parallel-bus", "--bus-source",
                                                  "other-track", "-", "--post-fader", "--check-mix"], timeout=40))
    assert bus_plan["plannedAudio"] == preflight["plannedAudio"] and bus_plan["tapPoint"] == "busOutput"
    assert preflight["directSources"][0]["clipSpans"] == bus_plan["sources"][0]["clipSpans"] == direct_plan["clipSpans"]
    assert direct_plan["uncoveredTimelineFrameRanges"] == [[429, 3986]]
    assert direct_plan["possibleSources"] == [{"channelPath": ["other-track"], "timelineFrameRanges": [[54, 429], [3986, 4329]]}]
    assert direct_plan["clipSpans"] == [
        {"audioRegionId": "other-track-clip", "sourceAssetId": "recording", "state": "included",
         "timelineFrameRange": [54, 429], "wavFrameRange": [3, 378], "firstWavFramePosition": "24/7", "sourceSampleBits": 16},
        {"audioRegionId": "other-track-late-clip", "sourceAssetId": "recording", "state": "included",
         "timelineFrameRange": [3986, 4329], "wavFrameRange": [3, 347], "firstWavFramePosition": "23/7", "sourceSampleBits": 16},
    ]
    selected_plan = json.loads(subprocess.check_output([*production_base[:-2], "3", "8", "-", "--audio-track-id", "other-track",
                                                        "--check-mix"], timeout=40))
    selected_span, = selected_plan["clipSpans"]
    assert selected_span["timelineFrameRange"] == [161, 386] and selected_span["wavFrameRange"] == [110, 336]
    assert selected_span["firstWavFramePosition"] == "773/7" and not selected_plan["uncoveredTimelineFrameRanges"]

    processed_project = [sys.executable, script, master_device, "--source-ticks", "1", "100"]
    processed_route = ["--bus-mix-id", "cue-bus", "--bus-direct-source", "recording-track", lane,
                       "--bus-gain-lane", "cue-envelope", "--master-output", "--master-gain-lane", "master-envelope"]
    sends = ["--bus-source", "recording-track", lane]
    plan = json.loads(subprocess.check_output([*processed_project, *processed_route, *sends, "--library", library,
                                               "--check-mix"], timeout=40))
    assert plan["preflight"] == {"requiresLibrary": True, "preparedGainDevices": 3, "sourceTicks": [1, 100]}
    assert plan["plannedAudio"] == preflight["plannedAudio"] and len(plan["masterGainPlan"]["events"]) == 2
    assert plan["mutedTimelineFrameRanges"] == [[54, 108], [343, 4158]]
    source, = plan["sources"]
    assert source["directOutput"]["mutedTimelineFrameRanges"] == [[54, 108], [343, 386]]
    assert [(row["sendId"], row["mutedTimelineFrameRanges"], row["disabledTimelineFrameRanges"])
            for row in source["sends"]] == [
        ("cue-pre", [[54, 108], [343, 386]], [[54, 161], [258, 300]]),
        ("cue-post", [[54, 108], [343, 386]], []),
        ("cue-off", [[54, 108], [343, 386]], [[54, 4329]]),
    ]
    assert [(row["channelPath"], row.get("sendId"), row["timelineFrameRanges"]) for row in plan["possibleSources"]] == [
        (["recording-track", "cue-bus", "master"], "cue-pre", [[161, 258]]),
        (["recording-track", "cue-bus", "master"], "cue-post", [[108, 258]]),
        (["recording-track", "cue-bus", "master"], "cue-off", []),
        (["recording-track", "cue-bus", "master"], None, [[108, 258]]),
    ]
    nested_plan = json.loads(subprocess.check_output([sys.executable, script, nested_buses, "--source-ticks", "1", "100",
                                                       *return_routes, *parent_options, "--master-output", "--library", library,
                                                       "--check-mix"], timeout=40))
    assert nested_plan["possibleSources"] == [{"channelPath": ["other-track", "return-bus", "cue-bus", "master"],
                                                "sendId": "secondary-return", "timelineFrameRanges": [[108, 258], [4286, 4329]]}]
    short = json.loads(subprocess.check_output([*processed_project[:-2], "3", "8", *processed_route, *sends,
                                                "--library", library, "--check-mix"], timeout=40))
    assert short["masterMixer"]["mutedTimelineFrameRanges"] == [[258, 386]]
    assert short["sources"][0]["sends"][0]["disabledTimelineFrameRanges"] == [[258, 300]]
    assert short["possibleSources"][0]["timelineFrameRanges"] == [[161, 258]]
    for arguments, message in (
        ([*processed_project, *processed_route, "--check-mix"], b"--library is required"),
        ([*processed_project, *processed_route, "--check-mix", "--library", str(directory / "missing.dll")], b"missing.dll"),
        ([sys.executable, script, production_only, "--native-sample-rate", "44100", "-", "--audio-track-id",
          "other-track", "--source-ticks", "1", "100", "--check-mix"], b"source sample rate"),
        ([sys.executable, script, production_only, "--native-sample-rate", "48000", "-", "--audio-track-id",
          "other-track", "--source-ticks", "100", "1", "--check-mix"], b"half-open Source Tick interval"),
        ([*mix_options, "--check-mix", "--output-wav", rejected], b"not allowed"),
    ):
        result = subprocess.run(arguments, capture_output=True, timeout=40)
        assert result.returncode and message in result.stderr and not rejected.exists(), result
    assert production_only.read_bytes() == original
    print("Mixer preflight matched possible source ranges through direct, Send and nested Bus paths without writing audio.")


def check(library, inspector, *, excerpt_evidence=None):
    script = HERE / "plan-portable-gain.py"
    prepare = runpy.run_path(str(script))["prepare_gain_plan"]
    lane = "lead-gain-envelope"
    original = (HERE / "portable-gain-step.ostfp").read_bytes()
    assert original == make_fixture()
    with TemporaryDirectory() as directory:
        project = Path(directory) / "portable-gain.ostfp"
        project.write_bytes(original)
        plan = json.loads(subprocess.check_output([sys.executable, script, project, lane, "--source-ticks", "1", "10"],
                                                  timeout=30))
        assert project.read_bytes() == original
        check_linear(library, lane, Path(directory), excerpt_evidence=excerpt_evidence)
        check_audio_region_gain(library, Path(directory), lane)
        check_audio_track_gain(library, Path(directory), lane)
        check_multi_source_bus(library, Path(directory), lane)
        check_saved_gain_audition(library, Path(directory), lane, inspector)
    assert plan == {"graphId": "gain-stage", "deviceId": "lead-gain", "parameterId": "level", "startTick": 1,
                    "endTick": 10, "sampleRateHz": 48000, "channels": 2, "frames": 482, "initialGain": 0.25,
                    "events": [{"frame": 54, "linearGain": 0.625, "rampFrames": 0},
                               {"frame": 375, "linearGain": 1, "rampFrames": 0}]}
    assert prepare(original, lane, 0, 1)["initialGain"] == 0.75
    assert prepare(original, lane, 3, 8)["initialGain"] == 0.625
    assert prepare(original, lane, 3, 8)["events"] == []
    expected = (array("f", [0.125, -0.0625]) * 54 + array("f", [0.3125, -0.15625]) * 321
                + array("f", [0.5, -0.25]) * 107)
    for block_frames in (17, 54, 482):
        assert render(library, plan, block_frames) == expected
    try:
        prepare(make_fixture(bypass=True), lane, 1, 10)
    except ValueError as error:
        assert "enabled and active" in str(error)
    else:
        raise AssertionError("Accepted a gain plan for a bypassed effect")
    print("Saved gain automation produced matching native stereo outputs across 482 frames and three block sizes.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("inspector", type=Path)
    parser.add_argument("--excerpt-evidence", type=Path, help="Retain the verified excerpt and its inputs in a new directory.")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run the reference tests with assertions enabled.")
    if args.excerpt_evidence is not None and args.excerpt_evidence.exists():
        parser.error("The evidence directory must be new.")
    check(args.library.resolve(strict=True), args.inspector.resolve(strict=True), excerpt_evidence=args.excerpt_evidence)
