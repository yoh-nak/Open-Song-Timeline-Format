# SPDX-License-Identifier: MIT
"""Build a shared OSTFP detector fixture and optionally execute its reference hosts."""

from argparse import ArgumentParser
from dataclasses import asdict, replace
import json
from math import log10
from pathlib import Path
import platform
import struct
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, OstfpNativeSidechainPort, inspect_edition_ostfp, replace_ostfp_sidechain_gain

from check_au_sidechain_evidence import describe_capture, float32, read_capture_inputs, verify_capture
from check_clap_sidechain_evidence import PROCESSOR, _check_stereo_output, identity, pack_stereo
from check_clap_sidechain_parameter import open_sidechain, read_detector_frames
from check_shared_sidechain_hosts import BINDINGS as SHARED_BINDINGS, MAIN_PORTS, PORTS, PROGRAMS, ROUTES, render_vst3
from native_plugin_state_package import (
    DeviceBinding, LIMITS, PRODUCTION, ProgramInput, build_package, read_bound_states, read_region_pcm16,
)

FRAMES = 4
FORMATS = ("clap", "vst3", "au")
AU = DeviceBinding("au", "au-effect", "AU sidechain fixture")
BINDINGS = {**SHARED_BINDINGS, "au": AU}
DETECTOR_PORTS = {**PORTS, "au": "au-input.1"}
MAIN_INPUTS = {**MAIN_PORTS, "au": "au-input.0"}
HALF_GAIN_DB = 20 * log10(0.5)
CASE_NAMES = ("original", "vst3-edited", "au-edited", "restored")
PRIOR_FILES = {"project.ostfp": LIMITS.max_archive_bytes, "observation.json": 65536, "capture.f32le": FRAMES * 4}


def read_input(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"The saved {path.name} exceeds the fixture limit.")
    return data


def pcm16(samples):
    return b"".join(struct.pack("<h", int(sample * 32768)) for sample in samples)


def same_samples(left, right):
    layout = f"<{FRAMES}f"
    return struct.unpack(layout, left) == struct.unpack(layout, right)


def prepare(shared, saved_au, observed):
    original = inspect_edition_ostfp(saved_au, LIMITS)
    device = observed["device"]
    original_port = OstfpNativeSidechainPort(device["deviceId"], "au", device["pluginId"],
                                            observed["detectorPort"]["id"], 1)
    if original.inspect_production_sidechain(observed["routeId"]).gain_db != 0:
        raise ValueError("The AU reference detector must be at unity gain before preparing the shared fixture.")
    _, _, _, dry, key = read_capture_inputs(original, observed["routeId"], device["channelId"], original_port)
    existing = {binding.device_id: binding for binding in SHARED_BINDINGS.values()}
    states = read_bound_states(read_input(shared / "original.ostfp", LIMITS.max_archive_bytes), existing)
    states[AU.device_id] = read_bound_states(
        saved_au, {AU.device_id: DeviceBinding(device["channelId"], device["deviceId"])}
    )[AU.device_id]
    au_route = {**ROUTES["vst3"], "id": "au-key", "targetDeviceId": AU.device_id, "targetPortId": DETECTOR_PORTS["au"]}
    programs = {**PROGRAMS, "au": dry}
    return build_package(
        tuple(states[BINDINGS[kind].device_id] for kind in FORMATS),
        bindings=tuple(BINDINGS[kind] for kind in FORMATS), channel_widths={"clap": 2, "vst3": 1, "au": 1},
        project_id="three-format-shared-detector", title="Shared detector for CLAP, VST3 and AU",
        sidechain=ROUTES["clap"], sidechain_peers=(ROUTES["vst3"], au_route), source_pcm16=pcm16(key),
        sidechain_region={"durationTicks": 1, "sourceStartFrame": 0, "sourceFrameCount": FRAMES},
        additional_program_inputs=tuple(
            ProgramInput(f"{kind}-program", pcm16(samples), 2 if kind == "clap" else 1,
                         {"channelId": kind, "durationTicks": 1, "sourceStartFrame": 0, "sourceFrameCount": FRAMES})
            for kind, samples in (("clap", programs["clap"] * FRAMES), ("vst3", programs["vst3"] * FRAMES),
                                  ("au", programs["au"]))
        ),
    ), states


def inspect(source, states):
    package = inspect_edition_ostfp(source, LIMITS)
    bindings = {binding.device_id: binding for binding in BINDINGS.values()}
    if read_bound_states(source, bindings) != states:
        raise ValueError("The shared project changed a bound native state.")
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    result = {}
    for kind in FORMATS:
        binding = BINDINGS[kind]
        state = states[binding.device_id]
        route, = package.inspect_production_sidechains(binding.device_id)
        port = OstfpNativeSidechainPort(binding.device_id, kind, state.plugin_id, DETECTOR_PORTS[kind], 1)
        alternatives = (port, replace(port, port_id=MAIN_INPUTS[kind]), replace(port, channels=2),
                        replace(port, format="vst3" if kind == "clap" else "clap"))
        outcomes = [package.inspect_native_sidechain_binding(route.id, candidate) for candidate in alternatives]
        if (outcomes != ["matched", "port-mismatch", "width-mismatch", "device-mismatch"]
                or route.id != f"{kind}-key" or route.source_channel_id != "shared-key"
                or route.target_channel_id != kind or route.tap_point != "preFader" or route.follow_mute):
            raise ValueError(f"The {kind} route or port policy changed.")
        channels = 2 if kind == "clap" else 1
        region, = [entry for entry in production["audioRegions"] if entry["channelId"] == kind]
        dry = [sample / 32768 for sample in read_region_pcm16(package, region, channels, FRAMES)]
        key = read_detector_frames(package, production, binding, port, FRAMES)
        result[kind] = ({"port": asdict(port), "routeId": route.id, "gainDb": route.gain_db, "bindResults": outcomes,
                         "state": state.receipt(), "programFloat32": identity(struct.pack(f"<{len(dry)}f", *dry)),
                         "detectorFloat32": identity(struct.pack(f"<{FRAMES}f", *key)), "outputs": {}},
                        port, dry, key)
    return result


def capture(folder, states, vst3, clap, au_probe, scratch):
    source = (folder / "project.ostfp").read_bytes()
    rows = {}
    for kind, (row, port, dry, key) in inspect(source, states).items():
        if kind == "vst3" and vst3:
            if dry != list(PROGRAMS["vst3"]) * FRAMES:
                raise ValueError("The saved VST3 program differs from the native probe fixture.")
            pcm = render_vst3(*vst3, states[port.device_id], key, scratch)
        elif kind == "clap" and clap:
            stereo = list(zip(dry[::2], dry[1::2], strict=True))
            frames = [(left, right, sample) for (left, right), sample in zip(stereo, key, strict=True)]
            with open_sidechain([*clap, "--sidechain-parameter-session"]) as host:
                if host.detector_port(port.device_id) != port:
                    raise ValueError("The loaded CLAP detector port differs from the saved fixture.")
                host.restore_state(states[port.device_id])
                pcm = pack_stereo(host.render_blocks([frames[:2], frames[2:]]))
            _check_stereo_output(pcm, stereo, key, PROCESSOR)
        elif kind == "au":
            expected = struct.pack(f"<{FRAMES}f", *(float32(sample * 0.5 * float32(1 - min(abs(detector), 1)))
                                                for sample, detector in zip(dry, key, strict=True)))
            describe_capture(source, expected, row["routeId"], "au", port)
            (folder / "au-reference.f32le").write_bytes(expected)
            row["outputs"]["reference"] = identity(expected)
            if au_probe:
                from au_sidechain_reference_adapter import reopen
                output = folder / "au-native.f32le"
                reopen(au_probe, folder / "project.ostfp", output, folder / "au-native.json", "au", AU.device_id)
                pcm = output.read_bytes()
                if not same_samples(pcm, expected):
                    raise ValueError("The native AU output differs from its reference.")
            else:
                pcm = None
        else:
            pcm = None
        if pcm is not None:
            (folder / f"{kind}-native.f32le").write_bytes(pcm)
            row["outputs"]["native"] = identity(pcm)
        rows[kind] = row
    if (folder / "project.ostfp").read_bytes() != source:
        raise ValueError("A host changed the source OSTFP while reading it.")
    return {"archive": identity(source), "devices": rows}


def author_cases(source):
    original = inspect_edition_ostfp(source, LIMITS)
    cases = {"original": source}
    for kind in ("vst3", "au"):
        cases[f"{kind}-edited"] = replace_ostfp_sidechain_gain(
            source, original.original.identify(), LIMITS, f"{kind}-key", BINDINGS[kind].device_id, HALF_GAIN_DB
        ).copy_bytes()
    cases["restored"] = source
    return cases


def reopen_cases(directory):
    report = json.loads(read_input(directory / "report.json", 65536))
    if report["format"] != "OSTF-Three-Format-Sidechain-1" or report["sdkVersion"] != SDK_VERSION:
        raise ValueError("The saved fixture format or SDK version differs from the receiver.")
    cases = {name: read_input(directory / name / "project.ostfp", LIMITS.max_archive_bytes) for name in CASE_NAMES}
    if any(identity(value) != report["cases"][name]["archive"] for name, value in cases.items()):
        raise ValueError("A saved archive differs from its capture identity.")
    if cases["restored"] != cases["original"]:
        raise ValueError("The saved restoration differs from the original.")
    states = read_bound_states(cases["original"], {binding.device_id: binding for binding in BINDINGS.values()})
    # Check every archive before any of the native hosts start.
    for name, source in cases.items():
        expected = name.removesuffix("-edited") if name.endswith("-edited") else None
        rows = inspect(source, states)
        if any(row["gainDb"] != (HALF_GAIN_DB if kind == expected else 0)
               for kind, (row, _, _, _) in rows.items()):
            raise ValueError("A saved case has an unexpected detector gain.")
    return cases, states


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("shared", type=Path, help="CLAP/VST3 capture directory or combined capture with --reopen")
    parser.add_argument("au_reference", type=Path, nargs="?", help="AU reference capture directory when authoring")
    parser.add_argument("output", type=Path)
    parser.add_argument("--reopen", action="store_true", help="Use the four existing project archives byte for byte")
    parser.add_argument("--vst3", nargs=2, type=Path, metavar=("HOST", "MODULE"))
    parser.add_argument("--clap", nargs=2, type=Path, metavar=("HOST", "MODULE"))
    parser.add_argument("--au-probe", type=Path)
    args = parser.parse_args()
    if args.reopen == (args.au_reference is not None):
        parser.error("Supply an AU reference directory when authoring, or --reopen with an existing combined capture.")
    prior = {
        name: read_input(args.shared / f"au-prior-{name}" if args.reopen else args.au_reference / name, limit)
        for name, limit in PRIOR_FILES.items()
    }
    recorded = prior["capture.f32le"]
    observed = verify_capture(prior["project.ostfp"], recorded, json.loads(prior["observation.json"]))
    if args.reopen:
        cases, states = reopen_cases(args.shared)
    else:
        source, states = prepare(args.shared, prior["project.ostfp"], observed)
        cases = author_cases(source)
    args.output.mkdir()
    with TemporaryDirectory() as temporary:
        reference = Path(temporary)
        report = {"format": "OSTF-Three-Format-Sidechain-1", "sdkVersion": SDK_VERSION,
                  "sampleRateHz": 48000, "frames": FRAMES, "cases": {}}
        for phase, archive in cases.items():
            folder = args.output / phase
            folder.mkdir()
            (folder / "project.ostfp").write_bytes(archive)
            report["cases"][phase] = capture(folder, states, args.vst3, args.clap, args.au_probe, reference)
    expected = (args.output / "original" / "au-reference.f32le").read_bytes()
    if not same_samples(recorded, expected):
        raise ValueError("The original AU reference changed even though the saved inputs are identical.")
    report["priorAuCapture"] = identity(recorded)
    for filename, data in prior.items():
        (args.output / f"au-prior-{filename}").write_bytes(data)
    report["environment"] = {"os": platform.system(), "osRelease": platform.release(), "architecture": platform.machine()}
    report["native"] = {
        kind: {role: identity(path.read_bytes()) for role, path in zip(("host", "module"), binaries)}
        for kind, binaries in (("clap", args.clap), ("vst3", args.vst3),
                               ("au", (args.au_probe,) if args.au_probe else None))
        if binaries
    }
    (args.output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
