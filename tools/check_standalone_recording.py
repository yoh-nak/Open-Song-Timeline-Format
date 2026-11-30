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
    rename_js = shutil.copy(workshop / "rename-score.mjs", tmp)
    python = [sys.executable, "-I", "-c", python_runner, python_site]
    local_score = tmp / original.name
    shutil.copyfile(original, local_score)
    (tmp / "song").mkdir()
    local_audio = tmp / "song/base.wav"
    shutil.copyfile(base, local_audio)
    shutil.copy(workshop / "daybreak-legacy.ostf", tmp)
    upgrade_js = shutil.copy(workshop / "upgrade-with-media.mjs", tmp)
    expected = f"6.0.0 song/base.wav {base.stat().st_size} {pin}"
    for program in ([node, upgrade_js], [*python, workshop / "upgrade-with-media.py"]):
        upgraded = subprocess.run(program, capture_output=True, text=True, check=True)
        assert upgraded.stdout.strip() == expected, upgraded.stdout
    source = local_score.read_bytes()
    old_title = b'"title": "Daybreak"'
    assert source.count(old_title) == 1
    expected_revision = source.replace(old_title, b'"title": "Night take"')
    unpinned = tmp / "no-pin.ostf"
    del pinned["resources"][0]["sha256"]
    unpinned.write_text(json.dumps(pinned), encoding="utf-8")
    for program, editor, name in (
        ([node, js], [node, rename_js], "JS.ostf"),
        ([*python, workshop / "check-recording.py"], [*python, workshop / "rename-score.py"], "PY.ostf"),
    ):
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

        edit = [*editor, local_score, "Night take", name]
        subprocess.run(edit, check=True)
        saved = tmp / name
        assert saved.read_bytes() == expected_revision
        assert local_score.read_bytes() == source
        resource = json.loads(saved.read_bytes())["resources"][0]
        assert resource["uri"] == "song/base.wav" and resource["sha256"] == pin
        reopened = subprocess.run([*program, saved, resource["id"], saved.parent / resource["uri"]],
                                  capture_output=True, text=True, check=True)
        assert json.loads(reopened.stdout)["status"] == "match"
        retry = subprocess.run([*editor, local_score, "Another title", name], capture_output=True)
        assert retry.returncode and saved.read_bytes() == expected_revision
        assert local_audio.read_bytes() == base.read_bytes()
print("Daybreak recording: five identity cases, byte-exact title edit, reopen and no overwrite in each SDK.")
