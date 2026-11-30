"""Run the documented Daybreak examples with the installed JavaScript and Python SDKs."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

workshop = Path(__file__).resolve().parents[1] / "examples/sdk/workshop"
node, npm_consumer, python_site = sys.argv[1:]
original = workshop / "daybreak-with-audio.ostf"
base, variation = (workshop / "song" / name for name in ("base.wav", "variation.wav"))
pinned = json.loads(original.read_bytes())
pin = pinned["resources"][0]["sha256"]
assert base.stat().st_size == variation.stat().st_size
python_runner = ("import runpy, sys; sys.path.insert(0, sys.argv.pop(1)); "
                 "sys.argv.pop(0); runpy.run_path(sys.argv[0], run_name='__main__')")

with TemporaryDirectory(dir=npm_consumer) as directory:
    tmp = Path(directory)
    js = shutil.copy(workshop / "check-recording.mjs", tmp)
    unpinned = tmp / "no-pin.ostf"
    del pinned["resources"][0]["sha256"]
    unpinned.write_text(json.dumps(pinned), encoding="utf-8")
    for program in ([node, js], [sys.executable, "-I", "-c", python_runner, python_site,
                                 str(workshop / "check-recording.py")]):
        for score, recording, expected in ((original, base, "match"), (original, variation, "mismatch"),
                                            (unpinned, base, "unpinned")):
            result = subprocess.run([*program, score, "daybreak.preview", recording], capture_output=True, text=True)
            assert result.returncode == int(expected == "mismatch"), result.stderr
            row = json.loads(result.stdout)
            assert row["uri"] == "song/base.wav" and row["status"] == expected, row
            assert row["bytes"] == recording.stat().st_size and (row["sha256"] == pin) == (recording == base), row
        missing = subprocess.run([*program, original, "unknown", base], capture_output=True, text=True)
        assert missing.returncode and "Expected one audio resource" in missing.stderr, missing
        missing_file = subprocess.run([*program, original, "daybreak.preview", tmp / "absent.wav"],
                                      capture_output=True, text=True)
        assert missing_file.returncode and "absent.wav" in missing_file.stderr, missing_file
print("Daybreak recording identity: five cases passed in each installed SDK.")
