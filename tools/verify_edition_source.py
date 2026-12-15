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

from package_adoption_acceptance import EXAMPLE_FILES, HOST_SEEK_EXAMPLES, NATIVE_HELPERS


ADOPTION_SOURCE_MEMBERS = frozenset({
    "docs/SDK_ADOPTION.md",
    "examples/sdk/adoption-vectors.json",
    "examples/sdk/check-adoption.py",
    "examples/sdk/check-adoption.mjs",
    "examples/sdk/check-sdk-adoption.py",
    "examples/sdk/check-ostfp-handoff.py",
    "examples/sdk/check-ostfp-handoff.mjs",
    "examples/sdk/tools-editing/README.md",
    "examples/sdk/tools-editing/check.py",
    "examples/sdk/tools-editing/host.py",
    "examples/sdk/tools-editing/host.mjs",
    "examples/sdk/tools-editing/tool.mjs",
    "examples/sdk/tools-editing/test_sqlite_guarded_archive_host.py",
    "examples/6.0/a-path-into-the-chorus.ostf",
    "examples/6.0/a-path-into-the-chorus.ostfp",
    "tools/bootstrap_baseline.py",
    "tools/inspect_sdk_package_metadata.py",
    "tools/verify_edition_source.py",
})
DETACHED_ADOPTION_MEMBERS = frozenset({
    *(f"examples/sdk/{name}" for name in (*EXAMPLE_FILES, *HOST_SEEK_EXAMPLES)
      if name != "adoption-offer-workflows.json"),
    *(f"sdk/portable-dsp/examples/c-api/{name}" for name in NATIVE_HELPERS),
    "tools/package_adoption_acceptance.py",
    "tools/verify_edition_adoption_replay.mjs",
    "tools/verify_sdk_distribution_matrix.mjs",
})


def digest(stream) -> str:
    return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_adoption_inputs(archive: ZipFile, prefix: str, members: set[str]) -> None:
    missing = ADOPTION_SOURCE_MEMBERS - members
    if missing:
        raise ValueError(f"Source archive lacks SDK adoption inputs: {', '.join(sorted(missing))}")
    vectors = json.loads(archive.read(prefix + "examples/sdk/adoption-vectors.json"))
    if vectors["version"] != 1:
        raise ValueError("Unsupported SDK adoption fixture version")
    cases = vectors["offlineDsp"]["cases"]
    if not cases or any(not case["output"] for case in cases):
        raise ValueError("SDK adoption fixtures must include expected PCM")
    if not all(vectors["profile"][key] for key in ("offerId", "expectedStatus", "expectedFinding")):
        raise ValueError("SDK adoption fixtures lack an expected capability finding")
    if "offerWorkflows" in vectors:
        name = vectors["offerWorkflows"]
        if not isinstance(name, str) or PurePosixPath(name).name != name or "examples/sdk/" + name not in members:
            raise ValueError("SDK adoption offer workflow fixture is missing")
        workflow = json.loads(archive.read(prefix + "examples/sdk/" + name))
        if not workflow.get("profile") or not workflow.get("requirements") or not workflow.get("cases"):
            raise ValueError("SDK adoption offer workflow fixture lacks its declarations, requirements or expected cases")
    for case in cases:
        project = case["project"]
        if PurePosixPath(project).name != project or "examples/sdk/" + project not in members:
            raise ValueError(f"SDK adoption fixture project is missing: {project}")


def verify(path: Path, receipt_path: Path, commit: str, *, require_adoption: bool = False,
           require_detached_adoption: bool = False,
           extracted: Path | None = None) -> int:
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
        if extracted is not None:
            root = extracted.resolve(strict=True)
            extracted_checksums = {**checksums, "SHA256SUMS.txt":
                                   hashlib.sha256(archive.read(prefix + "SHA256SUMS.txt")).hexdigest()}
            for name, expected in extracted_checksums.items():
                source = root / name
                if not source.resolve(strict=True).is_relative_to(root) or source.is_symlink():
                    raise ValueError(f"Extracted edition member points outside the source tree: {name}")
                with source.open("rb") as stream:
                    if digest(stream) != expected:
                        raise ValueError(f"Extracted edition member differs: {name}")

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
        if require_adoption or require_detached_adoption:
            verify_adoption_inputs(archive, prefix, members)
        if require_detached_adoption:
            missing = DETACHED_ADOPTION_MEMBERS - members
            if missing:
                raise ValueError(f"Source archive lacks detached adoption inputs: {', '.join(sorted(missing))}")
    return len(members)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("commit")
    parser.add_argument("--require-adoption", action="store_true", help="Require the SDK adoption replay inputs.")
    parser.add_argument("--require-detached-adoption", action="store_true",
                        help="Also require the acceptance ZIP packager, replayers and host-seek helpers.")
    parser.add_argument("--extracted", type=Path, help="Check the archived files in this extracted edition root.")
    args = parser.parse_args()
    try:
        count = verify(args.archive, args.receipt, args.commit, require_adoption=args.require_adoption,
                       require_detached_adoption=args.require_detached_adoption,
                       extracted=args.extracted)
    except (BadZipFile, KeyError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Verified {count} edition source archive members.")
