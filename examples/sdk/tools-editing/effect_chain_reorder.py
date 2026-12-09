"""Validate and apply a reorder on a serialized reference host control path."""

from copy import deepcopy

from ostf_sdk import parse_draft_tool_proposal_request
from ostf_sdk._tool_global_inventory import _integer

EFFECT_REORDER_OPERATION = "reorder-effect-chain"
EFFECT_REORDER_TARGET = "effect-chain"


class EffectLayoutSaveUnresolved(RuntimeError):
    """A host write may have committed and its receipt could not be verified."""


class EffectLayoutGuardRejected(Exception):
    """The host guard rejected a staged topology change before any write."""


def guarded_layout_replace(replace_layout):
    """Keep the synchronous live-layout comparator compatible with the commit guard."""
    def replace(expected, desired, before_commit):
        before_commit()
        return replace_layout(expected, desired)
    return replace


def _effect_ids(value):
    return (isinstance(value, list) and 1 <= len(value) <= 256
            and all(isinstance(key, str) and key for key in value) and len(set(value)) == len(value))


def read_effect_chain_reorder(source):
    """Return checked input fields, or None when the operation input is invalid."""
    request = parse_draft_tool_proposal_request(source)
    fields = request["input"]
    if (request["revision"] != 1 or request["operation"] != EFFECT_REORDER_OPERATION
            or request["target"] != EFFECT_REORDER_TARGET or not isinstance(fields, dict)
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


def apply_effect_chain_reorder(capture_layout, replace_layout, original, preview, before_commit):
    """Move existing effects among effect slots and verify the host's readback."""
    candidate = deepcopy(original)
    slots = {row["instanceId"]: row for row in candidate["instances"]
             if row["trackId"] == preview["trackId"] and row["kind"] == "effect"}
    positions = [slots[key]["position"] for key in preview["before"]]
    for key, position in zip(preview["after"], positions, strict=True):
        slots[key]["position"] = position
    return apply_effect_layout(capture_layout, replace_layout, original, candidate, before_commit)


def apply_effect_layout(capture_layout, replace_layout, original, candidate, before_commit):
    """Compare and replace the layout, then read it back before publication."""
    def rollback():
        try:
            observed = capture_layout()
            if observed != original:
                replace_layout(deepcopy(observed), deepcopy(original), lambda: None)
            if capture_layout() == original:
                return {"status": "rolled-back", "cause": "topology-readback"}
        except (OSError, RuntimeError, ValueError):
            pass
        return {"status": "rollback-incomplete"}

    try:
        # False is a guaranteed compare-and-swap rejection with no writes.
        accepted = replace_layout(deepcopy(original), deepcopy(candidate), before_commit)
        if accepted is False:
            return {"status": "stale"}
        if accepted is True and capture_layout() == candidate:
            return {"status": "applied"}
    except EffectLayoutGuardRejected as error:
        return {"status": str(error)}
    except EffectLayoutSaveUnresolved:
        return {"status": "rolled-back", "cause": "save-unresolved"}
    except (OSError, RuntimeError, ValueError):
        return rollback()
    return rollback()
