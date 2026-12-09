"""Validate offered effect factories and prepare a revision-bound insertion."""

from ostf_sdk import parse_draft_tool_proposal_request
from ostf_sdk._tool_global_inventory import _integer


EFFECT_INSERT_OPERATION = "insert-effect"
EFFECT_INSERT_TARGET = "effect-chain"
FORMATS = {"vst3", "clap", "au", "portable-dsp"}


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _identity(value):
    return (isinstance(value, dict) and isinstance(value.get("format"), str)
            and value["format"] in FORMATS and _text(value.get("pluginId")))


def public_effect_candidates(offer):
    """Project only public identity and display fields from a trusted host offer."""
    if (not isinstance(offer, dict) or not _integer(offer.get("catalogRevision"), 1)
            or not isinstance(offer.get("effects"), list) or len(offer["effects"]) > 256):
        return None
    seen = set()
    candidates = []
    for row in offer["effects"]:
        if not _identity(row) or not _text(row.get("displayName")):
            return None
        pair = (row["format"], row["pluginId"])
        if pair in seen:
            return None
        seen.add(pair)
        candidates.append({key: row[key] for key in ("format", "pluginId", "displayName")})
    return {"catalogRevision": int(offer["catalogRevision"]), "effects": candidates}


def read_effect_insert(source):
    request = parse_draft_tool_proposal_request(source)
    fields = request["input"]
    if (request["revision"] != 1 or request["operation"] != EFFECT_INSERT_OPERATION
            or request["target"] != EFFECT_INSERT_TARGET or not isinstance(fields, dict)
            or fields.keys() != {"projectId", "projectRevision", "catalogRevision", "trackId", "before",
                                 "plugin", "afterInstanceId"}):
        return None
    before, anchor, plugin = fields["before"], fields["afterInstanceId"], fields["plugin"]
    if (not _text(fields["projectId"]) or not _text(fields["trackId"])
            or not all(_integer(fields[key], 1) for key in ("projectRevision", "catalogRevision"))
            or not isinstance(before, list) or len(before) >= 256 or not all(map(_text, before))
            or len(set(before)) != len(before) or (anchor is not None and not _text(anchor))
            or not _identity(plugin) or plugin.keys() != {"format", "pluginId"}):
        return None
    return {**fields, "projectRevision": int(fields["projectRevision"]), "catalogRevision": int(fields["catalogRevision"])}


def preview_effect_insert(chain, offer, request):
    if chain["projectId"] != request["projectId"]:
        return {"status": "wrong-target"}
    current = [effect["instanceId"] for effect in chain["effects"]]
    if (chain["projectRevision"] != request["projectRevision"] or offer["catalogRevision"] != request["catalogRevision"]
            or current != request["before"]):
        return {"status": "stale"}
    anchor = request["afterInstanceId"]
    if anchor is not None and anchor not in current:
        return {"status": "invalid-proposal"}
    plugin = next((row for row in offer["effects"] if all(row[key] == value for key, value in request["plugin"].items())), None)
    if plugin is None:
        return {"status": "unavailable"}
    return {"status": "checked", "trackId": chain["trackId"], "projectRevision": chain["projectRevision"],
            "catalogRevision": offer["catalogRevision"], "plugin": plugin, "afterInstanceId": anchor,
            "effectIndex": 0 if anchor is None else current.index(anchor) + 1}
