"""Standalone mTLS status, local access controls and restart continuity."""
from base64 import b64encode
from contextlib import ExitStack, contextmanager
from hashlib import sha256
from http.client import HTTPSConnection
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from ostf_sdk import read_blob_range
from delivery import AccessDenied, Rejected, ReviewClient
from review import main
from tls_fixture import identities
from transfer import MAX_BODY, WAV_CHUNK, local_members
from wav_fixture import take_edit

CLI = str(Path(__file__).with_name("review.py"))


def command(*args):
    with patch.object(sys, "argv", [CLI, *map(str, args)]):
        return main()


def credentials(files):
    return ["--ca", files["ca"], "--cert", files["cert"], "--key", files["key"]]


class SessionStatus(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.files, _ = identities(root)
        self.db = root / "review.sqlite"
        self.base, edits = take_edit()
        p, _, self.result = edits["alice"]
        self.proposal = p
        self.raw = p.original.copy_bytes()
        self.route = f"/review/project-efficient/alice/{p.transaction_id}/{p.proposal_identity.sha256}"
        self.offer = json.dumps([b64encode(data).decode() for data in
                                 (self.raw, p.result_inventory.original.copy_bytes())]).encode()
        (root / "base").write_bytes(self.base)
        (root / "offer").write_bytes(self.offer)
        self.shared = ["--base", str(root / "base"), "--offer", str(root / "offer"), "--actor", "alice"]

    @contextmanager
    def listening(self, port=0):
        args = [sys.executable, CLI, "serve", *self.shared, "--db", str(self.db), "--port", str(port),
                *credentials(self.files["server"]), "--participant-cert", self.files["alice"]["cert"],
                "--approve-sha256", sha256(self.offer).hexdigest()]
        with subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE) as child:
            try:
                self.port = json.loads(child.stdout.readline())["port"]
                yield
            finally:
                if child.poll() is None:
                    child.terminate()
                child.wait(timeout=10)

    def status(self, actor="alice"):
        return command("status", *self.shared, "--port", self.port, *credentials(self.files[actor]))

    def access(self, action):
        return command(action, "--db", self.db, "--actor", "alice")

    def snapshot(self):
        db = sqlite3.connect(self.db)
        try:
            return tuple(db.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall()
                         for table in ("review", "review_access", "review_scope", "pending"))
        finally:
            db.close()

    def test_read_only_progress_suspend_and_resume(self):
        with self.listening():
            initial = self.snapshot()
            start = self.status()
            self.assertEqual(start["phase"], "not-started")
            self.assertEqual(start["remainingBytes"], 20980)
            self.assertEqual(start["tls"], "TLSv1.3")
            self.assertGreaterEqual(start["elapsedMs"], 0)
            self.assertNotIn("token", start)
            self.assertEqual(self.status("bob")["error"], "access-denied")
            self.assertEqual(self.snapshot(), initial)
            client = ReviewClient(self.port, None, self.files["alice"])
            client.token = client.exchange(self.route + "/grant")["token"]
            plan = client.exchange(self.route + "/offer", self.offer)
            blobs = local_members(self.result)

            def upload(i):
                item = plan["requests"][i]
                data = read_blob_range(json.dumps(item).encode(), item["messageId"] + ".reply",
                                       lambda req: blobs.get(req.blob.sha256), max_blob_bytes=100000,
                                       max_chunk_bytes=WAV_CHUNK, max_message_bytes=MAX_BODY)
                return client.exchange(self.route + f"/ranges/{i}", data.copy_bytes())

            for i in (0, 1, 3):
                upload(i)
            partial = self.snapshot()
            current = self.status()
            self.assertEqual(current["phase"], "transferring")
            self.assertEqual(current["pending"], [2, *range(4, 12)])
            self.assertEqual(current["remainingBytes"], 19244 - 2048)
            self.assertEqual(current["instance"], start["instance"])
            self.assertEqual(self.snapshot(), partial)
            # Begin a write while authorized. Finish the HTTP body only after suspension.
            conn = HTTPSConnection("127.0.0.1", self.port, context=client.context, timeout=15)
            try:
                conn.putrequest("POST", self.route + "/offer")
                conn.putheader("Authorization", "Bearer " + client.token)
                conn.putheader("Content-Length", str(len(self.offer)))
                conn.endheaders(self.offer[:-1])
                pause = self.access("suspend")
                conn.send(self.offer[-1:])
                self.assertEqual(conn.getresponse().status, 403)
            finally:
                conn.close()
            self.assertEqual(self.access("suspend"), pause)
            self.assertFalse(pause["enabled"])
            self.assertEqual(self.status()["error"], "access-denied")
            with self.assertRaisesRegex(Rejected, "403"):
                upload(2)
            self.assertEqual(self.access("resume")["generation"], 3)
            with self.assertRaisesRegex(Rejected, "403"):
                upload(2)
            self.assertEqual(self.status()["pending"], current["pending"])
            old = client.token
            client.token = None
            client.token = client.exchange(self.route + "/grant")["token"]
            self.assertNotEqual(client.token, old)
            for i in current["pending"]:
                upload(i)
            ready = self.status()
            self.assertEqual((ready["phase"], ready["outcome"], ready["remainingBytes"]), ("ready", "unknown", 0))
            self.access("suspend")
            with self.assertRaisesRegex(Rejected, "403"):
                client.exchange(self.route, self.raw)
            self.assertEqual(self.snapshot()[0], initial[0])
        with self.listening():
            self.assertEqual(self.status()["error"], "access-denied")
            self.access("resume")
            fresh = self.status()
            self.assertNotEqual(fresh["instance"], start["instance"])
            self.assertEqual(fresh["phase"], "ready")
            client = ReviewClient(self.port, None, self.files["alice"])
            client.token = client.exchange(self.route + "/grant")["token"]
            self.assertEqual(client.exchange(self.route, self.raw)["outcome"], "applied")
            saved = self.snapshot()
            self.assertEqual(self.status()["phase"], "applied")
            self.assertEqual(self.snapshot(), saved)
            self.assertEqual(saved[0][0][1], self.result)

    def restart_send(self, trigger, change=None, *, recover=True):
        result = self.db.parent / "result"
        result.write_bytes(self.result)
        exchange = ReviewClient.exchange
        self.trace = []
        with ExitStack() as hosts:
            hosts.enter_context(self.listening())

            def interrupted(client, route, body=None):
                action = ("POST " if body is not None else "GET ") + (route[len(self.route):] or "/commit")
                self.trace.append(action)
                reply = exchange(client, route, body)
                if action == trigger and self.trace.count(action) == 1:
                    hosts.close()
                    if change == "access":
                        self.access("suspend")
                        self.access("resume")
                    elif change == "store":
                        self.db = self.db.with_name("other.sqlite")
                    hosts.enter_context(self.listening(self.port))
                    return None  # The first host saved the request but its reply was lost.
                return reply

            with patch.object(ReviewClient, "exchange", interrupted):
                return command("send", *self.shared, "--result", result, "--port", self.port,
                               *credentials(self.files["alice"]), *(["--recover-restart"] if recover else []))

    def test_restart_after_range(self):
        self.assertEqual(self.restart_send("POST /ranges/3")["outcome"], "applied")
        self.assertEqual([x for x in self.trace if x.startswith("POST /ranges/")],
                         [f"POST /ranges/{i}" for i in range(12)])
        self.assertEqual(self.trace.count("GET /grant"), 2)
        self.assertEqual(self.trace.count("POST /commit"), 1)
        self.assertEqual(self.snapshot()[0][0][1], self.result)

    def test_restart_after_commit(self):
        self.assertEqual(self.restart_send("POST /commit")["outcome"], "applied")
        self.assertEqual(self.trace[-4:], ["POST /commit", "GET /commit", "GET /grant", "GET /commit"])
        self.assertEqual(self.trace.count("POST /commit"), 1)

    def test_restart_refuses_access_change(self):
        with self.assertRaisesRegex(Rejected, "generation mismatch"):
            self.restart_send("POST /ranges/3", "access")
        self.assertEqual(self.trace[-1], "GET /grant")
        self.assertNotIn("POST /commit", self.trace)

    def test_restart_refuses_another_database(self):
        with self.assertRaisesRegex(Rejected, "store"):
            self.restart_send("POST /ranges/3", "store")
        self.assertEqual(self.trace[-1], "GET /grant")
        self.assertEqual(self.snapshot()[3], [])

    def test_restart_evidence_and_limit(self):
        first = dict(store="1" * 32, instance="2" * 32, token="3" * 64, generation=1)
        fresh = dict(first, instance="4" * 32, token="5" * 64)
        for replies, reason in (
            ([{"token": first["token"]}], "Invalid restart evidence"),
            ([first, AccessDenied(), dict(fresh, instance=first["instance"])], "mismatch"),
            ([first, AccessDenied(), fresh, AccessDenied("second denial")], "second denial"),
        ):
            client = ReviewClient(8443, None, self.files["alice"])
            with patch.object(client, "exchange", side_effect=replies) as calls:
                with self.assertRaisesRegex(Rejected, reason):
                    client.deliver("alice", self.base, self.proposal, self.result, recover_restart=True)
                self.assertEqual(calls.call_count, len(replies))

    def test_restart_requires_opt_in(self):
        with self.assertRaisesRegex(Rejected, "403"):
            self.restart_send("POST /ranges/3", recover=False)
        self.assertEqual(self.trace.count("GET /grant"), 1)

    def test_cli_diagnostics(self):
        with self.listening():
            args = [sys.executable, CLI, "status", *self.shared, "--port", str(self.port)]
            denied = subprocess.run([*args, *credentials(self.files["bob"])],
                                    capture_output=True, timeout=30)
            self.assertEqual(denied.returncode, 3)
            self.assertEqual(json.loads(denied.stdout)["error"], "access-denied")
            self.assertEqual(command("status", *self.shared, "--port", self.port,
                                     *credentials(dict(self.files["alice"], key="missing.key")))["error"],
                             "local-credentials")
            wrong = [*self.shared[:-1], "bob"]
            self.assertEqual(command("status", *wrong, "--port", self.port,
                                     *credentials(self.files["alice"]))["error"], "review-mismatch")
        self.assertEqual(self.status()["error"], "connection-refused")


if __name__ == "__main__":
    unittest.main()
