"""Shared Core bindings for aligned MusicXML parts. No hidden source payload."""

from decimal import Decimal, InvalidOperation
import json

from . import SdkError
from ._core_references import _inspect_notation
from ._json import parse_json
from ._notation_melody import _LIMIT

_MAX_PARTS = 8
_COLLECTIONS = ("parts", "staves", "voices", "measures", "events", "spans", "attributeChanges", "lyrics")
_IDS = {"id", "partId", "staffId", "defaultStaffId", "voiceId", "measureId", "eventId", "eventIds", "chordGroup",
        "soundSlotId", "documentId", "phraseId", "trackId", "noteIds", "unitIds"}


def _check(ok):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected 2–8 aligned MusicXML parts with intact part bindings.")


def _bind(value, prefix, remove=False, field=None):
    if isinstance(value, list):
        return [_bind(v, prefix, remove, field) for v in value]
    if isinstance(value, dict):
        return {k: _bind(v, prefix, remove, k) for k, v in value.items()}
    if field in _IDS:
        _check(isinstance(value, str) and (not remove or value.startswith(prefix)))
        return value[len(prefix):] if remove else prefix + value
    return value


def _encode(score):
    # Preserve the exact decimal tempo token. No other fractional JSON numbers
    # occur in the generated profile (durations are rational objects).
    tempo = score["timeline"]["tempoChanges"][0]["bpm"]
    _check(type(tempo) in (int, Decimal) and 0 < tempo <= 1000 and Decimal(tempo).as_tuple().exponent >= -6)
    item = dict(score, timeline=dict(score["timeline"], tempoChanges=[{"at": 0, "bpm": 120}]))
    _check(type(score["timeline"]["tempoChanges"][0].get("at")) is int)
    _check(score["timeline"]["tempoChanges"] == [{"at": 0, "bpm": tempo}])
    raw = json.dumps(item, separators=(",", ":")).replace('"bpm":120', '"bpm":' + format(Decimal(tempo), "f"), 1).encode()
    if len(raw) > _LIMIT:
        raise SdkError("SDK.RESOURCE_LIMIT", "MusicXML score exceeds 1 MiB.")
    return raw


def _combine(scores):
    _check(2 <= len(scores) <= _MAX_PARTS)
    combined = dict(scores[0], tracks=[], notation={"profileVersion": "1.0.0", "id": "notation"})
    combined["lyrics"] = {}
    combined["soundSlots"] = []
    reserved = {f"P{i+1}" for i in range(len(scores))}
    for index, score in enumerate(scores):
        _check(score["timeline"] == combined["timeline"] and score["song"] == combined["song"])
        prefix = f"p{index + 1}:"
        for field, rows in score["lyrics"].items():
            combined["lyrics"].setdefault(field, []).extend(_bind(rows, prefix))
        notation = score["notation"]
        _check(len(notation["parts"]) == 1)
        # Sound slots are local to a track's score. Instrument IDs are XML IDs
        # shared across the document and must remain unique without a prefix.
        combined["soundSlots"].extend(_bind(score["soundSlots"], prefix))
        for item in notation.get("instruments", []):
            _check(item["id"] not in reserved)
            reserved.add(item["id"])
            combined["notation"].setdefault("instruments", []).append(item)
        for field in _COLLECTIONS:
            if field in notation:
                combined["notation"].setdefault(field, []).extend(_bind(notation[field], prefix))
        combined["notation"]["parts"][-1]["order"] = index
        combined["tracks"].extend(_bind(score["tracks"], prefix))
    return combined


def _join_scores(parts):
    scores = [json.loads(data, parse_float=Decimal) for data in parts]
    raw = _encode(_combine(scores))
    _inspect_notation(parse_json(raw))
    return raw


def _split_scores(data):
    checked = parse_json(bytes(data))
    try:
        score = json.loads(data, parse_float=Decimal)
        notation = score["notation"]
        count = len(notation["parts"])
        if count == 1:
            return [data]
        _check(2 <= count <= _MAX_PARTS)
        _inspect_notation(checked)
        parts = []
        for i in range(count):
            prefix = f"p{i + 1}:"

            def select(rows):
                return [_bind(r, prefix, True) for r in rows if r["id"].startswith(prefix)]

            local = {"profileVersion": "1.0.0", "id": "notation"}
            for field in _COLLECTIONS:
                rows = select(notation.get(field, []))
                if rows or field not in ("attributeChanges", "lyrics"):
                    local[field] = rows
            local["parts"][0]["order"] = 0
            ids = local["parts"][0].get("instrumentIds")
            if ids:
                _check(isinstance(ids, list) and len(ids) <= 128)
                local["instruments"] = [item for item in notation.get("instruments", []) if item["id"] in ids]
                _check([item["id"] for item in local["instruments"]] == ids)
            lyrics = {k: select(rows) for k, rows in score["lyrics"].items()}
            if not lyrics.get("voices"):
                lyrics.pop("voices", None)
            parts.append(dict(score, tracks=select(score["tracks"]), notation=local, lyrics=lyrics,
                              soundSlots=select(score["soundSlots"])))
        # Detect stray objects, unknown collections, reordered lanes and changed
        # part order before the per-part authoring validator checks each score.
        _check(_encode(_combine(parts)) == _encode(score))
        return [_encode(part) for part in parts]
    except (AttributeError, KeyError, IndexError, ValueError, InvalidOperation, TypeError, RecursionError):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Invalid MusicXML score bindings.") from None
