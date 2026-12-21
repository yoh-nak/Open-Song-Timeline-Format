"""Regression checks for catalog editing. No repository files are changed."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build_feature_catalog as catalog


class CatalogTests(unittest.TestCase):
    def test_reject_ambiguous_or_historical_updates(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            json.loads('{"pitch": {}, "pitch": {}}', object_pairs_hook=catalog.unique)
        files = {p.name: p.read_text("utf8") for p in catalog.DATA.glob("*.json")}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name, text in files.items():
                (folder / name).write_text(text, encoding="utf8")
            with patch.object(catalog, "DATA", folder):
                for field, value in (("purpose", "0.77.0-rc.1"), ("status", "2026-01-01: test"),
                                     ("status", "x" * 341), ("history", "one more update")):
                    with self.subTest(field=field, value=value[:20]):
                        obj = json.loads(files["pitch.json"])
                        obj["pitch"]["ja"][field] = value
                        (folder / "pitch.json").write_text(json.dumps(obj), encoding="utf8")
                        with self.assertRaises(ValueError):
                            catalog.load_records()

    def test_direct_append_fails_check_and_is_replaced_on_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for lang in catalog.LANGS:
                path = catalog.edition(catalog.REFERENCE, lang)
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_bytes((catalog.ROOT / path).read_bytes())
            with patch.object(catalog, "ROOT", root), patch.object(sys, "argv", ["catalog", "--write"]):
                catalog.main()
                index = root / catalog.INDEX
                expected = index.read_bytes()
                index.write_bytes(expected + b"\nAnother test run\n")
                with patch.object(sys, "argv", ["catalog"]), self.assertRaisesRegex(SystemExit, "README"):
                    catalog.main()
                catalog.main()
                self.assertEqual(index.read_bytes(), expected)


if __name__ == "__main__":
    unittest.main()
