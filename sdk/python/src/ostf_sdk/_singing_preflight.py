"""Group unresolved engine input by lyric unit without changing the requested phones."""
from collections import Counter

from ._offline_singing import _HOLD_VOWELS


def _alternatives(variants, language, source, inventory):
    """Suggest only unambiguous complete IPA rows compatible with the source timing."""
    if not language or any(e["alphabet"] != "ipa" or e.get("namespace") is not None for e in source):
        return []
    counts = Counter(tuple(v["symbols"]) for v in variants if v.get("language") == language)
    original = [e["symbol"] for e in source]
    return [list(seq) for seq, count in counts.items()
            if count == 1 and len(seq) == len(original) and inventory.issuperset(seq)
            and all(a == b or (a in _HOLD_VOWELS and b in _HOLD_VOWELS)
                    for a, b in zip(original, seq))]


def _phoneme_issues(request, job, choices, holds):
    if not job["unsupported"]:
        return []
    voice = job["voice"]["id"]
    units = {u["id"]: u for u in request["units"]}
    missing = {item["eventId"] for item in job["unsupported"]}
    inventory = set(job["capabilities"]["supportedIPA"])
    origins = {part: hold["sourceEventId"] for hold in holds for part in hold["eventIds"]}
    sources = {}
    for event in request["phonemes"]:
        original = origins.get(event["id"], event["id"])
        sources.setdefault(event["unit_id"], {}).setdefault(original, event)

    groups = {}
    for event in job["phonemes"]:
        if event["id"] not in missing:
            continue
        key = event["unit_id"]
        choice = choices.get((voice, key))
        retimed = bool(choice and choice.replacement)
        if key not in groups:
            unit = units[key]
            variants = [v for v in unit.get("phonetics", [])
                        if v["alphabet"] == "ipa" and "namespace" not in v]
            languages = {v.get("language") for v in variants}
            language = choice.language if choice else next(iter(languages)) if len(languages) == 1 else None
            source = list(sources[key].values())
            groups[key] = dict(unitId=key, text=unit.get("text"), pronunciation=unit.get("pronunciation"),
                               language=language, sourceEventIds=list(sources[key]),
                               sourceSymbols=[e["symbol"] for e in source],
                               alternatives=[] if retimed else _alternatives(variants, language, source, inventory),
                               events=[])
        groups[key]["events"].append(dict(
            eventId=event["id"], sourceEventId=None if retimed else origins.get(event["id"], event["id"]),
            noteId=event["resolvedNoteId"], alphabet=event["alphabet"], symbol=event["symbol"],
            startTick=event["start_tick"], endTick=event["end_tick"],
            startFrame=event["startFrame"], endFrame=event["endFrame"]))
    return list(groups.values())
