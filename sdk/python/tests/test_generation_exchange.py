"""Run the same pinned Generation Exchange scenarios as the TypeScript SDK."""

import json
import runpy
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import ostf_sdk as sdk
from ostf_sdk._zip import _write_stored_ostfp

ROOT = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples"
LIMIT = 100_000
LIMITS = sdk.OstfpLimits(max_archive_bytes=1_000_000, max_expanded_bytes=1_000_000, max_members=100)


def read(name):
    return (ROOT / name).read_bytes()


def encode(message):
    return json.dumps(message, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


# Run the portable diagnostic vectors even without an extracted reference tree.
CandidateContract = runpy.run_path(str(Path(__file__).resolve().parents[3] /
                                        "examples/sdk/generation-validation/check.py"))["Contract"]


@unittest.skipUnless((ROOT / "13-generation-exchange.json").is_file(), "Extract the pinned baseline with tools/bootstrap_baseline.py")
class GenerationExchangeTests(unittest.TestCase):
    def setUp(self):
        self.submit = sdk.inspect_generation_submit_binding(
            read("11-generation-submit.json"), LIMIT, LIMIT, read("10-generative-portable-project.ostfp"),
            LIMITS, "resources/request.json",
        )
        self.scenarios = json.loads(read("13-generation-exchange.json"))["scenarios"]
        self.messages = self.scenarios[0]["messages"]
        self.initial = sdk.inspect_generation_submission(
            encode(next(message for message in self.messages if message["operation"] == "submission")), LIMIT, self.submit,
        ).job
        self.states = [message for message in self.messages if message["operation"] == "jobState"]

    def test_discovery_candidate_and_sparse_history(self):
        discovery = sdk.inspect_generation_capabilities(encode(self.messages[0]), encode(self.messages[1]), LIMIT)
        offer = sdk.correlate_generation_offer(discovery, self.submit)
        self.assertEqual(offer.status, "unconfirmed")
        self.assertEqual([item.pointer for item in offer.findings], ["/prompt/language"])
        publication = encode(next(message for message in self.messages if message["operation"] == "candidate"))
        candidate = sdk.inspect_generation_candidate_binding(
            publication, LIMIT, self.submit, self.initial.job_id, read("12-generation-candidate.ostfp"), LIMITS,
        )
        self.assertEqual(candidate.original.copy_bytes(), publication)
        self.assertEqual(sdk.validate_generation_candidate(candidate), ())
        self.assertEqual(sdk.correlate_generation_candidate(candidate, self.initial).status, "awaiting-job-state")
        terminal = sdk.inspect_generation_job_state(encode(self.states[-1]), LIMIT, self.submit, self.initial).current
        notice = next(m for s in self.scenarios for m in s["messages"] if m["operation"] == "diagnostic")
        client = sdk.inspect_generation_client_job(self.submit, (terminal, self.initial), (candidate,), (encode(notice),), LIMIT)
        self.assertEqual([item.sequence for item in client.history.snapshots], [0, 3])
        self.assertEqual(client.history.candidates[0].status, "listed")
        self.assertEqual(client.history.current.state, "succeeded")
        self.assertEqual(client.diagnostics[0].diagnostics[0].code, "LIMIT_EXCEEDED")

    def test_refuses_closed_snapshot_with_unused_unbound_declaration(self):
        parent = sdk.inspect_ostfp(read("10-generative-portable-project.ostfp"), LIMITS)
        snapshot_path = "contexts/base.ostfp"
        snapshot = sdk.inspect_ostfp(parent.read_member(snapshot_path).copy_bytes(), LIMITS)

        def member_json(project, path):
            return json.loads(project.read_member(path).copy_bytes())

        def wrap(value):
            return sdk.ByteSequence.capture(encode(value), LIMITS.max_expanded_bytes)

        def repack(project, replacements):
            manifest = member_json(project, "manifest.json")
            descriptors = manifest["documents"] + manifest["assets"]
            for path, member in replacements.items():
                descriptor = next(row for row in descriptors if row["path"] == path)
                identity = member.identify()
                descriptor["sha256"] = identity.sha256
                if "sizeBytes" in descriptor:
                    descriptor["sizeBytes"] = identity.byte_length
            members = [(row["path"], replacements.get(row["path"]) or project.read_member(row["path"]))
                       for row in descriptors]
            return _write_stored_ostfp(project.score_path, project.read_member("mimetype"), wrap(manifest),
                                       project.score.original, members, LIMITS)

        dsp = member_json(snapshot, "dsp.json")
        dsp["resources"].append(dict(dsp["resources"][0], id="unused-coefficients"))
        changed_snapshot = repack(snapshot, {"dsp.json": wrap(dsp)})
        inspected = sdk.inspect_ostfp(changed_snapshot.copy_bytes(), LIMITS)
        self.assertEqual([row.resource_id for row in inspected.unbound_resources], ["unused-coefficients"])
        self.assertEqual(sdk.inspect_ostfp_host_inventory(inspected)["unboundResources"], [
            {"documentPath": "dsp.json", "resourceKind": "dspResource", "resourceId": "unused-coefficients"},
        ])
        self.assertTrue(all(row.status == "bound" for row in inspected.resource_uses))

        generation = member_json(parent, "generation.json")
        context = next(row for row in generation["contexts"] if row["id"] == generation["activeContextId"])
        resource = next(row for row in generation["resources"] if row["id"] == context["projectResourceId"])
        snapshot_identity = changed_snapshot.identify()
        resource.update(sha256=snapshot_identity.sha256, byteLength=snapshot_identity.byte_length)
        changed_parent = repack(parent, {snapshot_path: changed_snapshot, "generation.json": wrap(generation)})
        submit = json.loads(read("11-generation-submit.json"))
        parent_identity = changed_parent.identify()
        submit["payload"]["requestProject"].update(sha256=parent_identity.sha256, byteLength=parent_identity.byte_length)
        with self.assertRaises(sdk.SdkError) as caught:
            sdk.inspect_generation_submit_binding(encode(submit), LIMIT, LIMIT, changed_parent.copy_bytes(),
                                                  LIMITS, "resources/request.json")
        self.assertEqual(caught.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")
        with self.assertRaises(sdk.SdkError) as migration:
            sdk.author_migrated_generation_context(changed_parent.copy_bytes(), LIMITS, LIMITS,
                                                   source_context_id=context["id"], context_id="draft-context",
                                                   max_document_bytes=LIMIT)
        self.assertEqual(migration.exception.diagnostic.code, "SDK.UNRESOLVED_RESOURCE")

    def test_cancellation_and_historical_conflict(self):
        poll = next(message for message in self.messages if message["operation"] == "statusRequest")
        running = sdk.inspect_generation_status_reply(
            encode(poll), encode(self.states[0]), LIMIT, self.submit, self.initial,
        ).current
        unlinked = json.loads(encode(self.states[0]))
        unlinked.pop("inReplyTo", None)
        weak = sdk.inspect_generation_status_reply(encode(poll), encode(unlinked), LIMIT, self.submit, self.initial)
        self.assertEqual(weak.reply_binding, "job-and-cursor")
        self.assertEqual(weak.current.sequence, running.sequence)
        unlinked["inReplyTo"] = "wrong"
        with self.assertRaises(sdk.SdkError) as caught:
            sdk.inspect_generation_status_reply(encode(poll), encode(unlinked), LIMIT, self.submit, self.initial)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        branch = next(s["messages"] for s in self.scenarios if s["id"] == "alternative-early-cancellation")
        pending = sdk.inspect_generation_cancellation_reply(encode(branch[0]), encode(branch[1]), LIMIT, self.submit, running)
        self.assertEqual(pending.disposition, "requested")
        self.assertEqual(pending.current.state, "running")
        terminal = sdk.inspect_generation_job_state(encode(branch[2]), LIMIT, self.submit, pending.current).current
        self.assertEqual(terminal.state, "cancelled")
        stale = sdk.inspect_generation_cancellation_reply(encode(branch[0]), encode(branch[1]), LIMIT, self.submit, terminal)
        self.assertEqual(stale.status, "stale")
        conflict = json.loads(encode(self.states[0]))
        conflict["payload"]["progress"] = {"phaseId": "test", "completedUnits": 0, "totalUnits": 1, "unit": "work"}
        revised = sdk.inspect_generation_job_state(encode(conflict), LIMIT, self.submit, self.initial).current
        with self.assertRaises(sdk.SdkError) as caught:
            sdk.inspect_generation_job_history(self.submit, (terminal, revised, running))
        self.assertEqual(caught.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

    def test_local_submission_ledger(self):
        ledger = sdk.GenerationSubmissionLedger("service")
        self.assertEqual(ledger.register("alice", self.submit, "job-a").disposition, "accepted")
        retry = json.loads(read("11-generation-submit.json"))
        retry["messageId"] = "retry"
        retry["payload"]["requestProject"]["uri"] = "alternate.ostfp"
        binding = sdk.inspect_generation_submit_binding(
            encode(retry), LIMIT, LIMIT, read("10-generative-portable-project.ostfp"), LIMITS, "resources/request.json",
        )
        replay = ledger.register("alice", binding, "unused")
        self.assertEqual((replay.disposition, replay.job_id), ("replayed", "job-a"))
        self.assertEqual(ledger.register("bob", binding, "job-b").disposition, "accepted")
        changed = replace(binding, request_identity=replace(binding.request_identity, sha256="0" * 64))
        self.assertEqual(ledger.register("alice", changed, "unused").code, "IDEMPOTENCY_CONFLICT")
        retry["payload"]["idempotencyKey"] = "other-key"
        other = replace(changed, original=sdk.ByteSequence.capture(encode(retry), LIMIT))
        self.assertEqual(ledger.register("alice", other, "unused").code, "REQUEST_ID_CONFLICT")
        checkpoint = ledger.checkpoint(LIMIT)
        restored = sdk.GenerationSubmissionLedger.restore("service", checkpoint.copy_bytes(), LIMIT)
        self.assertEqual(restored.register("alice", binding, "unused").job_id, "job-a")
        with self.assertRaises(sdk.SdkError) as caught:
            sdk.GenerationSubmissionLedger.restore("other", checkpoint.copy_bytes(), LIMIT)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        restored.expire("job-a")
        expired = sdk.GenerationSubmissionLedger.restore("service", restored.checkpoint(LIMIT).copy_bytes(), LIMIT)
        self.assertEqual(expired.register("alice", binding, "unused").code, "IDEMPOTENCY_EXPIRED")
        expired.mark_state_lost()
        lost = sdk.GenerationSubmissionLedger.restore("service", expired.checkpoint(LIMIT).copy_bytes(), LIMIT)
        self.assertEqual(lost.register("bob", binding, "unused").code, "SERVICE_STATE_LOST")

    def test_provider_worker_transitions(self):
        storage = sdk.SqliteEfficientCheckpointStorage(":memory:", 1_000_000)
        self.addCleanup(storage.close)
        accepted = sdk.commit_generation_provider_submit(
            storage, "provider", None, "service", "alice", self.submit, "resources/request.json",
            self.initial.job_id, "accepted", 1_000_000, LIMIT, LIMITS,
        )

        def commit(revision, state):
            return sdk.commit_generation_provider_job_state(
                storage, "provider", revision, "service", "alice", self.initial.job_id,
                encode(state), 1_000_000, LIMIT, LIMITS,
            )

        running = commit(accepted.revision, self.states[0])
        self.assertEqual(running.state, "saved")
        self.assertEqual(commit(running.revision, self.states[0]).state, "replayed")
        advanced = json.loads(encode(self.states[0]))
        advanced["payload"]["sequence"] = 2
        with self.assertRaises(sdk.SdkError) as caught:
            commit(running.revision, advanced)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        advanced["payload"]["state"] = "failed"
        advanced["payload"]["diagnostics"] = [{"code": "INTERNAL_ERROR", "severity": "error"}]
        terminal = commit(running.revision, advanced)
        self.assertEqual(terminal.state, "saved")
        self.assertEqual(terminal.job_state.copy_bytes(), encode(advanced))
        restarted = json.loads(encode(self.states[0]))
        restarted["payload"]["sequence"] = 3
        with self.assertRaises(sdk.SdkError) as caught:
            commit(terminal.revision, restarted)
        self.assertEqual(caught.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
