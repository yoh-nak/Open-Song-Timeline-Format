# SPDX-License-Identifier: MIT
"""Preview a selected OSTFP sidechain as aligned DAWproject audio inputs."""

from argparse import ArgumentParser
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import struct
import sys
from xml.etree.ElementTree import Element, SubElement, tostring
from zipfile import ZipFile, ZipInfo

from ostf_sdk import (
    SDK_VERSION, OstfpNativeSidechainPort, SdkError, inspect_edition_ostfp,
    inspect_ostfp_host_inventory, render_portable_dsp_serial,
)
from native_dsp_preflight import canonical_graph, first_difference, reference_graph
from ostfp_handoff_preview import write_new_handoff_file
from preset_map_inputs import unique_object

sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
from check_clap_sidechain_evidence import identity
from check_sidechain_callback_clock import bounded_file
from check_sidechain_daw_wave import TOLERANCE, float_wave
from receive_ostfp_sidechain import LIMITS, REFERENCE_PLUGIN, prepare


FORMAT = "OSTF-SidechainDawprojectHandoff-1"
TRACKS = (("program", "Program"), ("detector", "Detector"))


def verify_portable_graph(source, graph_id, state, port, clock, program, detector, *, external_assets=None):
    if port.format != "clap" or port.plugin_id != REFERENCE_PLUGIN or len(program) != 2 * len(detector):
        raise SdkError("HANDOFF.GRAPH_UNSUPPORTED_DEVICE", "The graph comparison requires the stereo CLAP reference compressor.",
                       pointer="/port")
    project = inspect_edition_ostfp(source, LIMITS, external_assets=external_assets)
    inventory = inspect_ostfp_host_inventory(project)
    member = next((row for row in inventory["documents"] if row["role"] == "dsp"), None)
    if member is None:
        raise SdkError("HANDOFF.GRAPH_UNAVAILABLE", "No bound Portable DSP document is available.", pointer="/graphId")
    document = json.loads(project.read_member(member["path"]).copy_bytes())
    selected = [(index, graph) for index, graph in enumerate(document["graphs"]) if graph["id"] == graph_id]
    if len(selected) != 1:
        raise SdkError("HANDOFF.GRAPH_UNAVAILABLE", "The selected graph is absent or ambiguous.", pointer="/graphId")
    (index, graph), = selected
    pointer = f"/graphs/{index}"
    rate, frames = clock["sampleRateHz"], clock["frames"]
    direct = import_module("replay-direct-sidechain-auditions")
    preset = direct.clap_processor(state.data, rate)
    expected = reference_graph("mono-sidechain-compressor", rate, 2)
    expected["nodes"][0].update(thresholdDb=preset["thresholdDbFs"], ratio=preset["ratio"],
                                attackFrames=preset["attackFrames"], releaseFrames=preset["releaseFrames"])
    # Either direct mono or an explicit unity duplication feeds the linked peak detector.
    if len(graph["nodes"]) == 1:
        expected["nodes"].pop()
        del expected["connections"][0]
        expected["connections"][0]["from"] = {"kind": "input", "id": "sidechain"}
    source_indices = {}
    difference = first_difference(canonical_graph(graph, source_indices=source_indices), canonical_graph(expected))
    if difference is not None:
        field, *parts = difference
        if field in source_indices and parts:
            parts[0] = source_indices[field][parts[0]]
        location = pointer + "".join("/" + str(part).replace("~", "~0").replace("/", "~1")
                                     for part in (field, *parts))
        raise SdkError("HANDOFF.GRAPH_STATE_MISMATCH", "The saved graph differs from the selected device configuration.",
                       pointer=location)
    key_id, = (row["id"] for row in graph["inputs"] if row["binding"] == "sidechain")
    options = {"sampleRateHz": rate, "channels": 2, "includeTail": False, "maxFrames": frames,
               "maxNodeSamples": frames * 2 * (len(graph["nodes"]) + 1), "maxDelaySamples": 0}
    program = struct.unpack(f"<{len(program)}f", struct.pack(f"<{len(program)}f", *program))
    detector = struct.unpack(f"<{frames}f", struct.pack(f"<{frames}f", *detector))
    common = struct.pack(f"<{len(program)}d", *program)

    def render(key):
        result = render_portable_dsp_serial(project, graph_id, common, {**options,
            "sidechain": {"portId": key_id, "inputF64le": struct.pack(f"<{frames}d", *key)}})
        if result["status"] != "complete" or result["completedFrames"] != frames:
            raise SdkError("HANDOFF.GRAPH_RENDER_FAILED", "The saved graph did not render the selected extent.",
                           pointer=pointer)
        return struct.pack(f"<{frames * 2}f", *(value for value, in struct.iter_unpack("<d", result["output"].copy_bytes())))

    active = render(detector)
    detached = render([0.0] * frames)
    expected_active = struct.pack(f"<{len(program)}f", *direct.clap_reference(state.data, program, detector, clock))
    expected_detached = struct.pack(f"<{len(program)}f", *program)
    maximum = max(abs(value - reference) for rendered, baseline in ((active, expected_active), (detached, expected_detached))
                  for (value,), (reference,) in zip(struct.iter_unpack("<f", rendered), struct.iter_unpack("<f", baseline), strict=True))
    if maximum > TOLERANCE:
        raise SdkError("HANDOFF.GRAPH_PCM_MISMATCH", "The saved graph output differs from the selected device reference.",
                       pointer=pointer)
    receipt = {"graphId": graph_id, "memberPath": member["path"], "documentSha256": member["sha256"],
               "activePcmF32le": identity(active), "detectorSilentPcmF32le": identity(detached),
               "maxAbsoluteError": maximum, "absoluteTolerance": TOLERANCE}
    return receipt, (detached, active)


def describe(source, route_id, port, channels, rate, frames, *, graph_id=None):
    received, state, dry, key = prepare(source, route_id, port, channels, rate, frames)
    media = {}
    for role, samples, width in (("program", dry, channels), ("detector", key, 1)):
        raw = struct.pack(f"<{len(samples)}f", *samples)
        media[f"audio/{role}.wav"] = float_wave(raw, width, rate)
    report = {
        "format": FORMAT, "sdkVersion": SDK_VERSION, "status": "previewed",
        "archive": received["archive"], "clock": received["clock"], "port": received["port"],
        "connection": received["connection"], "nativeState": received["nativeState"],
        "program": received["program"], "detector": received["detector"],
        "tracks": [{"id": role, "name": name, "audioChannels": channels if role == "program" else 1,
                    "muted": role == "detector", "wavePath": f"audio/{role}.wav",
                    "wave": identity(media[f"audio/{role}.wav"])} for role, name in TRACKS],
        "findings": [
            {"code": "HANDOFF.ROUTE_REQUIRES_HOST", "subjectId": route_id, "pointer": "/sidechainConnections",
             "detail": "The detector is muted on import. To activate it, route it only to the selected auxiliary input."},
            {"code": "HANDOFF.DEVICE_STATE_RETAINED_IN_SOURCE", "subjectId": port.device_id, "pointer": "/devices",
             "detail": "Install the matching device and restore its state from the original OSTFP."},
            {"code": "HANDOFF.MEDIA_RENDERED_TO_FRAMES", "subjectId": route_id, "pointer": "/audioRegions",
             "detail": "The two selected inputs use seconds at the requested frame rate. The detector gain is already applied."},
            {"code": "HANDOFF.OUTSIDE_SELECTION_RETAINED_IN_SOURCE", "subjectId": route_id, "pointer": "/",
             "detail": "The Score, other devices and routes, master processing and remaining time range stay in the original OSTFP."},
        ],
    }
    if graph_id is not None:
        report["portableGraph"], _ = verify_portable_graph(source, graph_id, state, port, report["clock"], dry, key)
    return report, media


def write_bundle(review, media):
    frames, rate = review["clock"]["frames"], review["clock"]["sampleRateHz"]
    seconds = frames / rate
    if round(seconds * rate) != frames:
        raise ValueError("The DAWproject clock would round the selected frame extent.")
    duration = str(seconds)
    root = Element("Project", version="1.0")
    SubElement(root, "Application", name="OSTF SDK sidechain handoff", version=SDK_VERSION)
    structure = SubElement(root, "Structure")
    lanes = SubElement(SubElement(root, "Arrangement"), "Lanes", timeUnit="seconds")
    for track in review["tracks"]:
        track_id, width = track["id"], str(track["audioChannels"])
        entry = SubElement(structure, "Track", id=track_id, name=track["name"], contentType="audio", loaded="true")
        channel = SubElement(entry, "Channel", id=f"{track_id}-channel", role="regular",
                             destination="master-channel", audioChannels=width)
        SubElement(channel, "Mute", value=str(track["muted"]).lower())
        SubElement(channel, "Volume", unit="linear", value="1.0")
        lane = SubElement(lanes, "Lanes", track=track_id, timeUnit="seconds")
        clips = SubElement(lane, "Clips", timeUnit="seconds")
        clip = SubElement(clips, "Clip", time="0", duration=duration, contentTimeUnit="seconds",
                          playStart="0", playStop=duration)
        audio = SubElement(clip, "Audio", channels=width, sampleRate=str(rate), duration=duration, timeUnit="seconds")
        SubElement(audio, "File", path=track["wavePath"], external="false")
    master_track = SubElement(structure, "Track", id="master-track", name="Master", contentType="audio")
    master = SubElement(master_track, "Channel", id="master-channel", role="master", audioChannels="2")
    SubElement(master, "Volume", unit="linear", value="1.0")
    metadata = Element("MetaData")
    SubElement(metadata, "Title").text = "OSTF sidechain input handoff"
    SubElement(metadata, "Comment").text = "The detector is muted. Keep the source OSTFP and reviewed handoff report."
    output = BytesIO()
    with ZipFile(output, "w") as bundle:
        for name, data in (("project.xml", tostring(root, encoding="utf-8", xml_declaration=True)),
                           ("metadata.xml", tostring(metadata, encoding="utf-8", xml_declaration=True)), *media.items()):
            bundle.writestr(ZipInfo(name), data)
    return output.getvalue()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("route")
    parser.add_argument("device")
    parser.add_argument("format", choices=("clap", "vst3", "au"))
    parser.add_argument("plugin")
    parser.add_argument("port")
    parser.add_argument("--frames", type=int, required=True)
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--program-channels", type=int, default=2)
    parser.add_argument("--dsp-graph", help="Also verify the named saved graph against the CLAP reference device")
    parser.add_argument("--accept", type=Path, help="Exact preview JSON")
    parser.add_argument("--output", type=Path, help="New DAWproject ZIP")
    args = parser.parse_args()
    if (args.accept is None) != (args.output is None):
        parser.error("Supply --accept and --output together.")
    port = OstfpNativeSidechainPort(args.device, args.format, args.plugin, args.port, 1)
    try:
        source = bounded_file(args.archive, LIMITS.max_archive_bytes)
        review, files = describe(source, args.route, port, args.program_channels, args.rate, args.frames,
                                 graph_id=args.dsp_graph)
        if args.accept is not None:
            accepted = json.loads(bounded_file(args.accept, 65536), object_pairs_hook=unique_object)
            if accepted != review:
                raise SdkError("HANDOFF.STALE_PREVIEW", "The accepted handoff preview differs from this archive or selection.",
                               pointer="/accept")
            bundle = write_bundle(review, files)
            write_new_handoff_file(args.output, bundle)
            review = {**review, "status": "exported", "dawproject": identity(bundle)}
    except SdkError as error:
        review = {"format": FORMAT, "status": "refused", "routeId": args.route, "deviceId": args.device,
                  "diagnostic": {"code": error.diagnostic.code, "message": error.diagnostic.message,
                                 "pointer": error.pointer}}
    except (OSError, ValueError, KeyError) as error:
        review = {"format": FORMAT, "status": "refused", "routeId": args.route, "deviceId": args.device,
                  "diagnostic": {"code": "HANDOFF.INVALID_INPUT", "message": str(error), "pointer": None}}
    print(json.dumps(review, indent=2, allow_nan=False))
    return 2 if review["status"] == "refused" else 0


if __name__ == "__main__":
    raise SystemExit(main())
