"""Preview a MusicXML initial-tempo import against an existing Core score."""

import argparse
import json
from pathlib import Path

from ostf_sdk import SdkError
from ostf_sdk._musicxml import MAX_BYTES, TempoError
from ostf_sdk._musicxml_tempo import CORE_LIMIT, NOTATION_ID, exact_bpm, is_json_integer, plan_initial_tempo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("score", type=Path)
    parser.add_argument("--measure-id")
    parser.add_argument("--mark-id")
    args = parser.parse_args()
    try:
        with args.musicxml.open("rb") as source, args.score.open("rb") as score:
            plan = plan_initial_tempo(source.read(MAX_BYTES + 1), score.read(CORE_LIMIT + 1),
                                      measure_id=args.measure_id, mark_id=args.mark_id)
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    print(json.dumps(plan, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
