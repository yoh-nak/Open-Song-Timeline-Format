"""Group unresolved engine input by lyric unit without changing the requested phones."""
from collections import Counter
import hashlib

from ._offline_singing import _HOLD_VOWELS, _require
from ._singing_mapping import _read_policy, _resolve_choices
from ._singing_transport import _wire


def _alternatives(variants, language, source, inventory, choice):
    """Suggest only unambiguous complete IPA rows compatible with the source timing."""
    timing = choice.audit if choice and choice.replacement else None
    if timing and "symbolIndices" not in timing:
        return dict(alternatives=[], noAlternativeReason="explicit-timing", timingChange=timing)
    if any(e["alphabet"] != "ipa" or e.get("namespace") is not None for e in source):
        return dict(alternatives=[], noAlternativeReason="unsupported-source")
    if not language:
        return dict(alternatives=[], noAlternativeReason="unresolved-language")
    counts = Counter(tuple(v["symbols"]) for v in variants if v.get("language") == language)
    # Repeated indices expand a single authored vowel over multiple note gates.
    original = timing["selectedSymbols"] if timing else [e["symbol"] for e in source]
    rows = [list(seq) for seq, count in counts.items()
            if count == 1 and len(seq) == len(original) and inventory.issuperset(seq)
            and all(a == b or (a in _HOLD_VOWELS and b in _HOLD_VOWELS)
                    for a, b in zip(original, seq))]
    result = dict(alternatives=rows)
    if timing:
        result["timingChange"] = timing
    if not rows:
        result["noAlternativeReason"] = "no-compatible-variant"
    return result


def _phoneme_issues(request, job, choices, holds, *, language_inventory=None, language_issues=()):
    if not job["unsupported"] and not language_issues:
        return []
    voice = job["voice"]["id"]
    units = {u["id"]: u for u in request["units"]}
    missing = {item["eventId"] for item in job["unsupported"]}
    missing.update(item["eventId"] for item in language_issues)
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
                               events=[], **_alternatives(variants, language, source, inventory, choice))
            if language_inventory is not None:
                group = groups[key]
                allowed = language_inventory.get(language, ())
                offered = group["alternatives"]
                group["alternatives"] = [seq for seq in offered if all(s in allowed for s in seq)]
                if offered and not group["alternatives"]:
                    group["noAlternativeReason"] = "language-inventory"
            if retimed and "symbolIndices" in choice.audit:
                owners = set(choice.audit["noteIds"])
                groups[key]["notes"] = [n for n in job["notes"] if n["id"] in owners]
                groups[key]["pitchCurves"] = [c for c in job["pitchCurves"] if c["targetNoteId"] in owners]
        groups[key]["events"].append(dict(
            eventId=event["id"], sourceEventId=None if retimed else origins.get(event["id"], event["id"]),
            noteId=event["resolvedNoteId"], alphabet=event["alphabet"], symbol=event["symbol"],
            startTick=event["start_tick"], endTick=event["end_tick"],
            startFrame=event["startFrame"], endFrame=event["endFrame"]))
    for key, group in groups.items():
        if group["alternatives"]:
            # The original request ID already covers the score hash, engine capabilities,
            # projected events, pitch and PCM window. Include the offered choices as well.
            choice = choices.get((voice, key))
            context = dict(requestId=job["requestId"], issue=group,
                           candidates=choice.candidates if choice else ())
            group["selectionId"] = hashlib.sha256(_wire(context)).hexdigest()
    return list(groups.values())


class _SelectionError(ValueError):
    """A saved choice cannot be applied to the current preflight."""

    def __init__(self, message, conflicts=None):
        super().__init__(message)
        self.report = dict(code="invalid-ipa-selection", message=message)
        if conflicts:
            self.report["conflicts"] = conflicts


def _selection_recovery(jobs, decisions, submitted, conflicts):
    """Describe the current preflight without applying any part of a rejected batch."""
    invalid = {(c["voiceId"], c["unitId"]) for c in conflicts}
    reusable = {k: row for k, row in submitted.items() if k not in invalid}
    voices = []
    for (_, job), details in zip(jobs, decisions, strict=True):
        voice = job["voice"]["id"]
        pending = []
        for issue in details.get("phonemeIssues", []):
            key = voice, issue["unitId"]
            if key not in reusable:
                pending.append(dict(issue, selectionStatus="conflict" if key in invalid else "unselected"))
        if pending:
            voices.append(dict(voiceId=voice, engineId=job["capabilities"]["engineId"],
                               ppq=job["ppq"], pcm=job["pcm"], phonemeIssues=pending))
    return dict(format="offline-selection-recovery/1", sourceSha256=jobs[0][1]["sourceSha256"],
                reusableSelections=list(reusable.values()), voices=voices)


def _resolve_selections(data, requests, expansions, decisions, jobs):
    """Validate the entire batch against fresh issues before changing any jobs."""
    try:
        config = _read_policy(data)
        _require(isinstance(config, dict) and set(config) == {"format", "selections"}
                 and config["format"] == "offline-selection/1"
                 and isinstance(config["selections"], list) and config["selections"],
                 "expected nonempty offline-selection/1")
        current = {(req["voice"]["id"], issue["unitId"]): issue
                   for req, details in zip(requests, decisions, strict=True)
                   for issue in details.get("phonemeIssues", [])}
        rows, timed, accepted, conflicts = [], [], {}, []
        for item in config["selections"]:
            _require(isinstance(item, dict) and set(item) == {"voiceId", "unitId", "selectionId", "symbols"}
                     and all(isinstance(item[k], str) and item[k] for k in ("voiceId", "unitId", "selectionId")),
                     "invalid IPA selection")
            key = item["voiceId"], item["unitId"]
            issue = current.get(key)
            _require(key not in accepted, "duplicate selection: " + "/".join(key))
            accepted[key] = item
            if issue is None:
                reason = "no-current-issue"
            elif issue.get("selectionId") != item["selectionId"]:
                reason = "selection-changed"
            elif item["symbols"] not in issue["alternatives"]:
                reason = "symbols-unavailable"
            else:
                reason = None
            if reason:
                conflicts.append(dict(voiceId=key[0], unitId=key[1], reason=reason))
                continue
            row = dict(voiceId=key[0], unitId=key[1], language=issue["language"],
                       eventIds=issue["sourceEventIds"], sourceSymbols=issue["sourceSymbols"],
                       symbols=item["symbols"])
            if "timingChange" in issue:
                # Never accept replacement clocks or note assignments from the selection file.
                row["timing"] = {k: issue["timingChange"][k] for k in
                                 ("sourceTicks", "ticks", "eventIds", "noteIds", "symbolIndices")}
                timed.append(row)
            else:
                rows.append(row)
        if conflicts:
            error = _SelectionError("stale or unavailable selections", conflicts)
            error.report["recovery"] = _selection_recovery(jobs, decisions, accepted, conflicts)
            raise error
        overrides = _resolve_choices(requests, dict(format="ipa-choice/4", choices=rows), expansions)
        if timed:
            overrides.update(_resolve_choices(requests, dict(format="ipa-choice/3", choices=timed), expansions))
        return overrides, accepted
    except _SelectionError:
        raise
    except ValueError as exc:
        raise _SelectionError(str(exc)) from exc
