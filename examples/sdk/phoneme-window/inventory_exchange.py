"""Host-side, reversible timed IPA exchange. Requires a validated host inventory pin."""
from collections import defaultdict
from hashlib import sha256
import json

from candidates import fingerprint
from ostf_sdk import validate_core_vocal_references


def _index(table, binding, pin):
    from negotiate import _check_singer

    if not isinstance(table, dict) or set(table) != {
            "format", "namespace", "version", "singerBinding", "entries"}:
        raise ValueError("invalid-inventory")
    if fingerprint(table) != pin:
        raise ValueError("inventory-content-mismatch")
    if (table["format"] != "offline-inventory/1"
            or not isinstance(table["entries"], list) or not table["entries"]
            or not all(isinstance(table[k], str) and table[k].strip() and "@" not in table[k]
                       for k in ("namespace", "version"))):
        raise ValueError("invalid-inventory")
    _check_singer("inventory", binding, table)
    forward, reverse = defaultdict(set), defaultdict(set)
    for row in table["entries"]:
        if (not isinstance(row, dict) or set(row) != {"language", "ipa", "token"}
                or not all(isinstance(s, str) and s.strip() for s in row.values())):
            raise ValueError("invalid-inventory-entry")
        lang, ipa, token = row["language"], row["ipa"], row["token"]
        forward[lang, ipa].add(token)
        reverse[lang, token].add(ipa)
    return table["namespace"] + "@" + table["version"], forward, reverse


def exchange(source, tables, bindings, pins, *, to_ipa, receipt=None):
    """Return (projected bytes or None, audit). Never change lyric candidates or timing."""
    if type(to_ipa) is not bool or not tables or set(tables) != set(bindings) or set(pins) != set(tables):
        raise ValueError("invalid-inventory-selection")
    validate_core_vocal_references(source, 1048576)
    score = json.loads(source)
    issues, indices = [], {}
    audit = dict(sourceSha256=sha256(source).hexdigest(), inventoryPins=dict(pins),
                 toIPA=to_ipa, diagnostics=issues)
    if receipt is not None:
        if not to_ipa or not isinstance(receipt, dict):
            raise ValueError("expected-export-receipt")
        if (receipt.get("toIPA") is not False or receipt.get("diagnostics") != []
                or receipt.get("inventoryPins") != pins
                or receipt.get("resultSha256") != audit["sourceSha256"]):
            issues.append(dict(code="stale-inventory-export"))
            return None, audit
    for voice, table in tables.items():
        try:
            indices[voice] = _index(table, bindings[voice], pins[voice])
        except ValueError as exc:
            issues.append(dict(voiceId=voice, code=getattr(exc, "report", {}).get("code", str(exc))))
    if issues:
        return None, audit

    languages = {}
    for unit in score["lyrics"]["units"]:
        labels = {v.get("language") for v in unit.get("phonetics", [])}
        if len(labels) == 1 and None not in labels:
            languages[unit["id"]] = next(iter(labels))

    seen = set()
    for track in score["tracks"]:
        for clip in track["clips"]:
            for perf in clip.get("vocalPerformances", []):
                voice = perf["voiceId"]
                for e in perf.get("phonemeEvents", []):
                    seen.add(voice)
                    lang, symbol = languages.get(e["unitId"]), e["symbol"]
                    context = dict(trackId=track["id"], clipId=clip["id"], voiceId=voice,
                                   performanceId=perf["id"], eventId=e["id"], unitId=e["unitId"],
                                   language=lang, symbol=symbol)
                    if voice not in indices:
                        issues.append(dict(context, code="missing-inventory"))
                        continue
                    ns, forward, reverse = indices[voice]
                    lookup, inverse = (reverse, forward) if to_ipa else (forward, reverse)
                    matches = lookup.get((lang, symbol), set())
                    if not lang:
                        code = "unresolved-language"
                    elif (e["alphabet"] != ("other" if to_ipa else "ipa")
                          or (e.get("namespace") != ns if to_ipa else "namespace" in e)):
                        code = "unexpected-notation"
                    elif not matches:
                        code = "unmapped-token"
                    elif len(matches) != 1:
                        code = "ambiguous-token"
                    else:
                        target = next(iter(matches))
                        if len(inverse[lang, target]) == 1:
                            e.update(symbol=target, alphabet="ipa" if to_ipa else "other")
                            if to_ipa:
                                del e["namespace"]
                            else:
                                e["namespace"] = ns
                            continue
                        code = "ambiguous-inverse"
                    issues.append(dict(context, code=code, expectedNamespace=ns))
    issues.extend(dict(voiceId=v, code="no-timed-events") for v in sorted(set(indices)-seen))
    if issues:
        return None, audit
    result = json.dumps(score, ensure_ascii=False, allow_nan=False).encode()
    validate_core_vocal_references(result, 1048576)
    audit["resultSha256"] = sha256(result).hexdigest()
    return result, audit


def recall_timing(exported, edited, request, tables, bindings, pins, *, receipt):
    """Recreate an approved frame edit and accept only the matching external score."""
    from boundaries import adjust_boundaries, frame_boundaries

    if not isinstance(receipt, dict) or not isinstance(request, dict):
        raise ValueError("expected-export-receipt-and-frame-request")
    ipa, audit = exchange(exported, tables, bindings, pins, to_ipa=True, receipt=receipt)
    if ipa is None:
        return None, audit
    if request.get("sourceSha256") != audit["sourceSha256"]:
        raise ValueError("stale exported frame source")
    validate_core_vocal_references(edited, 1048576)
    changes, offsets = frame_boundaries(ipa, dict(request, sourceSha256=audit["resultSha256"]))
    revised, _ = adjust_boundaries(ipa, changes)
    expected, updated = exchange(revised, tables, bindings, pins, to_ipa=False)
    if expected is None:
        return None, updated
    # Compare every field, including unknown extensions. Do not equate true with 1.
    if fingerprint(json.loads(edited)) != fingerprint(json.loads(expected)):
        return None, dict(diagnostics=[dict(code="unexpected-inventory-edit")])
    updated["resultSha256"] = sha256(edited).hexdigest()
    return revised, dict(diagnostics=[], offsets=offsets, receipt=updated,
                         previousExportSha256=audit["sourceSha256"])


def render_timing(exported, edited, request, tables, bindings, pins, *, receipt,
                  dest, default, routes=None, reuse=None, language_policies=None):
    """Bounce a reviewed inventory edit using the host's verified per-voice cache."""
    from xsampa_host import render

    ipa, review = recall_timing(exported, edited, request, tables, bindings, pins,
                                receipt=receipt)
    if ipa is None:
        return None, review
    reports, notation = render(ipa, dest, default, routes, reuse=reuse,
                               start_frame=request.get("startFrame"),
                               singer_bindings=bindings, language_policies=language_policies)
    if reports is None:
        return None, dict(diagnostics=notation["diagnostics"], notation=notation)
    review["notation"] = notation
    return reports, review


def switch_inventory(exported, previous, selected, *, receipt):
    """Rebind timed events through IPA using independent old and new host inventories.

    Each selection is (tables, singer_bindings, pins). Return (bytes or None, audit).
    Only the successful target export supplies the next recall receipt.
    """
    if not isinstance(receipt, dict):
        raise ValueError("expected-export-receipt")
    ipa, read = exchange(exported, *previous, to_ipa=True, receipt=receipt)
    if ipa is None:
        return None, dict(stage="source", diagnostics=read["diagnostics"])
    data, write = exchange(ipa, *selected, to_ipa=False)
    if data is None:
        return None, dict(stage="target", diagnostics=write["diagnostics"])
    if read["resultSha256"] != write["sourceSha256"]:
        raise ValueError("inventory-bridge-mismatch")
    return data, dict(previousExportSha256=read["sourceSha256"],
                      changedVoices=sorted(v for v, pin in write["inventoryPins"].items()
                                           if read["inventoryPins"][v] != pin),
                      receipt=write, diagnostics=[])
