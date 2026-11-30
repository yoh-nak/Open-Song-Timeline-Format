"""A standalone score can be listed even when the recording is offline."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def check(reader, workshop):
    recording = (workshop / "song/base.wav").read_bytes()
    variation = (workshop / "song/variation.wav").read_bytes()
    assert len(recording) == len(variation) and recording != variation
    with TemporaryDirectory() as name:
        folder = Path(name)
        for filename in ("daybreak-legacy.ostf", "daybreak-with-audio.ostf"):
            score = folder / filename
            original = (workshop / filename).read_bytes()
            score.write_bytes(original)
            song = json.loads(original)
            declaration, = song["resources"]
            assert declaration["uri"] == "song/base.wav"
            assert hashlib.sha256(recording).hexdigest() == declaration["sha256"]
            asset = folder / "song/base.wav"
            asset.parent.mkdir(exist_ok=True)
            expected = [song["song"]["title"], *["  " + track["name"] for track in song["tracks"]]]
            for audio in (None, variation, recording):
                if audio is None:
                    asset.unlink(missing_ok=True)
                else:
                    asset.write_bytes(audio)
                result = subprocess.run([reader, score], check=True, capture_output=True, encoding="utf-8")
                assert result.stdout.splitlines() == expected, (filename, result.stdout)
                assert score.read_bytes() == original
                assert (asset.read_bytes() if asset.exists() else None) == audio
    print("Rust song summary: Core 5.4 and 6.0 retain the same title and track listing with absent, changed or matching media.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    check(Path(sys.argv[1]).resolve(), root / "examples/sdk/workshop")
