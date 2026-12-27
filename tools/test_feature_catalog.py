"""Regression checks for catalog editing. No repository files are changed."""
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build_feature_catalog as catalog


class CatalogTests(unittest.TestCase):
    def test_studio_matches_maturity(self):
        root = Path(__file__).resolve().parents[1]
        reference = None
        for suffix in ("", ".ja", ".es", ".zh"):
            maturity = (root / f"sdk/features/maturity{suffix}.md").read_text("utf8")
            studio = (root / f"docs/STUDIO_INTEGRATION{suffix}.md").read_text("utf8")
            index = (root / f"sdk/features/README{suffix}.md").read_text("utf8")
            compatibility = (root / f"sdk/features/compatibility{suffix}.md").read_text("utf8")
            self.assertIn(f"](../../docs/STUDIO_INTEGRATION{suffix}.md)", index)
            self.assertNotIn('<a id="integration"></a>', compatibility)
            self.assertNotIn(f"compatibility{suffix}.md#integration", index + studio)

            def groups(text):
                return re.findall(r'<a id="(daw|area-[^"]+)"></a>\n## (.+)', text)
            self.assertEqual(groups(studio), groups(maturity))
            def labels(text):
                return [line.split("](")[0] for line in text.split('<a id="daw"></a>')[1].splitlines()
                        if line.startswith("| [")]
            self.assertEqual(labels(studio), labels(maturity))
            self.assertEqual(re.findall(r'#scope-([\w-]+)\)', studio),
                             re.findall(r'id="scope-([\w-]+)"', maturity))
            self.assertEqual(studio.count(" | main | A | B | C | "), len(groups(maturity)))
            marks = []
            for line in studio.splitlines():
                if not line.startswith(("| [", "| ↳")):
                    continue
                cells = line.strip("|").split(" | ")
                self.assertEqual(len(cells), 7, line)
                self.assertTrue(all(cell.strip() for cell in cells))
                self.assertTrue(set(cells[1:5]) <= {"●", "◐", "×", "?", "—"})
                marks.append(cells[1:5])
            if reference is None:
                reference = marks
            self.assertEqual(reference, marks)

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

    def test_conversion_and_voice_routes(self):
        records = catalog.load_records()
        for lang in catalog.LANGS:
            pages = dict(catalog.render(records, lang))
            index = pages[catalog.edition(catalog.INDEX, lang)]
            maturity = pages[catalog.edition(catalog.MATURITY_PAGE, lang)]
            compatibility = (catalog.ROOT / catalog.edition(catalog.REFERENCE, lang)).read_text("utf8")
            for topic, ids in (("conversion", ("svp", "vsqx", "vpr", "ustx", "dawproject",
                                               "recognition", "pdf-export", "musicxml-import", "musicxml-io")),
                               ("singing", ("voice-binding", "voice-archive", "refresh-host", "stem-session"))):
                page = catalog.edition(catalog.BASE / (topic + ".md"), lang)
                for key in ids:
                    link = f"]({page.name}#{key})"
                    self.assertIn(link, index)
                    self.assertIn(link, maturity)
                    if topic == "conversion" or key in ("voice-binding", "voice-archive"):
                        self.assertIn(link, compatibility)

    def test_external_conversion_is_planned_only(self):
        features = json.loads(catalog.MATURITY.read_text("utf8"))
        plan = (catalog.ROOT / "examples/sdk/external-conversion.md").read_text("utf8")
        for lang in catalog.LANGS:
            suffix = "" if lang == "en" else "." + lang
            cells = catalog.integration_cells(features, lang)
            self.assertIn(catalog.anchor("plan" + suffix), plan)
            for key in ("exchange-svp", "exchange-vsqx", "exchange-vpr", "exchange-ustx",
                        "package-conversion", "score-midi", "chordpro", "rendered-audio", "pcm-exchange", "midi-events", "exchange-dawproject", "musicxml-roundtrip", "musicxml", "xml-export",
                        "recognition", "pdf-export", "mxl", "legacy-vocal-files"):
                self.assertEqual(cells[key].split(" | ")[2],
                                 f"[◇](../../examples/sdk/external-conversion.md#plan{suffix})")

    def test_integration_requires_explicit_target_evidence(self):
        features = json.loads(catalog.MATURITY.read_text("utf8"))
        states = json.loads(catalog.INTEGRATION.read_text("utf8"))
        for lang in catalog.LANGS:
            cells = catalog.integration_cells(features, lang)
            page = dict(catalog.render(catalog.load_records(), lang))[catalog.edition(catalog.MATURITY_PAGE, lang)]
            for key in features:
                line = next(x for x in page.splitlines() if catalog.anchor("scope-" + key) in x)
                self.assertEqual(line.count("|"), 8)
                self.assertIn(" | " + cells[key] + " | ", line)
            self.assertIn("../instrument-dsp/FEATURES.tsv", cells["instrument-clap"].split(" | ")[1])
            self.assertNotIn(catalog.ROUTE_MARKS["tested"], cells["keys"].split(" | ")[2])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "integration.json"
            for invalid in ([], ["api", "unknown", "tested"], ["api", "gain-daw", "na"], None):
                bad = states.copy()
                if invalid is None:
                    del bad["keys"]
                else:
                    bad["keys"] = invalid
                path.write_text(json.dumps(bad), encoding="utf8")
                with patch.object(catalog, "INTEGRATION", path), self.assertRaises(ValueError):
                    catalog.integration_cells(features, "ja")

    def test_compact_marks_and_legend(self):
        for marks, labels in ((catalog.LEVEL_MARKS, catalog.LEVELS),
                              (catalog.ROUTE_MARKS, catalog.READINESS)):
            self.assertEqual(marks.keys(), labels.keys())
            self.assertEqual(len(marks), len(set(marks.values())))
            self.assertTrue(all(len(mark) == 1 for mark in marks.values()))
        records = catalog.load_records()
        for lang in catalog.LANGS:
            pages = dict(catalog.render(records, lang))
            page = pages[catalog.edition(catalog.MATURITY_PAGE, lang)]
            self.assertEqual(page.count(catalog.anchor("legend")), 1)
            self.assertEqual(page.count("](#legend)"), len(catalog.AREAS) + 2)
            self.assertEqual(page.count("|---|:---:|:---:|:---:|:---:|:---:|---|"), len(catalog.AREAS) + 1)
            legend = page.split(catalog.anchor("legend"))[1].split(catalog.anchor("area-" + next(iter(catalog.AREAS))))[0]
            for symbol in set(catalog.LEVEL_MARKS.values()) | set(catalog.ROUTE_MARKS.values()):
                self.assertIn(f"**{symbol}**", legend)
            for line in page.splitlines():
                if 'id="scope-' in line:
                    for cell in line.split("|")[2:7]:
                        self.assertEqual(len(catalog.LINK.sub(r"\1", cell).strip().strip("*")), 1)

    def test_local_legends_cover_each_column(self):
        records = catalog.load_records()
        for lang in catalog.LANGS:
            page = dict(catalog.render(records, lang))[catalog.edition(catalog.MATURITY_PAGE, lang)]
            areas = page.split('<a id="area-')
            areas[0] = areas[0].split(catalog.anchor("daw"))[1].split(catalog.anchor("details"))[0]
            for area in areas:
                intro, table = area.split("|---|:---:|:---:|:---:|:---:|:---:|---|")
                intro, tools = intro.split("**Tools**")
                ratings, routes = intro.split("**DAW / PLG / EXT**")
                for row in table.splitlines():
                    if row.startswith("| ["):
                        for column, cell in enumerate(row.split("|")[2:7]):
                            mark = cell.strip().strip("*").split("]")[0].lstrip("[")
                            self.assertIn(f"**{mark}**", tools if column == 4 else routes if column else ratings, row)

    def test_tools_access(self):
        features = json.loads(catalog.MATURITY.read_text("utf8"))
        tasks = json.loads(catalog.DAW.read_text("utf8"))
        cells = catalog.tools_cells(features, tasks)
        self.assertEqual(len(cells), len(features) + len(tasks))
        for key, feature in features.items():
            if feature["area"] in catalog.TOOLS_AREAS or key == "midi-tool-value-transport":
                self.assertEqual(cells[key], ("na", "—"))
        self.assertEqual(cells["tool-velocity"][0], "proposal")
        for key in ("midi-edit-cc", "midi-edit-pc", "midi-edit-bend", "midi-edit-channel-pressure",
                    "midi-edit-poly-pressure", "piano-roll-note-place", "piano-roll-general-edit"):
            self.assertEqual(cells[key], ("proposal", "[✓](#scope-midi-tool-value-transport)"))
        self.assertEqual(cells["piano-roll-note-read"][0], "limited")
        self.assertEqual(cells["daw:automation"][0], "proposal")
        self.assertEqual(cells["daw:plugins"][0], "limited")
        self.assertEqual(cells["daw:project"], cells["score-io"])
        self.assertEqual(cells["mxl"][0], cells["xml-export"][0])

    def test_feature_maturity(self):
        rows = json.loads(catalog.MATURITY.read_text("utf8"))
        for lang in catalog.LANGS:
            pages = dict(catalog.render(catalog.load_records(), lang))
            page = catalog.edition(catalog.MATURITY_PAGE, lang)
            overview, detail = pages[page].split(catalog.anchor("details"))
            tasks = json.loads(catalog.DAW.read_text("utf8"))
            daw = overview.split(catalog.anchor("daw"))[1]
            self.assertIn("](#area-midi-editing)", daw)
            self.assertFalse({"roll", "timing"} & tasks.keys())
            cells = catalog.integration_cells(rows, lang)
            body = [line.split("|") for line in daw.splitlines() if line.startswith("| [")]
            self.assertEqual(len(body), len(tasks))
            for line, task in zip(body, tasks.values()):
                ref = task["evidence"]
                level = task["level"] if "level" in task else rows[ref]["level"]
                self.assertEqual(line[2].strip(), f"**{catalog.LEVEL_MARKS[level]}**")
                if "routes" not in task:
                    self.assertEqual("|".join(line[3:6]).strip(), cells[ref])
                self.assertIn(task[lang][2], line[7])
            for key, names in catalog.LEVELS.items():
                count = sum(row["level"] == key for row in rows.values())
                if count:
                    self.assertIn(f"{names[catalog.LANGS.index(lang)]} **{count}**", overview)
            lines = detail.splitlines()
            self.assertIn(f"]({page.name})", pages[catalog.edition(catalog.INDEX, lang)])
            self.assertEqual(sum(line.startswith("## ") for line in lines), len(catalog.AREAS) + 1)
            labels = [line.split("|")[2].strip().strip("*") for line in lines if line.startswith("| [")]
            self.assertEqual(labels, [catalog.LEVEL_MARKS[r["level"]]
                                      for area in catalog.AREAS for r in rows.values() if r["area"] == area])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "maturity.json"
            rows["lite"]["level"] = "unknown"
            path.write_text(json.dumps(rows), encoding="utf8")
            with patch.object(catalog, "MATURITY", path), self.assertRaises(ValueError):
                dict(catalog.render(catalog.load_records(), "ja"))

    def test_stable_requires_reviewed_scope(self):
        rows = json.loads(catalog.MATURITY.read_text("utf8"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "maturity.json"
            for key in ("transport-frame-control", "lite"):
                altered = dict(rows[key], level="stable", en=["Different scope", "All possible inputs."])
                path.write_text(json.dumps({**rows, key: altered}), encoding="utf8")
                with patch.object(catalog, "MATURITY", path), self.assertRaisesRegex(ValueError, "contract review"):
                    dict(catalog.render(catalog.load_records(), "ja"))

    def test_separate_contracts_from_gaps(self):
        levels = [level for _, group in catalog.STATUS_GROUPS for level in group]
        self.assertCountEqual(levels, catalog.LEVELS.keys())
        rows = json.loads(catalog.MATURITY.read_text("utf8"))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "maturity.json"
            rows["musicxml"]["ja"][1] += "書き出しは対象外です。"
            path.write_text(json.dumps(rows), encoding="utf8")
            with patch.object(catalog, "MATURITY", path), self.assertRaisesRegex(ValueError, "Separate stable"):
                dict(catalog.render(catalog.load_records(), "ja"))

    def test_daw_rejects_unknown_evidence_and_maturity(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "daw.json"
            for field in ("level", "evidence", "routes"):
                rows = json.loads(catalog.DAW.read_text("utf8"))
                rows["transport"][field] = "unknown"
                path.write_text(json.dumps(rows), encoding="utf8")
                with patch.object(catalog, "DAW", path), self.assertRaises(ValueError):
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
