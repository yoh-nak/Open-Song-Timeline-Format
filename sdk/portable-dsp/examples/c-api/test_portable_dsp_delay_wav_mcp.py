# SPDX-License-Identifier: MIT
"""Probe the WAV delay adapter through its JSON-RPC stdio interface."""

import argparse
import asyncio
from contextlib import asynccontextmanager
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import platform
import re
from shutil import copyfile
import struct
import subprocess
import sys
import tempfile
from types import SimpleNamespace
from unittest.mock import patch
import wave

from jsonschema import Draft202012Validator

import portable_dsp_delay_inspect_mcp as comparison_client
from portable_dsp_native import load_library
from portable_dsp_sidechain_fixture import write_sidechain_fixture
from portable_dsp_wav_identity import native_binary_identity, verify_sidechain_wavs


def record_sidechain_producer(directory, source_commit, binaries, identities):
    retained = directory / "producer-binaries"
    retained.mkdir()
    for role, binary in binaries.items():
        identity = identities[role]
        output = retained / role
        copyfile(binary, output)
        captured = native_binary_identity(output)
        if any(captured[field] != identity[field] for field in ("byteLength", "sha256")):
            raise ValueError(f"The producer {role} changed during capture.")
    producer = {
        "version": 1, "sourceCommit": source_commit, "platform": platform.system(),
        "architecture": platform.machine(),
        "binaries": identities,
    }
    (directory / "producer.json").write_text(json.dumps(producer, indent=2) + "\n", encoding="utf-8")


def check_wav_effect_profiles(tools):
    packed = {"container": "riff-wave", "encoding": "pcm-s16le",
              "encodings": ["pcm-s16le", "pcm-s24le"], "channels": [1, 2]}
    inputs = packed.copy()
    output_by_input = {"pcm-s16le": "pcm-s16le", "pcm-s24le": "pcm-s24le"}
    if sys.version_info >= (3, 12):
        inputs["inputOnlyEncodings"] = ["pcm-s24-in-s32le"]
        inputs["extensibleValidBitsByContainerBits"] = {"16": [16], "24": [24], "32": [24]}
        output_by_input["pcm-s24-in-s32le"] = "pcm-s24le"
    outputs = packed | {"waveFormatTag": 1, "encodingByInputEncoding": output_by_input}
    for tool in tools.values():
        if "source" in tool["inputSchema"]["required"]:
            expected = {"input": inputs}
            if "destination" in tool["inputSchema"]["required"]:
                expected["output"] = outputs
            assert tool["_meta"]["io.github.yoh-nak/portable-dsp-audio"] == expected


async def check(library, directory, *, delay_only, without_fir, without_compressor, without_limiter,
                without_lookahead, without_sine, without_voice_pool, without_note_choke, without_hard_clip, without_tanh,
                without_high_pass, without_note_gain, without_note_frequency, without_peaking_eq, without_notch,
                without_band_pass, without_planar_chain):
    source = directory / "source.wav"
    samples = (-32768, 32767, 16384, -1200, 1, -1)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("=6h", *samples))
    original = source.read_bytes()
    server = await asyncio.create_subprocess_exec(
        sys.executable, Path(__file__).with_name("portable_dsp_delay_wav_mcp.py"), library, directory,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        limit=256 * 1024,  # The JSON-RPC tools/list line includes the full WAV catalog.
    )
    request_id = 0

    async def call(method, params, *, notification=False):
        nonlocal request_id
        request = {"jsonrpc": "2.0", "method": method, "params": params}
        if not notification:
            request_id += 1
            request["id"] = request_id
        server.stdin.write((json.dumps(request) + "\n").encode())
        await server.stdin.drain()
        if not notification:
            reply = json.loads(await asyncio.wait_for(server.stdout.readline(), timeout=10))
            assert reply["id"] == request_id and "result" in reply, reply
            return reply["result"]

    try:
        init = await call("initialize", {"protocolVersion": "2025-11-25", "capabilities": {},
                                         "clientInfo": {"name": "independent-probe", "version": "1"}})
        assert "tools" in init["capabilities"]
        await call("notifications/initialized", {}, notification=True)
        tools = {item["name"]: item for item in (await call("tools/list", {}))["tools"]}
        expected_tools = {"portable_dsp_wav_delay"}
        if not delay_only:
            expected_tools.update(("portable_dsp_wav_low_pass", "portable_dsp_wav_preview_low_pass"))
        low_pass_retune = "portable_dsp_wav_low_pass_retune"
        low_pass_plan = "portable_dsp_wav_low_pass_plan"
        low_pass_preview = "portable_dsp_wav_preview_low_pass_plan"
        if hasattr(load_library(library), "portable_dsp_c_low_pass_set_cutoff"):
            expected_tools.update((low_pass_retune, low_pass_plan, low_pass_preview))
        high_pass = "portable_dsp_wav_high_pass"
        if not without_high_pass:
            expected_tools.update((high_pass, "portable_dsp_wav_preview_high_pass"))
        peaking_eq = "portable_dsp_wav_peaking_eq"
        if not without_peaking_eq:
            expected_tools.update((peaking_eq, "portable_dsp_wav_preview_peaking_eq"))
        notch = "portable_dsp_wav_notch"
        if not without_notch:
            expected_tools.update((notch, "portable_dsp_wav_preview_notch"))
        band_pass = "portable_dsp_wav_band_pass"
        if not without_band_pass:
            expected_tools.update((band_pass, "portable_dsp_wav_preview_band_pass"))
        if not without_fir:
            expected_tools.add("portable_dsp_wav_fir")
        if not without_compressor:
            expected_tools.add("portable_dsp_wav_compressor")
        backend = load_library(library)
        shelves = {}
        for kind in ("low", "high"):
            if hasattr(backend, f"portable_dsp_c_design_{kind}_shelf"):
                shelves[kind] = (f"portable_dsp_wav_{kind}_shelf", f"portable_dsp_wav_preview_{kind}_shelf")
                expected_tools.update(shelves[kind])
        gain_plan_name = "portable_dsp_wav_gain_plan"
        gain_plan_check_name = "portable_dsp_wav_check_gain_plan"
        gain_plan_preview_name = "portable_dsp_wav_preview_gain_plan"
        gain_plan = all(hasattr(backend, f"portable_dsp_c_gain_smoother_{suffix}")
                        for suffix in ("create", "process", "reset", "destroy"))
        if gain_plan:
            expected_tools.update((gain_plan_name, gain_plan_check_name, gain_plan_preview_name))
        sidechain_name = "portable_dsp_wav_sidechain_compressor"
        sidechain_check_name = "portable_dsp_wav_check_sidechain"
        curve_name = "portable_dsp_wav_sidechain_curve"
        curve_check_name = "portable_dsp_wav_check_sidechain_curve"
        sidechain = not without_compressor and hasattr(backend, "portable_dsp_c_compressor_process_sidechain")
        curve = sidechain and all(hasattr(backend, f"portable_dsp_c_compressor_{suffix}")
                                  for suffix in ("create_with_curve", "process_sidechain_curve_planar"))
        if sidechain:
            expected_tools.update((sidechain_name, sidechain_check_name))
        if curve:
            expected_tools.update((curve_name, curve_check_name))
        if not without_limiter:
            expected_tools.add("portable_dsp_wav_sample_peak_limiter")
        lookahead_name = "portable_dsp_wav_sample_peak_limiter_lookahead"
        if not without_lookahead:
            expected_tools.add(lookahead_name)
        planar_chain = "portable_dsp_wav_planar_chain"
        planar_preview = "portable_dsp_wav_preview_planar_chain"
        planar_budget = "portable_dsp_inspect_planar_wav_budget"
        if not without_planar_chain:
            expected_tools.update((planar_chain, planar_preview, planar_budget))
        sine_name = "portable_dsp_wav_sine_voice"
        send_name = "portable_dsp_wav_sine_delay_send"
        if not without_sine:
            expected_tools.update((sine_name, send_name))
        pool_name = "portable_dsp_wav_sine_voice_pool"
        if not without_voice_pool:
            expected_tools.add(pool_name)
        saturation_tools = (
            ("portable_dsp_wav_hard_clip", "hard_clip", without_hard_clip, (-24576, 24576, 16384, -1800, 2, -2)),
            ("portable_dsp_wav_tanh_saturation", "tanh", without_tanh, (-24571, 24570, 16089, -1791, 2, -2)),
        )
        expected_tools.update(name for name, _, missing, _ in saturation_tools if not missing)
        assert tools.keys() == expected_tools
        check_wav_effect_profiles(tools)
        tool = tools["portable_dsp_wav_delay"]
        assert tool["inputSchema"]["properties"]["blockFrames"]["default"] == 4096
        params = {"source": source.name, "destination": "出力.wav", "delayFrames": 2,
                  "blockFrames": 2, "includeTail": True}
        Draft202012Validator(tool["inputSchema"]).validate(params)
        reply = await call("tools/call", {"name": tool["name"], "arguments": params})
        assert not reply.get("isError"), reply
        result = reply["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(result)
        assert result["artifact"] == {"name": params["destination"], "mediaType": "audio/wav"}
        assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                         "outputFrames": 5, "delayFrames": 2, "tailFrames": 2}
        destination = directory / params["destination"]
        written = destination.read_bytes()
        with wave.open(str(destination), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, 5)
            assert struct.unpack("=10h", audio.readframes(5)) == (0, 0, 0, 0, *samples)
        for overrides, code in (
            ({}, "output_open"),
            ({"source": "../source.wav"}, "invalid_audio_name"),
            ({"destination": "C:\\other.wav"}, "invalid_audio_name"),
            ({"destination": "CON.wav"}, "invalid_audio_name"),
            ({"blockFrames": True}, "invalid_request"),
            ({"source": "missing.wav"}, "input_open"),
        ):
            rejected = await call("tools/call", {"name": tool["name"], "arguments": params | overrides})
            assert rejected.get("isError") and rejected["structuredContent"] == {"errorVersion": 1, "code": code}
        expected_files = {source.name, destination.name}
        for kind, (shelf, preview_shelf) in shelves.items():
            shelf_args = {"source": source.name, "centerHz": 1200, "gainDb": 0}
            measured = await call("tools/call", {"name": preview_shelf, "arguments": shelf_args | {
                "includeInputIdentities": True,
            }})
            assert not measured.get("isError"), measured
            Draft202012Validator(tools[preview_shelf]["outputSchema"]).validate(measured["structuredContent"])
            identities = measured["structuredContent"]["inputIdentities"]
            rejected_path = f"stale-{kind}-shelf.wav"
            rejected = await call("tools/call", {"name": shelf, "arguments": shelf_args | {
                "gainDb": 6, "destination": rejected_path, "expectedInputIdentities": identities,
            }})
            assert rejected.get("isError") and not (directory / rejected_path).exists(), rejected
            shelf_path = f"{kind}-shelf.wav"
            rendered = await call("tools/call", {"name": shelf, "arguments": shelf_args | {
                "destination": shelf_path, "expectedInputIdentities": identities,
            }})
            assert not rendered.get("isError"), rendered
            Draft202012Validator(tools[shelf]["outputSchema"]).validate(rendered["structuredContent"])
            assert (directory / shelf_path).read_bytes() == original
            expected_files.add(shelf_path)
        if without_planar_chain:
            reply = await call("tools/call", {"name": planar_chain, "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            expected_files.update(await check_planar_chain(call, tools[planar_chain], tools[planar_preview],
                                                          library, directory))
            await check_planar_budget(call, tools[planar_budget], library, source)
        if without_peaking_eq:
            reply = await call("tools/call", {"name": peaking_eq, "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            expected_files.update(await check_peaking_eq(call, tools[peaking_eq], library, directory))
        for name, absent in ((notch, without_notch), (band_pass, without_band_pass)):
            if absent:
                reply = await call("tools/call", {"name": name, "arguments": {}})
                assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
            else:
                expected_files.update(await check_centered_filter(call, tools[name], library, directory))
        if not without_band_pass:
            expected_files.update(await check_pcm24_filters(call, tools, library, directory))
        if not (without_hard_clip and without_tanh):
            saturation_source = directory / "saturation-pcm24.wav"
            samples_24 = (2097152, -2097152, 128, -128)
            with wave.open(str(saturation_source), "wb") as audio:
                audio.setparams((2, 3, 48000, 2, "NONE", "not compressed"))
                audio.writeframes(b"".join(value.to_bytes(3, "little", signed=True) for value in samples_24))
            expected_files.add(saturation_source.name)
            tanh_peak = 0.125 + 0.25 * math.tanh(1)
            float32_peak, = struct.unpack("<f", struct.pack("<f", tanh_peak))
            rounded_tanh = round(float32_peak * 8388608)
            saturation_24 = {"hard_clip": (3145728, -3145728, 192, -192),
                             "tanh": (rounded_tanh, -rounded_tanh, 192, -192)}
        for name, effect, missing, samples in saturation_tools:
            if missing:
                reply = await call("tools/call", {"name": name, "arguments": {}})
                assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
            else:
                name_written = await check_saturation(call, tools[name], library, directory, source, effect, samples)
                expected_files.add(name_written)
                name_written = await check_saturation(call, tools[name], library, directory, saturation_source,
                                                      effect, saturation_24[effect], width=3)
                expected_files.add(name_written)
        if not delay_only:
            filtered = directory / "filtered.wav"
            cut = tools["portable_dsp_wav_low_pass"]
            ingress = {"source": source.name, "destination": filtered.name, "cutoffHz": 12000, "blockFrames": 2}
            Draft202012Validator(cut["inputSchema"]).validate(ingress)
            response = await call("tools/call", {"name": cut["name"], "arguments": ingress})
            assert not response.get("isError"), response
            payload = response["structuredContent"]
            Draft202012Validator(cut["outputSchema"]).validate(payload)
            assert payload["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                              "outputFrames": 3, "cutoffHz": 12000, "tailFrames": 0}
            with wave.open(str(filtered), "rb") as audio:
                assert struct.unpack("=6h", audio.readframes(3)) == (-23988, 23987, 5566, 5549, 1492, 1486)
            bad = await call("tools/call", {
                "name": cut["name"], "arguments": ingress | {"destination": "bad.wav", "cutoffHz": 24000},
            })
            assert bad.get("isError") and bad["structuredContent"]["code"] == "invalid_input"
            expected_files.add(filtered.name)
        if low_pass_retune in expected_tools:
            retuned = directory / "low-pass-retune.wav"
            direct = directory / "direct-low-pass-retune.wav"
            tool = tools[low_pass_retune]
            args = {"source": source.name, "destination": retuned.name, "cutoffHz": 12000,
                    "targetCutoffHz": 6000, "changeFrame": 1, "blockFrames": 2}
            Draft202012Validator(tool["inputSchema"]).validate(args)
            reply = await call("tools/call", {"name": low_pass_retune, "arguments": args})
            assert not reply.get("isError"), reply
            result = reply["structuredContent"]
            Draft202012Validator(tool["outputSchema"]).validate(result)
            assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                             "outputFrames": 3, "tailFrames": 0, "cutoffHz": 12000,
                                             "targetCutoffHz": 6000, "changeFrame": 1}
            command = Path(__file__).with_name("portable_dsp_low_pass_wav.py")
            subprocess.check_output([sys.executable, "-B", command, library, source, direct,
                                     "--cutoff-hz", "12000", "--target-cutoff-hz", "6000",
                                     "--change-frame", "1", "--block-frames", "1"])
            assert direct.read_bytes() == retuned.read_bytes()
            invalid = await call("tools/call", {"name": low_pass_retune, "arguments":
                                 args | {"destination": "invalid-retune.wav", "changeFrame": 3}})
            assert invalid.get("isError") and invalid["structuredContent"]["code"] == "invalid_input"
            expected_files.update((retuned.name, direct.name))
            plan = directory / "low-pass-plan.json"
            rendered = directory / "low-pass-plan.wav"
            direct_plan = directory / "direct-low-pass-plan.wav"
            changes = [{"frame": 1, "cutoffHz": 6000}, {"frame": 2, "cutoffHz": 3000}]
            plan.write_text(json.dumps(changes), encoding="utf-8")
            planned = tools[low_pass_plan]
            params = {"source": source.name, "destination": rendered.name, "cutoffHz": 12000,
                      "changes": [changes[0] | {"frame": 1.0}, changes[1]], "blockFrames": 3}
            Draft202012Validator(planned["inputSchema"]).validate(params)
            reply = await call("tools/call", {"name": low_pass_plan, "arguments": params})
            assert not reply.get("isError"), reply
            result = reply["structuredContent"]
            Draft202012Validator(planned["outputSchema"]).validate(result)
            assert result["audioResult"]["changes"] == changes
            subprocess.check_output([sys.executable, "-B", command, library, source, direct_plan,
                                     "--cutoff-hz", "12000", "--cutoff-plan", plan, "--block-frames", "1"])
            assert direct_plan.read_bytes() == rendered.read_bytes()
            excerpt = directory / "low-pass-excerpt.wav"
            cli_excerpt = directory / "direct-low-pass-excerpt.wav"
            excerpt_args = params | {"destination": excerpt.name, "startFrame": 1, "frameCount": 1}
            reply = await call("tools/call", {"name": low_pass_plan, "arguments": excerpt_args})
            assert not reply.get("isError"), reply
            payload = reply["structuredContent"]
            Draft202012Validator(planned["outputSchema"]).validate(payload)
            expected = await render_cli("portable_dsp_low_pass_wav.py", library, source, cli_excerpt, "--cutoff-hz", "12000",
                                        "--cutoff-plan", plan, "--start-frame", "1", "--frame-count", "1", "--block-frames", "1")
            assert payload["audioResult"] == expected == {
                "sampleRateHz": 48000, "channels": 2, "sourceFrames": 3, "outputFrames": 1, "tailFrames": 0,
                "cutoffHz": 12000, "changes": changes, "startFrame": 1, "frameCount": 1,
            }
            with wave.open(str(rendered), "rb") as whole, wave.open(str(excerpt), "rb") as selected:
                whole.setpos(1)
                assert selected.getnframes() == 1 and selected.readframes(1) == whole.readframes(1)
            assert excerpt.read_bytes() == cli_excerpt.read_bytes()
            preview = tools[low_pass_preview]
            assert preview["annotations"]["readOnlyHint"] and "destination" not in preview["inputSchema"]["properties"]
            measure_args = {k: v for k, v in params.items() if k != "destination"}
            measure_args.update(startFrame=1, frameCount=2, framesPerWindow=1, includeClipping=True,
                                includeInputIdentities=True)
            reply = await call("tools/call", {"name": low_pass_preview, "arguments": measure_args})
            assert not reply.get("isError"), reply
            levels = reply["structuredContent"]
            Draft202012Validator(preview["outputSchema"]).validate(levels)
            cli_levels = subprocess.check_output([
                sys.executable, "-B", command, library, source, "--preview", "--cutoff-hz", "12000",
                "--cutoff-plan", plan, "--start-frame", "1", "--frame-count", "2", "--frames-per-window", "1",
                "--include-clipping", "--include-input-identities", "--block-frames", "1",
            ])
            assert levels == json.loads(cli_levels)
            assert (levels["startFrame"], levels["frameCount"], levels["clippedSamples"]) == (1, 2, [0, 0])
            identities = levels["inputIdentities"]
            assert identities["source"]["sha256"] == sha256(source.read_bytes()).hexdigest()
            bound_args = params | {"destination": "low-pass-bound.wav", "startFrame": 1, "frameCount": 2,
                                   "expectedInputIdentities": identities}
            bound = await call("tools/call", {"name": low_pass_plan, "arguments": bound_args})
            assert not bound.get("isError"), bound
            identity_file = directory / "low-pass-identities.json"
            identity_file.write_text(json.dumps(identities), encoding="utf-8")
            cli_bound = directory / "cli-low-pass-bound.wav"
            subprocess.check_output([
                sys.executable, "-B", command, library, source, cli_bound, "--cutoff-hz", "12000",
                "--cutoff-plan", plan, "--start-frame", "1", "--frame-count", "2",
                "--expected-input-identities", identity_file,
            ])
            assert cli_bound.read_bytes() == (directory / bound_args["destination"]).read_bytes()
            expected_files.update((identity_file.name, cli_bound.name, bound_args["destination"]))
            for altered in ({"frameCount": 1}, {"cutoffHz": 6000},
                            {"changes": [{"frame": 1, "cutoffHz": 9000}, changes[1]]},
                            {"expectedInputIdentities": identities | {
                                "source": identities["source"] | {"sha256": "0" * 64},
                            }}):
                mismatch = await call("tools/call", {"name": low_pass_plan, "arguments": bound_args | altered | {
                    "destination": "low-pass-mismatch.wav",
                }})
                assert mismatch.get("isError") and mismatch["structuredContent"]["code"] == "invalid_input", mismatch
            for prefix, path in (("before", source), ("after", rendered)):
                with wave.open(str(path), "rb") as pcm:
                    pcm.setpos(1)
                    samples = struct.unpack("<4h", pcm.readframes(2))
                for channel in range(2):
                    values = samples[channel::2]
                    assert levels[f"{prefix}PeakLinear"][channel] == max(map(abs, values)) / 32768
                    assert levels[f"{prefix}RmsLinear"][channel] == math.sqrt(sum(v * v for v in values) / 2) / 32768
                    for index, window in enumerate(levels["windows"]):
                        assert window["startFrame"] == index + 1
                        assert window[f"{prefix}PeakLinear"][channel] == abs(values[index]) / 32768
            refused = await call("tools/call", {"name": low_pass_preview, "arguments": measure_args | {
                "frameCount": 1, "changes": [*changes, {"frame": 3, "cutoffHz": 1000}],
            }})
            assert refused.get("isError") and refused["structuredContent"]["code"] == "invalid_input", refused
            for invalid in ({"startFrame": 3}, {"changes": [*changes, {"frame": 3, "cutoffHz": 1000}]}):
                refused = await call("tools/call", {"name": low_pass_plan, "arguments": excerpt_args | invalid | {
                    "destination": "low-pass-rejected.wav",
                }})
                assert refused.get("isError") and refused["structuredContent"]["code"] == "invalid_input", refused
            assert not (directory / "low-pass-rejected.wav").exists()
            expected_files.update((plan.name, rendered.name, direct_plan.name, excerpt.name, cli_excerpt.name))
        else:
            for absent in (low_pass_retune, low_pass_plan, low_pass_preview):
                reply = await call("tools/call", {"name": absent, "arguments": {}})
                assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        if not delay_only:
            expected_files.update(await check_pcm24_cutoff_filters(call, tools, library, directory,
                                                                   without_high_pass=without_high_pass))
        if without_high_pass:
            reply = await call("tools/call", {"name": high_pass, "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            filtered = directory / "high-pass.wav"
            params = {"source": source.name, "destination": filtered.name, "cutoffHz": 12000, "blockFrames": 2}
            Draft202012Validator(tools[high_pass]["inputSchema"]).validate(params)
            reply = await call("tools/call", {"name": high_pass, "arguments": params})
            assert not reply.get("isError"), reply
            result = reply["structuredContent"]
            Draft202012Validator(tools[high_pass]["outputSchema"]).validate(result)
            assert result["artifact"] == {"name": filtered.name, "mediaType": "audio/wav"}
            assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                             "outputFrames": 3, "cutoffHz": 12000, "tailFrames": 0}
            with wave.open(str(filtered), "rb") as audio:
                assert struct.unpack("<6h", audio.readframes(3)) == (-16384, 16384, 24576, -16984, -8192, 600)
            direct = directory / "direct-high-pass.wav"
            command = Path(__file__).with_name("portable_dsp_high_pass_wav.py")
            subprocess.check_output([sys.executable, "-B", command, library, source, direct,
                                     "--cutoff-hz", "12000", "--block-frames", "1"])
            assert direct.read_bytes() == filtered.read_bytes()
            expected_files.update((filtered.name, direct.name))
            excerpt = directory / "high-pass-excerpt.wav"
            excerpt_args = params | {"destination": excerpt.name, "startFrame": 1, "frameCount": 1}
            Draft202012Validator(tools[high_pass]["inputSchema"]).validate(excerpt_args)
            reply = await call("tools/call", {"name": high_pass, "arguments": excerpt_args})
            assert not reply.get("isError"), reply
            result = reply["structuredContent"]
            Draft202012Validator(tools[high_pass]["outputSchema"]).validate(result)
            measured = result["audioResult"]
            assert (measured["startFrame"], measured["frameCount"], measured["outputFrames"]) == (1, 1, 1)
            with wave.open(str(filtered), "rb") as full, wave.open(str(excerpt), "rb") as selected:
                full.setpos(1)
                assert selected.readframes(1) == full.readframes(1)
            expected_files.add(excerpt.name)
            for fields, code in (({"cutoffHz": 24000}, "invalid_input"), ({"cutoffHz": False}, "invalid_request"),
                                 ({"destination": "../bad.wav"}, "invalid_audio_name")):
                reply = await call("tools/call", {
                    "name": high_pass, "arguments": params | {"destination": "bad-high-pass.wav"} | fields,
                })
                assert reply.get("isError") and reply["structuredContent"]["code"] == code
        if without_fir:
            reply = await call("tools/call", {"name": "portable_dsp_wav_fir", "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            fir = tools["portable_dsp_wav_fir"]
            kernel = {"source": source.name, "destination": "インパルス応答.wav", "coefficients": [0.5, -0.25],
                      "blockFrames": 1, "includeTail": True}
            Draft202012Validator(fir["inputSchema"]).validate(kernel)
            response = await call("tools/call", {"name": fir["name"], "arguments": kernel})
            assert not response.get("isError"), response
            payload = response["structuredContent"]
            Draft202012Validator(fir["outputSchema"]).validate(payload)
            assert payload["artifact"] == {"name": kernel["destination"], "mediaType": "audio/wav"}
            assert payload["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                              "outputFrames": 4, "coefficientCount": 2, "tailFrames": 1}
            with wave.open(str(directory / kernel["destination"]), "rb") as audio:
                assert audio.getparams()[:4] == (2, 2, 48000, 4)
                assert struct.unpack("<8h", audio.readframes(4)) == (-16384, 16384, 16384, -8792, -4096, 300, 0, 0)
            for overrides, code in (
                ({"coefficients": []}, "invalid_request"),
                ({"coefficients": [True]}, "invalid_request"),
                ({"coefficients": [1, 1e39]}, "processing_failed"),
                ({"destination": "../bad.wav"}, "invalid_audio_name"),
            ):
                rejected = await call("tools/call", {
                    "name": fir["name"], "arguments": kernel | {"destination": "bad.wav"} | overrides,
                })
                assert rejected.get("isError") and rejected["structuredContent"] == {"errorVersion": 1, "code": code}
            expected_files.add(kernel["destination"])
        if gain_plan:
            expected_files.update(await check_gain_plan(
                call, tools[gain_plan_name], library, directory, source, preflight=tools[gain_plan_check_name],
                preview=tools[gain_plan_preview_name]))
        if without_compressor:
            reply = await call("tools/call", {"name": "portable_dsp_wav_compressor", "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            expected_files.update(await check_compression(call, tools["portable_dsp_wav_compressor"], library, directory, source))
        if sidechain:
            expected_files.update(await check_sidechain_compression(
                call, tools[sidechain_name], tools.get(curve_name), library, directory, source,
                fixed_check=tools[sidechain_check_name], curve_check=tools.get(curve_check_name)))
        if without_limiter:
            reply = await call("tools/call", {"name": "portable_dsp_wav_sample_peak_limiter", "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            expected_files.update(await check_limiter(call, tools["portable_dsp_wav_sample_peak_limiter"], library, directory, source))
            expected_files.update(await check_pcm24_limiter(call, tools["portable_dsp_wav_sample_peak_limiter"],
                                                            library, directory))
        if without_lookahead:
            reply = await call("tools/call", {"name": lookahead_name, "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            expected_files.update(await check_lookahead_limiter(call, tools[lookahead_name], library, directory))
            expected_files.update(await check_pcm24_limiter(call, tools[lookahead_name], library, directory,
                                                            lookahead=True))
        if not without_sine:
            expected_files.update(await check_sine_program(call, tools[sine_name], library, directory))
            expected_files.update(await check_sine_send(call, tools[send_name], library, directory))
        else:
            for name in (sine_name, send_name):
                reply = await call("tools/call", {"name": name, "arguments": {}})
                assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        if without_voice_pool:
            reply = await call("tools/call", {"name": pool_name, "arguments": {}})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "unknown_tool"
        else:
            expected_files.update(await check_sine_pool(call, tools[pool_name], library, directory))
        expected_files.update(await check_pcm24_instruments(call, tools, library, directory))
        for name, controls in (
            (sine_name, {}),
            (send_name, {"delayFrames": 2, "dryGain": 1, "sendGain": 0}),
            (pool_name, {"maxVoices": 1, "maxStorageBytes": 4096}),
        ):
            if name in tools:
                for event, unsupported, expected in (
                    ({"frame": 3, "kind": "note-choke", "noteId": 7}, without_note_choke,
                     (0, 16384, 0, 0, 0, 0, 0, 0)),
                    ({"frame": 3, "kind": "note-gain", "noteId": 7, "linearGain": .25}, without_note_gain,
                     (0, 16384, 0, -8192, 0, 8192, 0, -8192)),
                    ({"frame": 3, "kind": "note-frequency", "noteId": 7, "frequencyHz": 6000}, without_note_frequency,
                     (0, 16384, 0, -16384, -11585, 0, 11585, 16384)),
                ):
                    expected_files.update(await check_optional_note_event(
                        call, tools[name], directory, controls, event, unsupported, expected))
        assert source.read_bytes() == original and destination.read_bytes() == written
        assert {entry.name for entry in directory.iterdir()} == expected_files
    finally:
        server.stdin.close()
        _, errors = await asyncio.wait_for(server.communicate(), timeout=10)
        assert server.returncode == 0, errors.decode(errors="replace")


async def check_planar_source_change_detection(directory):
    path = directory / "changing-source.wav"
    preflight = "portable_dsp_inspect_planar_wav_budget"
    render = "portable_dsp_wav_planar_chain"
    for changed_at, expected in ((preflight, [preflight]), (render, [preflight, render]),
                                 ("compare", [preflight, render, "compare"])):
        path.write_bytes(b"original")
        original_stamp = path.stat()
        calls = []

        def change_source(stage):
            calls.append(stage)
            if stage == changed_at:
                path.write_bytes(b"modified")
                os.utime(path, ns=(original_stamp.st_atime_ns, original_stamp.st_mtime_ns + 2_000_000_000))

        async def connect(*_):
            return object()

        async def call(_, name, arguments):
            change_source(name)
            return {"maxLookaheadFrames": 8} if name == preflight else {}

        async def compare(*_):
            change_source("compare")

        with (patch.object(comparison_client, "connect", connect),
              patch.object(comparison_client, "call", call),
              patch.object(comparison_client, "_compare_rendered", compare)):
            try:
                await comparison_client.planar_chain_and_compare(
                    None, None, None, directory, source=path.name, destination="unused.wav",
                    ceiling_db=-6, frames_per_window=1, lookahead_frames=2,
                )
            except RuntimeError as error:
                assert "source WAV changed" in str(error), error
            else:
                raise AssertionError("Expected the comparison to reject a changed source.")
        assert calls == expected
    path.unlink()


async def check_planar_summary_discovery():
    summary_name = "portable_dsp_wav_compare_summary"
    window_name = "portable_dsp_wav_compare_peaks"
    for frames, peak in ((0, 0), (3, 0.25)):
        dimensions = {"startFrame": 0, "frames": frames, "sampleRateHz": 48000, "channels": 1}
        levels = {"beforePeakLinear": [peak * 2], "afterPeakLinear": [peak], "peakDeltaLinear": [-peak],
                  "beforeRmsLinear": [peak], "afterRmsLinear": [peak / 2], "rmsDeltaLinear": [-peak / 2]}
        rendered = {"artifact": {"name": "after.wav"}, "audioResult": {"sourceFrames": frames, "channels": 1}}
        for advertised, expected_tool in ((True, summary_name), (False, window_name)):
            calls = []
            tools = [SimpleNamespace(name=window_name, outputSchema={"properties": {"windows": {"maxItems": 1}}})]
            if advertised:
                tools.append(SimpleNamespace(name=summary_name))

            async def list_tools():
                return SimpleNamespace(tools=tools)

            async def call(_, name, arguments):
                calls.append(name)
                assert arguments["startFrame"] == 0 and arguments["frameCount"] == frames
                if name == summary_name:
                    assert "framesPerWindow" not in arguments
                    return dimensions | levels | {"operation": "comparePeaksSummary", "resultVersion": 1}
                assert arguments["framesPerWindow"] == max(1, frames) and arguments["includeWindowRms"]
                windows = [{"startFrame": 0, "frames": frames} | levels] if frames else []
                return dimensions | {"framesPerWindow": max(1, frames), "windows": windows}

            with patch.object(comparison_client, "call", call):
                result = await comparison_client._summarize_rendered(SimpleNamespace(list_tools=list_tools),
                                                                    "before.wav", rendered)
            assert result == rendered | {"comparisonSummary": dimensions | levels}
            assert calls == [expected_tool]


async def check_sidechain_measurement_file_changes(directory):
    filenames = {role: directory / f"stamp-{role}.wav" for role in ("program", "detector", "output")}
    for changed, phase, curve in (("detector", "render", False), ("detector", "render", True),
                                  ("program", "measure", False), ("output", "measure", False)):
        try:
            filenames["program"].write_bytes(b"before")
            filenames["detector"].write_bytes(b"key___")

            @asynccontextmanager
            async def open_tools(*_):
                yield None, None

            async def render(_, name, arguments):
                expected = {
                    role: {"name": filenames[role].name, "byteLength": len(data), "sha256": sha256(data).hexdigest()}
                    for role, data in (("program", b"before"), ("detector", b"key___"))
                }
                if curve:
                    assert name == "portable_dsp_wav_sidechain_curve"
                    assert arguments["curvePlan"] == {"events": [{"frame": 1, "ratio": 4}]}
                    expected["curvePlanSha256"] = sha256(b'{"events":[{"frame":1,"ratio":4}]}').hexdigest()
                else:
                    assert name == "portable_dsp_wav_sidechain_compressor"
                assert arguments["expectedInputIdentities"] == expected
                filenames["output"].write_bytes(b"render")
                if phase == "render":
                    # Windows can give rapid same-size writes the same timestamps.
                    filenames[changed].write_bytes(b"changed-size")
                return {"artifact": {"name": arguments["destination"]}}

            async def measure(*_):
                assert phase == "measure"
                # Leave the length and mtime unchanged to exercise the second hash.
                path = filenames[changed]
                info = path.stat()
                path.write_bytes(b"change")
                os.utime(path, ns=(info.st_atime_ns, info.st_mtime_ns))
                return {}

            with (patch.object(comparison_client, "open_tools", open_tools),
                  patch.object(comparison_client, "call", render),
                  patch.object(comparison_client, "_compare_rendered", measure)):
                try:
                    await comparison_client.compress_and_compare(
                        None, None, None, directory, source=filenames["program"].name,
                        destination=filenames["output"].name, sidechain=filenames["detector"].name,
                        settings={}, frames_per_window=1,
                        curve_plan={"events": [{"frame": 1.0, "ratio": 4}]} if curve else None,
                    )
                except RuntimeError as error:
                    assert filenames[changed].name in str(error), error
                else:
                    raise AssertionError(f"Expected rejection when {changed} changed during {phase}.")
        finally:
            for path in filenames.values():
                path.unlink(missing_ok=True)


async def check_planar_budget(call, tool, library, source):
    original = source.read_bytes()
    before = set(source.parent.iterdir())
    args = {"source": source.name, "blockFrames": 3, "maxHistoryBytes": 256}
    assert tool["annotations"]["readOnlyHint"] and tool["annotations"]["idempotentHint"]
    assert tool["inputSchema"]["required"] == ["source"]
    reply = await call("tools/call", {"name": tool["name"], "arguments": args})
    assert not reply.get("isError"), reply
    payload = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(payload)
    script = Path(__file__).with_name("portable_dsp_planar_chain_wav.py")
    completed = subprocess.run(
        [sys.executable, "-B", str(script), str(library), str(source), "--inspect-budget", "--block-frames", "3",
         "--max-history-bytes", "256"], capture_output=True, text=True, check=True,
    )
    assert payload == json.loads(completed.stdout)
    small = await call("tools/call", {"name": tool["name"], "arguments": args | {"maxHistoryBytes": 1.0}})
    assert not small.get("isError"), small
    assert small["structuredContent"]["maxLookaheadFrames"] == (None if payload["maxLookaheadFrames"] is None else 0)
    for override, expected in (({"destination": "unexpected.wav"}, "invalid_request"),
                               ({"source": "../source.wav"}, "invalid_audio_name"),
                               ({"source": "absent.wav"}, "input_open")):
        invalid = await call("tools/call", {"name": tool["name"], "arguments": args | override})
        assert invalid.get("isError") and invalid["structuredContent"]["code"] == expected
    assert set(source.parent.iterdir()) == before and source.read_bytes() == original


async def check_planar_chain(call, tool, preview_tool, library, directory):
    source = directory / "planar-in.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 3, 44100, 0, "NONE", "not compressed"))
        pcm = (8388607, 0, 8388607, 0, 0, -1048576)
        audio.writeframes(b"".join(value.to_bytes(3, "little", signed=True) for value in pcm))
    original = source.read_bytes()
    destination = directory / "planar-out.wav"
    args = {"source": source.name, "destination": destination.name, "ceilingDb": -12, "blockFrames": 1}
    assert tool["inputSchema"]["properties"]["ceilingDb"]["default"] == -6
    preview_args = {key: value for key, value in args.items() if key != "destination"} | {"blockFrames": 2}
    assert "destination" not in preview_tool["inputSchema"]["properties"]
    preview = await call("tools/call", {"name": preview_tool["name"], "arguments": preview_args | {
        "includeInputIdentities": True,
    }})
    assert not preview.get("isError"), preview
    assert set(directory.glob("planar*.wav")) == {source}
    Draft202012Validator(preview_tool["outputSchema"]).validate(preview["structuredContent"])
    preview_report = dict(preview["structuredContent"])
    identity = preview_report.pop("inputIdentities")
    stale = await call("tools/call", {"name": tool["name"], "arguments": args | {
        "expectedInputIdentities": identity, "destination": "planar-stale.wav", "ceilingDb": -13,
    }})
    assert stale.get("isError") and stale["structuredContent"]["code"] == "invalid_input", stale
    assert not (directory / "planar-stale.wav").exists()
    args["expectedInputIdentities"] = identity
    reply = await call("tools/call", {"name": tool["name"], "arguments": args})
    assert not reply.get("isError"), reply
    output = reply["structuredContent"]
    assert preview_report == output["audioResult"]
    Draft202012Validator(tool["outputSchema"]).validate(output)
    assert output["artifact"] == {"name": destination.name, "mediaType": "audio/wav"}
    with wave.open(str(destination), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 44100, 3)
        data = audio.readframes(4)
    samples = [int.from_bytes(data[i:i + 3], "little", signed=True) for i in range(0, len(data), 3)]
    peaks = [max(map(abs, samples[channel::2])) / 8388608 for channel in range(2)]
    assert 0 < peaks[1] < peaks[0] <= 10 ** (-12 / 20)
    assert output["audioResult"] == {
        "sampleRateHz": 44100, "channels": 2, "sourceFrames": 3, "outputFrames": 3, "tailFrames": 0,
        "sampleBits": 24, "ceilingDb": -12, "outputPeakLinear": peaks,
    }
    direct = directory / "planar-direct.wav"
    command = [sys.executable, "-B", str(Path(__file__).with_name("portable_dsp_planar_chain_wav.py"))]
    measurement = directory / "planar-preview.json"
    measurement.write_text(json.dumps(preview["structuredContent"]), encoding="utf-8")
    completed = subprocess.run(
        [*command, str(library), str(source), str(direct), "--ceiling-db", "-12",
         "--expected-input-identities", str(measurement)],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(completed.stdout) == output["audioResult"]
    assert direct.read_bytes() == destination.read_bytes()
    custom = directory / "planar-custom.wav"
    custom_args = {key: value for key, value in args.items() if key != "expectedInputIdentities"} | {
        "destination": custom.name, "lookaheadFrames": 6, "maxHistoryBytes": 256,
    }
    custom_reply = await call("tools/call", {"name": tool["name"], "arguments": custom_args})
    assert not custom_reply.get("isError"), custom_reply
    custom_result = custom_reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(custom_result)
    assert custom_result["audioResult"]["latencyFrames"] == 6 and custom_result["audioResult"]["outputFrames"] == 3
    over_budget = await call("tools/call", {"name": tool["name"], "arguments": custom_args | {
        "destination": "budget-planar.wav", "maxHistoryBytes": 1,
    }})
    assert over_budget.get("isError") and over_budget["structuredContent"]["code"] == "invalid_input"
    assert not (directory / "budget-planar.wav").exists()
    published = destination.read_bytes()
    collision = await call("tools/call", {"name": tool["name"], "arguments": args})
    assert collision.get("isError") and collision["structuredContent"]["code"] == "output_open"
    invalid = await call("tools/call", {"name": tool["name"], "arguments": args | {
        "destination": "invalid-planar.wav", "ceilingDb": 1,
    }})
    assert invalid.get("isError") and invalid["structuredContent"]["code"] == "invalid_request"
    assert not (directory / "invalid-planar.wav").exists()
    assert source.read_bytes() == original and destination.read_bytes() == published
    descriptor = json.loads(subprocess.run([*command, "--describe"], capture_output=True, text=True, check=True).stdout)
    assert descriptor["name"] == tool["name"]
    files = {source.name, destination.name, direct.name, custom.name, measurement.name}
    shelf_settings = {}
    cli_options = []
    for field, flag, center, gain in (
        ("lowShelf", "--low-shelf", 450, 6), ("highShelf", "--high-shelf", 6000, -4),
    ):
        if field in tool["inputSchema"]["properties"]:
            shelf_settings[field] = {"centerHz": center, "gainDb": gain}
            cli_options.extend((flag, str(center), str(gain)))
        else:
            del descriptor["outputSchema"]["properties"][field]
            unsupported = await call("tools/call", {"name": tool["name"], "arguments": args | {
                "destination": "unsupported-shelf.wav", field: {"centerHz": center, "gainDb": gain},
            }})
            assert unsupported.get("isError") and unsupported["structuredContent"]["code"] == "invalid_request"
            assert not (directory / "unsupported-shelf.wav").exists()
    assert descriptor["outputSchema"] == tool["outputSchema"]["properties"]["audioResult"]
    if shelf_settings:
        before = set(directory.iterdir())
        preview = await call("tools/call", {"name": preview_tool["name"], "arguments": preview_args | shelf_settings |
                             {"lookaheadFrames": 6, "maxHistoryBytes": 256}})
        assert not preview.get("isError") and set(directory.iterdir()) == before, preview
        result = await call("tools/call", {"name": tool["name"], "arguments": custom_args | shelf_settings | {
            "destination": "planar-shelves.wav",
        }})
        assert not result.get("isError"), result
        content = result["structuredContent"]
        assert preview["structuredContent"] == content["audioResult"]
        Draft202012Validator(tool["outputSchema"]).validate(content)
        assert all(content["audioResult"][field] == settings for field, settings in shelf_settings.items())
        shelf_cli = directory / "planar-shelves-cli.wav"
        completed = subprocess.run(
            [*command, str(library), str(source), str(shelf_cli), "--ceiling-db", "-12",
             "--lookahead-frames", "6", "--max-history-bytes", "256", *cli_options],
            capture_output=True, text=True, check=True,
        )
        assert json.loads(completed.stdout) == content["audioResult"]
        assert shelf_cli.read_bytes() == (directory / "planar-shelves.wav").read_bytes()
        files.update(("planar-shelves.wav", shelf_cli.name))
    return files


async def check_gain_plan(call, tool, library, directory, source, *, preflight=None, preview=None):
    plan = {
        "initialGain": 0.25, "sampleRateHz": 48000, "channels": 2, "frames": 3,
        "events": [{"frame": 1, "linearGain": 0.75, "rampFrames": 2}],
    }
    cli_plan = directory / "gain-plan.json"
    cli_plan.write_text(json.dumps(plan), encoding="utf-8")
    output = directory / "gain-plan.wav"
    cli_output = directory / "gain-plan-cli.wav"
    original = source.read_bytes()
    mcp_plan = plan | {"frames": 3.0, "events": [plan["events"][0] | {"frame": 1.0, "rampFrames": 2.0}]}
    if preflight is not None:
        before = set(directory.iterdir())
        args = {"source": source.name, "gainPlan": mcp_plan}
        assert preflight["annotations"]["readOnlyHint"] and "destination" not in preflight["inputSchema"]["properties"]
        checked = await call("tools/call", {"name": preflight["name"], "arguments": args})
        assert not checked.get("isError"), checked
        Draft202012Validator(preflight["outputSchema"]).validate(checked["structuredContent"])
        script = Path(__file__).with_name("portable_dsp_gain_plan_wav.py")
        cli_check = json.loads(subprocess.check_output([
            sys.executable, "-S", script, "--check", source, "--gain-plan", cli_plan,
        ], timeout=30))
        assert checked["structuredContent"] == cli_check == {
            "sampleRateHz": 48000, "channels": 2, "sourceFrames": 3, "sampleBits": 16,
            "sourceContainerBits": 16, "initialGain": 0.25, "eventCount": 1, "lastEventEndFrameExclusive": 3,
        }
        invalid = args | {"gainPlan": plan | {"events": [plan["events"][0] | {"rampFrames": 3}]}}
        rejected = await call("tools/call", {"name": preflight["name"], "arguments": invalid})
        assert rejected.get("isError") and rejected["structuredContent"]["code"] == "invalid_input", rejected
        assert set(directory.iterdir()) == before
    arguments = {"source": source.name, "destination": output.name, "gainPlan": mcp_plan, "blockFrames": 1,
                 "rejectClipping": True}
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    Draft202012Validator(tool["outputSchema"]).validate(reply["structuredContent"])
    expected = await render_cli("portable_dsp_gain_plan_wav.py", library, source, cli_output,
                                "--gain-plan", cli_plan, "--block-frames", "3", "--reject-clipping")
    assert reply["structuredContent"]["audioResult"] == expected
    assert output.read_bytes() == cli_output.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert struct.unpack("<6h", audio.readframes(3)) == (-8192, 8192, 8192, -600, 1, -1)
    files = {output.name, cli_output.name, cli_plan.name}
    if preview is not None:
        assert preview["annotations"]["readOnlyHint"] and "destination" not in preview["inputSchema"]["properties"]
        before = set(directory.iterdir())
        preview_args = {"source": source.name, "gainPlan": mcp_plan, "blockFrames": 1}
        measured = await call("tools/call", {"name": preview["name"], "arguments": preview_args})
        assert not measured.get("isError"), measured
        levels = measured["structuredContent"]
        Draft202012Validator(preview["outputSchema"]).validate(levels)
        script = Path(__file__).with_name("portable_dsp_gain_plan_wav.py")
        assert levels == json.loads(subprocess.check_output([
            sys.executable, "-S", script, "--preview", library, source, "--gain-plan", cli_plan, "--block-frames", "3",
        ], timeout=30))
        for label, path in (("before", source), ("after", output)):
            with wave.open(str(path), "rb") as audio:
                pcm = struct.unpack("<6h", audio.readframes(3))
            for channel in range(2):
                samples = pcm[channel::2]
                assert levels[f"{label}PeakLinear"][channel] == max(map(abs, samples)) / 32768
                assert levels[f"{label}RmsLinear"][channel] == math.sqrt(sum(s*s for s in samples) / 3) / 32768
        windowed = await call("tools/call", {"name": preview["name"],
                                             "arguments": preview_args | {"framesPerWindow": 2, "blockFrames": 3}})
        assert not windowed.get("isError"), windowed
        windows = windowed["structuredContent"]
        Draft202012Validator(preview["outputSchema"]).validate(windows)
        assert windows == json.loads(subprocess.check_output([
            sys.executable, "-S", script, "--preview", library, source, "--gain-plan", cli_plan,
            "--block-frames", "1", "--frames-per-window", "2",
        ], timeout=30))
        assert [(row["startFrame"], row["frames"]) for row in windows["windows"]] == [(0, 2), (2, 1)]
        assert {name: value for name, value in windows.items() if name not in ("framesPerWindow", "windows")} == levels
        clipping = await call("tools/call", {"name": preview["name"], "arguments": preview_args | {
            "gainPlan": plan | {"initialGain": 2}, "framesPerWindow": 2, "includeClipping": True,
        }})
        assert not clipping.get("isError"), clipping
        clipped = clipping["structuredContent"]
        Draft202012Validator(preview["outputSchema"]).validate(clipped)
        assert clipped["clippedSamples"] == [1, 1]
        assert [row["clippedSamples"] for row in clipped["windows"]] == [[1, 1], [0, 0]]
        assert "clippedSamples" not in levels
        selected = await call("tools/call", {"name": preview["name"], "arguments": preview_args | {
            "startFrame": 2, "frameCount": 1, "framesPerWindow": 1, "includeInputIdentities": True,
        }})
        assert not selected.get("isError"), selected
        selection = selected["structuredContent"]
        Draft202012Validator(preview["outputSchema"]).validate(selection)
        assert (selection["startFrame"], selection["frameCount"]) == (2, 1)
        assert [(row["startFrame"], row["frames"]) for row in selection["windows"]] == [(2, 1)]
        with wave.open(str(output), "rb") as audio:
            audio.setpos(2)
            final_samples = struct.unpack("<2h", audio.readframes(1))
        assert selection["afterPeakLinear"] == [abs(value) / 32768 for value in final_samples]
        assert selection == json.loads(subprocess.check_output([
            sys.executable, "-S", script, "--preview", library, source, "--gain-plan", cli_plan,
            "--frames-per-window", "1", "--start-frame", "2", "--frame-count", "1", "--include-input-identities",
        ], timeout=30))
        identity = selection["inputIdentities"]
        assert identity == {
            "source": {"name": source.name, "byteLength": len(original), "sha256": sha256(original).hexdigest()},
            "gainPlanSha256": sha256(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
            "startFrame": 2, "frameCount": 1,
        }
        excerpt_args = arguments | {"destination": "gain-excerpt.wav", "startFrame": 2, "frameCount": 1,
                                    "expectedInputIdentities": identity}
        excerpt = await call("tools/call", {"name": tool["name"], "arguments": excerpt_args})
        assert not excerpt.get("isError"), excerpt
        Draft202012Validator(tool["outputSchema"]).validate(excerpt["structuredContent"])
        name = excerpt["structuredContent"]["artifact"]["name"]
        with wave.open(str(directory / name), "rb") as audio:
            assert audio.getnframes() == 1 and struct.unpack("<2h", audio.readframes(1)) == final_samples
        cli_excerpt = directory / "gain-excerpt-cli.wav"
        identity_file = directory / "gain-checked-inputs.json"
        identity_file.write_text(json.dumps(identity), encoding="utf-8")
        expected = await render_cli("portable_dsp_gain_plan_wav.py", library, source, cli_excerpt, "--gain-plan", cli_plan,
                                    "--start-frame", "2", "--frame-count", "1", "--block-frames", "3",
                                    "--expected-input-identities", identity_file)
        assert excerpt["structuredContent"]["audioResult"] == expected
        assert cli_excerpt.read_bytes() == (directory / name).read_bytes()
        files.update((name, cli_excerpt.name, identity_file.name))
        for mismatch in ({"startFrame": 1}, {"gainPlan": plan | {"initialGain": 0.5}}, {
            "expectedInputIdentities": identity | {"source": identity["source"] | {"sha256": "0" * 64}},
        }):
            rejected = await call("tools/call", {"name": tool["name"], "arguments": excerpt_args | mismatch | {
                "destination": "gain-stale.wav",
            }})
            assert rejected.get("isError") and rejected["structuredContent"]["code"] == "invalid_input", rejected
        cli_plan.write_text(json.dumps(plan | {"initialGain": 2}), encoding="utf-8")
        assert clipped == json.loads(subprocess.check_output([
            sys.executable, "-S", script, "--preview", library, source, "--gain-plan", cli_plan,
            "--frames-per-window", "2", "--include-clipping",
        ], timeout=30))
        refused = await call("tools/call", {"name": tool["name"], "arguments": arguments | {
            "gainPlan": plan | {"initialGain": 2}, "destination": "gain-rejected.wav",
        }})
        assert refused.get("isError") and refused["structuredContent"]["code"] == "clipping_detected", refused
        rejected = subprocess.run([
            sys.executable, "-S", script, library, source, directory / "gain-rejected-cli.wav",
            "--gain-plan", cli_plan, "--reject-clipping",
        ], capture_output=True, timeout=30)
        assert rejected.returncode == 1 and b"PCM sample range" in rejected.stderr, rejected.stderr
        assert set(directory.iterdir()) == before | {directory / name, cli_excerpt, identity_file}
    for overrides, code in (({"frames": 4}, "invalid_input"),
                            ({"events": [plan["events"][0] | {"rampFrames": 3}]}, "invalid_input"),
                            ({"events": [plan["events"][0] | {"frame": 1.5}]}, "invalid_request")):
        invalid = arguments | {"destination": "gain-invalid.wav", "gainPlan": plan | overrides}
        rejected = await call("tools/call", {"name": tool["name"], "arguments": invalid})
        assert rejected.get("isError") and rejected["structuredContent"]["code"] == code, rejected
    assert not (directory / "gain-invalid.wav").exists()
    assert source.read_bytes() == original
    return files


async def check_compression(call, tool, library, directory, source):
    output = directory / "圧縮.wav"
    cli_output = directory / "compression-cli.wav"
    threshold = -12.041199826559248
    arguments = {"source": source.name, "destination": output.name, "thresholdDb": threshold,
                 "ratio": 2, "releaseFrames": 3, "blockFrames": 1.0}
    validator = Draft202012Validator(tool["inputSchema"])
    validator.check_schema(tool["inputSchema"])
    validator.validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator.check_schema(tool["outputSchema"])
    Draft202012Validator(tool["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    details = result["audioResult"]
    assert details == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3, "outputFrames": 3,
                       "tailFrames": 0, "thresholdDb": threshold, "ratio": 2, "kneeDb": 0,
                       "attackFrames": 0, "releaseFrames": 3, "makeupDb": 0}
    expected = await render_cli("portable_dsp_compressor_wav.py", library, source, cli_output,
                                f"--threshold-db={threshold}", "--ratio", "2", "--release-frames", "3",
                                "--block-frames", "3")
    written = output.read_bytes()
    assert details == expected and written == cli_output.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 3)
        assert struct.unpack("<6h", audio.readframes(3))[:2] == (-16384, 16384)
    for change, code in (
        ({}, "output_open"),
        ({"destination": "../outside.wav"}, "invalid_audio_name"),
        ({"destination": "bad.wav", "ratio": 0.9}, "invalid_request"),
        ({"destination": "bad.wav", "releaseFrames": 1.5}, "invalid_request"),
        ({"destination": "bad.wav", "thresholdDb": True}, "invalid_request"),
    ):
        response = await call("tools/call", {"name": tool["name"], "arguments": arguments | change})
        assert response.get("isError") and response["structuredContent"] == {"errorVersion": 1, "code": code}
    assert output.read_bytes() == written
    pcm24 = directory / "compression-source-pcm24.wav"
    values = (4194304, -2097152, 1048576, 128)
    with wave.open(str(pcm24), "wb") as audio:
        audio.setparams((2, 3, 48000, 2, "NONE", "not compressed"))
        audio.writeframes(b"".join(value.to_bytes(3, "little", signed=True) for value in values))
    compressed = directory / "compressed-pcm24.wav"
    direct = directory / "compressed-pcm24-cli.wav"
    request = arguments | {"source": pcm24.name, "destination": compressed.name}
    reply = await call("tools/call", {"name": tool["name"], "arguments": request})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(result)
    receipt = await render_cli("portable_dsp_compressor_wav.py", library, pcm24, direct,
                               f"--threshold-db={threshold}", "--ratio", "2", "--release-frames", "3",
                               "--block-frames", "2")
    assert receipt == result["audioResult"] and receipt["sampleBits"] == 24
    assert compressed.read_bytes() == direct.read_bytes()
    with wave.open(str(compressed), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 48000, 2)
        assert audio.readframes(2) == b"".join(
            value.to_bytes(3, "little", signed=True) for value in (2965821, -1482910, 835579, 102)
        )
    print("Packed PCM24 compressor: CLI and MCP matched across the release transition.")
    return {output.name, cli_output.name, pcm24.name, compressed.name, direct.name}


async def check_sidechain_compression(call, tool, curve_tool, library, directory, source, *, fixed_check=None, curve_check=None):
    key = directory / "compressor-key.wav"
    with wave.open(str(key), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<3h", *([-32768] * 3)))
    before = source.read_bytes(), key.read_bytes()
    threshold = 20 * math.log10(0.25)
    common = {"source": source.name, "sidechain": key.name, "thresholdDb": threshold, "ratio": 2}
    command = "portable_dsp_compressor_wav.py"
    flags = (f"--threshold-db={threshold}", "--ratio", "2", "--sidechain", key)
    identities = {role: {"name": path.name, "byteLength": len(data), "sha256": sha256(data).hexdigest()}
                  for role, path, data in zip(("program", "detector"), (source, key), before, strict=True)}
    checked = json.loads(await asyncio.to_thread(subprocess.check_output, [
        sys.executable, Path(__file__).with_name(command), "--check-sidechain", source, key,
    ], timeout=30))
    assert checked == {"sampleRateHz": 48000, "sourceFrames": 3, "inputIdentities": identities}
    if fixed_check is not None:
        inputs = {"source": source.name, "sidechain": key.name}
        assert "destination" not in fixed_check["inputSchema"]["properties"]
        reply = await call("tools/call", {"name": fixed_check["name"], "arguments": inputs})
        assert not reply.get("isError"), reply
        Draft202012Validator(fixed_check["outputSchema"]).validate(reply["structuredContent"])
        assert reply["structuredContent"] == checked
        with wave.open(str(key), "wb") as audio:
            audio.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack("<3h", *([-32768] * 3)))
        try:
            reply = await call("tools/call", {"name": fixed_check["name"], "arguments": inputs})
            assert reply.get("isError") and reply["structuredContent"]["code"] == "invalid_input", reply
        finally:
            key.write_bytes(before[1])
    identities = checked["inputIdentities"]
    fixed = common | {"destination": "sidechain.wav", "blockFrames": 1, "expectedInputIdentities": identities}
    result = await call("tools/call", {"name": tool["name"], "arguments": fixed})
    assert not result.get("isError"), result
    Draft202012Validator(tool["outputSchema"]).validate(result["structuredContent"])
    raw = directory / "sidechain-cli.wav"
    identity_path = directory / "sidechain-identities.json"
    identity_path.write_text(json.dumps(identities), encoding="utf-8")
    expected = await render_cli(command, library, source, raw, *flags, "--block-frames", "3",
                                "--expected-input-identities", identity_path)
    assert result["structuredContent"]["audioResult"] == expected
    assert (directory / fixed["destination"]).read_bytes() == raw.read_bytes()
    filenames = {key.name, raw.name, fixed["destination"], identity_path.name}
    stale = fixed | {"destination": "sidechain-stale.wav", "expectedInputIdentities": identities | {
        "detector": identities["detector"] | {"sha256": "0" * 64},
    }}
    refused = await call("tools/call", {"name": tool["name"], "arguments": stale})
    assert refused.get("isError"), refused
    assert not (directory / stale["destination"]).exists()

    gain_db = 20 * math.log10(0.5)
    attenuated = fixed | {"destination": "sidechain-attenuated.wav", "detectorGainDb": gain_db}
    reply = await call("tools/call", {"name": tool["name"], "arguments": attenuated})
    assert not reply.get("isError"), reply
    Draft202012Validator(tool["outputSchema"]).validate(reply["structuredContent"])
    output = directory / attenuated["destination"]
    cli_output = directory / "sidechain-attenuated-cli.wav"
    expected = await render_cli(command, library, source, cli_output, *flags, f"--detector-gain-db={gain_db}",
                                "--block-frames", "3")
    assert reply["structuredContent"]["audioResult"] == expected and expected["detectorGainDb"] == gain_db
    assert output.read_bytes() == cli_output.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert struct.unpack("<6h", audio.readframes(3))[2] == 11585
    invalid = attenuated | {"detectorGainDb": True, "destination": "sidechain-invalid-gain.wav"}
    refused = await call("tools/call", {"name": tool["name"], "arguments": invalid})
    assert refused.get("isError") and refused["structuredContent"]["code"] == "invalid_request", refused
    assert not (directory / invalid["destination"]).exists()
    filenames.update((output.name, cli_output.name))

    if curve_tool is not None:
        plan = {"events": [{"frame": 1, "detectorGainDb": gain_db}, {"frame": 1, "thresholdDb": -24.082399653118497}]}
        path = directory / "sidechain-curve.json"
        path.write_text(json.dumps(plan), encoding="utf-8")
        # JSON Schema accepts 1.0 for integer positions, while the CLI plan uses integers.
        supplied_plan = {"events": [event | {"frame": 1.0} for event in plan["events"]]}
        merged_plan = None
        file_identities = None
        if curve_check is not None:
            check_args = {"source": source.name, "sidechain": key.name, "curvePlan": supplied_plan}
            contents = set(directory.iterdir())
            checked = await call("tools/call", {"name": curve_check["name"], "arguments": check_args})
            assert not checked.get("isError") and curve_check["annotations"]["readOnlyHint"], checked
            measurement = checked["structuredContent"]
            Draft202012Validator(curve_check["outputSchema"]).validate(measurement)
            assert measurement == {"sampleRateHz": 48000, "sourceFrames": 3, "eventCount": 2,
                                   "changeFrameCount": 1, "firstChangeFrame": 1, "lastChangeFrame": 1}
            preview = await call("tools/call", {"name": curve_check["name"], "arguments":
                                 check_args | {"includeMergedEvents": True}})
            assert not preview.get("isError"), preview
            Draft202012Validator(curve_check["outputSchema"]).validate(preview["structuredContent"])
            merged_plan = {"events": [plan["events"][0] | plan["events"][1]]}
            assert preview["structuredContent"] == measurement | {"mergedCurvePlan": merged_plan}
            identified = await call("tools/call", {"name": curve_check["name"], "arguments":
                                    check_args | {"includeInputIdentities": True}})
            assert not identified.get("isError"), identified
            result = identified["structuredContent"]
            Draft202012Validator(curve_check["outputSchema"]).validate(result)
            file_identities = {}
            for role, wav in (("program", source), ("detector", key)):
                data = wav.read_bytes()
                file_identities[role] = {"name": wav.name, "byteLength": len(data), "sha256": sha256(data).hexdigest()}
            file_identities["curvePlanSha256"] = sha256(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
            assert result == measurement | {"inputIdentities": file_identities}
            for changes, code in (
                ({"sidechain": "../detector.wav"}, "invalid_audio_name"),
                ({"curvePlan": {"events": [{"frame": 3, "ratio": 2}]}}, "invalid_input"),
                ({"curvePlan": {"events": [plan["events"][0]] * 2}}, "invalid_input"),
            ):
                rejected = await call("tools/call", {"name": curve_check["name"], "arguments": check_args | changes})
                assert rejected.get("isError") and rejected["structuredContent"]["code"] == code, rejected
            assert set(directory.iterdir()) == contents
        arguments = common | {"destination": "sidechain-curve.wav", "blockFrames": 1, "curvePlan": supplied_plan}
        if file_identities is not None:
            arguments["expectedInputIdentities"] = file_identities
        Draft202012Validator(curve_tool["inputSchema"]).validate(arguments)
        result = await call("tools/call", {"name": curve_tool["name"], "arguments": arguments})
        assert not result.get("isError"), result
        Draft202012Validator(curve_tool["outputSchema"]).validate(result["structuredContent"])
        direct = directory / "sidechain-curve-cli.wav"
        expected = await render_cli(command, library, source, direct, *flags, "--curve-plan", path, "--block-frames", "2")
        assert result["structuredContent"]["audioResult"] == expected and expected["eventCount"] == 2
        rendered = directory / arguments["destination"]
        encoded = rendered.read_bytes()
        assert encoded == direct.read_bytes()
        if merged_plan is not None:
            merged_output = "sidechain-merged.wav"
            merged_arguments = arguments | {"destination": merged_output, "curvePlan": merged_plan}
            stale = await call("tools/call", {"name": curve_tool["name"], "arguments": merged_arguments})
            assert stale.get("isError") and stale["structuredContent"]["code"] == "invalid_input", stale
            assert not (directory / merged_output).exists()
            del merged_arguments["expectedInputIdentities"]
            merged_reply = await call("tools/call", {"name": curve_tool["name"], "arguments":
                                      merged_arguments})
            assert not merged_reply.get("isError"), merged_reply
            assert merged_reply["structuredContent"]["audioResult"]["eventCount"] == 1
            assert (directory / merged_output).read_bytes() == encoded
            filenames.add(merged_output)
        with wave.open(str(rendered), "rb") as audio:
            assert struct.unpack("<6h", audio.readframes(3))[:4] == (-16384, 16384, 5793, -424)
        for overrides, code in (
            ({"sidechain": "../key.wav"}, "invalid_audio_name"),
            ({"sidechain": "C:\\key.wav"}, "invalid_audio_name"),
            ({"sidechain": "missing-key.wav"}, "input_open"),
            ({"curvePlan": {"events": [{"frame": 3, "thresholdDb": -18, "ratio": 2}]}}, "invalid_input"),
            ({"curvePlan": {"events": [plan["events"][0] | {"frame": False}]}}, "invalid_request"),
            ({"curvePlan": {"events": [plan["events"][0] | {"detectorGainDb": 25}]}}, "invalid_request"),
            ({"curvePlan": {"events": [{"frame": 1}]}}, "invalid_request"),
            ({"curvePlan": {"events": [plan["events"][0]] * 2}}, "invalid_input"),
        ):
            reply = await call("tools/call", {"name": curve_tool["name"], "arguments":
                               arguments | {"destination": "sidechain-rejected.wav"} | overrides})
            assert reply.get("isError") and reply["structuredContent"]["code"] == code, reply
        link = directory / "sidechain-link.wav"
        try:
            link.symlink_to(key)
        except OSError:
            pass
        else:
            try:
                reply = await call("tools/call", {"name": curve_tool["name"], "arguments":
                                   arguments | {"destination": "sidechain-rejected.wav", "sidechain": link.name}})
                assert reply.get("isError") and reply["structuredContent"]["code"] == "invalid_audio_name", reply
            finally:
                link.unlink()
        assert not (directory / "sidechain-rejected.wav").exists()
        assert rendered.read_bytes() == encoded
        filenames.update((path.name, direct.name, rendered.name))
    assert (source.read_bytes(), key.read_bytes()) == before
    print("Sidechain compressor: CLI and MCP matched and preserved their inputs.")
    return filenames


async def check_limiter(call, tool, library, directory, source):
    output = directory / "limited.wav"
    cli_output = directory / "limited-cli.wav"
    arguments = {"source": source.name, "destination": output.name, "ceilingDb": -1,
                 "releaseFrames": 3, "blockFrames": 1}
    Draft202012Validator.check_schema(tool["inputSchema"])
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator.check_schema(tool["outputSchema"])
    Draft202012Validator(tool["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    expected = await render_cli("portable_dsp_sample_peak_limiter_wav.py", library, source, cli_output,
                                "--ceiling-db=-1", "--release-frames", "3", "--block-frames", "3")
    written = output.read_bytes()
    assert result["audioResult"] == expected and written == cli_output.read_bytes()
    assert expected["ceilingPcm16"] == 29204 and expected["outputFrames"] == expected["sourceFrames"] == 3
    with wave.open(str(output), "rb") as audio:
        frames = struct.unpack("<6h", audio.readframes(3))
    assert frames[:2] == (-29204, 29204) and all(abs(value) <= 29204 for value in frames)
    for changes, code in (
        ({}, "output_open"),
        ({"destination": "bad.wav", "ceilingDb": 1}, "invalid_request"),
        ({"destination": "bad.wav", "releaseFrames": -1}, "invalid_request"),
    ):
        response = await call("tools/call", {"name": tool["name"], "arguments": arguments | changes})
        assert response.get("isError") and response["structuredContent"] == {"errorVersion": 1, "code": code}
    assert output.read_bytes() == written
    return {output.name, cli_output.name}


async def render_cli(script, library, source, destination, *options):
    command = [sys.executable, "-B", Path(__file__).with_name(script), library, source, destination, *options]
    return json.loads(await asyncio.to_thread(subprocess.check_output, command, timeout=10))


async def check_pcm24_limiter(call, tool, library, directory, *, lookahead=False):
    mode = "lookahead" if lookahead else "peak"
    source = directory / f"{mode}-input-pcm24.wav"
    output = directory / f"{mode}-limited-pcm24.wav"
    direct = directory / f"{mode}-limited-pcm24-cli.wav"
    values = (2097152, -1048576, 1048576, -1048576, -8388608, 4194304)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 3, 48000, 3, "NONE", "not compressed"))
        audio.writeframes(b"".join(value.to_bytes(3, "little", signed=True) for value in values))
    ceiling = 20 * math.log10(0.5)
    request = {"source": source.name, "destination": output.name, "ceilingDb": ceiling, "blockFrames": 1}
    options = [f"--ceiling-db={ceiling}", "--block-frames", "3"]
    if lookahead:
        request |= {"lookaheadFrames": 2, "maxHistoryBytes": 1024}
        options += ["--lookahead-frames", "2", "--max-history-bytes", "1024"]
    reply = await call("tools/call", {"name": tool["name"], "arguments": request})
    assert not reply.get("isError"), reply
    payload = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(payload)
    receipt = await render_cli("portable_dsp_sample_peak_limiter_wav.py", library, source, direct, *options)
    assert receipt == payload["audioResult"] and receipt["ceilingPcm24"] == 4194304
    assert receipt["outputFrames"] == 3 and receipt["tailFrames"] == 0
    assert output.read_bytes() == direct.read_bytes()
    expected = (*values[:4], -4194304, 2097152)
    if lookahead:
        assert receipt["latencyFrames"] == 2
        expected = tuple(value // 2 for value in values)
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 48000, 3)
        assert audio.readframes(3) == b"".join(value.to_bytes(3, "little", signed=True) for value in expected)
    print(f"Packed PCM24 limiter ({mode}): CLI and MCP matched with an unchanged frame count.")
    return {source.name, output.name, direct.name}


async def check_lookahead_limiter(call, tool, library, directory):
    source = directory / "transient.wav"
    output = directory / "anticipatory.wav"
    cli_output = directory / "anticipatory-cli.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<3h", 8192, -8192, -32768))
    original = source.read_bytes()
    arguments = {"source": source.name, "destination": output.name, "ceilingDb": -1,
                 "lookaheadFrames": 2, "maxHistoryBytes": 1024, "blockFrames": 1}
    Draft202012Validator.check_schema(tool["inputSchema"])
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    payload = reply["structuredContent"]
    Draft202012Validator.check_schema(tool["outputSchema"])
    Draft202012Validator(tool["outputSchema"]).validate(payload)
    assert payload["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    cli = await render_cli("portable_dsp_sample_peak_limiter_wav.py", library, source, cli_output,
                           "--ceiling-db=-1", "--lookahead-frames", "2", "--max-history-bytes", "1024",
                           "--block-frames", "3")
    assert payload["audioResult"] == cli
    assert (cli["latencyFrames"], cli["sourceFrames"], cli["outputFrames"], cli["tailFrames"]) == (2, 3, 3, 0)
    written = output.read_bytes()
    assert written == cli_output.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert struct.unpack("<3h", audio.readframes(3)) == (7301, -7301, -29204)
    for changes, code in (
        ({}, "output_open"),
        ({"destination": "bad.wav", "lookaheadFrames": 0}, "invalid_request"),
        ({"destination": "bad.wav", "maxHistoryBytes": 1}, "invalid_input"),
    ):
        response = await call("tools/call", {"name": tool["name"], "arguments": arguments | changes})
        assert response.get("isError") and response["structuredContent"] == {"errorVersion": 1, "code": code}
    assert output.read_bytes() == written and source.read_bytes() == original
    return {source.name, output.name, cli_output.name}


def write_stereo_tones(path, frames, frequencies):
    signal = [round(4096 * math.sin(math.tau * frame * frequency / 48000))
              for frame in range(frames) for frequency in frequencies]
    with wave.open(str(path), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack(f"<{len(signal)}h", *signal))
    return signal


async def check_peaking_eq(call, tool, library, directory):
    source = directory / "eq-tones.wav"
    output = directory / "eq-boost.wav"
    direct = directory / "eq-direct.wav"
    bypass = directory / "eq-bypass.wav"
    frames = 4800
    signal = write_stereo_tones(source, frames, (1200, 6000))
    original = source.read_bytes()
    arguments = {"source": source.name, "destination": output.name, "centerHz": 1200,
                 "qualityFactor": 1, "gainDb": 6, "blockFrames": 257}
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": frames, "outputFrames": frames,
                                    "tailFrames": 0, "centerHz": 1200, "qualityFactor": 1, "gainDb": 6}
    receipt = await render_cli("portable_dsp_peaking_eq_wav.py", library, source, direct,
                               "--center-hz", "1200", "--quality-factor", "1", "--gain-db", "6", "--block-frames", "1024")
    assert receipt == result["audioResult"]
    written = output.read_bytes()
    assert written == direct.read_bytes() and written != original
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, frames)
        audio.setpos(frames - 480)
        processed = struct.unpack("<960h", audio.readframes(480))
    original_tail = signal[-960:]
    gains = [10 * math.log10(sum(x * x for x in processed[channel::2]) /
                            sum(x * x for x in original_tail[channel::2])) for channel in range(2)]
    assert abs(gains[0] - 6) < .01 and abs(gains[1]) < .5, gains
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments | {"destination": bypass.name, "gainDb": 0}})
    assert not reply.get("isError") and bypass.read_bytes() == original
    invalid = directory / "invalid-eq.wav"
    for overrides, code in (({"centerHz": 24000}, "invalid_input"), ({"qualityFactor": 0}, "invalid_request"),
                            ({"source": "../source.wav"}, "invalid_audio_name")):
        reply = await call("tools/call", {"name": tool["name"],
                                         "arguments": arguments | {"destination": invalid.name} | overrides})
        assert reply.get("isError") and reply["structuredContent"]["code"] == code and not invalid.exists(), reply
    repeated = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert repeated.get("isError") and repeated["structuredContent"]["code"] == "output_open"
    assert output.read_bytes() == written and source.read_bytes() == original
    print(f"Peaking EQ: {gains[0]:.3f} dB at 1200 Hz and {gains[1]:.3f} dB at 6000 Hz; CLI and MCP matched.")
    return {source.name, output.name, direct.name, bypass.name}


async def check_centered_filter(call, tool, library, directory):
    effect = tool["name"].removeprefix("portable_dsp_wav_")
    is_notch = effect == "notch"
    center, reference = (60, 120) if is_notch else (1200, 6000)
    source = directory / f"{effect}-tones.wav"
    output = directory / f"{effect}.wav"
    direct = directory / f"{effect}-direct.wav"
    frames = 48000
    signal = write_stereo_tones(source, frames, (center, reference))
    original = source.read_bytes()
    arguments = {"source": source.name, "destination": output.name, "centerHz": center,
                 "qualityFactor": 5, "blockFrames": 257}
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": frames, "outputFrames": frames,
                                    "tailFrames": 0, "centerHz": center, "qualityFactor": 5}
    receipt = await render_cli(f"portable_dsp_{effect}_wav.py", library, source, direct,
                               "--center-hz", str(center), "--quality-factor", "5", "--block-frames", "1024")
    assert receipt == result["audioResult"]
    written = output.read_bytes()
    assert written == direct.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, frames)
        audio.setpos(frames - 4800)
        tail = struct.unpack("<9600h", audio.readframes(4800))
    source_tail = signal[-len(tail):]
    # The quantized input also contains harmonics. Compare the whole-channel
    # residual instead of assuming every sample rounds to PCM16 zero.
    power_ratios = [sum(x * x for x in tail[channel::2]) / sum(x * x for x in source_tail[channel::2])
                    for channel in range(2)]
    gains = [10 * math.log10(ratio) if ratio else -math.inf for ratio in power_ratios]
    if is_notch:
        assert gains[0] < -75 and abs(gains[1]) < .1, gains
    else:
        assert abs(gains[0]) < .01 and gains[1] < -26, gains
    invalid = directory / f"invalid-{effect}.wav"
    for overrides, code in (({"centerHz": 24000}, "invalid_input"), ({"qualityFactor": 0}, "invalid_request"),
                            ({"source": "../source.wav"}, "invalid_audio_name")):
        reply = await call("tools/call", {"name": tool["name"],
                                         "arguments": arguments | {"destination": invalid.name} | overrides})
        assert reply.get("isError") and reply["structuredContent"]["code"] == code and not invalid.exists(), reply
    repeated = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert repeated.get("isError") and repeated["structuredContent"]["code"] == "output_open"
    assert output.read_bytes() == written and source.read_bytes() == original
    print(f"{effect}: {gains[0]:.3f} dB at {center} Hz, {gains[1]:.3f} dB at {reference} Hz; CLI and MCP matched.")
    return {source.name, output.name, direct.name}


async def check_pcm24_filters(call, tools, library, directory):
    band_pass, peaking_eq, notch = (tools[f"portable_dsp_wav_{name}"] for name in ("band_pass", "peaking_eq", "notch"))
    source = directory / "small-pcm24.wav"
    output = directory / "band-pass-pcm24.wav"
    direct = directory / "band-pass-pcm24-direct.wav"
    frames = 4801
    samples = [round(63 * math.sin(math.tau * frame / 40)) for frame in range(frames)]
    data = b"".join(sample.to_bytes(3, "little", signed=True) for sample in samples)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((1, 3, 48000, frames, "NONE", "not compressed"))
        audio.writeframes(data)
    unpadded = source.read_bytes()
    original = unpadded[:4] + struct.pack("<I", len(unpadded) - 7) + unpadded[8:] + b"\x00"
    source.write_bytes(original)
    assert "packed PCM24" in band_pass["description"]
    arguments = {"source": source.name, "destination": output.name, "centerHz": 1200,
                 "qualityFactor": 5, "blockFrames": 257}
    result = await call("tools/call", {"name": band_pass["name"], "arguments": arguments})
    assert not result.get("isError"), result
    Draft202012Validator(band_pass["outputSchema"]).validate(result["structuredContent"])
    receipt = await render_cli("portable_dsp_band_pass_wav.py", library, source, direct,
                               "--center-hz", "1200", "--quality-factor", "5", "--block-frames", "1024")
    assert receipt == result["structuredContent"]["audioResult"] and receipt["sampleBits"] == 24
    written = output.read_bytes()
    assert written == direct.read_bytes() and written != original
    assert struct.unpack_from("<I", written, 4)[0] == len(written) - 8
    assert struct.unpack_from("<I", written, 40)[0] == len(data) and written[-1] == 0
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (1, 3, 48000, frames)
        audio.setpos(frames - 480)
        tail = audio.readframes(480)
    filtered = [int.from_bytes(tail[index:index + 3], "little", signed=True)
                for index in range(0, len(tail), 3)]
    assert max(abs(observed - expected) for observed, expected in zip(filtered, samples[-480:], strict=True)) <= 1
    identity = directory / "pcm24-bypass.wav"
    reply = await call("tools/call", {"name": peaking_eq["name"], "arguments": arguments | {
        "destination": identity.name, "gainDb": 0,
    }})
    assert not reply.get("isError") and identity.read_bytes() == original, reply
    stopped = directory / "notch-pcm24.wav"
    reply = await call("tools/call", {"name": notch["name"], "arguments": arguments | {"destination": stopped.name}})
    assert not reply.get("isError") and reply["structuredContent"]["audioResult"]["sampleBits"] == 24, reply
    with wave.open(str(stopped), "rb") as audio:
        assert audio.getparams()[:4] == (1, 3, 48000, frames)
        audio.setpos(frames - 480)
        assert audio.readframes(480) == bytes(480 * 3)
    truncated = directory / "truncated-pcm24.wav"
    truncated.write_bytes(original[:-2])
    invalid = directory / "invalid-pcm24.wav"
    reply = await call("tools/call", {"name": band_pass["name"], "arguments": arguments | {
        "source": truncated.name, "destination": invalid.name,
    }})
    assert reply.get("isError") and reply["structuredContent"]["code"] == "invalid_input" and not invalid.exists(), reply
    assert source.read_bytes() == original
    files = await check_pcm24_in_32_filter(call, band_pass, library, directory, samples, written)
    for effect, tool in (("band_pass", band_pass), ("peaking_eq", peaking_eq), ("notch", notch)):
        program = f"portable_dsp_{effect}_wav.py"
        full = directory / f"{effect}-centered-full.wav"
        cli = directory / f"{effect}-centered-cli.wav"
        mcp = directory / f"{effect}-centered-mcp.wav"
        gain_cli = ["--gain-db", "6"] if effect == "peaking_eq" else []
        gain_mcp = {"gainDb": 6} if effect == "peaking_eq" else {}
        flags = ["--center-hz", "1200", "--quality-factor", "5", *gain_cli]
        await render_cli(program, library, source, full, *flags, "--block-frames", "1024")
        receipt = await render_cli(program, library, source, cli, *flags, "--block-frames", "7",
                                   "--start-frame", "118", "--frame-count", "37", "--include-clipping")
        request = arguments | gain_mcp | {"destination": mcp.name, "startFrame": 118, "frameCount": 37,
                                          "blockFrames": 13, "includeClipping": True, "rejectClipping": True}
        Draft202012Validator(tool["inputSchema"]).validate(request)
        result = await call("tools/call", {"name": tool["name"], "arguments": request})
        assert not result.get("isError"), result
        payload = result["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(payload)
        assert receipt == payload["audioResult"] and receipt["clippedSamples"] == [0]
        assert (receipt["startFrame"], receipt["frameCount"], receipt["outputFrames"]) == (118, 37, 37)
        assert cli.read_bytes() == mcp.read_bytes()
        with wave.open(str(full), "rb") as complete, wave.open(str(cli), "rb") as excerpt:
            complete.setpos(118)
            pcm = excerpt.readframes(37)
            assert pcm == complete.readframes(37)
        preview = tools[f"portable_dsp_wav_preview_{effect}"]
        assert preview["annotations"]["readOnlyHint"] and "destination" not in preview["inputSchema"]["properties"]
        measure = {key: value for key, value in request.items() if key not in {"destination", "rejectClipping"}}
        measure.update(framesPerWindow=20, includeInputIdentities=True)
        Draft202012Validator(preview["inputSchema"]).validate(measure)
        before = set(directory.iterdir())
        result = await call("tools/call", {"name": preview["name"], "arguments": measure})
        assert not result.get("isError"), result
        levels = result["structuredContent"]
        Draft202012Validator(preview["outputSchema"]).validate(levels)
        command = Path(__file__).with_name(program)
        cli_measurement = subprocess.check_output([
            sys.executable, "-B", command, library, source, *flags, "--preview", "--start-frame", "118",
            "--frame-count", "37", "--block-frames", "7", "--frames-per-window", "20", "--include-clipping",
            "--include-input-identities",
        ])
        assert levels == json.loads(cli_measurement) and before == set(directory.iterdir())
        assert (levels["startFrame"], levels["frameCount"], levels["clippedSamples"]) == (118, 37, [0])
        input_identity = levels["inputIdentities"]
        assert input_identity["source"]["sha256"] == sha256(original).hexdigest()
        assert {key: input_identity[key] for key in ("centerHz", "qualityFactor", "startFrame", "frameCount")} == {
            "centerHz": 1200, "qualityFactor": 5, "startFrame": 118, "frameCount": 37,
        }
        assert input_identity.get("gainDb") == gain_mcp.get("gainDb")
        identity_file = directory / f"{effect}-centered-identities.json"
        identity_file.write_text(json.dumps(input_identity), encoding="utf-8")
        verified_cli = directory / f"{effect}-centered-checked-cli.wav"
        await render_cli(program, library, source, verified_cli, *flags, "--block-frames", "9", "--start-frame", "118",
                         "--frame-count", "37", "--expected-input-identities", identity_file)
        verified_mcp = directory / f"{effect}-centered-checked-mcp.wav"
        checked = request | {"destination": verified_mcp.name, "expectedInputIdentities": input_identity}
        Draft202012Validator(tool["inputSchema"]).validate(checked)
        acceptance = await call("tools/call", {"name": tool["name"], "arguments": checked})
        assert not acceptance.get("isError"), acceptance
        assert verified_cli.read_bytes() == verified_mcp.read_bytes() == cli.read_bytes()
        mismatch_file = directory / "mismatched-centered-input.wav"
        changes = [{"centerHz": 600}, {"qualityFactor": 3}, {"startFrame": 117}]
        if effect == "peaking_eq":
            changes.append({"gainDb": 3})
        for change in changes:
            refusal = await call("tools/call", {"name": tool["name"], "arguments": checked | change | {
                "destination": mismatch_file.name,
            }})
            assert refusal.get("isError") and refusal["structuredContent"]["code"] == "invalid_input", refusal
            assert not mismatch_file.exists()
        assert [(window["startFrame"], window["frames"]) for window in levels["windows"]] == [(118, 20), (138, 17)]
        output_samples = [int.from_bytes(pcm[i:i + 3], "little", signed=True) for i in range(0, len(pcm), 3)]
        for row, values in ((levels, output_samples), (levels["windows"][0], output_samples[:20]),
                            (levels["windows"][1], output_samples[20:])):
            assert row["afterPeakLinear"] == [max(map(abs, values)) / 8388608]
            rms = math.sqrt(sum(sample * sample for sample in values) / len(values)) / 8388608
            assert math.isclose(row["afterRmsLinear"][0], rms, rel_tol=1e-15)
        files.update((full.name, cli.name, mcp.name, identity_file.name, verified_cli.name, verified_mcp.name))
    files.update(await check_centered_eq_clipping(call, peaking_eq, tools["portable_dsp_wav_preview_peaking_eq"], directory))
    print("Centered WAV filters: range outputs matched whole renders, and EQ clipping was reported and refused.")
    print("Packed PCM24: CLI and MCP matched, retaining sub-PCM16 samples and odd data-chunk alignment.")
    return files | {source.name, output.name, direct.name, identity.name, stopped.name, truncated.name}


async def check_centered_eq_clipping(call, tool, preview, directory):
    source = directory / "boost-input.wav"
    destination = directory / "boost-counted.wav"
    blocked = directory / "boost-rejected.wav"
    samples = [round(24576 * math.sin(math.tau * frame / 40)) for frame in range(480)]
    with wave.open(str(source), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<480h", *samples))
    arguments = {"source": source.name, "centerHz": 1200, "qualityFactor": 1, "gainDb": 6,
                 "startFrame": 320, "frameCount": 40, "includeClipping": True}
    result = await call("tools/call", {"name": tool["name"], "arguments": arguments | {"destination": destination.name}})
    assert not result.get("isError"), result
    payload = result["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(payload)
    assert 0 < payload["audioResult"]["clippedSamples"][0] < 40
    measured = await call("tools/call", {"name": preview["name"], "arguments": arguments})
    assert not measured.get("isError"), measured
    assert payload["audioResult"]["clippedSamples"] == measured["structuredContent"]["clippedSamples"]
    result = await call("tools/call", {"name": tool["name"], "arguments": arguments | {
        "destination": blocked.name, "rejectClipping": True,
    }})
    assert result.get("isError") and result["structuredContent"]["code"] == "clipping_detected", result
    assert not blocked.exists()
    return {source.name, destination.name}


def make_mono_pcm_wave(values, *, width=4, valid_bits=24, encoding=0xFFFE, rate=48000):
    fmt = struct.pack("<HHIIHH", encoding, 1, rate, rate * width, width, 8 * width)
    if encoding == 0xFFFE:
        subformat = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt += struct.pack("<HHI", 22, valid_bits, 4) + subformat
    samples_data = b"".join(value.to_bytes(width, "little", signed=True) for value in values)
    chunks = (b"JUNK\x01\x00\x00\x00Z\x00" + b"fmt " + struct.pack("<I", len(fmt)) + fmt
              + b"data" + struct.pack("<I", len(samples_data)) + samples_data
              + b"\x00" * (len(samples_data) % 2))
    return b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks


async def check_pcm24_in_32_filter(call, tool, library, directory, samples, packed_output):
    values = [sample << 8 for sample in samples]
    source = directory / "24-in-32.wav"
    source.write_bytes(make_mono_pcm_wave(values))
    output = directory / "filtered-24-in-32.wav"
    direct = directory / "direct-24-in-32.wav"
    assert "24-in-32 PCM" in tool["description"]
    formats = tool["_meta"]["io.github.yoh-nak/portable-dsp-audio"]
    arguments = {"source": source.name, "destination": output.name,
                 "centerHz": 1200, "qualityFactor": 5, "blockFrames": 257}
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    payload = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(payload)
    receipt = await render_cli("portable_dsp_band_pass_wav.py", library, source, direct,
                               "--center-hz", "1200", "--quality-factor", "5", "--block-frames", "1024")
    assert receipt == payload["audioResult"] and receipt["sampleBits"] == 24 and receipt["sourceContainerBits"] == 32
    assert output.read_bytes() == direct.read_bytes() == packed_output
    tag, = struct.unpack_from("<H", packed_output, 20)
    assert tag == formats["output"]["waveFormatTag"]
    assert formats["output"]["encodingByInputEncoding"]["pcm-s24-in-s32le"] == "pcm-s24le"

    files = {source.name, output.name, direct.name}
    for width, bits, input_samples in ((2, 16, (32767, 0, -32768)), (3, 24, samples)):
        assert formats["input"]["extensibleValidBitsByContainerBits"][str(8 * width)] == [bits]
        ext_source = directory / f"extensible-{bits}.wav"
        ext_output = directory / f"filtered-extensible-{bits}.wav"
        original = make_mono_pcm_wave(input_samples, width=width, valid_bits=bits)
        ext_source.write_bytes(original)
        reply = await call("tools/call", {"name": tool["name"], "arguments": arguments | {
            "source": ext_source.name, "destination": ext_output.name,
        }})
        assert not reply.get("isError"), reply
        result = reply["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(result)
        assert result["audioResult"].get("sampleBits", 16) == bits
        rendered = ext_output.read_bytes()
        assert struct.unpack_from("<H", rendered, 20)[0] == formats["output"]["waveFormatTag"]
        assert struct.unpack_from("<H", rendered, 34)[0] == bits
        if bits == 24:
            assert rendered == packed_output
        assert ext_source.read_bytes() == original
        files.update((ext_source.name, ext_output.name))
    delayed = directory / "delayed-24-in-32.wav"
    delay_request = {"source": source.name, "destination": delayed.name, "delayFrames": 1, "includeTail": True}
    reply = await call("tools/call", {"name": "portable_dsp_wav_delay", "arguments": delay_request})
    assert not reply.get("isError"), reply
    delay_result = reply["structuredContent"]["audioResult"]
    assert delay_result["sampleBits"] == 24 and delay_result["sourceContainerBits"] == 32
    with wave.open(str(delayed), "rb") as audio:
        assert audio.getparams()[:4] == (1, 3, 48000, len(samples) + 1)
        expected = bytes(3) + b"".join(sample.to_bytes(3, "little", signed=True) for sample in samples)
        assert audio.readframes(len(samples) + 1) == expected
    files.add(delayed.name)
    invalid = directory / "invalid-24-in-32-output.wav"
    for name, malformed in (
        ("pcm32-classic", make_mono_pcm_wave(values, encoding=1)),
        ("pcm32-extensible", make_mono_pcm_wave(values, valid_bits=32)),
        ("dirty-padding", make_mono_pcm_wave([*values[:-1], values[-1] | 1])),
        ("truncated-24-in-32", make_mono_pcm_wave(values)[:-1]),
    ):
        bad = directory / f"{name}.wav"
        bad.write_bytes(malformed)
        reply = await call("tools/call", {"name": tool["name"], "arguments": arguments | {
            "source": bad.name, "destination": invalid.name,
        }})
        assert reply.get("isError") and reply["structuredContent"]["code"] == "invalid_input" and not invalid.exists(), reply
        files.add(bad.name)
    print("24-in-32: CLI and MCP matched packed PCM24 input; rejected full-width, padded and truncated data.")
    return files


async def check_pcm24_cutoff_filters(call, tools, library, directory, *, without_high_pass):
    source = directory / "cutoff-pcm24.wav"
    frames = 481
    # Constant left and right channels below one PCM16 step, with different signs.
    dc = (129).to_bytes(3, "little", signed=True) + (-63).to_bytes(3, "little", signed=True)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 3, 48000, frames, "NONE", "not compressed"))
        audio.writeframes(dc * frames)
    files = {source.name}
    functions = ("low_pass",) if without_high_pass else ("low_pass", "high_pass")
    for effect in functions:
        tool = tools[f"portable_dsp_wav_{effect}"]
        output = directory / f"{effect}-pcm24.wav"
        direct = directory / f"{effect}-pcm24-cli.wav"
        arguments = {"source": source.name, "destination": output.name, "cutoffHz": 12000, "blockFrames": 127}
        result = await call("tools/call", {"name": tool["name"], "arguments": arguments})
        assert not result.get("isError"), result
        payload = result["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(payload)
        receipt = await render_cli(f"portable_dsp_{effect}_wav.py", library, source, direct,
                                   "--cutoff-hz", "12000", "--block-frames", "256")
        assert receipt == payload["audioResult"] and receipt["sampleBits"] == 24
        assert output.read_bytes() == direct.read_bytes()
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (2, 3, 48000, frames)
            audio.setpos(frames - 16)
            expected = dc if effect == "low_pass" else bytes(6)
            assert audio.readframes(16) == expected * 16
        files.update((output.name, direct.name))
    tool = tools["portable_dsp_wav_delay"]
    output = directory / "delay-pcm24.wav"
    direct = directory / "delay-pcm24-cli.wav"
    arguments = {"source": source.name, "destination": output.name, "delayFrames": 1,
                 "blockFrames": 127, "includeTail": True}
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    payload = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(payload)
    receipt = await render_cli("portable_dsp_delay_wav.py", library, source, direct,
                               "--delay-frames", "1", "--block-frames", "256", "--include-tail")
    assert receipt == payload["audioResult"] and receipt["sampleBits"] == 24
    assert output.read_bytes() == direct.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 48000, frames + 1)
        assert audio.readframes(frames + 1) == bytes(6) + dc * frames
    files.update((output.name, direct.name))
    if "portable_dsp_wav_fir" in tools:
        tool = tools["portable_dsp_wav_fir"]
        output = directory / "fir-pcm24.wav"
        direct = directory / "fir-pcm24-cli.wav"
        arguments = {"source": source.name, "destination": output.name, "coefficients": [1, -1],
                     "blockFrames": 127, "includeTail": True}
        reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
        assert not reply.get("isError"), reply
        payload = reply["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(payload)
        receipt = await render_cli("portable_dsp_fir_wav.py", library, source, direct,
                                   "--coefficients-json", "[1,-1]", "--block-frames", "256", "--include-tail")
        assert receipt == payload["audioResult"] and receipt["sampleBits"] == 24
        assert output.read_bytes() == direct.read_bytes()
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (2, 3, 48000, frames + 1)
            tail = (-129).to_bytes(3, "little", signed=True) + (63).to_bytes(3, "little", signed=True)
            assert audio.readframes(frames + 1) == dc + bytes(6 * (frames - 1)) + tail
        files.update((output.name, direct.name))
        print("Packed PCM24 FIR: CLI and MCP matched, including the last tap of the response.")
    if "portable_dsp_wav_preview_low_pass_plan" in tools:
        files.update(await check_pcm24_cutoff_plan_preview(call, tools, library, directory))
    files.update(await check_pcm24_fixed_filter_excerpts(call, tools, library, directory, functions))
    if not without_high_pass:
        files.update(await check_high_pass_clipping_guard(call, tools, directory))
    print("Packed PCM24 cutoff filters: CLI and MCP matched, with low-pass DC retained and high-pass DC removed when available.")
    return files


async def check_high_pass_clipping_guard(call, tools, directory):
    source = directory / "high-pass-clipping-pcm24.wav"
    source.write_bytes(make_mono_pcm_wave([-8388608] * 64 + [8388607] * 2, width=3, encoding=1))
    preview = tools["portable_dsp_wav_preview_high_pass"]
    settings = {"source": source.name, "cutoffHz": 100, "startFrame": 64, "frameCount": 2}
    reply = await call("tools/call", {"name": preview["name"], "arguments": settings | {
        "includeClipping": True, "includeInputIdentities": True,
    }})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    assert result["clippedSamples"] == [2]
    tool = tools["portable_dsp_wav_high_pass"]
    blocked = directory / "high-pass-clipping-rejected.wav"
    arguments = settings | {"destination": blocked.name, "rejectClipping": True,
                            "expectedInputIdentities": result["inputIdentities"]}
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert reply.get("isError") and reply["structuredContent"]["code"] == "clipping_detected", reply
    assert not blocked.exists()
    output = directory / "high-pass-clipping-counted.wav"
    arguments.update(destination=output.name, rejectClipping=False, includeClipping=True)
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    payload = reply["structuredContent"]
    Draft202012Validator(tool["outputSchema"]).validate(payload)
    assert payload["audioResult"]["clippedSamples"] == result["clippedSamples"]
    with wave.open(str(output), "rb") as audio:
        assert audio.readframes(2) == (8388607).to_bytes(3, "little", signed=True) * 2
    return {source.name, output.name}


async def check_pcm24_fixed_filter_excerpts(call, tools, library, directory, functions):
    samples = [170, -119, 17, -77, 89, -23, 63, -146]
    sources = {"packed": make_mono_pcm_wave(samples, width=3, encoding=1)}
    if sys.version_info >= (3, 12):
        sources["24-in-32"] = make_mono_pcm_wave([sample << 8 for sample in samples])
    files = set()
    for encoding, content in sources.items():
        source = directory / f"fixed-filter-{encoding}.wav"
        source.write_bytes(content)
        files.add(source.name)
        for effect in functions:
            tool = tools[f"portable_dsp_wav_{effect}"]
            filename = f"portable_dsp_{effect}_wav.py"
            full = directory / f"{effect}-{encoding}-full.wav"
            direct = directory / f"{effect}-{encoding}-excerpt-cli.wav"
            excerpt = directory / f"{effect}-{encoding}-excerpt-mcp.wav"
            await render_cli(filename, library, source, full, "--cutoff-hz", "12000", "--block-frames", "8")
            receipt = await render_cli(filename, library, source, direct, "--cutoff-hz", "12000", "--block-frames", "2",
                                       "--start-frame", "2", "--frame-count", "3")
            arguments = {"source": source.name, "destination": excerpt.name, "cutoffHz": 12000,
                         "startFrame": 2, "frameCount": 3, "blockFrames": 4}
            Draft202012Validator(tool["inputSchema"]).validate(arguments)
            reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
            assert not reply.get("isError"), reply
            payload = reply["structuredContent"]
            Draft202012Validator(tool["outputSchema"]).validate(payload)
            assert receipt == payload["audioResult"] and receipt["sampleBits"] == 24
            assert (receipt["startFrame"], receipt["frameCount"], receipt["outputFrames"]) == (2, 3, 3)
            assert receipt.get("sourceContainerBits") == (32 if encoding == "24-in-32" else None)
            assert direct.read_bytes() == excerpt.read_bytes()
            if encoding == "24-in-32":
                assert excerpt.read_bytes() == (directory / f"{effect}-packed-excerpt-mcp.wav").read_bytes()
            with wave.open(str(full), "rb") as complete, wave.open(str(excerpt), "rb") as selected:
                complete.setpos(2)
                assert selected.getparams()[:4] == (1, 3, 48000, 3)
                pcm = selected.readframes(3)
                assert pcm == complete.readframes(3)
            preview = tools[f"portable_dsp_wav_preview_{effect}"]
            assert preview["annotations"]["readOnlyHint"] and "destination" not in preview["inputSchema"]["properties"]
            measure = {"source": source.name, "cutoffHz": 12000, "startFrame": 2, "frameCount": 3,
                       "blockFrames": 4, "framesPerWindow": 2, "includeClipping": True, "includeInputIdentities": True}
            Draft202012Validator(preview["inputSchema"]).validate(measure)
            directory_before = set(directory.iterdir())
            reply = await call("tools/call", {"name": preview["name"], "arguments": measure})
            assert not reply.get("isError"), reply
            levels = reply["structuredContent"]
            Draft202012Validator(preview["outputSchema"]).validate(levels)
            command = Path(__file__).with_name(filename)
            cli = subprocess.check_output([sys.executable, "-B", command, library, source, "--preview",
                                           "--cutoff-hz", "12000", "--start-frame", "2", "--frame-count", "3",
                                           "--block-frames", "2", "--frames-per-window", "2", "--include-clipping",
                                           "--include-input-identities"])
            assert levels == json.loads(cli) and directory_before == set(directory.iterdir())
            identities = levels["inputIdentities"]
            assert identities["source"]["sha256"] == sha256(content).hexdigest()
            assert (identities["cutoffHz"], identities["startFrame"], identities["frameCount"]) == (12000, 2, 3)
            receipt_json = directory / f"{effect}-{encoding}-identities.json"
            receipt_json.write_text(json.dumps(identities), encoding="utf-8")
            bound = directory / f"{effect}-{encoding}-bound.wav"
            await render_cli(filename, library, source, bound, "--cutoff-hz", "12000", "--block-frames", "1",
                             "--start-frame", "2", "--frame-count", "3", "--expected-input-identities", receipt_json)
            assert bound.read_bytes() == excerpt.read_bytes()
            verified = directory / f"{effect}-{encoding}-bound-mcp.wav"
            request = arguments | {"destination": verified.name, "expectedInputIdentities": identities}
            Draft202012Validator(tool["inputSchema"]).validate(request)
            accepted = await call("tools/call", {"name": tool["name"], "arguments": request})
            assert not accepted.get("isError"), accepted
            assert verified.read_bytes() == excerpt.read_bytes()
            rejected = directory / "mismatched-fixed-preview.wav"
            for mismatch in ({"cutoffHz": 6000}, {"startFrame": 1}):
                reply = await call("tools/call", {"name": tool["name"], "arguments": request | {
                    "destination": rejected.name, **mismatch,
                }})
                assert reply.get("isError") and not rejected.exists(), reply
            files.update((receipt_json.name, bound.name, verified.name))
            if encoding == "24-in-32":
                preview_json = directory / f"{effect}-preview.json"
                preview_json.write_text(json.dumps(levels), encoding="utf-8")
                verifier = Path(__file__).with_name("verify_fixed_filter_preview.py")
                checked = json.loads(subprocess.check_output([
                    sys.executable, "-B", verifier, source, verified, preview_json, "--replay-library", library,
                ]))
                assert checked["replayed"] is True and checked["verifiedWindows"] == 2
                assert checked["output"]["sha256"] == sha256(verified.read_bytes()).hexdigest()
                files.add(preview_json.name)
            output_samples = [int.from_bytes(pcm[i:i + 3], "little", signed=True) for i in range(0, len(pcm), 3)]
            assert (levels["startFrame"], levels["frameCount"], levels["clippedSamples"]) == (2, 3, [0])
            assert levels["sampleBits"] == 24 and levels.get("sourceContainerBits") == receipt.get("sourceContainerBits")
            assert [(row["startFrame"], row["frames"]) for row in levels["windows"]] == [(2, 2), (4, 1)]
            for row, values in ((levels, output_samples), (levels["windows"][0], output_samples[:2]),
                                (levels["windows"][1], output_samples[2:])):
                assert row["afterPeakLinear"] == [max(map(abs, values)) / 8388608]
                rms = math.sqrt(sum(value * value for value in values) / len(values)) / 8388608
                assert math.isclose(row["afterRmsLinear"][0], rms, rel_tol=1e-15)
            files.update((full.name, direct.name, excerpt.name))
    print("Fixed PCM24 cutoff excerpts: CLI and MCP audio and preview levels matched full renders.")
    return files


async def check_pcm24_cutoff_plan_preview(call, tools, library, directory):
    preview = tools["portable_dsp_wav_preview_low_pass_plan"]
    render = tools["portable_dsp_wav_low_pass_plan"]
    samples = [170, -119, 17, -77, 89, -23, 63, -146]
    arguments = {"cutoffHz": 12000, "changes": [{"frame": 1, "cutoffHz": 6000}, {"frame": 3, "cutoffHz": 3000}],
                 "startFrame": 2, "frameCount": 3, "blockFrames": 3}
    changes = directory / "pcm24-cutoff-plan.json"
    changes.write_text(json.dumps(arguments["changes"]), encoding="utf-8")
    script = Path(__file__).with_name("portable_dsp_low_pass_wav.py")
    inputs = [("packed", make_mono_pcm_wave(samples, width=3, encoding=1)),
              ("24-in-32", make_mono_pcm_wave([sample << 8 for sample in samples]))]
    files = {changes.name}
    first_report = first_wav = first_identity = None
    for encoding, wav in inputs:
        source = directory / f"cutoff-plan-{encoding}.wav"
        output = directory / f"cutoff-plan-{encoding}-render.wav"
        source.write_bytes(wav)
        reply = await call("tools/call", {"name": preview["name"], "arguments": arguments | {
            "source": source.name, "framesPerWindow": 2, "includeInputIdentities": True,
        }})
        assert not reply.get("isError"), reply
        report = reply["structuredContent"]
        Draft202012Validator(preview["outputSchema"]).validate(report)
        assert report["sampleBits"] == 24
        assert report.get("sourceContainerBits", 24) == (24 if encoding == "packed" else 32)
        assert [(row["startFrame"], row["frames"]) for row in report["windows"]] == [(2, 2), (4, 1)]
        cli = subprocess.check_output([
            sys.executable, "-B", script, library, source, "--preview", "--cutoff-hz", "12000",
            "--cutoff-plan", changes, "--start-frame", "2", "--frame-count", "3", "--frames-per-window", "2",
            "--include-input-identities", "--block-frames", "1",
        ])
        assert report == json.loads(cli)
        identity = report["inputIdentities"]
        assert identity["source"]["sha256"] == sha256(wav).hexdigest()
        request = {"name": render["name"], "arguments": arguments | {
            "source": source.name, "destination": output.name, "expectedInputIdentities": identity,
        }}
        result = await call("tools/call", request)
        assert not result.get("isError"), result
        receipt = result["structuredContent"]
        Draft202012Validator(render["outputSchema"]).validate(receipt)
        assert receipt["audioResult"]["sampleBits"] == 24
        assert receipt["audioResult"].get("sourceContainerBits", 24) == (24 if encoding == "packed" else 32)
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (1, 3, 48000, 3)
            raw = audio.readframes(3)
        filtered = [int.from_bytes(raw[i:i + 3], "little", signed=True) for i in range(0, len(raw), 3)]
        assert any(filtered) and any(sample % 256 for sample in filtered)
        for label, values in (("before", samples[2:5]), ("after", filtered)):
            for row, subset in ((report, values), (report["windows"][0], values[:2]), (report["windows"][1], values[2:])):
                assert row[f"{label}PeakLinear"] == [max(map(abs, subset)) / 2**23]
                assert row[f"{label}RmsLinear"] == [math.sqrt(sum(sample**2 for sample in subset) / len(subset)) / 2**23]
        comparable = {key: value for key, value in report.items() if key not in ("inputIdentities", "sourceContainerBits")}
        if encoding == "packed":
            first_report, first_wav, first_identity = comparable, output.read_bytes(), identity
        else:
            assert comparable == first_report and output.read_bytes() == first_wav
            rejected = await call("tools/call", {"name": render["name"], "arguments": request["arguments"] | {
                "destination": "cutoff-plan-wrong-source.wav", "expectedInputIdentities": first_identity,
            }})
            assert rejected.get("isError") and rejected["structuredContent"]["code"] == "invalid_input", rejected
            gain_preview = tools.get("portable_dsp_wav_preview_gain_plan")
            if gain_preview is not None:
                gain = await call("tools/call", {"name": gain_preview["name"], "arguments": {
                    "source": source.name, "gainPlan": {"initialGain": 1, "events": []},
                    "startFrame": 2, "frameCount": 3,
                }})
                assert not gain.get("isError"), gain
                gain_report = gain["structuredContent"]
                Draft202012Validator(gain_preview["outputSchema"]).validate(gain_report)
                assert gain_report["sampleBits"] == 24 and gain_report["sourceContainerBits"] == 32
                for metric in ("PeakLinear", "RmsLinear"):
                    assert gain_report["before" + metric] == gain_report["after" + metric] == report["before" + metric]
        assert source.read_bytes() == wav
        files.update((source.name, output.name))

    dirty = directory / "cutoff-plan-dirty-tail.wav"
    dirty.write_bytes(make_mono_pcm_wave([*(sample << 8 for sample in samples[:-1]), (samples[-1] << 8) | 1]))
    rejected = await call("tools/call", {"name": preview["name"], "arguments": arguments | {"source": dirty.name}})
    assert rejected.get("isError") and rejected["structuredContent"]["code"] == "invalid_input", rejected
    print("24-bit cutoff plan: packed and 24-in-32 previews matched the rendered PCM; invalid trailing padding was rejected.")
    return files | {dirty.name}


async def check_saturation(call, tool, library, directory, source, effect, samples, *, width=2):
    destination = effect + ("-pcm24.wav" if width == 3 else ".wav")
    arguments = {"source": source.name, "destination": destination, "drive": 2, "ceiling": .5, "mix": .5,
                 "blockFrames": 2}
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    result = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not result.get("isError"), result
    Draft202012Validator(tool["outputSchema"]).validate(result["structuredContent"])
    output = directory / destination
    with wave.open(str(output), "rb") as audio:
        frames = len(samples) // 2
        assert audio.getparams()[:4] == (2, width, 48000, frames)
        assert audio.readframes(frames) == b"".join(value.to_bytes(width, "little", signed=True) for value in samples)
    cli = Path(__file__).with_name(f"portable_dsp_{effect}_wav.py")
    with tempfile.TemporaryDirectory() as folder:
        direct = Path(folder) / "direct.wav"
        report = json.loads(subprocess.check_output([
            sys.executable, "-B", cli, library, source, direct, "--drive", "2", "--ceiling", ".5", "--mix", ".5",
            "--block-frames", "1",
        ]))
        assert report == result["structuredContent"]["audioResult"]
        assert direct.read_bytes() == output.read_bytes()
    if width == 3:
        assert report["sampleBits"] == 24
        print(f"Packed PCM24 {effect}: CLI and MCP matched, including samples below one PCM16 step.")
    for changes, code in (({}, "output_open"), ({"destination": "bad.wav", "ceiling": 0}, "invalid_request")):
        rejected = await call("tools/call", {"name": tool["name"], "arguments": arguments | changes})
        assert rejected.get("isError") and rejected["structuredContent"]["code"] == code, rejected
    return destination


async def check_optional_note_event(call, tool, directory, controls, event, unsupported, expected):
    program = {
        "programVersion": 1, "sampleRateHz": 48000, "channels": 1, "frames": 8,
        "attackFrames": 0, "releaseFrames": 4, "events": [
            {"frame": 0, "kind": "note-on", "noteId": 7, "frequencyHz": 12000, "linearGain": .5},
            event,
        ],
    }
    destination = f"{tool['name']}_{event['kind']}.wav"
    arguments = {"program": program, "destination": destination, "blockFrames": 2} | controls
    validation = Draft202012Validator(tool["inputSchema"])
    assert validation.is_valid(arguments) == (not unsupported)
    result = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    if unsupported:
        assert result.get("isError") and result["structuredContent"]["code"] == "invalid_request", result
        assert not (directory / destination).exists()
        return set()
    assert not result.get("isError"), result
    Draft202012Validator(tool["outputSchema"]).validate(result["structuredContent"])
    with wave.open(str(directory / destination), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 8)
        assert struct.unpack("<8h", audio.readframes(8)) == expected
    return {destination}


async def check_pcm24_instruments(call, tools, library, directory):
    event = {"frame": 0, "kind": "note-on", "noteId": 7, "frequencyHz": 12000, "linearGain": 2 ** -18}
    program = {"programVersion": 1, "sampleRateHz": 48000, "channels": 1, "frames": 5,
               "attackFrames": 0, "releaseFrames": 0, "events": [event]}
    files = set()
    for name, controls, options, samples in (
        ("sine_voice", {}, [], (0, 32, 0, -32, 0)),
        ("sine_delay_send", {"delayFrames": 1, "dryGain": .5, "sendGain": .25},
         ["--delay-send", "1", ".5", ".25"], (0, 16, 8, -16, -8)),
        ("sine_voice_pool", {"maxVoices": 2, "maxStorageBytes": 4096},
         ["--voice-pool", "2", "4096"], (0, 64, 0, -64, 0)),
    ):
        tool = tools.get(f"portable_dsp_wav_{name}")
        if tool is None:
            continue
        notes = program | {"events": [event, event | {"noteId": 8}]} if name == "sine_voice_pool" else program
        output = directory / f"{name}-pcm24.wav"
        direct = directory / f"{name}-pcm24-cli.wav"
        program_path = directory / f"{name}-pcm24.json"
        program_path.write_text(json.dumps(notes), encoding="utf-8")
        advertised = tool["_meta"]["io.github.yoh-nak/portable-dsp-audio"]
        assert set(advertised) == {"output"}
        profile = advertised["output"]
        assert profile["encodings"] == ["pcm-s16le", "pcm-s24le"]
        assert profile["encodingBySampleBits"] == {"16": "pcm-s16le", "24": "pcm-s24le"}
        request = {"program": notes, "destination": output.name, "blockFrames": 1, "sampleBits": 24} | controls
        reply = await call("tools/call", {"name": tool["name"], "arguments": request})
        assert not reply.get("isError"), reply
        payload = reply["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(payload)
        receipt = await render_cli("portable_dsp_sine_voice_wav.py", library, program_path, direct,
                                   "--block-frames", "5", "--sample-bits", "24", *options)
        assert receipt == payload["audioResult"] and receipt["sampleBits"] == 24
        assert output.read_bytes() == direct.read_bytes()
        tag, = struct.unpack_from("<H", output.read_bytes(), 20)
        bits, = struct.unpack_from("<H", output.read_bytes(), 34)
        assert tag == profile["waveFormatTag"] == 1
        assert profile["encodingBySampleBits"][str(bits)] == "pcm-s24le"
        with wave.open(str(output), "rb") as audio:
            assert audio.getparams()[:4] == (1, 3, 48000, 5)
            assert audio.readframes(5) == b"".join(value.to_bytes(3, "little", signed=True) for value in samples)
        print(f"Packed PCM24 {name}: CLI and MCP matched below one PCM16 step.")
        files.update((program_path.name, output.name, direct.name))
        if name == "sine_voice":
            delayed = directory / "sine-pcm24-delayed.wav"
            reply = await call("tools/call", {"name": "portable_dsp_wav_delay", "arguments": {
                "source": output.name, "destination": delayed.name, "delayFrames": 1,
            }})
            assert not reply.get("isError") and reply["structuredContent"]["audioResult"]["sampleBits"] == 24, reply
            with wave.open(str(delayed), "rb") as audio:
                assert audio.getparams()[:4] == (1, 3, 48000, 5)
                expected = (0, *samples[:-1])
                assert audio.readframes(5) == b"".join(value.to_bytes(3, "little", signed=True) for value in expected)
            files.add(delayed.name)
    return files


async def check_sine_program(call, tool, library, directory):
    output = directory / "voice.wav"
    cli_output = directory / "voice-cli.wav"
    program_path = directory / "voice.json"
    program = {"programVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 8,
               "attackFrames": 4, "releaseFrames": 4, "events": [
                   {"frame": 0, "kind": "note-on", "noteId": 7, "frequencyHz": 12000, "linearGain": 1},
                   {"frame": 4, "kind": "note-off", "noteId": 7},
               ]}
    arguments = {"destination": output.name, "program": program, "blockFrames": 1}
    Draft202012Validator.check_schema(tool["inputSchema"])
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator.check_schema(tool["outputSchema"])
    Draft202012Validator(tool["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    program_path.write_text(json.dumps(program), encoding="utf-8")
    expected = await render_cli("portable_dsp_sine_voice_wav.py", library, program_path, cli_output,
                                "--block-frames", "5")
    written = output.read_bytes()
    assert expected == result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "outputFrames": 8, "eventCount": 2}
    assert written == cli_output.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert struct.unpack("<16h", audio.readframes(8))[::2] == (0, 16384, 0, -32768, 0, 16384, 0, 0)
    for changes, code in (
        ({}, "output_open"),
        ({"destination": "../voice.wav"}, "invalid_audio_name"),
        ({"destination": "bad.wav", "source": "source.wav"}, "invalid_request"),
        ({"destination": "bad.wav", "program": program | {"frames": 2}}, "invalid_input"),
    ):
        failure = await call("tools/call", {"name": tool["name"], "arguments": arguments | changes})
        assert failure.get("isError") and failure["structuredContent"] == {"errorVersion": 1, "code": code}
    assert output.read_bytes() == written
    return {output.name, cli_output.name, program_path.name}


async def check_sine_send(call, tool, library, directory):
    program_path = directory / "voice.json"
    output = directory / "ディレイ音源.wav"
    cli_output = directory / "voice-send-cli.wav"
    arguments = {"destination": output.name, "program": json.loads(program_path.read_bytes()), "blockFrames": 1,
                 "delayFrames": 2, "dryGain": .5, "sendGain": .25}
    Draft202012Validator.check_schema(tool["inputSchema"])
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator.check_schema(tool["outputSchema"])
    Draft202012Validator(tool["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    expected = await render_cli("portable_dsp_sine_voice_wav.py", library, program_path, cli_output,
                                "--block-frames", "3", "--delay-send", "2", ".5", ".25")
    written = output.read_bytes()
    assert expected == result["audioResult"]
    assert written == cli_output.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert struct.unpack("<16h", audio.readframes(8))[::2] == (0, 8192, 0, -12288, 0, 0, 0, 4096)
    for changes, code in (
        ({}, "output_open"),
        ({"destination": "../voice.wav"}, "invalid_audio_name"),
        ({"destination": "bad.wav", "delayFrames": 0}, "invalid_request"),
        ({"destination": "bad.wav", "sendGain": 2}, "invalid_request"),
        ({"destination": "bad.wav", "source": "source.wav"}, "invalid_request"),
    ):
        failure = await call("tools/call", {"name": tool["name"], "arguments": arguments | changes})
        assert failure.get("isError") and failure["structuredContent"] == {"errorVersion": 1, "code": code}
    assert output.read_bytes() == written
    return {output.name, cli_output.name}


async def check_sine_pool(call, tool, library, directory):
    program_path = Path(__file__).with_name("sine_chord_program.json")
    program = json.loads(program_path.read_bytes())
    output = directory / "和音.wav"
    cli_output = directory / "chord-cli.wav"
    arguments = {"program": program, "destination": output.name, "blockFrames": 257,
                 "maxVoices": 3, "maxStorageBytes": 4096}
    Draft202012Validator.check_schema(tool["inputSchema"])
    Draft202012Validator(tool["inputSchema"]).validate(arguments)
    reply = await call("tools/call", {"name": tool["name"], "arguments": arguments})
    assert not reply.get("isError"), reply
    result = reply["structuredContent"]
    Draft202012Validator.check_schema(tool["outputSchema"])
    Draft202012Validator(tool["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    expected = await render_cli("portable_dsp_sine_voice_wav.py", library, program_path, cli_output,
                                "--block-frames", "4096", "--voice-pool", "3", "4096")
    written = output.read_bytes()
    assert result["audioResult"] == expected == {"sampleRateHz": 48000, "channels": 2, "outputFrames": 48000,
                                                "eventCount": 6, "maxVoices": 3, "maxStorageBytes": 4096}
    assert written == cli_output.read_bytes()
    for changes, code in (
        ({}, "output_open"),
        ({"destination": "bad.wav", "maxVoices": 2}, "invalid_input"),
        ({"destination": "bad.wav", "maxStorageBytes": 1}, "invalid_input"),
        ({"destination": "bad.wav", "maxVoices": 0}, "invalid_request"),
    ):
        failure = await call("tools/call", {"name": tool["name"], "arguments": arguments | changes})
        assert failure.get("isError") and failure["structuredContent"] == {"errorVersion": 1, "code": code}
    assert output.read_bytes() == written
    return {output.name, cli_output.name}


def check_chain(library, inspect_adapter, wav_tool, directory, *, delay_only, without_fir, without_compressor,
                without_hard_clip, without_tanh, without_high_pass, without_planar_chain, sidechain_evidence=None):
    script = Path(__file__).with_name("portable_dsp_delay_inspect_mcp.py")
    command = [sys.executable, script, library, inspect_adapter, wav_tool, directory]
    report = json.loads(subprocess.check_output([*command, "source.wav", "連携.wav", "--delay-frames", "2"], timeout=30))
    assert report["artifact"] == {"name": "連携.wav", "mediaType": "audio/wav"}
    assert report["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                     "outputFrames": 5, "delayFrames": 2, "tailFrames": 2}
    assert report["sourcePeakFrames"] == [0, 0]
    assert report["outputPeakFrames"] == [2, 2]
    assert report["peakFrameDelta"] == [2, 2]
    with wave.open(str(directory / "連携.wav"), "rb") as audio:
        assert struct.unpack("=10h", audio.readframes(5)) == (0, 0, 0, 0, -32768, 32767, 16384, -1200, 1, -1)

    with wave.open(str(directory / "empty.wav"), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    empty = json.loads(subprocess.check_output([*command, "empty.wav", "empty-out.wav", "--delay-frames", "2"], timeout=30))
    assert empty["audioResult"]["outputFrames"] == 0
    assert empty["sourcePeakFrames"] == empty["outputPeakFrames"] == empty["peakFrameDelta"] == [None]

    if not delay_only:
        source = directory / "filter-input.wav"
        with wave.open(str(source), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack("=6h", 32767, 0, 0, 0, -32768, 0))
        original = source.read_bytes()
        filtered = json.loads(subprocess.check_output([
            *command, source.name, "filter-out.wav", "--cutoff-hz", "12000", "--frames-per-window", "2",
        ], timeout=30))
        assert filtered["artifact"]["name"] == "filter-out.wav"
        assert filtered["audioResult"]["outputFrames"] == 3
        first, tail = filtered["comparison"]["windows"]
        assert (first["startFrame"], first["frames"], tail["startFrame"], tail["frames"]) == (0, 2, 2, 1)
        assert first["beforePeakLinear"] == [32767 / 32768, 0] and tail["beforePeakLinear"] == [1, 0]
        assert first["afterPeakLinear"] == [23987 / 32768, 0] and tail["afterPeakLinear"] == [22266 / 32768, 0]
        expected_rms = math.sqrt((23987 ** 2 + 6427 ** 2) / 2) / 32768
        assert math.isclose(first["afterRmsLinear"][0], expected_rms, rel_tol=1e-15)
        assert math.isclose(first["rmsDeltaLinear"][0], expected_rms - 32767 / (32768 * math.sqrt(2)), rel_tol=1e-15)
        assert tail["rmsDeltaLinear"] == [22266 / 32768 - 1, 0]
        assert source.read_bytes() == original

    if not without_high_pass:
        check_high_pass_chain(command, directory)

    if not without_fir:
        source = directory / "fir-input.wav"
        with wave.open(str(source), "wb") as audio:
            audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(struct.pack("<2h", 16384, 0))
        original = source.read_bytes()
        arguments = ["--coefficients-json", "[0.5, 0.25, -0.125]", "--frames-per-window", "2"]
        filtered = json.loads(subprocess.check_output([*command, source.name, "畳み込み.wav", *arguments], timeout=30))
        assert filtered["artifact"] == {"name": "畳み込み.wav", "mediaType": "audio/wav"}
        assert filtered["audioResult"] == {"sampleRateHz": 48000, "channels": 1, "sourceFrames": 2,
                                            "outputFrames": 4, "tailFrames": 2, "coefficientCount": 3}
        prefix, = filtered["comparison"]["windows"]
        assert (prefix["startFrame"], prefix["frames"]) == (0, 2)
        assert prefix["beforePeakLinear"] == [0.5] and prefix["afterPeakLinear"] == [0.25]
        assert math.isclose(prefix["beforeRmsLinear"][0], math.sqrt(0.125), rel_tol=1e-15)
        assert math.isclose(prefix["afterRmsLinear"][0], math.sqrt(0.0390625), rel_tol=1e-15)
        tail, = filtered["tailInspection"]["windows"]
        assert (tail["startFrame"], tail["frames"], tail["peakLinear"]) == (2, 2, [0.0625])
        assert math.isclose(tail["rmsLinear"][0], math.sqrt(0.001953125), rel_tol=1e-15)
        with wave.open(str(directory / filtered["artifact"]["name"]), "rb") as audio:
            assert struct.unpack("<4h", audio.readframes(4)) == (8192, 4096, -2048, 0)
        assert source.read_bytes() == original
        empty = json.loads(subprocess.check_output([*command, "empty.wav", "empty-fir.wav", *arguments], timeout=30))
        assert empty["comparison"]["windows"] == [] and empty["tailInspection"] is None

    if not without_compressor:
        check_compression_chain(command, directory)
        backend = load_library(library)
        if hasattr(backend, "portable_dsp_c_compressor_process_sidechain"):
            curve = all(
                hasattr(backend, f"portable_dsp_c_compressor_{suffix}")
                for suffix in ("create_with_curve", "process_sidechain_curve_planar")
            )
            check_sidechain_compression_chain(command, directory, library, curve=curve, evidence=sidechain_evidence)
            check_linked_stereo_detector(command, directory, library, curve=curve, evidence=sidechain_evidence)
            check_sidechain_pcm24_levels(command, directory, curve=curve, library=library, evidence=sidechain_evidence)
    if not without_planar_chain:
        check_planar_inspection_chain(command, directory)
    if not without_hard_clip:
        check_saturation_chain(command, directory, "--hard-clip", (-24576, 24576, 16384, -1800, 2, -2))
    if not without_tanh:
        check_saturation_chain(command, directory, "--tanh-saturation", (-24571, 24570, 16089, -1791, 2, -2))


def check_planar_inspection_chain(command, directory):
    args = ["--planar-chain-ceiling-db", "-12", "--frames-per-window", "2"]
    original = (directory / "planar-in.wav").read_bytes()
    custom_settings = ["--lookahead-frames", "6", "--max-history-bytes", "256"]
    report = json.loads(subprocess.check_output(
        [*command, "planar-in.wav", "planar-inspected.wav", *args, *custom_settings], timeout=30,
    ))
    assert report["artifact"] == {"name": "planar-inspected.wav", "mediaType": "audio/wav"}
    assert report["audioResult"]["outputFrames"] == 3 and report["audioResult"]["sampleBits"] == 24
    assert report["audioResult"]["latencyFrames"] == 6
    assert report["comparison"]["afterSampleBits"] == 24
    first, last = report["comparison"]["windows"]
    assert (first["startFrame"], first["frames"], last["startFrame"], last["frames"]) == (0, 2, 2, 1)
    assert first["afterPeakLinear"][1] == 0 < last["afterPeakLinear"][1]
    assert first["afterRmsLinear"][1] == 0 and last["afterRmsLinear"][1] == last["afterPeakLinear"][1]
    peaks = [first["afterPeakLinear"][0], last["afterPeakLinear"][1]]
    assert report["inspectionPeakLinear"] == report["audioResult"]["outputPeakLinear"] == peaks
    assert (directory / "planar-in.wav").read_bytes() == original
    assert (directory / "planar-inspected.wav").read_bytes() == (directory / "planar-custom.wav").read_bytes()
    for lookahead_args in ([], ["--lookahead-frames", "6"]):
        over_budget = subprocess.run(
            [*command, "planar-in.wav", "planar-preflight-rejected.wav", *args,
             "--max-history-bytes", "1", *lookahead_args],
            capture_output=True, text=True, timeout=30, check=False,
        )
        assert over_budget.returncode != 0 and not over_budget.stdout, over_budget
        assert "history budget allows at most 0 lookahead frames" in over_budget.stderr, over_budget
        assert not (directory / "planar-preflight-rejected.wav").exists()
        assert (directory / "planar-in.wav").read_bytes() == original
    invalid_mode = subprocess.run(
        [*command, "empty.wav", "planar-wrong-mode.wav", "--delay-frames", "2", *custom_settings],
        capture_output=True, text=True, timeout=30, check=False,
    )
    assert invalid_mode.returncode == 2 and "with --planar-chain-ceiling-db" in invalid_mode.stderr
    assert not (directory / "planar-wrong-mode.wav").exists()
    empty = json.loads(subprocess.check_output(
        [*command, "empty.wav", "planar-empty-inspected.wav", *args], timeout=30,
    ))
    assert empty["comparison"]["windows"] == []
    assert empty["inspectionPeakLinear"] == empty["audioResult"]["outputPeakLinear"] == [0]

    source = directory / "planar-long.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(8191 * 4) + struct.pack("<4h", 32767, 0, 0, -8192))
    long_report = json.loads(subprocess.check_output(
        [*command, source.name, "planar-long-inspected.wav", *args], timeout=60,
    ))
    comparison = long_report["comparison"]
    assert (comparison["startFrame"], comparison["frames"], comparison["framesPerWindow"]) == (0, 8193, 2)
    windows = comparison["windows"]
    assert len(windows) == 4097
    assert [(window["startFrame"], window["frames"]) for window in windows] == [
        (start, min(2, 8193 - start)) for start in range(0, 8193, 2)
    ]
    assert windows[4095]["afterPeakLinear"][1] == 0 < windows[4096]["afterPeakLinear"][1]
    peaks = [windows[4095]["afterPeakLinear"][0], windows[4096]["afterPeakLinear"][1]]
    assert long_report["inspectionPeakLinear"] == long_report["audioResult"]["outputPeakLinear"] == peaks
    assert long_report["audioResult"]["outputFrames"] == 8193

    summary_report = json.loads(subprocess.check_output(
        [*command, source.name, "planar-long-summary.wav", *args, "--summary-only"], timeout=60,
    ))
    summary = summary_report["comparisonSummary"]
    assert "comparison" not in summary_report and "windows" not in summary
    assert (summary["startFrame"], summary["frames"], summary["channels"]) == (0, 8193, 2)
    assert summary["afterPeakLinear"] == summary_report["inspectionPeakLinear"] == peaks
    assert (directory / "planar-long-summary.wav").read_bytes() == (directory / "planar-long-inspected.wav").read_bytes()
    for path, key in ((source, "beforeRmsLinear"), (directory / "planar-long-summary.wav", "afterRmsLinear")):
        with wave.open(str(path), "rb") as audio:
            samples = struct.unpack("<16386h", audio.readframes(8193))
        expected = [math.sqrt(sum(value ** 2 for value in samples[channel::2]) / 8193) / 32768
                    for channel in range(2)]
        assert all(math.isclose(found, reference, rel_tol=1e-15)
                   for found, reference in zip(summary[key], expected, strict=True))
    assert summary["rmsDeltaLinear"] == [
        after - before for before, after in zip(summary["beforeRmsLinear"], summary["afterRmsLinear"], strict=True)
    ]
    empty_summary = json.loads(subprocess.check_output(
        [*command, "empty.wav", "planar-empty-summary.wav", *args, "--summary-only"], timeout=60,
    ))
    assert empty_summary["comparisonSummary"]["frames"] == 0
    assert empty_summary["comparisonSummary"]["beforeRmsLinear"] == [0]
    assert empty_summary["comparisonSummary"]["afterRmsLinear"] == [0]
    assert empty_summary["inspectionPeakLinear"] == [0]


def check_high_pass_chain(command, directory):
    source = directory / "constant-input.wav"
    output = directory / "dc-measured.wav"
    frames = 4801
    levels = (8192, -4096)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<2h", *levels) * frames)
    original = source.read_bytes()
    result = json.loads(subprocess.check_output([
        *command, source.name, output.name, "--high-pass-hz", "20", "--frames-per-window", "1200",
    ], timeout=30))
    assert result["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": frames,
                                     "outputFrames": frames, "cutoffHz": 20, "tailFrames": 0}
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, frames)
        pcm = struct.unpack(f"<{2 * frames}h", audio.readframes(frames))
    assert pcm[:2] == (8181, -4091) and pcm[-2:] == (0, 0)
    windows = result["comparison"]["windows"]
    assert [(row["startFrame"], row["frames"]) for row in windows] == [
        (0, 1200), (1200, 1200), (2400, 1200), (3600, 1200), (4800, 1),
    ]
    for row in windows:
        assert row["beforePeakLinear"] == row["beforeRmsLinear"] == [.25, .125]
        start, end = row["startFrame"], row["startFrame"] + row["frames"]
        for channel in (0, 1):
            samples = pcm[2 * start + channel:2 * end:2]
            assert row["afterPeakLinear"][channel] == max(map(abs, samples)) / 32768
            rms = math.sqrt(sum(value ** 2 for value in samples) / len(samples)) / 32768
            assert math.isclose(row["afterRmsLinear"][channel], rms, rel_tol=1e-15)
    assert source.read_bytes() == original


def check_saturation_chain(command, directory, option, expected_pcm):
    source = directory / "source.wav"
    destination = directory / (option[2:] + "-measured.wav")
    original = source.read_bytes()
    result = json.loads(subprocess.check_output([
        *command, source.name, destination.name, option, "2", ".5", ".5", "--frames-per-window", "2",
    ], timeout=30))
    assert result["artifact"] == {"name": destination.name, "mediaType": "audio/wav"}
    assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3, "outputFrames": 3,
                                      "tailFrames": 0, "drive": 2, "ceiling": .5, "mix": .5}
    first, tail = result["comparison"]["windows"]
    assert (first["startFrame"], first["frames"], tail["startFrame"], tail["frames"]) == (0, 2, 2, 1)
    assert first["beforePeakLinear"] == [1, 32767 / 32768]
    with wave.open(str(destination), "rb") as audio:
        pcm = struct.unpack("<6h", audio.readframes(3))
    assert pcm == expected_pcm
    assert first["afterPeakLinear"] == [max(abs(pcm[i]), abs(pcm[i + 2])) / 32768 for i in (0, 1)]
    assert tail["afterPeakLinear"] == [abs(sample) / 32768 for sample in pcm[4:]]
    expected_before = math.sqrt((1 + .5 ** 2) / 2)
    expected_after = math.sqrt((pcm[0] ** 2 + pcm[2] ** 2) / 2) / 32768
    assert math.isclose(first["beforeRmsLinear"][0], expected_before, rel_tol=1e-15)
    assert math.isclose(first["afterRmsLinear"][0], expected_after, rel_tol=1e-15)
    assert math.isclose(first["rmsDeltaLinear"][0], expected_after - expected_before, rel_tol=1e-15)
    assert source.read_bytes() == original


def check_sidechain_compression_chain(command, directory, library, *, curve, evidence=None):
    directory = directory / "sidechain-measurement"
    write_sidechain_fixture(directory)
    command = [*command[:-1], directory]
    source = directory / "program.wav"
    key = directory / "detector.wav"
    original = source.read_bytes(), key.read_bytes()
    settings = ["--threshold-db=-12.041199826559248", "--ratio", "2", "--frames-per-window", "1"]
    fixed = json.loads(subprocess.check_output([
        *command, source.name, "sidechain-measured.wav", *settings, "--sidechain", key.name,
    ], timeout=60))
    assert fixed["sidechain"] == {"detector": key.name}
    assert "curvePlanSha256" not in fixed
    assert fixed["comparison"]["windows"][1]["afterPeakLinear"][0] == 0.25
    reports = [fixed]
    path = directory / "curve.json"
    if curve:
        plan = json.loads(path.read_bytes())
        result = json.loads(subprocess.check_output([
            *command, source.name, "sidechain-curve-measured.wav", *settings,
            "--sidechain", key.name, "--curve-plan", path,
        ], timeout=60))
        assert result["sidechain"] == {"detector": key.name, "curvePlan": plan}
        digest = sha256(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        assert result["curvePlanSha256"] == digest
        assert result["audioResult"]["eventCount"] == 1
        reports.append(result)
        first, changed, last = result["comparison"]["windows"]
        assert [(row["startFrame"], row["frames"]) for row in (first, changed, last)] == [(0, 1), (1, 1), (2, 1)]
        assert first["afterPeakLinear"][0] == first["afterRmsLinear"][0] == 0.5
        assert changed["beforePeakLinear"][0] == changed["beforeRmsLinear"][0] == 0.5
        assert changed["afterPeakLinear"][0] == changed["afterRmsLinear"][0] == 0.0625
        assert changed["peakDeltaLinear"][0] == changed["rmsDeltaLinear"][0] == -0.4375
        refused = subprocess.run([
            *command, source.name, "curve-without-key.wav", *settings, "--curve-plan", path,
        ], capture_output=True, check=False, timeout=30)
        assert refused.returncode != 0 and b"Use --curve-plan with --sidechain." in refused.stderr
        assert not (directory / "curve-without-key.wav").exists()
    for report in reports:
        for role, name in (("program", source.name), ("detector", key.name), ("output", report["artifact"]["name"])):
            data = (directory / name).read_bytes()
            assert report["fileIdentities"][role] == {
                "name": name, "byteLength": len(data), "sha256": sha256(data).hexdigest(),
            }
        check_saved_sidechain_report(report, directory)
    assert (source.read_bytes(), key.read_bytes()) == original
    if evidence is not None:
        if not curve:
            raise RuntimeError("Sidechain evidence requires both fixed and automated rendering.")
        evidence.mkdir()
        for name in (source.name, key.name, path.name):
            copyfile(directory / name, evidence / name)
        for kind, report in zip(("fixed", "automated"), reports, strict=True):
            name = report["artifact"]["name"]
            copyfile(directory / name, evidence / name)
            (evidence / f"{kind}.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    check_detector_gain_measurements(command, directory, library, settings, curve=curve, evidence=evidence)
    if curve:
        check_curve_gain_replay(command, directory, library, settings, evidence=evidence)
    print("Measured fixed and available automated sidechain renders through separate MCP processes.")


def check_curve_gain_replay(command, fixture, library, settings, *, evidence):
    directory = fixture / "detector-gain-curve"
    directory.mkdir()
    source = directory / "program.wav"
    detector = directory / "detector.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<10h", *((16384, -8192) * 5)))
    with wave.open(str(detector), "wb") as audio:
        audio.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(b"\0\0\0\0\0\x80" * 5)
    event = {"thresholdDb": -12.041199826559248, "ratio": 2}
    gain_plan = {"events": [event | {"frame": 0, "detectorGainDb": -6.020599913279624},
                            event | {"frame": 1, "thresholdDb": -18.06179973983887},
                            event | {"frame": 3, "detectorGainDb": 6.020599913279624},
                            event | {"frame": 4, "detectorGainDb": 0}]}
    plan_path = directory / "curve.json"
    plan_path.write_text(json.dumps(gain_plan), encoding="utf-8")
    inputs = {path: path.read_bytes() for path in (source, detector, plan_path)}
    receipt = directory / "report.json"
    output = "rendered.wav"
    receipt.write_bytes(subprocess.check_output([
        *command[:-1], directory, source.name, output, *settings, "--sidechain", detector.name,
        "--detector-gain-db=6.020599913279624", "--curve-plan", plan_path,
    ], timeout=60))
    report = json.loads(receipt.read_bytes())
    assert report["sidechain"]["curvePlan"] == gain_plan
    assert report["audioResult"]["detectorGainDb"] == 6.020599913279624
    with wave.open(str(directory / output), "rb") as audio:
        assert struct.unpack("<10h", audio.readframes(5)) == (11585, -5793, 8192, -4096, 8192, -4096, 5793, -2896, 8192, -4096)
    verifier = Path(__file__).with_name("portable_dsp_wav_identity.py")
    replay = json.loads(subprocess.check_output([
        sys.executable, "-S", verifier, receipt, directory, "--replay-library", library,
        "--replay-block-frames", "1", "--replay-block-frames", "2", "--replay-block-frames", "5",
    ], timeout=30))
    assert replay["replayedOutput"] == report["fileIdentities"]["output"]
    sparse = {"events": [
        {"frame": 0, "detectorGainDb": -6.020599913279624},
        {"frame": 1, "thresholdDb": -18.06179973983887},
        {"frame": 3, "thresholdDb": -12.041199826559248, "detectorGainDb": 6.020599913279624},
        {"frame": 4, "detectorGainDb": 0},
    ]}
    sparse_plan = directory / "sparse-curve.json"
    sparse_plan.write_text(json.dumps(sparse), encoding="utf-8")
    sparse_receipt = directory / "sparse-report.json"
    sparse_receipt.write_bytes(subprocess.check_output([
        *command[:-1], directory, source.name, "sparse-rendered.wav", *settings, "--sidechain", detector.name,
        "--detector-gain-db=6.020599913279624", "--curve-plan", sparse_plan,
    ], timeout=60))
    sparse_report = json.loads(sparse_receipt.read_bytes())
    assert sparse_report["sidechain"]["curvePlan"] == sparse
    assert (directory / "sparse-rendered.wav").read_bytes() == (directory / output).read_bytes()
    sparse_replay = json.loads(subprocess.check_output([
        sys.executable, "-S", verifier, sparse_receipt, directory, "--replay-library", library,
        "--replay-block-frames", "1", "--replay-block-frames", "5",
    ], timeout=30))
    assert sparse_replay["replayedOutput"] == sparse_report["fileIdentities"]["output"]
    events = sparse["events"]
    split = {"events": [*events[:2], {"frame": 3, "detectorGainDb": events[2]["detectorGainDb"]},
                        {"frame": 3, "thresholdDb": events[2]["thresholdDb"]}, events[3]]}
    split_plan = directory / "split-curve.json"
    split_plan.write_text(json.dumps(split), encoding="utf-8")
    split_receipt = directory / "split-report.json"
    split_receipt.write_bytes(subprocess.check_output([
        *command[:-1], directory, source.name, "split-rendered.wav", *settings, "--sidechain", detector.name,
        "--detector-gain-db=6.020599913279624", "--curve-plan", split_plan,
    ], timeout=60))
    split_report = json.loads(split_receipt.read_bytes())
    assert split_report["sidechain"]["curvePlan"] == split
    assert split_report["audioResult"]["eventCount"] == 5
    assert (directory / "split-rendered.wav").read_bytes() == (directory / output).read_bytes()
    split_replay = json.loads(subprocess.check_output([
        sys.executable, "-S", verifier, split_receipt, directory, "--replay-library", library,
        "--replay-block-frames", "1", "--replay-block-frames", "5",
    ], timeout=30))
    assert split_replay["replayedOutput"] == split_report["fileIdentities"]["output"]
    assert all(path.read_bytes() == data for path, data in inputs.items())
    if evidence is not None:
        capture = evidence / directory.name
        capture.mkdir()
        for path in directory.iterdir():
            copyfile(path, capture / path.name)
    bad_count = directory / "split-wrong-count.json"
    split_report["audioResult"]["eventCount"] = 4
    bad_count.write_text(json.dumps(split_report), encoding="utf-8")
    refused = subprocess.run([sys.executable, "-S", verifier, "--verify-levels", bad_count, directory],
                             capture_output=True, timeout=30)
    assert refused.returncode == 1 and b"eventCount does not match" in refused.stderr
    print("Replayed detector gain changes from the saved sidechain curve.")


def check_detector_gain_measurements(command, fixture, library, settings, *, curve, evidence):
    directory = fixture / "detector-gain"
    directory.mkdir()
    for name in ("program.wav", "detector.wav", "curve.json"):
        copyfile(fixture / name, directory / name)
    key = directory / "detector-pcm24.wav"
    with wave.open(str(key), "wb") as audio:
        audio.setparams((2, 3, 48000, 0, "NONE", "not compressed"))
        audio.writeframes((b"\0\0\0" + (-8388608).to_bytes(3, "little", signed=True)) * 3)
    inputs = {path: path.read_bytes() for path in directory.iterdir()}
    verifier = Path(__file__).with_name("portable_dsp_wav_identity.py")
    cases = (
        ("attenuated", "detector.wav", -6.020599913279624, ["--curve-plan", directory / "curve.json"] if curve else [],
         (0.0625 / 0.5) ** 0.75 if curve else (0.25 / 0.5) ** 0.5),
        ("boosted", key.name, 6.020599913279624, [], (0.25 / 2) ** 0.5),
    )
    for name, detector, gain_db, curve_flags, expected_gain in cases:
        report_path = directory / f"{name}.json"
        output_name = f"{name}.wav"
        report_path.write_bytes(subprocess.check_output([
            *command[:-1], directory, "program.wav", output_name, *settings, "--sidechain", detector,
            f"--detector-gain-db={gain_db}", *curve_flags,
        ], timeout=60))
        report = json.loads(report_path.read_bytes())
        assert report["audioResult"]["detectorGainDb"] == gain_db
        replay = json.loads(subprocess.check_output([
            sys.executable, "-S", verifier, report_path, directory, "--replay-library", library,
            "--replay-block-frames", "1", "--replay-block-frames", "3",
        ], timeout=30))
        assert replay["replayedOutput"] == report["fileIdentities"]["output"]
        with wave.open(str(directory / output_name), "rb") as audio:
            pcm = struct.unpack("<6h", audio.readframes(3))
            assert pcm[2:4] == (round(16384 * expected_gain), round(-1200 * expected_gain))
    assert all(path.read_bytes() == data for path, data in inputs.items())
    if evidence is not None:
        capture = evidence / directory.name
        capture.mkdir()
        for path in directory.iterdir():
            copyfile(path, capture / path.name)
    print("Measured and replayed detector attenuation and unclipped PCM24 boost.")


def check_linked_stereo_detector(command, directory, library, *, curve, evidence=None):
    directory = directory / "linked-stereo-detector"
    directory.mkdir()
    command = [*command[:-1], directory]
    inputs = {
        "program.wav": (2, 2, (16384, -8192) * 4),
        "stereo-key.wav": (2, 3, (0, 0, 1, -8388608, -8388608, 1, 0, 0)),
        "mono-key.wav": (1, 2, (0, -32768, -32768, 0)),
    }
    for name, (channels, width, samples) in inputs.items():
        with wave.open(str(directory / name), "wb") as audio:
            audio.setparams((channels, width, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(b"".join(sample.to_bytes(width, "little", signed=True) for sample in samples))
    originals = {name: (directory / name).read_bytes() for name in inputs}
    settings = ["--threshold-db=-12.041199826559248", "--ratio", "2", "--frames-per-window", "1"]
    modes = [("fixed", [], (8192, -4096))]
    if curve:
        plan = directory / "handoff-curve.json"
        expected_plan = {"events": [{"frame": 2, "thresholdDb": -24.082399653118497, "ratio": 4}]}
        plan.write_text(json.dumps(expected_plan), encoding="utf-8")
        modes.append(("automated", ["--curve-plan", plan], (2048, -1024)))
    verifier = Path(__file__).with_name("portable_dsp_wav_identity.py")
    for mode, automation, handoff_samples in modes:
        reports = {}
        for kind, channels, bits in (("stereo", 2, 24), ("mono", 1, 16)):
            reports[kind] = json.loads(subprocess.check_output([
                *command, "program.wav", f"{mode}-{kind}.wav", *settings,
                "--sidechain", f"{kind}-key.wav", *automation,
            ], timeout=60))
            metadata = reports[kind]["audioResult"]
            assert (metadata["detectorChannels"], metadata["detectorSampleBits"]) == (channels, bits)
            if automation:
                assert metadata["eventCount"] == 1
                assert reports[kind]["sidechain"]["curvePlan"] == expected_plan
        stereo = directory / f"{mode}-stereo.wav"
        assert stereo.read_bytes() == (directory / f"{mode}-mono.wav").read_bytes()
        with wave.open(str(stereo), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, 4)
            assert struct.unpack("<8h", audio.readframes(4)) == (
                16384, -8192, 8192, -4096, *handoff_samples, 16384, -8192,
            )
        receipt = directory / f"{mode}-stereo-detector.json"
        receipt.write_text(json.dumps(reports["stereo"]), encoding="utf-8")
        replay = json.loads(subprocess.check_output([
            sys.executable, "-S", verifier, receipt, directory, "--replay-library", library,
            "--replay-block-frames", "1", "--replay-block-frames", "2", "--replay-block-frames", "3",
        ], timeout=30))
        assert replay["replayedOutput"] == reports["stereo"]["fileIdentities"]["output"]
        assert replay["verifiedLevels"] == {
            "sampleRateHz": 48000, "channels": 2, "startFrame": 0, "frames": 4, "windows": 4,
        }
        if evidence is not None:
            (directory / f"{mode}-mono-detector.json").write_text(json.dumps(reports["mono"]), encoding="utf-8")
            (directory / f"{mode}-replay.json").write_text(json.dumps(replay), encoding="utf-8")
        print(f"{mode.title()} linked stereo and mono detectors produced identical output through MCP and replay.")
    assert {name: (directory / name).read_bytes() for name in inputs} == originals
    if evidence is not None:
        capture = evidence / directory.name
        capture.mkdir()
        for path in directory.iterdir():
            copyfile(path, capture / path.name)


def check_sidechain_pcm24_levels(command, directory, *, curve, library, evidence=None):
    directory = directory / "sidechain-pcm24-measurement"
    directory.mkdir()
    command = [*command[:-1], directory]
    rate, frames, window_size = 44100, 8201, 4100
    waveform = (-4194304, 1048576, 393217, -65536, 1)
    samples = (waveform * ((frames + len(waveform) - 1) // len(waveform)))[:frames]
    detector = directory / "detector.wav"
    detector.write_bytes(make_mono_pcm_wave([-32768] * frames, width=2, encoding=1, rate=rate))
    settings = ["--threshold-db=-12.041199826559248", "--ratio", "2", "--frames-per-window", str(window_size)]
    expected_levels = {"sampleRateHz": rate, "channels": 1, "startFrame": 0, "frames": frames, "windows": 3}
    packed_output = None
    for width in ((3, 4) if sys.version_info >= (3, 12) else (3,)):
        source = directory / f"program-{width}.wav"
        destination = directory / f"rendered-{width}.wav"
        values = samples if width == 3 else [sample << 8 for sample in samples]
        original = make_mono_pcm_wave(values, width=width, encoding=1 if width == 3 else 0xFFFE, rate=rate)
        source.write_bytes(original)
        report = json.loads(subprocess.check_output([
            *command, source.name, destination.name, *settings, "--sidechain", detector.name,
        ], timeout=60))
        comparison = report["comparison"]
        assert (comparison["beforeSampleBits"], comparison["afterSampleBits"]) == (24, 24)
        assert comparison.get("beforeSourceContainerBits") == (32 if width == 4 else None)
        assert "afterSourceContainerBits" not in comparison
        assert [(row["startFrame"], row["frames"]) for row in comparison["windows"]] == [
            (0, window_size), (window_size, window_size), (2 * window_size, 1),
        ]
        assert source.read_bytes() == original
        check_saved_sidechain_report(report, directory, expected_levels=expected_levels)
        if packed_output is None:
            packed_output = destination.read_bytes()
        else:
            assert destination.read_bytes() == packed_output
    print("Replayed PCM24 sidechain levels over two full windows and a one-frame tail.")
    if curve:
        plan = directory / "block-boundary-curve.json"
        plan.write_text(json.dumps({"events": [
            {"frame": frame, "thresholdDb": threshold, "ratio": ratio}
            for frame, threshold, ratio in (
                (0, -18, 3), (256, -24, 4), (257, -30, 6), (4095, -12, 2), (4096, -18, 3), (8200, -24, 4),
            )
        ]}), encoding="utf-8")
        receipt = directory / "block-boundary-report.json"
        receipt.write_bytes(subprocess.check_output([
            *command, "program-3.wav", "block-boundary-render.wav", *settings, "--sidechain", detector.name,
            "--attack-frames", "3", "--release-frames", "5", "--curve-plan", plan,
        ], timeout=60))
        verifier = Path(__file__).with_name("portable_dsp_wav_identity.py")
        replay = subprocess.check_output([
            sys.executable, "-S", verifier, receipt, directory, "--replay-library", library,
            "--replay-block-frames", "257", "--replay-block-frames", "4096",
        ], timeout=45)
        verified = json.loads(replay)
        assert verified["replayBlockFrames"] == [257, 4096]
        assert verified["verifiedLevels"] == expected_levels
        assert verified["replayedOutput"] == json.loads(receipt.read_bytes())["fileIdentities"]["output"]
        if evidence is not None:
            capture = evidence / "pcm24-automation"
            capture.mkdir()
            for name in ("program-3.wav", detector.name, "block-boundary-render.wav", plan.name, receipt.name):
                copyfile(directory / name, capture / name)
            (capture / "block-replay.json").write_bytes(replay)
        print("Recreated PCM24 sidechain automation across 257- and 4096-frame render blocks.")


def check_saved_sidechain_report(report, directory, *, expected_levels=None):
    saved = directory / "saved-sidechain-report.json"
    verifier = Path(__file__).with_name("portable_dsp_wav_identity.py")
    command = [sys.executable, "-S", verifier, "--verify-levels"]
    saved.write_text(json.dumps(report), encoding="utf-8")
    checked = json.loads(subprocess.check_output([*command, saved, directory], timeout=15))
    assert checked["verifiedFileIdentities"] == report["fileIdentities"]
    assert verify_sidechain_wavs(report, directory, require_curve_digest=True) == report["fileIdentities"]
    assert checked["verifiedLevels"] == (expected_levels or {
        "sampleRateHz": 48000, "channels": 2, "startFrame": 0, "frames": 3, "windows": 3,
    })
    detector = report["fileIdentities"]["detector"]
    invalid = report | {"fileIdentities": report["fileIdentities"] | {"detector": detector | {"sha256": "0" * 64}}}
    mismatched = directory / "mismatched-sidechain-report.json"
    mismatched.write_text(json.dumps(invalid), encoding="utf-8")
    rejected = subprocess.run([*command, mismatched, directory], capture_output=True, check=False, timeout=15)
    assert rejected.returncode == 1 and not rejected.stdout and b"does not match for detector" in rejected.stderr
    comparison = report["comparison"]
    window, *tail = comparison["windows"]
    altered = [window | {"afterRmsLinear": [0] * checked["verifiedLevels"]["channels"]}, *tail]
    mismatched.write_text(json.dumps(report | {"comparison": comparison | {"windows": altered}}), encoding="utf-8")
    rejected = subprocess.run([*command, mismatched, directory], capture_output=True, check=False, timeout=15)
    assert rejected.returncode == 1 and not rejected.stdout and b"afterRmsLinear does not match" in rejected.stderr
    partial = comparison | {"frames": comparison["windows"][-1]["startFrame"], "windows": comparison["windows"][:-1]}
    mismatched.write_text(json.dumps(report | {"comparison": partial}), encoding="utf-8")
    rejected = subprocess.run([*command, mismatched, directory], capture_output=True, check=False, timeout=15)
    assert rejected.returncode == 1 and not rejected.stdout and b"cover both saved WAVs in full" in rejected.stderr
    for field in ("outputFrames", "detectorSampleBits"):
        wrong_audio = report["audioResult"] | {field: report["audioResult"][field] + 1}
        mismatched.write_text(json.dumps(report | {"audioResult": wrong_audio}), encoding="utf-8")
        rejected = subprocess.run([*command, mismatched, directory], capture_output=True, check=False, timeout=15)
        assert rejected.returncode == 1 and not rejected.stdout and f"audioResult {field}".encode() in rejected.stderr
    if "curvePlan" in report["sidechain"]:
        legacy = {name: value for name, value in report.items() if name != "curvePlanSha256"}
        try:
            verify_sidechain_wavs(legacy, directory, require_curve_digest=True)
        except ValueError as error:
            assert "Missing required sidechain curve SHA-256" in str(error), error
        else:
            raise AssertionError("Strict verification accepted an automated report without a curve digest.")
        wrong_audio = report["audioResult"] | {"eventCount": report["audioResult"]["eventCount"] + 1}
        mismatched.write_text(json.dumps(report | {"audioResult": wrong_audio}), encoding="utf-8")
        rejected = subprocess.run([*command, mismatched, directory], capture_output=True, check=False, timeout=15)
        assert rejected.returncode == 1 and not rejected.stdout and b"eventCount does not match" in rejected.stderr
        events = report["sidechain"]["curvePlan"]["events"]
        replaced = [events[0] | {"ratio": 3.5 if events[0].get("ratio") == 3 else 3}, *events[1:]]
        wrong_curve = report["sidechain"] | {"curvePlan": {"events": replaced}}
        mismatched.write_text(json.dumps(report | {"sidechain": wrong_curve}), encoding="utf-8")
        rejected = subprocess.run([*command, mismatched, directory], capture_output=True, check=False, timeout=15)
        assert rejected.returncode == 1 and not rejected.stdout and b"curve does not match its SHA-256" in rejected.stderr


def check_compression_chain(command, directory):
    source = directory / "source.wav"
    destination = directory / "compressed-and-measured.wav"
    original = source.read_bytes()
    options = ["--threshold-db=-12.041199826559248", "--ratio", "2", "--release-frames", "3",
               "--frames-per-window", "2"]
    compressed = json.loads(subprocess.check_output([*command, source.name, destination.name, *options], timeout=30))
    assert compressed["artifact"] == {"name": destination.name, "mediaType": "audio/wav"}
    audio = compressed["audioResult"]
    assert audio["sourceFrames"] == audio["outputFrames"] == 3 and audio["tailFrames"] == 0
    with wave.open(str(source), "rb") as before, wave.open(str(destination), "rb") as after:
        assert before.getparams()[:4] == after.getparams()[:4] == (2, 2, 48000, 3)
        source_samples = struct.unpack("<6h", before.readframes(3))
        output_samples = struct.unpack("<6h", after.readframes(3))
    windows = compressed["comparison"]["windows"]
    assert [(row["startFrame"], row["frames"]) for row in windows] == [(0, 2), (2, 1)]
    assert windows[0]["beforePeakLinear"][0] == 1
    assert windows[0]["afterPeakLinear"][0] == 0.5
    for window in windows:
        start, size = window["startFrame"], window["frames"]
        for samples, prefix in ((source_samples, "before"), (output_samples, "after")):
            for ch in (0, 1):
                values = samples[2 * start + ch:2 * (start + size):2]
                assert window[prefix + "PeakLinear"][ch] == max(map(abs, values)) / 32768
                expected_rms = math.sqrt(sum(value ** 2 for value in values) / size) / 32768
                assert math.isclose(window[prefix + "RmsLinear"][ch], expected_rms, rel_tol=1e-15)
    assert source.read_bytes() == original
    empty = json.loads(subprocess.check_output([*command, "empty.wav", "empty-compressed.wav", *options], timeout=30))
    assert empty["audioResult"]["outputFrames"] == 0 and empty["comparison"]["windows"] == []

    if sys.version_info >= (3, 12):
        source = directory / "compression-source-pcm24-in-32.wav"
        destination = directory / "compressed-and-measured-pcm24.wav"
        pcm_guid = bytes.fromhex("0100000000001000800000aa00389b71")
        fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 2, 48000, 384000, 8, 32, 22, 24, 3) + pcm_guid
        before = (4194304, -2097152, 1048576, 128)
        data = struct.pack("<4i", *(sample << 8 for sample in before))
        chunks = b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", len(data)) + data
        source.write_bytes(b"RIFF" + struct.pack("<I", 4 + len(chunks)) + b"WAVE" + chunks)
        result = json.loads(subprocess.check_output([
            *command, source.name, destination.name, *options, "--frames-per-window", "1",
        ], timeout=30))
        comparison = result["comparison"]
        assert (comparison["beforeSampleBits"], comparison["afterSampleBits"]) == (24, 24)
        assert comparison["beforeSourceContainerBits"] == 32 and "afterSourceContainerBits" not in comparison
        assert result["audioResult"]["sourceContainerBits"] == 32
        windows = comparison["windows"]
        assert [window["startFrame"] for window in windows] == [0, 1]
        for index, (original, filtered) in enumerate(zip(before, (2965821, -1482910, 835579, 102), strict=True)):
            window = windows[index // 2]
            channel = index % 2
            assert window["beforePeakLinear"][channel] == window["beforeRmsLinear"][channel] == abs(original) / 8388608
            assert window["afterPeakLinear"][channel] == window["afterRmsLinear"][channel] == abs(filtered) / 8388608
        print("PCM24 container comparison: 24-in-32 input and packed compressor output retained their format and peaks.")


def check_sine_chain(library, inspect_adapter, wav_tool, directory):
    script = Path(__file__).with_name("portable_dsp_delay_inspect_mcp.py")
    report = json.loads(subprocess.check_output([
        sys.executable, script, library, inspect_adapter, wav_tool, directory,
        directory / "voice.json", "音源測定.wav", "--sine-program", "--frames-per-window", "2",
    ], timeout=30))
    assert report["artifact"] == {"name": "音源測定.wav", "mediaType": "audio/wav"}
    assert report["audioResult"]["eventCount"] == 2
    assert (directory / "音源測定.wav").read_bytes() == (directory / "voice.wav").read_bytes()
    inspection = report["inspection"]
    assert (inspection["sampleRateHz"], inspection["channels"], inspection["frames"]) == (48000, 2, 8)
    windows = inspection["windows"]
    assert [(row["startFrame"], row["frames"]) for row in windows] == [(0, 2), (2, 2), (4, 2), (6, 2)]
    assert [row["peakFrames"] for row in windows] == [[1, 1], [3, 3], [5, 5], [None, None]]
    for row, amplitude in zip(windows, (0.5, 1, 0.5, 0), strict=True):
        assert row["peakLinear"] == [amplitude] * 2
        assert all(math.isclose(level, amplitude / math.sqrt(2), rel_tol=1e-15) for level in row["rmsLinear"])

    quiet = directory / "sine_voice-pcm24.json"
    pcm24_output = directory / "voice-inspected-pcm24.wav"
    pcm24 = json.loads(subprocess.check_output([
        sys.executable, script, library, inspect_adapter, wav_tool, directory, quiet, pcm24_output.name,
        "--sine-program", "--sample-bits", "24", "--frames-per-window", "2",
    ], timeout=30))
    assert pcm24["audioResult"]["sampleBits"] == pcm24["inspection"]["sampleBits"] == 24
    assert pcm24_output.read_bytes() == (directory / "sine_voice-pcm24.wav").read_bytes()
    windows = pcm24["inspection"]["windows"]
    assert [(row["startFrame"], row["frames"]) for row in windows] == [(0, 2), (2, 2), (4, 1)]
    assert [row["peakFrames"] for row in windows] == [[1], [3], [None]]
    for row, amplitude in zip(windows, (32 / 8388608, 32 / 8388608, 0), strict=True):
        assert row["peakLinear"] == [amplitude]
        assert math.isclose(row["rmsLinear"][0], amplitude / math.sqrt(2), rel_tol=1e-15)
    delayed = json.loads(subprocess.check_output([
        sys.executable, script, library, inspect_adapter, wav_tool, directory,
        pcm24_output.name, "voice-inspected-pcm24-delayed.wav", "--delay-frames", "2",
    ], timeout=30))
    assert delayed["audioResult"]["sampleBits"] == 24 and delayed["audioResult"]["outputFrames"] == 7
    assert (delayed["sourcePeakFrames"], delayed["outputPeakFrames"], delayed["peakFrameDelta"]) == ([1], [3], [2])
    print("Packed PCM24 sine inspection: separate MCP servers preserved peak positions and sub-PCM16 RMS.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("inspect_adapter", type=Path, nargs="?")
    parser.add_argument("wav_tool", type=Path, nargs="?")
    parser.add_argument("--delay-only", action="store_true")
    parser.add_argument("--without-fir", action="store_true")
    parser.add_argument("--without-compressor", action="store_true")
    parser.add_argument("--without-limiter", action="store_true")
    parser.add_argument("--without-lookahead", action="store_true")
    parser.add_argument("--without-sine", action="store_true")
    parser.add_argument("--without-voice-pool", action="store_true")
    parser.add_argument("--without-note-choke", action="store_true")
    parser.add_argument("--without-note-gain", action="store_true")
    parser.add_argument("--without-note-frequency", action="store_true")
    parser.add_argument("--without-hard-clip", action="store_true")
    parser.add_argument("--without-tanh", action="store_true")
    parser.add_argument("--without-high-pass", action="store_true")
    parser.add_argument("--without-peaking-eq", action="store_true")
    parser.add_argument("--without-notch", action="store_true")
    parser.add_argument("--without-band-pass", action="store_true")
    parser.add_argument("--without-planar-chain", action="store_true")
    parser.add_argument("--sidechain-evidence", type=Path, help="Retain the verified sidechain reports and WAVs in a new directory")
    parser.add_argument("--sidechain-source-commit", help="Record the build's Git commit and the native binary identities")
    options = parser.parse_args()
    if (options.inspect_adapter is None) != (options.wav_tool is None):
        parser.error("Supply the inspector adapter and executable together.")
    if options.sidechain_source_commit is not None and (
        options.sidechain_evidence is None or not re.fullmatch("[0-9a-f]{40}", options.sidechain_source_commit)
    ):
        parser.error("--sidechain-source-commit requires --sidechain-evidence and a full Git commit SHA.")
    if options.sidechain_evidence is not None:
        if options.inspect_adapter is None or options.delay_only or options.without_compressor:
            parser.error("--sidechain-evidence requires the inspector and current compressor.")
        if options.sidechain_evidence.exists():
            parser.error("--sidechain-evidence requires a new directory.")
    with tempfile.TemporaryDirectory() as folder:
        library = options.library.resolve(strict=True)
        if options.sidechain_source_commit is not None:
            producer_binaries = {"library": library, "inspector": options.wav_tool.resolve(strict=True)}
            producer_identities = {role: native_binary_identity(path) for role, path in producer_binaries.items()}
        directory = Path(folder)
        asyncio.run(check_sidechain_measurement_file_changes(directory))
        without_limiter = options.without_limiter or options.without_compressor or options.delay_only
        without_lookahead = options.without_lookahead or without_limiter
        without_sine = options.without_sine or without_lookahead
        without_high_pass = options.without_high_pass or options.delay_only
        without_peaking_eq = options.without_peaking_eq or without_high_pass
        without_notch = options.without_notch or without_peaking_eq
        without_planar_chain = options.without_planar_chain or without_lookahead
        if not without_planar_chain:
            asyncio.run(check_planar_source_change_detection(directory))
            asyncio.run(check_planar_summary_discovery())
        asyncio.run(check(library, directory, delay_only=options.delay_only,
                          without_fir=options.without_fir or options.delay_only,
                          without_compressor=options.without_compressor or options.delay_only,
                          without_limiter=without_limiter,
                          without_lookahead=without_lookahead,
                          without_sine=without_sine, without_voice_pool=options.without_voice_pool or without_sine,
                          without_note_choke=options.without_note_choke,
                          without_note_gain=options.without_note_gain or options.without_note_choke,
                          without_note_frequency=(options.without_note_frequency or options.without_note_gain
                                                  or options.without_note_choke),
                          without_hard_clip=options.without_hard_clip or options.delay_only,
                          without_tanh=options.without_tanh or options.delay_only,
                          without_high_pass=without_high_pass, without_peaking_eq=without_peaking_eq,
                          without_notch=without_notch, without_band_pass=options.without_band_pass or without_notch,
                          without_planar_chain=without_planar_chain))
        if options.inspect_adapter is not None:
            check_chain(library, options.inspect_adapter.resolve(strict=True),
                        options.wav_tool.resolve(strict=True), directory, delay_only=options.delay_only,
                        without_fir=options.without_fir or options.delay_only,
                        without_compressor=options.without_compressor or options.delay_only,
                        without_hard_clip=options.without_hard_clip or options.delay_only,
                        without_tanh=options.without_tanh or options.delay_only,
                        without_high_pass=without_high_pass, without_planar_chain=without_planar_chain,
                        sidechain_evidence=options.sidechain_evidence)
            if options.sidechain_evidence is not None and not options.sidechain_evidence.is_dir():
                raise RuntimeError("Sidechain evidence did not run with this library.")
            if not without_sine:
                check_sine_chain(library, options.inspect_adapter.resolve(strict=True),
                                 options.wav_tool.resolve(strict=True), directory)
            if options.sidechain_source_commit is not None:
                record_sidechain_producer(options.sidechain_evidence, options.sidechain_source_commit,
                                          producer_binaries, producer_identities)
