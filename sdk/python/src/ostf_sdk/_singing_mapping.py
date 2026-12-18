"""Optional host-side IPA substitutions. The source score and wire schema stay unchanged."""
from dataclasses import dataclass
import json

from ._offline_singing import _clock, _require


def _read_policy(data):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            _require(key not in result, "duplicate mapping key: " + key)
            result[key] = value
        return result

    _require(len(data) <= 65536, "mapping file too large")
    return json.loads(data, object_pairs_hook=unique)


def _read_map(data):
    config = _read_policy(data)
    _require(isinstance(config, dict) and set(config) == {"format", "engines"}
             and config["format"] == "ipa-map/1" and isinstance(config["engines"], dict),
             "expected ipa-map/1")
    rules = {}
    for engine, rows in config["engines"].items():
        _require(engine and isinstance(rows, list), "invalid engine map")
        for row in rows:
            _require(isinstance(row, dict) and set(row) == {"language", "from", "to"}
                     and all(isinstance(v, str) and v and v.strip() == v for v in row.values()),
                     "invalid IPA rule")
            key = (engine, row["language"], row["from"])
            _require(key not in rules and row["from"] != row["to"], "duplicate or identity IPA rule")
            rules[key] = row["to"]
    return rules


@dataclass
class _Choice:
    language: str
    method: str
    symbols: dict
    replacement: list | None = None
    audit: dict | None = None


def _retime(request, group, row, symbols, used, method):
    """Partition one contiguous, single-note source span in absolute score ticks."""
    timing = row["timing"]
    _require(isinstance(timing, dict) and set(timing) == {"sourceTicks", "ticks", "eventIds"},
             "expected explicit source and replacement timing")
    source = [group[0]["start_tick"]] + [e["end_tick"] for e in group]
    note = group[0]["resolvedNoteId"]
    _require(all(e["resolvedNoteId"] == note and e["start_tick"] == t for e, t in zip(group, source)),
             "timing needs contiguous events on one note")
    _require(timing["sourceTicks"] == source and all(type(t) is int for t in timing["sourceTicks"]),
             "stale source timing")
    ticks, ids = timing["ticks"], timing["eventIds"]
    _require(isinstance(ticks, list) and len(ticks) == len(symbols)+1
             and all(type(t) is int for t in ticks) and ticks[0] == source[0] and ticks[-1] == source[-1]
             and all(a < b for a, b in zip(ticks, ticks[1:])), "invalid replacement boundaries")
    _require(isinstance(ids, list) and len(ids) == len(symbols)
             and all(isinstance(i, str) and i and i.strip() == i for i in ids)
             and len(set(ids)) == len(ids) and used.isdisjoint(ids), "expected fresh event IDs")
    used.update(ids)
    frame = _clock({"ppq": request["ppq"], "timeline": {"tempoChanges": request["tempos"]}})
    frames = [frame(t) for t in ticks]
    _require(all(a < b for a, b in zip(frames, frames[1:])), "replacement collapses at PCM rate")
    events = []
    for i, symbol in enumerate(symbols):
        events.append(dict(group[0], id=ids[i], symbol=symbol, note_id=note, order=None,
                           clip_offset_tick=ticks[i]-request["clipStartTick"],
                           start_tick=ticks[i], end_tick=ticks[i+1],
                           startFrame=frames[i], endFrame=frames[i+1]))
    audit = dict(unitId=row["unitId"], noteId=note, sourceEventIds=row["eventIds"],
                 sourceSymbols=row["sourceSymbols"], sourceTicks=source, eventIds=ids,
                 selectedSymbols=symbols, ticks=ticks, frames=frames)
    return _Choice(row["language"], method, dict(zip(ids, symbols)), events, audit)


def _choices(requests, data):
    """Resolve a voice/unit to an authored IPA sequence before contacting engines."""
    config = _read_policy(data)
    _require(isinstance(config, dict) and set(config) == {"format", "choices"}
             and config["format"] in ("ipa-choice/1", "ipa-choice/2") and isinstance(config["choices"], list),
             "expected ipa-choice/1 or ipa-choice/2")
    by_voice = {r["voice"]["id"]: r for r in requests}
    used = {e["id"] for r in requests for e in r["phonemes"]}
    units, events = {}, {}
    for request in requests:
        voice = request["voice"]["id"]
        for unit in request["units"]:
            units[voice, unit["id"]] = unit
        for event in request["phonemes"]:
            events.setdefault((voice, event["unit_id"]), []).append(event)
    resolved = {}
    for row in config["choices"]:
        fields = {"voiceId", "unitId", "language", "eventIds", "sourceSymbols"}
        if config["format"] == "ipa-choice/2" and isinstance(row, dict) and "timing" in row:
            fields.add("timing")
        _require(isinstance(row, dict) and set(row) in (fields, fields | {"symbols"})
                 and all(isinstance(row[k], str) and row[k] for k in ("voiceId", "unitId", "language")),
                 "invalid IPA choice")
        key = row["voiceId"], row["unitId"]
        label = "/".join(key)
        _require(key in events and key not in resolved, "missing or duplicate voice/unit: " + label)
        group = events[key]
        _require(row["eventIds"] == [e["id"] for e in group]
                 and row["sourceSymbols"] == [e["symbol"] for e in group]
                 and all(e["alphabet"] == "ipa" and e.get("namespace") is None for e in group),
                 "stale or non-IPA event sequence: " + label)
        variants = [v for v in units[key].get("phonetics", []) if v["alphabet"] == "ipa"
                    and v.get("language") == row["language"] and "namespace" not in v]
        preferred = [v for v in variants if v.get("preferred") is True]
        _require(len(preferred) <= 1, "multiple preferred variants: " + label)
        if "symbols" in row:
            variants = [v for v in variants if v["symbols"] == row["symbols"]]
            method = "explicit"
        elif preferred:
            variants = preferred
            method = "preferred"
        else:
            method = "unique"
        _require(len(variants) == 1, "missing or ambiguous IPA variant: " + label)
        symbols = variants[0]["symbols"]
        _require(isinstance(symbols, list) and symbols and ("timing" in row or len(symbols) == len(group))
                 and all(isinstance(s, str) and s for s in symbols),
                 "IPA choice needs different timing: " + label)
        if "timing" in row:
            resolved[key] = _retime(by_voice[key[0]], group, row, symbols, used, method)
        else:
            resolved[key] = _Choice(row["language"], method, dict(zip(row["eventIds"], symbols)))
    return resolved


def _selected_events(request, choices):
    emitted = set()
    for event in request["phonemes"]:
        key = request["voice"]["id"], event["unit_id"]
        selection = choices.get(key)
        if selection and selection.replacement:
            if key not in emitted:
                emitted.add(key)
                for replacement in selection.replacement:
                    yield replacement, selection
        else:
            yield event, selection


def _map_phones(request, caps, rules, choices=None):
    """Project explicit timed events without editing units or inferring a language."""
    engine = caps["engineId"]
    inventory = set(caps["supportedIPA"])
    units = {u["id"]: u for u in request["units"]}
    mapped, decisions = [], []
    for event, selection in _selected_events(request, choices or {}):
        src = selection.symbols[event["id"]] if selection else event["symbol"]
        emitted = src
        language = None
        reason = "unsupported-alphabet"
        if event["alphabet"] == "ipa":
            variants = [v for v in units[event["unit_id"]].get("phonetics", [])
                        if v["alphabet"] == "ipa"]
            languages = {v.get("language") for v in variants}
            if selection:
                language = selection.language
            elif len(languages) == 1 and any(src in v["symbols"] for v in variants):
                language = next(iter(languages))
            if src in inventory:
                reason = "native"
            elif not language:
                reason = "unresolved-language"
            elif event.get("namespace") is not None:
                reason = "namespaced-symbol"
            else:
                target = rules.get((engine, language, src))
                if target is None:
                    reason = "no-rule"
                else:
                    _require(target in inventory, f"{engine}: unavailable IPA target {target}")
                    emitted = target
                    reason = "approximation"
        mapped.append(dict(event, symbol=emitted))
        decisions.append(dict(eventId=event["id"], unitId=event["unit_id"],
                              noteId=event["resolvedNoteId"], language=language,
                              alphabet=event["alphabet"], source=event["symbol"], requested=emitted,
                              action=reason, startFrame=event["startFrame"], endFrame=event["endFrame"]))
        if selection:
            decisions[-1].update(selected=src, selection=selection.method)
            if selection.replacement:
                # A partition has no one-to-one source symbol. See timingChanges.
                decisions[-1]["source"] = None
    return dict(request, phonemes=mapped), decisions
