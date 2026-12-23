"""Run the installed command outside the checkout, without importing the SDK."""

from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent


def check(executable):
    baseline = json.loads((ROOT / "export-baseline.json").read_bytes())
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    with TemporaryDirectory() as folder:
        work = Path(folder)

        def run(*args, status=0, diagnostic=""):
            result = subprocess.run([executable, *args], cwd=work, env=env, capture_output=True, timeout=60)
            if result.returncode != status or diagnostic.encode() not in result.stderr:
                raise RuntimeError((args, result.returncode, result.stderr))
            if status:
                if result.stdout or b"Traceback" in result.stderr:
                    raise RuntimeError("Unexpected success report or uncaught exception")
                return
            return json.loads(result.stdout)

        for name, expected in baseline["cases"].items():
            src = work / (name + ".ostf")
            dst = work / (name + " 出力.musicxml")
            if name == "melody":
                src.write_bytes((ROOT / "melody-export.ostf").read_bytes())
            else:
                run("import-musicxml", ROOT / (name + "-input.musicxml"), src)
            original = src.read_bytes()
            report = run("export-musicxml", src, dst)
            output = dst.read_bytes()
            required = dict(expected, reportVersion=1, operation="export-musicxml", musicXmlVersion="4.0",
                            sourceSha256=sha256(original).hexdigest(), projectionChecked=True)
            if any(report.get(k) != v for k, v in required.items()) or sha256(output).hexdigest() != expected["outputSha256"]:
                raise RuntimeError(f"Output or report differs for {name}")
            run("export-musicxml", src, dst, status=1, diagnostic="CLI.OUTPUT_EXISTS")
            if src.read_bytes() != original or dst.read_bytes() != output:
                raise RuntimeError("Input or existing output changed")
        bad = work / "invalid.ostf"
        bad.write_bytes(b"{}")
        refused = work / "refused.musicxml"
        run("export-musicxml", bad, refused, status=1, diagnostic="SDK.UNSUPPORTED_FORMAT")
        run("export-musicxml", src, work / "missing" / "out.musicxml", status=1, diagnostic="CLI.IO")
        run("export-musicxml", src, status=2, diagnostic="Usage:")
        if refused.exists():
            raise RuntimeError("Unexpected file after refusal")
    print(f'{len(baseline["cases"])} exports matched {baseline["commit"]}, no overwrite, refusal, I/O and usage OK')


if __name__ == "__main__":
    check(str(Path(sys.argv[1]).resolve()) if len(sys.argv) > 1 else "ostf-convert")
