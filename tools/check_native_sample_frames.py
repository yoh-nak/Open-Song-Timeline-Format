"""Verify a native selection example against the authored (decimal) tempo clock."""
import json
from fractions import Fraction
from pathlib import Path
import subprocess
import sys
import tempfile


def score(changes, version="6.0.0", ppq="480"):
    # Keep the JSON number tokens intact, including significant trailing digits.
    rows = ",".join('{"at":' + at + ',"bpm":' + bpm + '}' for at, bpm in changes)
    return ('{"format":"OSTF","version":' + json.dumps(version) + ',"ppq":' + ppq
            + ',"timeline":{"tempoChanges":[' + rows + ']}}')


def frames(changes, start, end, hz, ppq):
    total = Fraction(0)
    for i, (at, bpm) in enumerate(changes):
        stop = int(changes[i + 1][0]) if i + 1 < len(changes) else end
        ticks = max(0, min(end, stop) - max(start, int(at)))
        total += Fraction(ticks * hz * 60, ppq) / Fraction(bpm)
    return total


def verify(executable, source):
    count = 0

    def check(text, start=0, end=1, hz=44100, expected=None, diagnostic=None):
        nonlocal count
        source.write_text(text, encoding="utf-8")
        before = source.read_bytes()
        result = subprocess.run([str(executable), str(source), str(start), str(end), str(hz)],
                                capture_output=True, text=True, timeout=15)
        if expected is None:
            assert result.returncode != 0 and not result.stdout.strip(), (text, result)
            if diagnostic is not None:
                rust_error = {"SDK.RESOURCE_LIMIT": "ResourceLimit", "SDK.INVALID_STRUCTURE": "InvalidStructure"}[diagnostic]
                assert result.stderr.strip() in (diagnostic, f"Error: {rust_error}"), (diagnostic, result)
        else:
            output = f"{expected.numerator}/{expected.denominator} frames"
            assert result.returncode == 0 and result.stdout.strip() == output, (text, start, end, result, output)
        assert source.read_bytes() == before
        count += 1

    for version in ("5.4.0", "6.0.0"):
        changes = [("0", "120.1"), ("8", "1.25e2"), ("20", "62.5000")]
        for start, end in [(0, 0), (0, 1), (0, 8), (7, 9), (8, 20), (9, 40), (20, 40)]:
            for hz in [1, 44100, 768000]:
                check(score(changes, version), start, end, hz, frames(changes, start, end, hz, 480))

    for bpm in ("120.00000000000001", "119.99999999999999", "1000", "1e+2"):
        changes = [("0", bpm)]
        check(score(changes), expected=frames(changes, 0, 1, 44100, 480))

    good = score([("0", "120")])
    for args in [(1, 0, 44100), (0, 1, 0), (0, 1, 768001), (0, 2**53, 1)]:
        check(good, *args)
    for bad in ('"120"', 'true', 'null', '-1', '0', '1000.0000000000000001', '1e-500'):
        check(score([("0", bad)]))
    for changes in [[], [("1", "120")], [("0", "60"), ("0", "120")],
                    [("0", "60"), ("8", "false")], [('"0"', "120")]]:
        check(score(changes))
    check(good.replace('"ppq":480', '"ppq":480,"ppq":480'))
    check(good.replace('"6.0.0"', '"9.0.0"'))
    check(score([("0", "120")], ppq="960001"))
    root = Path(__file__).resolve().parents[1]
    fixture = json.loads((root / "sdk/fixtures/core-source-frame-interop.json").read_bytes())
    for entry in fixture["cases"]:
        item = fixture["sources"][entry["source"]]
        text = (root / item["path"]).read_bytes().decode("utf-8")
        if "replace" in item:
            before, after = item["replace"]
            text = text.replace(before, after, 1)
        diagnostic = entry.get("nativeError")
        expected = None if diagnostic else Fraction(*(int(part) for part in entry["fraction"]))
        check(text, 0, entry["tick"], entry["sampleRateHz"], expected, diagnostic)
    print(f"{executable.name}: {count} source-clock selections and refusals passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        verify(Path(sys.argv[1]).resolve(), Path(directory) / "selection.ostf")
