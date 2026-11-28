#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Create a source ZIP and publication inventory; never build/test/publish.

The baseline remains one exact archive. reference/, artifacts/, installed
dependencies, caches and build products are intentionally excluded.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TOP_DIRECTORIES = {"baseline", "docs", "examples", "prompts", "registry", "sdk", "spec", "tools", ".github"}
ROOT_FILES = {"README.md", "README.ja.md", "START_HERE.ja.md", "AGENTS.md", "STATUS.json", "baseline.lock.json", "LICENSE", "LICENSE-CODE", "LICENSE-POLICY.md", "NOTICE.md", "CHANGELOG.md", "FILE_INDEX.md", "SHA256SUMS.txt", ".gitignore", ".gitattributes", ".editorconfig"}
SKIP_PARTS = {".git", "node_modules", "dist", "build", "__pycache__", ".venv", "venv", ".pytest_cache", ".mypy_cache", ".ruff_cache", "coverage"}
ARCHIVE_TIME = (2026, 11, 26, 0, 0, 0)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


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
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Source packaging stopped: {exc}", file=sys.stderr)
        raise SystemExit(1)
