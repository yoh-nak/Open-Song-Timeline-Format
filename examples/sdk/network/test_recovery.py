"""Exercise both client roles with a real HTTP disconnect and host restart."""
from base64 import b64decode, b64encode
from contextlib import contextmanager
from http.client import HTTPConnection, HTTPSConnection, RemoteDisconnected
from io import BytesIO
import json
from zipfile import ZipFile
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from hashlib import sha256
from fixtures import approved_edits
from transport import client_context
from ostf_sdk import read_blob_range
from transfer import CHUNK, MAX_BODY, local_members

HERE = Path(__file__).resolve().parent


@contextmanager
def running(path, base, edits, interrupt=False, *, extra_pages=None, tls=None, host_script="host.py", host_args=()):
    approvals = {name: {"tx": p.transaction_id, "digest": p.proposal_identity.sha256,
                        "envelope": sha256(p.original.copy_bytes()).hexdigest()}
                 for name, (p, _, _) in edits.items()}
    config = {"base": b64encode(base).decode(), "approvals": approvals}
    if tls is not None:
        config["tls"] = tls
    if extra_pages is not None:
        config["extra_pages"] = extra_pages
    args = [sys.executable, str(HERE / host_script), path, *host_args]
    with subprocess.Popen(args + (["--interrupt"] if interrupt else []), stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE) as child:
        try:
            child.stdin.write(json.dumps(config).encode() + b"\n")
            child.stdin.close()
            port, grants = json.loads(child.stdout.readline())
            yield child, port, grants
        finally:
            if child.poll() is None:
                child.terminate()
            child.wait(timeout=10)


def request(port, route, token, body=None, node=False, *, tls=None):
    if node:
        data = dict(port=port, route=route, token=token,
                    body=None if body is None else b64encode(body).decode())
        if tls is not None:
            data["tls"] = tls
        output = subprocess.check_output(["node", str(HERE / "client.mjs")],
                                         input=json.dumps(data).encode(), timeout=10)
        return json.loads(output)
    conn = (HTTPSConnection("127.0.0.1", port, timeout=30, context=client_context(tls))
            if tls is not None else HTTPConnection("127.0.0.1", port, timeout=30))
    try:
        conn.request("GET" if body is None else "POST", route, body,
                     {"Authorization": "Bearer " + token})
        response = conn.getresponse()
        return [response.status, json.loads(response.read()) if response.status == 200 else None]
    except (RemoteDisconnected, ConnectionResetError):
        return [0, None]
    finally:
        conn.close()


def state(path):
    db = sqlite3.connect(path)
    try:
        return db.execute("SELECT project, revision, undo, checkpoint FROM review").fetchone()
    finally:
        db.close()


class Recovery(unittest.TestCase):
    def test_python_first(self):
        self.replay(False)

    def test_node_first(self):
        self.replay(True)

    def transfer(self, port, route, token, edit, other, node):
        p, _, result = edit
        raw = p.original.copy_bytes()
        record = p.result_inventory.original.copy_bytes()

        def send(action, body=None):
            return request(port, route + action, token, body, node)

        offer = json.dumps([b64encode(x).decode() for x in (raw, record)]).encode()
        mixed = json.dumps([b64encode(x).decode() for x in
                            (raw, other[0].result_inventory.original.copy_bytes())]).encode()
        self.assertEqual(send("/offer", mixed)[0], 409)
        status, plan = send("/offer", offer)
        self.assertEqual(status, 200)
        self.assertFalse(plan["ready"])
        blobs = local_members(result)
        ranges = plan["requests"]
        expected = {m.sha256 for m in p.result_inventory.members if m.path != "mimetype"}
        self.assertEqual({item["payload"]["blob"]["sha256"] for item in ranges}, expected)
        replies = []
        for item in ranges:
            replies.append(read_blob_range(
                json.dumps(item).encode(), item["messageId"] + ".reply",
                lambda req: blobs.get(req.blob.sha256) if req.blob.sha256 in expected else None,
                max_blob_bytes=100000, max_chunk_bytes=CHUNK, max_message_bytes=MAX_BODY).copy_bytes())
        self.assertEqual(send("/ranges/0", replies[1])[0], 409)
        corrupt = json.loads(replies[0])
        corrupt["payload"]["chunkSha256"] = "0" * 64
        self.assertEqual(send("/ranges/0", json.dumps(corrupt).encode())[0], 409)
        self.assertEqual(len(replies), 4)
        with ZipFile(BytesIO(result)) as source:
            total = sum(source.getinfo(name).file_size for name in ("manifest.json", "score.ostf"))
        self.assertEqual(sum(item["payload"]["byteLength"] for item in ranges), total)
        if not node:
            # Simulate a valid chunk digest attached to the wrong member content.
            payload = corrupt["payload"]
            data = bytearray(b64decode(payload["dataBase64"]))
            data[0] ^= 1
            payload.update(dataBase64=b64encode(data).decode(), chunkSha256=sha256(data).hexdigest())
            for i in range(1, len(replies)):
                self.assertEqual(send(f"/ranges/{i}", replies[i])[0], 200)
            self.assertEqual(send("/ranges/0", json.dumps(corrupt).encode())[0], 409)
            self.assertEqual(send("/offer"), [200, {"ready": False, "pending": [0, 1, 2, 3]}])
            self.assertEqual(send("", raw)[0], 409)
        for i in reversed(range(1, len(replies))):
            status, progress = send(f"/ranges/{i}", replies[i])
            self.assertEqual(status, 200)
            self.assertEqual(progress, {"ready": False, "pending": list(range(i))})
        self.assertEqual(send("/offer"), [200, progress])
        self.assertEqual(send("/ranges/1", replies[1]), [200, progress])
        self.assertEqual(send("", raw)[0], 409)
        self.assertEqual(send("/ranges/0", replies[0]), [200, {"ready": True, "pending": []}])
        self.assertEqual(request(port, route, token)[1]["outcome"], "unknown")

    def replay(self, node):
        base, edits = approved_edits()
        routes = {name: f"/review/project-efficient/{name}/{p.transaction_id}/{p.proposal_identity.sha256}"
                  for name, (p, _, _) in edits.items()}
        first, other = ("bob", "alice") if node else ("alice", "bob")
        proposal, _, result = edits[first]
        body = proposal.original.copy_bytes()
        route = routes[first]
        with TemporaryDirectory() as folder:
            path = str(Path(folder) / "review.sqlite")
            with running(path, base, edits, True) as (child, port, old):
                self.assertEqual(request(port, route, old[first], node=node)[1]["outcome"], "unknown")
                before = state(path)
                self.transfer(port, route, old[first], edits[first], edits[other], node)
                self.assertEqual(state(path), before)
                self.assertEqual(request(port, route, old[first], body, node), [0, None])
                self.assertEqual(child.wait(timeout=10), 42)
            saved = state(path)
            with ZipFile(BytesIO(saved[0])) as project, ZipFile(BytesIO(base)) as original:
                score = json.loads(project.read("score.ostf"))
                self.assertEqual(score["song"]["title"], "Morning" if node else "Evening")
                self.assertEqual(project.read("mimetype"), original.read("mimetype"))
                previous = json.loads(original.read("score.ostf"))
                for item in (score, previous):
                    del item["song"]["title"], item["document"]["revisionId"]
                self.assertEqual(score, previous)
            self.assertEqual(saved[:3], (result, 1, base))
            with running(path, base, edits) as (_, port, grants):
                self.assertEqual(request(port, route, old[first])[0], 403)
                self.assertEqual(request(port, route, grants[other])[0], 404)
                self.assertEqual(request(port, route.replace("project-efficient", "other"), grants[first])[0], 404)
                self.assertEqual(request(port, route, grants[first], body[:-1] + b"!")[0], 409)
                self.assertEqual(request(port, route, grants[first], body * 30)[0], 400)
                status, receipt = request(port, route, grants[first], node=node)
                self.assertEqual(status, 200)
                self.assertEqual(receipt["outcome"], "applied")
                self.assertEqual(receipt["proposal_sha256"], proposal.proposal_identity.sha256)
                self.assertEqual(receipt["result_inventory_sha256"], proposal.result_inventory.inventory_identity.sha256)
                self.assertEqual(request(port, route, grants[first], body, node), [200, receipt])
                self.assertEqual(state(path), saved)
                self.transfer(port, routes[other], grants[other], edits[other], edits[first], not node)
                losing = edits[other][0].original.copy_bytes()
                rejected = request(port, routes[other], grants[other], losing, not node)
                self.assertEqual(rejected[1]["diagnostic"], "stale-base")
                self.assertEqual(rejected[1]["outcome"], "not-applied")
                self.assertEqual(request(port, routes[other], grants[other], node=not node), rejected)
                self.assertEqual(request(port, route, grants[first]), [200, receipt])
                self.assertEqual(state(path)[:3], saved[:3])


if __name__ == "__main__":
    unittest.main()
