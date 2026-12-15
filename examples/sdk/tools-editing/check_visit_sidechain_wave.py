# SPDX-License-Identifier: MIT
"""Verify externally rendered continuous and reset WAVs for the saved Visit fixture."""

from argparse import ArgumentParser
import json
from pathlib import Path
import struct
import sys

from check_prepared_sidechain_host import compare_exports, encode, float32, identify, validate_bundle
from check_sidechain_daw_wave import float_wave, host_artifact_identity
from ostf_sdk import OstfpLimits, inspect_edition_ostfp, render_portable_dsp_serial


FORMAT = "OSTF-VisitSidechainHostWave-1"
ARCHIVE = "silent-repeat.ostfp"
DETECTOR = "detector.f64le"
LIMITS = OstfpLimits(100_000, 16, 100_000)
RATE = 48000
FRAMES = 110
BOUNDARY = 55
GRAPH_ID = "key-comp"
DSP_PATH = "companions/dsp.json"


def build_fixture(source, detector):
    project = inspect_edition_ostfp(source, LIMITS)
    dsp = project.read_member(DSP_PATH).copy_bytes()
    graph, = (graph for graph in json.loads(dsp)["graphs"] if graph["id"] == GRAPH_ID)
    compressor, matrix = graph["nodes"]
    if (graph["sampleRateHz"], graph["channels"], graph["tailFrames"], graph["compensationFrames"]) != (RATE, 2, 0, 0):
        raise ValueError("Expected the fixed-rate stereo Visit graph without latency or tail.")
    if compressor["kind"] != "compressor" or compressor["releaseFrames"] != 8 or matrix["coefficients"] != [[1], [1]]:
        raise ValueError("Expected the eight-frame compressor release and unity detector matrix.")
    route = project.inspect_production_sidechain("room-key")
    if (route.target_device_id, route.target_port_id, route.tap_point, route.source_channel_id, route.source_channels,
        route.enabled) != (GRAPH_ID, "detector", "preFader", "room-track", 1, True):
        raise ValueError("The saved Production detector route differs from the fixture.")
    selection, = project.inspect_audio_visit("fade-plan", "fade-repeat", 512).groups
    if (selection.group_id, selection.comp_id, selection.source) != ("room-group", None, "visit"):
        raise ValueError("The archive must retain the explicit silence in the repeated Visit.")
    if len(detector) != FRAMES * 8 or any(detector[BOUNDARY * 8:]):
        raise ValueError("The detector must be mono with an explicitly silent second Visit.")
    detector_pcm = float32(detector)
    wav_detector = encode(struct.unpack(f"<{FRAMES}f", detector_pcm), "d")

    program = encode((0.25, 0.125) * FRAMES, "d")
    frame_bytes = 16
    options = {"sampleRateHz": RATE, "channels": 2, "includeTail": False, "maxFrames": FRAMES,
               "maxNodeSamples": 6 * FRAMES, "maxDelaySamples": 0}
    def render(input_pcm, key):
        result = render_portable_dsp_serial(project, GRAPH_ID, input_pcm, {
            **options, "sidechain": {"portId": "detector", "inputF64le": key},
        })
        if result["status"] != "complete" or result["completedFrames"] != len(input_pcm) // frame_bytes:
            raise ValueError("The reference renderer could not complete the interval.")
        return result["output"].copy_bytes()

    suite_wet = render(program, detector)
    wet = render(program, wav_detector)
    offset = BOUNDARY * frame_bytes
    after_reset = render(program[offset:], wav_detector[BOUNDARY * 8:])
    rounding_error = max(abs(a - b) for (a,), (b,) in zip(
        struct.iter_unpack("<d", suite_wet), struct.iter_unpack("<d", wet), strict=True))
    if rounding_error > 2 ** -23:
        raise ValueError("Float32 WAV input rounding exceeds the reference budget.")
    if after_reset != program[offset:] or wet[offset:offset + frame_bytes] == after_reset[:frame_bytes]:
        raise ValueError("The selected fixture must expose carried detector state at the repeat boundary.")
    continuous_pcm, reset_pcm = float32(wet), float32(wet[:offset] + after_reset)
    files = {
        ARCHIVE: source,
        DETECTOR: detector,
        "program.wav": float_wave(float32(program), 2, RATE),
        "detector.wav": float_wave(detector_pcm, 1, RATE),
        "reference-continuous.wav": float_wave(continuous_pcm, 2, RATE),
        "reference-reset-at-visit.wav": float_wave(reset_pcm, 2, RATE),
    }
    manifest = {
        "format": FORMAT, "startFrame": 0, "frames": FRAMES, "sampleRateHz": RATE,
        "programChannels": 2, "detectorChannels": 1, "visitBoundaryFrame": BOUNDARY,
        "graph": {"id": GRAPH_ID, "memberPath": DSP_PATH, "identity": identify(dsp),
                  "settings": compressor, "detectorMatrix": matrix["coefficients"]},
        "suiteReferenceFloat64": identify(suite_wet),
        "wavReferenceFloat64": identify(wet), "wavInputRoundingMaxOutputError": rounding_error,
        "files": {name: identify(data) for name, data in files.items()},
    }
    return manifest, files, continuous_pcm, reset_pcm


def export_fixture(source, detector, expected, destination):
    manifest, files, _, _ = build_fixture(source, detector)
    if identify(expected) != manifest["suiteReferenceFloat64"]:
        raise ValueError("The exported fixture differs from the shared acceptance suite output.")
    destination.mkdir()
    for name, data in files.items():
        (destination / name).write_bytes(data)
    (destination / "fixture.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def compare(folder, continuous, reopened, reset, host_project, host_build):
    with (folder / ARCHIVE).open("rb") as stream:
        source = stream.read(LIMITS.max_archive_bytes + 1)
    with (folder / DETECTOR).open("rb") as stream:
        detector = stream.read(FRAMES * 8 + 1)
    manifest, files, wet, reset_pcm = build_fixture(source, detector)
    fixture_identity = validate_bundle(folder, manifest, files)
    project_identity = host_artifact_identity(host_project)
    if project_identity in manifest["files"].values():
        raise ValueError("Provide a host project separate from the reference fixture.")
    return {
        "format": FORMAT, "fixture": fixture_identity, "sourceArchive": manifest["files"][ARCHIVE],
        "visitBoundaryFrame": BOUNDARY, "hostBuildDeclared": host_build, "hostProject": project_identity,
        **compare_exports(manifest, (("continuous", continuous, wet), ("reopened", reopened, wet),
                                     ("resetAtVisit", reset, reset_pcm))),
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    for name in ("folder", "continuous", "reopened", "reset", "host_project"):
        parser.add_argument(name, type=Path)
    parser.add_argument("host_build", help="Declared host, version, OS and architecture")
    result = compare(**vars(parser.parse_args()))
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["matches"] else 1)
