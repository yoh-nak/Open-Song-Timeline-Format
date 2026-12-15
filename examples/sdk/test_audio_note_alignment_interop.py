# SPDX-License-Identifier: MIT
"""Check the JavaScript and Python WAV-to-Core reference examples against each other."""

import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from test_audio_note_alignment import EXAMPLE, STAGING_SCORE, analysis_report, encode, score_bytes


class NoteInteropTest(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.score = self.directory / "score.ostf"
        self.analysis = self.directory / "analysis.json"
        self.analysis.write_bytes(encode(analysis_report()))
        self.engines = {
            "python": [sys.executable, str(EXAMPLE)],
            "javascript": [os.environ.get("OSTF_TEST_NODE", "node"), str(EXAMPLE.with_suffix(".mjs"))],
        }

    def run_reference(self, engine, *args, ok=True):
        result = subprocess.run(
            [*self.engines[engine], str(self.score), str(self.analysis), *map(str, args)],
            capture_output=True, check=False, timeout=30,
        )
        self.assertEqual(result.returncode, 0 if ok else 2, result.stderr.decode(errors="replace"))
        return result.stdout

    def review(self, engine, origin, grid):
        return self.run_reference(engine, "--wav-origin-tick", origin, "--snap-ticks", grid)

    @staticmethod
    def staging(review, output):
        return ("--review", review, "--track", "lead", "--clip", "lead-1", "--stage-output", output)

    def test_fractional_clock_across_decimal_tempo_change(self):
        # Keep this tempo token in decimal form to test the SDK's exact source clock.
        source = score_bytes().replace(b'"bpm": 60}', b'"bpm": 60.125}')
        self.score.write_bytes(source)
        python = json.loads(self.review("python", 880, 48))
        javascript = json.loads(self.review("javascript", 880, 48))
        self.assertEqual(javascript, python)
        # The tempo changes after 2000 frames. The remaining 560 frames use 60.125 BPM.
        self.assertEqual(javascript["noteCandidates"][0]["endSourceTickExclusive"],
                         {"numerator": "291367", "denominator": "300"})

    def test_grouped_javascript_api_and_exact_tempo_boundary(self):
        module = os.environ.get("OSTF_TEST_INSTALLED_NPM")
        dist = Path(module, "dist") if module else EXAMPLE.parents[2] / "sdk" / "typescript" / "dist"
        code = """
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const {readCoreSourceTickPositions: ticks, stageCoreNotePlacements: stage} = await import(process.argv[1]);
const root = await import(process.argv[2]);
assert.equal(ticks, root.readCoreSourceTickPositions);
assert.equal(stage, root.stageCoreNotePlacements);
const score = readFileSync(0);
assert.deepEqual(ticks(score, [0, 1999, 2000, 2000, 2001, 2025], 48000, 880, 1000000, 20)
  .map(({audioFrame, numerator, denominator}) => [audioFrame, numerator, denominator]), [
  [0, "880", "1"], [1999, "23999", "25"], [2000, "960", "1"], [2000, "960", "1"],
  [2001, "48001", "50"], [2025, "1921", "2"],
]);
for (const frames of [[1, 0], [-1], [true], [2 ** 53]]) {
  assert.throws(() => ticks(score, frames, 48000, 880, 1000000, 20),
    (error) => error.diagnostic?.code === "SDK.INVALID_ARGUMENT");
}
assert.throws(() => ticks(score, [0], 48000, 880, 1000000, 2),
  (error) => error.diagnostic?.code === "SDK.RESOURCE_LIMIT");
"""
        result = subprocess.run(
            [self.engines["javascript"][0], "--input-type=module", "-e", code,
             (dist / "core-entry.js").resolve().as_uri(), (dist / "index.js").resolve().as_uri()],
            input=score_bytes(), capture_output=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr.decode(errors="replace"))

    def test_javascript_public_staging_snapshots_input_and_rejects_bad_edits(self):
        module = os.environ.get("OSTF_TEST_INSTALLED_NPM")
        dist = Path(module, "dist") if module else EXAMPLE.parents[2] / "sdk" / "typescript" / "dist"
        code = """
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
const {stageCoreNotePlacements: stage, readCoreNoteWindow} = await import(process.argv[1]);
const source = readFileSync(0);
const options = {trackId: "lead", clipId: "lead-1", expectedSha256: createHash("sha256").update(source).digest("hex"),
  maxInputBytes: 1000000, maxChecks: 20000};
const first = {id: "new.a", startTick: 1440, endTickExclusive: 1464, pitch: 69};
const second = {id: "new.b", startTick: 1464, endTickExclusive: 1512, pitch: 72};
const mutable = Buffer.from(source);
const notes = [{...first}, {...second}];
const pending = stage(mutable, notes, options);
mutable.fill(0);
notes[0].pitch = 0;
const staged = (await pending).copyBytes();
assert.deepEqual(readCoreNoteWindow(staged, 1440, 2880, 1000000, 20000, "lead", "lead-1")
  .map(({id, startTick, endTick, pitch}) => [id, startTick, endTick, pitch]),
  [["new.a", 1440, 1464, 69], ["new.b", 1464, 1512, 72]]);
for (const invalid of [[second, first], [first, {...second, id: first.id}], [first, {...second, startTick: 1460}]]) {
  await assert.rejects(stage(source, invalid, options), (err) => err.diagnostic?.code === "SDK.INVALID_ARGUMENT");
}
await assert.rejects(stage(Buffer.concat([source, Buffer.from(" ")]), [first], options),
  (err) => err.diagnostic?.code === "SDK.STALE_ARTIFACT");
"""
        result = subprocess.run(
            [self.engines["javascript"][0], "--input-type=module", "-e", code,
             (dist / "core-entry.js").resolve().as_uri()],
            input=STAGING_SCORE.read_bytes(), capture_output=True, timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr.decode(errors="replace"))

    def test_cross_engine_review_and_identical_candidate_bytes(self):
        core = STAGING_SCORE.read_bytes()
        self.score.write_bytes(core)
        analysis = self.analysis.read_bytes()
        result = {}
        for maker, acceptor in (("python", "javascript"), ("javascript", "python")):
            review = self.directory / f"{maker}.json"
            review.write_bytes(self.review(maker, 1440, 24))
            output = self.directory / f"{acceptor}.ostf"
            self.run_reference(acceptor, *self.staging(review, output))
            result[acceptor] = output.read_bytes()
        self.assertEqual(result["python"], result["javascript"])
        self.assertEqual(self.score.read_bytes(), core)
        self.assertEqual(self.analysis.read_bytes(), analysis)

    def test_both_reject_stale_tampered_and_collapsed_reviews(self):
        core = STAGING_SCORE.read_bytes()
        self.score.write_bytes(core)
        original = self.review("python", 1440, 24)
        collapsed = self.review("python", 1440, 480)
        changed = json.loads(original)
        changed["noteCandidates"][0]["gridPreview"]["endTickExclusive"] += 24
        review = self.directory / "review.json"
        output = self.directory / "unused.ostf"
        for source, data in ((core + b" ", original), (core, encode(changed)), (core, collapsed)):
            self.score.write_bytes(source)
            review.write_bytes(data)
            for engine in self.engines:
                with self.subTest(engine=engine, cause=(len(source), len(data))):
                    self.run_reference(engine, *self.staging(review, output), ok=False)
                    self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
