"""Revision 1 scale additions through package roots and independent host processes."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import check
from preflight_editing_profile import sdk

HERE = Path(__file__).resolve().parent


def encode(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def scale(key, start, duration, step="C", alter=0, intervals=(0, 2, 4, 5, 7, 9, 11)):
    return dict(id=key, start=start, duration=duration, tonic=dict(step=step, alter=alter), intervals=list(intervals))


def verify_core():
    fixture = json.loads((HERE.parents[2] / "sdk/fixtures/tool-velocity-core-cases.json").read_bytes())
    chords = [dict(id="late", start=900, duration=80, label="G"),
              dict(id="early", start=470, duration=30, label="Am")]
    existing = [scale("right", 960, 120), scale("left", 0, 480)]
    source = fixture["source"].replace('"chords": []', '"chords": ' + encode(chords))
    source = source.replace('"scales": []', '"scales": ' + encode(existing))
    source = source.replace('"velocity": 60,', '"velocity": 6.00e1,')
    expected_context = dict(ppq=960, startTick=480, endTick=960, chords=chords, scales=[])
    context = sdk.read_draft_scale_context(source.encode(), 100000, 480, 960)
    assert json.loads(sdk.encode_draft_scale_context(context)) == expected_context
    wide = sdk.read_draft_scale_context(source.encode(), 100000, 479, 961)
    crossing = {**expected_context, "startTick": 479, "endTick": 961, "scales": existing}
    assert json.loads(sdk.encode_draft_scale_context(wide)) == crossing
    cases, expected = [], []

    def add(rows, want=None, start=480, end=960, **options):
        proposal = rows if isinstance(rows, str) else encode(rows)
        cases.append(dict(proposal=proposal, start=start, end=end, **options))
        if want is None:
            want = source.replace(encode(existing), encode(existing + rows))
        expected.append(want)

    major = [0, 2, 4, 5, 7, 9, 11]
    for step in "ABCDEFG":
        for alter in range(-2, 3):
            for root in major:
                intervals = sorted((pitch - root) % 12 for pitch in major)
                add([scale("mode", 480, 480, step, alter, intervals)])
    row = scale("fresh", 480, 480)
    add([scale("second", 720, 240), scale("first", 480, 240)])
    add([scale("one", 480, 1), scale("last", 959, 1)])
    invalid = "SDK.INVALID_STRUCTURE"
    for key in ("n1", "untouched", "early", "right", "lite.melody", "lite.clip.1", "lite.section.1"):
        add([scale("ok", 480, 1), scale(key, 481, 1)], invalid)
    for change in (dict(start=479), dict(duration=481), dict(duration=0), dict(duration=True),
                   dict(start=480.5), dict(id="bad id"), dict(tonic=dict(step="H", alter=0)),
                   dict(tonic=dict(step="A", alter=3)), dict(intervals=[]), dict(intervals=[2, 4]),
                   dict(intervals=[0, 0]), dict(intervals=[0, 12]), dict(intervals=[0, True]), dict(extra=1)):
        add([{**row, **change}], invalid)
    add([], invalid)
    add([scale("same", 480, 10), scale("same", 490, 10)], invalid)
    add([scale("a", 700, 30), scale("b", 480, 221)], invalid)
    add([scale("cross.left", 479, 2)], invalid, start=0)
    add([scale("cross.right", 959, 2)], invalid, end=1080)
    add([row], invalid, alternate=source.replace('"id":"late"', '"id":"early"'))
    add([row], "SDK.INVALID_ARGUMENT", end=480)
    add([row], "SDK.INVALID_ARGUMENT", start=-1)
    add([row], "SDK.STALE_ARTIFACT", stale=True)
    add([row], "SDK.STALE_ARTIFACT", stale=True, stage=dict(existing=existing))
    add([row], [row], stage=dict(existing=existing))
    add([row], invalid, stage=dict(existing=""))
    opaque = source.replace('"format": "OSTF",', '"format": "OSTF",\n' +
                            fixture["extensionMember"].replace('"gain":', '"id":"fresh","gain":'))
    assert opaque != source
    add([row], opaque.replace(encode(existing), encode(existing + [row])), alternate=opaque)
    add([row], "SDK.INVALID_ARGUMENT", end=2**53)
    add([row], invalid, stage=dict(existing=[dict(id="long", start=2**53 - 2, duration=2)]))
    add([row], invalid, stage=dict(existing=[dict(id="nested", start=200, duration=10),
                                             dict(id="long", start=0, duration=481)]))
    add(encode([row]).ljust(65536), source.replace(encode(existing), encode(existing + [row])))
    add(" " * 65537, "SDK.RESOURCE_LIMIT")
    js = json.loads(subprocess.check_output(["node", HERE / "scale-contract.mjs"],
                                           input=json.dumps(dict(source=source, cases=cases)).encode()))
    assert js["wide"] == crossing
    assert js["context"] == expected_context and len(js["results"]) == len(cases)
    for index, (case, want) in enumerate(zip(cases, expected)):
        data = bytearray(case.get("alternate", source).encode())
        request = case["proposal"].encode()
        start, end = case["start"], case["end"]
        try:
            if "stage" in case:
                result = list(sdk.stage_draft_scale_additions(request, start, end, 4, 5 if case.get("stale") else 4,
                                                               case["stage"]["existing"]))
            else:
                identity = sdk.ByteSequence.capture(b"stale" if case.get("stale") else data, 100000).identify()
                output = sdk.write_draft_core_scale_additions(data, identity, 100000, start, end, request)
                result = output.output.copy_bytes().decode()
        except sdk.SdkError as error:
            result = error.diagnostic.code
        assert data.decode() == case.get("alternate", source)
        assert result == want == js["results"][index], (index, str(result)[:80], str(want)[:80],
                                                        str(js["results"][index])[:80])
    print(len(cases), "Core scale cases per SDK", flush=True)


def verify_hosts(root):
    core, edited, demo = check.load_fixture_inputs()
    sources = [json.dumps(value, ensure_ascii=False).encode() for value in (core, edited)]
    jobs = []
    for ext, op, mode, status in check.case_matrix(None, True, True, True, preview_stale=True):
        if op == "edit-scale":
            source, competitor = [check.make_project(data, demo) if ext == ".ostfp" else data for data in sources]
            jobs.append((root, source, competitor, core, ext, op, mode, status))
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda args: check.run_pair(*args), jobs))
    print(len(jobs), "paired scale scenarios")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    verify_core()
    with TemporaryDirectory() as temp:
        verify_hosts(Path(temp).resolve())
