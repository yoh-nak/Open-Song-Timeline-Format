"""Minimal offline host. Engine command is chosen by the caller, never by the score."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import wave

from ostf_sdk._offline_singing import _accept, _requests


def run(source, dest, command):
    requests = _requests(source)
    results = []
    for request in requests:
        wire = json.dumps(request, allow_nan=False).encode()
        raw = subprocess.run(command, input=wire, stdout=subprocess.PIPE, check=True, timeout=30)
        reply = json.loads(raw.stdout)
        pcm = _accept(request, reply)
        results.append((request, reply, pcm))
    dest.mkdir(parents=True, exist_ok=False)
    for index, (request, reply, pcm) in enumerate(results):
        reply.pop("audio")
        for name, obj in (("request", request), ("report", reply)):
            (dest / f"{index}.{name}.json").write_text(json.dumps(obj, indent=2, ensure_ascii=False),
                                                       encoding="utf8")
        with wave.open(str(dest / f"{index}.wav"), "wb") as f:
            f.setparams((1, 2, request["pcm"]["rateHz"], 0, "NONE", "NONE"))
            f.writeframes(pcm)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("score", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("engine", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    run(args.score.read_bytes(), args.output, args.engine or [sys.executable, str(Path(__file__).with_name("tone.py"))])
