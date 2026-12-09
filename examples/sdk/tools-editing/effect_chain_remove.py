"""Read an existing effect removal request at one project revision."""

from copy import deepcopy

from ostf_sdk import SdkError, parse_draft_tool_proposal_request
from ostf_sdk._tool_global_inventory import _integer


def read_effect_removal(source):
    if not isinstance(source, bytes):
        return None
    try:
        request = parse_draft_tool_proposal_request(source)
    except SdkError:
        return None
    fields = request["input"]
    if (request["revision"] != 1 or request["operation"] != "remove-effect" or request["target"] != "effect-chain"
            or not isinstance(fields, dict)
            or fields.keys() != {"projectId", "projectRevision", "trackId", "instanceId", "before"}):
        return None
    before = fields["before"]
    if (not _integer(fields["projectRevision"], 1)
            or not all(isinstance(fields[key], str) and fields[key] for key in ("projectId", "trackId", "instanceId"))
            or not isinstance(before, list) or not 1 <= len(before) <= 256
            or not all(isinstance(key, str) and key for key in before) or len(set(before)) != len(before)
            or fields["instanceId"] not in before):
        return None
    return {**fields, "projectRevision": int(fields["projectRevision"])}


def remove_effect_layout(original, track_id, instance_id):
    """Remove a unique effect placement while retaining every other position."""
    candidate = deepcopy(original)
    matches = [i for i, row in enumerate(candidate["instances"])
               if row["trackId"] == track_id and row["instanceId"] == instance_id and row["kind"] == "effect"]
    if len(matches) != 1:
        return None
    del candidate["instances"][matches[0]]
    return candidate
