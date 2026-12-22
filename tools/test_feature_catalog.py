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

    def test_feature_maturity(self):
        rows = json.loads(catalog.MATURITY.read_text("utf8"))
        for lang in catalog.LANGS:
            pages = dict(catalog.render(catalog.load_records(), lang))
            page = catalog.edition(catalog.MATURITY_PAGE, lang)
            lines = pages[page].splitlines()
            self.assertIn(f"]({page.name})", pages[catalog.edition(catalog.INDEX, lang)])
            self.assertEqual(sum(line.startswith("## ") for line in lines), len(catalog.AREAS))
            labels = [line.split("|")[2].strip() for line in lines if line.startswith("| [")]
            self.assertEqual(labels, [catalog.LEVELS[r["level"]][catalog.LANGS.index(lang)]
                                      for area in catalog.AREAS for r in rows.values() if r["area"] == area])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "maturity.json"
            rows["lite"]["level"] = "unknown"
            path.write_text(json.dumps(rows), encoding="utf8")
            with patch.object(catalog, "MATURITY", path), self.assertRaises(ValueError):
                dict(catalog.render(catalog.load_records(), "ja"))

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
                for lang in catalog.LANGS:
                    previous = (root / catalog.edition(catalog.REFERENCE, lang)).read_text("utf8")
                    section = previous.split(catalog.anchor("capabilities"))[1].split(catalog.anchor("dsp"))[0]
                    self.assertIn(f"]({catalog.edition(catalog.MATURITY_PAGE, lang).name})", section)
                    self.assertNotIn("|", section)
                ref = root / catalog.MATURITY_PAGE
                original = ref.read_bytes()
                ref.write_bytes(original.replace(b"# Maturity", b"Extra log entry\n## Maturity"))
                with patch.object(sys, "argv", ["catalog"]), self.assertRaisesRegex(SystemExit, "maturity"):
                    catalog.main()
                catalog.main()
                self.assertEqual(ref.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
