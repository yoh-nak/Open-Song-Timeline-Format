#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Materialize the pinned 5.4 source archive locally; no SDK execution or fetch.

Usage from any working directory: python tools/bootstrap_baseline.py
Requires Python 3.11+. Existing different content is never overwritten.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MAX_ARCHIVE_BYTES = 64 * 1024 * 1024
MAX_EXPANDED_BYTES = 256 * 1024 * 1024
MAX_MEMBERS = 1000


class BaselineError(Exception):
    """Source identity or local destination cannot be established safely."""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def relative_path(value: object) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        raise BaselineError("Expected an ordinary relative POSIX member path.")
    parts = value.split("/")
    if any(part in {"", ".", ".."} for part in parts):
        raise BaselineError("Empty, absolute or traversing member paths are forbidden.")
    if any(part.endswith((".", " ")) for part in parts):
        raise BaselineError("Ambiguous Windows member path.")
    reserved = {"con", "prn", "aux", "nul"} | {f"com{i}" for i in range(1, 10)} | {f"lpt{i}" for i in range(1, 10)}
    if any(part.split(".", 1)[0].casefold() in reserved for part in parts):
        raise BaselineError("Reserved Windows member path.")
    path = PurePosixPath(value)
    if path.is_absolute():
        raise BaselineError("An archive path cannot be absolute.")
    return path


def local_path(value: object) -> Path:
    path = ROOT.joinpath(*relative_path(value).parts)
    if not path.resolve().is_relative_to(ROOT):
        raise BaselineError("A source/destination path leaves this project.")
    return path


def records_by_path(lock: dict) -> dict[str, dict]:
    entries = lock.get("members")
    if not isinstance(entries, list) or not 0 < len(entries) <= MAX_MEMBERS:
        raise BaselineError("Invalid or excessive source member inventory.")
    records: dict[str, dict] = {}
    folded: set[str] = set()
    for record in entries:
        name = str(relative_path(record["path"]))
        if name in records or name.casefold() in folded:
            raise BaselineError("Duplicate or case-colliding source member.")
        length = record.get("byteLength")
        expected = record.get("sha256")
        if type(length) is not int or length < 0 or not isinstance(expected, str) or len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected):
            raise BaselineError("Invalid member identity.")
        records[name] = record
        folded.add(name.casefold())
    if sum(r["byteLength"] for r in records.values()) > MAX_EXPANDED_BYTES:
        raise BaselineError("Source archive exceeds the expanded-byte bound.")
    return records


def same_existing_tree(destination: Path, records: dict[str, dict]) -> bool:
    if destination.is_symlink() or not destination.is_dir():
        return False
    actual: set[str] = set()
    for path in destination.rglob("*"):
        if path.is_symlink():
            return False
        if path.is_file():
            name = path.relative_to(destination).as_posix()
            actual.add(name)
            record = records.get(name)
            if record is None or path.stat().st_size != record["byteLength"]:
                return False
            if digest(path.read_bytes()) != record["sha256"]:
                return False
        elif not path.is_dir():
            return False
    return actual == set(records)


def main() -> int:
    if sys.version_info < (3, 11):
        raise BaselineError("Use Python 3.11 or newer.")
    lock = json.loads((ROOT / "baseline.lock.json").read_text(encoding="utf-8"))
    archive = local_path(lock["archive"])
    destination = local_path(lock["extractTo"])
    records = records_by_path(lock)
    if not archive.is_file() or archive.stat().st_size > MAX_ARCHIVE_BYTES:
        raise BaselineError("Pinned archive is missing or exceeds the byte bound.")
    raw = archive.read_bytes()
    if len(raw) != lock["byteLength"] or digest(raw) != lock["sha256"]:
        raise BaselineError("Archive identity differs from baseline.lock.json; original kept unchanged.")
    if destination.exists() or destination.is_symlink():
        if same_existing_tree(destination, records):
            print(json.dumps({"status": "already-present", "sourceRelease": lock["sourceRelease"], "directory": str(destination), "files": len(records), "sdkVerificationPerformed": False}, ensure_ascii=False))
            return 0
        raise BaselineError("Destination differs from the fixed source. Preserve your changes and choose an explicit recovery; this tool will not overwrite it.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".ostf-baseline-", dir=destination.parent))
    try:
        # Do not call extractall: member paths, types, sizes and identities are explicit.
        with zipfile.ZipFile(archive) as source:
            infos = source.infolist()
            if len(infos) != len(records):
                raise BaselineError("Archive member count differs from the source lock.")
            seen: set[str] = set()
            for info in infos:
                name = str(relative_path(info.filename))
                kind = stat.S_IFMT(info.external_attr >> 16)
                if info.is_dir() or kind not in {0, stat.S_IFREG} or info.flag_bits & 1:
                    raise BaselineError("Only ordinary unencrypted source files are accepted.")
                if info.compress_type not in {zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED}:
                    raise BaselineError("Unsupported source archive compression.")
                record = records.get(name)
                if record is None or name in seen or info.file_size != record["byteLength"]:
                    raise BaselineError("Archive members differ from the source lock.")
                seen.add(name)
                with source.open(info) as member:
                    data = member.read(record["byteLength"] + 1)
                if len(data) != record["byteLength"] or digest(data) != record["sha256"]:
                    raise BaselineError("A source member does not have its pinned identity.")
                target = stage.joinpath(*PurePosixPath(name).parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as output:
                    output.write(data)
            if seen != set(records):
                raise BaselineError("Incomplete source archive.")
        if destination.exists() or destination.is_symlink():
            raise BaselineError("Destination appeared during extraction; no overwrite performed.")
        # Same-parent publication, after the complete local source has been staged.
        os.rename(stage, destination)
    finally:
        if stage.exists():
            shutil.rmtree(stage)
    print(json.dumps({"status": "materialized", "sourceRelease": lock["sourceRelease"], "directory": str(destination), "files": len(records), "sdkVerificationPerformed": False}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (BaselineError, OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as exc:
        print(f"Baseline preparation stopped: {exc}", file=sys.stderr)
        raise SystemExit(1)
