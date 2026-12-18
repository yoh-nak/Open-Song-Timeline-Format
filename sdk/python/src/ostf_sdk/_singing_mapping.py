"""Optional host-side IPA substitutions. The source score and wire schema stay unchanged."""
import json

from ._offline_singing import _require


def _read_map(data):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            _require(key not in result, "duplicate mapping key: " + key)
            result[key] = value
        return result

    _require(len(data) <= 65536, "mapping file too large")
    config = json.loads(data, object_pairs_hook=unique)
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


def _map_phones(request, caps, rules):
    """Project explicit timed events without editing units or inferring a language."""
    engine = caps["engineId"]
    inventory = set(caps["supportedIPA"])
    units = {u["id"]: u for u in request["units"]}
    mapped, decisions = [], []
    for event in request["phonemes"]:
        src = event["symbol"]
        emitted = src
        language = None
        reason = "unsupported-alphabet"
        if event["alphabet"] == "ipa":
            variants = [v for v in units[event["unit_id"]].get("phonetics", [])
                        if v["alphabet"] == "ipa"]
            languages = {v.get("language") for v in variants}
            if len(languages) == 1 and any(src in v["symbols"] for v in variants):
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
                              alphabet=event["alphabet"], source=src, requested=emitted,
                              action=reason, startFrame=event["startFrame"], endFrame=event["endFrame"]))
    return dict(request, phonemes=mapped), decisions
