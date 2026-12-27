"""Run the installed C++ client with an interleaved stereo f32le fixture."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("client", type=Path)
    parser.add_argument("input", type=Path)
    parser.add_argument("target")
    parser.add_argument("rate", type=int)
    parser.add_argument("quality", type=int)
    parser.add_argument("--accept-loss", action="store_true")
    args = parser.parse_args()
    frames, extra = divmod(args.input.stat().st_size, 8)
    if extra or not frames:
        parser.error("expected complete interleaved stereo float32 frames")
    request = dict(target=args.target, frames=frames, rate=args.rate, quality=args.quality, revision="demo")
    cmd = [str(args.client.resolve(strict=True)), "--render", str(args.input.resolve(strict=True)),
           json.dumps(request)[1:], str(frames)]
    if args.accept_loss:
        cmd.append("--accept-loss")
    with subprocess.Popen([sys.executable, "-m", "ostf_sdk.render_worker"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as worker:
        try:
            with subprocess.Popen(cmd, stdin=worker.stdout, stdout=worker.stdin) as client:
                worker.stdin.close()
                worker.stdout.close()
                try:
                    status = client.wait(timeout=600)
                finally:
                    if client.poll() is None:
                        client.kill()
            return status or worker.wait(timeout=5)
        finally:
            if worker.poll() is None:
                worker.kill()


if __name__ == "__main__":
    raise SystemExit(main())
