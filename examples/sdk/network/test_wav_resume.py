"""Restart a loopback host during delivery of a replacement WAV."""
from base64 import b64encode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from ostf_sdk import read_blob_range
from test_recovery import request, running, state
from transfer import MAX_BODY, WAV_CHUNK, local_members
from wav_fixture import take_edit


class WavResume(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = str(Path(folder.name) / "take.sqlite")
        self.base, self.edits = take_edit()
        self.proposal, checked, self.result = self.edits["alice"]
        self.assertEqual(checked.state, "local-checks-passed")
        self.raw = self.proposal.original.copy_bytes()
        self.offer = json.dumps([b64encode(data).decode() for data in
                                 (self.raw, self.proposal.result_inventory.original.copy_bytes())]).encode()
        self.route = "/review/project-efficient/alice/take-transaction/" + self.proposal.proposal_identity.sha256

    def begin(self, port, token):
        status, plan = request(port, self.route + "/offer", token, self.offer)
        self.assertEqual(status, 200)
        blobs = local_members(self.result)
        with ZipFile(BytesIO(self.result)) as archive:
            wanted = {sha256(archive.read(name)).hexdigest() for name in
                      ("score.ostf", "manifest.json", "assets/take.wav")}
        ranges = plan["requests"]
        self.assertEqual({item["payload"]["blob"]["sha256"] for item in ranges}, wanted)
        self.assertEqual(sum(item["payload"]["byteLength"] for item in ranges), 20980)
        self.assertEqual(len(ranges), 12)
        return [read_blob_range(json.dumps(item).encode(), item["messageId"] + ".reply",
                                lambda req: blobs.get(req.blob.sha256) if req.blob.sha256 in wanted else None,
                                max_blob_bytes=100000, max_chunk_bytes=WAV_CHUNK,
                                max_message_bytes=MAX_BODY).copy_bytes() for item in ranges]

    def test_resume_then_recover_commit(self):
        with running(self.path, self.base, self.edits) as (child, port, grants):
            old = grants["alice"]
            replies = self.begin(port, old)
            for index in range(11, 0, -2):
                status, progress = request(port, self.route + f"/ranges/{index}", old, replies[index])
                self.assertEqual(status, 200)
            self.assertEqual(progress, {"ready": False, "pending": [0, 2, 4, 6, 8, 10]})
            child.kill()
            child.wait(timeout=10)
        self.assertEqual(state(self.path)[:3], (self.base, 0, None))
        with running(self.path, self.base, self.edits, True) as (child, port, grants):
            token = grants["alice"]
            self.assertEqual(request(port, self.route + "/offer", old)[0], 403)
            self.assertEqual(request(port, self.route + "/offer", token, node=True), [200, progress])
            self.assertEqual(request(port, self.route + "/offer", token, self.offer)[1]["pending"],
                             progress["pending"])
            self.assertEqual(request(port, self.route, token, self.raw)[0], 409)
            for index in progress["pending"]:
                status, after = request(port, self.route + f"/ranges/{index}", token, replies[index], True)
                self.assertEqual(status, 200)
            self.assertEqual(after, {"ready": True, "pending": []})
            self.assertEqual(request(port, self.route, token, self.raw, True), [0, None])
            self.assertEqual(child.wait(timeout=10), 42)
        with running(self.path, self.base, self.edits) as (_, port, grants):
            receipt = request(port, self.route, grants["alice"])[1]
            self.assertEqual(receipt["outcome"], "applied")
            self.assertEqual(request(port, self.route, grants["alice"], self.raw), [200, receipt])
            self.assertEqual(request(port, self.route + "/offer", grants["alice"])[0], 404)
        project, revision, undo, _ = state(self.path)
        self.assertEqual((revision, undo), (1, self.base))
        with ZipFile(BytesIO(project)) as current, ZipFile(BytesIO(undo)) as previous:
            self.assertEqual(current.read("assets/backing.wav"), previous.read("assets/backing.wav"))
            self.assertNotEqual(current.read("assets/take.wav"), previous.read("assets/take.wav"))
        self.assertEqual(project, self.result)

    def test_revoked_participant_cannot_resume(self):
        with running(self.path, self.base, self.edits) as (_, port, grants):
            replies = self.begin(port, grants["alice"])
            self.assertEqual(request(port, self.route + "/ranges/3", grants["alice"], replies[3])[0], 200)
        with running(self.path, self.base, {"bob": self.edits["alice"]}) as (_, port, grants):
            self.assertEqual(request(port, self.route, grants["bob"])[0], 404)
            self.assertEqual(request(port, self.route.replace("/alice/", "/bob/") + "/offer",
                                     grants["bob"])[0], 404)
        with running(self.path, self.base, self.edits) as (_, port, grants):
            self.assertEqual(request(port, self.route + "/offer", grants["alice"])[0], 404)
        self.assertEqual(state(self.path)[:3], (self.base, 0, None))

    def test_corrupt_saved_range_requires_new_offer(self):
        with running(self.path, self.base, self.edits) as (_, port, grants):
            replies = self.begin(port, grants["alice"])
            self.assertEqual(request(port, self.route + "/ranges/4", grants["alice"], replies[4])[0], 200)
        db = sqlite3.connect(self.path)
        try:
            with db:
                db.execute("UPDATE pending SET body=? WHERE part=4", (replies[5],))
        finally:
            db.close()
        with running(self.path, self.base, self.edits) as (_, port, grants):
            token = grants["alice"]
            self.assertEqual(request(port, self.route + "/offer", token)[0], 404)
            self.assertEqual(request(port, self.route, token, self.raw)[0], 409)
            self.assertEqual(request(port, self.route + "/offer", token, self.offer)[1]["pending"], list(range(12)))
        self.assertEqual(state(self.path)[:3], (self.base, 0, None))


if __name__ == "__main__":
    unittest.main()
