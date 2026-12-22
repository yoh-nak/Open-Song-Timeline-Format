"""Actual SQLite capacity failure, resume after restart and byte-exact 60 s WAV."""
from base64 import b64encode
from dataclasses import replace
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave
from zipfile import ZipFile

from ostf_sdk import read_blob_range
from test_recovery import request, running, state
from transfer import Transfer, LARGE_CHUNK, LIMITS, MAX_RANGE_BODY, local_members
from wav_fixture import take_edit


class LongTake(unittest.TestCase):
    def test_stored_zip_limit_before_requesting_audio(self):
        base, edits = take_edit(blocks=5)
        proposal, _, result = edits["alice"]
        raw = proposal.original.copy_bytes()
        grant = {"tx": proposal.transaction_id, "digest": proposal.proposal_identity.sha256,
                 "envelope": sha256(raw).hexdigest()}
        offer = json.dumps([b64encode(data).decode() for data in
                            (raw, proposal.result_inventory.original.copy_bytes())]).encode()
        with ZipFile(BytesIO(result)) as archive:
            expanded = sum(entry.file_size for entry in archive.infolist())
        exact = replace(LIMITS, max_archive_bytes=len(result), max_expanded_bytes=expanded)
        with patch("transfer.LIMITS", exact):
            self.assertTrue(Transfer(base, grant, offer).requests)
        for field in ("max_archive_bytes", "max_expanded_bytes"):
            below = replace(exact, **{field: getattr(exact, field) - 1})
            with self.subTest(field=field), patch("transfer.LIMITS", below):
                with self.assertRaisesRegex(ValueError, "project limits"):
                    Transfer(base, grant, offer)

    def test_full_database_then_resume(self):
        base, edits = take_edit(blocks=300)
        proposal, checked, result = edits["alice"]
        self.assertEqual(checked.state, "local-checks-passed")
        route = "/review/project-efficient/alice/take-transaction/" + proposal.proposal_identity.sha256
        raw = proposal.original.copy_bytes()
        offer = json.dumps([b64encode(data).decode() for data in
                            (raw, proposal.result_inventory.original.copy_bytes())]).encode()
        blobs = local_members(result)
        with ZipFile(BytesIO(result)) as package:
            take = package.read("assets/take.wav")
            with wave.open(BytesIO(take)) as wav:
                self.assertEqual((wav.getnframes(), wav.getframerate()), (2880000, 48000))
            expected = {sha256(package.read(path)).hexdigest() for path in
                        ("assets/take.wav", "manifest.json", "score.ostf")}

        take_digest = sha256(take).hexdigest()

        def send(index):
            item = requests[index]
            reply = read_blob_range(json.dumps(item).encode(), item["messageId"] + ".reply",
                                    lambda req: blobs.get(req.blob.sha256) if req.blob.sha256 in expected else None,
                                    max_blob_bytes=LIMITS.max_expanded_bytes, max_chunk_bytes=LARGE_CHUNK,
                                    max_message_bytes=MAX_RANGE_BODY)
            return request(port, route + f"/ranges/{index}", token, reply.copy_bytes())

        with TemporaryDirectory() as folder:
            path = str(Path(folder) / "large.sqlite")
            with running(path, base, edits, extra_pages=120) as (_, port, grants):
                token = grants["alice"]
                status, plan = request(port, route + "/offer", token, offer)
                self.assertEqual(status, 200)
                requests = plan["requests"]
                self.assertEqual(len(requests), 46)
                self.assertEqual({r["payload"]["blob"]["sha256"] for r in requests}, expected)
                self.assertEqual(sum(r["payload"]["byteLength"] for r in requests
                                     if r["payload"]["blob"]["sha256"] == take_digest), len(take))
                accepted = set()
                for i in range(len(requests)):
                    code, progress = send(i)
                    if code == 507:
                        break
                    self.assertEqual(code, 200)
                    accepted.add(i)
                self.assertEqual(code, 507)
                self.assertGreaterEqual(len(accepted), 3)
                pending = [i for i in range(len(requests)) if i not in accepted]
                self.assertEqual(request(port, route + "/offer", token)[1]["pending"], pending)
                self.assertEqual(request(port, route, token, raw)[0], 409)
                self.assertEqual(state(path)[:3], (base, 0, None))

            with running(path, base, edits) as (child, port, grants):
                token = grants["alice"]
                self.assertEqual(request(port, route + "/offer", token)[1]["pending"], pending)
                for i in reversed(pending):
                    code, progress = send(i)
                    self.assertEqual(code, 200)
                self.assertEqual(progress, {"pending": [], "ready": True})
                child.kill()
                child.wait(timeout=10)
            # A second full database, this time during atomic project publication.
            with running(path, base, edits, extra_pages=0) as (_, port, grants):
                token = grants["alice"]
                self.assertEqual(request(port, route + "/offer", token), [200, progress])
                self.assertEqual(request(port, route, token, raw)[0], 507)
                self.assertEqual(request(port, route, token)[1]["outcome"], "unknown")
                self.assertEqual(request(port, route + "/offer", token), [200, progress])
                self.assertEqual(state(path)[:3], (base, 0, None))
            with running(path, base, edits) as (_, port, grants):
                token = grants["alice"]
                self.assertEqual(request(port, route + "/offer", token), [200, progress])
                self.assertEqual(state(path)[:3], (base, 0, None))
                saved = request(port, route, token, raw)
                self.assertEqual(saved[1]["outcome"], "applied")
                self.assertEqual(request(port, route, token, raw), saved)
            self.assertEqual(state(path)[:3], (result, 1, base))
            db = sqlite3.connect(path)
            try:
                self.assertEqual(db.execute("SELECT count(*) FROM pending").fetchone()[0], 0)
            finally:
                db.close()


if __name__ == "__main__":
    unittest.main()
