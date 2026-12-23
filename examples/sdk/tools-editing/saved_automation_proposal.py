"""Reference host for one negotiated edit, insertion, or removal in saved automation."""

import json
import re

from native_plugin_state_package import LIMITS
from native_state_checkpoint import PROJECT, _prepare
from ostf_sdk import (
    SdkError, encode_draft_tool_proposal_request, insert_ostfp_device_automation_point, inspect_edition_ostfp,
    parse_draft_tool_proposal_request, remove_ostfp_device_automation_point,
    replace_ostfp_device_automation_point,
)

OPERATION = "edit-saved-device-automation-point"
INSERT_OPERATION = "insert-saved-device-automation-point"
REMOVE_OPERATION = "remove-saved-device-automation-point"
TARGET = "saved-device-automation-point"
FEATURES = {"edit-transaction", "saved-automation-edit"}
INSERT_FEATURES = {"edit-transaction", "saved-automation-insert"}
REMOVE_FEATURES = {"edit-transaction", "saved-automation-remove"}
_OPERATION_FEATURES = {OPERATION: FEATURES, INSERT_OPERATION: INSERT_FEATURES, REMOVE_OPERATION: REMOVE_FEATURES}
CAPABILITIES = {"revisions": [1], "operations": [
    {"operation": operation, "target": TARGET, "requiredHostFeatures": sorted(features)}
    for operation, features in _OPERATION_FEATURES.items()
]}
_FIELDS = {"projectId", "baseRevision", "baseSha256", "laneId", "atTick", "before", "after"}


def encode_request(fields, *, operation=OPERATION):
    payload = json.dumps(fields, separators=(",", ":"), allow_nan=False).encode()
    return encode_draft_tool_proposal_request(
        CAPABILITIES, CAPABILITIES, TARGET, _OPERATION_FEATURES[operation], operation, payload,
    )


def matches_context(offered_bytes, context, *, operation=OPERATION):
    """Bind a returned proposal to the exact selection supplied by the host."""
    offered = parse_draft_tool_proposal_request(offered_bytes)
    fields = offered["input"]
    return (operation in _OPERATION_FEATURES and offered["revision"] == 1 and offered["operation"] == operation
            and offered["target"] == TARGET
            and isinstance(fields, dict) and fields.keys() == _FIELDS
            and context.keys() == _FIELDS - {"after"}
            and all(isinstance(fields[key], str) for key in ("projectId", "baseRevision", "baseSha256", "laneId"))
            and type(fields["atTick"]) in (int, float)
            and (fields["before"] is None if operation == INSERT_OPERATION else type(fields["before"]) in (int, float))
            and all(fields[key] == value for key, value in context.items()))


def handle_request(store, request_bytes, allows, *, confirmed=False, operation_id):
    """Check a Tool request against live host state and conditionally commit it."""
    request = parse_draft_tool_proposal_request(request_bytes)
    fields = request["input"]
    operation = request["operation"]
    if (request["revision"] != 1 or operation not in _OPERATION_FEATURES or request["target"] != TARGET
            or not isinstance(fields, dict) or fields.keys() != _FIELDS
            or not all(isinstance(fields[key], str) and fields[key] for key in
                       ("projectId", "laneId", "baseRevision", "baseSha256"))
            or re.fullmatch(r"[1-9][0-9]{0,18}", fields["baseRevision"]) is None
            or re.fullmatch(r"[0-9a-f]{64}", fields["baseSha256"]) is None):
        return {"state": "invalid-proposal"}
    tick, before, after = (fields[key] for key in ("atTick", "before", "after"))
    inserting = operation == INSERT_OPERATION
    removing = operation == REMOVE_OPERATION
    before_ok = before is None if inserting else type(before) in (int, float) and 0 <= before <= 1
    after_ok = after is None if removing else type(after) in (int, float) and 0 <= after <= 1
    if (type(tick) not in (int, float) or not 0 <= tick < 2**53 or int(tick) != tick
            or not before_ok or not after_ok):
        return {"state": "invalid-proposal"}
    tick = int(tick)
    if fields["projectId"] != PROJECT:
        return {"state": "wrong-target"}
    lane = fields["laneId"]
    if allows(lane, tick) is not True:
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
    if inserting:
        if current is None or current.target_kind != "device":
            return {"state": "missing-device-lane"}
        if current.source == "point":
            return {"state": "occupied-point"}
        staged = insert_ostfp_device_automation_point(source, identity, LIMITS, lane, tick, after)
    else:
        if current is None or current.source != "point" or current.target_kind != "device":
            return {"state": "missing-point"}
        if current.value != before:
            return {"state": "stale"}
        if removing:
            try:
                staged = remove_ostfp_device_automation_point(source, identity, LIMITS, lane, tick)
            except SdkError as error:
                if error.diagnostic.code == "SDK.INVALID_ARGUMENT":
                    return {"state": "last-point"}
                raise
        else:
            staged = replace_ostfp_device_automation_point(source, identity, LIMITS, lane, tick, after)
    if staged.identify() == identity:
        return {"state": "unchanged"}
    if confirmed is not True:
        return {"state": "checked"}
    _prepare(store, checkpoint, staged, operation_id)
    if allows(lane, tick) is not True:
        return {"state": "denied"}
    saved = store.replace(PROJECT, checkpoint.revision, staged, operation_id)
    if saved.state == "saved":
        return {"state": "saved", "revision": saved.revision}
    return {"state": saved.state}
