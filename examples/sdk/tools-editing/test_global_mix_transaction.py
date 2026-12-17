"""Verify confirmed batch Apply and Undo with captured device state."""

import json
import sys
import unittest

from check_native_parameter import open_native
from global_mix_transaction import restore_mix_checkpoint
from ostf_sdk import ByteSequence
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from test_plugin_parameter import SimulatedReverb


class Device(SimulatedReverb):
    def __init__(self, format_name):
        super().__init__()
        self.format = format_name
        self.plugin_id = "reference-device"
        self.fail_write = False
        self.failed_restore_values = set()

    def capture_state(self):
        return str(self.value).encode()

    def restore_state(self, source):
        value = float(source)
        if value in self.failed_restore_values:
            return False
        self.value = value if b"." in source else int(value)
        return True

    def compare_and_set(self, revision, parameter_id, before, after):
        result = super().compare_and_set(revision, parameter_id, before, after)
        return {"status": "stale"} if self.fail_write else result


def open_mix(backends, enabled=True):
    def layout():
        return {
            "tracks": [{"trackId": key, "trackType": "audio", "name": key, "enabled": True, "mute": False, "solo": False}
                       for key in backends],
            "instances": [{"instanceId": key, "trackId": key, "kind": "effect", "bypass": False, "position": 0}
                          for key in backends],
            "connections": [],
        }

    return ReferencePluginSession("mix", backends, lambda _: True, lambda *_: True,
                                  capture_inventory_layout=layout, enable_global_mix_transactions=enabled)


def client_for(session, confirm=lambda *_: True):
    return ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm, allows_inventory_track=lambda _: True)


def proposal(client):
    changes = []
    for key, after in (("first", 25), ("second", 75)):
        catalog = client.read_catalog(key)
        parameter = catalog["parameters"][0]
        changes.append({"trackId": key, "instanceId": key, **catalog["plugin"], "parameterId": parameter["id"],
                        "catalogRevision": catalog["catalogRevision"], "unit": parameter["unit"],
                        "before": parameter["value"], "after": after})
    return json.dumps({"revision": 1, "operation": "set-global-mix-parameters", "target": "global-mix",
                       "input": {"projectId": catalog["projectId"], "projectRevision": catalog["projectRevision"],
                                 "reason": "Review two gain controls", "changes": changes}}).encode()


def states(backends):
    return {key: backend.capture_state() for key, backend in backends.items()}


class GlobalMixTransactionTests(unittest.TestCase):
    def setUp(self):
        self.backends = {"first": Device("vst3"), "second": Device("clap")}
        self.session = open_mix(self.backends)
        self.client = client_for(self.session)

    def test_apply_and_undo_publish_one_revision_each(self):
        original = states(self.backends)
        publications = []

        def capture():
            publications.append(states(self.backends))
            return {key: ByteSequence.capture(value, 4096) for key, value in publications[-1].items()}

        sync = self.session.enable_project_sync(capture)
        request = proposal(self.client)
        committed = self.client.apply_global_mix_batch(request)
        self.assertEqual(committed, {"status": "applied", "revision": 2, "changed": 2})
        self.assertEqual(sync.project_revision, 2)
        self.assertEqual(len(publications), 2)
        self.assertEqual(self.client.apply_global_mix_batch(request), {"status": "stale"})
        self.assertEqual(client_for(self.session).undo_global_mix_batch(2), {"status": "no-undo"})
        self.assertEqual(self.client.undo_global_mix_batch(2), {"status": "applied", "revision": 3, "changed": 2})
        self.assertEqual(sync.project_revision, 3)
        self.assertEqual(states(self.backends), original)
        self.assertEqual(len(publications), 3)
        self.assertEqual(self.client.undo_global_mix_batch(3), {"status": "no-undo"})

    def test_receipts_bind_exact_request_and_current_grants(self):
        prompts = []
        writable = True
        visible_tracks = set(self.backends)
        client = ReferenceParameterClient(
            self.session, lambda _: True, lambda _key, access, _parameter: access == "read" or writable,
            lambda action, *_: prompts.append(action) or True, allows_inventory_track=visible_tracks.__contains__,
        )
        request = proposal(client)
        applied = client.apply_global_mix_batch(request, request_id="apply")
        self.assertEqual(applied, {"status": "applied", "revision": 2, "changed": 2})
        self.assertEqual(client.read_global_mix_batch_receipt("apply"), applied)
        self.assertEqual(client_for(self.session).read_global_mix_batch_receipt("apply"), {"status": "not-found"})
        self.assertEqual(client.apply_global_mix_batch(request + b" ", request_id="apply"), {"status": "request-id-conflict"})
        self.assertEqual(client.undo_global_mix_batch(2, request_id="apply"), {"status": "request-id-conflict"})
        self.assertEqual(client.apply_global_mix_batch(request, request_id="apply"), applied)
        writable = False
        self.assertEqual(client.read_global_mix_batch_receipt("apply"), {"status": "denied"})
        self.assertEqual(client.apply_global_mix_batch(request, request_id="apply"), {"status": "denied"})
        writable = True
        visible_tracks.remove("second")
        self.assertEqual(client.read_global_mix_batch_receipt("apply"), {"status": "denied"})
        visible_tracks.add("second")
        undone = client.undo_global_mix_batch(2, request_id="undo")
        self.assertEqual(undone, {"status": "applied", "revision": 3, "changed": 2})
        self.assertEqual(client.undo_global_mix_batch(2, request_id="undo"), undone)
        self.assertEqual(client.undo_global_mix_batch(3, request_id="undo"), {"status": "request-id-conflict"})
        self.assertEqual(client.read_global_mix_batch_receipt("apply"), applied)
        self.assertEqual(prompts, ["apply-global-mix-batch", "undo-global-mix-batch"])
        client.close()
        self.assertEqual(client.read_global_mix_batch_receipt("undo"), {"status": "denied"})

    def test_retry_during_confirmation_does_not_commit_twice(self):
        nested = []
        first_prompt = True

        def confirm(_action, _target, source):
            nonlocal first_prompt
            if first_prompt:
                first_prompt = False
                nested.append(client.apply_global_mix_batch(source, request_id="same"))
            return True

        client = client_for(self.session, confirm)
        result = client.apply_global_mix_batch(proposal(client), request_id="same")
        self.assertEqual(result, {"status": "applied", "revision": 2, "changed": 2})
        self.assertEqual(nested, [result])
        self.assertEqual(client.read_catalog("first")["projectRevision"], 2)

    def test_receipt_survives_pending_project_sync_publication(self):
        can_publish = True

        def capture():
            if not can_publish:
                raise OSError("publication paused")
            return {key: ByteSequence.capture(value, 4096) for key, value in states(self.backends).items()}

        sync = self.session.enable_project_sync(capture)
        can_publish = False
        request = proposal(self.client)
        applied = {"status": "applied", "revision": 2, "changed": 2}
        pending = {**applied, "sync": "pending"}
        self.assertEqual(self.client.apply_global_mix_batch(request, request_id="mix"), pending)
        self.assertEqual(self.client.apply_global_mix_batch(request, request_id="mix"), pending)
        self.assertEqual(sync.project_revision, 1)
        can_publish = True
        self.assertTrue(self.session.flush_project_sync())
        self.assertEqual(sync.project_revision, 2)
        self.assertEqual(self.client.read_global_mix_batch_receipt("mix"), applied)

    def test_failed_second_write_rolls_back_both_without_publishing(self):
        original = states(self.backends)
        self.backends["second"].fail_write = True
        request = proposal(self.client)
        result = self.client.apply_global_mix_batch(request, request_id="batch")
        self.assertEqual(result, {"status": "rolled-back", "cause": "device-write-failed", "instanceId": "second"})
        self.assertEqual(states(self.backends), original)
        self.assertEqual(self.client.read_catalog("second")["projectRevision"], 1)
        self.assertEqual(self.client.undo_global_mix_batch(1), {"status": "no-undo"})
        self.assertEqual(self.client.read_global_mix_batch_receipt("batch"), {"status": "not-found"})
        self.backends["second"].fail_write = False
        self.assertEqual(self.client.apply_global_mix_batch(request, request_id="batch")["status"], "applied")

    def test_mismatched_device_readback_rolls_back(self):
        original = states(self.backends)
        device = self.backends["second"]
        compare_and_set = device.compare_and_set

        def changes_value_after_reporting_success(*args):
            result = compare_and_set(*args)
            device.value = 60
            return result

        device.compare_and_set = changes_value_after_reporting_success
        self.assertEqual(self.client.apply_global_mix_batch(proposal(self.client)),
                         {"status": "rolled-back", "cause": "readback-mismatch", "instanceId": "second"})
        self.assertEqual(states(self.backends), original)
        self.assertEqual(self.client.read_catalog("first")["projectRevision"], 1)

    def test_incomplete_rollback_lists_failed_device_and_closes_session(self):
        self.backends["second"].fail_write = True
        self.backends["first"].failed_restore_values.add(35)
        result = self.client.apply_global_mix_batch(proposal(self.client))
        self.assertEqual(result, {"status": "rollback-incomplete", "unrestoredInstances": ["first"]})
        self.assertEqual(self.backends["second"].capture_state(), b"35")
        self.assertEqual(self.client.read_global_inventory(), {"status": "denied"})

    def test_missing_state_snapshot_refuses_apply_undo_and_reload(self):
        device = self.backends["second"]
        capture = device.capture_state
        original = states(self.backends)
        request = proposal(self.client)
        device.capture_state = lambda: None
        self.assertEqual(self.client.apply_global_mix_batch(request, request_id="batch"),
                         {"status": "device-state-unavailable"})
        self.assertEqual(self.client.read_global_mix_batch_receipt("batch"), {"status": "not-found"})
        self.assertEqual(self.client.read_catalog("first")["projectRevision"], 1)
        self.assertEqual(restore_mix_checkpoint(self.backends, original, lambda: True),
                         {"status": "device-state-unavailable"})
        device.capture_state = capture
        self.assertEqual(states(self.backends), original)
        self.assertEqual(self.client.apply_global_mix_batch(request, request_id="batch")["revision"], 2)
        edited = states(self.backends)
        device.capture_state = lambda: None
        self.assertEqual(self.client.undo_global_mix_batch(2), {"status": "device-state-unavailable"})
        self.assertEqual(self.client.read_catalog("first")["projectRevision"], 2)
        device.capture_state = capture
        self.assertEqual(states(self.backends), edited)
        self.assertEqual(self.client.undo_global_mix_batch(2)["revision"], 3)
        self.assertEqual(states(self.backends), original)

    def test_undo_checks_opaque_state_after_all_devices_restore(self):
        first, second = self.backends.values()
        capture, restore_second = second.capture_state, second.restore_state
        restore_first = first.restore_state
        opaque = b"|original"

        def restore_with_opaque(source):
            nonlocal opaque
            value, suffix = source.split(b"|")
            opaque = b"|" + suffix
            return restore_second(value)

        def modifies_second_state_on_undo(source):
            nonlocal opaque
            result = restore_first(source)
            if source == b"35":
                opaque = b"|changed"
            return result

        second.capture_state = lambda: capture() + opaque
        second.restore_state = restore_with_opaque
        first.restore_state = modifies_second_state_on_undo
        self.assertEqual(self.client.apply_global_mix_batch(proposal(self.client))["revision"], 2)
        edited = states(self.backends)
        self.assertEqual(self.client.undo_global_mix_batch(2),
                         {"status": "rolled-back", "cause": "readback-mismatch"})
        self.assertEqual(states(self.backends), edited)
        self.assertEqual(self.client.read_catalog("second")["projectRevision"], 2)
        first.restore_state = restore_first
        self.assertEqual(self.client.undo_global_mix_batch(2)["revision"], 3)
        self.assertEqual(second.capture_state(), b"35|original")

    def test_later_restore_invalidates_previously_restored_device(self):
        first, second = self.backends.values()
        restore = first.restore_state

        def changes_second_device(state):
            result = restore(state)
            second.value = 60
            return result

        first.restore_state = changes_second_device
        second.fail_write = True
        self.assertEqual(self.client.apply_global_mix_batch(proposal(self.client)),
                         {"status": "rollback-incomplete", "unrestoredInstances": ["second"]})
        self.assertEqual(first.capture_state(), b"35")
        self.assertEqual(second.capture_state(), b"60")
        self.assertEqual(self.client.read_global_inventory(), {"status": "denied"})

    def test_failed_undo_restores_committed_values_and_can_retry(self):
        original = states(self.backends)
        self.client.apply_global_mix_batch(proposal(self.client))
        edited = states(self.backends)
        self.backends["first"].failed_restore_values.add(35)
        self.assertEqual(self.client.undo_global_mix_batch(2),
                         {"status": "rolled-back", "cause": "device-write-failed", "instanceId": "first"})
        self.assertEqual(states(self.backends), edited)
        self.assertEqual(self.client.read_catalog("first")["projectRevision"], 2)
        self.backends["first"].failed_restore_values.clear()
        self.assertEqual(self.client.undo_global_mix_batch(2), {"status": "applied", "revision": 3, "changed": 2})
        self.assertEqual(states(self.backends), original)

    def test_decline_revocation_and_changed_device_prevent_commit(self):
        original = states(self.backends)
        decline = client_for(self.session, lambda *_: False)
        self.assertEqual(decline.apply_global_mix_batch(proposal(decline)), {"status": "confirmation-declined"})
        self.assertEqual(states(self.backends), original)
        disabled = client_for(open_mix(self.backends, enabled=False))
        self.assertEqual(disabled.apply_global_mix_batch(proposal(disabled)), {"status": "unsupported"})
        active = True

        def revoke(*_):
            nonlocal active
            active = False
            return True

        revoked = ReferenceParameterClient(self.session, lambda _: True, lambda *_: True, revoke, active=lambda: active,
                                           allows_inventory_track=lambda _: True)
        self.assertEqual(revoked.apply_global_mix_batch(proposal(revoked)), {"status": "denied"})
        self.assertEqual(states(self.backends), original)
        self.client.apply_global_mix_batch(proposal(self.client))
        self.backends["first"].value = 50
        changed = states(self.backends)
        self.assertEqual(self.client.undo_global_mix_batch(2)["status"], "rejected")
        self.assertEqual(states(self.backends), changed)

    def test_cancellation_after_first_backend_write_rolls_back(self):
        class Cancelled(Exception):
            pass

        original = states(self.backends)
        calls = 0

        def cancel():
            nonlocal calls
            calls += 1
            if calls == 2:
                raise Cancelled()

        with self.assertRaises(Cancelled):
            self.client.apply_global_mix_batch(proposal(self.client), before_write=cancel)
        self.assertEqual(states(self.backends), original)
        self.assertEqual(self.client.read_catalog("first")["projectRevision"], 1)

    def test_undo_rejects_raw_state_drift_even_when_parameters_match(self):
        self.client.apply_global_mix_batch(proposal(self.client))
        device = self.backends["first"]
        capture = device.capture_state
        device.capture_state = lambda: capture() + b"extra"
        changed = states(self.backends)
        self.assertEqual(self.client.undo_global_mix_batch(2), {"status": "stale"})
        self.assertEqual(states(self.backends), changed)


def check_native(paths):
    with open_native(paths[:2], clap=False) as first, open_native(paths[2:], clap=True) as second:
        backends = {"first": first, "second": second}
        original = states(backends)
        session = open_mix(backends)
        client = client_for(session)
        request = proposal(client)
        applied = client.apply_global_mix_batch(request, request_id="native-apply")
        assert applied == {"status": "applied", "revision": 2, "changed": 2}, applied
        assert client.apply_global_mix_batch(request, request_id="native-apply") == applied
        assert [client.read_catalog(key)["parameters"][0]["value"] for key in backends] == [25, 75]
        undone = client.undo_global_mix_batch(2, request_id="native-undo")
        assert undone == {"status": "applied", "revision": 3, "changed": 2}, undone
        assert client.undo_global_mix_batch(2, request_id="native-undo") == undone
        assert [backend.applications for backend in backends.values()] == [[25], [75]]
        assert states(backends) == original
        print("Native VST3 and CLAP batch retries recovered receipts without duplicate writes. One Undo restored both original states.")


if __name__ == "__main__":
    if len(sys.argv) == 6 and sys.argv[1] == "--native":
        check_native(sys.argv[2:])
    else:
        unittest.main()
