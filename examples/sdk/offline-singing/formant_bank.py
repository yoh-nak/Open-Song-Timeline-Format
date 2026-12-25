"""Bounded, data-only formant resources for the offline example receiver."""
from hashlib import sha256
import json
from pathlib import Path
import re


class BankDigestMismatch(ValueError):
    """A registered bank was readable but its bytes did not match the host pin."""

    route = None


class BankNotFound(ValueError):
    """The local host could not open a missing voicebank file."""


def _unique(pairs):
    result = {}
    for key,value in pairs:
        if key in result:
            raise ValueError("duplicate voicebank key")
        result[key] = value
    return result


def load_bank(path, expected):
    """Verify and parse a single byte snapshot. Never resolve resource paths from JSON."""
    if not isinstance(expected,str) or not re.fullmatch("[0-9a-f]{64}",expected):
        raise ValueError("invalid voicebank digest")
    try:
        with Path(path).open("rb") as stream:
            raw = stream.read(16385)
    except FileNotFoundError as exc:
        raise BankNotFound("voicebank unavailable") from exc
    except OSError as exc:
        raise ValueError("voicebank unavailable") from exc
    if len(raw)>16384:
        raise ValueError("voicebank too large")
    digest = sha256(raw).hexdigest()
    if digest != expected:
        raise BankDigestMismatch("voicebank digest mismatch")
    try:
        doc = json.loads(raw.decode("utf-8"),object_pairs_hook=_unique)
    except (UnicodeError,json.JSONDecodeError,RecursionError) as exc:
        raise ValueError("invalid voicebank JSON") from exc
    if (not isinstance(doc,dict) or set(doc) != {"format","singer","voicebank","vowelsHz"}
            or doc["format"] != "formant-bank/1"):
        raise ValueError("unsupported voicebank")
    for field in ("singer","voicebank"):
        record = doc[field]
        if (not isinstance(record,dict) or set(record) != {"id","version"}
                or any(not isinstance(v,str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,95}",v)
                       for v in record.values())):
            raise ValueError("invalid voicebank identity")
    table = doc["vowelsHz"]
    order = "aiueoɯɑyɛ"
    if not isinstance(table,dict) or not set("aiueo") <= set(table) <= set(order):
        raise ValueError("invalid vowel inventory")
    for values in table.values():
        if (not isinstance(values,list) or len(values)!=3
                or any(type(v) is not int for v in values)
                or not 180 <= values[0] <= 1100 or not 550 <= values[1] <= 3300
                or not 1600 <= values[2] <= 4500
                or min(values[1]-values[0],values[2]-values[1]) < 100):
            raise ValueError("invalid vowel frequencies")
    canonical = json.dumps(table,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()
    binding = dict(format="offline-singer/1",singer=dict(doc["singer"],sha256=sha256(canonical).hexdigest()),
                   model=None,voicebank=dict(doc["voicebank"],sha256=digest))
    return {s:tuple(table[s]) for s in order if s in table},binding
