"""Run a host adapter in separate save and reopen invocations for the CLAP replay fixture."""

from argparse import ArgumentParser, REMAINDER
import json
from math import isfinite
from pathlib import Path
import subprocess

from check_clap_sidechain_evidence import (
    NATIVE_OBSERVATION_LAYOUT, NATIVE_REOPEN_REQUEST, identity, make_host_capture_receipt,
    read_verified_native_detector, verify_saved_reopen,
)


def run_host(reference, output, adapter, host_name, host_build, timeout):
    verify_saved_reopen(reference)
    inputs = json.loads((reference / "receipt.json").read_bytes())["inputs"]
    channel, device = inputs["channelId"], inputs["deviceId"]
    original_bytes = (reference / "release.ostfp").read_bytes()
    output.mkdir()
    original = (output / "host-input.ostfp").resolve()
    original.write_bytes(original_bytes)
    saved = (output / "host-save.ostfp").resolve()
    pcm = (output / "reopened.f32le").resolve()
    observation = (output / "routing.json").resolve()
    subprocess.run([*adapter, "save", original, saved, channel, device], timeout=timeout, check=True)
    if not saved.is_file():
        raise ValueError("Host adapter did not create the saved OSTFP")
    if original.read_bytes() != original_bytes:
        raise ValueError("Host adapter changed the input OSTFP during Save")
    saved_bytes = saved.read_bytes()
    subprocess.run([*adapter, "reopen", saved, pcm, observation, channel, device], timeout=timeout, check=True)
    if saved.read_bytes() != saved_bytes:
        raise ValueError("Host adapter changed the submitted OSTFP during reopen")
    receipt = make_host_capture_receipt(reference, pcm, original, host_name, host_build, observation, saved_archive=saved)
    (output / "capture.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return receipt


def run_native_host(reference, output, adapter, host_name, host_build, timeout):
    expected, archive, reference_pcm = read_verified_native_detector(reference)
    if expected["format"] != NATIVE_OBSERVATION_LAYOUT or expected["program"]["encoding"] != "float32le":
        raise ValueError("Native reopen requires an observation with explicit native main and detector layouts")
    device = expected["device"]
    request = {"format": NATIVE_REOPEN_REQUEST, "openedArchive": identity(archive),
               "channelId": device["channelId"], "deviceId": device["deviceId"],
               "frames": expected["capture"]["frames"], "sampleRate": expected["capture"]["sampleRate"],
               "programLayout": expected["program"]["channelLayout"],
               "detectorLayout": expected["detector"]["channelLayout"]}
    output.mkdir()
    original = (output / "project.ostfp").resolve()
    request_path = (output / "request.json").resolve()
    pcm_path = (output / "output.f32le").resolve()
    observation = (output / "observation.json").resolve()
    original.write_bytes(archive)
    request_bytes = (json.dumps(request, indent=2) + "\n").encode()
    request_path.write_bytes(request_bytes)
    subprocess.run([*adapter, "reopen-native", original, request_path, pcm_path, observation], timeout=timeout, check=True)
    if original.read_bytes() != archive or request_path.read_bytes() != request_bytes:
        raise ValueError("Host adapter changed the submitted archive or reopen request")
    actual, reopened, pcm = read_verified_native_detector(output)
    if reopened != archive or any(actual[key] != expected[key] for key in ("format", "device", "program", "detector")):
        raise ValueError("Host adapter changed the submitted inputs or their layout")
    receipt = {"format": "OSTF-CLAP-Native-Host-Reopen-1", "request": identity(request_bytes),
               "capture": actual["capture"], "host": {"name": host_name, "build": host_build},
               "byteIdenticalToReference": pcm == reference_pcm}
    (output / "capture.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return receipt


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path, help="new directory for the adapter's archive, PCM and receipts")
    parser.add_argument("--host-name", required=True)
    parser.add_argument("--host-build", required=True)
    parser.add_argument("--timeout", type=float, default=60)
    parser.add_argument("--native-regions", action="store_true", help="reopen a native main and detector fixture")
    parser.add_argument("--host-adapter", nargs=REMAINDER, required=True, help="adapter executable and arguments, placed last")
    args = parser.parse_args()
    if not args.host_adapter or not isfinite(args.timeout) or args.timeout <= 0 or not args.host_name.strip() or not args.host_build.strip():
        parser.error("a host adapter, positive timeout, name and build are required")
    if args.output.exists():
        parser.error("the output directory already exists")
    if args.native_regions:
        result = run_native_host(args.reference, args.output, args.host_adapter, args.host_name, args.host_build, args.timeout)
        print(f"Verified native input layouts and {result['capture']['frames']} reopened frames.")
    else:
        result = run_host(args.reference, args.output, args.host_adapter, args.host_name, args.host_build, args.timeout)
        print(f"Verified the adapter's saved archive and {result['capture']['frames']} reopened frames.")


if __name__ == "__main__":
    main()
