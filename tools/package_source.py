#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Create a source ZIP and publication inventory; never build/test/publish.

The baseline remains one exact archive. reference/, artifacts/, installed
dependencies, caches and build products are intentionally excluded.
"""
from __future__ import annotations

from collections import Counter
import hashlib
from io import BytesIO
import json
import shutil
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tempfile
import tomllib
from urllib.parse import quote
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def check_space(directory: Path, required: int) -> int:
    """Check the output volume before writing. Never remove other candidates."""
    while not directory.exists():
        directory = directory.parent
    free = shutil.disk_usage(directory).free
    print(f"Available {free} bytes, estimated staging requirement {required} bytes", file=sys.stderr)
    if free < required:
        raise OSError("Insufficient staging space. Review disposable outputs before retrying.")
    return free
TOP_DIRECTORIES = {"baseline", "docs", "examples", "prompts", "registry", "sdk", "spec", "tools", ".github"}
ROOT_FILES = {"README.md", "README.ja.md", "START_HERE.ja.md", "AGENTS.md", "STATUS.json", "baseline.lock.json", "LICENSE", "LICENSE-CODE", "LICENSE-POLICY.md", "NOTICE.md", "CHANGELOG.md", "FILE_INDEX.md", "SHA256SUMS.txt", ".gitignore", ".gitattributes", ".editorconfig"}
SKIP_PARTS = {".git", "node_modules", "dist", "build", "__pycache__", ".venv", "venv", ".pytest_cache", ".mypy_cache", ".ruff_cache", "coverage"}
ARCHIVE_TIME = (2026, 11, 26, 0, 0, 0)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def committed_sources(commit: str, *pathspecs: str) -> tuple[dict[str, bytes], dict[str, int]]:
    listing = subprocess.check_output(["git", "ls-tree", "--full-tree", "-r", "-z", commit, "--", *pathspecs], cwd=ROOT)
    entries = {}
    modes = {}
    for record in listing.split(b"\0"):
        if not record:
            continue
        metadata, raw_path = record.split(b"\t", 1)
        mode, kind, oid = metadata.decode("ascii").split()
        name = raw_path.decode("utf-8")
        path = PurePosixPath(name)
        if (kind != "blob" or mode not in {"100644", "100755"} or
                (name not in ROOT_FILES and path.parts[0] not in TOP_DIRECTORIES) or
                any(part in SKIP_PARTS or part.endswith(".egg-info") for part in path.parts) or
                path.parts[:3] == ("sdk", "rust", "target") or
                path.name in {".env", ".DS_Store", "Thumbs.db", ".coverage"} or
                (path.name.startswith(".env.") and path.name != ".env.example") or
                path.suffix in {".pyc", ".pyo", ".log"}):
            raise ValueError(f"Unclassified committed source entry: {name}")
        entries[name] = oid
        modes[name] = int(mode, 8)

    ids = list(dict.fromkeys(entries.values()))
    batch = subprocess.run(["git", "cat-file", "--batch"], cwd=ROOT, check=True,
                           input=("\n".join(ids) + "\n").encode("ascii"), stdout=subprocess.PIPE)
    stream = BytesIO(batch.stdout)
    blobs = {}
    for oid in ids:
        actual, kind, size = stream.readline().decode("ascii").split()
        if actual != oid or kind != "blob":
            raise ValueError("Git returned a different source object")
        payload = stream.read(int(size))
        if len(payload) != int(size) or stream.read(1) != b"\n":
            raise ValueError("Incomplete source object")
        blobs[oid] = payload
    return {name: blobs[oid] for name, oid in entries.items()}, modes


def write_verified_source_zip(archive: Path, stem: str, members: dict[str, bytes], modes: dict[str, int],
                              names: list[str]) -> None:
    with zipfile.ZipFile(archive, "x") as output:
        for name in names:
            entry = zipfile.ZipInfo(stem + "/" + name, ARCHIVE_TIME)
            entry.create_system = 3
            entry.external_attr = modes[name] << 16
            output.writestr(entry, members[name], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive) as result:
        if result.namelist() != [stem + "/" + name for name in names] or any(
            result.read(stem + "/" + name) != members[name] for name in names
        ):
            raise ValueError("Source archive differs from the selected source")


def package_edition() -> int:
    commit = subprocess.check_output(["git", "rev-parse", "--verify", "HEAD^{commit}"], cwd=ROOT, text=True).strip()
    members, modes = committed_sources(commit)
    check_space(ROOT / "artifacts", sum(map(len, members.values())) + 512 * len(members))
    plan = json.loads(members["registry/specification-plan.json"])
    edition = plan["targetSpecificationVersion"]
    if not isinstance(edition, str) or len(edition.split(".")) != 3 or not all(
        part.isascii() and part.isdecimal() for part in edition.split(".")
    ):
        raise ValueError("Expected a numeric specification edition")
    npm_version = json.loads(members["sdk/typescript/package.json"])["version"]
    wheel_version = tomllib.loads(members["sdk/python/pyproject.toml"].decode("utf-8"))["project"]["version"]
    pin = json.loads(members["baseline.lock.json"])
    baseline = members[pin["archive"]]
    if len(baseline) != pin["byteLength"] or sha(baseline) != pin["sha256"]:
        raise ValueError("Committed baseline differs from its lock")
    names = sorted(members.keys() | {"FILE_INDEX.md", "SHA256SUMS.txt"})
    specification = f"spec/{edition.rsplit('.', 1)[0]}/SPECIFICATION.md"
    if specification not in members:
        raise ValueError(f"Edition entry point is missing: {specification}")
    index = [f"# Open Song Timeline Format {edition}", "", f"Source commit `{commit}`.",
             f"TypeScript SDK `{npm_version}`. Python SDK `{wheel_version}`.", "",
             f"[Specification]({specification}) · [SDK manual](sdk/DEVELOPER_GUIDE.ja.md) · "
             "[Songs and projects](examples/README.md) · [SDK examples](examples/sdk/) · [License scopes](LICENSE-POLICY.md)", "",
             "Run `python tools/bootstrap_baseline.py` to open links into the pinned 5.4 edition.", ""]
    index.extend(["## Feature inventories", "",
                  "Public interfaces, OS scope, host evidence and maturity by distribution.", ""])
    for directory in ("", "python/src/ostf_sdk/", "typescript/", "instrument-dsp/",
                      "portable-dsp/", "source-separation/", "grouped-meter/", "score-layout/"):
        inventory = "sdk/" + directory + "FEATURES.tsv"
        if inventory not in members:
            raise ValueError(f"Missing {inventory}")
        index.extend([f"[{inventory}]({inventory})", ""])
    index.extend(["", "## Contents", ""])
    if "docs/SDK_ADOPTION.md" in members:
        index.extend(["[Replay the SDK adoption tests](docs/SDK_ADOPTION.md#replay-from-an-edition-source-zip)", ""])
    index.extend(f"- [{name}]({quote(name)})" for name in names)
    members["FILE_INDEX.md"] = ("\n".join(index) + "\n").encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(
        f"{sha(members[name])}  {name}\n" for name in names if name != "SHA256SUMS.txt"
    ).encode("utf-8")
    modes.update({"FILE_INDEX.md": 0o100644, "SHA256SUMS.txt": 0o100644})
    artifacts = ROOT / "artifacts"
    artifacts.mkdir(exist_ok=True)
    target = Path(tempfile.mkdtemp(prefix="edition-source-", dir=artifacts))
    stem = f"Open-Song-Timeline-Format-{edition}-source-{commit[:12]}"
    archive = target / (stem + ".zip")
    write_verified_source_zip(archive, stem, members, modes, names)
    receipt = {"kind": "OSTF edition source", "sourceCommit": commit, "specificationEdition": edition,
               "typescriptVersion": npm_version, "pythonVersion": wheel_version, "filename": archive.name,
               "files": len(names), "byteLength": archive.stat().st_size, "sha256": sha(archive.read_bytes())}
    (target / "source-package-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(target)
    return 0


def package_portable_dsp() -> int:
    commit = subprocess.check_output(["git", "rev-parse", "--verify", "HEAD^{commit}"], cwd=ROOT, text=True).strip()
    prefix = "sdk/portable-dsp/"
    tree, tracked_modes = committed_sources(commit, prefix)
    members = {name.removeprefix(prefix): data for name, data in tree.items()}
    modes = {name.removeprefix(prefix): mode for name, mode in tracked_modes.items()}
    required = {"CMakeLists.txt", "README.md", "LICENSE", "FEATURES.tsv", "cmake/PortableDSPConfig.cmake.in", "cmake/portable-dsp-c.pc.in",
                "examples/standalone/CMakeLists.txt", "examples/c-api/CMakeLists.txt", "examples/clap/CMakeLists.txt"}
    if not required <= members.keys():
        raise ValueError("Missing standalone Portable DSP source files")
    if {"SOURCE.json", "SHA256SUMS.txt"} & members.keys():
        raise ValueError("A Portable DSP source file conflicts with generated archive metadata")
    members["SOURCE.json"] = (json.dumps({"component": "Portable DSP", "sourceCommit": commit,
                                          "sourceDirectory": prefix.rstrip("/")}, indent=2) + "\n").encode("utf-8")
    members["SHA256SUMS.txt"] = "".join(
        f"{sha(data)}  {name}\n" for name, data in sorted(members.items())
    ).encode("utf-8")
    modes.update({"SOURCE.json": 0o100644, "SHA256SUMS.txt": 0o100644})

    artifacts = ROOT / "artifacts"
    artifacts.mkdir(exist_ok=True)
    check_space(artifacts, sum(map(len, members.values())) + 512 * len(members))
    target = Path(tempfile.mkdtemp(prefix="portable-dsp-source-", dir=artifacts))
    stem = f"Portable-DSP-source-{commit[:12]}"
    archive = target / (stem + ".zip")
    write_verified_source_zip(archive, stem, members, modes, sorted(members))
    receipt = {"kind": "Portable DSP source", "sourceCommit": commit, "filename": archive.name,
               "files": len(members), "byteLength": archive.stat().st_size, "sha256": sha(archive.read_bytes())}
    (target / "source-package-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(target)
    return 0


def source_paths() -> list[Path]:
    selected: list[Path] = []
    for child in ROOT.iterdir():
        if child.name in {"artifacts", "reference", ".git"}:
            continue
        if child.is_symlink():
            raise ValueError(f"Refusing a source symlink: {child.name}")
        if child.is_file():
            if child.name not in ROOT_FILES:
                raise ValueError(f"Unclassified root file {child.name}; classify it explicitly before packaging.")
            selected.append(child)
        elif child.is_dir():
            if child.name not in TOP_DIRECTORIES:
                raise ValueError(f"Unclassified source directory {child.name}; classify it explicitly before packaging.")
            for path in child.rglob("*"):
                rel = path.relative_to(ROOT)
                if any(part in SKIP_PARTS or part.endswith(".egg-info") for part in rel.parts):
                    continue
                if rel.parts[:3] == ("sdk", "rust", "target"):
                    continue
                if path.is_symlink():
                    raise ValueError(f"Refusing a source symlink: {rel.as_posix()}")
                if not path.is_file():
                    continue
                if path.name in {".DS_Store", "Thumbs.db", ".coverage"} or path.suffix in {".pyc", ".pyo", ".log"}:
                    continue
                if path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example"):
                    raise ValueError(f"Local environment file is not a source deliverable: {rel.as_posix()}")
                selected.append(path)
    return sorted(selected, key=lambda path: path.relative_to(ROOT).as_posix())


def main() -> int:
    state = json.loads((ROOT / "STATUS.json").read_text(encoding="utf-8"))
    version = state["starterVersion"]
    if not isinstance(version, str) or not version or any(c not in "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.-" for c in version):
        raise ValueError("Unsafe or missing starterVersion.")
    for name in ("FILE_INDEX.md", "SHA256SUMS.txt"):
        (ROOT / name).touch(exist_ok=True)
    files = source_paths()
    names = [path.relative_to(ROOT).as_posix() for path in files]
    groups = Counter(name.split("/", 1)[0] if "/" in name else "root" for name in names)
    lines = ["# Complete starter file index", "", f"Starter {version}: **{len(files)} outer source files**.", "", "The ZIP includes one enclosing `OSTF6_Codex_Starter/` directory. Open the folder containing AGENTS.md.", "", "The fixed baseline ZIP is one outer file; initial preparation expands its 89 source files into the generated reference/ directory. SDK development has no 100-file limit. Installed dependencies, generated references and build output are not source-delivery entries.", "", "Counts and SHA-256 values identify this source distribution; they are not runtime verification results.", "", "| Area | Files |", "|---|---:|"]
    lines.extend(f"| {group} | {count} |" for group, count in sorted(groups.items()))
    lines += ["", "## Files", "", "| Path |", "|---|"]
    lines.extend(f"| [{name}]({name}) |" for name in names)
    (ROOT / "FILE_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    members = []
    checksum_lines = []
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        if name == "SHA256SUMS.txt":
            continue
        data = path.read_bytes()
        digest = sha(data)
        members.append({"path": name, "byteLength": len(data), "sha256": digest})
        checksum_lines.append(f"{digest}  {name}")
    (ROOT / "SHA256SUMS.txt").write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")
    out = ROOT / "artifacts"
    out.mkdir(exist_ok=True)
    archive = out / f"OSTF6_Codex_Starter_{version}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as result:
        for path in files:
            name = path.relative_to(ROOT).as_posix()
            entry = zipfile.ZipInfo("OSTF6_Codex_Starter/" + name, ARCHIVE_TIME)
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            result.writestr(entry, path.read_bytes(), compresslevel=9)
    data = archive.read_bytes()
    receipt = {"kind": "OSTF-Starter-Source-Archive", "starterVersion": version, "archive": archive.name, "byteLength": len(data), "sha256": sha(data), "outerFileCount": len(files), "fileGroups": dict(groups), "verificationPerformedByPackaging": False, "publishingPerformed": False, "membersExcludingChecksumSelf": members}
    (out / "source-package-receipt.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in receipt.items() if key != "membersExcludingChecksumSelf"}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        if sys.argv[1:] == ["--edition"]:
            raise SystemExit(package_edition())
        if sys.argv[1:] == ["--portable-dsp"]:
            raise SystemExit(package_portable_dsp())
        if sys.argv[1:]:
            raise SystemExit("Usage: python tools/package_source.py [--edition | --portable-dsp]")
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"Source packaging stopped: {exc}", file=sys.stderr)
        raise SystemExit(1)
