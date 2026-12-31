"""Exercise a built C++20 client with a Unicode path and the installed workers."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def check(client):
    def run(module, *args):
        result = subprocess.run([sys.executable, "-m", "ostf_sdk." + module, client, *args],
                                capture_output=True, timeout=90)
        assert result.returncode == 0, result.stderr
        return result.stderr.splitlines()

    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "採用譜 🎵 canción.ostf"
        data = (Path(__file__).resolve().parents[1] / "score-pdf/meadow.ostf").read_bytes()
        source.write_bytes(data)
        args = ("conversion_demo", source, "ostf@6.0.0")
        response, = run(*args, "notationParts", "--track", "melody")
        catalog = json.loads(response)
        assert catalog["parts"] == [dict(partId="part", trackIds=["melody"])]
        assert catalog["sourceSha256"] == catalog["scoreSha256"] == sha256(data).hexdigest()
        choice = dict(partId="part", revision="編集 8", trackId="melody",
                      sourceSha256=catalog["sourceSha256"], scoreSha256=catalog["scoreSha256"])
        for target in ("musicxml@4.0", "mxl@4.0", "score-pdf@1"):
            accept = [] if target == "mxl@4.0" else ["--accept-loss"]
            lines = run(*args, target, "--adopted-part", json.dumps(choice), *accept)
            preview, decision = map(json.loads, lines[:2])
            assert preview["status"] == "lossy" and preview["report"]["partTrackIds"] == ["melody"]
            assert decision["status"] == ("ok" if accept else "cancelled")
            assert source.read_bytes() == data
            print(target, decision["status"])
        audio = source.with_suffix(".f32le")
        audio.write_bytes(bytes(513 * 8))
        run("render_demo", audio, "wav@1", "48000", "24", "--accept-loss")
        assert audio.read_bytes() == bytes(513 * 8)
        print("wav@1 ok")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
