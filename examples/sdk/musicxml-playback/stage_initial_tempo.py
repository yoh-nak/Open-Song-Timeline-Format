"""Stage a Core candidate from a MusicXML tempo preview and its source digests."""

import argparse
import json
import sys
from pathlib import Path

from ostf_sdk import SdkError
from ostf_sdk._musicxml import MAX_BYTES, TempoError
from ostf_sdk._musicxml_tempo import CORE_LIMIT, stage_initial_tempo, stage_initial_tempo_result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("score", type=Path)
    parser.add_argument("--source-sha256", required=True)
    parser.add_argument("--base-sha256", required=True)
    parser.add_argument("--measure-id")
    parser.add_argument("--mark-id")
    args = parser.parse_args()
    try:
        with args.musicxml.open("rb") as source, args.score.open("rb") as score:
            candidate = stage_initial_tempo(
                source.read(MAX_BYTES + 1), score.read(CORE_LIMIT + 1),
                expected_source_sha256=args.source_sha256, expected_base_sha256=args.base_sha256,
                measure_id=args.measure_id, mark_id=args.mark_id,
            )
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    sys.stdout.buffer.write(candidate)


if __name__ == "__main__":
    main()
