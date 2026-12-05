"""Replay the same checked edits through the TypeScript and Python SDKs."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

HERE = Path(__file__).resolve().parent
CATALOG = json.loads((HERE.parents[2] / "sdk/fixtures/tool-parameter-catalog.json").read_text(encoding="utf-8"))["catalog"]
INPUT = dict(projectId="song-session", instanceId="vocal-reverb", projectRevision=5, catalogRevision=2)


class TypedParameterGateTest(unittest.TestCase):
    def test_validate_before_dispatch(self):
        cases = []
        expected = []

        def case(status, parameter, before, after, *, allow_choice=False, operation="set-typed-plugin-parameter",
                 **changes):
            catalog = deepcopy(CATALOG)
            if allow_choice:
                catalog["parameters"][2]["access"]["write"] = True
            fields = dict(INPUT, parameterId=parameter, before=before, after=after)
            if parameter == "mix":
                fields["unit"] = "percent"
            fields.update(changes)
            cases.append({"catalog": catalog, "request": {
                "revision": 1, "operation": operation, "target": "plugin-parameter", "input": fields,
            }})
            expected.append(status)

        case("checked", "mix", 25.5, 10)
        case("checked", "bypass", False, True)
        case("checked", "mode", "hall", "plate", allow_choice=True)
        case("unchanged", "mix", 25.5, 25.5)
        case("invalid-value", "mix", 25.5, 101)
        case("invalid-value", "mix", 25.5, True)
        case("invalid-value", "mix", 25.5, 10, unit="ratio")
        case("invalid-value", "mode", "hall", "Plate", allow_choice=True)
        case("invalid-value", "bypass", False, 1)
        case("invalid-value", "bypass", False, True, unit=None)
        case("denied", "unlisted", "hall", "plate")
        case("denied", "mode", "hall", "plate")
        case("denied", "lock", False, True)
        case("wrong-target", "mix", 25.5, 10, instanceId="other")
        case("catalog-changed", "mix", 25.5, 10, catalogRevision=1)
        case("stale", "mix", 25.5, 10, projectRevision=4)
        case("stale", "mix", 26, 10)
        case("invalid-proposal", "mix", 25.5, 10, operation="set-plugin-parameter")
        case("invalid-proposal", "mix", 25.5, 10, trackId="unrelated")
        case("invalid-proposal", "mix", 25.5, 10, projectRevision=True)

        data = json.dumps({"cases": cases}).encode()
        for command in ((sys.executable, "typed_parameter_gate.py"), ("node", "typed-parameter-gate.mjs")):
            with self.subTest(runtime=command[0]):
                run = subprocess.run(command, input=data, capture_output=True, cwd=HERE, timeout=30)
                self.assertEqual(run.returncode, 0, run.stderr.decode(errors="replace"))
                self.assertEqual(json.loads(run.stdout), expected)


if __name__ == "__main__":
    unittest.main()
