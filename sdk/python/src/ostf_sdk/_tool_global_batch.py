"""Preview bounded Global Mix changes against one authorized inventory."""

from typing import Literal, NotRequired, TypedDict

from ._tool_global_inventory import DraftGlobalMixInventory, _integer, _text
from ._tool_negotiation import ToolProposalRequest
from ._tool_parameter_proposal import DraftToolParameterDecision, check_draft_tool_parameter_proposal


_BATCH_OPERATION = "set-global-mix-parameters"
_BATCH_TARGET = "global-mix"
_REQUIRED = {"projectId", "projectRevision", "reason", "changes"}
_IDENTITY = ("trackId", "instanceId", "format", "pluginId", "parameterId")
_CHANGE_FIELDS = {*_IDENTITY, "catalogRevision", "before", "after"}


class _TargetPreview(TypedDict):
    index: int
    trackId: str
    instanceId: str
    parameterId: str
    status: DraftToolParameterDecision
    before: NotRequired[float | bool | str]
    after: NotRequired[float | bool | str]
    unit: NotRequired[str]


class DraftGlobalMixBatchPreview(TypedDict):
    """Read-only decision for one mix batch plus the individual target results."""

    status: Literal["checked", "unchanged", "rejected", "invalid-proposal", "wrong-target", "stale"]
    projectRevision: NotRequired[int]
    targets: NotRequired[list[_TargetPreview]]


def _valid_changes(changes: object) -> bool:
    if not isinstance(changes, list) or not 1 <= len(changes) <= 256:
        return False
    pairs = set()
    for row in changes:
        if (not isinstance(row, dict) or not _CHANGE_FIELDS <= row.keys() <= _CHANGE_FIELDS | {"unit"}
                or not all(_text(row[key]) for key in _IDENTITY) or not _integer(row["catalogRevision"], 1)):
            return False
        key = (row["instanceId"], row["parameterId"])
        if key in pairs:
            return False
        pairs.add(key)
    return True


def preview_draft_global_mix_batch(
    inventory: DraftGlobalMixInventory, request: ToolProposalRequest,
) -> DraftGlobalMixBatchPreview:
    """Check all named parameters against current catalog values and grants before batch review."""
    if not isinstance(request, dict):
        return {"status": "invalid-proposal"}
    fields = request.get("input")
    if (not _integer(request.get("revision"), 1) or request["revision"] != 1
            or request.get("operation") != _BATCH_OPERATION or request.get("target") != _BATCH_TARGET
            or not isinstance(fields, dict) or not _REQUIRED <= fields.keys() <= _REQUIRED | {"evidence"}
            or not _text(fields["projectId"]) or not _integer(fields["projectRevision"], 1)
            or not _text(fields["reason"]) or not fields["reason"].strip() or not _valid_changes(fields["changes"])):
        return {"status": "invalid-proposal"}
    evidence = fields.get("evidence", [])
    if not isinstance(evidence, list) or len(evidence) > 32 or not all(map(_text, evidence)):
        return {"status": "invalid-proposal"}
    if fields["projectId"] != inventory["projectId"]:
        return {"status": "wrong-target"}
    if fields["projectRevision"] != inventory["projectRevision"]:
        return {"status": "stale"}

    by_instance = {plugin["instanceId"]: (track["trackId"], plugin)
                   for track in inventory["tracks"] for plugin in track["plugins"]}
    targets: list[_TargetPreview] = []
    for index, change in enumerate(fields["changes"]):
        instance_id = change["instanceId"]
        row: _TargetPreview = {"index": index, "trackId": change["trackId"], "instanceId": instance_id,
                               "parameterId": change["parameterId"], "status": "denied"}
        if instance_id in by_instance:
            track_id, plugin = by_instance[instance_id]
            catalog = plugin["catalog"]
            if (track_id, plugin["format"], plugin["pluginId"]) != (change["trackId"], change["format"], change["pluginId"]):
                row["status"] = "wrong-target"
            elif catalog is not None:
                edit = {key: change[key] for key in ("instanceId", "parameterId", "catalogRevision", "before", "after")}
                if "unit" in change:
                    edit["unit"] = change["unit"]
                edit.update(projectId=fields["projectId"], projectRevision=fields["projectRevision"])
                row["status"] = check_draft_tool_parameter_proposal(catalog, {
                    "revision": 1, "operation": "set-typed-plugin-parameter", "target": "plugin-parameter", "input": edit,
                })
                if row["status"] in ("checked", "unchanged"):
                    row.update(before=edit["before"], after=edit["after"])
                    if "unit" in edit:
                        row["unit"] = edit["unit"]
        targets.append(row)
    if any(row["status"] not in ("checked", "unchanged") for row in targets):
        status = "rejected"
    elif any(row["status"] == "checked" for row in targets):
        status = "checked"
    else:
        status = "unchanged"
    return {"status": status, "projectRevision": inventory["projectRevision"], "targets": targets}
