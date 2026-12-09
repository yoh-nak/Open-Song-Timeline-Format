"""Exercise a mixed-format inventory with fixture host facts and caller grants."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "sdk" / "python" / "src"))

from global_mix_inventory import build_global_plugin_inventory
from effect_chain_insert import StagedEffect
from immediate_parameter_replay import make_typed_request
from ostf_sdk import ByteSequence
from parameter_pipe import (
    EFFECT_CHAIN_APPLY_METHOD, EFFECT_CHAIN_METHOD, EFFECT_CHAIN_PREVIEW_METHOD, EFFECT_CHAIN_RECEIPT_METHOD,
    EFFECT_CHAIN_UNDO_METHOD, GLOBAL_BATCH_PREVIEW_METHOD, GLOBAL_INVENTORY_METHOD,
    EFFECT_INSERT_APPLY_METHOD, EFFECT_INSERT_CANDIDATES_METHOD, EFFECT_INSERT_PREVIEW_METHOD,
    EFFECT_INSERT_RECEIPT_METHOD, EFFECT_INSERT_UNDO_METHOD,
    dispatch_parameter_frame, serve_parameter_pipe,
)
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from test_plugin_parameter import SimulatedReverb


def sample_snapshot():
    catalog = json.loads((ROOT / "sdk/fixtures/tool-parameter-catalog.json").read_bytes())["catalog"]
    tracks = [{"trackId": identity, "name": identity, "trackType": kind, "enabled": True, "mute": False, "solo": False}
              for identity, kind in (("keys", "instrument"), ("vocal", "audio"), ("room", "return"),
                                     ("band", "bus"), ("mix", "master"), ("hidden", "midi"))]
    placements = (("keys", "keys-eq", "vst3", 2), ("keys", "piano", "vst3", 0),
                  ("room", "vocal-reverb", "clap", 0), ("band", "bus-eq", "vst3", 0),
                  ("mix", "limiter", "au", 0), ("hidden", "secret", "clap", 0))
    instances = [
        {"trackId": track, "instanceId": identity, "format": format_name,
         "pluginId": {"keys-eq": "eq", "bus-eq": "eq", "vocal-reverb": "org.example.reverb"}.get(identity, identity),
         "position": position, "bypass": identity == "bus-eq",
         "kind": "instrument" if identity == "piano" else "effect", "nativeState": "private"}
        for track, identity, format_name, position in placements
    ]
    connections = [
        {"connectionId": identity, "sourceTrackId": source, "destinationTrackId": target, "kind": kind}
        for identity, source, target, kind in (
            ("main", "keys", "band", "output"), ("aux", "keys", "room", "send"),
            ("return", "room", "band", "output"), ("sum", "band", "mix", "output"),
            ("detector", "vocal", "band", "sidechain"), ("feedback", "band", "room", "send"),
            ("hidden-edge", "hidden", "mix", "output"),
        )
    ]
    eq_catalogs = [
        {**catalog, "instanceId": instance_id, "plugin": {"format": "vst3", "pluginId": "eq"},
         "catalogRevision": revision,
         "parameters": [{**catalog["parameters"][0], "semantic": {"id": "mix.wet", "source": "host"},
                         "value": mix}]}
        for instance_id, revision, mix in (("keys-eq", 3, 50), ("bus-eq", 6, 75))
    ]
    return {"projectId": "song-session", "projectRevision": 5, "tracks": tracks,
            "instances": instances, "connections": connections, "catalogs": [catalog, *eq_catalogs]}


def view(snapshot):
    return build_global_plugin_inventory(
        snapshot, visible_tracks={"keys", "vocal", "room", "band", "mix"},
        visible_instances={"keys-eq", "piano", "vocal-reverb", "bus-eq", "secret"},
    )


def reference_session(*, capture=True, layout=None, replace_effect_layout=None, commit_effect_layout=None,
                      capture_effect_insert_candidates=None, stage_effect_insert=None):
    layout = sample_snapshot() if layout is None else layout
    backends = {}
    for row in layout["instances"]:
        backend = SimulatedReverb()
        backend.format, backend.plugin_id = row["format"], row["pluginId"]
        backends[row["instanceId"]] = backend
    return ReferencePluginSession("song-session", backends, lambda _: True, lambda *_: True,
                                  capture_inventory_layout=(lambda: layout) if capture else None,
                                  replace_effect_layout=replace_effect_layout, commit_effect_layout=commit_effect_layout,
                                  capture_effect_insert_candidates=capture_effect_insert_candidates,
                                  stage_effect_insert=stage_effect_insert)


def reference_client(session, *, enabled=True):
    return ReferenceParameterClient(
        session, lambda instance: instance != "limiter", lambda _instance, _access, parameter: parameter == "wet",
        lambda *_: True, allows_inventory_track=(lambda track: track != "hidden") if enabled else None,
    )


def wire_request(method, **fields):
    return json.dumps({"method": method, **fields}).encode() + b"\n"


def reorder_fixture():
    layout = sample_snapshot()
    next(row for row in layout["instances"] if row["instanceId"] == "bus-eq").update(trackId="keys", position=1)
    request = {
        "revision": 1, "operation": "reorder-effect-chain", "target": "effect-chain",
        "input": {"projectId": "song-session", "projectRevision": 1, "trackId": "keys",
                  "before": ["bus-eq", "keys-eq"], "after": ["keys-eq", "bus-eq"]},
    }
    return layout, json.dumps(request).encode()


def reorder_client(session, *, confirm=lambda *_: True, allows_reorder=lambda _: True, allows_insert=None):
    return ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm,
                                    allows_inventory_track=lambda _: True, allows_effect_reorder=allows_reorder,
                                    allows_effect_insert=allows_insert)


def insert_fixture_offer(_track):
    return {
        "catalogRevision": 4,
        "effects": [
            {"format": "clap", "pluginId": "fixture.echo", "displayName": "Echo", "path": "/internal/plugin.clap"},
            {"format": "vst3", "pluginId": "fixture.echo", "displayName": "Other Echo"},
            {"format": "portable-dsp", "pluginId": "fixture.filter", "displayName": "Filter"},
        ],
    }


def insert_fixture_request(**overrides):
    return json.dumps({
        "revision": 1, "operation": "insert-effect", "target": "effect-chain",
        "input": {"projectId": "song-session", "projectRevision": 1, "catalogRevision": 4,
                  "trackId": "keys", "before": ["bus-eq", "keys-eq"], "afterInstanceId": "bus-eq",
                  "plugin": {"format": "clap", "pluginId": "fixture.echo"}, **overrides},
    })


class GlobalMixInventoryTests(unittest.TestCase):
    def test_effect_insert_wire_receipts_bind_origin_and_request_identity(self):
        layout, _ = reorder_fixture()
        staged = []
        discarded = []
        allowed = True

        def replace(expected, candidate):
            self.assertEqual(layout, expected)
            layout.update(candidate)
            return True

        def stage(key, _):
            staged.append(key)
            backend = SimulatedReverb()
            backend.format, backend.plugin_id = "clap", "fixture.echo"
            return StagedEffect(backend, lambda: discarded.append(key))

        session = reference_session(layout=layout, replace_effect_layout=replace,
                                    capture_effect_insert_candidates=insert_fixture_offer, stage_effect_insert=stage)
        client = reorder_client(session, allows_insert=lambda *_: allowed)
        peer = reorder_client(session, allows_insert=lambda *_: True)
        read_only = reorder_client(session)

        def call(method, **fields):
            return dispatch_parameter_frame(client, wire_request(method, **fields))

        self.assertIn("insert-effect", {row["operation"] for row in call("describe")["proposalCapabilities"]["operations"]})
        denied_offer = dispatch_parameter_frame(read_only, wire_request("describe"))
        self.assertNotIn(EFFECT_INSERT_APPLY_METHOD, {row["name"] for row in denied_offer["methods"]})
        request = insert_fixture_request()
        applied = call(EFFECT_INSERT_APPLY_METHOD, proposal=request, requestId="apply")
        self.assertEqual(applied, {"status": "applied", "revision": 2, "instanceId": staged[0]})
        self.assertEqual(call(EFFECT_INSERT_APPLY_METHOD, proposal=request, requestId="apply"), applied)
        self.assertEqual(call(EFFECT_INSERT_APPLY_METHOD, proposal=request + " ", requestId="apply"),
                         {"status": "request-id-conflict"})
        self.assertEqual(call(EFFECT_INSERT_UNDO_METHOD, projectRevision=2, requestId="apply"),
                         {"status": "request-id-conflict"})
        self.assertEqual(peer.read_effect_insert_receipt("apply"), {"status": "not-found"})
        allowed = False
        self.assertEqual(call(EFFECT_INSERT_RECEIPT_METHOD, requestId="apply"), {"status": "denied"})
        allowed = True
        undone = {"status": "applied", "revision": 3}
        self.assertEqual(call(EFFECT_INSERT_UNDO_METHOD, projectRevision=2, requestId="undo"), undone)
        self.assertEqual(call(EFFECT_INSERT_UNDO_METHOD, projectRevision=2, requestId="undo"), undone)
        self.assertEqual(call(EFFECT_INSERT_RECEIPT_METHOD, requestId="undo"), undone)
        self.assertEqual(call(EFFECT_INSERT_RECEIPT_METHOD, requestId="apply"), applied)
        self.assertEqual(staged, discarded)
        self.assertEqual(len(staged), 1)
        client.close()
        self.assertEqual(call(EFFECT_INSERT_RECEIPT_METHOD, requestId="undo"), {"status": "denied"})
        peer.close()
        read_only.close()

    def test_insert_registers_an_instance_and_publishes_after_readback(self):
        layout, _ = reorder_fixture()
        original = deepcopy(layout)
        discarded = []

        def replace(expected, candidate):
            self.assertEqual(layout, expected)
            layout.update(candidate)
            return True

        def stage(key, preview):
            self.assertEqual(preview["plugin"]["pluginId"], "fixture.echo")
            backend = SimulatedReverb()
            backend.format, backend.plugin_id = "clap", "fixture.echo"
            return StagedEffect(backend, lambda: discarded.append(key))

        session = reference_session(layout=layout, replace_effect_layout=replace,
                                    capture_effect_insert_candidates=insert_fixture_offer, stage_effect_insert=stage)
        client = reorder_client(session, allows_insert=lambda *_: True)
        peer = reorder_client(session, allows_insert=lambda *_: True)
        observer = ReferenceParameterClient(session, lambda key: not key.startswith("effect."), lambda *_: True,
                                            lambda *_: True, allows_inventory_track=lambda _: True)
        sync = session.enable_project_sync(lambda: {"all": ByteSequence.capture(json.dumps(layout).encode(), 65536)})
        result = client.apply_effect_insertion(insert_fixture_request().encode())
        self.assertEqual(result["status"], "applied")
        key = result["instanceId"]
        self.assertTrue(key.startswith("effect."))
        self.assertEqual(sync.project_revision, 2)
        self.assertEqual([row["instanceId"] for row in client.read_effect_chain("keys", 2)["chain"]["effects"]],
                         ["bus-eq", key, "keys-eq"])
        self.assertEqual(client.read_catalog(key)["plugin"], {"format": "clap", "pluginId": "fixture.echo"})
        self.assertIsNone(observer.read_catalog(key))
        self.assertNotIn(key, {row["instanceId"] for row in observer.list_instances()})
        self.assertEqual(client.apply_effect_insertion(insert_fixture_request().encode()), {"status": "stale"})
        self.assertEqual(discarded, [])
        self.assertEqual(peer.undo_effect_insertion(2), {"status": "no-undo"})
        self.assertEqual(client.undo_effect_insertion(1), {"status": "stale"})
        self.assertEqual(client.undo_effect_insertion(2), {"status": "applied", "revision": 3})
        self.assertEqual(discarded, [key])
        self.assertEqual(layout, original)
        self.assertEqual(sync.project_revision, 3)
        self.assertIsNone(client.read_catalog(key))
        self.assertIsNone(peer.read_catalog(key))
        self.assertNotIn(key, {row["instanceId"] for row in peer.list_instances()})
        self.assertEqual(client.undo_effect_insertion(3), {"status": "no-undo"})
        client.close()
        peer.close()
        observer.close()

    def test_failed_insert_undo_keeps_backend_and_can_retry(self):
        layout, _ = reorder_fixture()
        discarded = []
        refuse = False

        def replace(expected, candidate):
            self.assertEqual(layout, expected)
            layout.update(candidate)
            if refuse and len(expected["instances"]) > len(candidate["instances"]):
                layout["instances"][-1]["bypass"] = True
            return True

        def stage(key, _):
            backend = SimulatedReverb()
            backend.format, backend.plugin_id = "clap", "fixture.echo"
            return StagedEffect(backend, lambda: discarded.append(key))

        session = reference_session(layout=layout, replace_effect_layout=replace,
                                    capture_effect_insert_candidates=insert_fixture_offer, stage_effect_insert=stage)
        allowed = True
        client = reorder_client(session, allows_insert=lambda *_: allowed)
        key = client.apply_effect_insertion(insert_fixture_request().encode())["instanceId"]
        inserted = deepcopy(layout)
        allowed = False
        self.assertEqual(client.undo_effect_insertion(2), {"status": "denied"})
        allowed = True
        refuse = True
        self.assertEqual(client.undo_effect_insertion(2), {"status": "rolled-back", "cause": "topology-readback"})
        self.assertEqual(layout, inserted)
        self.assertEqual(discarded, [])
        self.assertIsNotNone(client.read_catalog(key))
        refuse = False
        self.assertEqual(client.undo_effect_insertion(2), {"status": "applied", "revision": 3})
        self.assertEqual(discarded, [key])
        client.close()

    def test_failed_or_revoked_insertion_discards_staged_backend(self):
        for mode in ("readback", "grant", "factory"):
            with self.subTest(mode=mode):
                layout, _ = reorder_fixture()
                original = deepcopy(layout)
                allowed = True
                discarded = []
                writes = []

                def replace(expected, candidate):
                    self.assertEqual(layout, expected)
                    layout.update(candidate)
                    writes.append(True)
                    if len(writes) == 1:
                        layout["instances"][-1]["bypass"] = True
                    return True

                def stage(key, _preview):
                    nonlocal allowed
                    if mode == "grant":
                        allowed = False
                    backend = SimulatedReverb()
                    backend.format, backend.plugin_id = "clap", "wrong" if mode == "factory" else "fixture.echo"
                    return StagedEffect(backend, lambda: discarded.append(key))

                session = reference_session(layout=layout, replace_effect_layout=replace,
                                            capture_effect_insert_candidates=insert_fixture_offer,
                                            stage_effect_insert=stage)
                client = reorder_client(session, allows_insert=lambda *_: allowed)
                result = client.apply_effect_insertion(insert_fixture_request().encode())
                expected = {"readback": "rolled-back", "grant": "unavailable", "factory": "factory-unavailable"}
                self.assertEqual(result["status"], expected[mode])
                self.assertEqual(len(discarded), 1)
                self.assertEqual(len(writes), 2 if mode == "readback" else 0)
                self.assertEqual(layout, original)
                self.assertEqual(session.catalog("keys-eq")["projectRevision"], 1)
                self.assertIsNone(client.read_catalog(discarded[0]))
                client.close()

    def test_effect_insert_preview_binds_offered_identity_chain_and_revision(self):
        layout, _ = reorder_fixture()
        offer = insert_fixture_offer("keys")
        session = reference_session(layout=layout, capture_effect_insert_candidates=lambda _: offer)
        client = reorder_client(session, allows_insert=lambda _, fmt, _id: fmt != "vst3")

        def call(method, **kwargs):
            return dispatch_parameter_frame(client, wire_request(method, **kwargs))

        def preview(**overrides):
            return call(EFFECT_INSERT_PREVIEW_METHOD, proposal=insert_fixture_request(**overrides))

        offered = call(EFFECT_INSERT_CANDIDATES_METHOD, trackId="keys", projectRevision=1)
        self.assertEqual(offered["effects"], [{"format": "clap", "pluginId": "fixture.echo", "displayName": "Echo"},
                                              {"format": "portable-dsp", "pluginId": "fixture.filter", "displayName": "Filter"}])
        self.assertEqual(preview(), {"status": "checked", "trackId": "keys", "projectRevision": 1,
                                     "catalogRevision": 4, "plugin": offered["effects"][0], "afterInstanceId": "bus-eq",
                                     "effectIndex": 1})
        self.assertEqual(preview(trackId="vocal", before=[], afterInstanceId=None)["effectIndex"], 0)
        self.assertEqual(preview(before=["keys-eq"]), {"status": "stale"})
        self.assertEqual(preview(projectRevision=2), {"status": "stale"})
        self.assertEqual(preview(afterInstanceId="piano"), {"status": "invalid-proposal"})
        self.assertEqual(preview(plugin={"format": "vst3", "pluginId": "fixture.echo"}), {"status": "unavailable"})
        self.assertEqual(preview(plugin={"format": "clap", "pluginId": "fixture.echo", "path": "/x"}),
                         {"status": "invalid-proposal"})
        offer["catalogRevision"] = 5
        self.assertEqual(preview(), {"status": "stale"})
        offer["effects"].append(offer["effects"][0])
        self.assertEqual(call(EFFECT_INSERT_CANDIDATES_METHOD, trackId="keys", projectRevision=1),
                         {"status": "catalog-unavailable"})
        hidden = ReferenceParameterClient(session, lambda key: key != "bus-eq", lambda *_: True, lambda *_: True,
                                          allows_inventory_track=lambda _: True, allows_effect_insert=lambda *_: True)
        self.assertEqual(hidden.preview_effect_insertion(insert_fixture_request().encode()), {"status": "denied"})
        disabled = reorder_client(session)
        names = {row["name"] for row in dispatch_parameter_frame(disabled, wire_request("describe"))["methods"]}
        self.assertNotIn(EFFECT_INSERT_PREVIEW_METHOD, names)
        self.assertNotIn(EFFECT_INSERT_CANDIDATES_METHOD, names)
        self.assertEqual(client.read_effect_chain("keys", 1)["chain"]["supportedOperations"], [])
        self.assertEqual(session.catalog("keys-eq")["projectRevision"], 1)

    def test_staged_effect_reorder_rechecks_write_grant_before_committing(self):
        layout, request = reorder_fixture()
        original = deepcopy(layout)
        allowed = True

        def commit(expected, candidate, before_commit):
            nonlocal allowed
            self.assertEqual(layout, expected)
            self.assertNotEqual(candidate, layout)
            allowed = False
            before_commit()
            self.fail("The adapter proceeded past the revoked track grant")

        session = reference_session(layout=layout, commit_effect_layout=commit)
        client = reorder_client(session, allows_reorder=lambda _: allowed)
        self.assertEqual(client.apply_effect_chain(request, request_id="reorder"), {"status": "denied"})
        self.assertEqual(layout, original)
        self.assertEqual(client.read_effect_chain_receipt("reorder"), {"status": "not-found"})
        self.assertEqual(session.catalog("keys-eq")["projectRevision"], 1)

    def test_effect_reorder_receipts_bind_requests_and_current_grants(self):
        layout, request = reorder_fixture()
        approvals = []
        writable = True

        def replace(expected, candidate):
            self.assertEqual(expected, layout)
            layout.update(candidate)
            return True

        session = reference_session(layout=layout, replace_effect_layout=replace)
        client = reorder_client(session, confirm=lambda *prompt: approvals.append(prompt) or True,
                                allows_reorder=lambda _: writable)
        other = reference_client(session)

        def call(method, **fields):
            return dispatch_parameter_frame(client, wire_request(method, **fields))

        offer = call("describe")
        advertised = {method["name"]: method for method in offer["methods"]}
        self.assertTrue(advertised[EFFECT_CHAIN_APPLY_METHOD]["hostConfirmation"])
        self.assertTrue(advertised[EFFECT_CHAIN_UNDO_METHOD]["hostConfirmation"])
        self.assertFalse(advertised[EFFECT_CHAIN_RECEIPT_METHOD]["hostConfirmation"])
        self.assertEqual(call(EFFECT_CHAIN_METHOD, trackId="keys", projectRevision=1)["chain"]["supportedOperations"],
                         ["reorder"])
        self.assertEqual(dispatch_parameter_frame(other, wire_request(EFFECT_CHAIN_APPLY_METHOD,
                                                                     proposal=request.decode(), requestId="apply")),
                         {"status": "invalid-request"})
        applied = {"status": "applied", "revision": 2}
        self.assertEqual(call(EFFECT_CHAIN_APPLY_METHOD, proposal=request.decode(), requestId="apply"), applied)
        self.assertEqual(call(EFFECT_CHAIN_APPLY_METHOD, proposal=request.decode(), requestId="apply"), applied)
        self.assertEqual(call(EFFECT_CHAIN_APPLY_METHOD, proposal=request.decode() + " ", requestId="apply"),
                         {"status": "request-id-conflict"})
        self.assertEqual(call(EFFECT_CHAIN_UNDO_METHOD, projectRevision=2, requestId="apply"),
                         {"status": "request-id-conflict"})
        self.assertEqual(reorder_client(session).read_effect_chain_receipt("apply"), {"status": "not-found"})
        writable = False
        self.assertEqual(call(EFFECT_CHAIN_RECEIPT_METHOD, requestId="apply"), {"status": "denied"})
        writable = True
        undone = {"status": "applied", "revision": 3}
        self.assertEqual(call(EFFECT_CHAIN_UNDO_METHOD, projectRevision=2, requestId="undo"), undone)
        self.assertEqual(call(EFFECT_CHAIN_UNDO_METHOD, projectRevision=2, requestId="undo"), undone)
        self.assertEqual(call(EFFECT_CHAIN_RECEIPT_METHOD, requestId="undo"), undone)
        self.assertEqual(len(approvals), 2)
        client.close()
        self.assertEqual(call(EFFECT_CHAIN_RECEIPT_METHOD, requestId="undo"), {"status": "denied"})

    def test_reorder_and_undo_use_the_same_slots_and_publish_one_revision(self):
        layout, request = reorder_fixture()
        original = deepcopy(layout)
        prompts = []
        writes = []

        def replace(expected, after):
            self.assertEqual(layout, expected)
            writes.append(after)
            layout.update(after)
            return True

        session = reference_session(layout=layout, replace_effect_layout=replace)
        sync = session.enable_project_sync(
            lambda: {"all": ByteSequence.capture(json.dumps(layout).encode(), 65536)},
        )
        client = reorder_client(session, confirm=lambda *prompt: prompts.append(prompt) or True)
        other = reorder_client(session)
        self.assertEqual(client.apply_effect_chain(request), {"status": "applied", "revision": 2})
        published = sync.subscribe("all")
        self.assertEqual(published.project_revision, 2)
        self.assertEqual(json.loads(published.view.copy_bytes()), layout)
        self.assertEqual([row["instanceId"] for row in client.read_effect_chain("keys", 2)["chain"]["effects"]],
                         ["keys-eq", "bus-eq"])
        for row, before in zip(layout["instances"], original["instances"], strict=True):
            if row["instanceId"] in {"keys-eq", "bus-eq"}:
                self.assertEqual({**row, "position": before["position"]}, before)
            else:
                self.assertEqual(row, before)
        self.assertEqual(other.undo_effect_chain(2), {"status": "no-undo"})
        self.assertEqual(client.undo_effect_chain(1), {"status": "stale"})
        self.assertEqual(client.undo_effect_chain(2), {"status": "applied", "revision": 3})
        self.assertEqual(layout, original)
        self.assertEqual(sync.project_revision, 3)
        self.assertEqual(len(writes), 2)
        self.assertEqual([prompt[0] for prompt in prompts], ["reorder-effect-chain", "undo-effect-chain"])

    def test_effect_reorder_rolls_back_wrong_readback_and_closes_on_failed_rollback(self):
        for fail_rollback in (False, True):
            with self.subTest(fail_rollback=fail_rollback):
                layout, request = reorder_fixture()
                original = deepcopy(layout)
                writes = []

                def replace(expected, after):
                    self.assertEqual(layout, expected)
                    writes.append(after)
                    if len(writes) == 1:
                        layout.update(after)
                        # Simulate a host that also altered an unrelated bypass flag.
                        layout["instances"][-1]["bypass"] = True
                    elif not fail_rollback:
                        layout.update(after)
                    return True

                session = reference_session(layout=layout, replace_effect_layout=replace)
                client = reorder_client(session)
                result = client.apply_effect_chain(request)
                if fail_rollback:
                    self.assertEqual(result, {"status": "rollback-incomplete"})
                    self.assertEqual(client.read_effect_chain("keys", 1), {"status": "denied"})
                else:
                    self.assertEqual(result, {"status": "rolled-back", "cause": "topology-readback"})
                    self.assertEqual(layout, original)
                    self.assertEqual(client.undo_effect_chain(1), {"status": "no-undo"})

    def test_effect_reorder_respects_grants_confirmation_and_compare_and_swap(self):
        layout, request = reorder_fixture()
        writes = []
        allowed = True

        def replace(*args):
            writes.append(args)
            return False

        def revoke(*_):
            nonlocal allowed
            allowed = False
            return True

        session = reference_session(layout=layout, replace_effect_layout=replace)
        self.assertEqual(reference_client(session).apply_effect_chain(request), {"status": "unsupported"})
        self.assertEqual(reorder_client(session, confirm=lambda *_: False).apply_effect_chain(request),
                         {"status": "confirmation-declined"})
        restricted = reorder_client(session, confirm=revoke, allows_reorder=lambda _: allowed)
        self.assertEqual(restricted.apply_effect_chain(request), {"status": "denied"})
        self.assertEqual(writes, [])
        client = reorder_client(session)
        self.assertEqual(client.apply_effect_chain(request), {"status": "stale"})
        self.assertEqual(len(writes), 1)
        self.assertEqual(client.read_effect_chain("keys", 1)["status"], "ok")

    def test_previews_only_a_permutation_of_the_complete_effect_chain(self):
        layout = sample_snapshot()
        next(row for row in layout["instances"] if row["instanceId"] == "bus-eq").update(trackId="keys", position=1)
        session = reference_session(layout=layout)
        client = reference_client(session)
        hidden = ReferenceParameterClient(session, lambda key: key != "bus-eq", lambda *_: True,
                                          lambda *_: True, allows_inventory_track=lambda _: True)
        order = ["bus-eq", "keys-eq"]

        def check(connection, **overrides):
            request = {"revision": 1, "operation": "reorder-effect-chain", "target": "effect-chain",
                       "input": {"projectId": "song-session", "projectRevision": 1, "trackId": "keys",
                                 "before": order, "after": order[::-1], **overrides}}
            return dispatch_parameter_frame(connection, wire_request(EFFECT_CHAIN_PREVIEW_METHOD, proposal=json.dumps(request)))

        descriptor = dispatch_parameter_frame(client, wire_request("describe"))
        self.assertFalse(any(row["operation"] == "reorder-effect-chain"
                             for row in descriptor["proposalCapabilities"]["operations"]))
        visible = client.read_effect_chain("keys", 1)
        self.assertEqual(check(client), {"status": "checked", "projectRevision": 1, "trackId": "keys",
                                         "before": order, "after": order[::-1]})
        self.assertEqual(check(client, after=order)["status"], "unchanged")
        self.assertEqual(check(client, projectRevision=2), {"status": "stale"})
        self.assertEqual(check(client, projectId="other"), {"status": "wrong-target"})
        self.assertEqual(check(client, before=order[::-1]), {"status": "stale"})
        self.assertEqual(check(client, after=["keys-eq", "piano"]), {"status": "invalid-proposal"})
        self.assertEqual(check(client, after=["keys-eq", "keys-eq"]), {"status": "invalid-proposal"})
        self.assertEqual(check(hidden, before=["keys-eq"], after=["keys-eq"]), {"status": "denied"})
        self.assertEqual(check(hidden, trackId="invalid"), {"status": "denied"})
        self.assertEqual(client.read_effect_chain("keys", 1), visible)
        client.close()
        self.assertEqual(check(client), {"status": "denied"})
        hidden.close()

    def test_effect_chain_order_hidden_effects_and_revision(self):
        layout = sample_snapshot()
        next(row for row in layout["instances"] if row["instanceId"] == "bus-eq").update(trackId="keys", position=1)
        client = reference_client(reference_session(layout=layout))

        def call(track, revision):
            return dispatch_parameter_frame(client, wire_request(EFFECT_CHAIN_METHOD, trackId=track,
                                                                  projectRevision=revision))

        self.assertEqual(call("keys", 1), {"status": "ok", "chain": {
            "projectId": "song-session", "projectRevision": 1, "trackId": "keys", "visibility": "authorized",
            "effects": [
                {"instanceId": "bus-eq", "format": "vst3", "pluginId": "eq", "bypass": True},
                {"instanceId": "keys-eq", "format": "vst3", "pluginId": "eq", "bypass": False},
            ],
            "supportedOperations": [],
        }})
        self.assertEqual(call("mix", 1)["chain"]["effects"], [])
        self.assertEqual(call("hidden", 2), {"status": "denied"})
        self.assertEqual(call("missing", 2), {"status": "denied"})
        self.assertEqual(call("keys", 2), {"status": "stale"})
        self.assertEqual(call("keys", True), {"status": "invalid-request"})
        client.close()
        self.assertEqual(call("keys", 1), {"status": "denied"})

    def test_pipe_batch_preview_does_not_write_or_create_undo(self):
        proposal = {"revision": 1, "operation": "set-global-mix-parameters", "target": "global-mix",
                    "input": {"projectId": "song-session", "projectRevision": 1, "reason": "Test both equalizers",
                              "changes": [
                                  {"trackId": track, "instanceId": instance, "format": "vst3", "pluginId": "eq", "parameterId": "wet",
                                   "catalogRevision": 1, "before": 35, "after": after, "unit": "percent"}
                                  for track, instance, after in (("keys", "keys-eq", 60), ("band", "bus-eq", 50))
                              ]}}
        request = b"".join((wire_request("describe"), wire_request(GLOBAL_INVENTORY_METHOD),
                            wire_request(GLOBAL_BATCH_PREVIEW_METHOD, proposal=json.dumps(proposal)),
                            wire_request("undo-change", instanceId="keys-eq"), wire_request(GLOBAL_INVENTORY_METHOD)))
        completed = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--serve"], input=request,
                                   capture_output=True, timeout=15)
        self.assertEqual(completed.returncode, 0, completed.stderr.decode(errors="replace"))
        descriptor, initial, preview, undo, final = map(json.loads, completed.stdout.splitlines())
        method, = [method for method in descriptor["methods"] if method["name"] == GLOBAL_BATCH_PREVIEW_METHOD]
        self.assertFalse(method["hostConfirmation"])
        self.assertEqual(preview["status"], "checked")
        self.assertEqual([row["after"] for row in preview["targets"]], [60, 50])
        self.assertEqual(undo, {"status": "no-undo"})
        self.assertEqual(initial, final)

    def test_external_routes_require_independent_grants_and_preserve_old_shape(self):
        snapshot = sample_snapshot()
        snapshot["externalEndpoints"] = [
            {"endpointId": "mic", "direction": "input", "media": "audio", "channelCount": 1, "devicePath": "private"},
            {"endpointId": "mix", "direction": "output", "media": "audio", "channelCount": 2},
        ]
        snapshot["tracks"][1]["ports"] = [{"portId": "line", "direction": "input", "media": "audio"}]
        source = {"connectionId": "captured", "sourceExternalEndpointId": "mic",
                  "destinationTrackId": "vocal", "destinationPortId": "line", "kind": "input"}
        destination = {"connectionId": "played", "sourceTrackId": "mix",
                       "destinationExternalEndpointId": "mix", "kind": "output"}
        snapshot["connections"].extend((source, destination))
        no_grant = view(snapshot)["routingGraph"]
        self.assertNotIn("externalEndpoints", no_grant)
        self.assertNotIn("captured", json.dumps(no_grant))
        self.assertNotIn("played", json.dumps(no_grant))
        rights = {"visible_tracks": {"vocal", "mix"}, "visible_instances": set(), "visible_endpoints": {"mic", "mix"}}
        visible = build_global_plugin_inventory(snapshot, **rights)["routingGraph"]
        self.assertEqual(visible["connections"], [source, destination])
        self.assertNotIn("private", json.dumps(visible))
        rights["visible_tracks"] = {"mix"}
        without_source = build_global_plugin_inventory(snapshot, **rights)["routingGraph"]
        self.assertEqual(without_source["connections"], [destination])
        self.assertEqual([row["endpointId"] for row in without_source["externalEndpoints"]], ["mic", "mix"])

        rights["visible_tracks"] = {"vocal", "mix"}
        snapshot["externalEndpoints"][0]["direction"] = "output"
        with self.assertRaisesRegex(ValueError, "external routing direction"):
            build_global_plugin_inventory(snapshot, **rights)
        snapshot["externalEndpoints"][0].update(direction="input", media="midi")
        del snapshot["externalEndpoints"][0]["channelCount"]
        with self.assertRaisesRegex(ValueError, "different media"):
            build_global_plugin_inventory(snapshot, **rights)
        source["sourceTrackId"] = "mix"
        with self.assertRaisesRegex(ValueError, "one track or external endpoint"):
            build_global_plugin_inventory(snapshot, **rights)

    def test_plugin_metadata_preserves_partial_capabilities_without_state_payloads(self):
        snapshot = sample_snapshot()
        snapshot["instances"][0].update(
            metadata={"source": "native-descriptor", "productName": "Fixture EQ", "manufacturer": "Fixture Audio",
                      "privatePath": "private-binary"},
            stateCapabilities={"capture": True, "privatePayload": "opaque-state"},
        )
        snapshot["instances"][3]["stateCapabilities"] = {"restore": False}
        snapshot["instances"][-1]["metadata"] = {"source": "host", "productName": "secret-product"}
        inventory = view(snapshot)
        tracks = {track["trackId"]: track for track in inventory["tracks"]}
        piano, eq = tracks["keys"]["plugins"]
        bus_eq, = tracks["band"]["plugins"]
        self.assertEqual(eq["metadata"], {"source": "native-descriptor", "productName": "Fixture EQ",
                                          "manufacturer": "Fixture Audio"})
        self.assertEqual(eq["stateCapabilities"], {"capture": True})
        self.assertEqual(bus_eq["stateCapabilities"], {"restore": False})
        self.assertNotIn("metadata", piano)
        self.assertNotIn("stateCapabilities", piano)
        for private in ("private-binary", "opaque-state", "secret-product"):
            self.assertNotIn(private, json.dumps(inventory))

    def test_inventory_rejects_invalid_plugin_facts(self):
        for field, invalid in (
            ("metadata", {"source": "host", "version": ""}),
            ("metadata", {"source": "unknown", "productName": "Fixture EQ"}),
            ("metadata", {"source": "host"}),
            ("stateCapabilities", {"capture": 1}),
            ("stateCapabilities", {"opaqueState": "bytes"}),
        ):
            with self.subTest(field=field, invalid=invalid):
                snapshot = sample_snapshot()
                snapshot["instances"][0][field] = invalid
                with self.assertRaisesRegex(ValueError, "Invalid plug-in"):
                    view(snapshot)

    def test_routes_preserve_port_endpoints_and_declared_role_sources(self):
        snapshot = sample_snapshot()
        keys = snapshot["tracks"][0]
        keys["trackRole"] = {"id": "lead", "source": "user", "privateName": "private"}
        keys["ports"] = [
            {"portId": "main-out", "direction": "output", "media": "audio", "channelCount": 2},
            {"portId": "aux-out", "direction": "output", "media": "audio", "channelCount": 1,
             "driverName": "private"},
        ]
        room, band = snapshot["tracks"][2:4]
        room["ports"] = [{"portId": "effect-in", "direction": "input", "media": "audio"}]
        band["ports"] = [{"portId": "main-in", "direction": "input", "media": "audio", "channelCount": 2}]
        main, aux = snapshot["connections"][:2]
        main.update(sourcePortId="main-out", destinationPortId="main-in")
        aux.update(sourcePortId="aux-out", destinationPortId="effect-in")
        snapshot["connections"][-1]["sourcePortId"] = "hidden-out"
        inventory = view(snapshot)
        tracks = {track["trackId"]: track for track in inventory["tracks"]}
        edges = {edge["connectionId"]: edge for edge in inventory["routingGraph"]["connections"]}
        self.assertEqual(tracks["keys"]["trackRole"], {"id": "lead", "source": "user"})
        self.assertEqual([port["channelCount"] for port in tracks["keys"]["ports"]], [2, 1])
        self.assertNotIn("trackRole", tracks["band"])
        self.assertNotIn("ports", tracks["mix"])
        self.assertEqual(edges["main"], main)
        self.assertEqual(edges["aux"], aux)
        self.assertNotIn("sourcePortId", edges["return"])
        self.assertNotIn("hidden-out", json.dumps(inventory))
        self.assertNotIn("private", json.dumps(inventory))

        with self.assertRaisesRegex(ValueError, "routing port reference"):
            aux["sourcePortId"] = "main-in"
            view(snapshot)
        aux["sourcePortId"] = "aux-out"
        room["ports"][0]["media"] = "midi"
        with self.assertRaisesRegex(ValueError, "different media"):
            view(snapshot)
        room["ports"][0]["channelCount"] = 2
        with self.assertRaisesRegex(ValueError, "audio port channel count"):
            view(snapshot)

    def test_pipe_client_reads_live_catalogs_before_and_after_edit(self):
        opening_catalog = {"projectId": "song-session", "projectRevision": 1, "instanceId": "keys-eq",
                           "catalogRevision": 1, "parameters": [{"id": "wet", "value": 35, "unit": "percent"}]}
        proposal = make_typed_request(opening_catalog, 60).decode()
        request = b"".join((wire_request("describe"), wire_request(GLOBAL_INVENTORY_METHOD),
                            wire_request("apply-change", instanceId="keys-eq", proposal=proposal, requestId="mix-edit"),
                            wire_request(GLOBAL_INVENTORY_METHOD), wire_request("read-catalog", instanceId="keys-eq"),
                            wire_request("undo-change", instanceId="keys-eq"), wire_request(GLOBAL_INVENTORY_METHOD)))
        completed = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--serve"], input=request,
                                   capture_output=True, timeout=15)
        self.assertEqual(completed.returncode, 0, completed.stderr.decode(errors="replace"))
        descriptor, before, applied, after, direct, undone, final = map(json.loads, completed.stdout.splitlines())
        method, = [method for method in descriptor["methods"] if method["name"] == GLOBAL_INVENTORY_METHOD]
        self.assertFalse(method["hostConfirmation"])
        self.assertEqual(applied["status"], "applied")
        self.assertEqual(undone["status"], "applied")

        def catalogs(reply, revision):
            self.assertEqual(reply["status"], "ok")
            self.assertEqual(reply["inventory"]["projectRevision"], revision)
            result = {plugin["instanceId"]: plugin["catalog"] for track in reply["inventory"]["tracks"]
                      for plugin in track["plugins"]}
            self.assertEqual(result.keys(), {"keys-eq", "piano", "vocal-reverb", "bus-eq"})
            self.assertTrue(all(catalog["projectRevision"] == revision and
                                [p["id"] for p in catalog["parameters"]] == ["wet"] for catalog in result.values()))
            return result

        opening, changed, restored = [catalogs(reply, revision) for revision, reply in enumerate((before, after, final), 1)]
        self.assertEqual([row["keys-eq"]["parameters"][0]["value"] for row in (opening, changed, restored)], [35, 60, 35])
        self.assertEqual(changed["keys-eq"], direct["catalog"])
        self.assertEqual(changed["bus-eq"]["parameters"][0]["value"], 35)

    def test_inventory_requires_both_host_opt_in_and_a_live_track_grant(self):
        request = wire_request(GLOBAL_INVENTORY_METHOD)
        for capture, enabled in ((False, True), (True, False)):
            with self.subTest(capture=capture, enabled=enabled):
                client = reference_client(reference_session(capture=capture), enabled=enabled)
                descriptor = dispatch_parameter_frame(client, wire_request("describe"))
                self.assertNotIn(GLOBAL_INVENTORY_METHOD, {method["name"] for method in descriptor["methods"]})
                self.assertNotIn(EFFECT_CHAIN_METHOD, {method["name"] for method in descriptor["methods"]})
                self.assertEqual(dispatch_parameter_frame(client, request), {"status": "invalid-request"})
                client.close()
        client = reference_client(reference_session())
        client.close()
        self.assertEqual(dispatch_parameter_frame(client, request), {"status": "denied"})

    def test_close_during_layout_capture_withholds_inventory(self):
        active = True

        def capture():
            nonlocal active
            active = False
            return {"tracks": [], "instances": [], "connections": []}

        session = ReferencePluginSession("song-session", {}, lambda _: True, lambda *_: True,
                                         capture_inventory_layout=capture)
        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True,
                                          active=lambda: active, allows_inventory_track=lambda _: True)
        self.assertEqual(dispatch_parameter_frame(client, wire_request(GLOBAL_INVENTORY_METHOD)), {"status": "denied"})

    def test_project_view_preserves_instance_and_signal_path_identity(self):
        snapshot = sample_snapshot()
        original = deepcopy(snapshot)
        result = view(snapshot)
        tracks = {track["trackId"]: track for track in result["tracks"]}
        self.assertEqual({track["trackType"] for track in tracks.values()}, {"instrument", "audio", "return", "bus", "master"})
        self.assertEqual([plugin["instanceId"] for plugin in tracks["keys"]["plugins"]], ["piano", "keys-eq"])
        eq, bus_eq = tracks["keys"]["plugins"][1], tracks["band"]["plugins"][0]
        self.assertEqual(eq["pluginId"], bus_eq["pluginId"])
        self.assertNotEqual(eq["instanceId"], bus_eq["instanceId"])
        self.assertEqual([item["catalog"]["catalogRevision"] for item in (eq, bus_eq)], [3, 6])
        self.assertEqual([item["catalog"]["parameters"][0]["value"] for item in (eq, bus_eq)], [50, 75])
        self.assertTrue(bus_eq["bypass"])
        self.assertEqual(tracks["room"]["plugins"][0]["catalog"], snapshot["catalogs"][0])
        self.assertEqual(tracks["mix"]["plugins"], [])
        self.assertEqual({edge["connectionId"] for edge in result["routingGraph"]["connections"]},
                         {"main", "aux", "return", "sum", "detector", "feedback"})
        for private in ("secret", "hidden", "nativeState", "limiter"):
            self.assertNotIn(private, json.dumps(result))
        self.assertEqual(snapshot, original)
        full = build_global_plugin_inventory(snapshot, visible_tracks={row["trackId"] for row in snapshot["tracks"]},
                                             visible_instances={row["instanceId"] for row in snapshot["instances"]})
        self.assertEqual({plugin["format"] for track in full["tracks"] for plugin in track["plugins"]},
                         {"vst3", "clap", "au"})

    def test_refuses_an_inconsistent_capture(self):
        for field, value in (("projectRevision", 4), ("projectId", "other"),
                             ("plugin", {"format": "vst3", "pluginId": "org.example.reverb"})):
            with self.subTest(field=field):
                snapshot = sample_snapshot()
                snapshot["catalogs"][0][field] = value
                with self.assertRaisesRegex(ValueError, "Catalog does not match"):
                    view(snapshot)
        snapshot = sample_snapshot()
        snapshot["instances"].append(snapshot["instances"][0])
        with self.assertRaisesRegex(ValueError, "unique nonempty instanceId"):
            view(snapshot)
        snapshot = sample_snapshot()
        snapshot["connections"][0]["destinationTrackId"] = "removed"
        with self.assertRaisesRegex(ValueError, "Invalid routing connection"):
            view(snapshot)


if __name__ == "__main__":
    if sys.argv[1:] == ["--serve"]:
        serve_parameter_pipe(reference_client(reference_session()), sys.stdin.buffer, sys.stdout.buffer)
    else:
        unittest.main()
