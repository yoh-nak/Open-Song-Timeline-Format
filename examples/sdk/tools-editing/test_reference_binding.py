"""Exercise the draft companion byte pin with moved and edited Score files."""

from hashlib import sha256
import json
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from check import load_fixture_inputs
from check_reference_binding import inspect_reference_binding
from test_saved_reference_persistence import fixture_reference, python_title_bytes


def companion_bytes(score, instances):
    document = {"companionVersion": 1, "scoreSha256": sha256(score).hexdigest(), "instances": instances}
    return (json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


class ReferenceBindingTests(unittest.TestCase):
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
