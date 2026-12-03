"""Stage a Core candidate from a MusicXML tempo preview and its source digests."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

from ostf_sdk import SdkError
from ostf_sdk._json import _array_value_tokens, _object_field_token

from plan_initial_tempo import CORE_LIMIT, plan_initial_tempo
from read_initial_tempo import MAX_BYTES, TempoError


def prepend_item(text, parent, field, item):
    array = _object_field_token(text, parent, field)
    separator = "," if next(_array_value_tokens(text, array), None) is not None else ""
    offset = array.end()
    return text[:offset] + item + separator + text[offset:]


def stage_mark(text, proposal, marks_present):
    tempo = proposal["tempo"]
    fields = {key: proposal[key] for key in ("kind", "code", "anchor")}
    fields["id"] = proposal["markId"]
    printed = json.dumps({"beatType": tempo["beatType"], "dots": tempo["dots"]}, separators=(",", ":"))
    # The plan was recomputed from the source. Preserve its exact decimal JSON number.
    printed = printed[:-1] + ',"perMinute":' + tempo["perMinuteDecimal"] + "}"
    item = json.dumps(fields, separators=(",", ":"))[:-1] + ',"tempo":' + printed + "}"
    notation = _object_field_token(text, 0, "notation")
    if marks_present:
        return prepend_item(text, notation.start(), "marks", item)
    offset = notation.end()
    return text[:offset] + '"marks":[' + item + '],' + text[offset:]


def stage_initial_tempo(
    xml: bytes, score: bytes, *, expected_source_sha256: str, expected_base_sha256: str,
    measure_id: str | None = None, mark_id: str | None = None,
) -> bytes:
    """Return validated Core bytes while leaving the original XML and Core intact."""
    if len(xml) > MAX_BYTES or len(score) > CORE_LIMIT:
        raise TempoError("input-limit", "The MusicXML or Core input exceeds the preview limits.")
    xml, score = bytes(xml), bytes(score)
    if hashlib.sha256(xml).hexdigest() != expected_source_sha256:
        raise TempoError("source-changed", "The MusicXML bytes changed after the preview.")
    if hashlib.sha256(score).hexdigest() != expected_base_sha256:
        raise TempoError("base-changed", "The Core bytes changed after the preview.")

    plan = plan_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)
    playback, notation = plan["playback"], plan["notation"]
    if playback["action"] == "reuse" and notation["action"] != "insert":
        return score

    text = score.decode("utf-8")
    if playback["action"] == "insert":
        timeline = _object_field_token(text, 0, "timeline")
        item = '{"at":0,"bpm":' + playback["bpmDecimal"] + "}"
        text = prepend_item(text, timeline.start(), "tempoChanges", item)
    if notation["action"] == "insert":
        marks_present = "marks" in json.loads(score)["notation"]
        text = stage_mark(text, notation, marks_present)
    candidate = text.encode("utf-8")

    # Reopen the candidate through the SDK and check that another preview reuses both values.
    reopened = plan_initial_tempo(xml, candidate, measure_id=measure_id)
    if (reopened["playback"]["action"] != "reuse"
            or reopened["notation"]["action"] not in ("reuse", "none")
            or reopened["notation"].get("markId") != notation.get("markId")):
        raise TempoError("candidate-mismatch", "The reopened Core did not retain the staged tempo and mark.")
    return candidate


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
