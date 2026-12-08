# SPDX-License-Identifier: MIT
"""Verify the WAV identities in a saved sidechain measurement report."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path, PureWindowsPath
import re
import stat


def audio_name(name):
    return (
        isinstance(name, str)
        and name.lower().endswith(".wav")
        and len(name) > 4
        and not any(mark in name for mark in '/\\:<>\"|?*')
        and not any(ord(character) < 32 or 0xD800 <= ord(character) <= 0xDFFF for character in name)
        and not PureWindowsPath(name).is_reserved()
    )


def _regular_file_stamp(info):
    if not stat.S_ISREG(info.st_mode):
        return None
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def source_stamp(path):
    try:
        return _regular_file_stamp(path.stat(follow_symlinks=False))
    except FileNotFoundError:
        return None


def check_measurement_stamp(path, expected):
    if source_stamp(path) != expected:
        raise RuntimeError(f"The WAV changed during the sidechain measurement: {path.name}")


def wav_snapshot(path):
    stamp = source_stamp(path)
    if stamp is None:
        raise ValueError(f"Expected a regular WAV in the configured audio directory: {path.name}")
    digest = sha256()
    with path.open("rb") as wav:
        # Some Windows runtimes report different device IDs for stat and fstat.
        opened = _regular_file_stamp(os.fstat(wav.fileno()))
        if opened is None or opened[2] != stamp[2]:
            raise RuntimeError(f"The WAV changed before hashing: {path.name}")
        for chunk in iter(lambda: wav.read(1024 * 1024), b""):
            digest.update(chunk)
        if _regular_file_stamp(os.fstat(wav.fileno())) != opened:
            raise RuntimeError(f"The WAV changed while hashing: {path.name}")
    check_measurement_stamp(path, stamp)
    return stamp, {"name": path.name, "byteLength": stamp[2], "sha256": digest.hexdigest()}


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate report key: {key}")
        result[key] = value
    return result


def read_measurement_json(path):
    with path.open(encoding="utf-8-sig") as source:
        return json.load(source, object_pairs_hook=_unique_object)


def verify_sidechain_wavs(report, directory):
    roles = ("program", "detector", "output")
    identities = report.get("fileIdentities") if isinstance(report, dict) else None
    if not isinstance(identities, dict) or identities.keys() != set(roles):
        raise ValueError("Expected program, detector and output WAV identities.")
    for role in roles:
        identity = identities[role]
        if (
            not isinstance(identity, dict) or identity.keys() != {"name", "byteLength", "sha256"}
            or not audio_name(identity["name"])
            or type(identity["byteLength"]) is not int or identity["byteLength"] < 0
            or not isinstance(identity["sha256"], str) or not re.fullmatch("[0-9a-f]{64}", identity["sha256"])
        ):
            raise ValueError(f"Invalid WAV identity for {role}.")
    for field, key, role in (("sidechain", "detector", "detector"), ("artifact", "name", "output")):
        entry = report.get(field)
        if not isinstance(entry, dict) or entry.get(key) != identities[role]["name"]:
            raise ValueError(f"The report refers to a different {role} WAV.")
    for role in roles:
        expected = identities[role]
        _, actual = wav_snapshot(directory / expected["name"])
        if actual != expected:
            raise ValueError(f"WAV identity does not match for {role}: {expected['name']}")
    return identities


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("audio_directory", type=Path)
    args = parser.parse_args()
    try:
        identities = verify_sidechain_wavs(read_measurement_json(args.report), args.audio_directory)
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({"verifiedFileIdentities": identities}, ensure_ascii=True))


if __name__ == "__main__":
    main()
