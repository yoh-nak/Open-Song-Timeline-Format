"""Prototype publication of a portable pair into a new, host-owned folder."""

from hashlib import sha256
import json
from os import fsync
import stat

from draft_reference_checkpoint import LIMIT, validate_pair
from scan_discovery_layout import is_link, unique_object


MEMBERS = ("score.ostf", "fixture-reference.json")
INTENT = "fixture-export.json"
READY = "fixture-export.ready"


def export_intent(revision, pair):
    validate_pair(*pair)
    intent = {"revision": revision, "sha256": [sha256(body).hexdigest() for body in pair]}
    return json.dumps(intent, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def read_member(path, limit=LIMIT):
    try:
        entry = path.lstat()
    except FileNotFoundError:
        return None
    if is_link(entry) or not stat.S_ISREG(entry.st_mode):
        raise ValueError(f"expected a regular export file: {path.name}")
    with path.open("rb") as handle:
        data = handle.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"export file exceeds its limit: {path.name}")
    return data


def write_new(path, body):
    with path.open("xb") as handle:
        handle.write(body)
        handle.flush()
        fsync(handle.fileno())


def prepare_export(directory, snapshot):
    """Reserve a new directory and record the one checkpoint revision to publish."""
    revision, pair = snapshot
    intent = export_intent(revision, pair)
    directory.mkdir()
    write_new(directory / INTENT, intent)


def require_export_directory(directory):
    entry = directory.lstat()
    if is_link(entry) or not stat.S_ISDIR(entry.st_mode):
        raise ValueError("expected a host-owned export directory")


def complete_export(directory, snapshot):
    """Complete or retry an export. The caller serializes writers to the folder."""
    require_export_directory(directory)
    revision, pair = snapshot
    if read_member(directory / INTENT) != export_intent(revision, pair):
        raise ValueError("checkpoint does not match the retained export intent")
    ready = read_member(directory / READY, 0)
    files = tuple(directory / name for name in MEMBERS)
    observed = tuple(read_member(path) for path in files)
    if ready is not None:
        if observed != pair:
            raise ValueError("published export differs from the retained checkpoint")
        return

    for path, existing, expected in zip(files, observed, pair, strict=True):
        if existing is not None and existing != expected:
            raise ValueError(f"conflicting export file: {path.name}")
    for path, existing, expected in zip(files, observed, pair, strict=True):
        if existing is None:
            write_new(path, expected)
    if tuple(read_member(path) for path in files) != pair:
        raise ValueError("export files changed before publication")
    write_new(directory / READY, b"")


def read_export(directory):
    require_export_directory(directory)
    if read_member(directory / READY, 0) is None:
        return None
    raw = read_member(directory / INTENT)
    if raw is None:
        raise ValueError("published export has no intent")
    intent = json.loads(raw, object_pairs_hook=unique_object)
    revision = intent.get("revision") if isinstance(intent, dict) else None
    if not isinstance(revision, str) or not revision:
        raise ValueError("invalid export revision")
    pair = tuple(read_member(directory / name) for name in MEMBERS)
    if None in pair or raw != export_intent(revision, pair):
        raise ValueError("published files do not match their export intent")
    return revision, pair
