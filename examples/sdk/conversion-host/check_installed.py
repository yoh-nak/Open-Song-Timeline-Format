"""Replay installed C++20 consumer for every v1 direction. Only run a trusted executable."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from ostf_sdk import conversion_worker as worker


def check(client):
    root = Path(__file__).resolve().parent
    cases = json.loads((root / "cases.json").read_bytes())
    source = (root / cases["source"]).resolve()
    with TemporaryDirectory() as tmp:
        def run(args, expected=0):
            result = subprocess.run([sys.executable, "-m", "ostf_sdk.conversion_demo", client, *args],
                                    cwd=tmp, timeout=105)
            if result.returncode != expected:
                raise RuntimeError((args, result.returncode, expected))

        run([])
        incoming = Path(tmp) / "input.dawproject"
        _, payload = worker.prepare(cases["routes"][0], source.read_bytes())
        incoming.write_bytes(payload)
        for route in cases["routes"]:
            args = [source if route["source"] == worker.CORE else incoming, route["source"], route["target"]]
            for track in route.get("trackIds", []):
                args.extend(["--track", track])
            if "options" in route:
                args.extend(["--velocity", str(route["options"]["missingVelocity"])])
            run([*args, "--accept-loss"])
            print("PASS", route["source"], route["target"], flush=True)
        run([source, worker.CORE, worker.DAW])
        run([source, worker.CORE, "svp@113"], expected=2)
        print("PASS cancel and unsupported version")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
