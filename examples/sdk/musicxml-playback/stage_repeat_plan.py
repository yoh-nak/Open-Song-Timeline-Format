"""Preview or stage a MusicXML repeat plan against explicitly mapped Core measures."""

import argparse
import json
from pathlib import Path
import sys

from ostf_sdk import SdkError
from ostf_sdk.conversion import preview_musicxml_repeat as plan_repeat_import, stage_musicxml_repeat
from ostf_sdk._musicxml import CORE_LIMIT, MAX_BYTES, TempoError
from ostf_sdk._musicxml_repeat import read_document, require, require_reviewed_repeat_inputs


def stage_repeat_import(xml, score, mapping, *, plan_id, accepted):
    result = stage_musicxml_repeat(xml, score, mapping, plan_id=plan_id, accepted=accepted)
    if result.candidate is None:
        raise TempoError("repeat-omissions", "Repeat formatting would be omitted. Review the preview diagnostics.")
    return result.candidate.copy_bytes()


def read_bounded(path, limit):
    with path.open("rb") as source:
        data = source.read(limit + 1)
    require(len(data) <= limit, "input-limit", f"{path.name} exceeds the input limit.")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("score", type=Path)
    parser.add_argument("mapping", type=Path)
    parser.add_argument("--plan-id", required=True)
    parser.add_argument("--accept-preview", type=Path, help="Stage Core bytes using the accepted preview JSON")
    args = parser.parse_args()
    try:
        xml = read_bounded(args.musicxml, MAX_BYTES)
        score = read_bounded(args.score, CORE_LIMIT)
        mapping = read_bounded(args.mapping, MAX_BYTES)
        if args.accept_preview is None:
            print(json.dumps(plan_repeat_import(xml, score, mapping, plan_id=args.plan_id), indent=2))
        else:
            accepted = read_document(read_bounded(args.accept_preview, CORE_LIMIT), "repeat-preview-mismatch")
            sys.stdout.buffer.write(stage_repeat_import(xml, score, mapping, plan_id=args.plan_id, accepted=accepted))
    except (OSError, SdkError, TempoError) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else getattr(error, "code", "input-read")
        parser.exit(2, json.dumps({"code": code, "message": str(error)}) + "\n")


if __name__ == "__main__":
    main()
