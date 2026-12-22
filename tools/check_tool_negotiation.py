"""Run the strict external consumer against a packed SDK without registry access."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SDK = ROOT / "sdk/typescript"
NPM = shutil.which("npm.cmd") or shutil.which("npm")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, help="Replay the published SDK 1.1.27 tarball")
    baseline = parser.parse_args().baseline
    with tempfile.TemporaryDirectory(prefix="ostf-negotiation-") as folder:
        work = Path(folder)
        packages = []
        for source in (SDK / "node_modules/xmlchars", SDK / "node_modules/saxes", SDK):
            if source == SDK and baseline:
                name = "ostf-sdk-development-1.1.27.tgz"
                receipt = ROOT / "docs/releases/receipts/SDK-1.1.27.json"
                asset = json.loads(receipt.read_bytes())["assets"][name]
                payload = baseline.read_bytes()
                if hashlib.sha256(payload).hexdigest() != asset["sha256"]:
                    raise ValueError("SDK baseline does not match the published receipt")
                (work / name).write_bytes(payload)
                packages.append(name)
                continue
            output = subprocess.check_output(
                [NPM, "pack", str(source), "--offline", "--ignore-scripts", "--json"], cwd=work)
            packages.append(json.loads(output)[0]["filename"])
        (work / "package.json").write_text('{"private":true}', encoding="utf8")
        subprocess.run([NPM, "install", "--offline", "--ignore-scripts", "--no-audit",
                        "--no-fund", *packages], cwd=work, check=True)
        shutil.copyfile(ROOT / "examples/sdk/tool-session/negotiation.mts", work / "negotiation.mts")
        subprocess.run(["node", str(SDK / "node_modules/typescript/bin/tsc"), "--strict",
                        "--module", "NodeNext", "--target", "ES2022", "--skipLibCheck", "false",
                        "negotiation.mts"], cwd=work, check=True)
        subprocess.run(["node", "negotiation.mjs"], cwd=work, check=True)


if __name__ == "__main__":
    main()
