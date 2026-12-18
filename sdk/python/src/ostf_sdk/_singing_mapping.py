"""Optional host-side IPA substitutions. The source score and wire schema stay unchanged."""
import json

from ._offline_singing import _require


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


def _choices(requests, data):
    """Resolve a voice/unit to an authored IPA sequence before contacting engines."""
    config = _read_policy(data)
    _require(isinstance(config, dict) and set(config) == {"format", "choices"}
             and config["format"] == "ipa-choice/1" and isinstance(config["choices"], list),
             "expected ipa-choice/1")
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
        _require(isinstance(symbols, list) and len(symbols) == len(group)
                 and all(isinstance(s, str) and s for s in symbols),
                 "IPA choice needs different timing: " + label)
        resolved[key] = {e["id"]: (row["language"], s, method) for e, s in zip(group, symbols)}
    return resolved


def _map_phones(request, caps, rules, choices=None):
    """Project explicit timed events without editing units or inferring a language."""
    engine = caps["engineId"]
    inventory = set(caps["supportedIPA"])
    units = {u["id"]: u for u in request["units"]}
    mapped, decisions = [], []
    for event in request["phonemes"]:
        key = request["voice"]["id"], event["unit_id"]
        selection = (choices or {}).get(key, {}).get(event["id"])
        src = selection[1] if selection else event["symbol"]
        emitted = src
        language = None
        reason = "unsupported-alphabet"
        if event["alphabet"] == "ipa":
            variants = [v for v in units[event["unit_id"]].get("phonetics", [])
                        if v["alphabet"] == "ipa"]
            languages = {v.get("language") for v in variants}
            if selection:
                language = selection[0]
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
            decisions[-1].update(selected=src, selection=selection[2])
    return dict(request, phonemes=mapped), decisions
