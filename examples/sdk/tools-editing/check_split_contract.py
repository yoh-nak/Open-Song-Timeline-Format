"""Cross-language SDK 1.x contract for splitting selected direct Clip notes."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import check
from preflight_editing_profile import sdk

HERE = Path(__file__).resolve().parent


def stroke(start, end, velocity):
    return dict(startTick=start, endTick=end, velocity=velocity)


def group(key, *strokes):
    return dict(noteId=key, strokes=strokes)


def verify_core():
    fixtures = HERE.parents[2] / "sdk/fixtures"
    fixture = json.loads((fixtures / "tool-velocity-core-cases.json").read_bytes())
    target = fixture["target"]
    source = fixture["source"].replace('"velocity": 60,', '"velocity": 6.00e1,')
    source = source.replace('"id": "n2"', '"id": "n2", "enabled": false, "releaseVelocity": 33')
    original = json.loads(source)
    notes = original["tracks"][0]["clips"][0]["notes"]
    assert '"velocity": 6.00e1,' in source and notes[1]["start"] == 800
    cases, expected = [], []
    same = group("n1", stroke(320, 560, 60))
    selected = ["n2", "n1"]

    def add(rows, want, fresh=(), ids=selected, stale=False):
        cases.append(dict(ids=ids, proposal=rows if isinstance(rows, str) else json.dumps(rows), fresh=fresh, stale=stale))
        expected.append(want)

    add([], source)
    add([group("n2"), same], source)
    for cut in range(801, 1040):
        rows = [same, group("n2", stroke(800, cut, 1), stroke(cut, 1040, 127))]
        add(rows, [notes[0], {**notes[1], "duration": cut - 800, "velocity": 1},
                   {**notes[1], "id": "fresh", "start": cut, "duration": 1040 - cut, "velocity": 127}], ["fresh"])
    pair = group("n2", stroke(800, 900, 20), stroke(950, 1040, 100))
    first = group("n1", stroke(320, 400, 10), stroke(401, 560, 122))
    add([pair, first], [
        {**notes[0], "duration": 80, "velocity": 10},
        {**notes[0], "id": "new.a", "start": 401, "duration": 159, "velocity": 122},
        {**notes[1], "duration": 100, "velocity": 20},
        {**notes[1], "id": "new.b", "start": 950, "duration": 90, "velocity": 100},
    ], ["new.b", "new.a"])
    for fresh in ([], ["n1"], ["n2"], ["untouched"], ["x", "y"], ["bad id"], ["a" * 129], "x", [[]]):
        add([pair], "SDK.INVALID_ARGUMENT", fresh)
    add([pair, first], "SDK.INVALID_ARGUMENT", ["x", "x"])
    for ids in (["n1", "n1"], "n1", [[]]):
        add([], "SDK.INVALID_ARGUMENT", ids=ids)
    add([pair], "SDK.UNRESOLVED_RESOURCE", ["fresh"], ["n1"])
    add([pair], "SDK.STALE_ARTIFACT", ["fresh"], stale=True)
    add([pair, pair], "SDK.INVALID_STRUCTURE", ["a", "b"])
    add([pair, group("n1", stroke(320, 560, 123))], "SDK.UNSUPPORTED_FORMAT", ["x"])
    for bad in (stroke(799, 810, 50), stroke(800, 1041, 50), stroke(800, 800, 50),
                stroke(800, 801, 0), stroke(800, 801, 128), stroke(800, 801, True),
                stroke(800.5, 900, 50)):
        add([first, group("n2", bad)], "SDK.INVALID_STRUCTURE", ["x"])
    add([group("n2", stroke(800, 950, 1), stroke(949, 1040, 2))], "SDK.INVALID_STRUCTURE", ["x"])
    add(" " * 65537, "SDK.RESOURCE_LIMIT")
    output = subprocess.check_output(["node", HERE / "split-contract.mjs"],
                                     input=json.dumps(dict(source=source, target=target, cases=cases)).encode())
    js = json.loads(output)
    assert len(js) == len(cases)
    identity = sdk.ByteSequence.capture(source.encode(), 100000).identify()
    stale = sdk.ByteSequence.capture(b"other", 100000).identify()
    for index, (case, want) in enumerate(zip(cases, expected)):
        data = bytearray(source.encode())
        try:
            result = sdk.write_draft_core_note_splits(
                data, stale if case["stale"] else identity, 100000, target["trackId"], target["clipId"],
                case["ids"], case["proposal"].encode(), case["fresh"])
            actual = result.output.copy_bytes().decode()
        except sdk.SdkError as error:
            actual = error.diagnostic.code
        assert data == source.encode() and actual == js[index], (index, actual[:90], js[index][:90])
        if isinstance(want, list):
            expected_score = json.loads(source)
            expected_score["tracks"][0]["clips"][0]["notes"][:2] = want
            assert json.loads(actual) == expected_score, index
            if len(want) == 3:
                assert '"velocity": 6.00e1,' in actual
        else:
            assert actual == want, (index, actual[:80], str(want)[:80])
    print(len(cases), "Core split cases per SDK", flush=True)


def verify_hosts(root):
    core, edited, demo = check.load_fixture_inputs()
    sources = [json.dumps(value, ensure_ascii=False).encode() for value in (core, edited)]
    jobs = []
    for ext, op, mode, status in check.case_matrix(None, True, True, True, preview_stale=True):
        if op == "split-notes":
            source, competitor = [check.make_project(data, demo) if ext == ".ostfp" else data for data in sources]
            jobs.append((root, source, competitor, core, ext, op, mode, status))
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda args: check.run_pair(*args), jobs))
    print(len(jobs), "paired split scenarios")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    verify_core()
    with TemporaryDirectory() as temp:
        verify_hosts(Path(temp).resolve())
