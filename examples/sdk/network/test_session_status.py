"""Standalone mTLS status, local access controls and restart continuity."""
from base64 import b64encode
from contextlib import contextmanager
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
from delivery import Rejected, ReviewClient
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
        self.raw = p.original.copy_bytes()
        self.route = f"/review/project-efficient/alice/{p.transaction_id}/{p.proposal_identity.sha256}"
        self.offer = json.dumps([b64encode(data).decode() for data in
                                 (self.raw, p.result_inventory.original.copy_bytes())]).encode()
        (root / "base").write_bytes(self.base)
        (root / "offer").write_bytes(self.offer)
        self.shared = ["--base", str(root / "base"), "--offer", str(root / "offer"), "--actor", "alice"]

    @contextmanager
    def listening(self):
        args = [sys.executable, CLI, "serve", *self.shared, "--db", str(self.db), "--port", "0",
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
