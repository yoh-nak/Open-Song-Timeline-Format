"""Replay one immediate gain edit using only the common client interface."""

import json

from ostf_sdk import encode_draft_tool_proposal_request
from plugin_parameter_host import TARGET, TYPED_OPERATION


def make_typed_request(catalog, after):
    capabilities = {"revisions": [1], "operations": [
        {"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": []},
    ]}
    parameter, = catalog["parameters"]
    edit = {field: catalog[field] for field in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
    edit.update(parameterId=parameter["id"], before=parameter["value"], after=after, unit=parameter["unit"])
    return encode_draft_tool_proposal_request(capabilities, capabilities, TARGET, set(), TYPED_OPERATION,
                                              json.dumps(edit).encode())


def replay_immediate_gain(client, target, peer, parameter_id, observe, *, proposal=None):
    """Observe the selected device and a peer at each step of the same client operation."""
    assert {row["instanceId"] for row in client.list_instances()} == {target, peer}

    def read_values(instance_id):
        return {row["id"]: row["value"] for row in client.read_catalog(instance_id)["parameters"]}

    catalog = client.read_catalog(target)
    parameter, = [row for row in catalog["parameters"] if row["id"] == parameter_id]
    original = read_values(target)
    peer_original = read_values(peer)
    before = parameter["value"]
    after = 25
    assert parameter["unit"] == "percent" and before != after
    if proposal is None:
        proposal = make_typed_request({**catalog, "parameters": [parameter]}, after)
    request_id = f"common-gain-edit-{target}"
    revision = catalog["projectRevision"]
    rejected = client.apply_change(peer, proposal, request_id=request_id)
    assert rejected == {"status": "wrong-target"}, rejected
    assert client.preview_change(target, proposal) == {"status": "checked"}
    assert read_values(target) == original and read_values(peer) == peer_original
    observe(before)

    applied = {"status": "applied", "revision": revision + 1, "value": after}
    assert client.apply_change(target, proposal, request_id=request_id) == applied
    assert client.read_change_receipt(target, request_id) == applied
    assert client.read_change_receipt(peer, request_id) == {"status": "not-found"}
    assert client.apply_change(target, proposal, request_id=request_id) == applied
    assert client.preview_change(target, proposal) == {"status": "stale"}
    stale_id = f"common-gain-stale-{target}"
    assert client.apply_change(target, proposal, request_id=stale_id) == {"status": "stale"}
    assert client.read_change_receipt(target, stale_id) == {"status": "not-found"}

    current = client.read_catalog(target)
    current_parameter = next(row for row in current["parameters"] if row["id"] == parameter_id)
    different_proposal = make_typed_request({**current, "parameters": [current_parameter]}, before)
    assert client.preview_change(target, different_proposal) == {"status": "checked"}
    assert client.apply_change(target, different_proposal, request_id=request_id) == {"status": "request-id-conflict"}
    assert client.read_change_receipt(target, request_id) == applied
    assert client.read_catalog(target)["projectRevision"] == revision + 1
    assert read_values(target) == {**original, parameter_id: after} and read_values(peer) == peer_original
    assert client.undo_change(peer, request_id=f"common-gain-wrong-undo-{target}",
                              expected_revision=revision + 1) == {"status": "no-undo"}
    observe(after)

    undo_id = f"common-gain-undo-{target}"
    undone = {"status": "applied", "revision": revision + 2, "value": before}
    assert client.undo_change(target, request_id=undo_id, expected_revision=revision + 1) == undone
    assert client.read_change_receipt(target, undo_id) == undone
    assert client.read_change_receipt(peer, undo_id) == {"status": "not-found"}
    assert client.undo_change(target, request_id=undo_id, expected_revision=revision + 1) == undone
    assert client.read_catalog(target)["projectRevision"] == revision + 2
    assert read_values(target) == original and read_values(peer) == peer_original
    observe(before)
    return applied
