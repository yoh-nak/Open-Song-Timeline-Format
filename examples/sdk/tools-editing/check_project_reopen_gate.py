"""Verify an external host's project-wide reopen requirement from its MCP trace and OSTFP exports."""

from argparse import ArgumentParser
from pathlib import Path
import json

from jsonschema import Draft202012Validator

from native_plugin_state_package import LIMITS
from ostf_sdk import (
    check_draft_tool_parameter_proposal, inspect_edition_ostfp, parse_draft_tool_parameter_catalog,
    parse_draft_tool_proposal_request,
)
from parameter_pipe import decode_parameter_json
from parameter_reply_schema import parameter_output_schemas


KIND = "ostf-tools-mcp-reopen-gate"
BLOCKED = ("read_catalog", "apply_change", "read_change_receipt", "read_catalog", "read_catalog", "preview_change", "apply_change")
REOPENED = ("read_catalog", "read_change_receipt", "undo_change", "read_catalog")
REOPEN_REQUIRED = {"status": "reopen-required"}


def check_calls(rows, expected):
    assert tuple(row["tool"] for row in rows) == expected, "missing or out-of-order MCP tool call"
    schemas = parameter_output_schemas()
    for row in rows:
        Draft202012Validator(schemas[row["tool"].replace("_", "-")]).validate(row["reply"])


def catalog(row):
    parsed = parse_draft_tool_parameter_catalog(json.dumps(row["reply"]["catalog"]).encode())
    assert row["arguments"] == {"instanceId": parsed["instanceId"]}, "catalog names the wrong instance"
    return parsed


def proposal(row, observed):
    required = {"instanceId", "proposal"}
    if row["tool"] == "apply_change":
        required.add("requestId")
        request_id = row["arguments"]["requestId"]
        assert isinstance(request_id, str) and request_id.strip(), "missing Apply request ID"
    assert row["arguments"].keys() == required, "unexpected proposal arguments"
    assert row["arguments"]["instanceId"] == observed["instanceId"], "proposal names the wrong instance"
    parsed = parse_draft_tool_proposal_request(row["arguments"]["proposal"].encode())
    assert check_draft_tool_parameter_proposal(observed, parsed) == "checked", "proposal was invalid before the gate"
    assert row["reply"] == REOPEN_REQUIRED, "a valid proposal did not require project reopening"
    return parsed


def observed_archive(path, expected):
    with path.open("rb") as stream:
        data = stream.read(LIMITS.max_archive_bytes + 1)
    package = inspect_edition_ostfp(data, LIMITS)
    assert package.original.identify().as_dict() == expected, "exported OSTFP differs from the observed checkpoint"
    return package


def check_bindings(package, bindings, catalogs):
    assert bindings.keys() == {item["instanceId"] for item in catalogs}, "missing saved device binding"
    seen = set()
    for item in catalogs:
        binding = bindings[item["instanceId"]]
        assert binding.keys() == {"channelId", "deviceId"}
        device_id = binding["deviceId"]
        assert device_id not in seen, "fixture instances share a saved device"
        seen.add(device_id)
        chain = package.inspect_production_device_chain(binding["channelId"])
        device, = (slot for slot in chain if slot.device_id == device_id)
        assert device.plugin is not None and all(device.plugin[key] == item["plugin"][key] for key in ("format", "pluginId")), (
            "saved device product differs from the observed plug-in")
        assert device.state is not None and device.state.status == "bound" and device.state_bytes is not None, (
            "saved device has no bound native state")


def verify_evidence(report, blocked_ostfp, reopened_ostfp):
    assert report["kind"] == KIND and type(report["version"]) is int and report["version"] == 1, "unknown trace version"
    assert isinstance(report["hostBuild"], str) and report["hostBuild"].strip(), "missing host build"
    blocked, reopened = report["blocked"], report["reopened"]
    check_calls(blocked["calls"], BLOCKED)
    check_calls(reopened["calls"], REOPENED)
    open_lead, trigger, receipt, old_lead, old_peer, preview, apply = blocked["calls"]
    new_lead, new_receipt, undo, new_peer = reopened["calls"]
    lead, peer = catalog(open_lead), catalog(old_peer)
    assert catalog(old_lead) == lead, "the blocked host changed its last published catalog"
    assert lead["instanceId"] != peer["instanceId"], "fixture requires two distinct plug-in instances"
    assert (lead["projectId"], lead["projectRevision"]) == (peer["projectId"], peer["projectRevision"])
    trigger_edit = proposal(trigger, lead)
    assert proposal(preview, peer) == proposal(apply, peer), "peer preview and Apply used different proposals"
    lookup = {key: trigger["arguments"][key] for key in ("instanceId", "requestId")}
    for row in (receipt, new_receipt):
        assert row["arguments"] == lookup and row["reply"] == {"status": "not-found"}

    next_lead, next_peer = catalog(new_lead), catalog(new_peer)
    assert next_lead["projectId"] != lead["projectId"], "reopen reused the blocked project identity"
    assert (next_lead["projectId"], next_lead["projectRevision"]) == (next_peer["projectId"], next_peer["projectRevision"])
    for old, new in ((lead, next_lead), (peer, next_peer)):
        assert (old["instanceId"], old["plugin"]) == (new["instanceId"], new["plugin"]), "reopen changed the device identity"
    parameter_id = trigger_edit["input"]["parameterId"]
    winner, = (entry for entry in next_lead["parameters"] if entry["id"] == parameter_id)
    edit = trigger_edit["input"]
    assert "value" in winner and winner["value"] not in (edit["before"], edit["after"]), (
        "the reopened catalog did not expose a distinct winning value")
    assert undo["arguments"] == {**lookup, "projectRevision": next_lead["projectRevision"]}
    assert undo["reply"] == {"status": "no-undo"}, "the new project retained the stale session's Undo"
    before = observed_archive(blocked_ostfp, blocked["ostfp"])
    after = observed_archive(reopened_ostfp, reopened["ostfp"])
    assert before.original.identify() == after.original.identify(), "the blocked edits or reopen changed the winning OSTFP"
    check_bindings(after, report["deviceBindings"], (next_lead, next_peer))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run the checker without Python optimization")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("blocked_ostfp", type=Path)
    parser.add_argument("reopened_ostfp", type=Path)
    args = parser.parse_args()
    verify_evidence(decode_parameter_json(args.report.read_bytes()), args.blocked_ostfp, args.reopened_ostfp)
    print("Both devices required reopening and the new session preserved the winning OSTFP.")
