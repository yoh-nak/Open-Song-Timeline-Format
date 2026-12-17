# SPDX-License-Identifier: MIT
"""Verify the detached 96 kHz CLAP sidechain automation measurements."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from importlib import import_module
import json
from math import isclose
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import BadZipFile, ZipFile


CAPTURE = import_module("check-clap-sidechain-automation-capture")
RATE = 96000
CAPTURES = {
    "first-offline": ("sidechain-2.f32", True),
    "first-offline-reopened": ("sidechain-2.f32", True),
    "second-offline": ("sidechain-2.f32", True),
    "second-offline-reopened": ("sidechain-2.f32", True),
    "second-silent-device-reopened": ("sidechain-1.f32", False),
}
LIMITS = {"receipt.json": 32_000}
for folder, (pcm, has_render) in CAPTURES.items():
    LIMITS[f"{folder}/trace.json"] = 256_000
    LIMITS[f"{folder}/{pcm}"] = 4_000_000
    if has_render:
        LIMITS[f"{folder}/render.wav"] = 800_000


def replay_folder(folder):
    observations = {}
    reference = None
    for name, (pcm_name, has_render) in CAPTURES.items():
        trace = folder / name / "trace.json"
        raw = json.loads(CAPTURE.DEVICE.PACKETS.read_bounded(trace, LIMITS[f"{name}/trace.json"]))
        if raw["callbackPcm"]["file"] != pcm_name:
            raise ValueError(f"The trace refers to a different PCM member: {name}.")
        result, pcm = CAPTURE.verify_trace(trace, RATE)
        if reference is None:
            reference = pcm
        elif pcm != reference:
            raise ValueError(f"Callback PCM differs from the first offline capture: {name}.")
        if has_render:
            result["renderedWav"] = CAPTURE.verify_mixdown(folder / name / "render.wav", RATE, pcm)
        observations[name] = result
    return observations


def replay(archive, expected_sha256):
    if not re.fullmatch(r"[a-f0-9]{64}", expected_sha256):
        raise ValueError("Expected the independently reviewed lowercase SHA-256.")
    with archive.open("rb") as stream:
        archive_bytes = stream.read(2_000_001)
    if len(archive_bytes) > 2_000_000:
        raise ValueError("The capture bundle exceeds the archive byte limit.")
    if sha256(archive_bytes).hexdigest() != expected_sha256:
        raise ValueError("The capture ZIP differs from the independently reviewed SHA-256.")
    with ZipFile(BytesIO(archive_bytes)) as bundle, TemporaryDirectory(prefix="ostf-sidechain-") as temp:
        members = bundle.infolist()
        if len(members) != len(LIMITS) or {member.filename for member in members} != LIMITS.keys():
            raise ValueError("Expected exactly the declared capture files and receipt.")
        folder = Path(temp)
        for member in members:
            limit = LIMITS[member.filename]
            if not 0 < member.file_size <= limit:
                raise ValueError(f"The capture member exceeds its byte limit: {member.filename}.")
            with bundle.open(member) as source:
                payload = source.read(limit + 1)
            if len(payload) != member.file_size:
                raise ValueError(f"Inconsistent capture member size: {member.filename}.")
            target = folder / member.filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
        receipt = json.loads((folder / "receipt.json").read_bytes())
        if receipt.get("format") != "OSTF-CLAP-Sidechain-Automation-Captures-1":
            raise ValueError("Unrecognized capture receipt format.")
        observations = replay_folder(folder)
        expected = receipt["observations"]
        if observations.keys() != expected.keys():
            raise ValueError("The capture receipt is incomplete.")
        for name, result in observations.items():
            recorded = dict(expected[name])
            recorded_error = recorded.get("maxAbsoluteError")
            if (type(recorded_error) not in (int, float) or not 0 <= recorded_error <= CAPTURE.TOLERANCE
                    or not isclose(recorded_error, result["maxAbsoluteError"], rel_tol=0, abs_tol=1e-12)):
                raise ValueError(f"The recorded reference error differs from replay: {name}.")
            recorded["maxAbsoluteError"] = result["maxAbsoluteError"]
            if recorded != result:
                raise ValueError(f"The replayed measurements differ from the capture receipt: {name}.")
    return {"status": "evidence-matched", "archiveSha256": expected_sha256,
            "sourceIdentities": receipt["sourceIdentities"], "observations": observations}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Retained sidechain capture ZIP")
    parser.add_argument("--expected-sha256", required=True, help="Independently reviewed archive SHA-256")
    args = parser.parse_args()
    try:
        result = replay(args.archive, args.expected_sha256)
    except (AttributeError, BadZipFile, KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay sidechain evidence: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
