"""Loopback TLS 1.3, identity binding, certificate rotation and durable receipts."""
from base64 import b64encode
import json
from pathlib import Path
import socket
import ssl
import subprocess
from tempfile import TemporaryDirectory
import unittest

from ostf_sdk import read_blob_range
from test_recovery import request, running, state
from tls_fixture import identities
from transfer import MAX_BODY, WAV_CHUNK, local_members
from transport import client_context, server_context
from wav_fixture import take_edit


class MutualTLS(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = str(Path(folder.name) / "review.sqlite")
        self.files, self.pins = identities(folder.name)
        self.server = dict(self.files["server"], participants={"alice": self.pins["alice"]})
        self.base, self.edits = take_edit()
        proposal, _, self.result = self.edits["alice"]
        self.raw = proposal.original.copy_bytes()
        self.offer = json.dumps([b64encode(data).decode() for data in
                                 (self.raw, proposal.result_inventory.original.copy_bytes())]).encode()
        self.route = "/review/project-efficient/alice/take-transaction/" + proposal.proposal_identity.sha256

    def test_trust_and_certificate_required(self):
        other, _ = identities(Path(self.path).parent, "other-")
        with running(self.path, self.base, self.edits, tls=self.server) as (_, port, grants):
            def handshake(context, hostname="127.0.0.1"):
                with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
                    # Expose an abrupt TLS EOF as SSLEOFError instead of silently returning b"".
                    with context.wrap_socket(sock, server_hostname=hostname, suppress_ragged_eofs=False) as tls:
                        self.assertEqual(tls.version(), "TLSv1.3")
                        # TLS 1.3 may deliver the client-certificate alert on first read.
                        tls.sendall(b"GET / HTTP/1.0\r\n\r\n")
                        return tls.recv(256)

            valid = client_context(self.files["alice"])
            self.assertIn(b"403", handshake(valid))  # No edit grant.
            with self.assertRaises(ssl.SSLCertVerificationError):
                handshake(valid, "wrong.invalid")
            with self.assertRaises(ssl.SSLCertVerificationError):
                handshake(client_context(dict(self.files["alice"], ca=other["alice"]["ca"])))
            no_cert = ssl.create_default_context(cafile=self.server["ca"])
            foreign = client_context(dict(other["alice"], ca=self.server["ca"]))
            for name, ctx in (("missing", no_cert), ("foreign", foreign),
                              ("wrong role", client_context(self.files["server"]))):
                with self.subTest(client=name), self.assertRaises((ssl.SSLError, ConnectionResetError)):
                    handshake(ctx)
            self.assertEqual(request(port, self.route, grants["alice"], tls=self.files["alice"])[1]["outcome"],
                             "unknown")
            self.assertEqual(state(self.path)[:3], (self.base, 0, None))

    def test_node_rejects_untrusted_server(self):
        other, _ = identities(Path(self.path).parent, "other-")
        with running(self.path, self.base, self.edits, tls=self.server) as (_, port, grants):
            data = dict(port=port, route=self.route, token=grants["alice"], body=None,
                        tls=dict(self.files["alice"], ca=other["alice"]["ca"]))
            result = subprocess.run(["node", str(Path(__file__).with_name("client.mjs"))],
                                    input=json.dumps(data).encode(), capture_output=True, timeout=10)
            self.assertNotEqual(result.returncode, 0)
            self.assertRegex(result.stderr.decode(), "UNABLE_TO_VERIFY_LEAF_SIGNATURE|UNABLE_TO_GET_ISSUER_CERT_LOCALLY|SELF_SIGNED_CERT_IN_CHAIN")
            self.assertEqual(state(self.path)[:3], (self.base, 0, None))

    def test_unique_certificate_per_participant(self):
        for pins in ({}, {"alice": "x"}, {"alice": self.pins["alice"], "bob": self.pins["alice"]}):
            with self.assertRaises(ValueError):
                server_context(dict(self.server, participants=pins), self.edits if len(pins) < 2 else pins)

    def test_resume_and_recover_with_rotated_certificate(self):
        alice, bob = self.files["alice"], self.files["bob"]
        blobs = local_members(self.result)

        def send(index, credentials, node=False):
            item = ranges[index]
            data = read_blob_range(json.dumps(item).encode(), item["messageId"] + ".reply",
                                   lambda req: blobs.get(req.blob.sha256),
                                   max_blob_bytes=100000, max_chunk_bytes=WAV_CHUNK,
                                   max_message_bytes=MAX_BODY)
            return request(port, self.route + f"/ranges/{index}", token, data.copy_bytes(), node, tls=credentials)

        with running(self.path, self.base, self.edits, tls=self.server) as (child, port, grants):
            token = grants["alice"]
            self.assertEqual(request(port, self.route + "/offer", token, self.offer, tls=bob)[0], 403)
            status, plan = request(port, self.route + "/offer", token, self.offer, tls=alice)
            self.assertEqual(status, 200)
            ranges = plan["requests"]
            self.assertEqual(len(ranges), 12)
            for i in range(6):
                self.assertEqual(send(i, alice)[0], 200)
            child.kill()
            child.wait(timeout=10)

        renewed = dict(self.server, participants={"alice": self.pins["replacement"]})
        replacement = self.files["replacement"]
        with running(self.path, self.base, self.edits, True, tls=renewed) as (child, port, grants):
            old, token = token, grants["alice"]
            self.assertEqual(request(port, self.route + "/offer", old, tls=replacement)[0], 403)
            self.assertEqual(send(6, alice, True)[0], 403)
            self.assertEqual(request(port, self.route, token, self.raw, tls=bob)[0], 403)
            self.assertEqual(request(port, self.route + "/offer", token, node=True, tls=replacement),
                             [200, {"ready": False, "pending": list(range(6, 12))}])
            for i in range(6, 12):
                self.assertEqual(send(i, replacement, True)[0], 200)
            self.assertEqual(request(port, self.route, token, self.raw, True, tls=replacement), [0, None])
            self.assertEqual(child.wait(timeout=10), 42)

        with running(self.path, self.base, self.edits, tls=renewed) as (_, port, grants):
            token = grants["alice"]
            self.assertEqual(request(port, self.route, token, tls=alice)[0], 403)
            receipt = request(port, self.route, token, tls=replacement)
            self.assertEqual(receipt[1]["outcome"], "applied")
            self.assertEqual(request(port, self.route, token, self.raw, True, tls=replacement), receipt)
            self.assertEqual(state(self.path)[:3], (self.result, 1, self.base))


if __name__ == "__main__":
    unittest.main()
