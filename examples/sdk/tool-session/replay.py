# SPDX-License-Identifier: MIT
"""Run the consumer with receipt-pinned SDK packages and locked JS dependencies."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
RECEIPT = HERE.parents[2] / "docs/releases/receipts/SDK-1.1.27.json"


def replay(folder):
    assets = json.loads(RECEIPT.read_bytes())["assets"]

    def verified(name):
        path = folder / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != assets[name]["sha256"]:
            raise ValueError(f"SDK receipt mismatch: {name}")
        return path

    wheel = verified("ostf_sdk_development-1.1.27-py3-none-any.whl")
    npm = verified("ostf-sdk-development-1.1.27.tgz")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        example = root / "examples/sdk/tool-session"
        example.mkdir(parents=True)
        for name in ("consumer.py", "session.py", "tool.mjs"):
            shutil.copyfile(HERE / name, example / name)
        fixture = Path("core-note-window/selection.ostf")
        (example.parent / fixture.parent).mkdir()
        shutil.copyfile(HERE.parent / fixture, example.parent / fixture)
        with zipfile.ZipFile(wheel) as package:
            package.extractall(root / "python")
        with tarfile.open(npm) as package:
            package.extractall(root / "sdk", filter="data")
        (root / "sdk/package").rename(root / "sdk/typescript")
        js = HERE.parents[2] / "sdk/typescript"
        locked = json.loads((js / "package-lock.json").read_bytes())["packages"]
        for name in ("node_modules/saxes", "node_modules/xmlchars"):
            if json.loads((js / name / "package.json").read_bytes())["version"] != locked[name]["version"]:
                raise ValueError(f"Dependency version mismatch: {name}")
            shutil.copytree(js / name, root / "sdk/typescript" / name)
        # Isolated Python excludes checkout, PYTHONPATH and user site packages.
        subprocess.run([sys.executable, "-I", "-S", "-B", "-c",
                        "import sys,runpy; sys.path[:0]=['python','examples/sdk/tool-session']; "
                        "runpy.run_path('examples/sdk/tool-session/consumer.py',run_name='__main__')"],
                       cwd=root, check=True)
        print("Verified SDK 1.1.27 wheel and npm. Temporary bytes:", sum(
            f.stat().st_size for f in root.rglob("*") if f.is_file()))


if __name__ == "__main__":
    replay(Path(sys.argv[1]))
