"""Reference host for one negotiated edit to a saved automation point."""

import json
import re

from native_plugin_state_package import LIMITS
from native_state_checkpoint import PROJECT, _prepare
from ostf_sdk import (
    encode_draft_tool_proposal_request, inspect_edition_ostfp, parse_draft_tool_proposal_request,
    replace_ostfp_device_automation_point,
)

OPERATION = "edit-saved-device-automation-point"
TARGET = "saved-device-automation-point"
FEATURES = {"edit-transaction", "saved-automation-edit"}
CAPABILITIES = {"revisions": [1], "operations": [
    {"operation": OPERATION, "target": TARGET, "requiredHostFeatures": sorted(FEATURES)},
]}
_FIELDS = {"projectId", "baseRevision", "baseSha256", "laneId", "atTick", "before", "after"}


def encode_request(fields):
    payload = json.dumps(fields, separators=(",", ":"), allow_nan=False).encode()
    return encode_draft_tool_proposal_request(CAPABILITIES, CAPABILITIES, TARGET, FEATURES, OPERATION, payload)


def matches_context(offered_bytes, context):
    """Bind a returned proposal to the exact selection supplied by the host."""
    offered = parse_draft_tool_proposal_request(offered_bytes)
    fields = offered["input"]
    return (offered["revision"] == 1 and offered["operation"] == OPERATION and offered["target"] == TARGET
            and isinstance(fields, dict) and fields.keys() == _FIELDS
            and context.keys() == _FIELDS - {"after"}
            and all(isinstance(fields[key], str) for key in ("projectId", "baseRevision", "baseSha256", "laneId"))
            and all(type(fields[key]) in (int, float) for key in ("atTick", "before"))
            and all(fields[key] == value for key, value in context.items()))


def handle_request(store, request_bytes, allows, *, confirmed=False, operation_id):
    """Check a Tool request against live host state and conditionally commit it."""
    request = parse_draft_tool_proposal_request(request_bytes)
    fields = request["input"]
    if (request["revision"] != 1 or request["operation"] != OPERATION or request["target"] != TARGET
            or not isinstance(fields, dict) or fields.keys() != _FIELDS
            or not all(isinstance(fields[key], str) and fields[key] for key in
                       ("projectId", "laneId", "baseRevision", "baseSha256"))
            or re.fullmatch(r"[1-9][0-9]{0,18}", fields["baseRevision"]) is None
            or re.fullmatch(r"[0-9a-f]{64}", fields["baseSha256"]) is None):
        return {"state": "invalid-proposal"}
    tick, before, after = (fields[key] for key in ("atTick", "before", "after"))
    if (type(tick) not in (int, float) or not 0 <= tick < 2**53 or int(tick) != tick
            or not all(type(value) in (int, float) and 0 <= value <= 1 for value in (before, after))):
        return {"state": "invalid-proposal"}
    tick = int(tick)
    if fields["projectId"] != PROJECT:
        return {"state": "wrong-target"}
    lane = fields["laneId"]
    if not allows(lane, tick):
        return {"state": "denied"}
    checkpoint = store.read(PROJECT)
    if checkpoint is None or checkpoint.revision != fields["baseRevision"]:
        return {"state": "stale"}
    identity = checkpoint.bytes.identify()
    if identity.sha256 != fields["baseSha256"]:
        return {"state": "stale"}
    source = checkpoint.bytes.copy_bytes()
    package = inspect_edition_ostfp(source, LIMITS)
    current = next((row for row in package.inspect_production_automation(tick) if row.lane_id == lane), None)
    if current is None or current.source != "point" or current.target_kind != "device":
        return {"state": "missing-point"}
    if current.value != before:
        return {"state": "stale"}
    # Stage only from the pinned ZIP. The writer rejects other lane or package shapes.
    staged = replace_ostfp_device_automation_point(source, identity, LIMITS, lane, tick, after)
    if staged.identify() == identity:
        return {"state": "unchanged"}
    if not confirmed:
        return {"state": "checked"}
    _prepare(store, checkpoint, staged, operation_id)
    if not allows(lane, tick):
        return {"state": "denied"}
    saved = store.replace(PROJECT, checkpoint.revision, staged, operation_id)
    if saved.state == "saved":
        return {"state": "saved", "revision": saved.revision}
    return {"state": saved.state}
