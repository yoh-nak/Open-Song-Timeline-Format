"""Copy a valid Core score and transcribe selected timed events one for one."""
from copy import deepcopy

from candidates import convert_tokens


def transcribe(score, unit_ids, source, target):
    """Return (score copy, []) or (None, diagnostics). No ordering or timing inference."""
    if (source, target) not in (("ipa", "xsampa"), ("xsampa", "ipa")):
        raise ValueError("unsupported-notation-pair")
    if (not isinstance(unit_ids, list) or not unit_ids
            or not all(isinstance(x, str) and x.strip() for x in unit_ids)
            or len(set(unit_ids)) != len(unit_ids)):
        raise ValueError("expected-distinct-unit-ids")
    result = deepcopy(score)
    seen = set()
    selected = set(unit_ids)
    diagnostics = []
    for track in result["tracks"]:
        for clip in track["clips"]:
            for perf in clip.get("vocalPerformances", []):
                for event in perf.get("phonemeEvents", []):
                    unit = event["unitId"]
                    if unit not in selected:
                        continue
                    seen.add(unit)
                    token = {"alphabet": event["alphabet"], "symbols": [event["symbol"]]}
                    if "namespace" in event:
                        token["namespace"] = event["namespace"]
                    if event["alphabet"] != source:
                        errors = [{"code": "unexpected-source-alphabet"}]
                    else:
                        converted, errors = convert_tokens(token, target)
                    if errors:
                        diagnostics.append(dict(code=errors[0]["code"], unitId=unit,
                                                clipId=clip["id"], voiceId=perf["voiceId"],
                                                performanceId=perf["id"], eventId=event["id"],
                                                alphabet=event["alphabet"], symbol=event["symbol"],
                                                target=target))
                        continue
                    event["alphabet"] = target
                    event["symbol"], = converted["symbols"]
    diagnostics.extend({"code": "no-timed-events", "unitId": u} for u in unit_ids if u not in seen)
    return (None, diagnostics) if diagnostics else (result, [])
