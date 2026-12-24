"""Run with a development SDK source directory and JSON cases on stdin."""
import json
from hashlib import sha256
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from ostf_sdk.core import CoreNotePlacement, SdkError, stage_notation_melody, stage_notation_splits


def check(row):
    groups, start, count, width = row
    note = CoreNotePlacement("held", start, start + 480, 60)
    beats = [("melody", start, count)]
    try:
        source = stage_notation_melody(1, [note], meters=[(0, sum(groups), 8, groups)], tuplets=beats).copy_bytes()
    except SdkError as error:
        if width == 3 and error.diagnostic.code == "SDK.INVALID_ARGUMENT":
            return None
        raise
    if width != 2:
        raise ValueError(row)
    cut = stage_notation_splits(source, [("held", 480 // count)]).copy_bytes()
    if stage_notation_splits(cut, []).copy_bytes() != source:
        raise ValueError(row)
    return [sha256(data).hexdigest() for data in (source, cut)]


print(json.dumps([check(row) for row in json.load(sys.stdin)]))
