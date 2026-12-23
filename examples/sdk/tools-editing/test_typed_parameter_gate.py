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
    def test_check_direct_request_revision_type(self):
        request = {
            "operation": "set-typed-plugin-parameter", "target": "plugin-parameter",
            "input": dict(INPUT, parameterId="mix", before=25.5, after=10, unit="percent"),
        }
        revisions = (1, 1.0, True, False, "1", None, 2)
        cases = [
            {"catalog": CATALOG, "request": dict(request, revision=revision), "direct": True}
            for revision in revisions
        ]
        self.compare(cases, ["checked", "checked", *(["invalid-proposal"] * 5)])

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
        case("wrong-target", "unlisted", 25.5, 10, instanceId="other", projectRevision=4)
        case("denied", "mode", "hall", "plate", projectRevision=4, catalogRevision=1)
        case("stale", "mix", 25.5, 10, projectRevision=4, catalogRevision=1, unit="ratio")

        self.compare(cases, expected)

    def test_immediate_access_and_revision_matrix(self):
        from itertools import product

        cases, expected = [], []
        for item, after, invalid in zip(CATALOG["parameters"][:3], (0, True, "plate"), (True, 1, "Plate"), strict=True):
            for flags in product((False, True), repeat=4):
                parameter = deepcopy(item)
                parameter["access"] = dict(zip(("read", "write", "automate", "modulate"), flags))
                if not flags[0]:
                    del parameter["value"]
                for result, changes in (
                    ("checked", {}), ("unchanged", {"after": item["value"]}),
                    ("invalid-value", {"after": invalid}), ("stale", {"projectRevision": 4}),
                    ("catalog-changed", {"catalogRevision": 1}),
                ):
                    fields = dict(INPUT, parameterId=item["id"], before=item["value"], after=after)
                    if item["type"] == "number":
                        fields["unit"] = item["unit"]
                    fields.update(changes)
                    cases.append(dict(catalog=dict(CATALOG, parameters=[parameter]),
                                      request=dict(revision=1, operation="set-typed-plugin-parameter",
                                                   target="plugin-parameter", input=fields)))
                    expected.append(result if flags[0] and flags[1] else "denied")
        self.compare(cases, expected)

    def test_validate_automation(self):
        cases = []
        expected = []

        def case(status, *, block_id="block-41", frame_count=4, grant=True, can_read=True,
                 can_write=False, parameter_index=0, **changes):
            catalog = deepcopy(CATALOG)
            parameter = catalog["parameters"][parameter_index]
            parameter["access"].update(read=can_read, automate=grant, write=can_write)
            before = parameter["value"]
            if not can_read:
                parameter.pop("value")
            fields = dict(INPUT, blockId="block-41", parameterId=parameter["id"], before=before,
                          points=[{"frameOffset": 0, "value": 25.5}, {"frameOffset": 3, "value": 50}])
            if parameter["type"] == "number":
                fields["unit"] = parameter["unit"]
            fields.update(changes)
            cases.append({"catalog": catalog, "block": {"id": block_id, "frameCount": frame_count}, "request": {
                "revision": 1, "operation": "automate-typed-plugin-parameter", "target": "plugin-parameter",
                "input": fields,
            }})
            expected.append(status)

        case("checked")
        case("checked", parameter_index=1, points=[{"frameOffset": 1, "value": True}])
        case("checked", parameter_index=2, points=[{"frameOffset": 1, "value": "plate"}])
        case("denied", grant=False, can_write=True)
        case("denied", can_read=False)
        case("stale-block", block_id="block-42")
        case("stale-block", frame_count=0)
        case("stale-block", frame_count=2**32)
        case("invalid-point", points=[{"frameOffset": 4, "value": 50}])
        case("invalid-point", points=[{"frameOffset": -1, "value": 50}])
        case("invalid-point", points=[{"frameOffset": 1.25, "value": 50}])
        case("invalid-point", points=[{"frameOffset": True, "value": 50}])
        case("invalid-point", points=[{"frameOffset": 0, "value": 50}, {"frameOffset": 0, "value": 60}])
        case("invalid-point", points=[{"frameOffset": 2, "value": 50}, {"frameOffset": 1, "value": 60}])
        case("invalid-point", points=[{"frameOffset": 0, "value": 50, "curve": "linear"}])
        case("invalid-proposal", points=[])
        case("invalid-proposal", after=25)
        case("invalid-proposal", blockId="")
        case("invalid-value", points=[{"frameOffset": 0, "value": 101}])
        case("invalid-value", unit="ratio")
        case("invalid-value", parameter_index=2, points=[{"frameOffset": 1, "value": "Plate"}])
        case("stale", before=26)
        case("stale", projectRevision=4)
        case("catalog-changed", catalogRevision=1)
        case("checked", frame_count=2**32 - 1, points=[{"frameOffset": 2**32 - 2, "value": 50}])
        case("stale-block", block_id="wrong", points=[{"frameOffset": -1, "value": 101}])
        self.compare(cases, expected)

    def test_block_boundaries(self):
        cases, expected = [], []
        for size in (1, 2, 4, 512, 0xffff_ffff):
            offsets = (-1, 0, 1, 2, 3, 4) if size <= 2 else (-1, 0, 1, size - 1, size, size + 1)
            for first in offsets:
                for second in offsets:
                    for duration in (None, 0, 1, size, size + 1):
                        points = [{"frameOffset": frame, "value": 50} for frame in (first, second)]
                        operation = "automate-typed-plugin-parameter"
                        valid = 0 <= first < second < size
                        if duration is not None:
                            operation = "ramp-typed-plugin-parameter"
                            for point in points:
                                point["durationFrames"] = duration
                            valid = valid and 0 < duration <= size and first + duration <= second
                        fields = dict(INPUT, blockId="test", parameterId="mix", before=25.5,
                                      unit="percent", points=points)
                        cases.append(dict(catalog=CATALOG, block=dict(id="test", frameCount=size,
                                                                     linearParameterIds=["mix"]),
                                          request=dict(revision=1, operation=operation,
                                                       target="plugin-parameter", input=fields)))
                        expected.append("checked" if valid else "invalid-point")
        self.compare(cases, expected)

    def test_validate_linear_ramps(self):
        cases, expected = [], []
        first = {"frameOffset": 0, "durationFrames": 2, "value": 50}
        second = {"frameOffset": 2, "durationFrames": 4, "value": 75}

        def case(status, *, linear_ids=None, points=None, operation="ramp-typed-plugin-parameter", parameter_index=0,
                 grant=True, block_id="block-41", **changes):
            catalog = deepcopy(CATALOG)
            parameter = catalog["parameters"][parameter_index]
            parameter["access"]["automate"] = grant
            fields = dict(INPUT, blockId="block-41", parameterId=parameter["id"], before=parameter["value"],
                          points=[first, second] if points is None else points)
            if parameter["type"] == "number":
                fields["unit"] = parameter["unit"]
            fields.update(changes)
            block = {"id": block_id, "frameCount": 4}
            if linear_ids is not None:
                block["linearParameterIds"] = linear_ids
            cases.append({"catalog": catalog, "block": block, "request": {
                "revision": 1, "operation": operation, "target": "plugin-parameter", "input": fields,
            }})
            expected.append(status)

        case("denied")
        case("denied", linear_ids=["other"])
        case("denied", linear_ids="mix")
        case("denied", linear_ids=["mix"], grant=False)
        case("denied", linear_ids=["bypass"], parameter_index=1)
        case("checked", linear_ids=["mix"])
        case("stale", linear_ids=["mix"], before=30)
        case("stale-block", linear_ids=["mix"], block_id="block-42")
        case("invalid-point", linear_ids=["mix"], points=[first, {**second, "frameOffset": 1}])
        case("invalid-point", linear_ids=["mix"], points=[{**first, "durationFrames": 0}])
        case("invalid-point", linear_ids=["mix"], points=[{**first, "durationFrames": 5}])
        case("invalid-point", linear_ids=["mix"], points=[{**first, "durationFrames": 0.5}])
        case("invalid-point", linear_ids=["mix"], points=[{**first, "durationFrames": True}])
        case("invalid-point", linear_ids=["mix"], points=[{**first, "frameOffset": 4}])
        case("invalid-point", linear_ids=["mix"], points=[{"frameOffset": 0, "value": 25}])
        case("invalid-point", linear_ids=["mix"], operation="automate-typed-plugin-parameter")
        case("invalid-value", linear_ids=["mix"], points=[{**first, "value": 101}])
        self.compare(cases, expected)

    def compare(self, cases, expected):
        data = json.dumps({"cases": cases}).encode()
        for command in ((sys.executable, "typed_parameter_gate.py"), ("node", "typed-parameter-gate.mjs")):
            with self.subTest(runtime=command[0]):
                run = subprocess.run(command, input=data, capture_output=True, cwd=HERE, timeout=30)
                self.assertEqual(run.returncode, 0, run.stderr.decode(errors="replace"))
                self.assertEqual(json.loads(run.stdout), expected)


if __name__ == "__main__":
    unittest.main()
