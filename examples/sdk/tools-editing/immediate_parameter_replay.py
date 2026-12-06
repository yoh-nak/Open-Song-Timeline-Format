"""Replay one immediate gain edit using only the common client interface."""

import json

from ostf_sdk import encode_draft_tool_proposal_request
from plugin_parameter_host import TARGET, TYPED_OPERATION


IMMEDIATE_GAIN_CAPABILITIES = {"revisions": [1], "operations": [
    {"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": []},
]}


def make_typed_request(catalog, after):
    parameter, = catalog["parameters"]
    edit = {field: catalog[field] for field in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
    edit.update(parameterId=parameter["id"], before=parameter["value"], after=after, unit=parameter["unit"])
    return encode_draft_tool_proposal_request(
        IMMEDIATE_GAIN_CAPABILITIES, IMMEDIATE_GAIN_CAPABILITIES, TARGET, set(), TYPED_OPERATION,
        json.dumps(edit).encode(),
    )


def check_catalog_binding(instance, catalog):
    """Confirm that a catalog describes the instance and product just discovered."""
    instance_id = instance["instanceId"]
    if (catalog is None or catalog["instanceId"] != instance_id
            or catalog["plugin"] != instance["plugin"]):
        raise RuntimeError(f"catalog identity does not match discovered instance {instance_id}")


def replay_immediate_gain(client, target, peer, parameter_id, observe, *, proposal=None):
    """Observe the selected device and a peer at each step of the same client operation."""
    discovered = client.list_instances()
    bindings = {row["instanceId"]: row for row in discovered}
    assert len(discovered) == 2 and bindings.keys() == {target, peer}

    def read_values(catalog):
        return {row["id"]: row["value"] for row in catalog["parameters"] if row["access"]["read"]}

    catalog = client.read_catalog(target)
    peer_catalog = client.read_catalog(peer)
    check_catalog_binding(bindings[target], catalog)
    check_catalog_binding(bindings[peer], peer_catalog)
    parameter, = [row for row in catalog["parameters"] if row["id"] == parameter_id]
    original = read_values(catalog)
    peer_original = read_values(peer_catalog)
    before = parameter["value"]
    after = 25
    assert parameter["unit"] == "percent" and before != after
    if proposal is None:
        proposal = make_typed_request({**catalog, "parameters": [parameter]}, after)
    request_id = f"common-gain-edit-{target}"
    revision = catalog["projectRevision"]
    assert peer_catalog["projectId"] == catalog["projectId"] and peer_catalog["projectRevision"] == revision

    def check_state(expected_revision, expected_value):
        for instance_id, expected in ((target, {**original, parameter_id: expected_value}), (peer, peer_original)):
            view = client.read_catalog(instance_id)
            check_catalog_binding(bindings[instance_id], view)
            assert view["projectId"] == catalog["projectId"], view
            assert view["projectRevision"] == expected_revision, view
            assert read_values(view) == expected, view

    rejected = client.apply_change(peer, proposal, request_id=request_id)
    assert rejected == {"status": "wrong-target"}, rejected
    assert client.preview_change(target, proposal) == {"status": "checked"}
    check_state(revision, before)
    observe(before)

    applied = {"status": "applied", "revision": revision + 1, "value": after}
    assert client.apply_change(target, proposal, request_id=request_id) == applied
    check_state(revision + 1, after)
    assert client.read_change_receipt(target, request_id) == applied
    assert client.read_change_receipt(peer, request_id) == {"status": "not-found"}
    assert client.apply_change(target, proposal, request_id=request_id) == applied
    assert client.preview_change(target, proposal) == {"status": "stale"}
    stale_id = f"common-gain-stale-{target}"
    assert client.apply_change(target, proposal, request_id=stale_id) == {"status": "stale"}
    assert client.read_change_receipt(target, stale_id) == {"status": "not-found"}

    current = client.read_catalog(target)
    check_catalog_binding(bindings[target], current)
    current_parameter = next(row for row in current["parameters"] if row["id"] == parameter_id)
    different_proposal = make_typed_request({**current, "parameters": [current_parameter]}, before)
    assert client.preview_change(target, different_proposal) == {"status": "checked"}
    assert client.apply_change(target, different_proposal, request_id=request_id) == {"status": "request-id-conflict"}
    assert client.read_change_receipt(target, request_id) == applied
    assert client.undo_change(peer, request_id=f"common-gain-wrong-undo-{target}",
                              expected_revision=revision + 1) == {"status": "no-undo"}
    check_state(revision + 1, after)
    observe(after)

    undo_id = f"common-gain-undo-{target}"
    undone = {"status": "applied", "revision": revision + 2, "value": before}
    assert client.undo_change(target, request_id=undo_id, expected_revision=revision + 1) == undone
    check_state(revision + 2, before)
    assert client.read_change_receipt(target, undo_id) == undone
    assert client.read_change_receipt(peer, undo_id) == {"status": "not-found"}
    assert client.undo_change(target, request_id=undo_id, expected_revision=revision + 1) == undone
    check_state(revision + 2, before)
    observe(before)
    return applied
