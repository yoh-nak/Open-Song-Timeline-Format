# SPDX-License-Identifier: MIT
"""Prove the verified preset fallback route in the reference audio callback."""

from argparse import ArgumentParser
from hashlib import file_digest
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
import platform
import re
from struct import unpack
import subprocess
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError, inspect_edition_ostfp

fallback = import_module("check-instrument-preset-map-fallback")
CAPTURE_CASES = ("restore", "fresh", "withheld")


def prepare_payload(evidence, handoff, receipt_sha256):
    wav, receipt = fallback.receive(evidence, handoff, receipt_sha256, native_available=False)
    linear = fallback.read(handoff / "linear.ostfp", fallback.LIMIT)
    if fallback.digest(linear) != receipt["liveSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The verified linear package changed.", pointer="/linear")
    project = inspect_edition_ostfp(linear, fallback.LIMITS)
    slot, = project.inspect_production_device_chain(receipt["preset"]["binding"]["channelId"])
    state = slot.state_bytes.copy_bytes()
    if len(state) != 12 or fallback.digest(state) != receipt["preset"]["asset"]["sha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The verified native state changed.", pointer="/preset/asset")
    pcm = fallback.audio.read_capture(wav)
    if fallback.digest(pcm) != receipt["pcmSha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "The verified PCM changed.", pointer="/render")
    return state, pcm, receipt


def run(evidence, handoff, receipt_sha256, host, module, *, observe=False):
    state, pcm, receipt = prepare_payload(evidence, handoff, receipt_sha256)
    binaries = {role: path.resolve(strict=True) for role, path in (("host", host), ("module", module))}
    binary_identities = {}
    for role, path in binaries.items():
        with path.open("rb") as source:
            binary_identities[role] = file_digest(source, "sha256").hexdigest()
    with TemporaryDirectory() as directory:
        # Only prevalidated bytes reach the host, which preloads and decodes them before processing.
        payload = Path(directory) / "state-and-pcm.bin"
        payload.write_bytes(state + pcm)
        option = "--sine-preset-fallback-process-check" if observe else "--sine-preset-fallback"
        completed = subprocess.run([str(binaries["host"]), str(binaries["module"]), option, str(payload)],
                                   capture_output=True, check=True, timeout=30)
    reports = [json.loads(row) for row in completed.stdout.splitlines()]
    if len(reports) != (2 if observe else 1):
        raise ValueError("The host returned an unexpected number of observations.")
    result = {"sdkVersion": SDK_VERSION, "os": platform.system(), "architecture": platform.machine(),
              "binarySha256": binary_identities, "receiptSha256": receipt_sha256, "frozenSha256": receipt["frozenSha256"],
              "stateSha256": receipt["preset"]["asset"]["sha256"], "pcmSha256": receipt["pcmSha256"],
              "callback": reports[0]}
    if observe:
        result["processObservation"] = reports[1]
    return result


def verify_capture(pcm, report, captured, *, withhold_native=False):
    audio = fallback.audio
    frames = audio.FRAMES
    routes = ["retained-pcm", "silence", "silence" if withhold_native else "prepared-instrument"]
    if (report["sampleRateHz"] != audio.RATE or report["capturedFrames"] != 3 * frames
            or report["callbacks"] <= 0 or report["routes"] != routes
            or not report["lateSeen"] or report["discontinuities"]):
        raise ValueError("The DAW callback did not capture the required complete, continuous route sequence.")
    if len(captured) != 3 * frames * 8:
        raise ValueError("The DAW callback capture has the wrong frame extent.")
    samples = unpack(f"<{6 * frames}f", captured)
    if not all(isfinite(value) for value in samples):
        raise ValueError("The DAW callback capture contains a nonfinite sample.")
    reference = audio.samples(pcm)
    if any(value * audio.SCALE != expected for value, expected in zip(samples[:2 * frames], reference, strict=True)):
        raise ValueError("The first live cycle differs from the authorized retained PCM.")
    if any(samples[2 * frames:4 * frames]):
        raise ValueError("The stale cycle is not silent.")
    last = samples[4 * frames:]
    error = None if withhold_native else max(abs(round(value * audio.SCALE) - expected)
                                             for value, expected in zip(last, reference, strict=True))
    if (withhold_native and any(last)) or (error is not None and error > 1):
        raise ValueError("The final live cycle differs from the chosen route.")
    return {**report, "pcmSha256": fallback.digest(captured), "retainedExact": True, "maxRestoredPcm24CodeError": error}


def verify_host_suite(root, pcm, input_sha256):
    def read(name, limit):
        path = root / name
        if path.is_symlink():
            raise ValueError(f"Expected ordinary capture file: {name}")
        data[name] = fallback.read(path, limit)
        return data[name]

    data = {}
    host = fallback.load_json(read("host.json", 16384))
    if (set(host) != {"host", "version", "os", "architecture", "audioDriver", "hostSha256", "moduleSha256", "inputSha256"}
            or not all(isinstance(value, str) and value for value in host.values())
            or not all(re.fullmatch("[0-9a-f]{64}", host[field]) for field in ("hostSha256", "moduleSha256"))
            or host["inputSha256"] != input_sha256):
        raise ValueError("The recorded host identity or reviewed input differs from the capture contract.")
    cases, audio = {}, {}
    for case in CAPTURE_CASES:
        if (root / case).is_symlink():
            raise ValueError(f"Expected ordinary capture directory: {case}")
        callback = fallback.load_json(read(f"{case}/callback.json", 16384))
        audio[case] = read(f"{case}/callback.f32le", 3 * fallback.audio.FRAMES * 8)
        cases[case] = verify_capture(pcm, callback, audio[case], withhold_native=case == "withheld")
    if audio["restore"] != audio["fresh"]:
        raise ValueError("The restored live PCM differs after reopening the saved project.")
    return {"host": host, "cases": cases}, audio["restore"], data


def verify_peer_suite(directories, state, pcm):
    input_sha256 = fallback.digest(state + pcm)
    primary, peer = (verify_host_suite(directory, pcm, input_sha256) for directory in directories)
    first, second = primary[0]["host"], peer[0]["host"]
    if (first["host"].casefold() == second["host"].casefold() or first["hostSha256"] == second["hostSha256"]
            or first["moduleSha256"] != second["moduleSha256"]):
        raise ValueError("Expected two distinct host builds with the same CLAP fixture binary.")
    left, right = (unpack(f"<{6 * fallback.audio.FRAMES}f", record[1]) for record in (primary, peer))
    scale = fallback.audio.SCALE
    difference = max(abs(round(a * scale) - round(b * scale)) for a, b in zip(left, right, strict=True))
    if difference > 1:
        raise ValueError(f"The two hosts' live outputs differ by {difference} PCM24 codes.")
    return {"inputSha256": input_sha256, "primary": primary[0], "peer": peer[0],
            "betweenHostsMaxPcm24CodeError": difference}, (primary[2], peer[2])


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("evidence", "handoff"):
        parser.add_argument(name, type=Path)
    for name in ("host", "module"):
        parser.add_argument(name, type=Path, nargs="?")
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--observe", action="store_true", help="Require calibrated Windows Debug CRT and process I/O evidence")
    independent = parser.add_mutually_exclusive_group()
    independent.add_argument("--prepare", type=Path, metavar="INPUT_BIN")
    independent.add_argument("--capture", type=Path, nargs=2, metavar=("REPORT", "FLOAT32_PCM"))
    independent.add_argument("--suite", type=Path, nargs=2, metavar=("PRIMARY", "PEER"))
    parser.add_argument("--withhold-native", action="store_true", help="Verify the capture where restoration was withheld")
    parser.add_argument("--retain", type=Path, help="Save the verified two-host capture suite into a new directory")
    args = parser.parse_args()
    independent_mode = args.prepare or args.capture or args.suite
    if independent_mode and (args.host or args.module or args.observe):
        parser.error("The independent DAW options do not accept a reference host or --observe.")
    if not independent_mode and not (args.host and args.module):
        parser.error("Pass the reference CLAP host and module, --prepare, --capture, or --suite.")
    if args.withhold_native and not args.capture:
        parser.error("--withhold-native requires --capture.")
    if args.retain and not args.suite:
        parser.error("--retain requires --suite.")
    try:
        if independent_mode:
            state, pcm, receipt = prepare_payload(args.evidence, args.handoff, args.receipt_sha256)
            result = {"receiptSha256": args.receipt_sha256, "frozenSha256": receipt["frozenSha256"],
                      "stateSha256": receipt["preset"]["asset"]["sha256"], "retainedPcmSha256": receipt["pcmSha256"]}
            if args.prepare:
                with args.prepare.open("xb") as output:
                    output.write(state + pcm)
                result["inputSha256"] = fallback.digest(state + pcm)
            elif args.capture:
                report = fallback.load_json(fallback.read(args.capture[0], 16384))
                captured = fallback.read(args.capture[1], 3 * fallback.audio.FRAMES * 8)
                result["capture"] = verify_capture(pcm, report, captured, withhold_native=args.withhold_native)
            else:
                suite, files = verify_peer_suite(args.suite, state, pcm)
                result["suite"] = suite
                if args.retain:
                    args.retain.mkdir()
                    for name, capture_files in zip(("primary", "peer"), files, strict=True):
                        root = args.retain / name
                        for case in CAPTURE_CASES:
                            (root / case).mkdir(parents=True)
                        for path, data in capture_files.items():
                            (root / path).write_bytes(data)
        else:
            result = run(args.evidence, args.handoff, args.receipt_sha256, args.host, args.module, observe=args.observe)
    except (KeyError, OSError, ValueError, subprocess.SubprocessError) as error:
        detail = error.stderr.decode(errors="replace").strip() if isinstance(error, subprocess.CalledProcessError) else ""
        parser.exit(1, f"{detail or error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
