# SPDX-License-Identifier: MIT
"""Verify and retain matching CLAP sidechain playback from two DAWs."""

from argparse import ArgumentParser
from array import array
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import re
from shutil import copyfile
from struct import iter_unpack, pack
from subprocess import SubprocessError
import sys
from tempfile import TemporaryDirectory

CHECK = import_module("check-clap-sidechain-marked-wasapi")
MODULE = "portable_dsp_sidechain_clap.clap"
ROLES = ("first", "peer")
FILES = ("first.project", "host-observation.json", "program.wav", "detector.wav", "expected-left.wav",
         "process.json", "process.f32le", "endpoint.f32le")
MEMBERS = (MODULE, *(f"{role}/{name}" for role in ROLES for name in FILES))
retained = CHECK.MARKED.BASE.TRACE["PROBE"]["retained"]


def member_names(directory, callbacks):
    if not callbacks:
        return MEMBERS
    names = list(MEMBERS)
    for role in ROLES:
        trace_name = f"{role}/trace/callback.json"
        trace = json.loads(CHECK.PACKETS.read_bounded(retained(directory, trace_name), 2 * 1024 * 1024))
        pcm_name = trace["callbackPcm"]["file"]
        if not re.fullmatch(r"sidechain-[0-9]+\.f32", pcm_name):
            raise ValueError("Expected a named sidechain callback PCM file.")
        names.extend((trace_name, f"{role}/trace/{pcm_name}"))
    return names


def replay(directory, *, callbacks=False):
    members = {name: retained(directory, name) for name in member_names(directory, callbacks)}
    if callbacks:
        verifier = import_module("check-clap-sidechain-device-callback")
        records = {role: verifier.verify(directory / role, members[MODULE], members[f"{role}/first.project"],
                                         members[f"{role}/trace/callback.json"]) for role in ROLES}
        for report in records.values():
            totals = report["resources"]["totals"]
            if report["callsExceedingBlockDuration"] or totals["allocations"] or totals["frees"]:
                raise ValueError("The measured processor window exceeds its block duration or uses the observed heap.")
        hosts = {role: record["digitalCapture"] for role, record in records.items()}
    else:
        inputs, expected = CHECK.fixture()
        hosts = {role: CHECK.verify(directory / role, members[MODULE], members[f"{role}/first.project"], inputs, expected)
                 for role in ROLES}
    for report in hosts.values():
        host = report["host"]
        if (type(host["byteLength"]) is not int or host["byteLength"] <= 0
                or not re.fullmatch(r"[a-f0-9]{64}", host["sha256"])):
            raise ValueError("Invalid observed DAW identity.")
        if (not report["process"]["conforms"] or not report["endpoint"]["conforms"]
                or not report["process"]["comparison"]["referencePcmByteEqual"]):
            raise ValueError("Expected exact process PCM and a matching endpoint at its observed level.")
    first, peer = (hosts[role] for role in ROLES)
    if first["host"] == peer["host"] or first["processId"] == peer["processId"]:
        raise ValueError("Expected distinct DAW builds and process identities.")
    if callbacks:
        return {"format": "OSTF-ClapSidechainDeviceCallbackHostsReplay-1",
                "scope": "retained-processor-windows-and-digital-loopback", "hosts": records}
    return {"format": "OSTF-ClapSidechainMarkedWasapiHostsReplay-1", "scope": "retained-digital-observations",
            "hosts": hosts}


def callback_partition(record):
    """Clip measured callback boundaries to the project fixture window."""
    start, end = record["window"]
    cursor = start
    sizes = []
    for position, frames, *_ in record["qpc"]["windows"]:
        left, right = max(position, start), min(position + frames, end)
        if left >= right:
            continue
        if left != cursor:
            raise ValueError("The measured CLAP blocks do not continuously cover the fixture.")
        sizes.append(right - left)
        cursor = right
    if cursor != end:
        raise ValueError("The measured CLAP blocks end before the fixture.")
    return sizes


def compare_saved_graph(report, library):
    """Drive a saved graph and ABI processor with the measured hosts' input vector."""
    graph_cases = import_module("check-dsp-parameter-contract")
    sys.path.insert(0, str(graph_cases.NATIVE))
    from portable_dsp_compressor import Compressor
    from portable_dsp_native import ABI_VERSION

    profile = json.loads((graph_cases.HERE / "dsp-parameter-contract.json").read_bytes())
    mono, detector = CHECK.MARKED.position_inputs()
    program = [value for sample in mono for value in (sample, 0.0)]
    settings = {"thresholdDb": CHECK.THRESHOLD_DB, "ratio": CHECK.RATIO, "releaseFrames": CHECK.RELEASE_FRAMES}
    archive, graph, samples, options = graph_cases.make_sidechain_case(
        {}, profile, {"program": program, "monoDetector": detector}, rate=CHECK.RATE, processor=settings)
    options["maxNodeSamples"] = 2 * len(program)
    _, expected_left = CHECK.fixture()
    expected = [value for (left,) in iter_unpack("<f", expected_left) for value in (left, 0.0)]
    expected_pcm = pack(f"<{len(expected)}f", *expected)
    expected_hash = sha256(expected_left).hexdigest()
    if any(host["digitalCapture"]["referencePcmSha256"] != expected_hash for host in report["hosts"].values()):
        raise ValueError("The captured callback reports refer to a different expected waveform.")

    def compare(samples, label):
        if len(samples) != len(expected) or not all(isfinite(value) for value in samples):
            raise ValueError(f"{label} produced incomplete or non-finite PCM.")
        error = max(abs(actual - want) for actual, want in zip(samples, expected, strict=True))
        if error > CHECK.TOLERANCE:
            raise ValueError(f"{label} differs from the captured CLAP reference by {error}.")
        pcm = pack(f"<{len(samples)}f", *samples)
        return {"maxAbsoluteError": error, "float32ByteEqual": pcm == expected_pcm,
                "float32Sha256": sha256(pcm).hexdigest()}

    python = graph_cases.render(archive, graph, samples, options)
    with TemporaryDirectory(prefix="ostf-clap-saved-graph-") as temporary:
        root = Path(temporary)
        (root / "sidechain.ostfp").write_bytes(archive)
        javascript, = graph_cases.render_javascript(
            root, [{"path": "sidechain.ostfp", "graph": graph, "samples": samples, "options": options}],
            expected_sdk_version=graph_cases.SDK_VERSION)
    offline = {}
    for name, result in (("python", python), ("javascript", javascript)):
        if result["status"] != "complete":
            raise ValueError(f"{name} did not finish the saved sidechain graph: {result}.")
        offline[name] = compare(result["pcm"], name)

    partitions = {role: callback_partition(host) for role, host in report["hosts"].items()}
    native = {}
    with Compressor(library, sample_rate_hz=CHECK.RATE, max_block_frames=max(map(max, partitions.values())),
                    channels=2, threshold_db=CHECK.THRESHOLD_DB, ratio=CHECK.RATIO,
                    release_frames=CHECK.RELEASE_FRAMES) as compressor:
        for role, sizes in partitions.items():
            compressor.reset()
            rendered = array("f")
            offset = 0
            for size in sizes:
                end = offset + size
                block = array("f", program[2 * offset:2 * end])
                compressor.process_sidechain(block, array("f", detector[offset:end]))
                rendered.extend(block)
                offset = end
            native[role] = {**compare(rendered, f"C ABI using {role} callback boundaries"),
                            "blocks": len(sizes), "blockSizes": sorted(set(sizes))}
    if len({row["float32Sha256"] for row in native.values()}) != 1:
        raise ValueError("Native PCM changes with the measured callback partition.")
    return {"sdkVersion": graph_cases.SDK_VERSION, "abiVersion": ABI_VERSION, "sampleRateHz": CHECK.RATE,
            "frames": CHECK.FRAMES, "settings": settings, "absoluteTolerance": CHECK.TOLERANCE,
            "graphId": graph, "archiveSha256": sha256(archive).hexdigest(),
            "nativeLibrarySha256": sha256(library.read_bytes()).hexdigest(),
            "referenceStereoSha256": sha256(expected_pcm).hexdigest(), "offline": offline, "native": native}, archive


def retain(directory, destination, report, *, callbacks=False):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(prefix=".clap-marked-", dir=destination.parent) as temporary:
        staged = Path(temporary) / "evidence"
        for name in member_names(directory, callbacks):
            target = staged / name
            target.parent.mkdir(parents=True, exist_ok=True)
            copyfile(retained(directory, name), target)
        if replay(staged, callbacks=callbacks) != report:
            raise ValueError("CLAP evidence changed while retaining it.")
        staged.rename(destination)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--callbacks", action="store_true", help="Include calibrated processor observations.")
    parser.add_argument("--native", type=Path,
                        help="Also compare the saved DSP graph and C ABI using the captured callback boundaries.")
    parser.add_argument("--save-graph", type=Path,
                        help="Write the compared graph fixture to a new OSTFP file after successful replay.")
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    if args.native is not None and not args.callbacks:
        parser.error("--native requires --callbacks.")
    if args.save_graph is not None and args.native is None:
        parser.error("--save-graph requires --native.")
    try:
        if args.save_graph is not None and args.save_graph.exists():
            raise FileExistsError(f"Graph output already exists: {args.save_graph}.")
        report = replay(args.directory, callbacks=args.callbacks)
        if args.native is not None:
            comparison, archive = compare_saved_graph(report, args.native.resolve(strict=True))
        if args.retain is not None:
            retain(args.directory, args.retain, report, callbacks=args.callbacks)
        if args.native is not None:
            if args.save_graph is not None:
                with args.save_graph.open("xb") as output:
                    output.write(archive)
            report["savedGraphComparison"] = comparison
        print(json.dumps(report, indent=2))
    except (KeyError, OSError, RuntimeError, SubprocessError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay marked CLAP WASAPI evidence: {error}\n")


if __name__ == "__main__":
    main()
