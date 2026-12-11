#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Verify a staged edition source archive and its publication receipt."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import tomllib
from urllib.parse import quote
from zipfile import BadZipFile, ZipFile


def digest(stream) -> str:
    return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(path: Path, receipt_path: Path, commit: str) -> int:
    receipt = json.loads(receipt_path.read_bytes())
    if receipt["kind"] != "OSTF edition source" or receipt["sourceCommit"] != commit:
        raise ValueError("Source receipt is for a different archive kind or commit")
    edition = receipt["specificationEdition"]
    stem = f"Open-Song-Timeline-Format-{edition}-source-{commit[:12]}"
    if path.name != stem + ".zip" or receipt["filename"] != path.name:
        raise ValueError("Source archive filename differs from its edition or receipt")
    with path.open("rb") as stream:
        if path.stat().st_size != receipt["byteLength"] or digest(stream) != receipt["sha256"]:
            raise ValueError("Source archive size or SHA-256 differs from the receipt")
    prefix = stem + "/"
    with ZipFile(path) as archive:
        members = set()
        for entry in archive.infolist():
            name = entry.filename.removeprefix(prefix)
            parts = PurePosixPath(name).parts
            if (not entry.filename.startswith(prefix) or not stat.S_ISREG(entry.external_attr >> 16) or not parts
                    or "\\" in name or PurePosixPath(name).as_posix() != name
                    or name.startswith("/") or ".." in parts or name in members):
                raise ValueError(f"Invalid or duplicate source archive member: {entry.filename}")
            members.add(name)
        if len(members) != receipt["files"]:
            raise ValueError("Source archive member count differs from the receipt")

        checksums = {}
        for line in archive.read(prefix + "SHA256SUMS.txt").decode("utf-8").splitlines():
            value, separator, name = line.partition("  ")
            if not separator or not re.fullmatch(r"[0-9a-f]{64}", value) or name in checksums:
                raise ValueError("Invalid or duplicate source checksum entry")
            checksums[name] = value
        if checksums.keys() != members - {"SHA256SUMS.txt"}:
            raise ValueError("Source checksums do not cover exactly the archive members")
        for name, expected in checksums.items():
            with archive.open(prefix + name) as stream:
                if digest(stream) != expected:
                    raise ValueError(f"Source checksum differs: {name}")

        npm = json.loads(archive.read(prefix + "sdk/typescript/package.json"))
        lock = json.loads(archive.read(prefix + "sdk/typescript/package-lock.json"))
        wheel = tomllib.loads(archive.read(prefix + "sdk/python/pyproject.toml").decode("utf-8"))
        scope = json.loads(archive.read(prefix + "sdk/SCOPE.json"))
        plan = json.loads(archive.read(prefix + "registry/specification-plan.json"))
        index = archive.read(prefix + "FILE_INDEX.md").decode("utf-8").splitlines()
        if (npm["version"] != receipt["typescriptVersion"] or wheel["project"]["version"] != receipt["pythonVersion"]
                or plan["targetSpecificationVersion"] != edition or f"Source commit `{commit}`." not in index):
            raise ValueError("Source archive edition, SDK versions or source commit differ from the receipt")
        lock_root = lock["packages"][""]
        if any((item["name"], item["version"]) != (npm["name"], npm["version"]) for item in (lock, lock_root)):
            raise ValueError("Source npm lockfile name or version differs from package.json")
        if (scope["sdkVersion"], scope["pythonPackageVersion"]) != (npm["version"], wheel["project"]["version"]):
            raise ValueError("Source SDK scope versions differ from the npm or Python package metadata")
        file_links = [line for line in index if line.startswith("- [")]
        expected_links = [f"- [{name}]({quote(name)})" for name in sorted(members)]
        if file_links != expected_links:
            raise ValueError("Source index links do not match the archive inventory")
    return len(members)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("commit")
    args = parser.parse_args()
    try:
        count = verify(args.archive, args.receipt, args.commit)
    except (BadZipFile, KeyError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Verified {count} edition source archive members.")
