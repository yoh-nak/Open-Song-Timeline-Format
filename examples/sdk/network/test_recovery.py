"""Exercise both client roles with a real HTTP disconnect and host restart."""
from base64 import b64encode
from contextlib import contextmanager
from http.client import HTTPConnection, RemoteDisconnected
from io import BytesIO
import json
from zipfile import ZipFile
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from fixtures import approved_edits

HERE = Path(__file__).resolve().parent


@contextmanager
def running(path, interrupt=False):
    args = [sys.executable, str(HERE / "host.py"), path]
    with subprocess.Popen(args + (["--interrupt"] if interrupt else []), stdout=subprocess.PIPE) as child:
        try:
            port, grants = json.loads(child.stdout.readline())
            yield child, port, grants
        finally:
            if child.poll() is None:
                child.terminate()
            child.wait(timeout=10)


def request(port, route, token, body=None, node=False):
    if node:
        data = dict(port=port, route=route, token=token,
                    body=None if body is None else b64encode(body).decode())
        output = subprocess.check_output(["node", str(HERE / "client.mjs")],
                                         input=json.dumps(data).encode(), timeout=10)
        return json.loads(output)
    conn = HTTPConnection("127.0.0.1", port, timeout=5)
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
            with running(path, True) as (child, port, old):
                self.assertEqual(request(port, route, old[first], node=node)[1]["outcome"], "unknown")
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
            with running(path) as (_, port, grants):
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
                losing = edits[other][0].original.copy_bytes()
                rejected = request(port, routes[other], grants[other], losing, not node)
                self.assertEqual(rejected[1]["diagnostic"], "stale-base")
                self.assertEqual(rejected[1]["outcome"], "not-applied")
                self.assertEqual(request(port, routes[other], grants[other], node=not node), rejected)
                self.assertEqual(request(port, route, grants[first]), [200, receipt])
                self.assertEqual(state(path)[:3], saved[:3])


if __name__ == "__main__":
    unittest.main()
