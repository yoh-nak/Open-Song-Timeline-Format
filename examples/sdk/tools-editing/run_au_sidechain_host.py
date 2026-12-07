"""Ask a host adapter to reopen the AU fixture and verify its separate capture."""

from argparse import ArgumentParser, REMAINDER
import json
from math import isfinite
from pathlib import Path
import subprocess

from check_au_sidechain_evidence import identity, verify_capture, verify_capture_files


def describe_host_capture(expected, output, host_name, host_build):
    if not all(isinstance(value, str) and value.strip() for value in (host_name, host_build)):
        raise ValueError("A host name and build are required")
    archive = (output / "project.ostfp").read_bytes()
    pcm = (output / "capture.f32le").read_bytes()
    observation = (output / "observation.json").read_bytes()
    observed = verify_capture(archive, pcm, json.loads(observation))
    # Exact metadata is required. Compare PCM values separately so signed zero can differ.
    if {**observed, "capture": expected["capture"]} != expected:
        raise ValueError("The host observation differs from the reference target or input crops")
    return {"format": "OSTF-AU-Sidechain-Host-Capture-1", "host": {"name": host_name, "build": host_build},
            "openedArchive": expected["archive"], "referencePcm": expected["capture"], "capturedPcm": observed["capture"],
            "observation": identity(observation), "matchesFixture": True}


def run_host(reference, output, adapter, host_name, host_build, timeout):
    expected = verify_capture_files(reference)
    archive = (reference / "project.ostfp").read_bytes()
    if identity(archive) != expected["archive"]:
        raise ValueError("The reference OSTFP changed before the adapter was called")
    output.mkdir()
    original = (output / "project.ostfp").resolve()
    original.write_bytes(archive)
    pcm = (output / "capture.f32le").resolve()
    observation = (output / "observation.json").resolve()
    device = expected["device"]
    subprocess.run([*adapter, "reopen", original, pcm, observation, device["channelId"], device["deviceId"]],
                   timeout=timeout, check=True)
    if original.read_bytes() != archive:
        raise ValueError("The host adapter changed the OSTFP during reopen")
    result = describe_host_capture(expected, output, host_name, host_build)
    (output / "host-capture.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def verify_host_receipt(reference, output):
    recorded = json.loads((output / "host-capture.json").read_text(encoding="utf-8"))
    current = describe_host_capture(verify_capture_files(reference), output, recorded["host"]["name"], recorded["host"]["build"])
    if json.dumps(current, sort_keys=True, allow_nan=False) != json.dumps(recorded, sort_keys=True, allow_nan=False):
        raise ValueError("The host receipt disagrees with the verified capture")
    return current


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path, help="new directory for the adapter's archive, PCM and reports")
    parser.add_argument("--host-name")
    parser.add_argument("--host-build")
    parser.add_argument("--timeout", type=float, default=60)
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--host-adapter", nargs=REMAINDER, help="adapter executable and arguments, placed last")
    operation.add_argument("--verify", action="store_true", help="verify an existing host receipt without starting the adapter")
    args = parser.parse_args()
    if args.verify:
        if args.host_name is not None or args.host_build is not None:
            parser.error("--verify reads the host name and build from the receipt")
        reported = verify_host_receipt(args.reference, args.output)
    else:
        if (not args.host_adapter or not isfinite(args.timeout) or args.timeout <= 0
                or not (args.host_name or "").strip() or not (args.host_build or "").strip()):
            parser.error("a host adapter, positive timeout, name and build are required")
        reported = run_host(args.reference, args.output, args.host_adapter, args.host_name, args.host_build, args.timeout)
    print(f"Verified {reported['capturedPcm']['frames']} AU frames from the separately invoked host adapter.")
