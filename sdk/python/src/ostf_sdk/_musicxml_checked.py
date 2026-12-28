"""CLI publication check. The importer uses the raw writer to avoid recursion."""

from decimal import Decimal
from hashlib import sha256
import json

from . import SdkError
from ._musicxml_export import _export_musicxml
from ._musicxml_import import _import_musicxml
from ._musicxml_lyrics import detach_lines
from ._musicxml_symbols import write_symbols
from ._musicxml_tempos import split_steps, write_steps
from ._musicxml_parts import _split_scores


def _projection(raw):
    """Compare validated parts without requiring author IDs to survive MusicXML."""
    score = json.loads(raw, parse_float=Decimal)
    lyrics = detach_lines(score)
    notation = score["notation"]
    # The SDK orders events by voice, time and pitch. Link text and spans to
    # these positions, so moving a lyric or tie to a different pitch is visible.
    positions = {}
    for index, event in enumerate(notation["events"]):
        identity = event.pop("id")
        positions[identity] = index
        event["verses"] = [{k: v for k, v in line.items() if k not in ("id", "eventId")}
                           for line in lyrics.pop(identity, ())]
    if lyrics:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unbound MusicXML lyric.")
    for span in notation["spans"]:
        del span["id"]
        for endpoint in ("start", "end"):
            span[endpoint]["eventId"] = positions[span[endpoint]["eventId"]]
        if "eventIds" in span:
            span["eventIds"] = [positions[key] for key in span["eventIds"]]
    voices = [[(n.get("pitch", n.get("soundSlotId")), n["start"], n["duration"]) for n in track["clips"][0]["notes"]]
              for track in score["tracks"]]
    return score["song"], score["timeline"], voices, notation, score["soundSlots"]


def checked_export(data, *, chord_reference=None):
    """Reopen the exact candidate before the CLI creates a destination file."""
    base, rows, marks = split_steps(data)
    output, report = _export_musicxml(base)
    if rows:
        output = write_steps(output, base, rows)
        report["tempoChangeCount"] = len(rows)
    if any(marks):
        output = write_symbols(output, base, marks, report, chord_reference)
    if rows or any(marks):
        report.update(sourceSha256=sha256(data).hexdigest(), outputSha256=sha256(output).hexdigest())
    reopened, check = _import_musicxml(output, chord_reference=chord_reference)
    if "chordReference" in check:
        report["chordReference"] = check["chordReference"]
    reopened, replay_rows, replay_marks = split_steps(reopened)
    source_parts = _split_scores(base)
    replay_parts = _split_scores(reopened)
    if (rows != replay_rows or json.dumps(marks, sort_keys=True, default=str) != json.dumps(replay_marks, sort_keys=True)
            or not check["projectionChecked"] or check["splitNoteCount"]
            or check["sourceSha256"] != report["outputSha256"]
            or report["sourceSha256"] != sha256(data).hexdigest()
            or report.get("parts", 1) != len(source_parts) or len(replay_parts) != len(source_parts)
            or any(report[key] != check[key] for key in ("measures", "voices"))
            or any(_projection(a) != _projection(b) for a, b in zip(source_parts, replay_parts))):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "MusicXML recheck failed. No output written.")
    return output, dict(report, projectionChecked=True)
