"""Small pronunciation candidate trial. No edits to timed performances or source bytes."""
from copy import deepcopy
import hashlib
import json

# Complete units only. This is a fixture dictionary, not a general G2P engine.
READINGS = {("ja", "す"): ["s", "ɯ"], ("ja", "ス"): ["s", "ɯ"],
            ("ja", "さ"): ["s", "a"], ("ja", "うた"): ["ɯ", "t", "a"],
            ("en", "see"): ["s", "i"], ("en", "ah"): ["ɑ"],
            ("es", "sí"): ["s", "i"], ("es", "mi"): ["m", "i"]}
EXTRA_READINGS = {("ja", "し"): ["ɕ", "i"], ("ja", "ら"): ["ɾ", "a"],
                  ("en", "red"): ["ɹ", "ɛ", "d"], ("en", "sing"): ["s", "ɪ", "ŋ"],
                  ("es", "coro"): ["k", "o", "ɾ", "o"], ("es", "corro"): ["k", "o", "r", "o"]}
IPA_TO_X = {"s": "s", "a": "a", "i": "i", "ɯ": "M", "ɑ": "A", "t": "t", "m": "m", "n": "n", "e": "e", "o": "o",
            "u": "u", "y": "y", "ɛ": "E", "h": "h", "z": "z", "k": "k", "p": "p",
            "ɕ": "s\\", "ɸ": "p\\", "ç": "C", "ɾ": "4",
            "r": "r", "ɹ": "r\\", "ʃ": "S", "ʒ": "Z", "θ": "T", "ð": "D",
            "ɪ": "I", "ʊ": "U", "æ": "{", "ə": "@", "ʌ": "V", "ŋ": "N", "ɲ": "J",
            "b": "b", "d": "d", "f": "f", "v": "v", "l": "l", "w": "w", "j": "j",
            "x": "x", "ɣ": "G", "β": "B", "ɡ": "g"}
X_TO_IPA = {v:k for k,v in IPA_TO_X.items()}


def convert_tokens(variant, target):
    """Return a separate candidate and diagnostics. Never carry preference across alphabets."""
    tables = {("ipa", "xsampa"): IPA_TO_X, ("xsampa", "ipa"): X_TO_IPA}
    table = tables.get((variant["alphabet"], target))
    if table is None or "namespace" in variant:
        return None, [{"code": "unsupported-notation", "alphabet": variant["alphabet"], "target": target}]
    unknown = [{"code": "unmapped-token", "index": i, "symbol": symbol}
               for i,symbol in enumerate(variant["symbols"]) if symbol not in table]
    if unknown:
        return None, unknown
    result = {"alphabet": target, "symbols": [table[s] for s in variant["symbols"]]}
    if "language" in variant:
        result["language"] = variant["language"]
    return result, []


def fingerprint(value):
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False,
                     separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def locate(score, unit_id):
    hits = [u for u in score["lyrics"]["units"] if u["id"] == unit_id]
    if len(hits) != 1:
        raise ValueError("unit-not-unique")
    return hits[0]


def propose(score, unit_id, language, *, manual=None):
    """Return (copied score, separate origin record, diagnostics) for a valid Core score."""
    if not isinstance(language, str) or not language.strip():
        raise ValueError("language-required")
    result = deepcopy(score)
    unit = locate(result, unit_id)
    field = "pronunciation" if "pronunciation" in unit else "text"
    if manual is None:
        key = (language.lower(), unit[field])
        origin = "fixture-dictionary/1" if key in READINGS else "fixture-dictionary/2"
        symbols = READINGS.get(key) or EXTRA_READINGS.get(key)
        if symbols is None:
            return result, None, [{"code": "no-reading", "unitId": unit_id, "field": field}]
        variant = {"alphabet":"ipa", "language":language, "symbols":list(symbols)}
    else:
        if (not isinstance(manual, dict) or set(manual)-{"alphabet","symbols","namespace"}
                or manual.get("alphabet") not in ("ipa","xsampa","arpabet","other")
                or not isinstance(manual.get("symbols"),list) or not manual["symbols"]
                or not all(isinstance(s,str) and s.strip() for s in manual["symbols"])
                or (("namespace" in manual or manual["alphabet"]=="other")
                    and (not isinstance(manual.get("namespace"),str) or not manual["namespace"].strip()))):
            raise ValueError("invalid-manual-variant")
        variant = dict(deepcopy(manual), language=language)
    variants = unit.setdefault("phonetics", [])
    if any({k:v for k,v in item.items() if k!="preferred"} == variant for item in variants):
        return result, None, [{"code":"already-present", "unitId":unit_id}]
    issues = []
    if variants:
        issues.append({"code":"review-alternatives", "unitId":unit_id})
    for track in score["tracks"]:
        for clip in track["clips"]:
            for perf in clip.get("vocalPerformances",[]):
                ids = [p["id"] for p in perf.get("phonemeEvents",[]) if p["unitId"]==unit_id]
                if ids:
                    issues.append({"code":"timed-events-retained","voiceId":perf["voiceId"],
                                   "clipId":clip["id"],"eventIds":ids})
    variants.append(variant)
    audit = {"unitId":unit_id, "variantSha256":fingerprint(variant),
             "sourceObjectSha256":fingerprint(score), "resultObjectSha256":fingerprint(result),
             "origin":"manual" if manual is not None else origin,
             "inputField":None if manual is not None else field}
    return result, audit, issues


def _context(score, unit):
    phrase, = [p for p in score["lyrics"]["phrases"] if p["id"] == unit["phraseId"]]
    document, = [d for d in score["lyrics"]["documents"] if d["id"] == phrase["documentId"]]
    return (unit["text"], unit.get("pronunciation"), phrase["id"], phrase["text"],
            phrase.get("pronunciation"), document["id"], document.get("language"))


def _verified_variant(source, current, audit):
    if not isinstance(audit, dict) or not isinstance(audit.get("unitId"), str):
        return None, [{"code": "invalid-audit"}]
    uid = audit["unitId"]

    def refuse(code):
        return None, [{"code": code, "unitId": uid}]

    if fingerprint(source) != audit.get("sourceObjectSha256"):
        return refuse("source-mismatch")
    try:
        original, unit = locate(source, uid), locate(current, uid)
    except ValueError:
        return refuse("unit-not-unique")
    if _context(source, original) != _context(current, unit):
        return refuse("lyrics-changed")
    candidates = [v for v in unit.get("phonetics", [])
                  if fingerprint(v) == audit.get("variantSha256")]
    if len(candidates) != 1:
        return refuse("candidate-not-unique")
    variant, = candidates
    if "namespace" in variant or variant["alphabet"] not in ("ipa", "xsampa"):
        return refuse("unsupported-notation")
    if not variant.get("language"):
        return refuse("language-required")
    matches = [v for v in unit["phonetics"]
               if v["alphabet"] == variant["alphabet"] and "namespace" not in v
               and v.get("language", "").lower() == variant["language"].lower()
               and v["symbols"] == variant["symbols"]]
    if len(matches) != 1:
        return refuse("candidate-not-unique")
    manual = None
    if audit.get("origin") == "manual":
        manual = {k: variant[k] for k in ("alphabet", "symbols")}
    _, expected, _ = propose(source, uid, variant["language"], manual=manual)
    if audit != expected:
        return refuse("audit-mismatch")
    return variant, []


def recall(source, current, audit, inventory):
    """Recheck an explicit selection and build a receive.mjs request for the current score.

    source is the exact parsed input to propose, before the candidate was added.
    Both scores must be validated Core scores. An audit is not an authorization.
    """
    variant, issues = _verified_variant(source, current, audit)
    if issues:
        return None, issues
    return _request(audit["unitId"], variant, inventory)


def _request(uid, variant, inventory):
    if not isinstance(inventory, list) or not all(isinstance(s, str) and s.strip() for s in inventory):
        return None, [{"code": "invalid-inventory", "unitId": uid}]
    missing = [{"code": "unmapped-token", "unitId": uid, "index": i, "symbol": s}
               for i, s in enumerate(variant["symbols"]) if s not in inventory]
    if missing:
        return None, missing
    return dict(unitId=uid, language=variant["language"], alphabet=variant["alphabet"],
                symbols=list(variant["symbols"]), inventory=list(inventory)), []


def prepare_receiver(source, current, audit, alphabet, inventory):
    """Return (delivery score copy, request, issues) for an explicit singer inventory.

    The temporary variant is only for delivery. Preserve current and audit for editing.
    """
    variant, issues = _verified_variant(source, current, audit)
    if issues:
        return None, None, issues
    uid = audit["unitId"]
    if variant["alphabet"] != alphabet:
        variant, issues = convert_tokens(variant, alphabet)
        if issues:
            return None, None, [dict(issue, unitId=uid) for issue in issues]
    request, issues = _request(uid, variant, inventory)
    if issues:
        return None, None, issues
    delivery = deepcopy(current)
    variants = locate(delivery, uid)["phonetics"]
    matches = [v for v in variants if v["alphabet"] == alphabet and "namespace" not in v
               and v.get("language", "").lower() == variant["language"].lower()
               and v["symbols"] == variant["symbols"]]
    if len(matches) > 1:
        return None, None, [{"code": "candidate-not-unique", "unitId": uid}]
    if not matches:
        variants.append(variant)
    return delivery, request, []
