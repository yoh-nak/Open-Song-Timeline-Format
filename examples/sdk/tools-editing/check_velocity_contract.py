"""SDK 1.x selected attack velocity contract in two independent hosts."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import check
from preflight_editing_profile import sdk

HERE = Path(__file__).resolve().parent


def verify_core():
    fixture = json.loads((HERE.parents[2] / "sdk/fixtures/tool-velocity-core-cases.json").read_bytes())
    source = fixture["source"].replace('"velocity": 60,', '"velocity": 6.00e1,')
    assert '"velocity": 6.00e1,' in source
    target = fixture["target"]
    ids = ["n2", "n1"]
    cases, expected = [], []

    def add(rows, result, selection=ids):
        proposal = rows if isinstance(rows, str) else json.dumps(rows)
        cases.append(dict(ids=selection, proposal=proposal))
        expected.append(result)

    same = dict(noteId="n1", before=60, after=60)
    absent = dict(noteId="n2", before=None, after=1)
    add([same], source)
    for value in range(1, 128):
        inserted = source.replace('"id": "n2"', f'"id": "n2","velocity":{value}')
        add([dict(absent, after=value), same], inserted)
    add([dict(same, after=122), absent], source.replace("6.00e1", "122").replace(
        '"id": "n2"', '"id": "n2","velocity":1'))
    add([absent, dict(same, after=123)], "SDK.INVALID_STRUCTURE")
    add([absent, dict(same, before=59)], "SDK.STALE_ARTIFACT")
    add([dict(absent, before=1)], "SDK.STALE_ARTIFACT")
    add([same, same], "SDK.INVALID_STRUCTURE")
    for invalid in (0, 128, True, 2.5, None, "80"):
        add([dict(absent, after=invalid)], "SDK.INVALID_STRUCTURE")
    for selection in ([], ["n1", "n1"], ["missing"], ["n1"], "n2", [[]]):
        add([absent], "SDK.INVALID_ARGUMENT", selection)
    add([], "SDK.INVALID_ARGUMENT")
    add(" " * 65537, "SDK.RESOURCE_LIMIT")
    for case, want in zip(cases, expected):
        original = bytearray(source.encode())
        try:
            changes = sdk.parse_draft_velocity_changes(case["proposal"].encode())
            output = sdk.write_draft_core_note_velocities(
                original, 100000, track_id=target["trackId"], clip_id=target["clipId"],
                selected_note_ids=case["ids"], changes=changes)
            actual = output.output.copy_bytes().decode()
        except sdk.SdkError as error:
            actual = error.diagnostic.code
        assert actual == want and original == source.encode(), (case["ids"], actual[:100], want[:100])
    result = subprocess.run(["node", HERE / "velocity-contract.mjs"], check=True, stdout=subprocess.PIPE,
                            input=json.dumps(dict(source=source, target=target, cases=cases)).encode())
    assert json.loads(result.stdout) == expected
    print(len(cases), "Core velocity cases per SDK", flush=True)


def verify_hosts(root):
    core, edited, demo = check.load_fixture_inputs()
    sources = [json.dumps(value, ensure_ascii=False).encode() for value in (core, edited)]
    op = "edit-note-velocity"
    jobs = []
    for ext in check.FORMATS:
        source, competitor = [check.make_project(data, demo) if ext == ".ostfp" else data for data in sources]
        for name, command in check.HOSTS.items():
            folder = root / (name + ext)
            folder.mkdir()
            working, config = folder / ("score" + ext), folder / "case.json"
            working.write_bytes(source)
            selection = check.fixture_selection(op, "commit", None)
            # An invalid selection must fail before a tool process can be launched.
            selection["stdioTool"] = str(folder / "must-not-start.mjs")
            for patch, code in [
                ({"noteIds": selection["noteIds"] * 2}, "SDK.INVALID_ARGUMENT"),
                ({"noteIds": ["missing"]}, "SDK.INVALID_ARGUMENT"),
                ({"target": {**check.TARGET, "clipId": "missing"}}, "SDK.UNRESOLVED_RESOURCE"),
                ({"target": {**check.TARGET, "trackId": "missing"}}, "SDK.UNRESOLVED_RESOURCE"),
            ]:
                config.write_text(json.dumps({**selection, **patch}), encoding="utf8")
                result = json.loads(subprocess.check_output([*command, working, config, folder], timeout=35))
                assert result["status"] == "rejected" and result["diagnostic"] == code, result
                assert result["undoDepth"] == [0, 0, 0] and working.read_bytes() == source
        for suffix, action, mode, status in check.case_matrix(None, True, True, True, preview_stale=True):
            if suffix == ext and action == op:
                jobs.append((root, source, competitor, core, ext, op, mode, status))
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda args: check.run_pair(*args), jobs))
    print(len(jobs), "paired Core/OSTFP cases and 16 prelaunch refusals")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    verify_core()
    with TemporaryDirectory() as temp:
        verify_hosts(Path(temp).resolve())
