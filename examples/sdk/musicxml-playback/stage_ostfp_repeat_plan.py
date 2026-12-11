"""Preview or stage a repeat plan in a bounded OSTFP 2.0 project."""

import argparse
import json
from pathlib import Path
import sys

from ostf_sdk import SdkError
from ostf_sdk._musicxml import CORE_LIMIT, MAX_BYTES, TempoError
from ostf_sdk._musicxml_package import LIMITS
from ostf_sdk._musicxml_repeat_package import preview_bytes
from ostf_sdk.conversion import preview_musicxml_ostfp_repeat as preview_ostfp_repeat_import, stage_musicxml_ostfp_repeat

from stage_repeat_plan import read_bounded, read_document


def stage_ostfp_repeat_import(xml, package, mapping, *, plan_id, accepted, review_recordings=False):
    result = stage_musicxml_ostfp_repeat(
        xml, package, mapping, plan_id=plan_id, accepted=accepted, review_recordings=review_recordings,
    )
    if result.candidate is None:
        raise TempoError("repeat-omissions", "Repeat formatting would be omitted. Review the preview diagnostics.")
    return result.candidate.copy_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("package", type=Path)
    parser.add_argument("mapping", type=Path)
    parser.add_argument("--plan-id", required=True)
    parser.add_argument("--review-recordings", action="store_true",
                        help="Review native recording slices before staging a repeat")
    parser.add_argument("--accept-preview", type=Path, help="Stage OSTFP bytes using the accepted preview JSON")
    args = parser.parse_args()
    try:
        xml = read_bounded(args.musicxml, MAX_BYTES)
        package = read_bounded(args.package, LIMITS.max_archive_bytes)
        mapping = read_bounded(args.mapping, MAX_BYTES)
        if args.accept_preview is None:
            report = preview_ostfp_repeat_import(
                xml, package, mapping, plan_id=args.plan_id, review_recordings=args.review_recordings,
            )
            sys.stdout.buffer.write(preview_bytes(report))
        else:
            accepted = read_document(read_bounded(args.accept_preview, CORE_LIMIT), "repeat-preview-mismatch")
            candidate = stage_ostfp_repeat_import(
                xml, package, mapping, plan_id=args.plan_id, accepted=accepted, review_recordings=args.review_recordings,
            )
            sys.stdout.buffer.write(candidate)
    except (OSError, SdkError, TempoError) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else getattr(error, "code", "input-read")
        parser.exit(2, json.dumps({"code": code, "message": str(error)}) + "\n")


if __name__ == "__main__":
    main()
