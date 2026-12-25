"""Optional host-side IPA substitutions. The source score and wire schema stay unchanged."""
from dataclasses import dataclass
import json

from ._offline_singing import _HOLD_VOWELS, _clock, _require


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
    held_origins: dict | None = None
    candidates: tuple = ()
    positions: dict | None = None


def _ranked_candidates(row, variants, label):
    """Accept only complete, explicitly authored, timing-compatible alternatives."""
    rows = row["candidates"]
    _require(isinstance(rows, list) and rows, "empty IPA candidates: " + label)
    seen = set()
    for symbols in rows:
        _require(isinstance(symbols, list) and len(symbols) == len(row["sourceSymbols"])
                 and all(isinstance(s, str) and s for s in symbols)
                 and tuple(symbols) not in seen, "invalid or duplicate IPA candidate: " + label)
        seen.add(tuple(symbols))
        _require(sum(v["symbols"] == symbols for v in variants) == 1,
                 "missing or ambiguous IPA candidate: " + label)
        _require(all(a == b or (a in _HOLD_VOWELS and b in _HOLD_VOWELS)
                     for a, b in zip(row["sourceSymbols"], symbols)),
                 "candidate must preserve consonants and vowel positions: " + label)
    return tuple(tuple(s) for s in rows)


def _melisma(request, group, row, symbols):
    """Keep every aligned note gate. Repeated token indices continue at a note edge."""
    timing = row["timing"]
    indices, owners = timing["symbolIndices"], timing["noteIds"]
    links = [a for a in request["alignments"] if row["unitId"] in a["unit_ids"]]
    _require(len(links) == 1 and len(links[0]["unit_ids"]) == 1, "expected one dedicated alignment")
    path = list(links[0]["note_ids"])
    notes = {n["id"]: n for n in request["notes"]}
    _require(len(path) >= 2 and all(k in notes for k in path)
             and all(notes[a]["endTick"] == notes[b]["startTick"] for a, b in zip(path, path[1:])),
             "melisma requires successive gapless notes")
    _require(isinstance(indices, list) and indices and all(type(i) is int for i in indices)
             and indices[0] == 0 and indices[-1] == len(symbols)-1
             and all(b-a in (0, 1) for a, b in zip(indices, indices[1:])),
             "expected ordered coverage of the selected IPA sequence")
    _require(isinstance(owners, list) and len(owners) == len(indices)
             and all(isinstance(k, str) for k in owners), "invalid note ownership")
    for i in range(1, len(indices)):
        _require(indices[i] != indices[i-1] or owners[i] != owners[i-1],
                 "a continuation must start on a new note")
    _require(all(e["note_id"] == e["resolvedNoteId"] for e in group), "explicit source note IDs required")
    return owners, indices, path, notes


def _check_gates(owners, ticks, path, notes):
    runs = [(owner, ticks[i]) for i, owner in enumerate(owners) if not i or owners[i-1] != owner]
    _require([k for k, _ in runs] == path and ticks[0] <= notes[path[0]]["startTick"]
             and ticks[-1] == notes[path[-1]]["endTick"]
             and all(t == notes[k]["startTick"] for k, t in runs[1:]),
             "phoneme ownership must preserve all aligned note boundaries")


def _retime(request, group, row, symbols, used, method, version):
    """Partition a contiguous source span in absolute score ticks."""
    timing = row["timing"]
    fields = {"sourceTicks", "ticks", "eventIds"}
    multi = version == "ipa-choice/3" and isinstance(timing, dict) and "noteIds" in timing
    if multi:
        fields.update(("noteIds", "symbolIndices"))
    _require(isinstance(timing, dict) and set(timing) == fields,
             "expected explicit source and replacement timing")
    source = [group[0]["start_tick"]] + [e["end_tick"] for e in group]
    _require(all(e["start_tick"] == t for e, t in zip(group, source)), "noncontiguous phonemes")
    source_notes = [e["resolvedNoteId"] for e in group]
    if multi:
        owners, indices, path, notes = _melisma(request, group, row, symbols)
        _check_gates(source_notes, source, path, notes)
        emitted = [symbols[i] for i in indices]
    else:
        _require(len(set(source_notes)) == 1, "timing needs contiguous events on one note")
        owners = [source_notes[0]] * len(symbols)
        emitted = symbols
    _require(timing["sourceTicks"] == source and all(type(t) is int for t in timing["sourceTicks"]),
             "stale source timing")
    ticks, ids = timing["ticks"], timing["eventIds"]
    _require(isinstance(ticks, list) and len(ticks) == len(emitted)+1
             and all(type(t) is int for t in ticks) and ticks[0] == source[0] and ticks[-1] == source[-1]
             and all(a < b for a, b in zip(ticks, ticks[1:])), "invalid replacement boundaries")
    if multi:
        _check_gates(owners, ticks, path, notes)
    _require(isinstance(ids, list) and len(ids) == len(emitted)
             and all(isinstance(i, str) and i and i.strip() == i for i in ids)
             and len(set(ids)) == len(ids) and used.isdisjoint(ids), "expected fresh event IDs")
    used.update(ids)
    frame = _clock({"ppq": request["ppq"], "timeline": {"tempoChanges": request["tempos"]}})
    frames = [frame(t) for t in ticks]
    _require(all(a < b for a, b in zip(frames, frames[1:])), "replacement collapses at PCM rate")
    events = []
    for i, symbol in enumerate(emitted):
        events.append(dict(group[0], id=ids[i], symbol=symbol, note_id=owners[i],
                           resolvedNoteId=owners[i], order=None,
                           clip_offset_tick=ticks[i]-request["clipStartTick"],
                           start_tick=ticks[i], end_tick=ticks[i+1],
                           startFrame=frames[i], endFrame=frames[i+1]))
    audit = dict(unitId=row["unitId"], sourceEventIds=row["eventIds"],
                 sourceSymbols=row["sourceSymbols"], sourceTicks=source, eventIds=ids,
                 selectedSymbols=symbols, ticks=ticks, frames=frames)
    if multi:
        audit.update(sourceNoteIds=source_notes, noteIds=owners, symbolIndices=indices)
    else:
        audit["noteId"] = owners[0]
    return _Choice(row["language"], method, dict(zip(ids, emitted)), events, audit)


def _choices(requests, data, expansions=None):
    """Resolve a voice/unit to an authored IPA sequence before contacting engines."""
    return _resolve_choices(requests, _read_policy(data), expansions)


def _resolve_choices(requests, config, expansions):
    _require(isinstance(config, dict) and set(config) == {"format", "choices"}
             and config["format"] in ("ipa-choice/1", "ipa-choice/2", "ipa-choice/3", "ipa-choice/4", "ipa-choice/5")
             and isinstance(config["choices"], list), "expected ipa-choice/1 through /5")
    # Versions 4 and 5 address the authored sequence, before the host partitions vowels.
    origins = {}
    if config["format"] in ("ipa-choice/4", "ipa-choice/5"):
        for voice, holds in (expansions or {}).items():
            for hold in holds:
                for part in hold["eventIds"]:
                    origins[voice, part] = hold["sourceEventId"]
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
        if config["format"] in ("ipa-choice/2", "ipa-choice/3") and isinstance(row, dict) and "timing" in row:
            fields.add("timing")
        ranked = config["format"] == "ipa-choice/5"
        allowed = (fields | {"candidates"},) if ranked else (fields, fields | {"symbols"})
        _require(isinstance(row, dict) and set(row) in allowed
                 and all(isinstance(row[k], str) and row[k] for k in ("voiceId", "unitId", "language")),
                 "invalid IPA choice")
        key = row["voiceId"], row["unitId"]
        label = "/".join(key)
        _require(key in events and key not in resolved, "missing or duplicate voice/unit: " + label)
        group = events[key]
        source = {}
        for event in group:
            origin = origins.get((key[0], event["id"]), event["id"])
            source.setdefault(origin, []).append(event)
        _require(row["eventIds"] == list(source)
                 and row["sourceSymbols"] == [parts[0]["symbol"] for parts in source.values()]
                 and all(e["alphabet"] == "ipa" and e.get("namespace") is None for e in group),
                 "stale or non-IPA event sequence: " + label)
        variants = [v for v in units[key].get("phonetics", []) if v["alphabet"] == "ipa"
                    and v.get("language") == row["language"] and "namespace" not in v]
        candidates = ()
        preferred = [v for v in variants if v.get("preferred") is True]
        _require(len(preferred) <= 1, "multiple preferred variants: " + label)
        if ranked:
            candidates = _ranked_candidates(row, variants, label)
            method = "ranked"
        elif "symbols" in row:
            variants = [v for v in variants if v["symbols"] == row["symbols"]]
            method = "explicit"
        elif preferred:
            variants = preferred
            method = "preferred"
        else:
            method = "unique"
        _require(ranked or len(variants) == 1, "missing or ambiguous IPA variant: " + label)
        symbols = list(candidates[0]) if ranked else variants[0]["symbols"]
        _require(isinstance(symbols, list) and symbols and ("timing" in row or len(symbols) == len(source))
                 and all(isinstance(s, str) and s for s in symbols),
                 "IPA choice needs different timing: " + label)
        if "timing" in row:
            resolved[key] = _retime(by_voice[key[0]], group, row, symbols, used, method, config["format"])
        else:
            selected = {}
            held = {}
            positions = {}
            for index, (parts, symbol) in enumerate(zip(source.values(), symbols)):
                _require(len(parts) == 1 or symbol in _HOLD_VOWELS, "invalid held vowel: " + label)
                for part in parts:
                    selected[part["id"]] = symbol
                    if ranked:
                        positions[part["id"]] = index
                    if len(parts) > 1:
                        held[part["id"]] = origins[key[0], part["id"]]
            resolved[key] = _Choice(row["language"], method, selected, held_origins=held,
                                    candidates=candidates, positions=positions)
    return resolved


def _voice_choices(requests, policies, expansions):
    """Bind one ranked policy to each named voice before contacting any engine."""
    voices = {r["voice"]["id"] for r in requests}
    resolved = {}
    for voice, data in policies.items():
        _require(voice in voices, "unknown IPA policy voice: " + voice)
        config = _read_policy(data)
        _require(isinstance(config, dict) and config.get("format") == "ipa-choice/5"
                 and isinstance(config.get("choices"), list) and config["choices"]
                 and all(isinstance(row, dict) and row.get("voiceId") == voice for row in config["choices"]),
                 "expected nonempty ipa-choice/5 for voice: " + voice)
        resolved.update(_resolve_choices(requests, config, expansions))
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


def _map_phones(request, caps, rules, choices=None, candidate_audit=None, *, language_inventory=None):
    """Project explicit timed events without editing units or inferring a language."""
    engine = caps["engineId"]
    inventory = set(caps["supportedIPA"])
    units = {u["id"]: u for u in request["units"]}
    # Resolve once per voice/unit. Never splice tokens from different candidates.
    choices = choices or {}
    ranks = {}
    for (voice, unit), choice in choices.items():
        if voice != request["voice"]["id"] or not choice.candidates:
            continue
        options = []
        allowed = language_inventory.get(choice.language, ()) if language_inventory is not None else None
        for rank, seq in enumerate(choice.candidates, 1):
            missing = list(dict.fromkeys(s for s in seq if s not in inventory))
            restricted = [] if allowed is None else list(dict.fromkeys(s for s in seq if s not in allowed))
            if not missing and not restricted:
                ranks.setdefault(unit, rank)
            if candidate_audit is not None:
                option = dict(rank=rank, symbols=list(seq), missingIPA=missing)
                if allowed is not None:
                    option["missingLanguageIPA"] = restricted
                options.append(option)
        ranks.setdefault(unit, None)
        if candidate_audit is not None:
            candidate_audit.append(dict(unitId=unit, language=choice.language,
                                        candidateRank=ranks[unit], candidates=options))
    mapped, decisions = [], []
    for event, selection in _selected_events(request, choices):
        src = selection.symbols[event["id"]] if selection else event["symbol"]
        if selection and selection.candidates:
            rank = ranks[event["unit_id"]]
            if rank is not None:
                src = selection.candidates[rank - 1][selection.positions[event["id"]]]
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
            if selection.candidates:
                _require(src == emitted or (src in _HOLD_VOWELS and emitted in _HOLD_VOWELS),
                         "ranked IPA rule must preserve consonants and vowel positions")
                decisions[-1].update(firstChoice=selection.symbols[event["id"]], candidateRank=rank,
                                     selection="ranked" if rank is not None else "fallback-primary")
            if selection.held_origins and event["id"] in selection.held_origins:
                _require(emitted in _HOLD_VOWELS, "IPA rule must preserve a held vowel")
                decisions[-1]["sourceEventId"] = selection.held_origins[event["id"]]
            if selection.replacement:
                # A partition has no one-to-one source symbol. See timingChanges.
                decisions[-1]["source"] = None
    return dict(request, phonemes=mapped), decisions
