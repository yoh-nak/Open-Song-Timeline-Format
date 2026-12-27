"""Verify the installed streaming client. Run only a trusted client binary."""
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory


def check(client):
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "block.f32le"
        path.write_bytes(struct.pack("<ff", 0.5, -0.25) + bytes(8*4800))
        for target, quality in [("wav@1", 16), ("wav@1", 24), ("wav@1", 32),
                                ("aiff@1", 24), ("flac@1", 24), ("vorbis@1", 192),
                                ("opus@1", 128), ("mp3@1", 192), ("aac-m4a@1", 192)]:
            cmd = [sys.executable, "-m", "ostf_sdk.render_demo", client, path, target, "48000", str(quality)]
            result = subprocess.run([*cmd, "--accept-loss"], cwd=tmp, capture_output=True, timeout=60)
            if result.returncode:
                raise ValueError((target, result.returncode, result.stderr[:300]))
            first, second, summary = result.stderr.decode().splitlines()
            preview, confirmed = json.loads(first), json.loads(second)
            if (preview["status"] != "lossy" or confirmed != dict(preview, status="ok")
                    or summary != f"Checked {preview['outputBytes']} encoded bytes"):
                raise ValueError((preview, confirmed))
            print(target, quality, confirmed["frames"], confirmed["decodedFrames"], flush=True)
        subprocess.run(cmd, cwd=tmp, capture_output=True, timeout=60, check=True)
        print("PASS cancel", flush=True)


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
