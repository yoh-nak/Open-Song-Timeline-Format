"""Read the written measure order and expand one bounded MusicXML repeat."""

import argparse
import json
from pathlib import Path
from ostf_sdk._musicxml import MAX_BYTES, TempoError
from ostf_sdk._musicxml_repeat_navigation import read_repeat_order


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--ppq", type=int, help="Also derive exact source-tick ranges and a Core Visit plan")
    args = parser.parse_args()
    try:
        with args.file.open("rb") as source:
            result = read_repeat_order(source.read(MAX_BYTES + 1), ppq=args.ppq)
    except (OSError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
