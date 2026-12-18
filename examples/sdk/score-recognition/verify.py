"""Run from any directory. Optional output directory for the review walkthrough."""
from copy import deepcopy
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/score-recognition"))
import bridge
from readers import vector, raster, recognize
from ostf_sdk.core import read_core_note_window


def encode(obj):
    return bridge.dump(obj).encode()


def reject(reason, fn, *args):
    try:
        fn(*args)
    except ValueError as exc:
        if reason not in str(exc):
            raise
        return
    raise AssertionError("accepted " + reason)


def verify(name, reader):
    pdf = (HERE / name).read_bytes()
    result = recognize(pdf, bridge.request(pdf, 2), reader)
    cells = result["cells"]
    assert bridge.validate(pdf, 2, result) == []
    assert cells[2]["choices"] == [{"kind": "rest"}]
    assert [c["choices"][0].get("accidental") for c in cells] == [
        "sharp", "none", None, "none", "none", "flat", "natural", "none"]
    clean = bridge.preview(pdf, 2, encode(result), {})
    expected = bridge.stage(pdf, 2, encode(result), {}, clean)
    for other in (cells[:-1], cells + cells[-1:]):
        reject("measure length", bridge.validate, pdf, 2, dict(result, cells=other))
    for field, value in (("page", 2), ("id", "m1b2"), ("confidence", True),
                         ("confidence", 1.1), ("box", [0, 0, 0, 1]),
                         ("choices", [{"kind": "rest", "step": "G"}]),
                         ("choices", [dict(cells[0]["choices"][0], accidental="double")]),
                         ("choices", [dict(cells[0]["choices"][0], step="H")])):
        bad = deepcopy(result)
        bad["cells"][0][field] = value
        reject("m1b1", bridge.validate, pdf, 2, bad)
    reject("request", bridge.validate, pdf+b" ", 2, result)
    reject("request", bridge.validate, pdf, 1, result)
    reject("duplicate", bridge.parse, b'{"x":1,"x":2}')
    reject("pdf", bridge.request, b"bad", 2)

    # Inject a missed note and an ambiguous accidental, keeping the real rest.
    fixes = {cells[i]["id"]: cells[i]["choices"][0] for i in (0, 3)}
    cells[3]["choices"] = []
    reject("unresolved m1b4", bridge.preview, pdf, 2, encode(result), {})
    cells[0]["choices"].append(dict(fixes["m1b1"], accidental="natural"))
    raw = encode(result)
    assert bridge.validate(pdf, 2, result) == ["m1b1", "m1b4"]
    reject("unresolved m1b1", bridge.stage, pdf, 2, raw, {}, clean)
    reject("corrections", bridge.preview, pdf, 2, raw, dict(fixes, typo={}))
    review = bridge.preview(pdf, 2, raw, fixes)
    reject("stale", bridge.stage, pdf, 2, raw, fixes, clean)
    reject("stale", bridge.stage, pdf, 2, raw, dict(fixes, m1b4={"kind":"rest"}), review)
    reject("stale", bridge.stage, pdf, 2, raw+b" ", fixes, review)
    data = bridge.stage(pdf, 2, raw, fixes, review)
    assert data == expected
    assert review["sourceCells"][3]["choices"] == []
    assert review["rows"][3]["corrected"]
    assert review["rows"][2]["event"] == {"kind": "rest"}
    # Re-run the external JSON interface, including rejection with no stdout.
    from subprocess import run
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as directory:
        cmd = [sys.executable, bridge.__file__]
        def call(op, *paths, success=True):
            proc = run([*cmd, op, HERE / name, "2", *paths], capture_output=True)
            assert (proc.returncode == 0) == success, proc.stderr
            return proc.stdout
        paths = [Path(directory) / n for n in ("result", "fixes", "approval")]
        assert bridge.parse(call("request")) == result["request"]
        paths[0].write_bytes(raw)
        paths[1].write_bytes(encode(fixes))
        assert bridge.parse(call("validate", paths[0]))["unresolved"] == ["m1b1", "m1b4"]
        paths[2].write_bytes(call("preview", *paths[:2]))
        assert call("stage", *paths) == data
        paths[2].write_bytes(encode(clean))
        assert call("stage", *paths, success=False) == b""
    notes = read_core_note_window(data, 0, 3840, 100000, 10000)
    assert [(n.start_tick, n.end_tick, n.pitch) for n in notes] == [
        (0, 480, 66), (480, 960, 66), (1440, 1920, 66), (1920, 2400, 65),
        (2400, 2880, 70), (2880, 3360, 71), (3360, 3840, 67)]
    assert bridge.parse(data)["timeline"]["duration"] == 3840
    print(name, review["request"]["sha256"], [n.pitch for n in notes], review["candidateSha256"])
    if len(sys.argv) == 2:
        out = Path(sys.argv[1]) / reader.__name__
        out.mkdir(parents=True, exist_ok=False)
        for file, content in (("result.json", raw), ("fixes.json", encode(fixes))):
            (out / file).write_bytes(content)
    return data


if __name__ == "__main__":
    a = verify("study.pdf", vector)
    b = verify("scan.pdf", raster)
    assert a == b
    print("Identical reviewed Core bytes. Both readers passed.")
