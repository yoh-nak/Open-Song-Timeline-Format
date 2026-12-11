"""Read the initial tempo for the bounded MusicXML adapter draft."""

import argparse
import json
from pathlib import Path

from ostf_sdk._musicxml import DECIMAL, MAX_BYTES, TempoError, read_initial_tempo, read_xml


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open("rb") as source:
            result = read_initial_tempo(source.read(MAX_BYTES + 1))
    except (OSError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
