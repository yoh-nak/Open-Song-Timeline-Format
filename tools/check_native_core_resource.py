"""Check the Rust preview against the same standalone resource cases as JS and Python."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def check(reader, score, resource_id, selected, limits, error=None):
    original, media = score.read_bytes(), selected.read_bytes()
    result = subprocess.run([reader, score, resource_id, selected, *map(str, limits)],
                            capture_output=True, encoding="utf-8")
    assert score.read_bytes() == original and selected.read_bytes() == media
    if error:
        assert result.returncode and result.stderr.strip() == error, (error, result)
        assert not result.stdout
        return
    result.check_returncode()
    row = next(r for r in json.loads(original)["resources"] if r["id"] == resource_id)
    pin = row.get("sha256")
    assert result.stdout.splitlines() == [
        f'Resource: "{resource_id}" ({row["kind"]})',
        f'Saved URI: "{row["uri"]}"',
        f"Matched saved SHA-256: {pin}" if pin else "No saved SHA-256",
        f"Selected file: {len(media)} bytes, {sha256(media).hexdigest()}",
        f"Score: {len(original)} bytes, {sha256(original).hexdigest()}",
    ], result.stdout


def main():
    root = Path(__file__).resolve().parents[1]
    reader = Path(sys.argv[1]).resolve()
    fixture = json.loads((root / "sdk/fixtures/core-supplied-resource.json").read_bytes())
    count = 0
    with TemporaryDirectory() as name:
        temp = Path(name)
        score, selected = temp / "song.ostf", temp / "host-selected.bin"
        for source in fixture["sources"]:
            template = json.loads((root / source).read_bytes())
            for case in fixture["cases"]:
                value = {**template, "resources": case["rows"]}
                for key in ("format", "version"):
                    if key in case:
                        value[key] = case[key]
                score.write_bytes(json.dumps(value, ensure_ascii=False).encode())
                selected.write_bytes(bytes.fromhex(case.get("data", fixture["data"])))
                limits = (case.get("scoreLimit", score.stat().st_size), case.get("resourceLimit", selected.stat().st_size))
                try:
                    check(reader, score, fixture["resourceId"], selected, limits, case.get("error"))
                except (AssertionError, subprocess.SubprocessError) as exc:
                    raise AssertionError((source, case["name"])) from exc
                count += 1
        workshop = root / "examples/sdk/workshop"
        for filename in ("daybreak-legacy.ostf", "daybreak-with-audio.ostf"):
            score.write_bytes((workshop / filename).read_bytes())
            row, = json.loads(score.read_bytes())["resources"]
            for take, error in (("base.wav", None), ("variation.wav", "SDK.STALE_ARTIFACT")):
                selected.write_bytes((workshop / "song" / take).read_bytes())
                check(reader, score, row["id"], selected, (), error)
                count += 1
    print(f"Rust standalone resource checks passed: {count} cases.")


if __name__ == "__main__":
    main()
