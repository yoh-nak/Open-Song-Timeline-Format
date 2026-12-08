"""Read-only checks for a reorder of one complete, authorized effect chain."""

from ostf_sdk import parse_draft_tool_proposal_request
from ostf_sdk._tool_global_inventory import _integer


def _effect_ids(value):
    return (isinstance(value, list) and 1 <= len(value) <= 256
            and all(isinstance(key, str) and key for key in value) and len(set(value)) == len(value))


def read_effect_chain_reorder(source):
    """Return checked input fields, or None when the operation input is invalid."""
    request = parse_draft_tool_proposal_request(source)
    fields = request["input"]
    if (request["revision"] != 1 or request["operation"] != "reorder-effect-chain"
            or request["target"] != "effect-chain" or not isinstance(fields, dict)
            or fields.keys() != {"projectId", "projectRevision", "trackId", "before", "after"}):
        return None
    revision = fields["projectRevision"]
    if (not _integer(revision, 1)
            or not all(isinstance(fields[key], str) and fields[key] for key in ("projectId", "trackId"))
            or not _effect_ids(fields["before"]) or not _effect_ids(fields["after"])
            or set(fields["before"]) != set(fields["after"])):
        return None
    return {**fields, "projectRevision": int(revision)}


def preview_effect_chain_reorder(chain, request):
    if chain["projectId"] != request["projectId"]:
        return {"status": "wrong-target"}
    order = [row["instanceId"] for row in chain["effects"]]
    if chain["projectRevision"] != request["projectRevision"] or order != request["before"]:
        return {"status": "stale"}
    return {
        "status": "unchanged" if order == request["after"] else "checked",
        "projectRevision": chain["projectRevision"], "trackId": chain["trackId"],
        "before": order, "after": request["after"],
    }
