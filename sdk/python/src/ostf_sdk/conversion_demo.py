"""Wire a trusted C++ demo executable to one worker. No shell or shared files."""
import argparse
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("client", type=Path)
    parser.add_argument("file", nargs="?")
    parser.add_argument("source", nargs="?")
    parser.add_argument("target", nargs="?")
    parser.add_argument("--track", action="append")
    parser.add_argument("--voice", action="append")
    parser.add_argument("--voices-v1", action="store_true")
    parser.add_argument("--normalize-audio", action="store_true")
    parser.add_argument("--overlap", choices=["reject", "fifo"])
    parser.add_argument("--drum-channel", type=int, action="append")
    parser.add_argument("--project-id")
    parser.add_argument("--velocity", type=int)
    parser.add_argument("--accept-loss", action="store_true")
    args = parser.parse_args()
    command = [str(args.client.resolve(strict=True))]
    if args.file:
        if not args.source or not args.target:
            parser.error("specify source and target")
        fields = dict(source=args.source, target=args.target)
        if args.track:
            fields["trackIds"] = args.track
        if args.velocity is not None:
            fields["options"] = dict(missingVelocity=args.velocity)
        if args.voice or args.voices_v1:
            if args.velocity is not None:
                parser.error("velocity is for DAWproject notes only")
            fields["options"] = dict(profile="voices-v1")
            if args.voice:
                fields["options"]["voiceIds"] = args.voice
        if args.project_id:
            fields.setdefault("options", {})["projectId"] = args.project_id
        if args.normalize_audio:
            fields.setdefault("options", {})["normalizeAudio"] = True
        if args.overlap:
            fields.setdefault("options", {})["overlap"] = args.overlap
        if args.drum_channel:
            fields.setdefault("options", {})["drumChannels"] = args.drum_channel
        command.extend([args.file, json.dumps(fields)[1:]])
        if args.accept_loss:
            command.append("--accept-loss")
    with subprocess.Popen([sys.executable, "-m", "ostf_sdk.conversion_worker"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as worker:
        try:
            with subprocess.Popen(command, stdin=worker.stdout, stdout=worker.stdin) as client:
                worker.stdin.close()
                worker.stdout.close()
                try:
                    status = client.wait(timeout=90)
                finally:
                    if client.poll() is None:
                        client.kill()
            return status or worker.wait(timeout=5)
        finally:
            if worker.poll() is None:
                worker.kill()


if __name__ == "__main__":
    raise SystemExit(main())
