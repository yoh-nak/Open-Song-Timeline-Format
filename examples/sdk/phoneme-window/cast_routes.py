"""Portable offline voice choices. The local host alone registers launch commands."""
from copy import deepcopy
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import json

from bank_route import bank_route
from formant_bank import BankDigestMismatch, BankNotFound
from negotiate import _check_singer


class MissingRoute(ValueError):
    """All known pins agree, but one or more voice resources are absent."""

    def __init__(self, missing, files):
        self.unregistered = tuple(missing)
        self.missing_banks = tuple(files)
        reasons = []
        if missing:
            reasons.append("unregistered routes for " + ", ".join(missing))
        if files:
            reasons.append("missing voicebanks for " + ", ".join(files))
        super().__init__(", ".join(reasons))


@dataclass(frozen=True)
class FileBank:
    """Host-only formant file registration with an independently known identity."""
    path: Path
    binding: dict

    def __post_init__(self):
        object.__setattr__(self, "path", Path(self.path).absolute())
        object.__setattr__(self, "binding", deepcopy(self.binding))


def _unique(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("duplicate cast key")
    return result


def _partition_cast(source, saved, registry):
    """Resolve score-bound JSON bytes to keyword arguments for both host render paths.

    registry maps aliases to FileBank or (trusted argv, independently pinned binding).
    The host checks the complete voice set and live identities before rendering.
    """
    if not isinstance(saved, bytes) or len(saved) > 1048576:
        raise ValueError("invalid cast bytes")
    doc = json.loads(saved.decode("utf8"), object_pairs_hook=_unique)
    if (not isinstance(doc, dict) or set(doc) != {"format", "sourceSha256", "voices"}
            or doc["format"] != "offline-cast/1"
            or doc["sourceSha256"] != sha256(source).hexdigest()
            or not isinstance(doc["voices"], dict) or not doc["voices"]):
        raise ValueError("invalid or stale cast")
    routes, bindings, missing, files = {}, {}, [], []
    # One observation per registration per pass. Different aliases can have
    # different availability even when their expected bank digests coincide.
    resolved = {}
    for voice, row in doc["voices"].items():
        if (not voice.strip() or not isinstance(row, dict) or set(row) != {"route", "binding"}
                or not isinstance(row["route"], str) or not row["route"].strip()):
            raise ValueError(f"invalid cast row for {voice}")
        if row["route"] not in registry:
            _check_singer(voice, row["binding"], {"singerBinding": row["binding"]})
            missing.append(voice)
            continue
        entry = registry[row["route"]]
        if isinstance(entry, FileBank):
            _check_singer(voice, row["binding"], {"singerBinding": entry.binding})
            bank = entry.binding["voicebank"]
            if bank is None:
                raise ValueError(f"missing voicebank identity for {voice}")
            alias = row["route"]
            if alias not in resolved:
                try:
                    resolved[alias] = bank_route(entry.path, bank["sha256"])
                except BankDigestMismatch as exc:
                    exc.route = alias
                    raise
                except BankNotFound:
                    resolved[alias] = None
            if resolved[alias] is None:
                files.append(voice)
                continue
            argv, pin = resolved[alias]
        else:
            argv, pin = entry
        if (not isinstance(argv, (list, tuple)) or not argv
                or any(not isinstance(x, str) or not x for x in argv)):
            raise ValueError(f"invalid local command for {voice}")
        _check_singer(voice, row["binding"], {"singerBinding": pin})
        routes[voice] = list(argv)
        bindings[voice] = deepcopy(pin)
    for voice in missing + files:
        bindings[voice] = doc["voices"][voice]["binding"]
    return dict(default=[], routes=routes, singer_bindings=bindings), missing, files


def resolve_cast(source, saved, registry):
    """Resolve all voice routes or report absent resources together."""
    options, missing, files = _partition_cast(source, saved, registry)
    if missing or files:
        raise MissingRoute(missing, files)
    return options
