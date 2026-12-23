"""Exercise the recovery policy across real mutual TLS connections."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from delivery import DeliveryUnknown, Rejected, ReviewClient
from test_recovery import running, state
from tls_fixture import identities
from wav_fixture import take_edit


class Delivery(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = str(Path(folder.name) / "review.sqlite")
        self.files, pins = identities(folder.name)
        self.server = dict(self.files["server"], participants={"alice": pins["alice"]})
        self.base, self.edits = take_edit()
        self.proposal, _, self.result = self.edits["alice"]
        self.args = ("alice", self.base, self.proposal, self.result)

    def test_missing_request_and_replies(self):
        with running(self.path, self.base, self.edits, tls=self.server,
                     host_script="impaired_host.py") as (_, port, grants):
            client = ReviewClient(port, grants["alice"], self.files["alice"], timeout=1)
            receipt = client.deliver(*self.args)
            self.assertEqual(receipt["outcome"], "applied")
            self.assertEqual(client.deliver(*self.args), receipt)
        trace = Path(self.path + ".trace").read_text().splitlines()
        for i in range(12):
            self.assertEqual(trace.count(f"POST /ranges/{i}"), 2 if i == 2 else 1)
        for i in (1, 2, 3, 4):
            self.assertEqual(trace[trace.index(f"POST /ranges/{i}") + 1], "GET /offer")
        self.assertEqual(trace.count("POST /commit"), 1)
        self.assertEqual(trace[-3:], ["POST /commit", "GET /commit", "GET /commit"])
        self.assertEqual(state(self.path)[:3], (self.result, 1, self.base))

    def test_long_take_lost_commit_before_and_after_save(self):
        base, edits = take_edit(blocks=300)
        proposal, _, result = edits["alice"]
        with running(self.path, base, edits, tls=self.server, host_script="impaired_host.py",
                     host_args=("--commit-only",)) as (_, port, grants):
            client = ReviewClient(port, grants["alice"], self.files["alice"], timeout=20)
            receipt = client.deliver("alice", base, proposal, result)
            self.assertEqual(receipt["outcome"], "applied")
        trace = Path(self.path + ".trace").read_text().splitlines()
        self.assertEqual(trace[-5:], ["POST /commit", "GET /commit", "GET /offer",
                                     "POST /commit", "GET /commit"])
        self.assertEqual([line for line in trace if line.startswith("POST /ranges/")],
                         [f"POST /ranges/{i}" for i in range(46)])
        self.assertEqual(state(self.path)[:3], (result, 1, base))

    def test_retry_budget_and_permission_denial(self):
        with running(self.path, self.base, self.edits, tls=self.server) as (_, port, grants):
            client = ReviewClient(port, grants["alice"], self.files["alice"], max_losses=2)
            with patch.object(client, "exchange", return_value=None) as calls:
                with self.assertRaises(DeliveryUnknown):
                    client.deliver(*self.args)
                self.assertEqual(calls.call_count, 3)
                self.assertTrue(all(call.args[1] is None for call in calls.call_args_list))
            denied = ReviewClient(port, grants["alice"], self.files["bob"])
            with patch.object(denied, "exchange", wraps=denied.exchange) as calls:
                with self.assertRaisesRegex(Rejected, "403"):
                    denied.deliver(*self.args)
                self.assertEqual(calls.call_count, 1)
            self.assertEqual(state(self.path)[:3], (self.base, 0, None))

    def test_wrong_receipt_cannot_claim_success(self):
        client = ReviewClient(1, "unused", self.files["alice"])
        tx = self.proposal.transaction_id
        wrong = dict(transaction_id=tx, commit_key="commit-" + tx, outcome="applied",
                     proposal_sha256=self.proposal.proposal_identity.sha256, result_inventory_sha256="0" * 64)
        with patch.object(client, "exchange", return_value=wrong) as calls:
            with self.assertRaisesRegex(Rejected, "inventory"):
                client.deliver(*self.args)
            self.assertEqual(calls.call_count, 1)


if __name__ == "__main__":
    unittest.main()
