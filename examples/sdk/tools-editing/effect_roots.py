# SPDX-License-Identifier: MIT
"""Control-thread discovery of effect files and bundles in explicit local roots."""
from contextlib import contextmanager
from dataclasses import dataclass
from hashlib import sha256
from itertools import islice
from os import scandir
from pathlib import Path
import stat

from discovered_effects import EffectInventory


@dataclass(frozen=True)
class EffectCandidate:
    path: Path
    format: str
    sha256: str


def _kind(path):
    info = path.lstat()
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError("linked-entry")
    if stat.S_ISDIR(info.st_mode):
        return "directory"
    if stat.S_ISREG(info.st_mode):
        return "file"
    raise ValueError("special-entry")


def _check_path(path):
    for part in reversed(path.parents):
        _kind(part)
    return _kind(path)


def _children(path, budget):
    with scandir(path) as stream:
        entries = [Path(entry.path) for entry in islice(stream, budget[0] + 1)]
    if len(entries) > budget[0]:
        raise ValueError("entry-limit")
    budget[0] -= len(entries)
    return sorted(entries, key=lambda entry: entry.name)


def _candidate(path):
    # Bind the approval to every regular file in a bundle, including resources.
    digest = sha256()
    remaining = 512 * 1024 * 1024
    budget = [4096]
    pending = [(path, _check_path(path), 0)]
    files = 0
    while pending:
        item, kind, depth = pending.pop()
        if depth > 24:
            raise ValueError("bundle-depth")
        if kind == "directory":
            pending.extend((child, _kind(child), depth + 1) for child in _children(item, budget))
            continue
        files += 1
        size = item.stat().st_size
        if size > remaining:
            raise ValueError("size-limit")
        remaining -= size
        name = item.relative_to(path).as_posix().encode("utf-8")
        digest.update(len(name).to_bytes(4, "big") + name + size.to_bytes(8, "big"))
        with item.open("rb") as stream:
            while size:
                block = stream.read(min(size, 1024 * 1024))
                if not block:
                    raise ValueError("changed-during-scan")
                digest.update(block)
                size -= len(block)
            if stream.read(1):
                raise ValueError("changed-during-scan")
    if not files:
        raise ValueError("empty-bundle")
    return EffectCandidate(path, path.suffix[1:].lower(), digest.hexdigest())


@dataclass(frozen=True)
class EffectScan:
    candidates: tuple[EffectCandidate, ...]
    issues: tuple[tuple[Path, str], ...]

    def inventory(self, approved):
        """Map approved candidate records to host-owned zero-argument worker factories."""
        if self.issues:
            raise ValueError("incomplete scan")
        if not set(approved).issubset(self.candidates):
            raise ValueError("approval outside scan")
        return EffectInventory({str(c.path): _guard(c, approved[c]) for c in self.candidates if c in approved})


def _guard(candidate, factory):
    @contextmanager
    def open_checked():
        if _candidate(candidate.path) != candidate:
            raise RuntimeError("candidate changed after approval")
        with factory() as worker:
            if worker.format != candidate.format:
                raise ValueError("worker format differs from module")
            yield worker
    return open_checked


def scan_effect_roots(roots):
    """Return candidates without executing code. Do not descend through links or into nested plug-ins."""
    found, issues, seen = [], [], set()
    budget = [16384]
    for index, root in enumerate(roots):
        if index >= 64:
            raise ValueError("root-count")
        root = Path(root)
        if not root.is_absolute() or ".." in root.parts:
            raise ValueError("expected an absolute host directory")
        try:
            if _check_path(root) != "directory":
                raise ValueError("invalid-root")
        except (ValueError, OSError) as error:
            issues.append((root, str(error) if isinstance(error, ValueError) else type(error).__name__))
            continue
        pending = [(root, 0)]
        while pending:
            path, depth = pending.pop()
            if path in seen:
                continue
            seen.add(path)
            try:
                kind = _kind(path)
                if depth and path.suffix.lower() in (".vst3", ".clap"):
                    found.append(_candidate(path))
                elif kind == "directory":
                    if depth >= 16:
                        raise ValueError("root-depth")
                    pending.extend((child, depth + 1) for child in _children(path, budget))
            except (ValueError, OSError) as error:
                issues.append((path, str(error) if isinstance(error, ValueError) else type(error).__name__))
    return EffectScan(tuple(sorted(found, key=lambda item: str(item.path))), tuple(issues))
