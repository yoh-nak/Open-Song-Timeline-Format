"""JSON Lines worker. Only the host chooses the input file."""
import argparse
import json
import sys

from ostf_theory import analyze


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=argparse.FileType("rb"))
    handle = parser.parse_args().project
    source = None
    if handle:
        with handle:
            source = handle.read((64 << 20) + 1)
        if len(source) > 64 << 20:
            parser.error("project exceeds 64 MiB")
    stream = sys.stdin.buffer
    while line := stream.readline(65537):
        try:
            if len(line) > 65536:
                while line and not line.endswith(b"\n"):
                    line = stream.readline(65537)
                raise ValueError("request exceeds 64 KiB")
            request = json.loads(line.decode(), object_pairs_hook=unique)
            response = {"result": analyze(request, project=source)}
        except (ValueError, ImportError, RecursionError) as error:
            code = getattr(getattr(error, "diagnostic", None), "code", type(error).__name__)
            response = {"error": {"code": code, "message": str(error)}}
        print(json.dumps(response, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
