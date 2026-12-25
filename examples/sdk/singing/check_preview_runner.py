"""Check child termination and recovery on existing two-voice timing fixtures."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_timed_ipa import source


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "source.ostf").write_bytes(source(-119))
        (root / "edited.ostf").write_bytes(source(-90))
        for script in ("check_preview_runner.mjs", "check_preview_burst.mjs"):
            subprocess.run(["node", Path(__file__).with_name(script), sys.executable, root],
                           check=True, env=dict(os.environ, TEMP=tmp, TMP=tmp, TMPDIR=tmp))
            assert not list(root.glob("ostf-preview-*"))
