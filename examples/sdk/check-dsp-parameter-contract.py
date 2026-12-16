# SPDX-License-Identifier: MIT
"""Exercise static Portable DSP parameter boundaries in the SDKs and native ABI."""

from argparse import ArgumentParser
from array import array
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
import platform
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile, ZipInfo

from ostf_sdk import SDK_VERSION, OstfpLimits, SdkError, inspect_ostfp, render_portable_dsp_serial


HERE = Path(__file__).resolve().parent
NATIVE = HERE.parents[1] / "sdk/portable-dsp/examples/c-api"
LIMITS = OstfpLimits(max_archive_bytes=1_000_000, max_expanded_bytes=1_000_000, max_members=25)
SAMPLES = [1.0, -.5, .25, -1.0, 0.0, .125]
COEFFICIENTS = ("b0", "b1", "b2", "a1", "a2")


def fixture_graph(name, profile):
    with ZipFile(HERE / name) as source:
        members = {member: source.read(member) for member in source.namelist()}
    manifest = json.loads(members["manifest.json"])
    entry, = (row for row in manifest["documents"] if row["role"] == "dsp")
    dsp = json.loads(members[entry["path"]])
    if (dsp["profile"], dsp["profileVersion"]) != (profile["profile"], profile["profileVersion"]):
        raise ValueError("The fixtures use a different Portable DSP profile.")
    graph, = dsp["graphs"]
    # Reproduce a saved index that differs from the index in a filtered list.
    other = deepcopy(graph)
    other["id"] = "untouched-reference"
    dsp["graphs"].insert(0, other)
    return members, manifest, entry, dsp, graph


def encode_project(members, manifest, entry, dsp):
    members[entry["path"]] = json.dumps(dsp).encode("utf-8")
    entry["sha256"] = sha256(members[entry["path"]]).hexdigest()
    members["manifest.json"] = json.dumps(manifest).encode("utf-8")
    output = BytesIO()
    with ZipFile(output, "w", compression=ZIP_STORED) as destination:
        for member, data in members.items():
            entry = ZipInfo(member)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            destination.writestr(entry, data)
    return output.getvalue()


def make_case(kind, parameter, test, profile):
    name = "serial-biquad.ostfp" if kind == "biquad" else "serial-delay.ostfp"
    members, manifest, entry, dsp, graph = fixture_graph(name, profile)
    node, = (row for row in graph["nodes"] if row["kind"] == kind)
    if "value" in test:
        node[parameter] = test["value"]
    else:
        del node[parameter]
    channels = graph["channels"]
    samples = SAMPLES if channels == 2 else SAMPLES[::2]
    options = {"sampleRateHz": graph["sampleRateHz"], "channels": channels, "includeTail": False,
               "maxFrames": len(samples) // channels, "maxNodeSamples": 64, "maxDelaySamples": 8}
    return encode_project(members, manifest, entry, dsp), graph["id"], node, samples, options


def make_sidechain_case(test, profile, stimulus, *, rate=None, processor=None):
    members, manifest, entry, dsp, graph = fixture_graph("serial-compressor.ostfp", profile)
    if rate is not None:
        graph["sampleRateHz"] = rate
    if processor is not None:
        node, = (node for node in graph["nodes"] if node["kind"] == "compressor")
        node.update(processor)
    graph["inputs"].append({"id": "key", "binding": "sidechain", "channels": 1, "required": True})
    if test.get("matrix"):
        graph["nodes"].append({"id": "copy-key", "kind": "matrix", "channels": 2,
                               "inputChannels": 1, "coefficients": [[1], [1]]})
        graph["connections"].append({"from": {"kind": "input", "id": "key"},
                                     "to": {"kind": "node", "id": "copy-key", "port": "in"}})
        source = {"kind": "node", "id": "copy-key"}
    else:
        source = {"kind": "input", "id": "key"}
    graph["connections"].append({"from": source, "to": {"kind": "node", "id": "shape", "port": "detector"}})
    if "path" in test:
        container = graph
        *parents, leaf = (token.replace("~1", "/").replace("~0", "~")
                          for token in test["path"][1:].split("/"))
        for component in parents:
            container = container[int(component) if isinstance(container, list) else component]
        key = int(leaf) if isinstance(container, list) else leaf
        if "value" in test:
            container[key] = test["value"]
        else:
            del container[key]
    options = {"sampleRateHz": graph["sampleRateHz"], "channels": graph["channels"], "includeTail": False,
               "maxFrames": len(stimulus["monoDetector"]), "maxNodeSamples": 64, "maxDelaySamples": 0}
    invocation = test.get("invocation")
    if invocation != "omitted":
        options["sidechain"] = {"portId": "other" if invocation == "other" else "key",
                                "samples": stimulus["monoDetector"][:-1] if invocation == "short" else stimulus["monoDetector"]}
    return encode_project(members, manifest, entry, dsp), graph["id"], test.get("program", stimulus["program"]), options


def check_mapping(info, test):
    if "normalized" not in test:
        return
    unit_value = test["normalized"]
    if not 0 <= unit_value <= 1:
        raise ValueError("Normalized controls must be within [0, 1].")
    value = info["minimum"] + unit_value * (info["maximum"] - info["minimum"])
    if info["mapping"] == "affine-round-half-up":
        value = math.floor(value + .5)
    elif info["mapping"] != "affine":
        raise ValueError("Unsupported reference control mapping.")
    if value != test["value"]:
        raise ValueError(f"Unexpected control mapping in {test['id']}.")


def render(archive, graph, samples, options):
    project = inspect_ostfp(archive, LIMITS)
    data = struct.pack(f"<{len(samples)}d", *samples)
    if "sidechain" in options:
        detector = options["sidechain"]["samples"]
        options = {**options, "sidechain": {"portId": options["sidechain"]["portId"],
                                           "inputF64le": struct.pack(f"<{len(detector)}d", *detector)}}
    try:
        result = render_portable_dsp_serial(project, graph, data, options)
    except SdkError as error:
        return {"status": error.diagnostic.code, "cause": error.diagnostic.message, "pointer": error.pointer}
    out = result["output"].copy_bytes()
    return {"status": result["status"], "pcm": [value for value, in struct.iter_unpack("<d", out)]}


def render_javascript(root, commands, *, expected_sdk_version=None):
    plan = root / "cases.json"
    plan.write_text(json.dumps(commands), encoding="utf-8")
    command = ["node", HERE / "check-dsp-parameter-contract.mjs", plan]
    if expected_sdk_version is not None:
        command.append("--with-sdk-version")
    result = subprocess.run(command, check=True, capture_output=True, timeout=60)
    report = json.loads(result.stdout)
    if expected_sdk_version is None:
        return report
    observed = report.get("sdkVersion")
    if observed != expected_sdk_version:
        raise ValueError(f"JavaScript SDK version {observed!r} differs from Python SDK {expected_sdk_version!r}.")
    return report["outcomes"]


def check_native(library, node, samples, options, result):
    from portable_dsp_biquad import Biquad

    try:
        processor = Biquad(library, sample_rate_hz=options["sampleRateHz"], max_block_frames=len(samples),
                           channels=1, coefficients=[node[name] for name in COEFFICIENTS])
    except ValueError:
        if result["status"] != "SDK.INVALID_STRUCTURE":
            raise ValueError("Native biquad refused a denominator admitted by the offline SDKs.")
        return {"abiStatus": "invalid-argument"}
    with processor:
        if result["status"] != "complete":
            raise ValueError("Native biquad admitted a denominator refused by the offline SDKs.")
        actual = array("f", samples)
        processor.process(actual)
    expected = array("f", result["pcm"])
    if actual != expected:
        raise ValueError("Native biquad PCM disagrees with the reference at Float32 precision.")
    return {"abiStatus": "complete", "float32Matches": True}


def verify_clap_sidechain(root, library, probe, module, profile, stimulus):
    sys.path.insert(0, str(HERE / "tools-editing"))
    from check_clap_sidechain_evidence import reference_sidechain_frames
    from clap_sidechain_reference_host import open_sidechain
    from portable_dsp_compressor import Compressor
    from portable_dsp_native import ABI_VERSION

    frames = len(stimulus["monoDetector"])
    program = stimulus["program"]
    peak = max(map(abs, stimulus["monoDetector"]))
    detector = [sample / peak for sample in stimulus["monoDetector"]]
    stereo = list(zip(program[::2], program[1::2], strict=True))
    partitions = [[frames], stimulus["splits"]]
    # The reference host accepts normalized detector PCM and quantized controls.
    threshold, ratio = -12, stimulus["ratio"]
    command = [probe.resolve(strict=True), module.resolve(strict=True), "--sidechain-parameter-session"]
    observations = []
    for rate in (44100, 48000):
        release = (rate + 19) // 20
        settings = {"thresholdDbFs": threshold, "ratio": ratio, "releaseFrames": release}
        expected = [sample for frame in reference_sidechain_frames(stereo, detector, settings) for sample in frame]
        matched = {**stimulus, "monoDetector": detector}
        processor = {"thresholdDb": threshold, "ratio": ratio, "releaseFrames": release}
        archive, graph, samples, options = make_sidechain_case({}, profile, matched, rate=rate, processor=processor)
        result = render(archive, graph, samples, options)
        if result["status"] != "complete":
            raise ValueError(f"Offline sidechain graph failed at {rate} Hz: {result}.")
        path = root / "matched-clap.ostfp"
        path.write_bytes(archive)
        offline_js, = render_javascript(
            root, [{"path": path.name, "graph": graph, "samples": samples, "options": options}])
        if offline_js["status"] != "complete":
            raise ValueError(f"JavaScript sidechain graph failed at {rate} Hz: {offline_js}.")

        def check_pcm(actual, tolerance, label):
            error = max(abs(a - b) for a, b in zip(actual, expected, strict=True))
            if error > tolerance or not all(math.isfinite(sample) for sample in actual):
                raise ValueError(f"{label} differs from reference PCM at {rate} Hz: {error}.")
            return error

        process = [*command, str(rate)] if rate == 44100 else command
        with open_sidechain(process) as host:
            detector_port = host.detector_port("compressor")
            for row in host.snapshot()["parameters"]:
                desired = {"threshold": threshold, "ratio": ratio}[row["id"]]
                response = host.compare_and_set(host.catalog_revision, row["id"], row["value"], desired)
                if response != {"status": "applied", "value": desired}:
                    raise ValueError(f"Could not set CLAP control {row['id']}: {response}.")
            state = host.capture_state()
            keyed = [(*frame, key) for frame, key in zip(stereo, detector, strict=True)]
            baseline = host.render_blocks([keyed])
        with open_sidechain(process) as reopened:
            reopened.restore_state(state)
            if reopened.capture_state() != state:
                raise ValueError("CLAP state changed after restoration into a fresh process.")
            for sizes in partitions:
                offset = 0
                blocks = []
                for size in sizes:
                    blocks.append(keyed[offset:offset + size])
                    offset += size
                if offset != frames or reopened.render_blocks(blocks) != baseline:
                    raise ValueError(f"CLAP PCM changed after restore or block repartition at {rate} Hz.")
            if reopened.render_blocks([[(*frame, 0) for frame in stereo]]) != stereo:
                raise ValueError(f"A silent detector changed the uncompressed program at {rate} Hz.")
        native_outputs = []
        with Compressor(library, sample_rate_hz=rate, max_block_frames=frames, channels=2,
                        threshold_db=threshold, ratio=ratio, release_frames=release) as compressor:
            for sizes in partitions:
                compressor.reset()
                offset = 0
                pcm = array("f")
                for size in sizes:
                    end = offset + size
                    block = array("f", program[2 * offset:2 * end])
                    compressor.process_sidechain(block, array("f", detector[offset:end]))
                    pcm.extend(block)
                    offset = end
                native_outputs.append(pcm)
        native_whole, native_partitioned = native_outputs
        if native_whole.tobytes() != native_partitioned.tobytes():
            raise ValueError(f"C ABI PCM changed after block repartition at {rate} Hz.")
        observations.append({
            "sampleRateHz": rate, "releaseFrames": release, "partitions": partitions,
            "detectorPortId": detector_port.port_id, "detectorChannels": detector_port.channels,
            "stateSha256": sha256(state.data).hexdigest(), "freshStateAndPartitionMatch": True,
            "silentDetectorMatchesDry": True, "nativePartitionMatch": True, "referencePcm": expected,
            "maxAbsoluteError": {
                "python": check_pcm(result["pcm"], 1e-12, "Python"),
                "javascript": check_pcm(offline_js["pcm"], 1e-12, "JavaScript"),
                "cAbi": check_pcm(native_whole, 1e-7, "C ABI"),
                "clap": check_pcm([v for frame in baseline for v in frame], 1e-7, "CLAP"),
            },
        })
    return {"detectorPcm": detector, "thresholdDbFs": threshold, "ratio": ratio,
            "system": platform.system(), "architecture": platform.machine(), "abiVersion": ABI_VERSION,
            "probeSha256": sha256(probe.read_bytes()).hexdigest(),
            "moduleSha256": sha256(module.read_bytes()).hexdigest(), "observations": observations}


def check_preflight(root, archive, graph, options, input_frames, render_result):
    from ostf_sdk import preflight_portable_dsp_serial

    request = {**options, "inputFrames": input_frames}
    request.pop("sidechain")
    mono = {"portId": "key", "channels": 1}
    ready = {**request, "sidechain": mono}
    cases = {
        "mono": (ready, None),
        "missing": (request, ("SDK.UNRESOLVED_RESOURCE", "/invocation/sidechain")),
        "wrong-port": ({**ready, "sidechain": {**mono, "portId": "other"}},
                       ("SDK.INVALID_ARGUMENT", "/invocation/sidechain/portId")),
        "stereo-detector": ({**ready, "sidechain": {**mono, "channels": 2}},
                            ("SDK.INVALID_ARGUMENT", "/invocation/sidechain/channels")),
        "empty-stereo-detector": ({**ready, "inputFrames": 0, "sidechain": {**mono, "channels": 2}},
                                  ("SDK.INVALID_ARGUMENT", "/invocation/sidechain/channels")),
        "work-limit": ({**ready, "maxNodeSamples": 0}, ("SDK.RESOURCE_LIMIT", None)),
    }
    path = root / "preflight.ostfp"
    path.write_bytes(archive)
    project = inspect_ostfp(archive, LIMITS)
    reports = {}
    for name, (query, expected) in cases.items():
        try:
            report = preflight_portable_dsp_serial(project, graph, query)
        except SdkError as error:
            report = {"status": error.diagnostic.code, "cause": error.diagnostic.message, "pointer": error.pointer}
            if (report["status"], report["pointer"]) != expected:
                raise
        else:
            if (expected is not None or report["status"] != "ready" or report["operation"] != "offline-render"
                    or report["graphId"] != graph or report["main"]["channels"] != 2
                    or report["sidechain"] != {**mono, "required": True, "source": "provided"}
                    or report["requestedFrames"] * 2 != len(render_result["pcm"])
                    or report["archiveIdentity"]["sha256"] != sha256(archive).hexdigest()):
                raise ValueError(f"{name}: unexpected DSP preflight result: {report}.")
        reports[name] = report
    other = render_javascript(root,
                              [{"path": path.name, "graph": graph, "options": {}, "preflight": query}
                               for query, _ in cases.values()], expected_sdk_version=SDK_VERSION)
    if list(reports.values()) != other:
        raise ValueError("TypeScript and Python preflight results disagree.")
    return reports


def run(library=None, *, require_pointers=False, clap=None, require_preflight=False):
    if library is not None:
        sys.path.insert(0, str(NATIVE))
    profile = json.loads((HERE / "dsp-parameter-contract.json").read_bytes())
    reports = []
    sidechain_reports = []
    commands = []
    stimulus = json.loads((HERE / "adoption-vectors.json").read_bytes())["nativeSidechain"]
    with TemporaryDirectory(prefix="ostf-dsp-controls-") as temporary:
        root = Path(temporary)
        for index, test in enumerate(profile["tests"]):
            kind, parameter = test["parameter"].split(".")
            check_mapping(profile["parameters"][kind][parameter], test)
            archive, graph, node, samples, options = make_case(kind, parameter, test, profile)
            result = render(archive, graph, samples, options)
            if result["status"] != test["status"]:
                raise ValueError(f"{test['id']}: expected {test['status']}, got {result}.")
            pointer = result.get("pointer")
            if (require_pointers or pointer is not None) and pointer != test.get("pointer"):
                raise ValueError(f"{test['id']}: expected diagnostic pointer {test.get('pointer')}, got {result}.")
            if "output" in test:
                tolerance = test.get("outputAbsoluteTolerance", 0)
                if not all(abs(actual - expected) <= tolerance
                           for actual, expected in zip(result["pcm"], test["output"], strict=True)):
                    raise ValueError(f"{test['id']}: offline output differs from the expected samples.")
            record = {"id": test["id"], "graphId": graph, "nodeId": node["id"],
                      "parameter": test["parameter"], "result": result}
            if library is not None and test.get("native"):
                record["native"] = check_native(library, node, samples, options, result)
            reports.append(record)
            path = root / f"{index}.ostfp"
            path.write_bytes(archive)
            commands.append({"path": path.name, "graph": graph, "samples": samples, "options": options})
        for index, test in enumerate(profile["sidechainTests"]):
            if test.get("strictOnly") and not require_pointers:
                continue
            archive, graph, samples, options = make_sidechain_case(test, profile, stimulus)
            result = render(archive, graph, samples, options)
            if result["status"] != test["status"]:
                raise ValueError(f"{test['id']}: expected {test['status']}, got {result}.")
            pointer = result.get("pointer")
            if (require_pointers or pointer is not None) and pointer != test.get("pointer"):
                raise ValueError(f"{test['id']}: expected diagnostic pointer {test.get('pointer')}, got {result}.")
            if result["status"] == "complete" and result["pcm"] != test.get("output", stimulus["output"]):
                raise ValueError(f"{test['id']}: sidechain output differs from the expected samples.")
            sidechain_reports.append({"id": test["id"], "graphId": graph, "result": result})
            path = root / f"sidechain-{index}.ostfp"
            path.write_bytes(archive)
            commands.append({"path": path.name, "graph": graph, "samples": samples, "options": options})
        if render_javascript(root, commands) != [row["result"] for row in (*reports, *sidechain_reports)]:
            raise ValueError("TypeScript and Python outcomes disagree.")
        if require_preflight:
            archive, graph, samples, options = make_sidechain_case({}, profile, stimulus)
            validation = check_preflight(root, archive, graph, options, len(samples) // options["channels"],
                                         sidechain_reports[0]["result"])
        clap_report = None if clap is None else verify_clap_sidechain(root, library, *clap, profile, stimulus)
    report = {"format": profile["format"], "sdkVersion": SDK_VERSION, "cases": reports, "languageAgreement": True,
              "diagnosticPointers": sum(row["result"].get("pointer") is not None for row in reports),
              "sidechainCases": sidechain_reports,
              "sidechainDiagnosticPointers": sum(row["result"].get("pointer") is not None for row in sidechain_reports),
              "nativeLibrarySha256": sha256(library.read_bytes()).hexdigest() if library is not None else None}
    if require_preflight:
        report["preflight"] = validation
    if library is not None:
        from check_adoption_native import run_sidechain
        report["nativeSidechain"] = run_sidechain(library, 48000, stimulus)
    if clap_report is not None:
        report["clapSidechain"] = clap_report
    return report


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--native", type=Path, help="Optional ABI 1 library for biquad and sidechain comparisons.")
    parser.add_argument("--clap", type=Path, nargs=2, metavar=("HOST", "MODULE"),
                        help="Compare a built CLAP reference host and sidechain module with the SDKs and C ABI.")
    parser.add_argument("--require-pointers", action="store_true", help="Require current SDK field diagnostics.")
    parser.add_argument("--require-preflight", action="store_true", help="Compare PCM-free offline preflight in both SDKs.")
    args = parser.parse_args()
    if args.clap is not None and args.native is None:
        parser.error("--clap requires --native.")
    try:
        print(json.dumps(run(args.native, require_pointers=args.require_pointers, clap=args.clap,
                             require_preflight=args.require_preflight),
                         indent=2, allow_nan=False))
    except subprocess.CalledProcessError as error:
        parser.exit(1, error.stderr.decode("utf-8", errors="replace")[-3000:] + "\n")
    except (KeyError, OSError, RuntimeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not verify the DSP parameter contract: {error}\n")
