"""Exercise the draft companion byte pin with moved and edited Score files."""

from hashlib import sha256
import json
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from check import DEMO, load_fixture_inputs
from check_reference_binding import inspect_reference_binding, plan_reference_recovery
from test_saved_reference_persistence import fixture_reference, python_title_bytes


def companion_bytes(score, instances):
    document = {"companionVersion": 1, "scoreSha256": sha256(score).hexdigest(), "instances": instances}
    return (json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


class ReferenceBindingTests(unittest.TestCase):
    def test_documented_companion_matches_the_published_score(self):
        score = (DEMO / "a-path-into-the-chorus.ostf").read_bytes()
        companion = Path(__file__).with_name("ostf-tool-companion-standalone.example.json").read_bytes()
        reference = Path(__file__).with_name("ostf-tool-reference.example.json").read_bytes()
        self.assertEqual(inspect_reference_binding(score, companion),
                         {"status": "matched", "instances": [json.loads(reference)]})
        self.assertEqual(inspect_reference_binding(score + b"\n", companion)["status"], "score-mismatch")

    @staticmethod
    def save_snapshots():
        standalone, _, _ = load_fixture_inputs()
        source = json.dumps(standalone).encode("utf-8")
        instances = [json.loads(fixture_reference())]
        with TemporaryDirectory() as temporary:
            project = Path(temporary) / "snapshot.ostf"
            project.write_bytes(source)
            edited = python_title_bytes(project)
        return (source, companion_bytes(source, instances)), (edited, companion_bytes(edited, instances))

    def test_recovery_decisions_for_complete_and_interrupted_saves(self):
        old, new = self.save_snapshots()
        for current, expected in (
            (old, {"status": "previous-intact"}),
            (new, {"status": "completed"}),
            ((new[0], old[1]), {"status": "can-complete", "replaceFromIntended": ["companion"]}),
            ((old[0], new[1]), {"status": "can-complete", "replaceFromIntended": ["score"]}),
        ):
            with self.subTest(expected=expected):
                self.assertEqual(plan_reference_recovery(current, old, new), expected)
        self.assertEqual(plan_reference_recovery(old, old, old), {"status": "unchanged"})
        settings_only = old[0], companion_bytes(old[0], [])
        self.assertEqual(plan_reference_recovery(old, old, settings_only), {"status": "previous-intact"})
        self.assertEqual(plan_reference_recovery(settings_only, old, settings_only), {"status": "completed"})

    def test_unexpected_current_content_or_bad_snapshots_suspend_recovery(self):
        old, new = self.save_snapshots()
        for pair, names in (
            ((old[0] + b"\n", new[1]), ["score"]),
            ((new[0], old[1] + b"\n"), ["companion"]),
            ((old[0] + b"\n", old[1] + b"\n"), ["score", "companion"]),
        ):
            self.assertEqual(plan_reference_recovery(pair, old, new), {"status": "conflict", "files": names})
        self.assertEqual(plan_reference_recovery(old, old, (new[0], old[1])),
                         {"status": "invalid-snapshot", "snapshot": "intended", "reason": "score-mismatch"})
        result = plan_reference_recovery(new, (old[0], b"{}"), new)
        self.assertEqual((result["status"], result["snapshot"]), ("invalid-snapshot", "previous"))

    def test_recovery_cli_leaves_every_file_intact(self):
        old, new = self.save_snapshots()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            files = [root / str(index) for index in range(6)]
            inputs = (new[0], old[1], *old, *new)
            for path, body in zip(files, inputs, strict=True):
                path.write_bytes(body)
            result = subprocess.check_output([
                sys.executable, Path(__file__).with_name("check_reference_binding.py"), *files[:2],
                "--previous", *files[2:4], "--intended", *files[4:],
            ], timeout=20)
            self.assertEqual(json.loads(result), {"status": "can-complete", "replaceFromIntended": ["companion"]})
            self.assertEqual(tuple(path.read_bytes() for path in files), inputs)

    def test_moved_pair_matches_and_preserves_settings_without_paths(self):
        core, _, _ = load_fixture_inputs()
        source = json.dumps(core).encode("utf-8")
        first = json.loads(fixture_reference())
        second = first | {"instanceId": "another.instance", "settings": {"schema": "velocity-style/1", "value": None}}
        raw = companion_bytes(source, [first, second])
        with TemporaryDirectory() as temporary:
            folder = Path(temporary)
            score = folder / "before.ostf"
            sidecar = folder / "fixture.json"
            score.write_bytes(source)
            sidecar.write_bytes(raw)
            moved = folder / "moved"
            moved.mkdir()
            renamed = Path(copyfile(score, moved / "renamed.ostf"))
            same_reference = Path(copyfile(sidecar, moved / "renamed.json"))
            match = inspect_reference_binding(renamed.read_bytes(), same_reference.read_bytes())
            self.assertEqual(match, {"status": "matched", "instances": [first, second]})
            result = subprocess.check_output([
                sys.executable, Path(__file__).with_name("check_reference_binding.py"), renamed, same_reference,
            ], timeout=20)
            self.assertEqual(json.loads(result), {
                "status": "matched", "instanceIds": ["vocal.velocity", "another.instance"],
            })
            self.assertEqual(same_reference.read_bytes(), raw)

    def test_replaced_score_cannot_bind_to_old_companion(self):
        core, _, _ = load_fixture_inputs()
        source = json.dumps(core).encode("utf-8")
        raw = companion_bytes(source, [json.loads(fixture_reference())])
        with TemporaryDirectory() as temporary:
            score = Path(temporary) / "same-name.ostf"
            score.write_bytes(source)
            edited = python_title_bytes(score)
        for changed in (edited, source + b"\n"):
            with self.subTest(changed_digest=sha256(changed).hexdigest()):
                result = inspect_reference_binding(changed, raw)
                self.assertEqual(result, {"status": "score-mismatch", "expected": sha256(source).hexdigest(),
                                          "actual": sha256(changed).hexdigest()})

    def test_duplicate_instance_and_ambiguous_json_are_refused(self):
        source = b'{"song":{"title":"fixture"}}'
        reference = json.loads(fixture_reference())
        with self.assertRaisesRegex(ValueError, "unique nonempty instanceId"):
            inspect_reference_binding(source, companion_bytes(source, [reference, reference]))
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            inspect_reference_binding(source, b'{"companionVersion":1,"companionVersion":1}')


if __name__ == "__main__":
    unittest.main()
