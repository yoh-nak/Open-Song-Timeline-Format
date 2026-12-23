"""Independent processes and credentials, no external network required."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from tls_fixture import identities
from transport import endpoint
from wav_fixture import ROOT, take_edit, take_intent

CLI = [sys.executable, str(Path(__file__).with_name("review.py"))]
ADDRESS = "127.0.0.2"


class StandaloneReview(unittest.TestCase):
    def test_endpoint_boundaries(self):
        for ip in ("10.1.2.3", "172.31.255.1", "192.168.1.8"):
            self.assertEqual(endpoint(ip, 8443, secure=True), (ip, 8443))
            with self.assertRaises(ValueError):
                endpoint(ip, 8443, secure=False)
        for ip in ("0.0.0.0", "224.0.0.1", "203.0.113.1", "::", "localhost"):
            with self.assertRaises(ValueError):
                endpoint(ip, 8443, secure=True)

    def test_separate_workspaces_and_restart(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            sender, receiver = root / "sender", root / "receiver"
            sender.mkdir()
            receiver.mkdir()
            files, _ = identities(root, address=ADDRESS)
            for directory, actor in [(sender, "alice"), (receiver, "server")]:
                for field in ("ca", "cert", "key"):
                    shutil.copyfile(files[actor][field], directory / field)
            shutil.copyfile(files["alice"]["cert"], receiver / "participant.pem")
            base, edits = take_edit(project_id="separate-review")
            result = edits["alice"][2]
            for directory in (sender, receiver):
                (directory / "base.ostfp").write_bytes(base)
            (sender / "result.ostfp").write_bytes(result)
            (sender / "intent.json").write_text(json.dumps(take_intent()), encoding="utf8")
            env = dict(os.environ, PYTHONPATH=str(ROOT / "sdk/python/src"))

            def run(folder, *args, ok=True):
                proc = subprocess.run([*CLI, *args], cwd=folder, env=env, capture_output=True, timeout=45)
                if not ok:
                    self.assertNotEqual(proc.returncode, 0)
                    return proc.stderr
                self.assertEqual(proc.returncode, 0, proc.stderr)
                return json.loads(proc.stdout)

            summary = run(sender, "prepare", "--base", "base.ostfp", "--result", "result.ostfp",
                          "--intent", "intent.json", "--out", "offer.json")
            shutil.copyfile(sender / "offer.json", receiver / "offer.json")
            shared = ["--base", "base.ostfp", "--offer", "offer.json"]
            self.assertEqual(run(receiver, "inspect", *shared), summary)
            self.assertEqual(summary["project"], "separate-review")
            self.assertEqual(summary["ranges"], 12)
            self.assertFalse((receiver / "result.ostfp").exists())
            shared += ["--actor", "guest", "--ca", "ca", "--cert", "cert", "--key", "key", "--address", ADDRESS]
            host = ["serve", *shared, "--db", "review.sqlite", "--port", "0",
                    "--participant-cert", "participant.pem", "--approve-sha256"]
            self.assertIn(b"approved file", run(receiver, *host, "0" * 64, ok=False))
            self.assertFalse((receiver / "review.sqlite").exists())

            @contextmanager
            def listening():
                with subprocess.Popen([*CLI, *host, summary["offer_sha256"]], cwd=receiver,
                                      env=env, stdout=subprocess.PIPE, stdin=subprocess.DEVNULL) as child:
                    try:
                        info = json.loads(child.stdout.readline())
                        self.assertEqual(set(info), {"address", "port", "project"})
                        self.assertEqual(info["address"], ADDRESS)
                        yield ["send", *shared, "--result", "result.ostfp", "--port", str(info["port"])]
                    finally:
                        if child.poll() is None:
                            child.terminate()
                        child.wait(timeout=10)

            export = ["export", "--db", "review.sqlite", "--out", "saved.ostfp"]
            with listening() as send:
                other = list(send)
                for field in ("cert", "key"):
                    shutil.copyfile(files["bob"][field], sender / ("other-" + field))
                    other[other.index("--" + field) + 1] = "other-" + field
                self.assertIn(b"HTTP 403", run(sender, *other, ok=False))
                self.assertIn(b"No committed project", run(receiver, *export, ok=False))
                receipt = run(sender, *send)
                self.assertEqual(receipt["outcome"], "applied")
                self.assertEqual(receipt["result_inventory_sha256"], summary["result"])
            different = list(host)
            different[different.index("--actor") + 1] = "someone-else"
            self.assertIn(b"another review", run(receiver, *different, summary["offer_sha256"], ok=False))
            with listening() as send:
                self.assertEqual(run(sender, *send), receipt)
            self.assertEqual(run(receiver, *export)["inventory"], summary["result"])
            self.assertEqual((receiver / "saved.ostfp").read_bytes(), result)
            run(receiver, *export, ok=False)
            self.assertEqual((receiver / "saved.ostfp").read_bytes(), result)


if __name__ == "__main__":
    unittest.main()
