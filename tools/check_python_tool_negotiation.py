"""Build and check the isolated Python wheel, or replay the pinned SDK baseline."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, help="Published SDK 1.1.27 wheel")
    parser.add_argument("--no-build-isolation", action="store_true", help="Use installed build tools")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="ostf-tool-wheel-") as temp:
        work = Path(temp)
        pip = [sys.executable, "-m", "pip", "--disable-pip-version-check"]
        if args.baseline:
            name = "ostf_sdk_development-1.1.27-py3-none-any.whl"
            receipt = ROOT / "docs/releases/receipts/SDK-1.1.27.json"
            data = args.baseline.read_bytes()
            if hashlib.sha256(data).hexdigest() != json.loads(receipt.read_bytes())["assets"][name]["sha256"]:
                raise ValueError("published wheel checksum mismatch")
            wheel = work / name
            wheel.write_bytes(data)
        else:
            source = work / "source"
            shutil.copytree(ROOT / "sdk/python", source, ignore=shutil.ignore_patterns(
                "build", "dist", "*.egg-info", "__pycache__", ".venv"))
            options = ["--no-build-isolation", "--no-index"] if args.no_build_isolation else []
            subprocess.run([*pip, "wheel", "--no-deps", *options, str(source)], cwd=work, check=True)
            wheel, = work.glob("*.whl")
        # A fresh virtual environment, no source checkout, no inherited PYTHONPATH.
        subprocess.run([sys.executable, "-m", "venv", "--without-pip", str(work / "venv")], check=True)
        exe = work / "venv" / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
        subprocess.run([*pip, "--python", str(exe), "install", "--no-index", "--no-deps", str(wheel)],
                       cwd=work, check=True)
        consumer = work / "negotiation.py"
        shutil.copyfile(ROOT / "examples/sdk/tool-session/negotiation.py", consumer)
        subprocess.run([str(exe), "-I", str(consumer), str(work / "venv")], cwd=work, check=True)


if __name__ == "__main__":
    main()
