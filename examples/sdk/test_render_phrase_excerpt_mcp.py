# SPDX-License-Identifier: MIT
"""Verify a generated Core excerpt through the local MCP and direct WAV entry points."""

from argparse import ArgumentParser
import asyncio
from contextlib import asynccontextmanager
from hashlib import sha256
from fractions import Fraction
import json
import math
from pathlib import Path
import runpy
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
import wave
from xml.etree import ElementTree as ET

from ostf_sdk import OstfpLimits, open_project, package_score
from test_offline_phrase_sequence import prepare_composition_project


HERE = Path(__file__).resolve().parent
RENDERER = (HERE.parents[1] / "sdk" / "portable-dsp" / "examples" / "c-api" / "portable_dsp_sine_voice_wav.py")


def check_legacy_output_discovery():
    client = runpy.run_path(str(HERE / "render-phrase-excerpt-mcp.py"))
    select = client["select_wav_output"]
    program = {"sampleRateHz": 48000, "channels": 2}
    legacy = SimpleNamespace(inputSchema={}, meta=None)
    assert select(legacy, program, 16)["encoding"] == "pcm-s16le"
    schema = {"properties": {"sampleBits": {"enum": [16, 24]}}}
    assert select(SimpleNamespace(inputSchema=schema, meta=None), program, 24)["encoding"] == "pcm-s24le"
    incompatible = SimpleNamespace(inputSchema=schema, meta={
        client["WAV_METADATA"]: {"output": {"waveFormatTag": 1, "encodingBySampleBits": {"24": "pcm-s16le"}}},
    })
    for tool, expected in ((legacy, "did not advertise PCM24"), (incompatible, "incompatible PCM24")):
        try:
            select(tool, program, 24)
        except RuntimeError as error:
            assert expected in str(error)
        else:
            raise AssertionError("PCM24 selection should have been rejected")


def check_shared_render_connection(directory):
    render = runpy.run_path(str(HERE / "render-phrase-excerpt-mcp.py"))["render_auditions"]
    pool = SimpleNamespace(name="portable_dsp_wav_sine_voice_pool", meta=None,
                           inputSchema={"properties": {"sampleBits": {"enum": [16, 24]}}})
    events = []
    bad_receipt = {}
    extra_tools = []

    async def initialize():
        events.append("initialize")

    async def list_tools():
        events.append("list")
        return SimpleNamespace(tools=[pool, *extra_tools])

    async def call_tool(name, arguments):
        assert name == pool.name and arguments.get("sampleBits", 16) in (16, 24)
        assert arguments["blockFrames"] == 257 and arguments["maxVoices"] == 4
        events.append((arguments["destination"], arguments["program"]["frames"]))
        audio = {"outputFrames": arguments["program"]["frames"], "sampleRateHz": 48000,
                 "channels": 2, "eventCount": 0}
        if arguments.get("sampleBits") == 24:
            audio["sampleBits"] = 24
        artifact = {"name": arguments["destination"], "mediaType": "audio/wav"}
        reply = {"artifact": artifact, "audioResult": audio | bad_receipt.get("audio", {})}
        if not bad_receipt.get("missing"):
            path = directory / arguments["destination"]
            channels = audio["channels"]
            width = audio.get("sampleBits", 16) // 8
            with wave.open(str(path), "wb") as wav:
                wav.setparams((channels, width, bad_receipt.get("wavRate", audio["sampleRateHz"]),
                               0, "NONE", "not compressed"))
                wav.writeframes(bytes(audio["outputFrames"] * channels * width))
            if bad_receipt.get("truncate"):
                path.write_bytes(path.read_bytes()[:-1])
        return SimpleNamespace(structuredContent=reply | bad_receipt.get("reply", {}), isError=False)

    @asynccontextmanager
    async def connect(server):
        assert Path(server.args[-1]) == directory
        events.append("connect")
        yield None, None

    @asynccontextmanager
    async def session(*_):
        yield SimpleNamespace(initialize=initialize, list_tools=list_tools, call_tool=call_tool)

    program = {"sampleRateHz": 48000, "channels": 2, "frames": 3}
    auditions = [(directory / "before.wav", program), (directory / "after.wav", program | {"frames": 4})]
    options = {"block_frames": 257, "max_voices": 4, "max_storage_bytes": 65536}
    with patch.dict(render.__globals__, {"stdio_client": connect, "ClientSession": session}):
        for describe in (False, True):
            events.clear()
            try:
                asyncio.run(render("unused.dll", auditions, **options, sample_bits=24,
                                   describe_output=describe, low_pass_plan={"cutoffHz": 12000, "changes": []}))
            except RuntimeError as error:
                assert "does not support low-pass cutoff plans" in str(error)
            else:
                raise AssertionError("A cutoff plan was accepted without runtime support")
            assert events == ["connect", "initialize", "list"]
            assert all(not path.exists() for path, _ in auditions)
        unchecked = SimpleNamespace(name="portable_dsp_wav_low_pass_plan", inputSchema={"properties": {}})
        extra_tools.append(unchecked)
        events.clear()
        try:
            asyncio.run(render("unused.dll", auditions, **options, sample_bits=24,
                               low_pass_plan={"cutoffHz": 12000, "changes": []}))
        except RuntimeError as error:
            assert "does not advertise checked low-pass previews" in str(error)
        else:
            raise AssertionError("The adapter accepted a cutoff renderer with no preview identities")
        assert events == ["connect", "initialize", "list"]
        assert all(not path.exists() for path, _ in auditions)
        extra_tools.clear()
        events.clear()
        results = asyncio.run(render("unused.dll", auditions, **options, sample_bits=24))
        assert events == ["connect", "initialize", "list", ("before.wav", 3), ("after.wav", 4)]
        assert [r["audioResult"]["outputFrames"] for r in results] == [3, 4]
        for field, observed in (("outputFrames", 4), ("sampleRateHz", 44100), ("channels", True), ("sampleBits", 16)):
            bad_receipt["audio"] = {field: observed}
            events.clear()
            try:
                asyncio.run(render("unused.dll", auditions, **options, sample_bits=24))
            except RuntimeError as error:
                assert f"requested {field}" in str(error)
            else:
                raise AssertionError(f"Incorrect {field} was accepted")
            assert events == ["connect", "initialize", "list", ("before.wav", 3)]
        bad_receipt.clear()
        bad_receipt["reply"] = {"artifact": {"name": "other.wav", "mediaType": "audio/wav"}}
        try:
            asyncio.run(render("unused.dll", auditions, **options, sample_bits=24))
        except RuntimeError as error:
            assert "unexpected WAV artifact" in str(error)
        else:
            raise AssertionError("An incorrect artifact was accepted")
        for fault, diagnostic in (
            ({"missing": True}, "WAV could not be read"),
            ({"wavRate": 44100}, "WAV header did not match"),
            ({"truncate": True}, "final PCM frame was complete"),
        ):
            destination = directory / f"{next(iter(fault))}.wav"
            bad_receipt.clear()
            bad_receipt.update(fault)
            events.clear()
            try:
                asyncio.run(render("unused.dll", [(destination, program), auditions[1]], **options, sample_bits=24))
            except RuntimeError as error:
                assert diagnostic in str(error)
            else:
                raise AssertionError(f"An invalid WAV was accepted: {fault}")
            assert events == ["connect", "initialize", "list", (destination.name, 3)]
            if "truncate" in fault:
                with wave.open(str(destination), "rb") as wav:
                    assert wav.getnframes() == program["frames"]
        bad_receipt.clear()
        pool.inputSchema = {}
        legacy, = asyncio.run(render("unused.dll", auditions[:1], **options, sample_bits=16))
        assert "sampleBits" not in legacy["audioResult"]


def check_meter_plot_markers(directory):
    client = runpy.run_path(str(HERE / "render-phrase-excerpt-mcp.py"))
    clock = {
        "boundaries": [{"sourceTick": 0, "sampleFrame": 0}, {"sourceTick": 1800, "sampleFrame": 90000},
                       {"sourceTick": 3360, "sampleFrame": 194000}],
        "meterChanges": [
            {"sourceTick": 1440, "sampleFrame": 72000, "numerator": 4, "denominator": 4},
            {"sourceTick": 1800, "sampleFrame": 90000, "numerator": 6, "denominator": 8},
        ],
    }
    path = directory / "meter-plot-markers.json"
    assert client["plot_marker_args"](clock, path, "--markers") == ("--markers", path)
    assert json.loads(path.read_bytes()) == [
        {"frame": 0, "label": "Tick 0"},
        {"frame": 72000, "label": "Tick 1,440 (4/4)"},
        {"frame": 90000, "label": "Tick 1,800 (6/8)"},
        {"frame": 194000, "label": "Tick 3,360"},
    ]


def check_fractional_peak_positions():
    client = runpy.run_path(str(HERE / "render-phrase-excerpt-mcp.py"))
    clock = {"boundaries": [
        {"sourceTick": 1440, "frameNumerator": "0", "frameDenominator": "1"},
        {"sourceTick": 1800, "frameNumerator": "18000", "frameDenominator": "1"},
        {"sourceTick": 1801, "frameNumerator": "54200", "frameDenominator": "3"},
        {"sourceTick": 2880, "frameNumerator": "216050", "frameDenominator": "3"},
    ]}
    measured = {"frames": 72017, "windows": [
        {"startFrame": 0, "peakFrames": [None, 0]},
        {"startFrame": 16000, "peakFrames": [18066, 18067]},
    ]}
    assert client["peak_score_positions"](measured, clock) == [
        {"startFrame": 0, "peaks": [None, {
            "sampleFrame": 0, "sourceTickNumerator": "1440", "sourceTickDenominator": "1",
        }]},
        {"startFrame": 16000, "peaks": [
            {"sampleFrame": 18066, "sourceTickNumerator": "180099", "sourceTickDenominator": "100"},
            {"sampleFrame": 18067, "sourceTickNumerator": "270151", "sourceTickDenominator": "150"},
        ]},
    ]
    with TemporaryDirectory() as temporary:
        plan = Path(temporary) / "cutoffs.json"
        plan.write_text(json.dumps({"cutoffHz": 12000, "changes": [
            {"sourceTick": 1799, "cutoffHz": 6000},
            {"sourceTick": 1801, "cutoffHz": 3000},
            {"sourceTick": 1802, "cutoffHz": 1000},
        ]}), encoding="utf-8")
        mapped = client["prepare_cutoff_plan"](plan, clock | {"sampleRateHz": 48000}, measured["frames"])
        assert [change["frame"] for change in mapped["changes"]] == [17950, 18067, 18117]


def check_mapped_windows(positions, windows, *, change_frame, change_tick, frames_per_tick):
    for mapped, measured in zip(positions, windows, strict=True):
        assert mapped["startFrame"] == measured["startFrame"]
        for peak, frame in zip(mapped["peaks"], measured["peakFrames"], strict=True):
            if frame is None:
                assert peak is None
                continue
            expected = 1440 + Fraction(frame, 50) if frame < change_frame else (
                change_tick + Fraction(frame - change_frame) / frames_per_tick
            )
            assert peak["sampleFrame"] == frame
            assert Fraction(int(peak["sourceTickNumerator"]), int(peak["sourceTickDenominator"])) == expected


def check_composed_routing_audition(library, directory):
    fixture = HERE / "phrase-routing-waltz.ostfp"
    template = HERE / "composition-four-bars-six-eight.ostf"
    prepared = directory / "prepared-routing.ostfp"
    prepare_composition_project(fixture, prepared, template.read_bytes())
    prepared_bytes = prepared.read_bytes()
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=32)
    compose = [sys.executable, str(HERE / "compose-offline.py"), "--seed", "4", "--ending", "plagal"]
    arranged_core = directory / "arranged-routing.ostf"
    arranged_project = directory / "arranged-routing.ostfp"
    for source, destination in ((template, arranged_core), (prepared, arranged_project)):
        subprocess.run([*compose, str(source), "--output", str(destination)], check=True, capture_output=True, timeout=40)
    project_bytes = arranged_project.read_bytes()
    initial = open_project(prepared_bytes, limits)
    project = open_project(project_bytes, limits)
    assert project.score.original.copy_bytes() == arranged_core.read_bytes()
    assert project.read_member("settings.txt").copy_bytes() == initial.read_member("settings.txt").copy_bytes()
    routing = json.loads(initial.read_member("production.json").copy_bytes())
    routing["score"]["sha256"] = project.score.original.identify().sha256
    assert json.loads(project.read_member("production.json").copy_bytes()) == routing

    reserved_template = json.loads(template.read_bytes())
    lead_clips = next(track["clips"] for track in reserved_template["tracks"] if track["id"] == "lead")
    lead_clips.append(lead_clips[0] | {"id": "lead-opening"})
    lead_clips[0]["duration"] *= 2
    prepared_reserved = directory / "prepared-reserved.ostfp"
    prepare_composition_project(fixture, prepared_reserved, json.dumps(reserved_template).encode())
    original_reserved = prepared_reserved.read_bytes()
    clip_map = directory / "reserved-clips.json"
    clip_map.write_text(json.dumps({"lead": [None, "lead-1", None, None]}), encoding="utf-8")
    arranged_reserved = directory / "arranged-reserved.ostfp"
    subprocess.run([*compose, prepared_reserved, "--clip-map", clip_map, "--output", arranged_reserved],
                   check=True, capture_output=True, timeout=40)
    reserved_bytes = arranged_reserved.read_bytes()
    reserved = open_project(reserved_bytes, limits)
    saved = json.loads(reserved.score.original.copy_bytes())
    lead = next(track for track in saved["tracks"] if track["id"] == "lead")
    clips = {clip["id"]: clip for clip in lead["clips"]}
    assert clips["lead-opening"]["notes"][0]["start"] == 0
    assert clips["lead-1"]["start"] == 0 and clips["lead-1"]["notes"][0]["start"] == 1440
    assert clips["lead-2"]["notes"] == []
    assert reserved.read_member("settings.txt").copy_bytes() == initial.read_member("settings.txt").copy_bytes()
    routing["score"]["sha256"] = reserved.score.original.identify().sha256
    assert json.loads(reserved.read_member("production.json").copy_bytes()) == routing

    client = runpy.run_path(str(HERE / "render-phrase-excerpt-mcp.py"))
    auditions = []
    excerpts = []
    for id_, source in (("core", arranged_core), ("ostfp", arranged_project), ("reserved", arranged_reserved)):
        program, excerpt = client["prepare"](
            source, directory / f"preview-{id_}.json", start_bar=2, display_bar=None, bars=1,
            drum_cues=True, note_velocity=False, parts=None, routing={}, include_score_clock=True,
        )
        auditions.append((directory / f"arranged-{id_}.wav", program))
        excerpts.append(excerpt)
    assert auditions[0][1] == auditions[1][1] == auditions[2][1] and auditions[0][1]["events"]
    assert auditions[0][1]["frames"] == 72000
    assert excerpts[0] == excerpts[1] == excerpts[2]
    receipts = asyncio.run(client["render_auditions"](library, auditions, block_frames=257, max_voices=4,
                                                     max_storage_bytes=65536, sample_bits=24))
    assert receipts[0]["audioResult"] == receipts[1]["audioResult"] == receipts[2]["audioResult"]
    assert auditions[0][0].read_bytes() == auditions[1][0].read_bytes() == auditions[2][0].read_bytes()
    with wave.open(str(auditions[0][0]), "rb") as rendered:
        assert rendered.getparams()[:4] == (2, 3, 48000, 72000)
    assert arranged_project.read_bytes() == project_bytes and prepared.read_bytes() == prepared_bytes
    assert arranged_reserved.read_bytes() == reserved_bytes and prepared_reserved.read_bytes() == original_reserved
    print("Standalone Core, routing-only OSTFP and reserved-Clip OSTFP produced identical audition programs and PCM24 WAVs.")


def check_mixed_meter_composition_audition(library, directory, inspector=None):
    template = HERE / "composition-mixed-meter.ostf"
    package = directory / "mixed-composition-template.ostfp"
    prepare_composition_project(HERE / "phrase-routing-waltz.ostfp", package, template.read_bytes())
    core = directory / "mixed-composition.ostf"
    project = directory / "mixed-composition.ostfp"
    for source, output in ((template, core), (package, project)):
        subprocess.run([sys.executable, HERE / "compose-offline.py", source,
                        "--start-tick", "1920", "--seed", "4", "--ending", "plagal", "--output", output],
                       check=True, capture_output=True, timeout=40)

    client = runpy.run_path(str(HERE / "render-phrase-excerpt-mcp.py"))
    standalone_program = directory / "mixed-standalone.json"
    archive_program = directory / "mixed-package.json"
    options = {"display_bar": None, "drum_cues": True, "note_velocity": False, "parts": None,
               "routing": {}, "include_score_clock": True}
    standalone, summary = client["prepare"](core, standalone_program, start_bar=2, bars=4, **options)
    packaged, tick_summary = client["prepare"](
        project, archive_program, start_bar=None, bars=None, source_ticks=(1920, 7680), **options)
    assert standalone == packaged
    assert summary["tracks"] == tick_summary["tracks"] == {"lead": 8, "bass": 8, "drums": 32}
    assert summary["eventCount"] == tick_summary["eventCount"] == 96
    assert (tick_summary["startTick"], tick_summary["endTick"]) == (1920, 7680)

    plot_markers = directory / "mixed-composition-markers.json"
    assert client["plot_marker_args"](summary["scoreClock"], plot_markers, "--markers") == ("--markers", plot_markers)
    assert json.loads(plot_markers.read_bytes()) == [
        {"frame": 0, "label": "Tick 1,920 (6/8)"},
        {"frame": 308571, "label": "Tick 7,680"},
    ]

    wav = directory / "mixed-composition.wav"
    command = [sys.executable, RENDERER, library, standalone_program, wav,
               "--block-frames", "4096", "--voice-pool", "4", "65536", "--sample-bits", "24"]
    direct = json.loads(subprocess.check_output(command, timeout=40))
    reference = wav.read_bytes()
    wav.unlink()
    observed, = asyncio.run(client["render_auditions"](library, [(wav, packaged)], block_frames=257, max_voices=4,
                                                      max_storage_bytes=65536, sample_bits=24))
    assert direct == observed["audioResult"] == {
        "sampleRateHz": 48000, "channels": 2, "outputFrames": 308571, "eventCount": 96,
        "maxVoices": 4, "maxStorageBytes": 65536, "sampleBits": 24,
    }
    assert wav.read_bytes() == reference
    with wave.open(str(wav), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 48000, 308571)
        assert any(audio.readframes(120))
    if inspector is not None:
        window_args = client["window_measurement_args"](inspector, direct["outputFrames"], 24000)
        report = client["inspect_render"](inspector, wav, direct, window_args)["inspection"]
        assert len(report["windows"]) == 13 and report["windows"][-1]["frames"] == 20571
        plot_directory = directory / "mixed-composition-plot"
        plot_directory.mkdir()
        plot = plot_directory / "levels.svg"
        client["present_measurements"](report, plot_directory, plot=plot, score_clock=summary["scoreClock"])
        ns = {"s": "http://www.w3.org/2000/svg"}
        figure = ET.parse(plot)
        assert figure.findtext("s:title", namespaces=ns) == "PCM24 WAV peak and RMS envelope"
        markers = figure.findall(".//s:g[@data-markers='single']/s:line", ns)
        assert [(int(line.attrib["data-frame"]), float(line.attrib["x1"])) for line in markers] == [
            (0, 72), (308571, 572),
        ]
        assert [line.findtext("s:title", namespaces=ns) for line in markers] == [
            "Tick 1,920 (6/8) · frame 0", "Tick 7,680 · frame 308,571",
        ]
        assert len(figure.findall("s:g[@data-channel]", ns)) == 2

        plan = directory / "mixed-cutoff-plan.json"
        settings = {"cutoffHz": 12000, "changes": [
            {"sourceTick": 1920, "cutoffHz": 100},
            {"sourceTick": 3361, "cutoffHz": 40},
        ]}
        plan.write_text(json.dumps(settings), encoding="utf-8")
        cutoff_plot = directory / "mixed-cutoff.svg"
        command = [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, core,
                   "--source-ticks", "0", "7680", "--drum-cues", "--sample-bits", "24",
                   "--measure-with", inspector, "--measure-window-frames", "24000",
                   "--low-pass-plan", plan, "--measurement-svg", cutoff_plot, "--include-score-clock"]
        source = core.read_bytes()
        measured = json.loads(subprocess.check_output(command, timeout=40))
        assert measured["lowPassPlan"] == {"cutoffHz": 12000, "changes": [
            {"sourceTick": 1920, "frame": 102857, "cutoffHz": 100},
            {"sourceTick": 3361, "frame": 180054, "cutoffHz": 40},
        ]}
        assert measured["audioResult"]["outputFrames"] == 411429
        before = measured["comparison"]["windows"][-2]["beforeRmsLinear"]
        after = measured["comparison"]["windows"][-2]["afterRmsLinear"]
        assert all(0 < processed < original * 0.5 for original, processed in zip(before, after, strict=True))
        window = measured["comparison"]["windows"][-2]
        positions = measured["comparedPeakScorePositions"][-2]
        assert positions["startFrame"] == window["startFrame"]
        assert [peak["sampleFrame"] for peak in positions["peaks"]] == window["afterPeakFrames"]
        figure = ET.parse(cutoff_plot)
        before_lines = figure.findall(".//s:g[@data-markers='before']/s:line", ns)
        after_lines = figure.findall(".//s:g[@data-markers='after']/s:line", ns)
        assert any(line.findtext("s:title", namespaces=ns) == "Tick 1,920 (6/8) · frame 102,857"
                   for line in before_lines)
        assert [line.attrib["data-frame"] for line in after_lines] == ["0", "102857", "180054"]
        saved_wav = directory / "mixed-cutoff.wav"
        saved = json.loads(subprocess.check_output([
            *command[:3], project, saved_wav, "--source-ticks", "0", "7680", "--drum-cues", "--sample-bits", "24",
            "--low-pass-plan", plan,
        ], timeout=40))
        assert saved["lowPassPlan"] == measured["lowPassPlan"]
        assert saved["audioResult"] == measured["audioResult"]
        inspected = json.loads(subprocess.check_output([
            inspector, "--inspect", saved_wav, "--frames-per-window", "24000",
            "--include-window-rms", "--include-window-peak-frames",
        ], timeout=30))
        assert inspected["sampleBits"] == 24 and inspected["frames"] == 411429
        for window, saved_window in zip(measured["comparison"]["windows"], inspected["windows"], strict=True):
            assert window["afterRmsLinear"] == saved_window["rmsLinear"]
            assert window["afterPeakFrames"] == saved_window["peakFrames"]
        saved_plot = cutoff_plot.read_bytes()
        settings["changes"][-1]["sourceTick"] = 7680
        plan.write_text(json.dumps(settings), encoding="utf-8")
        invalid = subprocess.run(command, capture_output=True, timeout=40)
        assert invalid.returncode == 1 and b"Source Ticks inside the excerpt" in invalid.stderr
        assert cutoff_plot.read_bytes() == saved_plot and core.read_bytes() == source
    wav.unlink()
    print(f"Mixed-meter composition: direct Core and MCP OSTFP matched 308571 PCM24 frames; "
          f"SHA-256 {sha256(reference).hexdigest()}.")


def check_cutoffs_across_tempo_change(library, inspector, score, original_wav, directory):
    plan = directory / "tempo-cutoffs-by-tick.json"
    events = [
        {"sourceTick": 1799, "cutoffHz": 4500, "frame": 17950},
        {"sourceTick": 1800, "cutoffHz": 1200, "frame": 18000},
        {"sourceTick": 1801, "cutoffHz": 300, "frame": 18067},
    ]
    initial_cutoff = 12000
    plan.write_text(json.dumps({"cutoffHz": initial_cutoff, "changes": [
        {"sourceTick": event["sourceTick"], "cutoffHz": event["cutoffHz"]} for event in events
    ]}), encoding="utf-8")
    inspection_options = ["--frames-per-window", "1000", "--include-window-rms", "--include-window-peak-frames"]
    command = [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, score,
               "--source-ticks", "1440", "2880", "--drum-cues", "--measure-with", inspector,
               "--measure-window-frames", "1000", "--block-frames", "257", "--low-pass-plan", plan]
    original_score = score.read_bytes()
    original_audio = original_wav.read_bytes()
    measured = json.loads(subprocess.check_output(command, timeout=40))
    assert measured["lowPassPlan"] == {"cutoffHz": initial_cutoff, "changes": events}
    assert measured["audioResult"]["outputFrames"] == 90000
    original = json.loads(subprocess.check_output([inspector, "--inspect", original_wav, *inspection_options],
                                                  timeout=30))

    def measure_frame_plan(name, shift):
        frame_plan = directory / f"{name}.json"
        frame_plan.write_text(json.dumps([
            {"frame": event["frame"] + shift, "cutoffHz": event["cutoffHz"]} for event in events
        ]), encoding="utf-8")
        destination = directory / f"{name}.wav"
        subprocess.run([sys.executable, RENDERER.with_name("portable_dsp_low_pass_wav.py"),
                        library, original_wav, destination, "--cutoff-plan", frame_plan,
                        "--cutoff-hz", str(initial_cutoff), "--block-frames", "4096"],
                       check=True, capture_output=True, timeout=30)
        return json.loads(subprocess.check_output([inspector, "--inspect", destination, *inspection_options],
                                                  timeout=30))

    aligned = measure_frame_plan("tempo-cutoffs-by-frame", 0)
    shifted = measure_frame_plan("tempo-cutoffs-one-frame-late", 1)
    assert measured["inspection"] == original
    for compared, before, after in zip(measured["comparison"]["windows"], original["windows"],
                                       aligned["windows"], strict=True):
        assert (compared["startFrame"], compared["frames"]) == (before["startFrame"], before["frames"])
        for key, label in (("peakLinear", "PeakLinear"), ("rmsLinear", "RmsLinear"), ("peakFrames", "PeakFrames")):
            assert compared[f"before{label}"] == before[key]
            assert compared[f"after{label}"] == after[key]
    assert any(aligned["windows"][index]["rmsLinear"] != shifted["windows"][index]["rmsLinear"]
               for index in (17, 18))

    output = directory / "tempo-cutoffs-by-tick.wav"
    plan_bytes = plan.read_bytes()
    save = [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, score, output,
            "--source-ticks", "1440", "2880", "--drum-cues", "--block-frames", "257", "--low-pass-plan", plan]
    description = json.loads(subprocess.check_output([*save, "--describe-output"], timeout=40))
    assert not output.exists()
    assert description["outputAudio"]["encoding"] == "pcm-s16le"
    assert description["lowPassPlan"] == measured["lowPassPlan"]
    saved = json.loads(subprocess.check_output(save, timeout=40))
    assert saved == {key: measured[key] for key in ("excerpt", "audioResult", "lowPassPlan", "lowPassPreview")} | {
        "artifact": {"name": output.name, "mediaType": "audio/wav"},
    }
    assert "lowPassPreview" not in description
    preview = saved["lowPassPreview"]
    identity = preview["inputIdentities"]
    assert identity["source"]["sha256"] == sha256(original_wav.read_bytes()).hexdigest()
    assert (identity["startFrame"], identity["frameCount"]) == (0, saved["audioResult"]["outputFrames"])
    final_bytes = output.read_bytes()
    assert final_bytes == (directory / "tempo-cutoffs-by-frame.wav").read_bytes()
    assert plan.read_bytes() == plan_bytes  # The plan shares the destination's basename.
    repeat = subprocess.run(save, capture_output=True, timeout=40)
    assert repeat.returncode == 1 and b"Destination already exists" in repeat.stderr
    assert output.read_bytes() == final_bytes
    invalid_plan = directory / "invalid-tempo-cutoffs.json"
    invalid_plan.write_text(json.dumps({"cutoffHz": initial_cutoff, "changes": [
        {"sourceTick": 2880, "cutoffHz": 300},
    ]}), encoding="utf-8")
    invalid_output = directory / "invalid-tempo-cutoffs.wav"
    invalid = subprocess.run([*save[:4], invalid_output, *save[5:-1], invalid_plan], capture_output=True, timeout=40)
    assert invalid.returncode == 1 and b"Source Ticks inside the excerpt" in invalid.stderr
    assert not invalid_output.exists()
    assert score.read_bytes() == original_score and original_wav.read_bytes() == original_audio
    print("Tempo-change cutoff plan: 90 measured windows matched the fixed frame plan, including frames 17950, 18000 and 18067.")
    print("Score-tick filtered WAV matched the fixed-frame reference bytes and preserved its neighboring JSON plan.")


def check_legacy_cutoff_refusal(library, directory):
    fixture = HERE / "composition-mixed-meter.ostf"
    score = fixture.read_bytes()
    wav = directory / "legacy-unfiltered.wav"
    filtered = directory / "legacy-filtered.wav"
    plan = directory / "legacy-cutoffs.json"
    plan.write_text(json.dumps({"cutoffHz": 12000, "changes": [
        {"sourceTick": 240, "cutoffHz": 1200},
    ]}), encoding="utf-8")
    plan_bytes = plan.read_bytes()
    command = [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, fixture]
    selection = ["--source-ticks", "0", "1920", "--part", "lead"]
    for options in ([], ["--describe-output"]):
        refused = subprocess.run([*command, filtered, *selection, "--low-pass-plan", plan, *options],
                                 capture_output=True, timeout=40)
        assert refused.returncode == 1 and not refused.stdout
        assert b"does not support low-pass cutoff plans" in refused.stderr
        assert not filtered.exists()
    legacy = json.loads(subprocess.check_output([*command, wav, *selection], timeout=40))
    assert legacy["artifact"] == {"name": wav.name, "mediaType": "audio/wav"}
    with wave.open(str(wav), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 102857)
        assert any(audio.readframes(256))
    assert fixture.read_bytes() == score and plan.read_bytes() == plan_bytes
    print("The older C library refused cutoff-plan describe and export while saving 102857 unfiltered PCM16 frames.")


def check_concurrent_score_audition_export(library, directory):
    client = runpy.run_path(str(HERE / "render-phrase-excerpt-mcp.py"))
    score = HERE / "composition-mixed-meter.ostf"
    score_bytes = score.read_bytes()
    plan = directory / "competing-cutoffs.json"
    plan_bytes = b'{"cutoffHz":12000,"changes":[{"sourceTick":240,"cutoffHz":100}]}'
    plan.write_bytes(plan_bytes)
    destination = directory / "competing.wav"
    baseline = directory / "competing-reference.wav"
    command = [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, score]
    selection = ["--source-ticks", "0", "1920", "--part", "lead"]
    with wave.open(str(baseline), "wb") as audio:
        audio.setparams((2, 2, 48000, 1, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<2h", 3456, -7890))
    competitor = baseline.read_bytes()

    # Publish a valid competing WAV after the native processor yields its last block,
    # before the normal writer tries to move the completed candidate into place.
    shim = directory / "filter-with-competing-writer.py"
    low_pass = client["LOW_PASS"]
    shim.write_text(f"""
from contextlib import contextmanager
from pathlib import Path
import runpy
from shutil import copyfileobj
import sys
from unittest.mock import patch

sys.path.insert(0, {str(low_pass.parent)!r})
import pcm16_wav

new_pcm_wav = pcm16_wav._new_pcm_wav

@contextmanager
def competing_writer(destination, **settings):
    try:
        with new_pcm_wav(destination, **settings) as output:
            yield output
            with Path({str(baseline)!r}).open("rb") as source, destination.open("xb") as other:
                copyfileobj(source, other)
    except FileExistsError:
        print("WAV publication detected the competing destination.", file=sys.stderr)
        raise

with patch.object(pcm16_wav, "_new_pcm_wav", competing_writer):
    runpy.run_path({str(low_pass)!r}, run_name="__main__")
""", encoding="utf-8")
    invoke = f"""
from functools import partial
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory

sys.argv[0] = sys.argv.pop(1)
main = runpy.run_path(sys.argv[0])["main"]
main.__globals__.update(
    LOW_PASS=Path({str(shim)!r}),
    TemporaryDirectory=partial(TemporaryDirectory, dir={str(directory)!r}),
)
main()
"""
    refused = subprocess.run([sys.executable, "-B", "-c", invoke, *command[1:], destination,
                              *selection, "--low-pass-plan", plan], capture_output=True, timeout=90)
    assert refused.returncode == 1 and not refused.stdout, refused
    assert b"WAV publication detected the competing destination." in refused.stderr, refused.stderr
    assert destination.name.encode("utf-8") in refused.stderr
    assert destination.read_bytes() == competitor
    assert score.read_bytes() == score_bytes and plan.read_bytes() == plan_bytes
    assert set(directory.iterdir()) == {baseline, destination, plan, shim}
    print("Score-tick WAV export preserved another writer's complete WAV and left no staged output.")


def check_cutoff_frame_rounding(library, directory):
    score = directory / "fine-tick-score.ostf"
    core = json.loads((HERE / "composition-mixed-meter.ostf").read_bytes())
    # At 120 BPM and 48 kHz this gives exactly 5/8 frame per Source Tick.
    core["ppq"] = 38400
    core["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 120}]
    score_bytes = json.dumps(core).encode("utf-8")
    score.write_bytes(score_bytes)
    plan = directory / "cutoffs-by-tick.json"
    dry = directory / "dry.wav"
    filtered = directory / "filtered.wav"
    command = [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, score]
    options = ["--source-ticks", "0", "1922", "--part", "lead"]
    initial = 12000
    planned_changes = [{"sourceTick": 4, "cutoffHz": 6000}, {"sourceTick": 12, "cutoffHz": 200}]
    plan.write_text(json.dumps({"cutoffHz": initial, "changes": planned_changes}), encoding="utf-8")
    subprocess.run([*command, dry, *options], check=True, capture_output=True, timeout=45)
    result = json.loads(subprocess.check_output([*command, filtered, *options, "--low-pass-plan", plan], timeout=45))
    frame_changes = [{"frame": 2, "cutoffHz": 6000}, {"frame": 8, "cutoffHz": 200}]
    assert result["lowPassPlan"] == {"cutoffHz": initial, "changes": [
        tick | frame for tick, frame in zip(planned_changes, frame_changes, strict=True)
    ]}
    assert result["audioResult"]["outputFrames"] == 1201

    def render_frame_reference(source, name, changes):
        frame_plan = directory / f"{name}.json"
        reference = directory / f"{name}.wav"
        frame_plan.write_text(json.dumps(changes), encoding="utf-8")
        subprocess.run([sys.executable, RENDERER.with_name("portable_dsp_low_pass_wav.py"),
                        library, source, reference, "--cutoff-plan", frame_plan, "--cutoff-hz", str(initial)],
                       check=True, capture_output=True, timeout=30)
        return reference.read_bytes()

    filtered_bytes = filtered.read_bytes()
    assert filtered_bytes == render_frame_reference(dry, "reference", frame_changes) != dry.read_bytes()
    preview = result["lowPassPreview"]
    directory_before = set(directory.iterdir())
    preview_mode = [*command, *options, "--low-pass-plan", plan, "--preview-effect"]
    preview_only = json.loads(subprocess.check_output(preview_mode, timeout=45))
    assert preview_only["previewOnly"] is True and "artifact" not in preview_only
    assert preview_only["lowPassPreview"] == preview and preview_only["lowPassPlan"] == result["lowPassPlan"]
    assert set(directory.iterdir()) == directory_before
    refusal = subprocess.run([*preview_mode, "--measure-window-frames", "1"], capture_output=True, timeout=45)
    assert refusal.returncode == 1 and b"effect preview exceeds 256 windows" in refusal.stderr, refusal
    refusal = subprocess.run([*command, "--preview-effect", *options], capture_output=True, timeout=45)
    assert refusal.returncode == 2 and b"requires --low-pass-plan or --saved-gain-lane" in refusal.stderr, refusal
    for label, path in (("before", dry), ("after", filtered)):
        with wave.open(str(path), "rb") as audio:
            frames = audio.getnframes()
            values = struct.unpack(f"<{frames * 2}h", audio.readframes(frames))
        for channel in range(2):
            channel_samples = values[channel::2]
            assert preview[label + "PeakLinear"][channel] == max(map(abs, channel_samples)) / 32768
            assert preview[label + "RmsLinear"][channel] == math.sqrt(sum(v * v for v in channel_samples) / frames) / 32768

    rejected = directory / "rejected.wav"
    for ticks, reason in (
        ((1, 2), b"Source Ticks 1 and 2 round to the same WAV frame 1"),
        ((1921,), b"Source Tick 1921 rounds to frame 1201 at the exclusive WAV end"),
    ):
        plan.write_text(json.dumps({"cutoffHz": initial, "changes": [
            {"sourceTick": tick, "cutoffHz": 200} for tick in ticks
        ]}), encoding="utf-8")
        refused = subprocess.run([*command, rejected, *options, "--low-pass-plan", plan],
                                 capture_output=True, timeout=45)
        assert refused.returncode == 1 and not refused.stdout and reason in refused.stderr, refused
        assert not rejected.exists()
    assert score.read_bytes() == score_bytes and filtered.read_bytes() == filtered_bytes
    print("Half-frame cutoffs matched explicit even frames 2 and 8; collapsed changes and EOF rounding were rejected.")

    # Keep the lead note within the later excerpt. Tick 1 has absolute frame position 5/8.
    core["tracks"][0]["clips"][0]["notes"][0]["start"] = 1
    later_score = directory / "fractional-origin.ostf"
    later_bytes = json.dumps(core).encode("utf-8")
    later_score.write_bytes(later_bytes)
    later_dry = directory / "later-dry.wav"
    later_filtered = directory / "later-filtered.wav"
    later_plan = directory / "later-cutoffs.json"
    later_changes = [{"sourceTick": 1, "cutoffHz": 8000}, {"sourceTick": 4, "cutoffHz": 200},
                     {"sourceTick": 13, "cutoffHz": 9000}]
    later_plan.write_text(json.dumps({"cutoffHz": initial, "changes": later_changes}), encoding="utf-8")
    later_command = [*command[:3], later_score]
    later_options = ["--source-ticks", "1", "1922", "--part", "lead"]
    subprocess.run([*later_command, later_dry, *later_options], check=True, capture_output=True, timeout=45)
    rebased = json.loads(subprocess.check_output([
        *later_command, later_filtered, *later_options, "--low-pass-plan", later_plan,
    ], timeout=45))
    local_frames = [0, 2, 8]
    assert rebased["lowPassPlan"] == {"cutoffHz": initial, "changes": [
        row | {"frame": frame} for row, frame in zip(later_changes, local_frames, strict=True)
    ]}
    assert rebased["excerpt"]["scoreClock"]["boundaries"] == [
        {"sourceTick": 1, "frameNumerator": "0", "frameDenominator": "1", "sampleFrame": 0},
        {"sourceTick": 1922, "frameNumerator": "9605", "frameDenominator": "8", "sampleFrame": 1201},
    ]
    reference_changes = [{"frame": frame, "cutoffHz": row["cutoffHz"]}
                         for row, frame in zip(later_changes, local_frames, strict=True)]
    rounded_first = [row | {"frame": frame} for row, frame in zip(reference_changes, (0, 1, 7), strict=True)]
    published = later_filtered.read_bytes()
    assert published == render_frame_reference(later_dry, "rebased-reference", reference_changes)
    assert published != render_frame_reference(later_dry, "rounded-before-rebasing", rounded_first)
    assert score.read_bytes() == score_bytes and later_score.read_bytes() == later_bytes
    print("Fractional excerpt origin 5/8: exact rebasing produced frames 0, 2 and 8 and different PCM from rounding first.")


def check(library, directory, inspector=None):
    score = directory / "composed.ostf"
    program = directory / "second-bar.json"
    output = directory / "second-bar.wav"
    direct = directory / "direct.wav"
    composition = subprocess.check_output([
        sys.executable, HERE / "compose-offline.py", HERE / "composition-four-bars-six-eight.ostf",
    ], timeout=30)
    core = json.loads(composition)
    core["timeline"]["barOrigin"] = 12
    core["timeline"]["tempoChanges"].append({"at": 1800, "bpm": 90})
    for track in core["tracks"]:
        for clip in track["clips"]:
            for note in clip["notes"]:
                note["velocity"] = 64
    original = json.dumps(core).encode()
    score.write_bytes(original)

    def mcp_command(destination, *flags, source=None):
        destination_argument = [destination] if destination is not None else []
        return [sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, source or score, *destination_argument,
                "--display-bar", "13", "--bars", "1", "--block-frames", "257", *flags]

    def render_direct(program_path, destination, *flags, sample_bits=16):
        subprocess.run([sys.executable, HERE / "preview-generated-phrase.py", score, program_path, "--start-bar", "2",
                        "--bars", "1", *flags], check=True, capture_output=True, timeout=30)
        command = [
            sys.executable, RENDERER, library, program_path, destination,
            "--block-frames", "4096", "--voice-pool", "4", "65536",
        ]
        if sample_bits == 24:
            command.extend(("--sample-bits", "24"))
        return json.loads(subprocess.check_output(command, timeout=30))

    command = mcp_command(output, "--drum-cues")
    planned = json.loads(subprocess.check_output([*command, "--describe-output"], timeout=40))
    assert not output.exists() and score.read_bytes() == original
    assert set(planned) == {"outputAudio", "excerpt"}
    profile = planned["outputAudio"]
    assert profile == {
        "container": "riff-wave", "encoding": "pcm-s16le", "waveFormatTag": 1,
        "sampleBits": 16, "sampleRateHz": 48000, "channels": 2,
    }
    observed = json.loads(subprocess.check_output(command, timeout=40))
    assert planned["excerpt"] == observed["excerpt"]
    assert observed["excerpt"] == {"startBar": 2, "displayBar": 13, "barCount": 1, "frames": 90000, "eventCount": 24,
                                  "tracks": {"lead": 2, "bass": 2, "drums": 8}}
    assert observed["artifact"] == {"name": output.name, "mediaType": "audio/wav"}
    receipt = render_direct(program, direct, "--drum-cues")
    assert observed["audioResult"] == receipt == {"sampleRateHz": 48000, "channels": 2, "outputFrames": 90000,
                                                 "eventCount": 24, "maxVoices": 4, "maxStorageBytes": 65536}
    written = output.read_bytes()
    assert written == direct.read_bytes()
    with wave.open(str(output), "rb") as audio:
        assert audio.getparams()[:4] == (2, 2, 48000, 90000)
        assert any(audio.readframes(120))
    failed = subprocess.run(command, capture_output=True, timeout=40)
    assert failed.returncode == 1 and b"output_open" in failed.stderr
    assert output.read_bytes() == written and score.read_bytes() == original

    mixed = json.loads(original)
    mixed["timeline"]["meterChanges"].append({"at": 1440, "numerator": 4, "denominator": 4})
    mixed_score = directory / "mixed-meter.ostf"
    mixed_score.write_text(json.dumps(mixed), encoding="utf-8")
    tick_program = directory / "source-ticks.json"
    tick_wav = directory / "source-ticks.wav"
    tick_flags = ("--source-ticks", "1440", "2880", "--drum-cues", "--include-score-clock")
    preview = [sys.executable, HERE / "preview-generated-phrase.py", mixed_score, tick_program]
    tick_summary = json.loads(subprocess.check_output([*preview, *tick_flags], timeout=30))
    assert tick_program.read_bytes() == program.read_bytes()
    assert (tick_summary["startTick"], tick_summary["endTick"]) == (1440, 2880)
    clock = tick_summary["scoreClock"]
    assert "ticksPerBar" not in clock
    assert [(point["sourceTick"], point["sampleFrame"]) for point in clock["boundaries"]] == [
        (1440, 0), (1800, 18000), (2880, 90000),
    ]
    tick_result = json.loads(subprocess.check_output([
        sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, mixed_score, tick_wav, *tick_flags,
    ], timeout=40))
    assert tick_result["excerpt"] == tick_summary and tick_result["audioResult"] == receipt
    assert tick_wav.read_bytes() == written
    if inspector is not None:
        check_cutoffs_across_tempo_change(library, inspector, mixed_score, tick_wav, directory)
    refused = subprocess.run([*preview, "--source-ticks", "1440", "1440"], capture_output=True, timeout=30)
    assert refused.returncode == 1 and b"half-open Source Tick interval" in refused.stderr
    assert tick_program.read_bytes() == program.read_bytes()

    expressive = directory / "velocity.wav"
    expressive_program = directory / "velocity.json"
    expressive_direct = directory / "velocity-direct.wav"
    expressive_flags = ("--drum-cues", "--note-velocity")
    expressive_result = json.loads(subprocess.check_output(mcp_command(expressive, *expressive_flags), timeout=40))
    assert expressive_result["excerpt"] == {**observed["excerpt"], "noteVelocity": True}
    expressive_receipt = render_direct(expressive_program, expressive_direct, *expressive_flags)
    assert expressive_result["audioResult"] == expressive_receipt == receipt
    expressive_bytes = expressive.read_bytes()
    assert expressive_bytes == expressive_direct.read_bytes() and expressive_bytes != written

    bass = directory / "bass.wav"
    bass_direct = directory / "bass-direct.wav"
    bass_flags = ("--part", "bass", "--note-velocity")
    bass_result = json.loads(subprocess.check_output(mcp_command(bass, *bass_flags), timeout=40))
    assert bass_result["excerpt"] == {**observed["excerpt"], "tracks": {"bass": 2}, "eventCount": 4, "noteVelocity": True}
    bass_receipt = render_direct(directory / "bass.json", bass_direct, *bass_flags)
    assert bass_result["audioResult"] == bass_receipt == {**receipt, "eventCount": 4}
    bass_bytes = bass.read_bytes()
    assert bass_bytes == bass_direct.read_bytes() and bass_bytes != expressive_bytes
    assert score.read_bytes() == original

    bass24 = directory / "bass24.wav"
    bass24_direct = directory / "bass24-direct.wav"
    bass24_result = json.loads(subprocess.check_output(
        mcp_command(bass24, *bass_flags, "--sample-bits", "24"), timeout=40,
    ))
    bass24_receipt = render_direct(directory / "bass24.json", bass24_direct, *bass_flags, sample_bits=24)
    assert bass24_result["excerpt"] == bass_result["excerpt"]
    assert bass24_result["audioResult"] == bass24_receipt == bass_receipt | {"sampleBits": 24}
    assert bass24.read_bytes() == bass24_direct.read_bytes()
    bass24_bytes = bass24.read_bytes()
    planned24 = json.loads(subprocess.check_output(
        mcp_command(bass24, *bass_flags, "--sample-bits", "24", "--describe-output"), timeout=40,
    ))
    assert planned24 == {
        "outputAudio": profile | {"encoding": "pcm-s24le", "sampleBits": 24},
        "excerpt": bass24_result["excerpt"],
    }
    tag, channels, rate, _, _, bits = struct.unpack_from("<HHIIHH", bass24_bytes, 20)
    assert (tag, channels, rate, bits) == (profile["waveFormatTag"], profile["channels"], profile["sampleRateHz"], 24)
    assert bass24.read_bytes() == bass24_bytes and score.read_bytes() == original
    if inspector is not None:
        before = set(directory.iterdir())
        plot = directory / "bass-levels.svg"
        measurement_command = mcp_command(None, *bass_flags, "--sample-bits", "24", "--measure-with", inspector,
                                          "--measure-window-frames", "24000", "--measurement-svg", plot)
        measured = json.loads(subprocess.check_output(measurement_command, timeout=40))
        plot_bytes = plot.read_bytes()
        figure = ET.fromstring(plot_bytes)
        svg = "{http://www.w3.org/2000/svg}"
        assert figure.findtext(f"{svg}title") == "PCM24 WAV peak and RMS envelope"
        native = json.loads(subprocess.check_output([
            inspector, "--inspect", bass24, "--frames-per-window", "24000",
            "--include-window-rms", "--include-window-peak-frames",
        ], timeout=30))
        assert measured == {
            "excerpt": bass24_result["excerpt"], "audioResult": bass24_receipt, "inspection": native,
            "durationSeconds": 1.875,
        }
        assert all(0 < channel["rmsLinear"] <= channel["peakLinear"] for channel in native["levels"])
        windows = measured["inspection"]["windows"]
        assert [(window["startFrame"], window["frames"]) for window in windows] == [
            (0, 24000), (24000, 24000), (48000, 24000), (72000, 18000),
        ]
        for window in windows:
            start = window["startFrame"]
            for peak, rms, frame in zip(window["peakLinear"], window["rmsLinear"], window["peakFrames"], strict=True):
                assert 0 <= rms <= peak
                assert frame is None if peak == 0 else start <= frame < start + window["frames"]
        panels = figure.findall(f"{svg}g[@data-channel]")
        assert len(panels) == len(native["levels"])
        for channel, panel in enumerate(panels):
            peaks = panel.findall(f"{svg}rect")
            rms_lines = panel.findall(f"{svg}line[@data-measure='rms']")
            assert len(peaks) == len(rms_lines) == len(windows)
            baseline = float(peaks[0].attrib["y"]) + float(peaks[0].attrib["height"])
            for peak, line, window in zip(peaks, rms_lines, windows, strict=True):
                assert int(peak.attrib["data-frames"]) == window["frames"]
                assert abs(float(peak.attrib["height"]) - window["peakLinear"][channel] * 56) < 1e-10
                assert abs(baseline - float(line.attrib["y1"]) - window["rmsLinear"][channel] * 56) < 1e-10
        for denied_command, message in (
            (measurement_command, b"File exists"),
            (mcp_command(None, "--measure-with", inspector, "--measure-window-frames", "1"), b"measurement windows"),
            (mcp_command(None, "--measure-with", inspector, "--measure-window-frames", "0"), b"must be positive"),
            (mcp_command(output, "--measure-window-frames", "24000"), b"requires --measure-with"),
            (mcp_command(None, "--measure-with", inspector, "--measurement-svg", plot), b"requires --measure-window-frames"),
        ):
            denied = subprocess.run(denied_command, capture_output=True, timeout=40)
            assert denied.returncode != 0 and not denied.stdout and message in denied.stderr, (
                message, denied.returncode, denied.stdout, denied.stderr
            )
        measured16 = json.loads(subprocess.check_output(
            mcp_command(output, "--drum-cues", "--measure-with", inspector), timeout=40,
        ))
        assert measured16["audioResult"] == receipt and measured16["durationSeconds"] == 1.875
        assert measured16["inspection"] == json.loads(subprocess.check_output([inspector, "--inspect", output], timeout=30))
        assert "artifact" not in measured16
        assert set(directory.iterdir()) == before | {plot}
        assert plot.read_bytes() == plot_bytes
        assert output.read_bytes() == written and bass24.read_bytes() == bass24_bytes and score.read_bytes() == original
        print("Temporary audition and its peak/RMS SVG matched four PCM24 windows from a saved WAV.")
        compared_score = directory / "louder.ostf"
        louder = json.loads(original)
        for track in louder["tracks"]:
            if track["id"] == "bass":
                for clip in track["clips"]:
                    for note in clip["notes"]:
                        note["velocity"] = 96
        louder["timeline"]["tempoChanges"][-1] = {"at": 2160, "bpm": 80}
        changed_score = json.dumps(louder).encode()
        compared_score.write_bytes(changed_score)
        louder_wav = directory / "louder.wav"
        compare_plot = directory / "bass-comparison.svg"
        subprocess.check_output(mcp_command(louder_wav, *bass_flags, "--sample-bits", "24", source=compared_score), timeout=40)
        saved_louder = louder_wav.read_bytes()
        before_comparison = set(directory.iterdir())
        compare_flags = (*bass_flags, "--sample-bits", "24", "--measure-with", inspector,
                         "--measure-window-frames", "24000", "--include-score-clock")
        compared = json.loads(subprocess.check_output(
            mcp_command(None, *compare_flags, "--compare-score", compared_score, "--measurement-svg", compare_plot), timeout=60,
        ))
        after = json.loads(subprocess.check_output([
            inspector, "--inspect", louder_wav, "--frames-per-window", "24000", "--include-window-rms",
            "--include-window-peak-frames",
        ], timeout=30))
        baseline_excerpt = compared["excerpt"].copy()
        changed_excerpt = compared["comparedExcerpt"].copy()
        assert baseline_excerpt.pop("scoreClock")["boundaries"] == [
            {"sourceTick": 1440, "frameNumerator": "0", "frameDenominator": "1", "sampleFrame": 0},
            {"sourceTick": 1800, "frameNumerator": "18000", "frameDenominator": "1", "sampleFrame": 18000},
            {"sourceTick": 2880, "frameNumerator": "90000", "frameDenominator": "1", "sampleFrame": 90000},
        ]
        assert changed_excerpt.pop("scoreClock")["boundaries"] == [
            {"sourceTick": 1440, "frameNumerator": "0", "frameDenominator": "1", "sampleFrame": 0},
            {"sourceTick": 2160, "frameNumerator": "36000", "frameDenominator": "1", "sampleFrame": 36000},
            {"sourceTick": 2880, "frameNumerator": "90000", "frameDenominator": "1", "sampleFrame": 90000},
        ]
        assert baseline_excerpt == changed_excerpt
        assert baseline_excerpt == measured["excerpt"]
        assert compared["inspection"] == native and "artifact" not in compared
        check_mapped_windows(compared["peakScorePositions"], native["windows"],
                             change_frame=18000, change_tick=1800, frames_per_tick=Fraction(200, 3))
        check_mapped_windows(compared["comparedPeakScorePositions"], after["windows"],
                             change_frame=36000, change_tick=2160, frames_per_tick=75)
        for difference, base_window, louder_window in zip(compared["comparison"]["windows"], native["windows"],
                                                          after["windows"], strict=True):
            assert difference["rmsDeltaLinear"] == [b - a for a, b in zip(base_window["rmsLinear"], louder_window["rmsLinear"])]
            assert difference["peakDeltaLinear"] == [b - a for a, b in zip(base_window["peakLinear"], louder_window["peakLinear"])]
            assert difference["afterPeakFrames"] == louder_window["peakFrames"]
        assert all(delta > 0 for delta in compared["comparison"]["rmsDeltaLinear"])
        before_summary = set(directory.iterdir())
        summary_command = mcp_command(None, *bass_flags, "--sample-bits", "24", "--measure-with", inspector,
                                      "--compare-score", compared_score, "--compare-summary-only")
        summary_report = json.loads(subprocess.check_output(summary_command, timeout=90))
        summary = summary_report["comparisonSummary"]
        assert summary["operation"] == "comparePeaksSummary" and summary["resultVersion"] == 1
        assert (summary["startFrame"], summary["frames"], summary["beforeSampleBits"], summary["afterSampleBits"]) == (
            0, bass24_receipt["outputFrames"], 24, 24,
        )
        assert summary_report["audioResult"] == bass24_receipt
        assert summary_report["comparedAudioResult"]["outputFrames"] == bass24_receipt["outputFrames"]
        assert "windows" not in summary and "inspection" not in summary_report and "artifact" not in summary_report
        for measure in ("peak", "rms"):
            key = f"{measure}Linear"
            assert summary[f"before{measure.title()}Linear"] == [channel[key] for channel in native["levels"]]
            assert summary[f"after{measure.title()}Linear"] == [channel[key] for channel in after["levels"]]
            assert summary[f"{measure}DeltaLinear"] == [right[key] - left[key] for left, right in
                                                        zip(native["levels"], after["levels"], strict=True)]
        assert set(directory.iterdir()) == before_summary
        conflict = subprocess.run([*summary_command, "--measure-window-frames", "24000"], capture_output=True, timeout=30)
        assert conflict.returncode == 2 and b"mutually exclusive" in conflict.stderr
        figure = ET.fromstring(compare_plot.read_bytes())
        panels = figure.findall(f"{svg}g[@data-series]")
        assert [panel.attrib["data-series"] for panel in panels] == ["before", "before", "after", "after"]
        assert all(len(panel.findall(f"{svg}line[@data-measure='rms']")) == 4 for panel in panels)
        for series, frames, ticks, marker_x in (
            ("before", (0, 18000, 90000), (1440, 1800, 2880), 172),
            ("after", (0, 36000, 90000), (1440, 2160, 2880), 272),
        ):
            markers = figure.findall(f"{svg}g[@data-markers='{series}']/{svg}line")
            assert [int(marker.attrib["data-frame"]) for marker in markers] == list(frames)
            assert float(markers[1].attrib["x1"]) == marker_x
            assert [marker.findtext(f"{svg}title") for marker in markers] == [
                f"Tick {tick:,} · frame {frame:,}" for tick, frame in zip(ticks, frames, strict=True)
            ]
            assert f"Tick {ticks[1]:,}" in {
                label.text for label in figure.findall(f"{svg}g[@data-markers='{series}']/{svg}text")
            }
        assert set(directory.iterdir()) == before_comparison | {compare_plot}
        assert louder_wav.read_bytes() == saved_louder and compared_score.read_bytes() == changed_score
        assert bass24.read_bytes() == bass24_bytes and score.read_bytes() == original
        shorter = directory / "faster.ostf"
        louder["timeline"]["tempoChanges"][-1]["bpm"] = 120
        shorter.write_text(json.dumps(louder), encoding="utf-8")
        refused = subprocess.run(mcp_command(None, *compare_flags, "--compare-score", shorter),
                                 capture_output=True, timeout=40)
        assert refused.returncode == 1 and not refused.stdout and b"matching sample rates" in refused.stderr
        print("Both Phrase auditions shared the analysis grid and the louder Score increased the measured RMS.")
    with wave.open(str(bass24), "rb") as audio:
        assert audio.getparams()[:4] == (2, 3, 48000, 90000)
        pcm = audio.readframes(120)
        values = (int.from_bytes(pcm[offset:offset + 3], "little", signed=True) for offset in range(0, len(pcm), 3))
        assert any(0 < abs(value) < 256 for value in values)
    project = directory / "composed.ostfp"
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
    archive = package_score(original, limits, "composed-audition", "Composed excerpt").original.copy_bytes()
    project.write_bytes(archive)
    project_audio = directory / "project.wav"
    project_command = mcp_command(project_audio, *bass_flags, "--sample-bits", "24", source=project)
    project_result = json.loads(subprocess.check_output(project_command, timeout=40))
    assert project_result == bass24_result | {"artifact": {"name": project_audio.name, "mediaType": "audio/wav"}}
    assert project_audio.read_bytes() == bass24.read_bytes() and project.read_bytes() == archive

    routed_project = directory / "generated-routing.ostfp"
    subprocess.run([sys.executable, HERE / "offline-phrase.py", "--existing-project", "--waltz",
                    "--output-project", routed_project], check=True, capture_output=True, timeout=30)
    routed_bytes = routed_project.read_bytes()
    reopened = open_project(routed_bytes, limits)
    source_fixture = open_project((HERE / "phrase-routing-waltz.ostfp").read_bytes(), limits)
    assert reopened.read_member("settings.txt").copy_bytes() == source_fixture.read_member("settings.txt").copy_bytes()
    routes = json.loads(reopened.read_member("production.json").copy_bytes())
    assert [(channel["trackId"], channel["outputChannelId"]) for channel in routes["channels"][:3]] == [
        ("lead", "master"), ("bass", "master"), ("drums", "master"),
    ]
    routed_score = directory / "generated-routing.ostf"
    routed_score.write_bytes(reopened.score.original.copy_bytes())
    routed_wav = directory / "generated-routing.wav"
    routed_standalone_wav = directory / "generated-routing-standalone.wav"

    def audition_routed(source, destination):
        return json.loads(subprocess.check_output([
            sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, source, destination,
            "--start-bar", "2", "--bars", "1", "--drum-cues", "--sample-bits", "24",
        ], timeout=40))

    routed_package_result = audition_routed(routed_project, routed_wav)
    routed_score_result = audition_routed(routed_score, routed_standalone_wav)
    assert routed_package_result["excerpt"] == routed_score_result["excerpt"]
    assert routed_package_result["audioResult"] == routed_score_result["audioResult"]
    assert routed_wav.read_bytes() == routed_standalone_wav.read_bytes()
    assert routed_project.read_bytes() == routed_bytes

    invalid = directory / "invalid.wav"
    failed = subprocess.run([sys.executable, HERE / "render-phrase-excerpt-mcp.py", library, score, invalid,
                             "--start-bar", "5", "--bars", "1"], capture_output=True, timeout=30)
    assert failed.returncode == 1 and b"Expected notes" in failed.stderr and not invalid.exists()

    short = directory / "short.wav"
    short_direct = directory / "short-direct.wav"
    short_program = directory / "short.json"
    second_bar_bass = next(track for track in core["tracks"] if track["id"] == "bass")["clips"][1]
    second_bar_bass["notes"][0]["duration"] = 4
    score = directory / "short.ostf"
    score.write_text(json.dumps(core), encoding="utf-8")
    short_result = json.loads(subprocess.check_output(mcp_command(short, *bass_flags), timeout=40))
    assert short_result["excerpt"] == {**bass_result["excerpt"], "attackFrames": 100, "releaseFrames": 100}
    short_receipt = render_direct(short_program, short_direct, *bass_flags)
    assert short_result["audioResult"] == short_receipt == bass_receipt
    short_payload = json.loads(short_program.read_bytes())
    assert (short_payload["attackFrames"], short_payload["releaseFrames"]) == (100, 100)
    short_bytes = short.read_bytes()
    assert short_bytes == short_direct.read_bytes() and short_bytes != bass_bytes
    with wave.open(str(short), "rb") as audio:
        assert any(audio.readframes(200)) and not any(audio.readframes(257))

    mapped = json.loads(original)
    track_ids = {"lead": "voice", "bass": "upright", "drums": "percussion"}
    slot_ids = {"bd": "room-kick", "sd": "room-snare", "hh": "room-hat"}
    mapped["song"]["primaryMelodyTrackId"] = "voice"
    for track in mapped["tracks"]:
        track["id"] = track_ids[track["id"]]
        for clip in track["clips"]:
            for note in clip["notes"]:
                if "soundSlotId" in note:
                    note["soundSlotId"] = slot_ids[note["soundSlotId"]]
    for slot in mapped["soundSlots"]:
        slot["id"] = slot_ids[slot["id"]]
    for kit in mapped["drumKits"]:
        kit["soundSlotIds"] = [slot_ids[slot] for slot in kit["soundSlotIds"]]
    score = directory / "mapped.ostf"
    score.write_text(json.dumps(mapped), encoding="utf-8")
    routed_flags = ("--drum-cues", "--lead-track", "voice", "--bass-track", "upright", "--drum-track", "percussion",
                    "--kick-slot", "room-kick", "--snare-slot", "room-snare", "--hat-slot", "room-hat")
    mapped_audio = directory / "mapped.wav"
    mapped_direct = directory / "mapped-direct.wav"
    routed = json.loads(subprocess.check_output(mcp_command(mapped_audio, *routed_flags), timeout=40))
    assert routed["excerpt"] == {**observed["excerpt"], "tracks": {"voice": 2, "upright": 2, "percussion": 8}}
    assert routed["audioResult"] == render_direct(directory / "mapped.json", mapped_direct, *routed_flags) == receipt
    assert mapped_audio.read_bytes() == mapped_direct.read_bytes() == written
    print(f"Phrase excerpt: local MCP and CLI matched all 90000 PCM16 stereo frames; SHA-256 {sha256(written).hexdigest()}.")
    print(f"With note velocity: both paths matched the changed WAV; SHA-256 {sha256(expressive_bytes).hexdigest()}.")
    print(f"Bass only: both paths matched the isolated WAV; SHA-256 {sha256(bass_bytes).hexdigest()}.")
    print(f"Bass PCM24: both paths matched the isolated WAV; SHA-256 {sha256(bass24.read_bytes()).hexdigest()}.")
    print("The same PCM24 excerpt reopened from an OSTFP Score and matched the standalone WAV.")
    print("Generated OSTFP with production routing and an attachment matched its extracted Score audition.")
    print(f"Short bass note: both paths matched within the original frames; SHA-256 {sha256(short_bytes).hexdigest()}.")
    print("Custom Track and Sound Slot IDs: both paths reproduced the original WAV.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("inspector", type=Path, nargs="?")
    parser.add_argument("--legacy-cutoff-only", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Verification requires Python assertions.")
    if args.legacy_cutoff_only and args.inspector is not None:
        parser.error("--legacy-cutoff-only does not use a WAV inspector.")
    library = args.library.resolve(strict=True)
    with TemporaryDirectory(prefix="ostf-phrase-mcp-test-") as temporary:
        directory = Path(temporary)
        if args.legacy_cutoff_only:
            check_legacy_cutoff_refusal(library, directory)
        else:
            check_legacy_output_discovery()
            check_fractional_peak_positions()
            check_shared_render_connection(directory)
            check_meter_plot_markers(directory)
            with TemporaryDirectory(dir=directory) as race_directory:
                check_concurrent_score_audition_export(library, Path(race_directory))
            with TemporaryDirectory(dir=directory) as rounding_directory:
                check_cutoff_frame_rounding(library, Path(rounding_directory))
            inspector = args.inspector.resolve(strict=True) if args.inspector is not None else None
            check(library, directory, inspector)
            check_composed_routing_audition(library, directory)
            check_mixed_meter_composition_audition(library, directory, inspector)
