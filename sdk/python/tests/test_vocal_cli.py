"""Base-install checks for vocal consent and refusal, independent of optional codecs."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from importlib.metadata import PackageNotFoundError
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from ostf_sdk import _vocal_exchange as vocal
from ostf_sdk.convert_cli import main

SCORE = Path(__file__).resolve().parents[3] / "examples/sdk/singing/voices.ostf"


class VocalCLI(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.src = Path(tmp.name) / "source.ostf"
        self.src.write_bytes(SCORE.read_bytes())
        self.dst = self.src.with_suffix(".svp")
        self.version = patch.object(vocal, "version", return_value=vocal.CODEC).start()
        self.addCleanup(patch.stopall)

    def run_cli(self, *args, error=None):
        out, err = StringIO(), StringIO()
        before = self.dst.read_bytes() if self.dst.exists() else None
        with redirect_stdout(out), redirect_stderr(err):
            status = main(["convert-vocal", str(self.src), str(self.dst), *args])
        if error:
            self.assertNotEqual(status, 0)
            self.assertIn(error, err.getvalue())
            self.assertFalse(out.getvalue())
            self.assertEqual(self.dst.read_bytes() if self.dst.exists() else None, before)
            return
        self.assertEqual(status, 0, err.getvalue())
        return json.loads(out.getvalue())

    def test_optional_codec(self):
        self.version.side_effect = PackageNotFoundError("libresvip")
        self.run_cli("--preview", error="LibreSVIP 2.9.3")

    def test_legacy_and_format_limits(self):
        for suffix, message in [(".ust", "one voice"), (".vsq", "Shift_JIS"),
                                (".ostf", "SDK.INVALID_ARGUMENT"), (".unknown", "SDK.INVALID_ARGUMENT")]:
            self.dst = self.src.with_suffix(suffix)
            self.run_cli("--preview", error=message)
        self.run_cli(error="Usage")

    def test_plugin_failure_is_a_diagnostic(self):
        with patch.object(vocal, "vocal_file", side_effect=RuntimeError("codec details")):
            self.run_cli("--preview", error="SDK.UNSUPPORTED_FORMAT")

    def test_lyric_or_gate_loss_blocks_save(self):
        for field, value in [("lyric", "changed"), ("end", 123)]:
            def codec(path, song, options):
                path.write_bytes(b"placeholder")
                result = deepcopy(song)
                result["tracks"][0]["notes"][0][field] = value
                return result
            with patch.object(vocal, "vocal_file", codec):
                self.run_cli("--approve", "unused", error="Reopened vocal")

    def test_approval_binds_source_and_format_not_zip_timestamps(self):
        serial = iter(range(10))

        def codec(path, song, options):
            path.write_bytes(str(next(serial)).encode())
            return deepcopy(song)

        with patch.object(vocal, "vocal_file", codec):
            before = self.run_cli("--preview")
            self.assertFalse(self.dst.exists())
            token = before["approval"]
            self.dst = self.src.with_suffix(".ustx")
            self.run_cli("--approve", token, error="SDK.INVALID_ARGUMENT")
            self.dst = self.src.with_suffix(".svp")
            self.src.write_bytes(SCORE.read_bytes() + b" ")
            self.run_cli("--approve", token, error="SDK.INVALID_ARGUMENT")
            self.src.write_bytes(SCORE.read_bytes())
            saved = self.run_cli("--approve", token)
            self.assertNotEqual(before["outputSha256"], saved["outputSha256"])
            self.assertEqual(before["projectionSha256"], saved["projectionSha256"])
            self.run_cli("--approve", token, error="CLI.OUTPUT_EXISTS")
