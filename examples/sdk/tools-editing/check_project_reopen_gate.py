"""Verify project-wide reopening and terminal session recovery from MCP and OSTFP evidence."""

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
CLOSED_KIND = "ostf-tools-mcp-closed-session"
INTERRUPTED_KIND = "ostf-tools-mcp-interrupted-save"
BLOCKED = ("read_catalog", "apply_change", "read_change_receipt", "read_catalog", "read_catalog", "preview_change", "apply_change")
CLOSED = (
    "read_catalog", "read_catalog", "apply_change", "read_change_receipt", "list_instances",
    "read_catalog", "read_catalog", "preview_change", "apply_change", "undo_change",
)
REOPENED = ("read_catalog", "read_change_receipt", "undo_change", "read_catalog")
RETRY = (
    "apply_change", "read_change_receipt", "read_catalog", "read_catalog",
    "undo_change", "read_change_receipt", "read_catalog", "read_catalog",
)
REOPEN_REQUIRED = {"status": "reopen-required"}
DENIED = {"status": "denied"}


def check_calls(rows, expected):
    assert tuple(row["tool"] for row in rows) == expected, "missing or out-of-order MCP tool call"
    schemas = parameter_output_schemas()
    for row in rows:
        Draft202012Validator(schemas[row["tool"].replace("_", "-")]).validate(row["reply"])


def catalog(row):
    parsed = parse_draft_tool_parameter_catalog(json.dumps(row["reply"]["catalog"]).encode())
    assert row["arguments"] == {"instanceId": parsed["instanceId"]}, "catalog names the wrong instance"
    return parsed


def proposal(row, observed, expected=REOPEN_REQUIRED):
    required = {"instanceId", "proposal"}
    if row["tool"] == "apply_change":
        required.add("requestId")
        request_id = row["arguments"]["requestId"]
        assert isinstance(request_id, str) and request_id.strip(), "missing Apply request ID"
    assert row["arguments"].keys() == required, "unexpected proposal arguments"
    assert row["arguments"]["instanceId"] == observed["instanceId"], "proposal names the wrong instance"
    parsed = parse_draft_tool_proposal_request(row["arguments"]["proposal"].encode())
    assert check_draft_tool_parameter_proposal(observed, parsed) == "checked", "proposal was invalid before the gate"
    assert row["reply"] == expected, f"expected {expected['status']} for a valid {row['tool']} proposal"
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
    devices = {}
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
        devices[item["instanceId"]] = device
    return devices


def state_member_paths(package, device):
    manifest = decode_parameter_json(package.read_member("manifest.json").copy_bytes())
    production, = (row["path"] for row in manifest["documents"] if row["role"] == "productionSession")
    binding, = (row for row in manifest["bindings"] if row["documentPath"] == production
                and row["resourceKind"] == "productionAsset" and row["resourceId"] == device.state.asset_id)
    state, = (row["path"] for row in manifest["assets"] if row["id"] == binding["assetId"])
    return production, state


def same_json(left, right):
    if isinstance(left, dict) and isinstance(right, dict):
        return left.keys() == right.keys() and all(same_json(value, right[key]) for key, value in left.items())
    if isinstance(left, list) and isinstance(right, list):
        return len(left) == len(right) and all(same_json(a, b) for a, b in zip(left, right, strict=True))
    if type(left) is bool or type(right) is bool:
        return left is right
    return left == right


def check_state_metadata(baseline, changed, production_path, state_path, resource_id):
    state_identity = changed.read_member(state_path).identify()
    old_production = decode_parameter_json(baseline.read_member(production_path).copy_bytes())
    new_production = changed.read_member(production_path)
    resource, = (row for row in old_production["assets"] if row["id"] == resource_id)
    if "sha256" in resource:
        resource["sha256"] = state_identity.sha256
    if "byteLength" in resource:
        resource["byteLength"] = state_identity.byte_length
    assert same_json(old_production, decode_parameter_json(new_production.copy_bytes())), (
        "Apply changed Production Session outside the target state's digest or byte length")

    old_manifest = decode_parameter_json(baseline.read_member("manifest.json").copy_bytes())
    new_manifest = decode_parameter_json(changed.read_member("manifest.json").copy_bytes())
    asset, = (row for row in old_manifest["assets"] if row["path"] == state_path)
    asset["sha256"] = state_identity.sha256
    asset["sizeBytes"] = state_identity.byte_length
    document, = (row for row in old_manifest["documents"] if row["path"] == production_path)
    document["sha256"] = new_production.identify().sha256
    assert same_json(old_manifest, new_manifest), "Apply changed Manifest outside the target state and Production digests or byte length"


def check_unchanged_members(baseline, changed, old_target, new_target):
    assert set(baseline.member_paths) == set(changed.member_paths), "Apply added or removed an OSTFP member"
    assert baseline.score_path == changed.score_path, "Apply changed the bound Score path"
    before_paths = state_member_paths(baseline, old_target)
    after_paths = state_member_paths(changed, new_target)
    assert before_paths == after_paths, "Apply changed the target's saved state binding"
    edited_paths = {"manifest.json", *before_paths}
    assert len(edited_paths) == 3 and not {"mimetype", baseline.score_path} & edited_paths, "invalid plug-in state member binding"
    for path in baseline.member_paths:
        if path not in edited_paths:
            assert baseline.read_member(path).identify() == changed.read_member(path).identify(), (
                f"Apply changed an unrelated OSTFP member: {path}")
    production_path, state_path = before_paths
    check_state_metadata(baseline, changed, production_path, state_path, old_target.state.asset_id)


def check_blocked_session(calls):
    check_calls(calls, BLOCKED)
    open_lead, trigger, receipt, old_lead, old_peer, preview, apply = calls
    lead, peer = catalog(open_lead), catalog(old_peer)
    assert catalog(old_lead) == lead, "the blocked host changed its last published catalog"
    assert proposal(preview, peer) == proposal(apply, peer), "peer preview and Apply used different proposals"
    return lead, peer, trigger, receipt


def check_closed_session(calls):
    check_calls(calls, CLOSED)
    open_lead, open_peer, trigger, receipt, listing, old_lead, old_peer, preview, apply, undo = calls
    lead, peer = catalog(open_lead), catalog(open_peer)
    assert listing["arguments"] == {} and listing["reply"] == {"instances": []}, "the closed host exposed an instance"
    for row, previous in ((old_lead, lead), (old_peer, peer)):
        assert row["arguments"] == {"instanceId": previous["instanceId"]}
        assert row["reply"] == {"catalog": None}, "the closed host exposed a catalog"
    assert proposal(preview, peer, DENIED) == proposal(apply, peer, DENIED), "peer preview and Apply used different proposals"
    undo_request = undo["arguments"].get("requestId")
    assert isinstance(undo_request, str) and undo_request.strip(), "missing Undo request ID"
    assert undo["arguments"] == {"instanceId": lead["instanceId"], "projectRevision": lead["projectRevision"],
                                 "requestId": undo_request}
    assert undo["reply"] == DENIED, "the closed host accepted Undo"
    return lead, peer, trigger, receipt


def check_retry(retry, archives, baseline, bindings, lead, peer):
    check_calls(retry["calls"], RETRY)
    apply, apply_receipt, applied_lead, applied_peer, undo, undo_receipt, undone_lead, undone_peer = retry["calls"]
    applied_revision = lead["projectRevision"] + 1
    draft = parse_draft_tool_proposal_request(apply["arguments"]["proposal"].encode())
    edit = draft["input"]
    applied = {"status": "applied", "revision": applied_revision, "value": edit["after"]}
    proposal(apply, lead, applied)
    apply_lookup = {key: apply["arguments"][key] for key in ("instanceId", "requestId")}
    assert apply_receipt["arguments"] == apply_lookup and apply_receipt["reply"] == applied, "retry Apply receipt differs"
    parameters = [{**row, "value": edit["after"]} if row["id"] == edit["parameterId"] else row for row in lead["parameters"]]
    assert catalog(applied_lead) == {**lead, "projectRevision": applied_revision, "parameters": parameters}
    assert catalog(applied_peer) == {**peer, "projectRevision": applied_revision}, "retry changed the peer catalog"

    undo_id = undo["arguments"].get("requestId")
    assert isinstance(undo_id, str) and undo_id.strip() and undo_id != apply_lookup["requestId"], "invalid retry Undo request ID"
    undo_lookup = {"instanceId": lead["instanceId"], "requestId": undo_id}
    undone_revision = applied_revision + 1
    undone = {"status": "applied", "revision": undone_revision, "value": edit["before"]}
    assert undo["arguments"] == {**undo_lookup, "projectRevision": applied_revision} and undo["reply"] == undone
    assert undo_receipt["arguments"] == undo_lookup and undo_receipt["reply"] == undone, "retry Undo receipt differs"
    assert catalog(undone_lead) == {**lead, "projectRevision": undone_revision}, "Undo did not restore the lead catalog"
    assert catalog(undone_peer) == {**peer, "projectRevision": undone_revision}, "Undo changed the peer catalog"

    changed = observed_archive(archives[0], retry["appliedOstfp"])
    restored = observed_archive(archives[1], retry["undoneOstfp"])
    assert baseline.original.identify() == restored.original.identify(), "Undo did not restore the exact pre-Apply OSTFP"
    old_devices = check_bindings(baseline, bindings, (lead, peer))
    new_devices = check_bindings(changed, bindings, (lead, peer))
    old_target, new_target = old_devices[lead["instanceId"]], new_devices[lead["instanceId"]]
    assert old_target.state_bytes.identify() != new_target.state_bytes.identify(), "Apply did not save the targeted device state"
    assert old_devices[peer["instanceId"]].state_bytes.identify() == new_devices[peer["instanceId"]].state_bytes.identify(), (
        "Apply changed the peer's saved state")
    check_unchanged_members(baseline, changed, old_target, new_target)


def verify_evidence(report, blocked_ostfp, reopened_ostfp, *, original_ostfp=None, retry_ostfp=None):
    kind = report["kind"]
    assert kind in (KIND, CLOSED_KIND, INTERRUPTED_KIND), "unknown trace kind"
    assert type(report["version"]) is int and report["version"] == 1, "unknown trace version"
    assert isinstance(report["hostBuild"], str) and report["hostBuild"].strip(), "missing host build"
    blocked, reopened = report["blocked"], report["reopened"]
    closed = kind != KIND
    interrupted = kind == INTERRUPTED_KIND
    check_session = check_closed_session if closed else check_blocked_session
    lead, peer, trigger, receipt = check_session(blocked["calls"])
    check_calls(reopened["calls"], REOPENED)
    new_lead, new_receipt, undo, new_peer = reopened["calls"]
    assert lead["instanceId"] != peer["instanceId"], "fixture requires two distinct plug-in instances"
    assert (lead["projectId"], lead["projectRevision"]) == (peer["projectId"], peer["projectRevision"])
    trigger_edit = proposal(trigger, lead)
    lookup = {key: trigger["arguments"][key] for key in ("instanceId", "requestId")}
    assert receipt["arguments"] == new_receipt["arguments"] == lookup, "receipt query used the wrong request ID"
    assert receipt["reply"] == (DENIED if closed else {"status": "not-found"}), "unexpected receipt reply from the old host"
    assert new_receipt["reply"] == {"status": "not-found"}, "reopen exposed a receipt from the old session"

    next_lead, next_peer = catalog(new_lead), catalog(new_peer)
    assert next_lead["projectId"] != lead["projectId"], "reopen reused the blocked project identity"
    assert (next_lead["projectId"], next_lead["projectRevision"]) == (next_peer["projectId"], next_peer["projectRevision"])
    for old, new in ((lead, next_lead), (peer, next_peer)):
        assert (old["instanceId"], old["plugin"]) == (new["instanceId"], new["plugin"]), "reopen changed the device identity"
    parameter_id = trigger_edit["input"]["parameterId"]
    previous, = (entry for entry in lead["parameters"] if entry["id"] == parameter_id)
    winner, = (entry for entry in next_lead["parameters"] if entry["id"] == parameter_id)
    edit = trigger_edit["input"]
    assert "value" in winner and winner["type"] == previous["type"], "the reopened catalog did not expose the saved parameter type and value"
    if interrupted:
        assert winner["value"] == edit["before"], "an interrupted save changed the reopened value"
    else:
        assert winner["value"] not in (edit["before"], edit["after"]), "the reopened catalog did not expose a distinct winning value"
    assert undo["arguments"] == {**lookup, "projectRevision": next_lead["projectRevision"]}
    assert undo["reply"] == {"status": "no-undo"}, "the new project retained the stale session's Undo"
    before = observed_archive(blocked_ostfp, blocked["ostfp"])
    after = observed_archive(reopened_ostfp, reopened["ostfp"])
    assert before.original.identify() == after.original.identify(), "the blocked edits or reopen changed the winning OSTFP"
    if interrupted:
        assert original_ostfp is not None, "interrupted-save evidence needs the original OSTFP export"
        original = observed_archive(original_ostfp, report["originalOstfp"])
        assert original.original.identify() == after.original.identify(), "an interrupted save changed the original OSTFP"
    check_bindings(after, report["deviceBindings"], (next_lead, next_peer))
    if "retry" in report or retry_ostfp is not None:
        assert "retry" in report and retry_ostfp is not None, "retry evidence needs both the Apply and Undo OSTFP exports"
        check_retry(report["retry"], retry_ostfp, after, report["deviceBindings"], next_lead, next_peer)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run the checker without Python optimization")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("blocked_ostfp", type=Path)
    parser.add_argument("reopened_ostfp", type=Path)
    parser.add_argument("--original-ostfp", type=Path, help="Original checkpoint before the interrupted save")
    parser.add_argument("--retry-ostfp", type=Path, nargs=2, metavar=("APPLIED", "UNDONE"),
                        help="OSTFP exports after a fresh Apply and its Undo")
    args = parser.parse_args()
    report = decode_parameter_json(args.report.read_bytes())
    verify_evidence(report, args.blocked_ostfp, args.reopened_ostfp, original_ostfp=args.original_ostfp, retry_ostfp=args.retry_ostfp)
    if report["kind"] == INTERRUPTED_KIND:
        print("The interrupted save closed the session and reopening preserved the original OSTFP.")
    elif report["kind"] == CLOSED_KIND:
        print("The closed session revoked access and reopening preserved the winning OSTFP.")
    else:
        print("Both devices required reopening and the new session preserved the winning OSTFP.")
    if "retry" in report:
        print("The fresh Apply preserved the peer device state and Undo restored the exact reopened OSTFP.")
