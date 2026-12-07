# SPDX-License-Identifier: MIT
"""Exercise the MCP adapter with an independent JSON-RPC stdio client."""

import asyncio
import json
import math
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import wave

from jsonschema import Draft202012Validator
from test_wav_gain import expected_wav_output, extensible_wav, write_pcm24


async def exchange(process, method, params, request_id=None):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if request_id is not None:
        message["id"] = request_id
    process.stdin.write((json.dumps(message, ensure_ascii=False) + "\n").encode("utf-8"))
    await process.stdin.drain()
    if request_id is not None:
        reply = json.loads(await asyncio.wait_for(process.stdout.readline(), timeout=10))
        assert reply["jsonrpc"] == "2.0" and reply["id"] == request_id, reply
        return reply["result"]


async def check_pcm24(process, tools, executable, directory):
    source = directory / "pcm24.wav"
    source16 = directory / "pcm16-reference.wav"
    extracted = directory / "pcm24-excerpt.wav"
    expected_clip = directory / "pcm24-cli-excerpt.wav"
    padded = directory / "pcm24-padded.wav"
    restored = directory / "pcm24-restored.wav"
    joined = directory / "pcm24-joined.wav"
    mixed_width = directory / "pcm24-mixed-width-refused.wav"
    gained = directory / "pcm24-gained.wav"
    cli_gain = directory / "pcm24-cli-gained.wav"
    normalized = directory / "pcm24-normalized.wav"
    normalized_reference = directory / "pcm24-cli-normalized.wav"
    faded = directory / "pcm24-faded.wav"
    faded_reference = directory / "pcm24-cli-faded.wav"
    trimmed = directory / "pcm24-trimmed.wav"
    trimmed_fade = directory / "pcm24-trimmed-fade.wav"
    centered = directory / "pcm24-centered.wav"
    centered_reference = directory / "pcm24-cli-centered.wav"
    positive = 2**23 - 1
    source.write_bytes(extensible_wav(1, 3, (positive,) * 3))
    classic = directory / "pcm24-classic-reference.wav"
    write_pcm24(classic, 1, (positive,) * 3)
    with wave.open(str(source16), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<3h", 32767, 32767, 32767))
    inspection = tools["portable_dsp_wav_inspect"]
    flags = ("--frames-per-window", "2", "--include-dc-offset", "--include-window-dc-offset")
    expected = json.loads(subprocess.check_output([executable, "--inspect", source, *flags]))
    try:
        reply = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {
                "source": source.name, "includeDcOffset": True, "framesPerWindow": 2, "includeWindowDcOffset": True,
            },
        }, 501)
        assert "PCM24" in inspection["description"] and not reply.get("isError")
        report = reply["structuredContent"]
        Draft202012Validator(inspection["outputSchema"]).validate(report)
        assert report == expected and report["sampleBits"] == 24
        assert report["levels"][0]["dcOffsetLinear"] == positive / 2**23
        compare = tools["portable_dsp_wav_compare_peaks"]
        mixed = await exchange(process, "tools/call", {
            "name": compare["name"], "arguments": {
                "before": source16.name, "after": source.name, "framesPerWindow": 2, "includeWindowDcOffset": True,
            },
        }, 502)
        assert not mixed.get("isError"), mixed
        result = mixed["structuredContent"]
        Draft202012Validator(compare["outputSchema"]).validate(result)
        assert [window["dcOffsetDeltaLinear"] for window in result["windows"]] == [[1 / 32768 - 1 / 2**23]] * 2
        extractor = tools["portable_dsp_wav_extract"]
        clip_args = {"source": source.name, "destination": extracted.name, "startFrame": 1, "frameCount": 1}
        clip = await exchange(process, "tools/call", {"name": extractor["name"], "arguments": clip_args}, 503)
        assert "PCM24" in extractor["description"] and not clip.get("isError"), clip
        output = clip["structuredContent"]
        Draft202012Validator(extractor["outputSchema"]).validate(output)
        expected = json.loads(subprocess.check_output([executable, "--extract", source, expected_clip, "1", "1"]))
        assert output["artifact"] == {"name": extracted.name, "mediaType": "audio/wav"}
        assert output["audioResult"] == expected and expected["sampleBits"] == 24
        assert extracted.read_bytes() == expected_clip.read_bytes()
        padding = tools["portable_dsp_wav_pad_silence"]
        padded_reply = await exchange(process, "tools/call", {
            "name": padding["name"], "arguments": {
                "source": source.name, "destination": padded.name, "prefixFrames": 1, "suffixFrames": 1,
            },
        }, 506)
        assert "PCM24" in padding["description"] and not padded_reply.get("isError"), padded_reply
        padded_output = padded_reply["structuredContent"]
        Draft202012Validator(padding["outputSchema"]).validate(padded_output)
        assert padded_output["audioResult"]["sampleBits"] == 24
        write_pcm24(expected_clip, 1, (0, positive, positive, positive, 0))
        assert padded.read_bytes() == expected_clip.read_bytes()
        restored_reply = await exchange(process, "tools/call", {
            "name": extractor["name"], "arguments": {
                "source": padded.name, "destination": restored.name, "startFrame": 1, "frameCount": 3,
            },
        }, 507)
        assert not restored_reply.get("isError") and restored.read_bytes() == classic.read_bytes()
        concat = tools["portable_dsp_wav_concatenate"]
        concat_reply = await exchange(process, "tools/call", {
            "name": concat["name"], "arguments": {
                "first": source.name, "second": padded.name, "destination": joined.name,
            },
        }, 508)
        assert "PCM24" in concat["description"] and not concat_reply.get("isError"), concat_reply
        concat_output = concat_reply["structuredContent"]
        Draft202012Validator(concat["outputSchema"]).validate(concat_output)
        assert concat_output["audioResult"] == {
            "operation": "concatenate", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1,
            "frames": 8, "firstFrames": 3, "secondFrames": 5, "sampleBits": 24,
        }
        write_pcm24(expected_clip, 1, (positive, positive, positive, 0, positive, positive, positive, 0))
        assert joined.read_bytes() == expected_clip.read_bytes()
        refused = await exchange(process, "tools/call", {
            "name": concat["name"], "arguments": {
                "first": source16.name, "second": padded.name, "destination": mixed_width.name,
            },
        }, 509)
        assert refused["isError"] and not mixed_width.exists()
        gain = tools["portable_dsp_wav_gain"]
        gained_reply = await exchange(process, "tools/call", {
            "name": gain["name"], "arguments": {
                "source": source.name, "destination": gained.name, "linearGain": 2,
            },
        }, 513)
        assert "PCM24" in gain["description"] and not gained_reply.get("isError"), gained_reply
        gain_output = gained_reply["structuredContent"]
        Draft202012Validator(gain["outputSchema"]).validate(gain_output)
        expected_gain = json.loads(subprocess.check_output([executable, source, cli_gain, "2"]))
        assert gain_output["audioResult"] == expected_gain
        assert expected_gain["sampleBits"] == 24 and expected_gain["clippedSamples"] == 3
        assert gained.read_bytes() == cli_gain.read_bytes() == classic.read_bytes()
        normalize = tools["portable_dsp_wav_normalize"]
        normalized_reply = await exchange(process, "tools/call", {
            "name": normalize["name"], "arguments": {
                "source": source.name, "destination": normalized.name, "targetPeakLinear": 1,
            },
        }, 514)
        assert "PCM24" in normalize["description"] and not normalized_reply.get("isError"), normalized_reply
        normalized_output = normalized_reply["structuredContent"]
        Draft202012Validator(normalize["outputSchema"]).validate(normalized_output)
        expected_normalize = json.loads(subprocess.check_output(
            [executable, "--normalize", source, normalized_reference, "1"],
        ))
        assert normalized_output["audioResult"] == expected_normalize
        assert expected_normalize["sampleBits"] == 24 and expected_normalize["clippedSamples"] == 3
        assert expected_normalize["outputPeakLinear"] == positive / 2**23
        assert normalized.read_bytes() == normalized_reference.read_bytes() == classic.read_bytes()
        fade = tools["portable_dsp_wav_fade"]
        faded_reply = await exchange(process, "tools/call", {
            "name": fade["name"], "arguments": {
                "source": source.name, "destination": faded.name, "fadeInFrames": 3, "fadeOutFrames": 0,
            },
        }, 515)
        assert "PCM24" in fade["description"] and not faded_reply.get("isError"), faded_reply
        faded_output = faded_reply["structuredContent"]
        Draft202012Validator(fade["outputSchema"]).validate(faded_output)
        expected_fade = json.loads(subprocess.check_output([executable, "--fade", source, faded_reference, "3", "0"]))
        assert faded_output["audioResult"] == expected_fade
        assert expected_fade["sampleBits"] == 24 and expected_fade["outputPeakLinear"] == positive / 2**23
        assert faded.read_bytes() == faded_reference.read_bytes()
        with wave.open(str(faded), "rb") as audio:
            assert audio.getparams()[:4] == (1, 3, 48000, 3)
            assert audio.readframes(3) == bytes.fromhex("000000 000040 ffff7f")
        trim = tools["portable_dsp_wav_trim"]
        trimmed_reply = await exchange(process, "tools/call", {
            "name": trim["name"], "arguments": {
                "source": padded.name, "destination": trimmed.name, "thresholdLinear": 0,
            },
        }, 516)
        assert "PCM24" in trim["description"] and not trimmed_reply.get("isError"), trimmed_reply
        trimmed_output = trimmed_reply["structuredContent"]
        Draft202012Validator(trim["outputSchema"]).validate(trimmed_output)
        coordinates = trimmed_output["audioResult"]
        assert coordinates == {"operation": "trim", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1,
                               "frames": 3, "startFrame": 1, "sourceFrames": 5, "thresholdLinear": 0, "sampleBits": 24}
        assert trimmed.read_bytes() == classic.read_bytes()
        trim_fade = await exchange(process, "tools/call", {
            "name": fade["name"], "arguments": {
                "source": trimmed_output["artifact"]["name"], "destination": trimmed_fade.name,
                "fadeInFrames": 3, "fadeOutFrames": 0,
            },
        }, 517)
        assert not trim_fade.get("isError")
        assert trim_fade["structuredContent"]["audioResult"] == faded_output["audioResult"]
        assert trimmed_fade.read_bytes() == faded.read_bytes()
        removal = tools["portable_dsp_wav_remove_dc_offset"]
        centered_reply = await exchange(process, "tools/call", {
            "name": removal["name"], "arguments": {"source": source.name, "destination": centered.name},
        }, 521)
        assert "PCM24" in removal["description"] and not centered_reply.get("isError"), centered_reply
        centered_output = centered_reply["structuredContent"]
        Draft202012Validator(removal["outputSchema"]).validate(centered_output)
        expected_dc = json.loads(subprocess.check_output([executable, "--remove-dc-offset", source, centered_reference]))
        assert centered_output["audioResult"] == expected_dc == {
            "operation": "removeDcOffset", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1,
            "frames": 3, "sampleBits": 24, "clippedSamples": 0, "sourceDcOffsetLinear": [positive / 2**23],
            "outputDcOffsetLinear": [0],
        }
        assert centered.read_bytes() == centered_reference.read_bytes()
        with wave.open(str(centered), "rb") as audio:
            assert audio.getparams()[:4] == (1, 3, 48000, 3) and audio.readframes(3) == bytes(9)
    finally:
        for path in (source, classic, source16, extracted, expected_clip, padded, restored, joined, mixed_width, gained,
                     cli_gain, normalized, normalized_reference, faded, faded_reference, trimmed, trimmed_fade,
                     centered, centered_reference):
            path.unlink(missing_ok=True)


async def check_protocol(executable, directory):
    adapter = Path(__file__).with_name("wav_gain_mcp.py")
    process = await asyncio.create_subprocess_exec(
        sys.executable, adapter, executable, directory,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    try:
        initialized = await exchange(process, "initialize", {
            "protocolVersion": "2025-11-25", "capabilities": {},
            "clientInfo": {"name": "portable-dsp-independent-probe", "version": "1"},
        }, 1)
        assert initialized["protocolVersion"] == "2025-11-25" and "tools" in initialized["capabilities"]
        await exchange(process, "notifications/initialized", {})
        tools = {tool["name"]: tool for tool in (await exchange(process, "tools/list", {}, 2))["tools"]}
        assert set(tools) == {
            "portable_dsp_wav_gain", "portable_dsp_wav_inspect", "portable_dsp_wav_compare_peaks",
            "portable_dsp_wav_compare_summary",
            "portable_dsp_wav_extract", "portable_dsp_wav_normalize", "portable_dsp_wav_fade",
            "portable_dsp_wav_downmix", "portable_dsp_wav_remove_dc_offset", "portable_dsp_wav_trim",
            "portable_dsp_wav_select_channel", "portable_dsp_wav_join_stereo", "portable_dsp_wav_concatenate",
            "portable_dsp_wav_reverse", "portable_dsp_wav_pad_silence",
            "portable_dsp_wav_invert_polarity",
        }
        gain_tool = tools["portable_dsp_wav_gain"]
        inspection = tools["portable_dsp_wav_inspect"]
        key = "io.github.yoh-nak/portable-dsp-audio"
        packed = {"container": "riff-wave", "encoding": "pcm-s16le",
                  "encodings": ["pcm-s16le", "pcm-s24le"], "channels": [1, 2]}
        extended = packed | {
            "inputOnlyEncodings": ["pcm-s24-in-s32le"], "extensibleChannelMasks": {"1": [4], "2": [3]},
            "extensibleValidBitsByContainerBits": {"16": [16], "24": [24], "32": [24]},
        }
        for suffix in ("gain", "fade", "normalize", "trim", "pad_silence", "reverse",
                       "invert_polarity", "remove_dc_offset", "extract"):
            assert tools[f"portable_dsp_wav_{suffix}"]["_meta"][key] == {
                "input": extended, "output": expected_wav_output([1, 2]),
            }
        for name in ("portable_dsp_wav_downmix", "portable_dsp_wav_select_channel"):
            assert tools[name]["_meta"][key] == {
                "input": extended | {"channels": [2], "extensibleChannelMasks": {"2": [3]}},
                "output": expected_wav_output([1]),
            }
        assert tools["portable_dsp_wav_join_stereo"]["_meta"][key] == {
            "input": extended | {"channels": [1], "extensibleChannelMasks": {"1": [4]}},
            "output": expected_wav_output([2]),
            "inputCompatibility": {"equal": ["sampleRateHz", "sampleBits", "frames"], "defaults": {"sampleBits": 16}},
        }
        assert tools["portable_dsp_wav_concatenate"]["_meta"][key] == {
            "input": extended,
            "output": expected_wav_output([1, 2]),
            "inputCompatibility": {"equal": ["sampleRateHz", "sampleBits", "channels"], "defaults": {"sampleBits": 16}},
        }
        assert inspection["_meta"][key] == {"input": extended}
        assert tools["portable_dsp_wav_compare_peaks"]["_meta"][key] == {"input": extended}
        await check_advertised_extensible_layouts(process, tools, directory, key)
        await check_advertised_output_formats(process, gain_tool, directory, key)
        assert inspection["annotations"]["readOnlyHint"] and not gain_tool["annotations"]["readOnlyHint"]
        assert inspection["inputSchema"]["required"] == ["source"]
        assert inspection["inputSchema"]["dependentRequired"]["frameCount"] == ["startFrame"]
        assert inspection["inputSchema"]["properties"]["framesPerWindow"]["minimum"] == 1
        assert inspection["inputSchema"]["properties"]["includeDcOffset"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includePcm16Limits"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeStereoSimilarity"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeMidSideRms"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeMidSidePeak"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeMidSidePeakFrames"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeMidSideWindowPeaks"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeMidSideWindowRms"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeStereoWindowSimilarity"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeWindowDcOffset"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeWindowRms"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeWindowPcm16Limits"]["default"] is False
        assert inspection["inputSchema"]["properties"]["includeWindowPeakFrames"]["default"] is False
        inspect_schema = Draft202012Validator(inspection["outputSchema"])
        gain_schema = Draft202012Validator(gain_tool["outputSchema"])
        inspect_schema.check_schema(inspect_schema.schema)
        gain_schema.check_schema(gain_schema.schema)
        await check_pcm24(process, tools, executable, directory)
        await check_pcm24_in_32(process, tools, directory)
        await check_pcm24_channels(process, tools, directory)
        await check_pcm24_cli_mcp_chain(process, tools, executable, directory)
        source = directory / "入力.wav"
        original_source = source.read_bytes()
        measured = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {"source": source.name},
        }, 7)
        details = measured["structuredContent"]
        inspect_schema.validate(details)
        assert not inspect_schema.is_valid(details | {"levels": [{"peakLinear": 2, "rmsLinear": 0}]})
        assert not measured.get("isError") and json.loads(measured["content"][0]["text"]) == details
        assert details["operation"] == "inspect" and details["frames"] == 4 and details["sampleRateHz"] == 48000
        assert len(details["levels"]) == 2
        assert details["levels"][0]["peakLinear"] == 0.5
        assert math.isclose(details["levels"][0]["rmsLinear"], math.sqrt(0.125), rel_tol=1e-15)
        assert details["levels"][1] == {"peakLinear": 1, "rmsLinear": 0.5}
        assert all("dcOffsetLinear" not in level for level in details["levels"])
        assert all("crestFactorLinear" not in level for level in details["levels"])
        crest_args = {"source": source.name, "includeCrestFactor": True, "includeWindowCrestFactor": True}
        crest_input = Draft202012Validator(inspection["inputSchema"])
        assert not crest_input.is_valid(crest_args)
        assert crest_input.is_valid(crest_args | {"framesPerWindow": 2})
        crest_reply = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": crest_args | {"framesPerWindow": 2},
        }, 301)
        assert not crest_reply.get("isError")
        crest = crest_reply["structuredContent"]
        inspect_schema.validate(crest)
        assert [level["crestFactorLinear"] for level in crest["levels"]] == [math.sqrt(2), 2]
        assert any(None in window["crestFactorLinear"] for window in crest["windows"])
        actual_cli = await asyncio.create_subprocess_exec(
            executable, "--inspect", source, "--frames-per-window", "2",
            "--include-crest-factor", "--include-window-crest-factor", stdout=asyncio.subprocess.PIPE,
        )
        output, _ = await asyncio.wait_for(actual_cli.communicate(), timeout=10)
        assert actual_cli.returncode == 0 and json.loads(output) == crest
        dc_args = {"source": source.name, "startFrame": 0, "frameCount": 1, "framesPerWindow": 1,
                   "includeDcOffset": True}
        dc = await exchange(process, "tools/call", {"name": inspection["name"], "arguments": dc_args}, 31)
        assert not dc.get("isError")
        dc_levels = dc["structuredContent"]
        inspect_schema.validate(dc_levels)
        assert dc_levels["levels"] == [
            {"peakLinear": 0.5, "rmsLinear": 0.5, "dcOffsetLinear": 0.5},
            {"peakLinear": 1, "rmsLinear": 1, "dcOffsetLinear": -1},
        ]
        assert dc_levels["windows"] == [{"startFrame": 0, "frames": 1, "peakLinear": [0.5, 1]}]
        assert not inspect_schema.is_valid(dc_levels | {
            "levels": [dc_levels["levels"][0] | {"dcOffsetLinear": 1}, dc_levels["levels"][1]],
        })
        empty_dc = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": dc_args | {"startFrame": 4, "frameCount": 0},
        }, 32)
        assert not empty_dc.get("isError")
        empty_details = empty_dc["structuredContent"]
        inspect_schema.validate(empty_details)
        assert empty_details["levels"] == [{"peakLinear": 0, "rmsLinear": 0, "dcOffsetLinear": 0}] * 2
        invalid_dc = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": dc_args | {"includeDcOffset": 1},
        }, 33)
        assert invalid_dc["isError"]
        assert invalid_dc["structuredContent"] == {"errorVersion": 1, "code": "invalid_request"}
        limits = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": dc_args | {"includePcm16Limits": True},
        }, 71)
        assert not limits.get("isError")
        counts = limits["structuredContent"]
        inspect_schema.validate(counts)
        assert counts["levels"] == [
            dc_levels["levels"][0] | {"pcm16Limits": {"negativeSamples": 0, "positiveSamples": 0}},
            dc_levels["levels"][1] | {"pcm16Limits": {"negativeSamples": 1, "positiveSamples": 0}},
        ]
        assert counts["windows"] == dc_levels["windows"]
        assert not inspect_schema.is_valid(counts | {
            "levels": [counts["levels"][0] | {"pcm16Limits": {"negativeSamples": -1}}, counts["levels"][1]],
        })
        invalid_limits = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": dc_args | {"includePcm16Limits": 1},
        }, 72)
        assert invalid_limits["isError"]
        assert invalid_limits["structuredContent"] == {"errorVersion": 1, "code": "invalid_request"}
        similarity_args = dc_args | {"includeStereoSimilarity": True}
        opposite = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": similarity_args,
        }, 76)
        assert not opposite.get("isError")
        inspect_schema.validate(opposite["structuredContent"])
        assert opposite["structuredContent"] == dc_levels | {"stereoSimilarity": -1}
        silent = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": similarity_args | {"startFrame": 2, "frameCount": 2},
        }, 77)
        assert not silent.get("isError")
        inspect_schema.validate(silent["structuredContent"])
        assert silent["structuredContent"]["stereoSimilarity"] is None
        assert not inspect_schema.is_valid(dc_levels | {"stereoSimilarity": 1.01})
        mid_side = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": similarity_args | {"includeMidSideRms": True},
        }, 83)
        assert not mid_side.get("isError")
        report = mid_side["structuredContent"]
        inspect_schema.validate(report)
        assert report == opposite["structuredContent"] | {"midSideRms": {"midLinear": 0.25, "sideLinear": 0.75}}
        assert not inspect_schema.is_valid(report | {"midSideRms": {"midLinear": 0.25}})
        assert not inspect_schema.is_valid(report | {"midSideRms": {"midLinear": 0.25, "sideLinear": -0.75}})
        peaks = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {"source": source.name, "includeMidSidePeak": True},
        }, 87)
        assert not peaks.get("isError")
        measured_peaks = peaks["structuredContent"]
        inspect_schema.validate(measured_peaks)
        assert measured_peaks == details | {"midSidePeak": {"midLinear": 0.25, "sideLinear": 0.75}}
        assert not inspect_schema.is_valid(measured_peaks | {"midSidePeak": {"midLinear": 0.25, "sideLinear": 1.01}})
        peak_frames = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {
                "source": source.name, "startFrame": 1, "frameCount": 3, "includeMidSidePeakFrames": True,
            },
        }, 88)
        assert not peak_frames.get("isError")
        positions = peak_frames["structuredContent"]
        inspect_schema.validate(positions)
        assert positions["midSidePeakFrames"] == {"midFrame": 1, "sideFrame": 1}
        assert "midSidePeak" not in positions
        assert not inspect_schema.is_valid(positions | {"midSidePeakFrames": {"midFrame": -1, "sideFrame": 1}})
        args = {"source": source.name, "includeMidSideWindowPeaks": True}
        input_schema = Draft202012Validator(inspection["inputSchema"])
        assert not input_schema.is_valid(args)
        assert input_schema.is_valid(args | {"includeMidSideWindowPeaks": False})
        denied = await exchange(process, "tools/call", {"name": inspection["name"], "arguments": args}, 92)
        assert denied["isError"] and denied["structuredContent"] == {"errorVersion": 1, "code": "invalid_window_size"}
        args |= {"startFrame": 1, "frameCount": 3, "framesPerWindow": 2}
        input_schema.validate(args)
        windowed = await exchange(process, "tools/call", {"name": inspection["name"], "arguments": args}, 93)
        assert not windowed.get("isError")
        result = windowed["structuredContent"]
        inspect_schema.validate(result)
        assert result["windows"] == [
            {"startFrame": 1, "frames": 2, "peakLinear": [0.5, 0],
             "midSidePeak": {"midLinear": 0.25, "sideLinear": 0.25}},
            {"startFrame": 3, "frames": 1, "peakLinear": [0, 0],
             "midSidePeak": {"midLinear": 0, "sideLinear": 0}},
        ]
        rms_args = {"source": source.name, "includeMidSideWindowRms": True}
        assert not input_schema.is_valid(rms_args)
        assert input_schema.is_valid(rms_args | {"includeMidSideWindowRms": False})
        combined = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": args | rms_args,
        }, 97)
        assert not combined.get("isError")
        combined_result = combined["structuredContent"]
        inspect_schema.validate(combined_result)
        first, last = (window.pop("midSideRms") for window in combined_result["windows"])
        assert all(math.isclose(value, 0.25 / math.sqrt(2)) for value in first.values())
        assert last == {"midLinear": 0, "sideLinear": 0}
        assert combined_result == result
        stereo_args = {"source": source.name, "includeStereoWindowSimilarity": True}
        assert not input_schema.is_valid(stereo_args)
        assert input_schema.is_valid(stereo_args | {"includeStereoWindowSimilarity": False})
        compared_windows = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": stereo_args | {"framesPerWindow": 1},
        }, 98)
        assert not compared_windows.get("isError")
        stereo_windows = compared_windows["structuredContent"]
        inspect_schema.validate(stereo_windows)
        assert [window["stereoSimilarity"] for window in stereo_windows["windows"]] == [-1, None, None, None]
        assert "stereoSimilarity" not in stereo_windows
        stereo_windows["windows"][0]["stereoSimilarity"] = 2
        assert not inspect_schema.is_valid(stereo_windows)
        offset_args = {"source": source.name, "includeWindowDcOffset": True}
        assert not input_schema.is_valid(offset_args)
        assert input_schema.is_valid(offset_args | {"includeWindowDcOffset": False})
        offsets = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": offset_args | {"framesPerWindow": 3, "includeDcOffset": True},
        }, 102)
        assert not offsets.get("isError")
        measured_offsets = offsets["structuredContent"]
        inspect_schema.validate(measured_offsets)
        assert [window["dcOffsetLinear"] for window in measured_offsets["windows"]] == [[0, -1 / 3], [0, 0]]
        assert [level["dcOffsetLinear"] for level in measured_offsets["levels"]] == [0, -0.25]
        measured_offsets["windows"][0]["dcOffsetLinear"] = [0, 1]
        assert not inspect_schema.is_valid(measured_offsets)
        channel_args = {"source": source.name, "includeWindowRms": True}
        assert not input_schema.is_valid(channel_args)
        assert input_schema.is_valid(channel_args | {"includeWindowRms": False})
        rms_by_channel = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": channel_args | {"framesPerWindow": 3},
        }, 107)
        assert not rms_by_channel.get("isError")
        rms_report = rms_by_channel["structuredContent"]
        inspect_schema.validate(rms_report)
        first, last = (window["rmsLinear"] for window in rms_report["windows"])
        assert first == [math.sqrt(0.5 / 3), math.sqrt(1 / 3)]
        assert last == [0, 0]
        rms_report["windows"][0]["rmsLinear"] = [0, 0, 0]
        assert not inspect_schema.is_valid(rms_report)
        endpoint_args = {"source": source.name, "includeWindowPcm16Limits": True}
        assert not input_schema.is_valid(endpoint_args)
        assert input_schema.is_valid(endpoint_args | {"includeWindowPcm16Limits": False})
        endpoints = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": endpoint_args | {"framesPerWindow": 3},
        }, 110)
        assert not endpoints.get("isError")
        endpoint_report = endpoints["structuredContent"]
        inspect_schema.validate(endpoint_report)
        assert [w["pcm16Limits"] for w in endpoint_report["windows"]] == [
            [{"negativeSamples": 0, "positiveSamples": 0}, {"negativeSamples": 1, "positiveSamples": 0}],
            [{"negativeSamples": 0, "positiveSamples": 0}] * 2,
        ]
        endpoint_report["windows"][0]["pcm16Limits"][0]["positiveSamples"] = -1
        assert not inspect_schema.is_valid(endpoint_report)
        frame_args = {"source": source.name, "includeWindowPeakFrames": True}
        assert not input_schema.is_valid(frame_args)
        assert input_schema.is_valid(frame_args | {"includeWindowPeakFrames": False})
        peak_positions = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": frame_args | {"framesPerWindow": 2},
        }, 114)
        assert not peak_positions.get("isError")
        positions_report = peak_positions["structuredContent"]
        inspect_schema.validate(positions_report)
        assert [w["peakFrames"] for w in positions_report["windows"]] == [[0, 0], [None, None]]
        positions_report["windows"][0]["peakFrames"] = [-1, 0]
        assert not inspect_schema.is_valid(positions_report)
        ranged = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {"source": source.name, "startFrame": 1, "frameCount": 2},
        }, 9)
        subset = ranged["structuredContent"]
        assert not ranged.get("isError")
        inspect_schema.validate(subset)
        assert subset["startFrame"] == 1 and subset["sourceFrames"] == 4 and subset["frames"] == 2
        assert math.isclose(subset["levels"][0]["rmsLinear"], math.sqrt(0.125), rel_tol=1e-15)
        assert subset["levels"][1] == {"peakLinear": 0, "rmsLinear": 0}
        assert not inspect_schema.is_valid(details | {"startFrame": 1})
        envelope = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {
                "source": source.name, "startFrame": 1, "frameCount": 3, "framesPerWindow": 2,
            },
        }, 11)
        assert not envelope.get("isError")
        peaks = envelope["structuredContent"]
        inspect_schema.validate(peaks)
        assert peaks["framesPerWindow"] == 2 and peaks["windows"] == [
            {"startFrame": 1, "frames": 2, "peakLinear": [0.5, 0]},
            {"startFrame": 3, "frames": 1, "peakLinear": [0, 0]},
        ]
        assert not inspect_schema.is_valid(details | {"framesPerWindow": 2})
        assert inspection["outputSchema"]["properties"]["windows"]["maxItems"] == 4096
        invalid = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {"source": source.name, "startFrame": 4, "frameCount": 1},
        }, 10)
        assert invalid["isError"] and invalid["structuredContent"] == {"errorVersion": 1, "code": "invalid_frame_range"}
        assert source.read_bytes() == original_source and list(directory.iterdir()) == [source]
        longer = directory / "long.wav"
        with wave.open(str(longer), "wb") as stream:
            stream.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(bytes(4097 * 2))
        limited = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {"source": longer.name, "framesPerWindow": 1},
        }, 12)
        assert limited["isError"] and limited["structuredContent"] == {"errorVersion": 1, "code": "window_limit"}
        excluded = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {"source": "../入力.wav"},
        }, 8)
        assert excluded["isError"]
        assert excluded["structuredContent"] == {"errorVersion": 1, "code": "invalid_audio_name"}

        definition = gain_tool["inputSchema"]
        assert set(definition["required"]) == {"source", "destination", "linearGain"}
        assert definition["properties"]["linearGain"]["minimum"] == 0

        arguments = {"source": "入力.wav", "destination": "出力.wav", "linearGain": 0.5}
        result = await exchange(process, "tools/call", {"name": gain_tool["name"], "arguments": arguments}, 3)
        payload = result["structuredContent"]
        gain_schema.validate(payload)
        assert not gain_schema.is_valid(payload | {"audioResult": {"resultVersion": 0}})
        assert not result.get("isError") and json.loads(result["content"][0]["text"]) == payload
        assert payload["artifact"] == {"name": "出力.wav", "mediaType": "audio/wav"}
        assert payload["audioResult"]["frames"] == 4
        output = directory / arguments["destination"]
        with wave.open(str(output), "rb") as stream:
            assert stream.readframes(4) == struct.pack("<8h", 8192, -16384, -8192, 0, 0, 0, 0, 0)
        original = output.read_bytes()

        for request_id, changes, code in (
            (4, {}, "output_open"),
            (5, {"source": "../入力.wav"}, "invalid_audio_name"),
            (6, {"linearGain": -1}, "invalid_gain"),
        ):
            result = await exchange(
                process, "tools/call", {"name": gain_tool["name"], "arguments": arguments | changes}, request_id,
            )
            assert result["isError"]
            assert result["structuredContent"] == {"errorVersion": 1, "code": code}
            assert json.loads(result["content"][0]["text"]) == result["structuredContent"]
        assert output.read_bytes() == original
        compare_tool = tools["portable_dsp_wav_compare_peaks"]
        assert compare_tool["annotations"]["readOnlyHint"]
        assert "includeDcOffset" not in compare_tool["inputSchema"]["properties"]
        assert "includePcm16Limits" not in compare_tool["inputSchema"]["properties"]
        assert "includeStereoSimilarity" not in compare_tool["inputSchema"]["properties"]
        assert "includeMidSideRms" not in compare_tool["inputSchema"]["properties"]
        assert "includeMidSidePeak" not in compare_tool["inputSchema"]["properties"]
        assert "includeMidSidePeakFrames" not in compare_tool["inputSchema"]["properties"]
        assert compare_tool["inputSchema"]["properties"]["includeMidSideWindowPeaks"]["default"] is False
        assert compare_tool["inputSchema"]["properties"]["includeMidSideWindowRms"]["default"] is False
        assert compare_tool["inputSchema"]["properties"]["includeStereoWindowSimilarity"]["default"] is False
        assert compare_tool["inputSchema"]["properties"]["includeWindowDcOffset"]["default"] is False
        assert compare_tool["inputSchema"]["properties"]["includeWindowRms"]["default"] is False
        assert compare_tool["inputSchema"]["properties"]["includeWindowPcm16Limits"]["default"] is False
        assert compare_tool["inputSchema"]["properties"]["includeWindowPeakFrames"]["default"] is False
        compare_schema = Draft202012Validator(compare_tool["outputSchema"])
        compare_schema.check_schema(compare_schema.schema)
        captured_files = set(directory.iterdir())
        compared = await exchange(process, "tools/call", {
            "name": compare_tool["name"],
            "arguments": {"before": source.name, "after": output.name, "framesPerWindow": 2},
        }, 13)
        assert not compared.get("isError")
        payload = compared["structuredContent"]
        compare_schema.validate(payload)
        assert [window["peakDeltaLinear"] for window in payload["windows"]] == [[-0.25, -0.5], [0, 0]]
        assert "rmsDeltaLinear" not in payload
        summary_tool = tools["portable_dsp_wav_compare_summary"]
        assert summary_tool["annotations"]["readOnlyHint"]
        assert summary_tool["_meta"][key] == {"input": extended}
        summary_input = Draft202012Validator(summary_tool["inputSchema"])
        summary_schema = Draft202012Validator(summary_tool["outputSchema"])
        summary_input.check_schema(summary_input.schema)
        summary_schema.check_schema(summary_schema.schema)
        arguments = {"before": source.name, "after": output.name, "startFrame": 0, "frameCount": 2}
        summary_input.validate(arguments)
        response = await exchange(process, "tools/call", {"name": summary_tool["name"], "arguments": arguments}, 710)
        assert not response.get("isError"), response
        summary = response["structuredContent"]
        summary_schema.validate(summary)
        assert summary["operation"] == "comparePeaksSummary" and summary["frames"] == 2 and "windows" not in summary
        assert summary["beforePeakLinear"] == [0.5, 1] and summary["peakDeltaLinear"] == [-0.25, -0.5]
        assert summary["rmsDeltaLinear"] == [-0.25, -math.sqrt(.5) / 2]
        truncated = summary | {"beforeRmsLinear": summary["beforeRmsLinear"][:1]}
        assert not summary_schema.is_valid(truncated)
        invalid = await exchange(process, "tools/call", {
            "name": summary_tool["name"], "arguments": arguments | {"framesPerWindow": 2},
        }, 711)
        assert invalid.get("isError") and invalid["structuredContent"]["code"] == "invalid_request"
        assert set(directory.iterdir()) == captured_files
        crest = await exchange(process, "tools/call", {
            "name": compare_tool["name"], "arguments": {"before": source.name, "after": output.name,
                "framesPerWindow": 2, "includeCrestFactor": True, "includeWindowCrestFactor": True},
        }, 302)
        assert not crest.get("isError")
        crest_comparison = crest["structuredContent"]
        compare_schema.validate(crest_comparison)
        assert crest_comparison["beforeCrestFactorLinear"] == [math.sqrt(2), 2]
        assert crest_comparison["afterCrestFactorLinear"] == [math.sqrt(2), 2]
        assert crest_comparison["crestFactorDeltaLinear"] == [0, 0]
        assert crest_comparison["windows"][1]["crestFactorDeltaLinear"] == [None, None]
        assert not compare_schema.is_valid(payload | {"crestFactorDeltaLinear": [0, 0]})
        rms_args = {"before": source.name, "after": output.name, "framesPerWindow": 2, "includeRms": True}
        rms = await exchange(process, "tools/call", {"name": compare_tool["name"], "arguments": rms_args}, 14)
        assert not rms.get("isError")
        rms_payload = rms["structuredContent"]
        compare_schema.validate(rms_payload)
        assert rms_payload["windows"] == payload["windows"]
        for field, factor in (("beforeRmsLinear", 1), ("afterRmsLinear", 0.5), ("rmsDeltaLinear", -0.5)):
            assert math.isclose(rms_payload[field][0], math.sqrt(0.125) * factor, rel_tol=1e-15)
            assert rms_payload[field][1] == 0.5 * factor
        assert not compare_schema.is_valid(payload | {"rmsDeltaLinear": [0, 0]})
        compared_rms_windows = await exchange(process, "tools/call", {
            "name": compare_tool["name"], "arguments": rms_args | {"includeWindowRms": True},
        }, 118)
        assert not compared_rms_windows.get("isError")
        aligned = compared_rms_windows["structuredContent"]
        compare_schema.validate(aligned)
        assert aligned["rmsDeltaLinear"] == rms_payload["rmsDeltaLinear"]
        for window, expected in zip(aligned["windows"], ([0.5, math.sqrt(0.5)], [0, 0]), strict=True):
            assert window["beforeRmsLinear"] == expected
            assert window["afterRmsLinear"] == [value / 2 for value in expected]
            assert window["rmsDeltaLinear"] == [-value / 2 for value in expected]
        del aligned["windows"][0]["afterRmsLinear"]
        assert not compare_schema.is_valid(aligned)
        empty = await exchange(process, "tools/call", {
            "name": compare_tool["name"], "arguments": rms_args | {"startFrame": 4, "frameCount": 0},
        }, 15)
        assert not empty.get("isError")
        assert empty["structuredContent"]["rmsDeltaLinear"] == [0, 0]
        assert empty["structuredContent"]["windows"] == []
        assert source.read_bytes() == original_source and output.read_bytes() == original
        assert set(directory.iterdir()) == captured_files
        extraction = tools["portable_dsp_wav_extract"]
        assert not extraction["annotations"]["readOnlyHint"] and not extraction["annotations"]["destructiveHint"]
        extract_schema = Draft202012Validator(extraction["outputSchema"])
        extract_schema.check_schema(extract_schema.schema)
        request = {"source": source.name, "destination": "抜粋.wav", "startFrame": 1, "frameCount": 2}
        extracted = await exchange(process, "tools/call", {"name": extraction["name"], "arguments": request}, 16)
        assert not extracted.get("isError")
        payload = extracted["structuredContent"]
        extract_schema.validate(payload)
        assert payload["artifact"] == {"name": request["destination"], "mediaType": "audio/wav"}
        assert payload["audioResult"]["frames"] == 2 and payload["audioResult"]["sourceFrames"] == 4
        with wave.open(str(directory / request["destination"]), "rb") as stream:
            assert stream.readframes(2) == struct.pack("<4h", -16384, 0, 0, 0)
        refused = await exchange(process, "tools/call", {"name": extraction["name"], "arguments": request}, 17)
        assert refused["isError"] and refused["structuredContent"] == {"errorVersion": 1, "code": "output_open"}
        normalization = tools["portable_dsp_wav_normalize"]
        assert not normalization["annotations"]["readOnlyHint"] and not normalization["annotations"]["destructiveHint"]
        input_schema = Draft202012Validator(normalization["inputSchema"])
        result_schema = Draft202012Validator(normalization["outputSchema"])
        input_schema.check_schema(input_schema.schema)
        result_schema.check_schema(result_schema.schema)
        arguments = {"source": source.name, "destination": "正規化.wav", "targetPeakLinear": 0.5}
        input_schema.validate(arguments)
        call = {"name": normalization["name"], "arguments": arguments}
        normalized = await exchange(process, "tools/call", call, 18)
        payload = normalized["structuredContent"]
        assert not normalized.get("isError") and json.loads(normalized["content"][0]["text"]) == payload
        result_schema.validate(payload)
        assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
        assert payload["audioResult"] == {
            "operation": "normalize", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4,
            "targetPeakLinear": 0.5, "sourcePeakLinear": 1, "outputPeakLinear": 0.5,
            "linearGain": 0.5, "clippedSamples": 0,
        }
        artifact_name = payload["artifact"]["name"]
        output_path = directory / artifact_name
        with wave.open(str(output_path), "rb") as stream:
            assert stream.getparams()[:4] == (2, 2, 48000, 4)
            assert stream.readframes(4) == struct.pack("<8h", 8192, -16384, -8192, 0, 0, 0, 0, 0)
        output_bytes = output_path.read_bytes()
        comparison = await exchange(process, "tools/call", {
            "name": compare_tool["name"],
            "arguments": {
                "before": source.name, "after": artifact_name, "framesPerWindow": 2, "includeRms": True,
            },
        }, 19)
        assert not comparison.get("isError")
        levels = comparison["structuredContent"]
        compare_schema.validate(levels)
        assert levels["windows"] == [
            {"startFrame": 0, "frames": 2, "beforePeakLinear": [0.5, 1], "afterPeakLinear": [0.25, 0.5],
             "peakDeltaLinear": [-0.25, -0.5]},
            {"startFrame": 2, "frames": 2, "beforePeakLinear": [0, 0], "afterPeakLinear": [0, 0],
             "peakDeltaLinear": [0, 0]},
        ]
        for channel, expected_rms in enumerate((math.sqrt(0.125), 0.5)):
            assert math.isclose(levels["beforeRmsLinear"][channel], expected_rms, rel_tol=1e-15)
            assert math.isclose(levels["afterRmsLinear"][channel], expected_rms / 2, rel_tol=1e-15)
            assert math.isclose(levels["rmsDeltaLinear"][channel], -expected_rms / 2, rel_tol=1e-15)
        assert output_path.read_bytes() == output_bytes
        refused = await exchange(process, "tools/call", call, 20)
        assert refused["isError"] and refused["structuredContent"] == {"errorVersion": 1, "code": "output_open"}
        assert output_path.read_bytes() == output_bytes
        assert source.read_bytes() == original_source

        fade = tools["portable_dsp_wav_fade"]
        assert not fade["annotations"]["readOnlyHint"] and not fade["annotations"]["destructiveHint"]
        arguments = {"source": source.name, "destination": "フェード.wav", "fadeInFrames": 2, "fadeOutFrames": 2}
        fade_input = Draft202012Validator(fade["inputSchema"])
        fade_output = Draft202012Validator(fade["outputSchema"])
        fade_input.check_schema(fade_input.schema)
        fade_output.check_schema(fade_output.schema)
        fade_input.validate(arguments)
        assert not fade_input.is_valid(arguments | {"fadeInFrames": 1})
        invalid = await exchange(process, "tools/call", {
            "name": fade["name"], "arguments": arguments | {"fadeOutFrames": 3},
        }, 21)
        assert invalid["isError"] and invalid["structuredContent"] == {"errorVersion": 1, "code": "invalid_fade_frames"}
        output_path = directory / arguments["destination"]
        assert not output_path.exists()
        result = await exchange(process, "tools/call", {"name": fade["name"], "arguments": arguments}, 22)
        assert not result.get("isError")
        payload = result["structuredContent"]
        fade_output.validate(payload)
        assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
        assert payload["audioResult"] == {
            "operation": "fade", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4,
            "fadeInFrames": 2, "fadeOutFrames": 2, "outputPeakLinear": 0.5,
        }
        with wave.open(str(output_path), "rb") as stream:
            assert stream.getparams()[:4] == (2, 2, 48000, 4)
            assert stream.readframes(4) == struct.pack("<8h", 0, 0, -16384, 0, 0, 0, 0, 0)
        output_bytes = output_path.read_bytes()
        refused = await exchange(process, "tools/call", {"name": fade["name"], "arguments": arguments}, 23)
        assert refused["isError"] and refused["structuredContent"] == {"errorVersion": 1, "code": "output_open"}
        assert output_path.read_bytes() == output_bytes and source.read_bytes() == original_source
        await check_excerpt_fade(process, directory, extraction, fade)
        await check_downmix(process, directory, tools["portable_dsp_wav_downmix"], inspection, source)
        await check_dc_removal(process, directory, tools["portable_dsp_wav_remove_dc_offset"], inspection)
        await check_dc_window_correction(
            process, directory, inspection, extraction, tools["portable_dsp_wav_remove_dc_offset"],
        )
        await check_gain_limits(process, directory, inspection, gain_tool)
        await check_gain_window_limits(process, directory, gain_tool, compare_tool)
        await check_gain_window_rms(process, directory, gain_tool, compare_tool)
        await check_window_dc_comparison(process, directory, compare_tool)
        await check_window_endpoint_comparison(process, directory, compare_tool)
        await check_window_peak_frame_comparison(process, directory, compare_tool, extraction)
        await check_stereo_window_similarity_comparison(process, directory, compare_tool)
        await check_mid_side_window_level_comparison(process, directory, compare_tool)
        await check_dc_removal_residual_windows(
            process, directory, tools["portable_dsp_wav_remove_dc_offset"], compare_tool,
        )
        await check_trim(process, directory, tools["portable_dsp_wav_trim"], inspection)
        await check_trim_and_fade(process, directory, tools["portable_dsp_wav_trim"], fade)
        mono_names = await check_channel_selection(process, directory, tools["portable_dsp_wav_select_channel"], source)
        await check_channel_peak_excerpt(process, directory, inspection, extraction, tools["portable_dsp_wav_select_channel"])
        await check_polarity(process, directory, tools["portable_dsp_wav_invert_polarity"], source)
        await check_polarity_cancellation(
            process, directory, tools["portable_dsp_wav_invert_polarity"], tools["portable_dsp_wav_downmix"],
        )
        await check_stereo_correction(
            process, directory, compare_tool, tools["portable_dsp_wav_invert_polarity"], tools["portable_dsp_wav_downmix"],
        )
        await check_mid_rms_after_downmix(process, directory, inspection, tools["portable_dsp_wav_downmix"])
        await check_peak_excerpt(process, directory, inspection, extraction)
        await check_window_peak_excerpt(process, directory, inspection, extraction)
        await check_channel_rms_excerpt(process, directory, inspection, extraction)
        await check_opposite_window_preview(
            process, directory, inspection, extraction, tools["portable_dsp_wav_downmix"],
        )
        await check_stereo_join(process, directory, tools["portable_dsp_wav_join_stereo"], source, mono_names)
        await check_concatenation(process, directory, extraction, tools["portable_dsp_wav_concatenate"], source)
        await check_reverse(process, directory, tools["portable_dsp_wav_reverse"], source, mono_names)
        await check_padding(process, directory, tools["portable_dsp_wav_pad_silence"], extraction, source)
    finally:
        process.stdin.close()
        try:
            assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        except TimeoutError:
            process.kill()
            await process.wait()
            raise


async def check_excerpt_fade(process, directory, extraction, fade):
    source_name = "excerpt-source.wav"
    source_path = directory / source_name
    samples = (30000, -30000, 16000, -8000, 12000, -4000, 8000, -12000,
               4000, -16000, -8000, 12000, -12000, 8000, -30000, 30000)
    with wave.open(str(source_path), "wb") as stream:
        stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        stream.writeframes(struct.pack("<16h", *samples))
    source_bytes = source_path.read_bytes()

    extracted = await exchange(process, "tools/call", {
        "name": extraction["name"],
        "arguments": {"source": source_name, "destination": "切り出し.wav", "startFrame": 1, "frameCount": 6},
    }, 24)
    assert not extracted.get("isError")
    excerpt = extracted["structuredContent"]
    Draft202012Validator(extraction["outputSchema"]).validate(excerpt)
    assert excerpt["audioResult"]["startFrame"] == 1
    assert excerpt["audioResult"]["frames"] == 6 and excerpt["audioResult"]["sourceFrames"] == 8
    excerpt_name = excerpt["artifact"]["name"]
    excerpt_path = directory / excerpt_name
    excerpt_bytes = excerpt_path.read_bytes()
    with wave.open(str(excerpt_path), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 6)
        assert stream.readframes(6) == struct.pack("<12h", *samples[2:14])

    arguments = {"source": excerpt_name, "destination": "仕上げ.wav", "fadeInFrames": 3, "fadeOutFrames": 3}
    rejected = await exchange(process, "tools/call", {
        "name": fade["name"], "arguments": arguments | {"fadeOutFrames": 4},
    }, 25)
    assert rejected["isError"]
    assert rejected["structuredContent"] == {"errorVersion": 1, "code": "invalid_fade_frames"}
    assert not (directory / arguments["destination"]).exists()

    faded = await exchange(process, "tools/call", {"name": fade["name"], "arguments": arguments}, 26)
    assert not faded.get("isError")
    result = faded["structuredContent"]
    Draft202012Validator(fade["outputSchema"]).validate(result)
    assert result["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert result["audioResult"] == {
        "operation": "fade", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 6,
        "fadeInFrames": 3, "fadeOutFrames": 3, "outputPeakLinear": 16000 / 32768,
    }
    with wave.open(str(directory / result["artifact"]["name"]), "rb") as stream:
        assert stream.getparams()[:4] == (2, 2, 48000, 6)
        assert stream.readframes(6) == struct.pack("<12h", 0, 0, 6000, -2000, 8000, -12000,
                                                  4000, -16000, -4000, 6000, 0, 0)
    assert excerpt_path.read_bytes() == excerpt_bytes and source_path.read_bytes() == source_bytes


async def check_downmix(process, directory, tool, inspection, source):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    source_bytes = source.read_bytes()
    arguments = {"source": source.name, "destination": "モノラル.wav"}
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    input_schema.validate(arguments)
    call = {"name": tool["name"], "arguments": arguments}
    mixed = await exchange(process, "tools/call", call, 27)
    assert not mixed.get("isError")
    payload = mixed["structuredContent"]
    output_schema.validate(payload)
    assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert payload["audioResult"] == {
        "operation": "downmix", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2, "channels": 1,
        "frames": 4, "outputPeakLinear": 0.25,
    }
    output = directory / payload["artifact"]["name"]
    with wave.open(str(output), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 4)
        assert stream.readframes(4) == struct.pack("<4h", -8192, -8192, 0, 0)
    output_bytes = output.read_bytes()
    refused = await exchange(process, "tools/call", call, 28)
    assert refused["isError"] and refused["structuredContent"] == {"errorVersion": 1, "code": "output_open"}
    rejected = await exchange(process, "tools/call", {
        "name": tool["name"], "arguments": {"source": output.name, "destination": "rejected.wav"},
    }, 29)
    assert rejected["isError"] and rejected["structuredContent"] == {"errorVersion": 1, "code": "unsupported_wave"}
    assert not (directory / "rejected.wav").exists()
    files_before_inspection = set(directory.iterdir())
    measurement = await exchange(process, "tools/call", {
        "name": inspection["name"],
        "arguments": {"source": payload["artifact"]["name"], "framesPerWindow": 2},
    }, 30)
    assert not measurement.get("isError")
    levels = measurement["structuredContent"]
    Draft202012Validator(inspection["outputSchema"]).validate(levels)
    assert levels["channels"] == 1 and levels["frames"] == 4 and levels["sampleRateHz"] == 48000
    assert len(levels["levels"]) == 1
    assert levels["levels"][0]["peakLinear"] == payload["audioResult"]["outputPeakLinear"]
    assert math.isclose(levels["levels"][0]["rmsLinear"], math.sqrt(1 / 32), rel_tol=1e-15)
    assert levels["windows"] == [
        {"startFrame": 0, "frames": 2, "peakLinear": [0.25]},
        {"startFrame": 2, "frames": 2, "peakLinear": [0]},
    ]
    assert set(directory.iterdir()) == files_before_inspection
    assert output.read_bytes() == output_bytes and source.read_bytes() == source_bytes


async def check_dc_removal(process, directory, tool, inspection):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    source = directory / "biased.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<8h", 32767, -32768, *([-32768, 32767] * 3)))
    original = source.read_bytes()
    arguments = {"source": source.name, "destination": "補正済み.wav"}
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    input_schema.validate(arguments)
    call = {"name": tool["name"], "arguments": arguments}
    result = await exchange(process, "tools/call", call, 34)
    assert not result.get("isError")
    payload = result["structuredContent"]
    output_schema.validate(payload)
    assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    report = payload["audioResult"]
    assert report == {
        "operation": "removeDcOffset", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4,
        "sourceDcOffsetLinear": [-65537 / 131072, 65533 / 131072],
        "outputDcOffsetLinear": [-16385 / 131072, 1 / 8], "clippedSamples": 2,
    }
    for bad_offsets in ([0], [0, 0, 0], [0, 1]):
        assert not output_schema.is_valid(payload | {"audioResult": report | {"outputDcOffsetLinear": bad_offsets}})
    output = directory / payload["artifact"]["name"]
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 4)
        assert audio.readframes(4) == struct.pack("<8h", 32767, -32768, *([-16384, 16384] * 3))
    output_bytes = output.read_bytes()
    remeasured = await exchange(process, "tools/call", {
        "name": inspection["name"], "arguments": {"source": output.name, "includeDcOffset": True},
    }, 35)
    assert not remeasured.get("isError")
    levels = remeasured["structuredContent"]["levels"]
    assert [level["dcOffsetLinear"] for level in levels] == report["outputDcOffsetLinear"]
    denied = await exchange(process, "tools/call", call, 36)
    assert denied["isError"] and denied["structuredContent"] == {"errorVersion": 1, "code": "output_open"}
    assert output.read_bytes() == output_bytes and source.read_bytes() == original


async def check_gain_limits(process, directory, inspection, gain_tool):
    source = directory / "gain-limits.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<3h", -32768, 16384, 20000))
    original = source.read_bytes()
    inspect = {"name": inspection["name"], "arguments": {"source": source.name, "includePcm16Limits": True}}
    inspect_schema = Draft202012Validator(inspection["outputSchema"])
    before = await exchange(process, "tools/call", inspect, 73)
    assert not before.get("isError")
    inspect_schema.validate(before["structuredContent"])
    assert before["structuredContent"]["levels"][0]["pcm16Limits"] == {"negativeSamples": 1, "positiveSamples": 0}

    result = await exchange(process, "tools/call", {
        "name": gain_tool["name"],
        "arguments": {"source": source.name, "destination": "gain-limits-output.wav", "linearGain": 32767 / 16384},
    }, 74)
    assert not result.get("isError")
    output = result["structuredContent"]
    Draft202012Validator(gain_tool["outputSchema"]).validate(output)
    assert output["audioResult"]["clippedSamples"] == 2

    name = output["artifact"]["name"]
    after = await exchange(process, "tools/call", inspect | {"arguments": inspect["arguments"] | {"source": name}}, 75)
    assert not after.get("isError")
    inspect_schema.validate(after["structuredContent"])
    assert after["structuredContent"]["levels"][0]["pcm16Limits"] == {"negativeSamples": 1, "positiveSamples": 2}
    with wave.open(str(directory / name), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 3)
        assert audio.readframes(3) == struct.pack("<3h", -32768, 32767, 32767)
    assert source.read_bytes() == original


async def check_trim(process, directory, tool, inspection):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    source = directory / "quiet-edges.wav"
    kept = (0, -16384, 0, 0, 8192, 0)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<10h", 4096, 0, *kept, 0, -4096))
    original = source.read_bytes()
    arguments = {"source": source.name, "destination": "トリム.wav", "thresholdLinear": 0.125}
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    input_schema.validate(arguments)
    call = {"name": tool["name"], "arguments": arguments}
    invalid = await exchange(process, "tools/call", call | {"arguments": arguments | {"thresholdLinear": True}}, 37)
    assert invalid["isError"] and invalid["structuredContent"] == {"errorVersion": 1, "code": "invalid_threshold"}
    assert not (directory / arguments["destination"]).exists()

    result = await exchange(process, "tools/call", call, 38)
    assert not result.get("isError")
    payload = result["structuredContent"]
    output_schema.validate(payload)
    assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert payload["audioResult"] == {
        "operation": "trim", "resultVersion": 1, "sampleRateHz": 44100, "channels": 2, "frames": 3,
        "startFrame": 1, "sourceFrames": 5, "thresholdLinear": 0.125,
    }
    output = directory / payload["artifact"]["name"]
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 44100, 3)
        assert audio.readframes(3) == struct.pack("<6h", *kept)
    first_output = output.read_bytes()
    denied = await exchange(process, "tools/call", call, 39)
    assert denied["isError"] and denied["structuredContent"] == {"errorVersion": 1, "code": "output_open"}

    empty_args = arguments | {"destination": "無音.wav", "thresholdLinear": 0.5}
    result = await exchange(process, "tools/call", {"name": tool["name"], "arguments": empty_args}, 40)
    assert not result.get("isError")
    empty = result["structuredContent"]
    output_schema.validate(empty)
    assert empty["audioResult"] == payload["audioResult"] | {"frames": 0, "startFrame": 5, "thresholdLinear": 0.5}
    empty_name = empty["artifact"]["name"]
    with wave.open(str(directory / empty_name), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 44100, 0)
    measured = await exchange(process, "tools/call", {
        "name": inspection["name"], "arguments": {"source": empty_name},
    }, 41)
    assert not measured.get("isError")
    levels = measured["structuredContent"]
    Draft202012Validator(inspection["outputSchema"]).validate(levels)
    assert levels["frames"] == 0 and levels["levels"] == [{"peakLinear": 0, "rmsLinear": 0}] * 2
    assert source.read_bytes() == original and output.read_bytes() == first_output


async def check_trim_and_fade(process, directory, trim, fade):
    source = directory / "trim-fade-source.wav"
    samples = (0, 0, -4096, 4096, 8192, -8192, -8192, 4096, 0, 0,
               16384, 4096, 0, -8192, 4096, 0, 0, 0)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<18h", *samples))
    original = source.read_bytes()
    trimmed = await exchange(process, "tools/call", {
        "name": trim["name"],
        "arguments": {"source": source.name, "destination": "切り詰め.wav", "thresholdLinear": 0.125},
    }, 42)
    assert not trimmed.get("isError")
    result = trimmed["structuredContent"]
    Draft202012Validator(trim["outputSchema"]).validate(result)
    metadata = result["audioResult"]
    assert (metadata["startFrame"], metadata["frames"], metadata["sourceFrames"]) == (2, 5, 9)
    excerpt = directory / result["artifact"]["name"]
    excerpt_bytes = excerpt.read_bytes()
    arguments = {"source": excerpt.name, "destination": "フェード済み.wav", "fadeInFrames": 3, "fadeOutFrames": 2}
    refused = await exchange(process, "tools/call", {
        "name": fade["name"], "arguments": arguments | {"fadeOutFrames": 3},
    }, 43)
    assert refused["isError"]
    assert refused["structuredContent"] == {"errorVersion": 1, "code": "invalid_fade_frames"}
    assert not (directory / arguments["destination"]).exists()
    faded = await exchange(process, "tools/call", {"name": fade["name"], "arguments": arguments}, 44)
    assert not faded.get("isError")
    payload = faded["structuredContent"]
    Draft202012Validator(fade["outputSchema"]).validate(payload)
    assert payload["audioResult"]["frames"] == metadata["frames"]
    with wave.open(str(directory / payload["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 44100, 5)
        assert audio.readframes(5) == struct.pack("<10h", 0, 0, -4096, 2048, 0, 0, 16384, 4096, 0, 0)
    assert source.read_bytes() == original and excerpt.read_bytes() == excerpt_bytes


async def check_channel_selection(process, directory, tool, source):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    original = source.read_bytes()
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    invalid = await exchange(process, "tools/call", {
        "name": tool["name"],
        "arguments": {"source": source.name, "destination": "invalid-channel.wav", "sourceChannel": "middle"},
    }, 45)
    assert invalid["isError"] and invalid["structuredContent"] == {"errorVersion": 1, "code": "invalid_channel"}
    assert not (directory / "invalid-channel.wav").exists()
    artifacts = {}
    for request_id, channel, name, samples, peak in (
        (46, "left", "左.wav", (16384, -16384, 0, 0), 0.5),
        (47, "right", "右.wav", (-32768, 0, 0, 0), 1),
    ):
        arguments = {"source": source.name, "destination": name, "sourceChannel": channel}
        input_schema.validate(arguments)
        reply = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, request_id)
        assert not reply.get("isError")
        payload = reply["structuredContent"]
        output_schema.validate(payload)
        assert payload["artifact"] == {"name": name, "mediaType": "audio/wav"}
        assert payload["audioResult"] == {
            "operation": "selectChannel", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2,
            "channels": 1, "frames": 4, "sourceChannel": channel, "outputPeakLinear": peak,
        }
        artifacts[payload["audioResult"]["sourceChannel"]] = payload["artifact"]["name"]
        with wave.open(str(directory / payload["artifact"]["name"]), "rb") as audio:
            assert audio.getparams()[:4] == (1, 2, 48000, 4)
            assert audio.readframes(4) == struct.pack("<4h", *samples)
    assert source.read_bytes() == original
    return artifacts


async def check_pcm24_in_32(process, tools, directory):
    source = directory / "24bit-in-32.wav"
    output = directory / "24bit-packed.wav"
    reference = directory / "24bit-independent.wav"
    gained = directory / "24bit-halved.wav"
    expected_gain = directory / "24bit-halved-expected.wav"
    invalid = directory / "24bit-invalid-padding.wav"
    rejected = directory / "24bit-rejected-gain.wav"
    faded = directory / "24bit-faded.wav"
    expected_fade = directory / "24bit-faded-expected.wav"
    quiet = directory / "24bit-quiet-in-32.wav"
    normalized = directory / "24bit-normalized.wav"
    expected_normalized = directory / "24bit-normalized-expected.wav"
    combined = directory / "24bit-concat-mixed.wav"
    expected_concat = directory / "24bit-concat-expected.wav"
    concat_tail = directory / "24bit-concat-tail.wav"
    with_silence = directory / "24bit-in32-with-silence.wav"
    expected_silence = directory / "24bit-in32-silence-expected.wav"
    recovered = directory / "24bit-in32-recovered.wav"
    trim_source = directory / "24bit-trim-in-32.wav"
    trimmed = directory / "24bit-trimmed.wav"
    trimmed_fade = directory / "24bit-trimmed-and-faded.wav"
    expected_trim = directory / "24bit-trim-expected.wav"
    pcm16 = directory / "24bit-comparison-pcm16.wav"
    samples = (-8388608, 1, -1)
    write_pcm24(reference, 1, samples)
    source.write_bytes(extensible_wav(1, 4, (value * 256 for value in samples), valid_bits=24))
    try:
        inspect = tools["portable_dsp_wav_inspect"]
        response = await exchange(process, "tools/call", {
            "name": inspect["name"], "arguments": {"source": source.name},
        }, 522)
        assert "32-bit container" in inspect["description"] and not response.get("isError")
        info = response["structuredContent"]
        Draft202012Validator(inspect["outputSchema"]).validate(info)
        assert info["sourceContainerBits"] == 32 and info["sampleBits"] == 24
        assert info["levels"][0]["peakLinear"] == 1
        extract = tools["portable_dsp_wav_extract"]
        response = await exchange(process, "tools/call", {
            "name": extract["name"], "arguments": {
                "source": source.name, "destination": output.name, "startFrame": 0, "frameCount": 3,
            },
        }, 523)
        assert "32-bit container" in extract["description"] and not response.get("isError")
        packed = response["structuredContent"]
        Draft202012Validator(extract["outputSchema"]).validate(packed)
        assert packed["audioResult"]["sourceContainerBits"] == 32 and packed["audioResult"]["sampleBits"] == 24
        assert output.read_bytes() == reference.read_bytes()
        padding = tools["portable_dsp_wav_pad_silence"]
        response = await exchange(process, "tools/call", {
            "name": padding["name"], "arguments": {
                "source": source.name, "destination": with_silence.name, "prefixFrames": 4103, "suffixFrames": 1,
            },
        }, 540)
        assert "32-bit container" in padding["description"] and not response.get("isError"), response
        result = response["structuredContent"]
        Draft202012Validator(padding["outputSchema"]).validate(result)
        coordinates = result["audioResult"]
        assert coordinates == {
            "operation": "padSilence", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1,
            "frames": 4107, "sourceFrames": 3, "prefixFrames": 4103, "suffixFrames": 1,
            "sampleBits": 24, "sourceContainerBits": 32,
        }
        write_pcm24(expected_silence, 1, (0,) * 4103 + samples + (0,))
        assert with_silence.read_bytes() == expected_silence.read_bytes()
        response = await exchange(process, "tools/call", {
            "name": extract["name"], "arguments": {
                "source": result["artifact"]["name"], "destination": recovered.name,
                "startFrame": coordinates["prefixFrames"], "frameCount": coordinates["sourceFrames"],
            },
        }, 541)
        assert not response.get("isError") and recovered.read_bytes() == reference.read_bytes()
        gain = tools["portable_dsp_wav_gain"]
        response = await exchange(process, "tools/call", {
            "name": gain["name"], "arguments": {
                "source": source.name, "destination": gained.name, "linearGain": 0.5,
            },
        }, 527)
        assert "32-bit container" in gain["description"] and not response.get("isError"), response
        result = response["structuredContent"]
        Draft202012Validator(gain["outputSchema"]).validate(result)
        assert result["audioResult"]["sourceContainerBits"] == 32 and result["audioResult"]["sampleBits"] == 24
        write_pcm24(expected_gain, 1, (-4194304, 1, -1))
        assert gained.read_bytes() == expected_gain.read_bytes()
        invalid.write_bytes(extensible_wav(1, 4, (256,) * 4096 + (-255,), valid_bits=24))
        response = await exchange(process, "tools/call", {
            "name": gain["name"], "arguments": {
                "source": invalid.name, "destination": rejected.name, "linearGain": 0.5,
            },
        }, 528)
        assert response["isError"] and response["structuredContent"] == {"errorVersion": 1, "code": "invalid_wave"}
        assert not rejected.exists()
        fade = tools["portable_dsp_wav_fade"]
        response = await exchange(process, "tools/call", {
            "name": fade["name"], "arguments": {
                "source": source.name, "destination": faded.name, "fadeInFrames": 2, "fadeOutFrames": 0,
            },
        }, 529)
        assert "32-bit container" in fade["description"] and not response.get("isError"), response
        result = response["structuredContent"]
        Draft202012Validator(fade["outputSchema"]).validate(result)
        assert result["audioResult"] == {
            "operation": "fade", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1, "frames": 3,
            "fadeInFrames": 2, "fadeOutFrames": 0, "outputPeakLinear": 2**-23,
            "sourceContainerBits": 32, "sampleBits": 24,
        }
        write_pcm24(expected_fade, 1, (0, 1, -1))
        assert faded.read_bytes() == expected_fade.read_bytes()
        quiet.write_bytes(extensible_wav(1, 4, (512, -256), valid_bits=24))
        normalize = tools["portable_dsp_wav_normalize"]
        response = await exchange(process, "tools/call", {
            "name": normalize["name"], "arguments": {
                "source": quiet.name, "destination": normalized.name, "targetPeakLinear": 0.25,
            },
        }, 530)
        assert "32-bit container" in normalize["description"] and not response.get("isError"), response
        result = response["structuredContent"]
        Draft202012Validator(normalize["outputSchema"]).validate(result)
        assert result["audioResult"] == {
            "operation": "normalize", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1, "frames": 2,
            "targetPeakLinear": 0.25, "sourcePeakLinear": 2**-22, "outputPeakLinear": 0.25,
            "linearGain": 2**20, "clippedSamples": 0, "sourceContainerBits": 32, "sampleBits": 24,
        }
        write_pcm24(expected_normalized, 1, (2097152, -1048576))
        assert normalized.read_bytes() == expected_normalized.read_bytes()
        concat = tools["portable_dsp_wav_concatenate"]
        response = await exchange(process, "tools/call", {
            "name": concat["name"], "arguments": {
                "first": source.name, "second": normalized.name, "destination": combined.name,
            },
        }, 538)
        assert "32-bit container" in concat["description"] and not response.get("isError"), response
        result = response["structuredContent"]
        Draft202012Validator(concat["outputSchema"]).validate(result)
        assert result["audioResult"] == {
            "operation": "concatenate", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1,
            "frames": 5, "firstFrames": 3, "secondFrames": 2, "sampleBits": 24, "firstSourceContainerBits": 32,
        }
        write_pcm24(expected_concat, 1, samples + (2097152, -1048576))
        assert combined.read_bytes() == expected_concat.read_bytes()
        response = await exchange(process, "tools/call", {
            "name": extract["name"], "arguments": {
                "source": result["artifact"]["name"], "destination": concat_tail.name,
                "startFrame": result["audioResult"]["firstFrames"], "frameCount": result["audioResult"]["secondFrames"],
            },
        }, 539)
        assert not response.get("isError") and concat_tail.read_bytes() == normalized.read_bytes()
        trim_source.write_bytes(extensible_wav(1, 4, (256, 512, 0, -512, -256), valid_bits=24))
        trim = tools["portable_dsp_wav_trim"]
        response = await exchange(process, "tools/call", {
            "name": trim["name"], "arguments": {
                "source": trim_source.name, "destination": trimmed.name, "thresholdLinear": 2**-23,
            },
        }, 531)
        assert "32-bit container" in trim["description"] and not response.get("isError"), response
        trim_result = response["structuredContent"]
        Draft202012Validator(trim["outputSchema"]).validate(trim_result)
        assert trim_result["audioResult"] == {
            "operation": "trim", "resultVersion": 1, "sampleRateHz": 48000, "channels": 1, "frames": 3,
            "startFrame": 1, "sourceFrames": 5, "thresholdLinear": 2**-23, "sampleBits": 24,
            "sourceContainerBits": 32,
        }
        write_pcm24(expected_trim, 1, (2, 0, -2))
        assert trimmed.read_bytes() == expected_trim.read_bytes()
        response = await exchange(process, "tools/call", {
            "name": fade["name"], "arguments": {
                "source": trim_result["artifact"]["name"], "destination": trimmed_fade.name,
                "fadeInFrames": 2, "fadeOutFrames": 0,
            },
        }, 532)
        assert not response.get("isError"), response
        result = response["structuredContent"]
        Draft202012Validator(fade["outputSchema"]).validate(result)
        assert result["audioResult"]["frames"] == 3 and "sourceContainerBits" not in result["audioResult"]
        write_pcm24(expected_trim, 1, (0, 0, -2))
        assert trimmed_fade.read_bytes() == expected_trim.read_bytes()
        compare = tools["portable_dsp_wav_compare_peaks"]
        for before, after, side, request_id in ((source, output, "before", 524), (output, source, "after", 525)):
            response = await exchange(process, "tools/call", {
                "name": compare["name"], "arguments": {"before": before.name, "after": after.name,
                                                       "framesPerWindow": 2, "includeWindowRms": True},
            }, request_id)
            assert not response.get("isError"), response
            result = response["structuredContent"]
            Draft202012Validator(compare["outputSchema"]).validate(result)
            assert (result["beforeSampleBits"], result["afterSampleBits"]) == (24, 24)
            assert result[f"{side}SourceContainerBits"] == 32
            assert f"{'after' if side == 'before' else 'before'}SourceContainerBits" not in result
            assert all(row["peakDeltaLinear"] == row["rmsDeltaLinear"] == [0] for row in result["windows"])
        with wave.open(str(pcm16), "wb") as audio:
            audio.setparams((1, 2, 48000, 3, "NONE", "not compressed"))
            audio.writeframes(struct.pack("<3h", -32768, 0, 0))
        response = await exchange(process, "tools/call", {
            "name": compare["name"], "arguments": {"before": pcm16.name, "after": output.name,
                                                   "framesPerWindow": 1, "includeWindowRms": True},
        }, 526)
        assert not response.get("isError"), response
        result = response["structuredContent"]
        Draft202012Validator(compare["outputSchema"]).validate(result)
        assert (result["beforeSampleBits"], result["afterSampleBits"]) == (16, 24)
        assert [window["peakDeltaLinear"] for window in result["windows"]] == [[0], [2**-23], [2**-23]]
    finally:
        for file in (source, output, reference, gained, expected_gain, invalid, rejected, faded, expected_fade,
                     quiet, normalized, expected_normalized, combined, expected_concat, concat_tail,
                     with_silence, expected_silence, recovered,
                     trim_source, trimmed, trimmed_fade, expected_trim, pcm16):
            file.unlink(missing_ok=True)


async def check_advertised_extensible_layouts(process, tools, directory, metadata_key):
    inspect_tool = tools["portable_dsp_wav_inspect"]
    audio = inspect_tool["_meta"][metadata_key]["input"]
    path = directory / "extensible-layout.wav"
    destination = directory / "unsupported-layout-output.wav"
    try:
        layouts = (
            (int(layout), mask, int(width), bits)
            for layout, masks in audio["extensibleChannelMasks"].items()
            for mask in masks
            for width, valid_bits in audio["extensibleValidBitsByContainerBits"].items()
            for bits in valid_bits
        )
        for request_id, (channels, mask, width, bits) in enumerate(layouts, 610):
            path.write_bytes(extensible_wav(channels, width // 8, (256,) * channels, mask=mask, valid_bits=bits))
            result = await exchange(process, "tools/call", {
                "name": inspect_tool["name"], "arguments": {"source": path.name},
            }, request_id)
            assert not result.get("isError")
            measured = result["structuredContent"]
            assert measured["channels"] == channels
            assert measured.get("sampleBits", 16) == bits
            assert measured.get("sourceContainerBits", bits) == width
        for request_id, unsupported in enumerate((
            extensible_wav(2, 2, (32, -32), mask=5),
            extensible_wav(2, 4, (256, -256), valid_bits=32),
        ), 620):
            path.write_bytes(unsupported)
            result = await exchange(process, "tools/call", {
                "name": "portable_dsp_wav_gain",
                "arguments": {"source": path.name, "destination": destination.name, "linearGain": 1},
            }, request_id)
            assert result.get("isError") and result["structuredContent"] == {"errorVersion": 1, "code": "unsupported_wave"}
            assert not destination.exists() and path.read_bytes() == unsupported
    finally:
        path.unlink(missing_ok=True)
        destination.unlink(missing_ok=True)


async def check_advertised_output_formats(process, tool, directory, metadata_key):
    output_audio = tool["_meta"][metadata_key]["output"]
    source = directory / "mapped-output-source.wav"
    destination = directory / "mapped-output-destination.wav"
    widths = {"pcm-s16le": 16, "pcm-s24le": 24}
    try:
        for request_id, (encoding, width, bits) in enumerate((
            ("pcm-s16le", 16, 16), ("pcm-s24le", 24, 24), ("pcm-s24-in-s32le", 32, 24),
        ), 630):
            original = extensible_wav(1, width // 8, (256,), valid_bits=bits)
            source.write_bytes(original)
            result = await exchange(process, "tools/call", {
                "name": tool["name"],
                "arguments": {"source": source.name, "destination": destination.name, "linearGain": 1},
            }, request_id)
            assert not result.get("isError")
            header = destination.read_bytes()
            assert struct.unpack_from("<H", header, 20)[0] == output_audio["waveFormatTag"]
            output_bits = widths[output_audio["encodingByInputEncoding"][encoding]]
            assert struct.unpack_from("<H", header, 34)[0] == output_bits
            assert source.read_bytes() == original
            destination.unlink()
    finally:
        source.unlink(missing_ok=True)
        destination.unlink(missing_ok=True)


async def check_pcm24_cli_mcp_chain(process, tools, executable, directory):
    with tempfile.TemporaryDirectory(prefix="pcm24-chain-", dir=directory) as artifacts:
        work = Path(artifacts)
        source = work / "source.wav"
        trimmed = work / "trimmed.wav"
        original = extensible_wav(2, 4, (value * 256 for value in (0, 0, 4, -4, 8, 0, 4, 4, 8, 8, 0, 0)),
                                  valid_bits=24)
        source.write_bytes(original)
        trim_result = json.loads(subprocess.check_output([executable, "--trim", source, trimmed, "0"]))
        assert trim_result == {
            "operation": "trim", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4,
            "startFrame": 1, "sourceFrames": 6, "thresholdLinear": 0,
            "sampleBits": 24, "sourceContainerBits": 32,
        }
        # The server has its own audio directory. Copy only the CLI's WAV to that boundary.
        names = [Path(artifacts).name + suffix for suffix in ("-trimmed.wav", "-centered.wav", "-gain.wav")]
        wavs = [directory / name for name in names]
        wavs[0].write_bytes(trimmed.read_bytes())
        request = 546

        async def call(operation, arguments):
            nonlocal request
            request += 1
            tool = tools["portable_dsp_wav_" + operation]
            Draft202012Validator(tool["inputSchema"]).validate(arguments)
            reply = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, request)
            assert not reply.get("isError"), reply
            result = reply["structuredContent"]
            Draft202012Validator(tool["outputSchema"]).validate(result)
            return result

        try:
            full = 2**23
            centered = await call("remove_dc_offset", {"source": names[0], "destination": names[1]})
            assert centered["audioResult"]["sourceDcOffsetLinear"] == [6 / full, 2 / full]
            adjusted = await call("gain", {
                "source": centered["artifact"]["name"], "destination": names[2], "linearGain": 0.5,
            })
            assert adjusted["audioResult"]["frames"] == 4 and "sourceContainerBits" not in adjusted["audioResult"]
            measured = await call("inspect", {"source": adjusted["artifact"]["name"], "includeDcOffset": True})
            assert measured["sampleBits"] == 24 and measured["channels"] == 2 and measured["frames"] == 4
            assert measured["levels"] == [
                {"peakLinear": 1 / full, "rmsLinear": 1 / full, "dcOffsetLinear": 0},
                {"peakLinear": 3 / full, "rmsLinear": math.sqrt(5) / full, "dcOffsetLinear": 0},
            ]
            expected = work / "expected.wav"
            write_pcm24(expected, 2, (-1, -3, 1, -1, -1, 1, 1, 3))
            assert wavs[2].read_bytes() == expected.read_bytes() and source.read_bytes() == original
        finally:
            for file in wavs:
                file.unlink(missing_ok=True)


async def check_pcm24_channels(process, tools, directory):
    stereo = directory / "24bit-stereo.wav"
    padded = directory / "24bit-stereo-in32.wav"
    reversed_wave = directory / "24bit-stereo-reversed.wav"
    reversed_expected = directory / "24bit-stereo-reversed-expected.wav"
    restored = directory / "24bit-stereo-restored.wav"
    joined = directory / "24bit-rejoined.wav"
    joined_padded = directory / "24bit-rejoined-mixed-widths.wav"
    padded_left = directory / "24bit-mono-left-in32.wav"
    mixed = directory / "24bit-mid.wav"
    padded_mixed = directory / "24bit-in32-mid.wav"
    equal = directory / "24bit-equal-sides.wav"
    inverted = directory / "24bit-inverted.wav"
    padded_equal = directory / "24bit-equal-in32.wav"
    padded_inverted = directory / "24bit-inverted-from-in32.wav"
    offset_source = directory / "24bit-stereo-offset-in32.wav"
    corrected = directory / "24bit-stereo-centered.wav"
    expected_centered = directory / "24bit-stereo-centered-expected.wav"
    cancelled = directory / "24bit-cancelled.wav"
    left, right = [-8388608, 1, -2], [8388607, -3, 4]
    write_pcm24(stereo, 2, (sample for pair in zip(left, right) for sample in pair))
    padded.write_bytes(extensible_wav(2, 4, (sample * 256 for pair in zip(left, right) for sample in pair),
                                     valid_bits=24))
    originals = [stereo, padded, reversed_wave, reversed_expected, restored, joined, joined_padded, padded_left,
                 mixed, padded_mixed, equal, inverted, padded_equal, padded_inverted, cancelled,
                 offset_source, corrected, expected_centered]
    selector = tools["portable_dsp_wav_select_channel"]
    join = tools["portable_dsp_wav_join_stereo"]
    assert all("PCM24" in tool["description"] for tool in (selector, join))
    try:
        reverse = tools["portable_dsp_wav_reverse"]
        reply = await exchange(process, "tools/call", {
            "name": reverse["name"], "arguments": {"source": padded.name, "destination": reversed_wave.name},
        }, 542)
        assert "32-bit container" in reverse["description"] and not reply.get("isError"), reply
        result = reply["structuredContent"]
        Draft202012Validator(reverse["outputSchema"]).validate(result)
        receipt = {"operation": "reverse", "resultVersion": 1, "sampleRateHz": 48000,
                   "channels": 2, "frames": 3, "sampleBits": 24}
        assert result["audioResult"] == receipt | {"sourceContainerBits": 32}
        write_pcm24(reversed_expected, 2, (sample for pair in zip(reversed(left), reversed(right)) for sample in pair))
        assert reversed_wave.read_bytes() == reversed_expected.read_bytes()
        reply = await exchange(process, "tools/call", {
            "name": reverse["name"], "arguments": {"source": result["artifact"]["name"], "destination": restored.name},
        }, 543)
        assert not reply.get("isError") and reply["structuredContent"]["audioResult"] == receipt
        assert restored.read_bytes() == stereo.read_bytes()
        offset_source.write_bytes(extensible_wav(2, 4, (57 * 256, -7 * 256, 61 * 256, -5 * 256), valid_bits=24))
        removal = tools["portable_dsp_wav_remove_dc_offset"]
        reply = await exchange(process, "tools/call", {
            "name": removal["name"], "arguments": {"source": offset_source.name, "destination": corrected.name},
        }, 545)
        assert "32-bit container" in removal["description"] and not reply.get("isError"), reply
        result = reply["structuredContent"]
        Draft202012Validator(removal["outputSchema"]).validate(result)
        assert result["audioResult"] == {
            "operation": "removeDcOffset", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 2,
            "sampleBits": 24, "sourceContainerBits": 32, "clippedSamples": 0,
            "sourceDcOffsetLinear": [59 / 2**23, -6 / 2**23], "outputDcOffsetLinear": [0, 0],
        }
        write_pcm24(expected_centered, 2, (-2, -1, 2, 1))
        assert corrected.read_bytes() == expected_centered.read_bytes()
        inspection = tools["portable_dsp_wav_inspect"]
        reply = await exchange(process, "tools/call", {
            "name": inspection["name"], "arguments": {"source": result["artifact"]["name"], "includeDcOffset": True},
        }, 546)
        assert not reply.get("isError")
        assert [level["dcOffsetLinear"] for level in reply["structuredContent"]["levels"]] == [0, 0]
        channels = {}
        for request_id, side, samples in ((510, "left", left), (511, "right", right)):
            output = directory / f"24bit-{side}.wav"
            originals.append(output)
            reply = await exchange(process, "tools/call", {
                "name": selector["name"], "arguments": {
                    "source": stereo.name, "destination": output.name, "sourceChannel": side,
                },
            }, request_id)
            assert not reply.get("isError"), reply
            data = reply["structuredContent"]
            Draft202012Validator(selector["outputSchema"]).validate(data)
            assert data["audioResult"]["sampleBits"] == 24 and data["audioResult"]["sourceChannel"] == side
            with wave.open(str(output), "rb") as audio:
                assert audio.getparams()[:4] == (1, 3, 48000, 3)
                assert audio.readframes(3) == b"".join(value.to_bytes(3, "little", signed=True) for value in samples)
            padded_out = directory / f"24bit-in32-{side}.wav"
            originals.append(padded_out)
            reply = await exchange(process, "tools/call", {
                "name": selector["name"], "arguments": {
                    "source": padded.name, "destination": padded_out.name, "sourceChannel": side,
                },
            }, request_id + 24)
            assert "32-bit container" in selector["description"] and not reply.get("isError"), reply
            selected = reply["structuredContent"]
            Draft202012Validator(selector["outputSchema"]).validate(selected)
            assert selected["audioResult"] == data["audioResult"] | {"sourceContainerBits": 32}
            assert padded_out.read_bytes() == output.read_bytes()
            channels[side] = output.name
        reply = await exchange(process, "tools/call", {
            "name": join["name"], "arguments": channels | {"destination": joined.name},
        }, 512)
        assert not reply.get("isError"), reply
        data = reply["structuredContent"]
        Draft202012Validator(join["outputSchema"]).validate(data)
        assert data["audioResult"]["sampleBits"] == 24 and joined.read_bytes() == stereo.read_bytes()
        padded_left.write_bytes(extensible_wav(1, 4, (value * 256 for value in left), valid_bits=24))
        reply = await exchange(process, "tools/call", {
            "name": join["name"], "arguments": {
                "left": padded_left.name, "right": channels["right"], "destination": joined_padded.name,
            },
        }, 537)
        assert "32-bit container" in join["description"] and not reply.get("isError"), reply
        wide_join = reply["structuredContent"]
        Draft202012Validator(join["outputSchema"]).validate(wide_join)
        assert wide_join["audioResult"] == data["audioResult"] | {"leftSourceContainerBits": 32}
        assert joined_padded.read_bytes() == stereo.read_bytes()
        downmix = tools["portable_dsp_wav_downmix"]
        result = await exchange(process, "tools/call", {
            "name": downmix["name"], "arguments": {"source": joined.name, "destination": mixed.name},
        }, 518)
        assert "PCM24" in downmix["description"] and not result.get("isError"), result
        payload = result["structuredContent"]
        Draft202012Validator(downmix["outputSchema"]).validate(payload)
        assert payload["audioResult"] == {
            "operation": "downmix", "resultVersion": 1, "sampleRateHz": 48000, "sourceChannels": 2,
            "channels": 1, "frames": 3, "outputPeakLinear": 1 / 2**23, "sampleBits": 24,
        }
        with wave.open(str(mixed), "rb") as audio:
            assert audio.getparams()[:4] == (1, 3, 48000, 3)
            assert audio.readframes(3) == bytes.fromhex("ffffff ffffff 010000")
        result = await exchange(process, "tools/call", {
            "name": downmix["name"], "arguments": {"source": padded.name, "destination": padded_mixed.name},
        }, 536)
        assert "32-bit container" in downmix["description"] and not result.get("isError"), result
        padded_payload = result["structuredContent"]
        Draft202012Validator(downmix["outputSchema"]).validate(padded_payload)
        assert padded_payload["audioResult"] == payload["audioResult"] | {"sourceContainerBits": 32}
        assert padded_mixed.read_bytes() == mixed.read_bytes()
        equal_samples = (-8388608, -8388608, 835, 835, -125, -125)
        write_pcm24(equal, 2, equal_samples)
        invert = tools["portable_dsp_wav_invert_polarity"]
        inverted_reply = await exchange(process, "tools/call", {
            "name": invert["name"], "arguments": {
                "source": equal.name, "destination": inverted.name, "sourceChannel": "right",
            },
        }, 519)
        assert "PCM24" in invert["description"] and not inverted_reply.get("isError"), inverted_reply
        inverted_output = inverted_reply["structuredContent"]
        Draft202012Validator(invert["outputSchema"]).validate(inverted_output)
        assert inverted_output["audioResult"] == {
            "operation": "invertPolarity", "resultVersion": 1, "sampleRateHz": 48000,
            "channels": 2, "frames": 3, "sourceChannel": "right", "saturatedSamples": 1, "sampleBits": 24,
        }
        padded_equal.write_bytes(extensible_wav(2, 4, (sample * 256 for sample in equal_samples), valid_bits=24))
        reply = await exchange(process, "tools/call", {
            "name": invert["name"], "arguments": {
                "source": padded_equal.name, "destination": padded_inverted.name, "sourceChannel": "right",
            },
        }, 544)
        assert "32-bit container" in invert["description"] and not reply.get("isError"), reply
        from_padded = reply["structuredContent"]
        Draft202012Validator(invert["outputSchema"]).validate(from_padded)
        assert from_padded["audioResult"] == inverted_output["audioResult"] | {"sourceContainerBits": 32}
        assert padded_inverted.read_bytes() == inverted.read_bytes()
        combined = await exchange(process, "tools/call", {
            "name": downmix["name"], "arguments": {
                "source": from_padded["artifact"]["name"], "destination": cancelled.name,
            },
        }, 520)
        assert not combined.get("isError") and combined["structuredContent"]["audioResult"]["sampleBits"] == 24
        with wave.open(str(cancelled), "rb") as audio:
            assert audio.getparams()[:4] == (1, 3, 48000, 3)
            assert audio.readframes(3) == bytes.fromhex("ffffff 000000 000000")
    finally:
        for file in originals:
            file.unlink(missing_ok=True)


async def inspect_input_pair(process, tool, names, first_request_id):
    metadata = tool["_meta"]["io.github.yoh-nak/portable-dsp-audio"]["inputCompatibility"]
    inspected = []
    for request_id, name in enumerate(names, first_request_id):
        reply = await exchange(process, "tools/call", {
            "name": "portable_dsp_wav_inspect", "arguments": {"source": name},
        }, request_id)
        assert not reply.get("isError")
        inspected.append(metadata["defaults"] | reply["structuredContent"])
    left, right = inspected
    return {field for field in metadata["equal"] if left[field] != right[field]}


async def check_stereo_join(process, directory, tool, source, mono_names):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    arguments = mono_names | {"destination": "再結合.wav"}
    input_schema.validate(arguments)
    originals = {name: (directory / name).read_bytes() for name in mono_names.values()}
    short = directory / "短い.wav"
    with wave.open(str(short), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<h", 1))
    assert await inspect_input_pair(process, tool, (mono_names["left"], short.name), 640) == {"frames"}
    assert await inspect_input_pair(process, tool, (mono_names["left"], mono_names["right"]), 642) == set()
    denied = await exchange(process, "tools/call", {
        "name": tool["name"], "arguments": arguments | {"right": short.name},
    }, 48)
    assert denied["isError"] and denied["structuredContent"] == {"errorVersion": 1, "code": "incompatible_waves"}
    assert not (directory / arguments["destination"]).exists()
    call = {"name": tool["name"], "arguments": arguments}
    result = await exchange(process, "tools/call", call, 49)
    assert not result.get("isError")
    payload = result["structuredContent"]
    output_schema.validate(payload)
    assert payload["artifact"] == {"name": "再結合.wav", "mediaType": "audio/wav"}
    assert payload["audioResult"] == {
        "operation": "joinStereo", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": 4,
    }
    output = directory / payload["artifact"]["name"]
    with wave.open(str(output), "rb") as actual, wave.open(str(source), "rb") as original:
        assert actual.getparams()[:4] == original.getparams()[:4] == (2, 2, 48000, 4)
        assert actual.readframes(4) == original.readframes(4)
    output_bytes = output.read_bytes()
    denied = await exchange(process, "tools/call", call, 50)
    assert denied["isError"] and denied["structuredContent"] == {"errorVersion": 1, "code": "output_open"}
    assert output.read_bytes() == output_bytes
    swapped = await exchange(process, "tools/call", {
        "name": tool["name"],
        "arguments": {"left": mono_names["right"], "right": mono_names["left"], "destination": "swapped.wav"},
    }, 51)
    assert not swapped.get("isError")
    swapped_payload = swapped["structuredContent"]
    output_schema.validate(swapped_payload)
    assert swapped_payload["audioResult"] == payload["audioResult"]
    with wave.open(str(directory / swapped_payload["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 4)
        assert audio.readframes(4) == struct.pack("<8h", -32768, 16384, 0, -16384, 0, 0, 0, 0)
    assert all((directory / name).read_bytes() == data for name, data in originals.items())


async def check_concatenation(process, directory, extraction, tool, source):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    original = source.read_bytes()
    names = {}
    for request_id, key, destination, start, count in (
        (52, "first", "連結-前.wav", 0, 1), (53, "second", "連結-後.wav", 1, 3), (54, "empty", "連結-空.wav", 4, 0),
    ):
        reply = await exchange(process, "tools/call", {
            "name": extraction["name"],
            "arguments": {"source": source.name, "destination": destination, "startFrame": start, "frameCount": count},
        }, request_id)
        assert not reply.get("isError")
        names[key] = reply["structuredContent"]["artifact"]["name"]
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    originals = {name: (directory / name).read_bytes() for name in names.values()}
    assert await inspect_input_pair(process, tool, (names["first"], names["second"]), 644) == set()
    for request_id, first, second, first_frames, second_frames, expected in (
        (55, "first", "second", 1, 3, (16384, -32768, -16384, 0, 0, 0, 0, 0)),
        (56, "second", "first", 3, 1, (-16384, 0, 0, 0, 0, 0, 16384, -32768)),
        (57, "empty", "first", 0, 1, (16384, -32768)),
    ):
        destination = f"連結-{request_id}.wav"
        arguments = {"first": names[first], "second": names[second], "destination": destination}
        input_schema.validate(arguments)
        reply = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, request_id)
        assert not reply.get("isError")
        payload = reply["structuredContent"]
        output_schema.validate(payload)
        assert payload["artifact"] == {"name": destination, "mediaType": "audio/wav"}
        frames = first_frames + second_frames
        assert payload["audioResult"] == {
            "operation": "concatenate", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2, "frames": frames,
            "firstFrames": first_frames, "secondFrames": second_frames,
        }
        with wave.open(str(directory / destination), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, frames)
            assert audio.readframes(frames) == struct.pack(f"<{len(expected)}h", *expected)
    assert source.read_bytes() == original
    assert all((directory / name).read_bytes() == data for name, data in originals.items())


async def check_reverse(process, directory, tool, source, mono_names):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    empty = directory / "空の逆再生元.wav"
    with wave.open(str(empty), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    packed = directory / "24ビット逆再生元.wav"
    write_pcm24(packed, 1, (-8388608, 1, 8388607))
    assert "PCM24" in tool["description"]
    for request_id, original, channels, frames, width, expected in (
        (58, source, 2, 4, 2, (0, 0, 0, 0, -16384, 0, 16384, -32768)),
        (60, directory / mono_names["left"], 1, 4, 2, (0, 0, -16384, 16384)),
        (62, empty, 1, 0, 2, ()),
        (504, packed, 1, 3, 3, (8388607, 1, -8388608)),
    ):
        original_bytes = original.read_bytes()
        arguments = {"source": original.name, "destination": f"逆順-{request_id}.wav"}
        input_schema.validate(arguments)
        reversed_wave = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, request_id)
        assert not reversed_wave.get("isError")
        payload = reversed_wave["structuredContent"]
        output_schema.validate(payload)
        assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
        expected_result = {
            "operation": "reverse", "resultVersion": 1, "sampleRateHz": 48000, "channels": channels, "frames": frames,
        }
        if width == 3:
            expected_result["sampleBits"] = 24
        assert payload["audioResult"] == expected_result
        name = payload["artifact"]["name"]
        with wave.open(str(directory / name), "rb") as audio:
            assert audio.getparams()[:4] == (channels, width, 48000, frames)
            assert audio.readframes(frames) == b"".join(sample.to_bytes(width, "little", signed=True)
                                                        for sample in expected)
        restored = await exchange(process, "tools/call", {
            "name": tool["name"], "arguments": {"source": name, "destination": f"復元-{request_id}.wav"},
        }, request_id + 1)
        assert not restored.get("isError")
        output = restored["structuredContent"]
        output_schema.validate(output)
        assert output["audioResult"] == payload["audioResult"]
        assert (directory / output["artifact"]["name"]).read_bytes() == original_bytes
        assert original.read_bytes() == original_bytes


async def check_padding(process, directory, tool, extraction, source):
    assert not tool["annotations"]["readOnlyHint"] and not tool["annotations"]["destructiveHint"]
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    original = source.read_bytes()
    arguments = {"source": source.name, "destination": "無音付き.wav", "prefixFrames": 2, "suffixFrames": 1}
    input_schema.validate(arguments)
    too_large = await exchange(process, "tools/call", {
        "name": tool["name"], "arguments": arguments | {"prefixFrames": 4294967295},
    }, 64)
    assert too_large["isError"] and too_large["structuredContent"] == {"errorVersion": 1, "code": "output_limit"}
    assert not (directory / arguments["destination"]).exists()
    padded = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, 65)
    assert not padded.get("isError")
    payload = padded["structuredContent"]
    output_schema.validate(payload)
    assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    report = payload["audioResult"]
    assert report == {
        "operation": "padSilence", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
        "frames": 7, "sourceFrames": 4, "prefixFrames": 2, "suffixFrames": 1,
    }
    padded_name = payload["artifact"]["name"]
    with wave.open(str(directory / padded_name), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 7)
        assert audio.readframes(7) == bytes(8) + struct.pack("<8h", 16384, -32768, -16384, 0, 0, 0, 0, 0) + bytes(4)
    recovered = await exchange(process, "tools/call", {
        "name": extraction["name"],
        "arguments": {"source": padded_name, "destination": "無音を除去.wav",
                      "startFrame": report["prefixFrames"], "frameCount": report["sourceFrames"]},
    }, 66)
    assert not recovered.get("isError")
    recovered_payload = recovered["structuredContent"]
    Draft202012Validator(extraction["outputSchema"]).validate(recovered_payload)
    assert recovered_payload["audioResult"] == {
        "operation": "extract", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
        "frames": 4, "startFrame": 2, "sourceFrames": 7,
    }
    assert (directory / recovered_payload["artifact"]["name"]).read_bytes() == original

    empty = directory / "無音追加前-空.wav"
    with wave.open(str(empty), "wb") as audio:
        audio.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
    silent = await exchange(process, "tools/call", {
        "name": tool["name"], "arguments": arguments | {"source": empty.name, "destination": "無音のみ.wav"},
    }, 67)
    assert not silent.get("isError")
    payload = silent["structuredContent"]
    output_schema.validate(payload)
    assert payload["audioResult"] == report | {"sampleRateHz": 44100, "channels": 1, "frames": 3, "sourceFrames": 0}
    with wave.open(str(directory / payload["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 44100, 3)
        assert audio.readframes(3) == bytes(6)
    assert source.read_bytes() == original


async def check_polarity(process, directory, tool, source):
    original = source.read_bytes()
    arguments = {"source": source.name, "destination": "極性反転.wav", "sourceChannel": "right"}
    input_schema = Draft202012Validator(tool["inputSchema"])
    output_schema = Draft202012Validator(tool["outputSchema"])
    input_schema.check_schema(input_schema.schema)
    output_schema.check_schema(output_schema.schema)
    input_schema.validate(arguments)
    assert not input_schema.is_valid(arguments | {"sourceChannel": "middle"})
    result = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, 68)
    assert not result.get("isError")
    payload = result["structuredContent"]
    output_schema.validate(payload)
    assert payload["artifact"] == {"name": arguments["destination"], "mediaType": "audio/wav"}
    assert payload["audioResult"] == {
        "operation": "invertPolarity", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
        "frames": 4, "sourceChannel": "right", "saturatedSamples": 1,
    }
    with wave.open(str(directory / arguments["destination"]), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 4)
        assert audio.readframes(4) == struct.pack("<8h", 16384, 32767, -16384, 0, 0, 0, 0, 0)
    assert source.read_bytes() == original


async def check_polarity_cancellation(process, directory, invert_tool, downmix_tool):
    source = directory / "equal-channels.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<6h", 8192, 8192, -32768, -32768, -1024, -1024))
    original = source.read_bytes()
    inverted = await exchange(process, "tools/call", {
        "name": invert_tool["name"],
        "arguments": {"source": source.name, "destination": "opposite.wav", "sourceChannel": "right"},
    }, 69)
    assert not inverted.get("isError")
    inverted_payload = inverted["structuredContent"]
    Draft202012Validator(invert_tool["outputSchema"]).validate(inverted_payload)
    assert inverted_payload["audioResult"]["saturatedSamples"] == 1
    mixed = await exchange(process, "tools/call", {
        "name": downmix_tool["name"],
        "arguments": {"source": inverted_payload["artifact"]["name"], "destination": "residual.wav"},
    }, 70)
    assert not mixed.get("isError")
    payload = mixed["structuredContent"]
    Draft202012Validator(downmix_tool["outputSchema"]).validate(payload)
    assert payload["audioResult"]["outputPeakLinear"] == 1 / 32768
    with wave.open(str(directory / payload["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 3)
        assert audio.readframes(3) == struct.pack("<3h", 0, -1, 0)
    assert source.read_bytes() == original


async def check_stereo_correction(process, directory, compare_tool, invert_tool, downmix_tool):
    source = directory / "opposed-pair.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<6h", 8192, -8192, -4096, 4096, 0, 0))
    original = source.read_bytes()

    async def call(tool, request_id, **arguments):
        reply = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, request_id)
        assert not reply.get("isError")
        result = reply["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(result)
        return result

    correction = await call(invert_tool, 79, source=source.name, destination="aligned-pair.wav", sourceChannel="right")
    assert correction["audioResult"]["saturatedSamples"] == 0
    aligned = correction["artifact"]["name"]
    aligned_path = directory / aligned
    aligned_bytes = aligned_path.read_bytes()
    compared = await call(compare_tool, 80, before=source.name, after=aligned,
                          framesPerWindow=2, includeStereoWindowSimilarity=True)
    windows = compared["windows"]
    assert [(w["startFrame"], w["frames"]) for w in windows] == [(0, 2), (2, 1)]
    assert [(w["beforeStereoSimilarity"], w["afterStereoSimilarity"], w["stereoSimilarityDelta"])
            for w in windows] == [(-1, 1, 2), (None, None, None)]
    for request_id, name, destination, samples in (
        (81, source.name, "opposed-mono.wav", (0, 0, 0)),
        (82, aligned, "aligned-mono.wav", (8192, -4096, 0)),
    ):
        mixed = await call(downmix_tool, request_id, source=name, destination=destination)
        assert mixed["audioResult"]["outputPeakLinear"] == max(map(abs, samples)) / 32768
        with wave.open(str(directory / mixed["artifact"]["name"]), "rb") as audio:
            assert audio.getparams()[:4] == (1, 2, 48000, len(samples))
            assert audio.readframes(len(samples)) == struct.pack("<3h", *samples)
    assert source.read_bytes() == original and aligned_path.read_bytes() == aligned_bytes


async def check_mid_rms_after_downmix(process, directory, inspection, downmix):
    source = directory / "half-step-stereo.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<6h", 1, 0, -1, 0, -32768, 32767))
    original = source.read_bytes()
    before = await exchange(process, "tools/call", {
        "name": inspection["name"], "arguments": {"source": source.name, "includeMidSideRms": True},
    }, 84)
    assert not before.get("isError")
    inspect_schema = Draft202012Validator(inspection["outputSchema"])
    inspect_schema.validate(before["structuredContent"])
    assert before["structuredContent"]["midSideRms"]["midLinear"] == 1 / 65536

    mixed = await exchange(process, "tools/call", {
        "name": downmix["name"], "arguments": {"source": source.name, "destination": "half-step-mono.wav"},
    }, 85)
    assert not mixed.get("isError")
    artifact = mixed["structuredContent"]
    Draft202012Validator(downmix["outputSchema"]).validate(artifact)
    name = artifact["artifact"]["name"]
    with wave.open(str(directory / name), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 3)
        assert audio.readframes(3) == struct.pack("<3h", 1, -1, -1)

    after = await exchange(process, "tools/call", {
        "name": inspection["name"], "arguments": {"source": name, "includeMidSideRms": True},
    }, 86)
    assert not after.get("isError")
    result = after["structuredContent"]
    inspect_schema.validate(result)
    assert result["midSideRms"] is None
    assert result["levels"] == [{"peakLinear": 1 / 32768, "rmsLinear": 1 / 32768}]
    assert source.read_bytes() == original


async def check_peak_excerpt(process, directory, inspection, extraction):
    source = directory / "edge-peaks.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<12h", 8192, 8192, 0, 0, 1024, 1024, -256, 256, 0, 0, 16384, -16384))
    original = source.read_bytes()
    measured = await exchange(process, "tools/call", {
        "name": inspection["name"], "arguments": {"source": source.name, "includeMidSidePeakFrames": True},
    }, 89)
    assert not measured.get("isError")
    report = measured["structuredContent"]
    Draft202012Validator(inspection["outputSchema"]).validate(report)
    frames = report["frames"]
    assert frames == 6
    positions = report["midSidePeakFrames"]
    assert positions == {"midFrame": 0, "sideFrame": 5}

    output_schema = Draft202012Validator(extraction["outputSchema"])
    for request_id, field, destination, expected_start, samples in (
        (90, "midFrame", "mid-peak.wav", 0, (8192, 8192, 0, 0)),
        (91, "sideFrame", "side-peak.wav", 4, (0, 0, 16384, -16384)),
    ):
        frame = positions[field]
        start = max(0, frame - 1)
        end = min(frames, frame + 2)
        excerpt = await exchange(process, "tools/call", {
            "name": extraction["name"],
            "arguments": {"source": source.name, "destination": destination, "startFrame": start, "frameCount": end - start},
        }, request_id)
        assert not excerpt.get("isError")
        payload = excerpt["structuredContent"]
        output_schema.validate(payload)
        assert payload["audioResult"] == {
            "operation": "extract", "resultVersion": 1, "sampleRateHz": 48000, "channels": 2,
            "startFrame": expected_start, "frames": 2, "sourceFrames": 6,
        }
        with wave.open(str(directory / payload["artifact"]["name"]), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, 2)
            assert audio.readframes(2) == struct.pack("<4h", *samples)
    assert source.read_bytes() == original


async def check_window_peak_excerpt(process, directory, inspection, extraction):
    source = directory / "window-to-clip.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 8192, 0, 0, 4096, -4096, 2048, 2048, 16384, -16384))
    original = source.read_bytes()
    scan = await exchange(process, "tools/call", {
        "name": inspection["name"],
        "arguments": {
            "source": source.name, "startFrame": 5, "frameCount": 5, "framesPerWindow": 3,
            "includeMidSideWindowPeaks": True,
        },
    }, 94)
    assert not scan.get("isError")
    summary = scan["structuredContent"]
    inspect_schema = Draft202012Validator(inspection["outputSchema"])
    inspect_schema.validate(summary)
    window = max(summary["windows"], key=lambda item: item["midSidePeak"]["sideLinear"])
    assert (window["startFrame"], window["frames"], window["midSidePeak"]["sideLinear"]) == (8, 2, 0.5)
    local = await exchange(process, "tools/call", {
        "name": inspection["name"],
        "arguments": {
            "source": source.name, "startFrame": window["startFrame"], "frameCount": window["frames"],
            "includeMidSidePeakFrames": True,
        },
    }, 95)
    assert not local.get("isError")
    located = local["structuredContent"]
    inspect_schema.validate(located)
    side = located["midSidePeakFrames"]["sideFrame"]
    assert side == 9
    start = max(0, side - 1)
    count = min(located["sourceFrames"], side + 2) - start
    clip = await exchange(process, "tools/call", {
        "name": extraction["name"],
        "arguments": {"source": source.name, "destination": "loud-side.wav", "startFrame": start, "frameCount": count},
    }, 96)
    assert not clip.get("isError")
    result = clip["structuredContent"]
    Draft202012Validator(extraction["outputSchema"]).validate(result)
    assert (result["audioResult"]["startFrame"], result["audioResult"]["frames"]) == (8, 2)
    with wave.open(str(directory / result["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 2)
        assert audio.readframes(2) == struct.pack("<4h", 2048, 2048, 16384, -16384)
    assert source.read_bytes() == original


async def check_opposite_window_preview(process, directory, inspection, extraction, downmix):
    source = directory / "polarity-change.wav"
    opposite = (8192, -8192, -8192, 8192)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<10h", 8192, 8192, -8192, -8192, *opposite, 8192, 0))
    original = source.read_bytes()
    scan = await exchange(process, "tools/call", {
        "name": inspection["name"],
        "arguments": {
            "source": source.name, "framesPerWindow": 2,
            "includeStereoSimilarity": True, "includeStereoWindowSimilarity": True,
        },
    }, 99)
    assert not scan.get("isError")
    report = scan["structuredContent"]
    Draft202012Validator(inspection["outputSchema"]).validate(report)
    assert report["stereoSimilarity"] == 0
    assert [w["stereoSimilarity"] for w in report["windows"]] == [1, -1, None]
    negative, = [w for w in report["windows"] if w["stereoSimilarity"] is not None and w["stereoSimilarity"] < 0]

    excerpt = await exchange(process, "tools/call", {
        "name": extraction["name"],
        "arguments": {
            "source": source.name, "destination": "negative-window.wav",
            "startFrame": negative["startFrame"], "frameCount": negative["frames"],
        },
    }, 100)
    assert not excerpt.get("isError")
    clip = excerpt["structuredContent"]
    Draft202012Validator(extraction["outputSchema"]).validate(clip)
    assert (clip["audioResult"]["startFrame"], clip["audioResult"]["frames"]) == (2, 2)
    excerpt_name = clip["artifact"]["name"]
    excerpt_path = directory / excerpt_name
    excerpt_bytes = excerpt_path.read_bytes()
    with wave.open(str(excerpt_path), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 2)
        assert audio.readframes(2) == struct.pack("<4h", *opposite)

    mixed = await exchange(process, "tools/call", {
        "name": downmix["name"],
        "arguments": {"source": excerpt_name, "destination": "mono-preview.wav"},
    }, 101)
    assert not mixed.get("isError")
    preview = mixed["structuredContent"]
    Draft202012Validator(downmix["outputSchema"]).validate(preview)
    assert preview["audioResult"]["outputPeakLinear"] == 0
    with wave.open(str(directory / preview["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 2)
        assert audio.readframes(2) == bytes(4)
    assert source.read_bytes() == original and excerpt_path.read_bytes() == excerpt_bytes


async def check_dc_window_correction(process, directory, inspection, extraction, removal):
    source = directory / "varying-bias.wav"
    biased = (9216, -3072, 7168, -5120)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<10h", *biased, -7168, 5120, -9216, 3072, 0, 0))
    original = source.read_bytes()

    async def call(tool, request_id, **arguments):
        reply = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, request_id)
        assert not reply.get("isError")
        result = reply["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(result)
        return result

    scan = await call(inspection, 103, source=source.name, framesPerWindow=2,
                      includeDcOffset=True, includeWindowDcOffset=True)
    assert [level["dcOffsetLinear"] for level in scan["levels"]] == [0, 0]
    assert [window["dcOffsetLinear"] for window in scan["windows"]] == [[0.25, -0.125], [-0.25, 0.125], [0, 0]]
    window, = [entry for entry in scan["windows"] if entry["dcOffsetLinear"][0] > 0]
    clip = await call(extraction, 104, source=source.name, destination="biased-clip.wav",
                      startFrame=window["startFrame"], frameCount=window["frames"])
    assert (clip["audioResult"]["startFrame"], clip["audioResult"]["frames"]) == (0, 2)
    clip_name = clip["artifact"]["name"]
    clip_path = directory / clip_name
    clip_bytes = clip_path.read_bytes()
    with wave.open(str(clip_path), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 2)
        assert audio.readframes(2) == struct.pack("<4h", *biased)

    centered = await call(removal, 105, source=clip_name, destination="centered-clip.wav")
    assert centered["audioResult"]["sourceDcOffsetLinear"] == [0.25, -0.125]
    assert centered["audioResult"]["outputDcOffsetLinear"] == [0, 0]
    assert centered["audioResult"]["clippedSamples"] == 0
    corrected_name = centered["artifact"]["name"]
    with wave.open(str(directory / corrected_name), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 2)
        assert audio.readframes(2) == struct.pack("<4h", 1024, 1024, -1024, -1024)
    checked = await call(inspection, 106, source=corrected_name, includeDcOffset=True)
    assert checked["levels"] == [{"peakLinear": 1 / 32, "rmsLinear": 1 / 32, "dcOffsetLinear": 0}] * 2
    assert source.read_bytes() == original and clip_path.read_bytes() == clip_bytes


async def check_channel_rms_excerpt(process, directory, inspection, extraction):
    source = directory / "impulse-and-sustain.wav"
    sustained = (12288, 2048, -12288, -2048, 12288, 2048)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<12h", 16384, 0, 0, 0, 0, 0, *sustained))
    original = source.read_bytes()
    scan = await exchange(process, "tools/call", {
        "name": inspection["name"],
        "arguments": {"source": source.name, "framesPerWindow": 3, "includeWindowRms": True},
    }, 108)
    assert not scan.get("isError")
    report = scan["structuredContent"]
    Draft202012Validator(inspection["outputSchema"]).validate(report)
    peak = max(report["windows"], key=lambda w: w["peakLinear"][0])
    by_rms = max(report["windows"], key=lambda w: w["rmsLinear"][0])
    assert (peak["startFrame"], peak["peakLinear"][0]) == (0, 0.5)
    assert math.isclose(peak["rmsLinear"][0], 0.5 / math.sqrt(3))
    assert (by_rms["startFrame"], by_rms["frames"], by_rms["rmsLinear"]) == (3, 3, [0.375, 0.0625])

    extracted = await exchange(process, "tools/call", {
        "name": extraction["name"],
        "arguments": {
            "source": source.name, "destination": "sustained.wav",
            "startFrame": by_rms["startFrame"], "frameCount": by_rms["frames"],
        },
    }, 109)
    assert not extracted.get("isError")
    clip = extracted["structuredContent"]
    Draft202012Validator(extraction["outputSchema"]).validate(clip)
    assert (clip["audioResult"]["startFrame"], clip["audioResult"]["frames"]) == (3, 3)
    with wave.open(str(directory / clip["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 3)
        assert audio.readframes(3) == struct.pack("<6h", *sustained)
    assert source.read_bytes() == original


async def check_gain_window_limits(process, directory, gain_tool, comparison):
    source = directory / "gain-windows.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<6h", 16384, 0, 0, 20000, -32768, 0))
    original = source.read_bytes()

    rendered = await exchange(process, "tools/call", {
        "name": gain_tool["name"],
        "arguments": {
            "source": source.name, "destination": "gain-windows-output.wav", "linearGain": 32767 / 16384,
        },
    }, 112)
    assert not rendered.get("isError")
    result = rendered["structuredContent"]
    Draft202012Validator(gain_tool["outputSchema"]).validate(result)
    assert result["audioResult"]["clippedSamples"] == 2
    name = result["artifact"]["name"]
    destination = directory / name
    written = destination.read_bytes()
    compared = await exchange(process, "tools/call", {
        "name": comparison["name"],
        "arguments": {"before": source.name, "after": name, "framesPerWindow": 3, "includeWindowPcm16Limits": True},
    }, 113)
    assert not compared.get("isError")
    report = compared["structuredContent"]
    Draft202012Validator(comparison["outputSchema"]).validate(report)
    windows = report["windows"]
    assert [(w["startFrame"], w["frames"]) for w in windows] == [(0, 3), (3, 3)]
    assert [w["beforePcm16Limits"] for w in windows] == [
        [{"negativeSamples": 0, "positiveSamples": 0}], [{"negativeSamples": 1, "positiveSamples": 0}],
    ]
    assert [w["afterPcm16Limits"] for w in windows] == [
        [{"negativeSamples": 0, "positiveSamples": 1}], [{"negativeSamples": 1, "positiveSamples": 1}],
    ]
    assert all(w["pcm16LimitsDelta"] == [{"negativeSamples": 0, "positiveSamples": 1}] for w in windows)
    with wave.open(str(destination), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 6)
        assert audio.readframes(6) == struct.pack("<6h", 32767, 0, 0, 32767, -32768, 0)
    assert source.read_bytes() == original and destination.read_bytes() == written


async def check_channel_peak_excerpt(process, directory, inspection, extraction, selection):
    source = directory / "right-peak-source.wav"
    stereo_excerpt = (-8192, 0, 4096, -16384, 2048, 0)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 0, *stereo_excerpt, 0, 0))
    original = source.read_bytes()

    async def call(tool, request_id, **arguments):
        result = await exchange(process, "tools/call", {"name": tool["name"], "arguments": arguments}, request_id)
        assert not result.get("isError")
        payload = result["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(payload)
        return payload

    inspection_result = await call(
        inspection, 115, source=source.name, startFrame=5, frameCount=4, framesPerWindow=4, includeWindowPeakFrames=True,
    )
    window, = inspection_result["windows"]
    assert window["peakFrames"] == [5, 7]
    peak = window["peakFrames"][1]
    start = max(0, peak - 1)
    count = min(inspection_result["sourceFrames"], peak + 2) - start
    clip = await call(extraction, 116, source=source.name, destination="right-peak-stereo.wav",
                      startFrame=start, frameCount=count)
    assert (clip["audioResult"]["startFrame"], clip["audioResult"]["frames"]) == (6, 3)
    clip_path = directory / clip["artifact"]["name"]
    clip_bytes = clip_path.read_bytes()
    with wave.open(str(clip_path), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 3)
        assert audio.readframes(3) == struct.pack("<6h", *stereo_excerpt)

    mono = await call(selection, 117, source=clip_path.name, destination="right-peak-mono.wav", sourceChannel="right")
    assert mono["audioResult"]["sourceChannel"] == "right"
    with wave.open(str(directory / mono["artifact"]["name"]), "rb") as audio:
        assert audio.getparams()[:4] == (1, 2, 48000, 3)
        assert audio.readframes(3) == struct.pack("<3h", 0, -16384, 0)
    assert source.read_bytes() == original and clip_path.read_bytes() == clip_bytes


async def check_gain_window_rms(process, directory, gain_tool, compare_tool):
    source = directory / "gain-rms-stereo.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<2h", 1, -1) * 5
                          + struct.pack("<10h", 8192, -16384, -8192, 0, 16384, 0, 0, 8192, 1024, -1024))
    original = source.read_bytes()
    rendered = await exchange(process, "tools/call", {
        "name": gain_tool["name"],
        "arguments": {"source": source.name, "destination": "gain-rms-half.wav", "linearGain": 0.5},
    }, 119)
    assert not rendered.get("isError")
    gain = rendered["structuredContent"]
    Draft202012Validator(gain_tool["outputSchema"]).validate(gain)
    assert gain["audioResult"]["clippedSamples"] == 0
    output = directory / gain["artifact"]["name"]
    written = output.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 10)
        audio.setpos(5)
        assert audio.readframes(5) == struct.pack("<10h", 4096, -8192, -4096, 0, 8192, 0, 0, 4096, 512, -512)

    compared = await exchange(process, "tools/call", {
        "name": compare_tool["name"],
        "arguments": {
            "before": source.name, "after": output.name, "startFrame": 5, "frameCount": 5,
            "framesPerWindow": 2, "includeWindowRms": True,
        },
    }, 120)
    assert not compared.get("isError")
    report = compared["structuredContent"]
    Draft202012Validator(compare_tool["outputSchema"]).validate(report)
    assert (report["startFrame"], report["frames"], report["framesPerWindow"]) == (5, 5, 2)
    assert [(w["startFrame"], w["frames"]) for w in report["windows"]] == [(5, 2), (7, 2), (9, 1)]
    before = ([0.25, math.sqrt(0.125)], [math.sqrt(0.125), math.sqrt(0.03125)], [1 / 32, 1 / 32])
    for window, expected in zip(report["windows"], before, strict=True):
        assert window["beforeRmsLinear"] == expected
        assert window["afterRmsLinear"] == [value / 2 for value in expected]
        assert window["rmsDeltaLinear"] == [-value / 2 for value in expected]
    assert source.read_bytes() == original and output.read_bytes() == written


async def check_window_dc_comparison(process, directory, comparison):
    before = [(-32768, 32767), (-32768, 32767), (9216, -3072), (7168, -5120), (1, -1)]
    after = [(32767, -32768), (32767, -32768), (1024, 1024), (-1024, -1024), (0, 0)]
    inputs = {}
    for name, frames in (("before", before), ("after", after)):
        path = directory / f"dc-compare-{name}.wav"
        with wave.open(str(path), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(bytes(3 * 4) + b"".join(struct.pack("<hh", *frame) for frame in frames))
        inputs[name] = path.name
    originals = {name: (directory / path).read_bytes() for name, path in inputs.items()}
    compared = await exchange(process, "tools/call", {
        "name": comparison["name"],
        "arguments": inputs | {"startFrame": 3, "frameCount": 5, "framesPerWindow": 2,
                               "includeWindowDcOffset": True, "includeWindowRms": True},
    }, 121)
    assert not compared.get("isError")
    report = compared["structuredContent"]
    validator = Draft202012Validator(comparison["outputSchema"])
    validator.validate(report)
    assert [(w["startFrame"], w["frames"]) for w in report["windows"]] == [(3, 2), (5, 2), (7, 1)]
    limit = 65535 / 32768
    assert [w["dcOffsetDeltaLinear"] for w in report["windows"]] == [
        [limit, -limit], [-0.25, 0.125], [-1 / 32768, 1 / 32768],
    ]
    assert report["windows"][0]["beforeDcOffsetLinear"] == [-1, 32767 / 32768]
    assert report["windows"][0]["afterDcOffsetLinear"] == [32767 / 32768, -1]
    assert all("rmsDeltaLinear" in w for w in report["windows"])
    assert "dcOffsetDeltaLinear" not in report
    first = report["windows"][0]
    del first["afterDcOffsetLinear"]
    assert not validator.is_valid(report)
    first.update({"afterDcOffsetLinear": [32767 / 32768, -1], "dcOffsetDeltaLinear": [2, -2]})
    assert not validator.is_valid(report)
    assert all((directory / path).read_bytes() == originals[name] for name, path in inputs.items())


async def check_window_endpoint_comparison(process, directory, comparison):
    before = [(-32768, 32767), (0, -32768), (32767, 0), (32766, -32767), (0, 32767)]
    after = [(0, 32767), (32767, -32768), (32767, 32767), (32767, -32768), (0, 32766)]
    inputs = {}
    for name, frames in (("before", before), ("after", after)):
        path = directory / f"endpoint-compare-{name}.wav"
        with wave.open(str(path), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(bytes(3 * 4) + b"".join(struct.pack("<hh", *frame) for frame in frames))
        inputs[name] = path.name
    originals = {name: (directory / path).read_bytes() for name, path in inputs.items()}
    args = inputs | {"startFrame": 3, "frameCount": 5, "framesPerWindow": 2, "includeWindowPcm16Limits": True}
    compared = await exchange(process, "tools/call", {"name": comparison["name"], "arguments": args}, 124)
    assert not compared.get("isError")
    report = compared["structuredContent"]
    validator = Draft202012Validator(comparison["outputSchema"])
    validator.validate(report)
    windows = report["windows"]
    assert [(w["startFrame"], w["frames"]) for w in windows] == [(3, 2), (5, 2), (7, 1)]
    for field, counts in {
        "beforePcm16Limits": [[(1, 0), (1, 1)], [(0, 1), (0, 0)], [(0, 0), (0, 1)]],
        "afterPcm16Limits": [[(0, 1), (1, 1)], [(0, 2), (1, 1)], [(0, 0), (0, 0)]],
        "pcm16LimitsDelta": [[(-1, 1), (0, 0)], [(0, 1), (1, 1)], [(0, 0), (0, -1)]],
    }.items():
        assert [w[field] for w in windows] == [
            [{"negativeSamples": negative, "positiveSamples": positive} for negative, positive in row]
            for row in counts
        ]
    del windows[0]["afterPcm16Limits"]
    assert not validator.is_valid(report)
    empty = await exchange(process, "tools/call", {
        "name": comparison["name"], "arguments": args | {"frameCount": 0},
    }, 125)
    assert not empty.get("isError") and empty["structuredContent"]["windows"] == []
    assert all((directory / path).read_bytes() == originals[name] for name, path in inputs.items())


async def check_window_peak_frame_comparison(process, directory, comparison, extraction):
    before = [(500, -500), (-500, 100), (0, 0), (0, 0), (100, 100)]
    after = [(0, 500), (500, -500), (0, 700), (0, 0), (100, 0)]
    inputs = {}
    for side, frames in (("before", before), ("after", after)):
        path = directory / f"peak-frame-{side}.wav"
        with wave.open(str(path), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(bytes(12) + b"".join(struct.pack("<hh", *frame) for frame in frames))
        inputs[side] = path.name
    originals = {name: (directory / name).read_bytes() for name in inputs.values()}
    options = {"startFrame": 3, "frameCount": 5, "framesPerWindow": 2, "includeWindowPeakFrames": True}
    validator = Draft202012Validator(comparison["outputSchema"])
    for request_id, names, expected_before, expected_after, change in (
        (126, inputs, [[3, 3], [None, None], [7, 7]], [[4, 3], [None, 5], [7, None]], 1),
        (127, {"before": inputs["after"], "after": inputs["before"]},
         [[4, 3], [None, 5], [7, None]], [[3, 3], [None, None], [7, 7]], -1),
    ):
        reply = await exchange(process, "tools/call", {
            "name": comparison["name"], "arguments": names | options,
        }, request_id)
        assert not reply.get("isError")
        report = reply["structuredContent"]
        validator.validate(report)
        windows = report["windows"]
        assert [(w["startFrame"], w["frames"]) for w in windows] == [(3, 2), (5, 2), (7, 1)]
        assert [w["beforePeakFrames"] for w in windows] == expected_before
        assert [w["afterPeakFrames"] for w in windows] == expected_after
        assert [w["peakFrameDelta"] for w in windows] == [[change, 0], [None, None], [0, None]]
        if names["before"] == inputs["before"]:
            await check_paired_peak_excerpts(process, directory, extraction, inputs, windows[0])
        del windows[0]["afterPeakFrames"]
        assert not validator.is_valid(report)
    assert all((directory / name).read_bytes() == data for name, data in originals.items())


async def check_paired_peak_excerpts(process, directory, extraction, inputs, window):
    validator = Draft202012Validator(extraction["outputSchema"])
    for side, field, request_id, expected_start, pcm in (
        ("before", "beforePeakFrames", 128, 2, (0, 0, 500, -500, -500, 100)),
        ("after", "afterPeakFrames", 129, 3, (0, 500, 500, -500, 0, 700)),
    ):
        peak = window[field][0]
        reply = await exchange(process, "tools/call", {
            "name": extraction["name"],
            "arguments": {
                "source": inputs[side], "destination": f"peak-excerpt-{side}.wav",
                "startFrame": peak - 1, "frameCount": 3,
            },
        }, request_id)
        assert not reply.get("isError")
        result = reply["structuredContent"]
        validator.validate(result)
        assert (result["audioResult"]["startFrame"], result["audioResult"]["frames"]) == (expected_start, 3)
        with wave.open(str(directory / result["artifact"]["name"]), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, 3)
            assert audio.readframes(3) == struct.pack("<6h", *pcm)


async def check_stereo_window_similarity_comparison(process, directory, comparison):
    before = [(4096, 4096), (4096, 4096), (4096, 0), (0, 4096), (4096, 0)]
    after = [(4096, -4096), (4096, -4096), (4096, 4096), (4096, 4096), (4096, 4096)]
    inputs = {}
    for side, frames in (("before", before), ("after", after)):
        path = directory / f"stereo-similarity-{side}.wav"
        with wave.open(str(path), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
        inputs[side] = path.name
    originals = {name: (directory / name).read_bytes() for name in inputs.values()}
    args = inputs | {"startFrame": 2, "frameCount": 5, "framesPerWindow": 2, "includeStereoWindowSimilarity": True}
    reply = await exchange(process, "tools/call", {"name": comparison["name"], "arguments": args}, 130)
    assert not reply.get("isError")
    report = reply["structuredContent"]
    validator = Draft202012Validator(comparison["outputSchema"])
    validator.validate(report)
    windows = report["windows"]
    assert [(w["startFrame"], w["frames"]) for w in windows] == [(2, 2), (4, 2), (6, 1)]
    assert [w["beforeStereoSimilarity"] for w in windows] == [1, 0, None]
    assert [w["afterStereoSimilarity"] for w in windows] == [-1, 1, 1]
    assert [w["stereoSimilarityDelta"] for w in windows] == [-2, 1, None]
    windows[0]["stereoSimilarityDelta"] = -2.01
    assert not validator.is_valid(report)
    windows[0]["stereoSimilarityDelta"] = -2
    del windows[-1]["beforeStereoSimilarity"]
    assert not validator.is_valid(report)
    assert all((directory / name).read_bytes() == data for name, data in originals.items())


async def check_mid_side_window_level_comparison(process, directory, comparison):
    before = [(8192, 8192), (-8192, -8192), (8192, 0), (0, 8192), (0, 0)]
    after = [(8192, -8192), (-8192, 8192), (16384, 0), (0, 0), (32767, -32768)]
    inputs = {}
    for side, frames in (("before", before), ("after", after)):
        path = directory / f"mid-side-rms-{side}.wav"
        with wave.open(str(path), "wb") as audio:
            audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
        inputs[side] = path.name
    originals = {name: (directory / name).read_bytes() for name in inputs.values()}
    args = inputs | {
        "startFrame": 2, "frameCount": 5, "framesPerWindow": 2,
        "includeMidSideWindowRms": True, "includeMidSideWindowPeaks": True,
    }
    reply = await exchange(process, "tools/call", {"name": comparison["name"], "arguments": args}, 131)
    assert not reply.get("isError")
    report = reply["structuredContent"]
    validator = Draft202012Validator(comparison["outputSchema"])
    validator.validate(report)
    windows = report["windows"]
    assert [(w["startFrame"], w["frames"]) for w in windows] == [(2, 2), (4, 2), (6, 1)]
    expected_before = [(0.25, 0), (0.125, 0.125), (0, 0)]
    expected_after = [(0, 0.25), (0.25 / math.sqrt(2),) * 2, (1 / 65536, 65535 / 65536)]
    for window, old, new in zip(windows, expected_before, expected_after, strict=True):
        for key, before_rms, after_rms in zip(("midLinear", "sideLinear"), old, new, strict=True):
            assert math.isclose(window["beforeMidSideRms"][key], before_rms, rel_tol=1e-15)
            assert math.isclose(window["afterMidSideRms"][key], after_rms, rel_tol=1e-15)
            assert math.isclose(window["midSideRmsDelta"][key], after_rms - before_rms, rel_tol=1e-15)
    after_peaks = [(0, 0.25), (0.25, 0.25), (1 / 65536, 65535 / 65536)]
    for window, old, new in zip(windows, expected_before, after_peaks, strict=True):
        for key, before_peak, after_peak in zip(("midLinear", "sideLinear"), old, new, strict=True):
            assert window["beforeMidSidePeak"][key] == before_peak
            assert window["afterMidSidePeak"][key] == after_peak
            assert window["midSidePeakDelta"][key] == after_peak - before_peak
    peak = windows[0].pop("afterMidSidePeak")
    assert not validator.is_valid(report)
    windows[0]["afterMidSidePeak"] = peak
    del windows[0]["afterMidSideRms"]
    assert not validator.is_valid(report)
    assert all((directory / name).read_bytes() == data for name, data in originals.items())


async def check_dc_removal_residual_windows(process, directory, removal, comparison):
    source = directory / "changing-offset.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, 17408, -7168, 15360, -9216, 12288, -6144))
    original = source.read_bytes()
    centered = await exchange(process, "tools/call", {
        "name": removal["name"], "arguments": {"source": source.name, "destination": "centered.wav"},
    }, 122)
    assert not centered.get("isError")
    output = centered["structuredContent"]
    Draft202012Validator(removal["outputSchema"]).validate(output)
    assert output["audioResult"]["sourceDcOffsetLinear"] == [0.375, -0.1875]
    assert output["audioResult"]["outputDcOffsetLinear"] == [0, 0]
    assert output["audioResult"]["clippedSamples"] == 0
    output_path = directory / output["artifact"]["name"]
    output_bytes = output_path.read_bytes()
    with wave.open(str(output_path), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 5)
        assert audio.readframes(5) == struct.pack("<10h", -3072, 3072, -5120, 1024, 5120, -1024, 3072, -3072, 0, 0)

    compared = await exchange(process, "tools/call", {
        "name": comparison["name"],
        "arguments": {
            "before": source.name, "after": output_path.name, "framesPerWindow": 2, "includeWindowDcOffset": True,
        },
    }, 123)
    assert not compared.get("isError")
    report = compared["structuredContent"]
    Draft202012Validator(comparison["outputSchema"]).validate(report)
    windows = report["windows"]
    assert [(w["startFrame"], w["frames"]) for w in windows] == [(0, 2), (2, 2), (4, 1)]
    assert [w["beforeDcOffsetLinear"] for w in windows] == [[0.25, -0.125], [0.5, -0.25], [0.375, -0.1875]]
    assert [w["afterDcOffsetLinear"] for w in windows] == [[-0.125, 0.0625], [0.125, -0.0625], [0, 0]]
    assert [w["dcOffsetDeltaLinear"] for w in windows] == [[-0.375, 0.1875]] * 3
    assert source.read_bytes() == original and output_path.read_bytes() == output_bytes


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        with wave.open(str(directory / "入力.wav"), "wb") as stream:
            stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(struct.pack("<8h", 16384, -32768, -16384, 0, 0, 0, 0, 0))
        asyncio.run(check_protocol(Path(sys.argv[1]).resolve(), directory))
