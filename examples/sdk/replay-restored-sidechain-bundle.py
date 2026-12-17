# SPDX-License-Identifier: MIT
"""Replay a pinned restored-sidechain callback bundle without launching a host."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from zipfile import BadZipFile, ZipFile


CALLBACKS = import_module("check-restored-sidechain-callback")
sys.path.insert(0, str(Path(__file__).resolve().parent / "tools-editing"))
WAVE = import_module("check_sidechain_daw_wave")
MEMBERS = {
    "README.md": 16_384,
    "receipt.json": 65_536,
    "reference.f32le": 4_000_000,
    "repacked.ostfp": 2_000_000,
    "device-state.bin": 256_000,
    "program.wav": 4_000_000,
    "detector.wav": 2_000_000,
}
PHASES = ("initial", "reopened")
RECEIPT_FORMAT = "OSTF restored CLAP sidechain callback observation"
RECEIPT_SCOPE = "CLAP processor output and instrumented timing and resource counters"
ARCHIVE_LIMIT = 8_000_000


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def read_member(archive, name, limit):
    entries = [item for item in archive.infolist() if item.filename == name]
    if len(entries) != 1 or entries[0].is_dir() or not 0 < entries[0].file_size <= limit:
        raise ValueError(f"Missing, repeated or oversized archive member: {name}.")
    with archive.open(entries[0]) as stream:
        payload = stream.read(limit + 1)
    if len(payload) != entries[0].file_size:
        raise ValueError(f"Unexpected expanded size: {name}.")
    return payload


def verify_sources(folder, receipt):
    reference = folder / "reference.f32le"
    rate, frames = receipt["observedSampleRate"], receipt["comparedFrames"]
    if type(rate) is not int or rate <= 0 or type(frames) is not int or frames <= 0:
        raise ValueError("Invalid reference audio clock.")
    if reference.stat().st_size != frames * 8:
        raise ValueError("Reference PCM does not have the declared stereo frame count.")
    for name, channels in (("program.wav", 2), ("detector.wav", 1)):
        wav_rate, samples, _, encoding = WAVE.read_wave(folder / name, channels, max_bytes=MEMBERS[name])
        if (wav_rate, len(samples), encoding) != (rate, frames * channels, "float32"):
            raise ValueError(f"Audio clock or PCM layout differs from the receipt: {name}.")
    archive = (folder / "repacked.ostfp").read_bytes()
    state = (folder / "device-state.bin").read_bytes()
    archive_id, state_id = identity(archive), identity(state)
    if archive_id != receipt["archive"] or state_id != receipt["nativeState"]:
        raise ValueError("The source archive or native state differs from the receipt.")
    with ZipFile(BytesIO(archive)) as project:
        manifest = json.loads(read_member(project, "manifest.json", 128_000))
    bindings = [asset for asset in manifest.get("externalAssets", ())
                if asset.get("purpose") == "pluginPreset" and asset.get("onMissing") == "fail"
                and asset.get("authorizationRequired") is True and asset.get("sha256") == state_id["sha256"]]
    if len(bindings) != 1:
        raise ValueError("The verified state must correspond to one required preset in the OSTFP.")
    return reference, rate, bindings[0]["id"]


def replay(archive, expected_sha256):
    if not re.fullmatch(r"[0-9a-f]{64}", expected_sha256):
        raise ValueError("Expected an independently reviewed lowercase SHA-256.")
    data = CALLBACKS.CAPTURE.PACKETS.read_bounded(archive, ARCHIVE_LIMIT)
    if identity(data)["sha256"] != expected_sha256:
        raise ValueError("The bundle differs from the independently reviewed SHA-256.")
    with ZipFile(BytesIO(data)) as bundle, TemporaryDirectory(prefix="ostf-callback-bundle-") as temp:
        receipt = json.loads(read_member(bundle, "receipt.json", MEMBERS["receipt.json"]))
        if receipt["format"] != RECEIPT_FORMAT or receipt["scope"] != RECEIPT_SCOPE:
            raise ValueError("Unrecognized callback bundle format or measurement scope.")
        hosts = receipt["windowsHosts"]
        if not isinstance(hosts, dict) or len(hosts) != 2 or any(
            not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) for name in hosts
        ):
            raise ValueError("Expected two distinct capture labels.")
        expected = dict(MEMBERS)
        for host in hosts:
            for phase in PHASES:
                folder_name = f"{host}-{phase}"
                expected[f"{folder_name}/sidechain-1.json"] = 512_000
                expected[f"{folder_name}/sidechain-1.f32"] = CALLBACKS.CAPTURE.MAX_CAPTURE_BYTES
        if len(bundle.infolist()) != len(expected) or set(bundle.namelist()) != expected.keys():
            raise ValueError("The bundle must contain exactly the declared capture files.")
        files = receipt["files"]
        if files.keys() != expected.keys() - {"receipt.json", "README.md"}:
            raise ValueError("The receipt must identify every measurement and source member.")
        folder = Path(temp)
        for name, limit in expected.items():
            if name in {"receipt.json", "README.md"}:
                continue
            payload = read_member(bundle, name, limit)
            if identity(payload) != files[name]:
                raise ValueError(f"Member identity differs from the receipt: {name}.")
            target = folder / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
        reference, rate, preset_id = verify_sources(folder, receipt)
        observations = {}
        for label, host in hosts.items():
            start, block_size = host["firstFrame"], host["blockSize"]
            if type(start) is not int or start < 0 or type(block_size) is not int or block_size <= 0:
                raise ValueError(f"Invalid callback window or block size: {label}.")
            for phase in PHASES:
                name = f"{label}-{phase}"
                trace = folder / name / "sidechain-1.json"
                if json.loads(trace.read_bytes())["callbackPcm"]["file"] != "sidechain-1.f32":
                    raise ValueError(f"Unexpected callback PCM binding: {name}.")
                result = CALLBACKS.verify(trace, reference, rate, start)
                if result["blockSizes"] != [block_size] or result["callsExceedingBlockDuration"]:
                    raise ValueError(f"Unexpected block size or missed callback deadline: {name}.")
                observations[name] = result
    return {"status": "evidence-matched", "archiveSha256": expected_sha256, "scope": RECEIPT_SCOPE,
            "presetAssetId": preset_id, "sourceArchive": receipt["archive"], "observations": observations}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--expected-sha256", required=True, help="Independently reviewed bundle SHA-256")
    args = parser.parse_args()
    try:
        result = replay(args.archive, args.expected_sha256)
    except (AttributeError, BadZipFile, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay the callback bundle: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
